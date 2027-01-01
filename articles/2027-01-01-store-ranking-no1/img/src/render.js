// make-images.py が書いた HTML を PNG にする
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 800 } });
  for (const f of ['fig-rank', 'fig-reel', 'fig-reels', 'eyecatch']) {
    await p.goto('file://' + path.join(__dirname, f + '.html')); await p.evaluate(() => document.fonts.ready);
    await (await p.$('.w')).screenshot({ path: path.join(__dirname, '..', f + '.png') });
  }
  await b.close();
})();
