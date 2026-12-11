# Georgia Probate Forms brand guidelines

Version 1.0, December 2026. Design system name: **Pine & Clay**.
Live reference page: [georgiaprobateforms.com/brand/](https://georgiaprobateforms.com/brand/).
Tokens (the source of truth for every value below): [`assets/css/tokens.css`](../assets/css/tokens.css).

## 1. What the brand has to say, and must never say

Georgia Probate Forms is an **independent publishing business** that explains Georgia probate in plain language and helps people fill in the official standard forms. The brand should feel calm, practical and trustworthy, like a well-organized neighbor who has done this before.

It must **never** look or sound like:

- **A court or government agency.** No seals, crests, shields, gavels, scales of justice, columns, courthouse buildings, state outlines, the state flag or state colors used as an official palette, eagles, ribbons, or "Official" language. Never imitate gaprobate.gov, the Council of Probate Court Judges, or any county court site. (The previous "Courthouse Slate" theme used a courthouse-in-a-circle logo; it was retired for this reason.)
- **A law firm.** No "attorneys", "counsel", "legal team", "Esq." or "firm" in brand copy, taglines or the logo. The publisher is never presented as a lawyer.
- **A source of advice.** Say "legal information, not legal advice". Avoid "we recommend you file…"; prefer "people in this situation usually file…".

Every page footer carries the independence notice (not a government site, not affiliated with any probate court or the Council, not a law firm, no attorney-client relationship). Keep it.

## 2. Logo

The mark is a **completed form**: a sheet of paper with a folded corner, two text lines, and a clay check mark, on a rounded pine tile. It says "forms, done right", not "court".

| File | Use |
| --- | --- |
| `brand/logo/gpf-logo-horizontal-color.svg` | Default. Site header, documents, light backgrounds |
| `brand/logo/gpf-logo-horizontal-reverse.svg` | On pine or dark backgrounds |
| `brand/logo/gpf-logo-horizontal-mono.svg` | One-color print, fax, stamps on paperwork |
| `brand/logo/gpf-logo-stacked-color.svg` / `-reverse.svg` | Square-ish spaces (social avatars with room, flyers) |
| `brand/logo/gpf-mark.svg` (+ `-reverse`, `-mono`) | Mark alone, 32px and up |
| `brand/logo/gpf-mark-small.svg` | 16 to 31px (favicon). One line, heavier check |
| `brand/logo/gpf-mark-square.svg` | Full-bleed tile for app icons that the OS rounds itself |

The wordmark is set in Fraunces SemiBold and converted to outlines, so the SVGs render the same everywhere. "Forms" is in clay; "Georgia Probate" is in ink.

**Clear space:** at least half the mark's height on every side.
**Minimum size:** horizontal logo 140px wide on screen (1.25 in in print); mark 16px (use the small variant below 32px).
**Don't:** recolor the tile outside the palette, put the mark in a circle or badge, add a border, outline, drop shadow or gradient, stretch it, rearrange the words, abbreviate the name in the logo, or place the color logo on a busy photo.

Name in text: "Georgia Probate Forms" (never "GPF" in public copy; "GA Probate Forms" only where space forces it, such as the app short name).

## 3. Color

Two brand colors with Georgia roots that aren't official symbols: **Pine** (Georgia's longleaf pine forests) and **Clay** (red Georgia clay), on warm **Paper**.

| Token | Light | Dark | Use |
| --- | --- | --- | --- |
| `--color-primary` | Pine 700 `#1F4D3F` | Pine 300 `#8FD0B6` | Buttons, header accents, selected states |
| `--color-primary-soft` | Pine 100 `#E4EFEA` | `#1E3730` | Tinted panels, chips, table headers |
| `--color-on-primary` | `#FFFFFF` | `#101614` | Text on primary |
| `--color-link` | `#1F6B55` | `#9AD8C0` | Links |
| `--color-accent` | Clay 700 `#9C4A22` | Clay 300 `#F0A47F` | Accent text: form numbers, dates, deadlines |
| `--color-accent-soft` | Clay 100 `#F7E3D6` | `#3A2418` | Notices, warnings, deadline chips |
| `--color-accent-graphic` | Clay 500 `#D9774B` | same | Check mark, rules, focus ring. **Never for text** |
| `--color-text` | Ink `#1C2421` | `#E8EEEA` | Body text |
| `--color-text-muted` | `#55605B` | `#A9B5AF` | Secondary text |
| `--color-bg` | Paper `#FAF8F3` | `#101614` | Page background |
| `--color-surface` | `#FFFFFF` | `#17201D` | Cards, tools |
| `--color-border` | Stone `#DDD7CB` | `#2C3B36` | Rules and borders |
| `--color-danger` / `-soft` / `-text` | `#B3261E` / `#FBE3E1` / `#5C1410` | `#F2B8B5` / `#3A1614` / `#F6D3CF` | Missed deadlines, "talk to an attorney" stops |

Contrast (WCAG 2.2): every text pairing above is at least 4.5:1 on paper, surface and the soft tints in both themes (ink on paper 15:1, muted 6.2:1, link 6.0:1, clay 700 5.8:1, white on pine 9.6:1). Clay 500 is 3.1:1 on white, so it is for graphics only.

Proportion: mostly paper and ink, pine for structure and action, clay sparingly to draw the eye (roughly 70 / 20 / 8 / 2).

## 4. Typography

Both fonts are self-hosted from `assets/fonts/` (SIL Open Font License), so the site makes no third-party font requests.

- **Display: Fraunces** (variable, weights 500 to 600, optical size auto). Headings, the wordmark, large pull quotes. Warm and bookish rather than institutional.
- **Body and UI: Atkinson Hyperlegible Next** (variable, 400 / 600 / 700, italic). Designed by the Braille Institute for low-vision readers, so it fits a plain-language site used by people under stress, often older and often on phones.
- Fallbacks: Georgia for display, the system UI font for body.

| Style | Size | Weight | Line height |
| --- | --- | --- | --- |
| H1 | `clamp(2.3rem, 5.4vw, 3.9rem)` | Fraunces 500 | 1.15 |
| H2 | `clamp(1.7rem, 3.4vw, 2.4rem)` | Fraunces 500 | 1.15 |
| H3 | 1.35rem | Fraunces 500 | 1.15 |
| Body | 17px | Atkinson 400 | 1.6 |
| Small / meta | .85 to .9rem | Atkinson 400 to 600 | 1.5 |
| Label / eyebrow | .75 to .8rem, uppercase, +.04em tracking | Atkinson 700 | |

Keep body measure at 60 to 75 characters (`.narrow`, `.guide-body`). Sentence case for headings and buttons. Don't use the public-sector font Public Sans (it signals US government sites).

## 5. Icons

`brand/icons/` holds a 24px line set (1.75 stroke, round caps and joins, `currentColor`): guide, form, prepare, check, calendar, county, question, news, attorney, people, clock, download, external, print, info, alert, arrow-right. `brand/icons/sprite.svg` has them all as `<symbol id="i-NAME">`; use them with

```html
<svg class="ico" aria-hidden="true"><use href="brand/icons/sprite.svg#i-calendar"/></svg>
```

Icons support a label; they never replace one. Links that open another site get the external icon automatically through CSS.

## 6. Components and voice

- **Buttons:** solid pine for the one main action on a view; ghost (pine outline) for the rest. 6px radius. Verb-first labels: "Prepare a form", "Print worksheet".
- **Cards and tools:** white surface, 1px stone border, 10px radius, no heavy shadows.
- **Notices:** clay-soft panel with a 4px clay left rule for cautions; pine-soft with a pine rule for confirmations and suggestions; danger panel only when the reader should stop and get a lawyer.
- **Focus:** 3px clay outline, 2px offset, on every interactive element.
- **Voice:** plain, second person, short sentences, no legalese without a definition, cite the O.C.G.A. section when stating a rule, and say "the probate court" rather than "we" when describing what the court does.

## 7. Files and how to rebuild

```
assets/css/tokens.css        tokens (colors, type, spacing, radius); index.html and 404.html load it
assets/fonts/                Fraunces + Atkinson Hyperlegible Next (woff2) and OFL.txt
brand/logo/                  logo and mark SVGs
brand/icons/                 UI icons and sprite
brand/png/                   favicon PNGs, app icons, horizontal logo PNG, og-image.png (1200x630)
brand/index.html             live brand reference page
favicon.svg, favicon.ico, apple-touch-icon.png, site.webmanifest   at the site root
scripts/build_brand.py       regenerates the SVGs (pip install uharfbuzz fonttools brotli)
scripts/render_brand_png.js  regenerates the PNGs (Playwright), then build favicon.ico with ImageMagick
```

When a color changes, change it in `tokens.css`, `scripts/build_brand.py`, and the table above, then rerun both scripts.
