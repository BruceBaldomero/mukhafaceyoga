#!/usr/bin/env python3
"""Daily auto-update for mukhafaceyoga.com (run by .github/workflows/auto-update.yml).

What it changes by itself:
  * Fresha review count (and the total with Google) in index.html and i18n.js (EN/FR/TL).
    Only goes up; a lower number or a rating under 5 opens an issue instead.
  * sitemap.xml <lastmod> dates, from the last commit that touched each page.
What it never changes: treatments, prices, hours or any other copy. If Fresha's treatments,
prices or opening hours differ from .github/fresha-snapshot.json, it opens a GitHub issue
so the website can be updated by hand (with Mona's and Bruce's OK).

Env: GITHUB_TOKEN, GITHUB_REPOSITORY (set by Actions). NO_PUSH=1 / NO_ISSUES=1 for local tests.
"""
import datetime, json, os, re, subprocess, sys, time, urllib.request

FRESHA = "https://www.fresha.com/en-GB/a/mukha-face-yoga-surbiton-101-ewell-road-pzogzeob"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
SNAPSHOT = ".github/fresha-snapshot.json"
PAGES = {"https://mukhafaceyoga.com/": "index.html",
         "https://mukhafaceyoga.com/gallery.html": "gallery.html",
         "https://mukhafaceyoga.com/policies.html": "policies.html"}
# (fresha-count pattern, total pattern) per language; {f} Fresha, {g} Google, {t} total
REVIEW_TEXT = {
    "en": ("5.0 · {f} on Fresha · {g} on Google", "5.0 from {t} reviews"),
    "fr": ("5.0 · {f} sur Fresha · {g} sur Google", "5.0 sur {t} avis"),
    "tl": ("5.0 · {f} sa Fresha · {g} sa Google", "5.0 mula sa {t} na review"),
}
notes, issues = [], []


def sh(*args):
    return subprocess.run(args, check=True, capture_output=True, text=True).stdout.strip()


def fetch(url):
    last = None
    for wait in (0, 20, 60):
        time.sleep(wait)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-GB"})
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:  # network blip or block: retry, then give up
            last = e
    raise RuntimeError(f"Could not read Fresha: {last}")


def read_fresha(html):
    m = re.search(r'"aggregateRating"\s*:\s*\{[^}]*"ratingValue"\s*:\s*([0-9.]+)[^}]*"reviewCount"\s*:\s*(\d+)', html)
    if not m:
        raise RuntimeError("Fresha page layout changed: no aggregateRating found")
    rating, count = float(m.group(1)), int(m.group(2))
    services = {}
    nd = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', html, re.S)
    if nd:
        def walk(o):
            if isinstance(o, dict):
                if o.get("__typename") == "Service" and o.get("name"):
                    services[" ".join(o["name"].split())] = "{} · {}".format(o.get("caption") or "", o.get("formattedRetailPrice") or "")
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
        walk(json.loads(nd.group(1)))
    hours = re.search(r"Open (Mon[^.]*?)(?:; [A-Z][a-z]+ [a-z]|\.)", html)
    return rating, count, {"services": dict(sorted(services.items())), "hours": hours.group(1).strip() if hours else ""}


def update_reviews(rating, count):
    i18n = open("i18n.js", encoding="utf-8").read()
    m = re.search(r"5\.0 · (\d+) on Fresha · (\d+) on Google", i18n)
    if not m:
        issues.append(("Review count text not found", "The bot could not find the review count on the site, so it did not update it."))
        return
    have, google = int(m.group(1)), int(m.group(2))
    if rating < 5:
        issues.append((f"Fresha rating is now {rating}", f"Fresha shows {rating} from {count} reviews. The site says 5.0, so it needs a manual update."))
    if count == have:
        return
    if count < have:
        issues.append((f"Fresha review count went down ({have} → {count})", "The site was left as it is. Please check Fresha."))
        return
    for path in ("index.html", "i18n.js"):
        s = open(path, encoding="utf-8").read()
        for f_pat, t_pat in REVIEW_TEXT.values():
            s = s.replace(f_pat.format(f=have, g=google), f_pat.format(f=count, g=google))
            s = s.replace(t_pat.format(t=have + google), t_pat.format(t=count + google))
        open(path, "w", encoding="utf-8").write(s)
    notes.append(f"Fresha reviews {have} → {count} (total {count + google})")


def check_menu(snap_new):
    try:
        old = json.load(open(SNAPSHOT, encoding="utf-8"))
    except FileNotFoundError:
        old = None
    if old == snap_new:
        return
    json.dump(snap_new, open(SNAPSHOT, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    open(SNAPSHOT, "a").write("\n")
    if old is None:
        notes.append("Saved first Fresha snapshot")
        return
    lines = []
    o, n = old.get("services", {}), snap_new.get("services", {})
    for k in sorted(set(o) | set(n)):
        if k not in n:
            lines.append(f"- **Removed:** {k} ({o[k]})")
        elif k not in o:
            lines.append(f"- **New:** {k} ({n[k]})")
        elif o[k] != n[k]:
            lines.append(f"- **Changed:** {k}: {o[k]} → {n[k]}")
    if old.get("hours") != snap_new.get("hours"):
        lines.append(f"- **Opening hours:** {old.get('hours')} → {snap_new.get('hours')}")
    if lines:
        issues.append(("Fresha treatments, prices or hours changed",
                       "Fresha no longer matches the last check. The website was NOT changed; update it to match if this is intended.\n\n"
                       + "\n".join(lines) + f"\n\nFresha: {FRESHA}/booking?pId=2886400"))
    notes.append("Fresha snapshot updated")


def update_sitemap():
    s = open("sitemap.xml", encoding="utf-8").read()
    changed = set(sh("git", "status", "--porcelain").split("\n"))
    today = datetime.date.today().isoformat()
    for loc, path in PAGES.items():
        dirty = any(line.endswith(" " + path) for line in changed)
        date = today if dirty else sh("git", "log", "-1", "--format=%cs", "--", path)
        if date:
            s = re.sub(r"(<loc>%s</loc>\s*<lastmod>)[^<]*(</lastmod>)" % re.escape(loc), r"\g<1>%s\g<2>" % date, s)
    if s != open("sitemap.xml", encoding="utf-8").read():
        open("sitemap.xml", "w", encoding="utf-8").write(s)
        notes.append("sitemap dates")


def gh(method, path, body=None):
    token, repo = os.environ.get("GITHUB_TOKEN"), os.environ.get("GITHUB_REPOSITORY")
    if not token or not repo or os.environ.get("NO_ISSUES"):
        print(f"[dry run] {method} {path} {json.dumps(body)[:300] if body else ''}")
        return None
    req = urllib.request.Request(f"https://api.github.com/repos/{repo}{path}", method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read() or b"null")


def main():
    error = None
    try:
        rating, count, snap = read_fresha(fetch(FRESHA))
        print(f"Fresha: {rating} from {count} reviews; {len(snap['services'])} services; hours: {snap['hours']}")
        update_reviews(rating, count)
        check_menu(snap)
    except Exception as e:
        error = e
        print(f"::warning::{e}")
    update_sitemap()
    for title, body in issues:
        gh("POST", "/issues", {"title": f"[Website bot] {title}",
                              "body": body + "\n\n---\n_Opened automatically by the daily auto-update workflow._"})
    if sh("git", "status", "--porcelain") and not os.environ.get("NO_PUSH"):
        sh("git", "config", "user.name", "github-actions[bot]")
        sh("git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com")
        sh("git", "add", "-A")
        sh("git", "commit", "-m", "Auto-update: " + "; ".join(notes or ["sitemap dates"]))
        for _ in range(3):
            try:
                sh("git", "pull", "--rebase", "origin", "main")
                sh("git", "push", "origin", "HEAD:main")
                break
            except subprocess.CalledProcessError as e:
                print(e.stderr); time.sleep(10)
        try:  # make sure GitHub Pages republishes after a bot commit
            gh("POST", "/pages/builds")
        except Exception as e:
            print(f"Pages build request skipped: {e}")
    print("Done:", "; ".join(notes) or "nothing to change")
    if error:  # a failed run emails the repo owner, so a broken Fresha read gets noticed
        sys.exit(1)


if __name__ == "__main__":
    main()
