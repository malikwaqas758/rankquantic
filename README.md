# RankQuantic

Agency website for rankquantic.com - local SEO, Google Business Profile and website design for local businesses (US/UK/AU).

## Design (v2, 29 Dec 2026)

John asked for Google Stitch plus wherever a professional modern look comes from.
Stitch (stitch.withgoogle.com) requires signing in with a Google account, so it
could not be run from the build environment - it was NOT used. Patterns were
adopted from agency research instead: WebFX and NP Digital style mega menus,
hero-led layout with glass audit card and map-pack visual, logo marquee, honest
stat counters, bento-style service cards, process steps, portfolio grid with
browser-chrome cards, pricing toggle, accordion FAQ and mega footer. Modern
2026 layout guidance: fluid clamp type, 96-128px section rhythm, restrained
200-400ms reveal motion, mobile-first tap targets.

Features: desktop mega menus for Services and Portfolio (hover intent,
keyboard focus, Escape to close), mobile drawer with expandable submenus,
sticky mobile CTA after scroll, scroll reveal with prefers-reduced-motion
support, animated counters for honest numbers only (9 live portfolio sites,
3 countries, 3 core services).

## Build

```bash
python3 build.py
```

Generates 6 static pages into `dist/` and copies `styles.css` and `main.js`
(source files live in this folder, edit them here, not in dist/).

Preview screenshots: preview-home.png, preview-portfolio.png,
preview-mobile.png, preview-megamenu.png, preview-mobile-menu.png.
The mega menu and drawer can be previewed with #mega-services,
#mega-portfolio and #drawer URL hashes.

## Deploy

Static site. Point Vercel/Netlify output directory to `dist`, or serve `dist/`
with any static host. Connect the rankquantic.com domain in the host dashboard
and update DNS at the registrar.

## Pending

- GitHub repo: John creates an empty `rankquantic` repo and selects it in the
  Muse GitHub App installation (app cannot create repositories), then push.
- Domain DNS to hosting (rankquantic.com bought 29 Dec 2026)
- ForwardEmail attach for the domain (login pending) and hello@ mailbox
- Contact form backend (currently opens visitor email app addressed to
  hello@rankquantic.com; replace with direct form-to-email once mailbox live)
- Confirm final pricing with John (site shows starting-from: $499/mo,
  $999/mo, website from $1,499)
- Real logo, photos and any client proof John supplies
