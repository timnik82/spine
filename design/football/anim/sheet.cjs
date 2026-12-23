// Contact sheet of an animated player: node anim/sheet.cjs <file.svg> <out.png> <seconds> [seconds ...]
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [file, out, ...times] = process.argv.slice(2);
  const svg = fs.readFileSync(file, 'utf8');
  const browser = await chromium.launch();
  const size = 520;
  const columns = Math.min(4, times.length);
  const page = await browser.newPage({ viewport: { width: size * columns, height: size * Math.ceil(times.length / columns) } });
  // One page per moment keeps ids and styles from mixing between copies.
  const shots = [];
  for (const time of times) {
    const frame = await browser.newPage({ viewport: { width: size, height: size } });
    await frame.setContent(`<style>body{margin:0;background:#9fb4c4}svg{width:${size}px;height:${size}px;display:block}</style>${svg}`);
    await frame.evaluate((t) => document.getAnimations().forEach((a) => { a.pause(); a.currentTime = t * 1000; }), Number(time));
    await frame.waitForTimeout(120);
    shots.push((await frame.screenshot()).toString('base64'));
    await frame.close();
  }
  await page.setContent(`<style>body{margin:0;display:grid;grid-template-columns:repeat(${columns},${size}px);font:20px Arial}div{position:relative}b{position:absolute;left:8px;top:6px}</style>` + shots.map((s, i) => `<div><img src="data:image/png;base64,${s}"><b>${times[i]} s</b></div>`).join(''));
  await page.screenshot({ path: out });
  await browser.close();
})();
