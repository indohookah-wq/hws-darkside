const { chromium } = require('playwright');
(async () => {
  const dir = process.argv[2];
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  for (const l of ['en','ru','id','fr','zh','ja','ar']) {
    await p.goto('file://' + dir + '/poster-' + l + '.html');
    await p.waitForFunction(() => document.body.dataset.ready === '1');
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(150);
    await p.screenshot({ path: dir + '/out/' + l + '.png' });
  }
  await b.close();
})();
