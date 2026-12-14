// HTML -> PDF (넘치는 칸은 글자를 조금씩 줄여서 맞춤)
const { chromium } = require('playwright');
(async () => {
  const [, , dir, ...levels] = process.argv;
  const browser = await chromium.launch();
  for (const lv of levels) {
    const page = await browser.newPage();
    await page.goto('file://' + dir + '/' + lv + '.html');
    await page.evaluateHandle('document.fonts.ready');
    const report = await page.evaluate(() => {
      const bad = [];
      const over = el => el.scrollHeight > el.clientHeight + 1;
      document.querySelectorAll('.cell').forEach((c, i) => {
        let fs = 9.6, q = c.querySelector('.q');
        const fg = c.querySelector('.fig'), ft = c.querySelector('.ftab');
        let sc = 1;
        while (over(c) && sc > 0.7) { sc -= 0.05; if (fg) fg.style.zoom = sc; if (ft) ft.style.zoom = sc; }
        while (over(c) && fs > 7.6) { fs -= 0.3; q.style.fontSize = fs + 'pt'; q.style.lineHeight = '1.4'; }
        if (over(c)) bad.push('cell ' + i + ': ' + q.textContent.slice(0, 30));
      });
      document.querySelectorAll('.ablk').forEach((b, i) => {
        let fs = 7, t = b.querySelector('.atab');
        while (over(b) && fs > 5.6) { fs -= 0.2; t.style.fontSize = fs + 'pt'; }
        if (over(b)) bad.push('ans ' + i);
      });
      const pages = document.querySelectorAll('.page').length;
      return { bad, pages };
    });
    console.log(lv, JSON.stringify(report));
    await page.pdf({ path: dir + '/' + lv + '.pdf', format: 'A4', printBackground: true, preferCSSPageSize: true });
    await page.close();
  }
  await browser.close();
})();
