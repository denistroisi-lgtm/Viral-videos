// Rendert buch.html zu PDF und optional Vorschaubilder einzelner Seiten.
// Aufruf: node render.js [ausgabe.pdf] [--shots 1,2,3 --shotdir pfad]
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const args = process.argv.slice(2);
  const pdf = args[0] && !args[0].startsWith('--') ? args[0] : path.join(__dirname, 'Lotti_Pupsi_und_die_sieben_Funkelschluessel.pdf');
  const si = args.indexOf('--shots');
  const shots = si >= 0 ? args[si + 1].split(',').map(Number) : [];
  const di = args.indexOf('--shotdir');
  const shotdir = di >= 0 ? args[di + 1] : __dirname;

  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 800, height: 800 } });
  await page.goto('file://' + path.join(__dirname, 'buch.html'));
  await page.waitForSelector('body[data-fertig="1"]');
  const info = await page.evaluate(() => {
    const zuViel = [];
    document.querySelectorAll('.fit').forEach(el => {
      if (el.scrollHeight > el.clientHeight + 1) zuViel.push(el.closest('section').id);
    });
    // Text, der in die Deko-Figur ragt
    const kollision = [];
    document.querySelectorAll('section.text').forEach(sec => {
      const f = sec.querySelector('.fliess'), d = sec.querySelector('.deko');
      const ps = f.querySelectorAll('p'); const last = ps[ps.length - 1];
      if (last && last.getBoundingClientRect().bottom > d.getBoundingClientRect().top + 4) kollision.push(sec.id);
    });
    return { seiten: document.querySelectorAll('section.page').length, angepasst: window.__angepasst, zuViel, kollision };
  });
  console.log(JSON.stringify(info));
  for (const n of shots) {
    const el = await page.$('#s' + n);
    await el.screenshot({ path: path.join(shotdir, `seite_${String(n).padStart(3, '0')}.png`) });
  }
  if (!args.includes('--nopdf')) {
    await page.pdf({ path: pdf, preferCSSPageSize: true, printBackground: true });
    console.log('PDF:', pdf);
  }
  await browser.close();
})();
