// make-figs.py が書いた HTML を PNG にする
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
(async () => {
  const dir = __dirname, out = path.join(dir, '..');
  const figs = JSON.parse(fs.readFileSync(path.join(dir, 'figs.json')));
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 800 } });
  for (const f of figs) {
    await p.goto('file://' + path.join(dir, f + '.html')); await p.evaluate(() => document.fonts.ready);
    const el = await p.$('.w'); await el.screenshot({ path: path.join(out, f + '.png') }); console.log(f);
  }
  await b.close();
})();
