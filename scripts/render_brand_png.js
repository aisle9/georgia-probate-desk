// Render PNG brand assets from the SVGs made by scripts/build_brand.py.
// Run from the repo root:  node scripts/render_brand_png.js
// Needs Playwright with Chromium. Then build favicon.ico with ImageMagick:
//   convert brand/png/favicon-16.png brand/png/favicon-32.png brand/png/favicon-48.png favicon.ico
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
const read = (p) => fs.readFileSync(path.join(ROOT, p), 'utf8');
const fontUrl = (f) => 'file://' + path.join(ROOT, 'assets/fonts', f);

const jobs = [
  // [output, width, height, svg file]
  ['brand/png/favicon-16.png', 16, 16, 'brand/logo/gpf-mark-small.svg'],
  ['brand/png/favicon-32.png', 32, 32, 'brand/logo/gpf-mark-small.svg'],
  ['brand/png/favicon-48.png', 48, 48, 'brand/logo/gpf-mark-small.svg'],
  ['apple-touch-icon.png', 180, 180, 'brand/logo/gpf-mark-square.svg'],
  ['brand/png/icon-192.png', 192, 192, 'brand/logo/gpf-mark.svg'],
  ['brand/png/icon-512.png', 512, 512, 'brand/logo/gpf-mark.svg'],
  ['brand/png/icon-maskable-512.png', 512, 512, 'brand/logo/gpf-mark-square.svg'],
  ['brand/png/gpf-logo-horizontal-color.png', 1191, 192, 'brand/logo/gpf-logo-horizontal-color.svg'],
];

const ogHtml = `<!DOCTYPE html><html><head><style>
@font-face{font-family:F;src:url(${fontUrl('fraunces-latin.woff2')});font-weight:100 900}
@font-face{font-family:A;src:url(${fontUrl('atkinson-next-latin.woff2')});font-weight:200 800}
html,body{margin:0;width:1200px;height:630px}
body{background:#FAF8F3;font-family:A,sans-serif;color:#1C2421;display:flex;flex-direction:column;justify-content:space-between;padding:72px 80px 56px;box-sizing:border-box;border-top:14px solid #1F4D3F}
.logo{height:84px;align-self:flex-start}
h1{font-family:F,serif;font-weight:600;font-size:64px;line-height:1.08;margin:0;letter-spacing:-.01em;max-width:18ch}
h1 em{font-style:normal;color:#9C4A22}
.foot{display:flex;justify-content:space-between;align-items:flex-end;font-size:22px;color:#55605B}
.foot b{color:#1F4D3F}
</style></head><body>
<img class="logo" src="file://${path.join(ROOT, 'brand/logo/gpf-logo-horizontal-color.svg')}">
<h1>Plain-language help with <em>Georgia probate</em> forms</h1>
<div class="foot"><span>Estates · Year's Support · Guardianship · Conservatorship</span><b>georgiaprobateforms.com</b></div>
</body></html>`;

(async () => {
  const browser = await chromium.launch();
  fs.mkdirSync(path.join(ROOT, 'brand/png'), { recursive: true });
  for (const [out, w, h, svg] of jobs) {
    const page = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    const src = read(svg).replace(/width="\d+" height="\d+"/, `width="${w}" height="${h}"`);
    await page.setContent(`<html><body style="margin:0;background:transparent">${src}</body></html>`);
    await page.screenshot({ path: path.join(ROOT, out), omitBackground: true, clip: { x: 0, y: 0, width: w, height: h } });
    await page.close();
    console.log('wrote', out);
  }
  const og = await browser.newPage({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 1 });
  fs.writeFileSync('/tmp/gpf-og.html', ogHtml);
  await og.goto('file:///tmp/gpf-og.html');
  await og.waitForTimeout(300);
  await og.screenshot({ path: path.join(ROOT, 'brand/png/og-image.png') });
  console.log('wrote brand/png/og-image.png');
  await browser.close();
})();
