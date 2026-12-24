// onepager.html を A4 1枚の PDF にする
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + path.join(__dirname, 'onepager.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const out = path.join(__dirname, '..', '..', 'sauna-statistics.pdf');
  await p.pdf({ path: out, format: 'A4', printBackground: true, pageRanges: '1' });
  const el = await p.$('.p'); const box = await el.boundingBox();
  const over = await p.evaluate(() => { const e = document.querySelector('.p'); return e.scrollHeight - e.clientHeight; });
  console.log(out, 'overflow px:', over); await b.close();
})();
