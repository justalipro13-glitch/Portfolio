// Rend la piste de textes animés en images PNG transparentes (30 i/s).
// usage : node render_overlay.js items.json outdir vertical(0|1)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const [items, out, vert] = [JSON.parse(fs.readFileSync(process.argv[2])), process.argv[3], process.argv[4] === '1'];
  fs.mkdirSync(out, { recursive: true });
  const W = vert ? 1080 : 1920, H = vert ? 1920 : 1080, FPS = 30;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: W, height: H } });
  await page.goto('file://' + path.resolve(__dirname, 'overlay.html'));
  await page.evaluate(async ([it, v]) => { setup(it.items, v); await document.fonts.ready; }, [items, vert]);
  await page.waitForTimeout(500);
  const N = Math.ceil(items.duration * FPS);
  const blank = path.join(out, 'blank.png');
  let lastBlank = null;
  for (let i = 0; i < N; i++) {
    const t = i / FPS;
    const visible = items.items.some(x => t >= x.start - 0.02 && t <= x.end + 0.02);
    const f = path.join(out, String(i).padStart(5, '0') + '.png');
    if (!visible) {
      if (!fs.existsSync(blank)) {
        await page.evaluate(t => render(t), -100);
        await page.screenshot({ path: blank, omitBackground: true });
      }
      fs.copyFileSync(blank, f); continue;
    }
    await page.evaluate(t => render(t), t);
    await page.screenshot({ path: f, omitBackground: true });
  }
  await browser.close();
  console.log('frames', N);
})();
