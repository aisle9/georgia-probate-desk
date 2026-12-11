# Georgia Probate Forms

Plain-language help with Georgia probate court: estates, Year's Support, guardianship and conservatorship of minors and adults, and duties after appointment.

Static site served by GitHub Pages from the `main` branch root.

- `index.html` is the whole site (single page, hash routing).
- Standard form cards on the Forms page come from the `STANDARD_FORMS` list in `index.html`, copied from https://gaprobate.gov/standard-forms/. Re-check that page when the Council revises forms and update titles and PDF links. Each card has a deep link: `#forms/gpcsf-13`, `#forms/supplement-4`.
- `404.html` sends stray links back to the home page.
- `CNAME` (added when a custom domain is set) holds the domain name.

## Brand and design system

- Guidelines: `brand/GUIDELINES.md` (live reference at `/brand/`). Design system "Pine & Clay" replaced the "Courthouse Slate" theme on 2026-12-11.
- Tokens: `assets/css/tokens.css` holds every color, font, spacing and radius value; `index.html`, `404.html` and `brand/index.html` load it. Change values there, not in page CSS.
- Fonts are self-hosted in `assets/fonts/` (Fraunces and Atkinson Hyperlegible Next, SIL OFL). No Google Fonts requests.
- Logos, icons and PNGs in `brand/`; `favicon.svg`, `favicon.ico`, `apple-touch-icon.png` and `site.webmanifest` at the root. Rebuild with `python3 scripts/build_brand.py` then `node scripts/render_brand_png.js` (see the guidelines).
- The brand must never look like a court, government site or law firm: no seals, gavels, columns or courthouses.

## County probate courts (`#counties`)

- `data/counties.json` holds one record per county (all 159): county seat, population, probate judge, chief clerk, phone, court website, sources and the date checked. Fields not yet researched (e-filing, legal organ, address, hours) are left out of a record, and the site shows "Not yet verified" for them.
- `data/counties.js` is generated from the research notes by `python3 scripts/build_counties.py research/pop.txt research/council.txt [research/extra.json]`. Do not edit it by hand.
- `research/council.txt` is copied from the Council of Probate Court Judges directory (https://gaprobate.gov/probate-courts-directory/, one detail page per court). `research/pop.txt` is county seat and population from https://en.wikipedia.org/wiki/List_of_counties_in_Georgia (Census Bureau figures).
- `scripts/fill_spreadsheet.py data/counties.json <xlsx>` copies the data into the county research spreadsheet kept in the project files.
- Dooly (no Council listing) and Heard (judge not yet verified) still need a call to the court.
- Each county has a deep link: `#counties/fulton`, `#counties/ben-hill`.

## About and legal (`#legal`)

Disclaimer, form tool terms, directory disclosure and privacy notes. Georgia Probate Forms is an independent publishing business; the site never presents its publisher as an attorney. The attorney directory is browse-only until listings open: users choose attorneys themselves, there is no matching and no per-lead fee.

Legal information, not legal advice. Georgia Probate Forms is not a law firm.

## Form tool (`#prepare`)

- Interactive tool for every standard form except GPCSF 1 (instructions) and GPCSF 31 (fireworks). Form definitions live in `FS` in `index.html`, keyed by the same ids as `STANDARD_FORMS`.
- Answers are saved only in the visitor's browser (`localStorage` key `gpf-tool-v1`); nothing is sent to a server.
- Suggestions (forms, heirs at law under O.C.G.A. § 53-2-1, personal representative, Year's Support recipients and deadline) use only the visitor's own entries and are applied only when the visitor clicks to use them.
- Output is a printable worksheet to copy onto the official PDF.
