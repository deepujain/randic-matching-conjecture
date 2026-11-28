const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || 'playwright');

(async () => {
  const browser = await chromium.launch({ channel: 'chrome', headless: true });
  try {
    const page = await browser.newPage({ viewport: { width: 1120, height: 1400 }, deviceScaleFactor: 1 });
    const errors = [];
    page.on('pageerror', error => errors.push(String(error)));
    await page.goto(pathToFileURL(path.join(__dirname, 'index.html')).href);
    if (await page.locator('#rank').textContent() !== '145') throw Error('Initial rank');
    if (await page.locator('#bound').textContent() !== '144') throw Error('Initial bound');
    if (await page.locator('circle').count() !== 147) throw Error('Witness drawing size');
    if (await page.locator('line').count() !== 504) throw Error('Witness edge count');
    if (!(await page.locator('.formula').textContent()).includes('≤ 2 ·')) throw Error('Constant-one theorem banner');
    if (await page.locator('h1').count() !== 1) throw Error('Duplicate heading');
    if (!(await page.locator('footer').textContent()).includes('Weighted edge certificates')) throw Error('Final proof description');
    await page.locator('body').screenshot({ path: path.join(__dirname, 'data/visual-checkpoint.png') });
    await page.locator('#example').selectOption('both');
    if (await page.locator('#rank').textContent() !== '176') throw Error('Updated rank');
    if (!(await page.locator('#verdict').textContent()).includes('368/507')) throw Error('Exact comparison');
    if (await page.locator('circle').count() !== 176 || await page.locator('line').count() !== 1432) throw Error('Nonsingular graph drawing');
    await page.locator('#example').selectOption('initial');
    if (await page.locator('#rank').textContent() !== '72') throw Error('Historical witness');
    if (await page.locator('circle').count() !== 72 || await page.locator('line').count() !== 666) throw Error('Historical graph drawing');
    await page.setViewportSize({ width: 390, height: 844 });
    if (await page.evaluate(() => document.documentElement.scrollWidth > innerWidth)) throw Error('Mobile overflow');
    if (errors.length) throw Error(errors.join('\n'));
    console.log('Three exact witness values, every drawn vertex/edge count, switching behavior, and mobile layout passed.');
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
