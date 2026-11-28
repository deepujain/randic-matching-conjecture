const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || 'playwright');

(async () => {
  const browser = await chromium.launch({ channel: 'chrome', headless: true });
  try {
    const page = await browser.newPage({ viewport: { width: 1120, height: 950 }, deviceScaleFactor: 1 });
    const errors = [];
    page.on('pageerror', error => errors.push(String(error)));
    await page.goto(pathToFileURL(path.join(__dirname, 'index.html')).href);
    if (await page.locator('#rank').textContent() !== '72') throw Error('Initial rank');
    if (await page.locator('#bound').textContent() !== '70.5') throw Error('Initial bound');
    if (await page.locator('circle').count() !== 72) throw Error('Witness drawing size');
    await page.screenshot({ path: path.join(__dirname, 'data/visual-checkpoint.png'), fullPage: true });
    await page.locator('#size').fill('12');
    await page.locator('#size').dispatchEvent('input');
    if (await page.locator('#rank').textContent() !== '288') throw Error('Updated rank');
    if (!(await page.locator('#stronger').textContent()).includes('242² > 2 × 167²')) throw Error('Irrational certificate');
    await page.locator('#size').fill('2');
    await page.locator('#size').dispatchEvent('input');
    if (!(await page.locator('#verdict').textContent()).includes('does not refute')) throw Error('Non-counterexample state');
    await page.setViewportSize({ width: 390, height: 844 });
    if (await page.evaluate(() => document.documentElement.scrollWidth > innerWidth)) throw Error('Mobile overflow');
    if (errors.length) throw Error(errors.join('\n'));
    console.log('Default witness, alternate witness, non-counterexample, exact comparison, drawing size, and mobile layout passed.');
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
