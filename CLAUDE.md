# CLAUDE.md — Mukha Face Yoga Website

## Project Overview
This is the website for **Mukha Face Yoga**, a holistic facial therapy practice founded by Mona, based in Surbiton, Surrey. The site is built and maintained by Bruce Baldomero (Mona's brother) on behalf of the business.

Live site: [mukhafaceyoga.com](https://mukhafaceyoga.com)
Repo: `BruceBaldomero/mukhafaceyoga`

---

## Tech Stack
- Pure HTML, CSS, Vanilla JavaScript — no frameworks, no build tools
- Hosted on **GitHub Pages** (main branch deploys automatically)
- Custom domain via CNAME
- **Fresha** — booking platform
- **Formspree** — contact form submissions
- **Google Analytics** (GA4) — G-H3P3RFG4P5
- **Google Fonts** — Cormorant Garamond + Jost
- **Font Awesome 6** — icons

## Key Files
- `index.html` — main homepage
- `gallery.html` — full gallery page
- `policies.html` — client policies page
- `404.html` — not found page
- `style.css` — all styles
- `animations.css` — scroll/reveal animations
- `main.js` — nav, carousel, contact form logic
- `cookie.js` — GDPR cookie consent + conditional GA loading
- `images/` — all site images

---

## Git Workflow — IMPORTANT

- Always develop on branch: `claude/sisters-website-changes-EUEHL`
- **Always ask for confirmation before merging to `main`**
- Never push directly to `main` without explicit approval
- After changes are committed and pushed to the branch, ask: *"Shall I merge to go live?"*
- Wait for a "yes" before merging

---

## House Rules
- **Always ask before merging to main** — this deploys to the live website
- Do not change any real business content (prices, services, descriptions) without being explicitly told to
- When adding reviews, add them to the testimonials carousel in `index.html` and update the review count — **always update i18n.js too**, as it overrides the HTML for all languages
- Keep the site's tone calm, elegant and minimal — no aggressive CTAs or pushy language
- The site serves **female clients only** — keep this reflected in any new copy

## Image Handling — IMPORTANT
- **Always rename image files** to clean, descriptive names before committing (e.g. `lymphatic-01.jpg`, `ba1.jpeg`) — never leave WhatsApp, Instagram or auto-generated filenames in the repo
- **Always remove the originals** after renaming so there are no duplicates
- When adding images to the journal, use `object-fit: contain` in the modal so images are never cropped
- When users commit images directly to `main` via GitHub Desktop, pull from `main` and bring them into the working branch — don't assume filenames

---

## Design Tokens (CSS Variables)
```
--cream:      #F7F3EE
--cream-dark: #EDE5D8
--sage:       #D8E5D0
--sage-mid:   #A8C49A
--sage-deep:  #5C7A52
--bark:       #3D2E22
--bark-mid:   #6B4E3D
--gold:       #C9A96E
--gold-light: #E8D5B0
--white:      #FFFFFF
--font-serif: 'Cormorant Garamond'
--font-sans:  'Jost'
```

---

## Known Future Improvements (not yet done)
1. Add 20+ Google reviews to build social proof
2. Add a "Why a Registered Nurse?" section to highlight Mona's credential
3. Create individual pages per treatment (big SEO win)
4. Add an FAQ section with FAQPage schema
5. Start a blog (1 post/month)
6. Add a lead magnet / email signup
7. Improve Instagram integration on the site
8. Add Person + Service schema markup

---

## Services now mirror Fresha (updated 31 Oct 2026)
Mona confirmed Fresha is up to date and that she no longer offers URDVHA (at-home gua sha). The website's services,
prices, names and descriptions were copied from Fresha, with FR/TL translations in i18n.js. Website-only items kept:
Post-Op Recovery (enquire by email) and the 10% weekend premium (also on Fresha's About text).
Opening hours were also copied from Fresha. Instagram links now point to @mukhabymona.
Fresha booking menu: https://www.fresha.com/en-GB/a/mukha-face-yoga-surbiton-101-ewell-road-pzogzeob/booking?pId=2886400

## New menu from 1 February 2027 (built 17 Dec 2026)
Mona emailed clients "A new chapter": from 1 Feb the menu is Myofascial & Buccal (1 hr 45, £110, Best Seller),
Myofascial Facial Therapy without Buccal (1 hr 15, £85), Mukha Ritual Membership (£95 per visit, weekly/fortnightly/monthly,
join on Fresha or by messaging her) and Mukha Reset Package (4 sessions in 8 weeks, £360). Savasana and standalone
Buccal are gone. The 10% weekend premium stays. Name stays "Mukha Face Yoga".
Membership = the 1 hr 45 Myofascial & Buccal at £95; clients book and pay the deposit for the next visit before leaving.
Post-Op Recovery was archived (Mona, 17 Dec 2026): removed from services, finder and form now; its i18n keys are kept
and the markup can be restored from commit 0e04de3.
- Both menus are in index.html. `data-svc="now|new"` (services) and `data-menu="now|new"` (finder, booking steps,
  form options, notice) switch automatically: a script in <head> adds `html.menu-new` from 1 Feb 2027 (visitor's clock).
  `?menu=new` previews it. Before then a notice + switch at the top of Services shows the new menu.
- After 1 Feb: delete the "now" blocks, the notice, the head script and the `menu-*` CSS, and old i18n keys.
- Community Lounge (Instagram channel) card sits under Services for both menus.
- Membership terms: her 24 Dec "FINAL" email has the same four terms as the site, so they are final.

## Hero colours (17 Dec 2026)
Bruce found the brown hero bland; it now uses the amber/terracotta of Mona's "A new chapter" email photo:
`--wall-*`, `--glow`, `--glow-rose`, `--hero-*` in style.css. The old leaf shadows (jagged, layered) were redrawn as
smooth arching fronds, each one soft shape with one blur and group opacity, so no lines or colour bands; they sway on
desktop. A lamp glow breathes on desktop only (opacity only; phones keep it still, like the fronds). A soft shade
behind the hero text keeps it readable. Phones show `images/hero-still.webp`, rendered from the desktop layers
(re-render it if the wall colours or hero-light.svg change). Eyebrow, headline accent and buttons in the hero are warm amber/peach.
Performance (17 Dec 2026): Lighthouse mobile 96 / desktop 100, a11y/BP/SEO 100; phones run no hero animation.
Don't add more full-screen animated layers to the hero: each one costs every frame on desktop.

## Updates from Mona, 18 Dec 2026
- ANTAR (Buccal on its own, £40) is off the current menu and the contact form now: Mona removed it from Fresha.
  The combos (Moksha/Savasana + Antar) and the "+£20 Buccal add-on" notes stay.
- New menu copy now follows her "Updated price list/menu Feb '27 launch" email (18 Dec):
  Myofascial & Buccal includes a botanical face mask and cryotherapy with ice globes; sebum extraction is an
  optional £10 upgrade (+10 min), and the scarf-supported cervical neck stretch is mentioned. Membership: sebum
  extraction +£5 (+10 min); term 2 says to book the next appointment and pay the deposit before leaving (Mona, 18 Dec:
  "very important"; also shown on the card front). Without Buccal: "only includes cryotherapy". `service.extra.sebum` is no longer used.
- Gallery: three new before & afters at the top (`ba10`-`ba12`).

## Final Feb menu from Mona's "FINAL FINAL FINAL DRAFT!" email (24 Dec 2026)
This replaces the 17/18 Dec new-menu details above where they differ. Prices/names/copy are from her email:
- **The Deep Reset** (was Myofascial & Buccal): 1 hr 30 min, £110, badge "Best Results". Includes scarf-supported
  cervical neck stretch, double cleanse with Black Seed Cleanser, soothing face mask with cooling ice globes, UpCircle
  Peptide Serum, lip care and UpCircle Eye Cream. Allow 10 extra minutes (5 before, 5 after). Sebum extraction upgrade
  £20, +15 min. The old "previously 90 min at £90, extended by 15 min" copy is gone.
- **The Gentle Reset** (was Myofascial Facial Therapy, without buccal): 1 hr 15 min (75 mins), £85. Copy unchanged.
- **Mukha Ritual Membership**: £95 per visit, The Deep Reset · 1 hr 30 min; sebum extraction add-on £20; terms unchanged
  (deposit before leaving). Weekly, fortnightly or monthly: the client chooses
  (Mona confirmed 24 Dec). Fresha updated to the new names/prices (Mona, 24 Dec).
- **The Wellbeing Series Package** (was Mukha Reset Package): 4 Deep Resets within 8 weeks, £370, £70 saving.
- Finder, booking step card and form options use the new names. Photos unchanged (her email uses the same ones,
  except the package shows the studio-room shot, which is already in "The Studio" strip).

## January booking notice + rotating before & afters (18 Dec 2026)
- Mona's "coming soon" video: "For now, January is the only month available to book." Made prominent (Bruce, 18 Dec):
  a highlighted box at the top of the hero (`.hero-notice`, links to #services, keys `notice.title` + `menu.january`),
  the Services notice is a gold card (`.menu-notice-card`), and a `.jan-note` pill sits in booking step 1 and under
  the contact "Book on Fresha" button. All `data-menu="now"`, so they disappear on 1 Feb by themselves; delete them
  with the other "now" blocks.
- Treatment guide (finder): each current-menu answer also says what to book from 1 Feb (`.finder-next`, key
  `finder.next`; Savasana's adds `finder.ends`). Jaw/stress -> Myofascial & Buccal 110; tension/puffy -> Myofascial 85.
- Deposit text now says £30 in English (steps.3.p, contact.policies, policies.html); it was a bare "30" before.
  Bare figures are only for the `.price-val` price tags and form options.
- Home before & after (`.ba[data-rotate]`): the square and tall slots take turns (every 4.5 s) to crossfade to the
  next photo in their set, listed in `<template id="ba-pool">`. Slot-shaped copies live in `images/ba-home/`
  (700x700 square, 700x1011 tall, 900x600 wide). Runs only while on screen and the tab is visible; no motion with
  reduced motion. Intro now says "before and after their treatments" (some are after the 2nd session).

## Professional photos (17 Dec 2026)
From Mona's December 2026 shoot, saved as webp in `images/studio/` (600/800/1000 wide; raw files are not in the repo).
- About: `mona-portrait` (photo 7, Mona's pick).
- Every treatment card opens with a photo (`.service-photo`, 3:2, cropped from 5:4 files); the details panel copies it.
  New menu (Mona's picks): Myofascial & Buccal = `treatment-buccal`, Myofascial = `treatment-myofascial`,
  Membership = `membership-welcome`, Reset = `reset-session`. Current menu (ends 31 Jan) also uses two older photos
  (`savasana-neck` from edited13, `savasana-ritual` from edited14) and `treatment-face-wrap`.
  ANTAR and MOKSHA RESET are full-width cards with the photo on the left (`.service-card--split`).
- "The Studio" strip under About: `studio-room`, `studio-eye-mask`, `studio-treatment` (Mona's picks 8, 5, 3).
- Journal: newest post is the studio video `images/journal/studio-session.mp4` (540x960, 3.6 MB). Video posters use
  `data-poster` and load only near the journal (kept mobile Lighthouse at 96).
- The old portrait `images/mona.jpeg/.webp/-640.webp` is no longer used and can be deleted.

## New year check (1 Jan 2027)
- Fresha's January menu is now only "January Treatment Edit Myofascial + Buccal combo" (1 hr 30, £90 = the site's
  Moksha + Antar) and MOKSHA (1 hr 10, £75). SAVASANA, Savasana + Antar and both MOKSHA RESET packages were taken off
  Fresha, so they were removed from the site's January menu, finder (stress -> MOKSHA, key `finder.stress.why3`),
  booking step card and form. Restore from commit e6a9e1b if needed. Fresha no longer offers add-ons, so the
  "+£20 Buccal add-on" notes were removed too. Their i18n keys are left for the Feb cleanup.
- Fresha packages: only The Wellbeing Series (£370). Memberships: "Mukha Fortnightly/Monthly Ritual" (£95 every month).
- Reviews: Fresha now 55 (all 5 stars); Google still shown as 15 (could not be checked automatically), total 70.
- Footer year is now `<span class="footer-year">` and main.js sets it to the current year on every page.
- sitemap.xml lastmod dates updated. All external links checked (Fresha, Instagram, Maps, Google review, Formspree OK).
- The 1 Feb switch was tested with a simulated clock (31 Jan 23:59 vs 1 Feb 00:00, Europe/London): works.
- Mona's answers (1 Jan 2027): The Gentle Reset IS 75 min (the website is right; she is fixing Fresha, which says 1 hour).
  Membership: the client chooses weekly, fortnightly or monthly (website is right; she will add "weekly" on Fresha).
  Google review count: she doesn't know; the site keeps 15 until she checks.
- When she fixes the Gentle Reset on Fresha, the bot will open a "[Website bot] Fresha ... changed" issue
  (1 hour -> 1h 15min). That one is expected: close it, no website change needed.

## Automatic updates (1 Jan 2027)
`.github/workflows/auto-update.yml` runs `.github/scripts/auto_update.py` every day (05:23 UTC) and after every push to
main that touches a page. It commits to main as github-actions[bot] (Bruce asked for this), changing ONLY:
- the Fresha review count and the total (index.html + i18n.js, EN/FR/TL). It only goes up; a lower count or a rating
  under 5 opens a GitHub issue instead. The Google count (15) is still manual (no API key).
- sitemap.xml `<lastmod>` (last commit date of each page).
It never changes treatments, prices or hours: if Fresha's services/prices/hours differ from `.github/fresha-snapshot.json`
it opens a "[Website bot]" issue (GitHub emails Bruce) and saves the new snapshot. If Fresha can't be read, the run
fails, and GitHub emails the repo owner. The footer year and the 1 Feb menu switch update themselves in the browser.
- Because the bot commits to main, before going live: `git fetch origin main && git merge origin/main` into the
  working branch (it is no longer always a fast-forward).
- Local test: `NO_PUSH=1 NO_ISSUES=1 python3 .github/scripts/auto_update.py` (changes files, pushes/opens nothing).

## Still open with Mona
Items 1-3 below are obsolete: those Fresha items (combo add-on note, gua sha add-on, Moksha Reset with Buccal) are gone.
1. Fresha's combo note "Buccal is £20 as an add-on if selected as a combo" (copied to the site as on Fresha):
   Moksha or Savasana £75 + £20 = £95, but the combo is £90.
2. Fresha still lists a "Gua sha tool and video tutorial" add-on (+£30) under Moksha and Savasana; she said she no longer
   does the gua sha ritual. Left off the website; she may want to remove it from Fresha.
3. Reset "with Buccal massage" says "an additional 20 minutes" of buccal; Antar is 30 minutes elsewhere.
4. Reviews: 55 on Fresha (1 Jan 2027, all 5 stars) and 15 on Google (all 5 stars). The carousel shows 10 chosen reviews, verbatim:
   7 from Fresha, 3 Google ones that were already on the site. Google reviews could not be fetched automatically.
