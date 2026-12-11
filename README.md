# Georgia Probate Forms

Plain-language help with Georgia probate court: estates, Year's Support, guardianship and conservatorship of minors and adults, and duties after appointment.

Static site served by GitHub Pages from the `main` branch root.

- `index.html` is the whole site (single page, hash routing).
- Standard form cards on the Forms page come from the `STANDARD_FORMS` list in `index.html`, copied from https://gaprobate.gov/standard-forms/. Re-check that page when the Council revises forms and update titles and PDF links. Each card has a deep link: `#forms/gpcsf-13`, `#forms/supplement-4`.
- `404.html` sends stray links back to the home page.
- `CNAME` (added when a custom domain is set) holds the domain name.

Legal information, not legal advice. Georgia Probate Forms is not a law firm.

## Form tool (`#prepare`)

- Interactive tool for every standard form except GPCSF 1 (instructions) and GPCSF 31 (fireworks). Form definitions live in `FS` in `index.html`, keyed by the same ids as `STANDARD_FORMS`.
- Answers are saved only in the visitor's browser (`localStorage` key `gpf-tool-v1`); nothing is sent to a server.
- Suggestions (forms, heirs at law under O.C.G.A. § 53-2-1, personal representative, Year's Support recipients and deadline) use only the visitor's own entries and are applied only when the visitor clicks to use them.
- Output is a printable worksheet to copy onto the official PDF.
