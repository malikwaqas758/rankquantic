# RankQuantic

Website for rankquantic.com. Local SEO, Google Business Profile work and
website design for local businesses in the US, UK and Australia.

Six pages: home, services, pricing, portfolio, about, contact. The main
offer is a free website and Google visibility audit, so most calls to
action point at the contact page.

## Build

```bash
python3 build.py
```

That writes the finished pages into `dist/` and copies `styles.css` and
`main.js` across. Edit the source files in this folder, never the copies
in `dist/` - the next build overwrites them.

Copy lives in `build.py` alongside the page templates. Titles are capped
at 60 characters and meta descriptions at 160; the build fails if either
runs over.

## Deploy

Hosted on GitHub Pages from the `gh-pages` branch of
malikwaqas758/rankquantic, with the contents of `dist/` at the branch
root plus `CNAME` (rankquantic.com) and `.nojekyll`. Source lives on
`main`. To publish a change: build, push source to `main`, push the new
`dist/` files to `gh-pages`.

## Still to sort out

- Pricing on the site is starting-from only ($399/mo Local Launch, $799/mo
  Local Growth, website from $1,499), set 29 Dec 2026 against market
  rates (US local SEO commonly $500-1,000/mo, managed from $499;
  freelancer websites $2,000+) to win first clients without looking cheap.
- Contact form opens the visitor's email app addressed to
  hello@rankquantic.com. Replace with a proper form-to-email route once
  the mailbox is live.
- Real logo, photos and any client proof John supplies.
