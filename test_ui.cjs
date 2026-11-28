const fs = require('node:fs');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const read = name => JSON.parse(fs.readFileSync(path.join(__dirname, 'data', name), 'utf8'));
const extensions = read('extensions-verification.json').witnesses;
const initial = read('verification.json').witnesses.find(w => w.k === 36);
const cases = [
  { key: 'windmill', graph: read('witness-windmill-144-3.json'),
    certificate: extensions.find(w => w.kind === 'windmill'), rank: '145', bound: '144', gap: '1' },
  { key: 'both', graph: read('witness-both_matched-168-8.json'),
    certificate: extensions.find(w => w.kind === 'both_matched'), rank: '176', bound: '88864/507', gap: '368/507' },
  { key: 'initial', graph: read('witness-36.json'),
    certificate: initial, rank: '72', bound: '70.5', gap: '1.5' },
];

function rational(value) {
  const text = String(value);
  if (!/^-?[0-9]+(?:\/[1-9][0-9]*|\.[0-9]+)?$/.test(text)) throw Error('Invalid exact value: ' + text);
  if (text.includes('/')) return text.split('/').map(BigInt);
  if (text.includes('.')) {
    const [whole, tail] = text.split('.');
    return [BigInt(whole + tail), 10n ** BigInt(tail.length)];
  }
  return [BigInt(text), 1n];
}
function sameRational(left, right) {
  const [a, b] = rational(left), [c, d] = rational(right);
  return a * d === c * b;
}

async function checkCase(page, item) {
  await page.locator('#example').selectOption(item.key);
  if (await page.locator('#rank').textContent() !== item.rank) throw Error(item.key + ': rank');
  if (await page.locator('#bound').textContent() !== item.bound) throw Error(item.key + ': bound');
  const verdict = await page.locator('#verdict').textContent();
  const displayedGap = verdict.match(/(?:exactly|exact excess is)\s+([0-9]+(?:[/.][0-9]+)?)/i)?.[1];
  if (!displayedGap || !sameRational(displayedGap, item.gap)) throw Error(item.key + ': displayed gap');
  const drawn = await page.locator('#graph').evaluate(svg => {
    const coordinate = (x, y) => JSON.stringify([Number(x), Number(y)]);
    const vertices = [...svg.querySelectorAll('circle')];
    const labels = new Map(vertices.map((v, i) => [coordinate(v.getAttribute('cx'), v.getAttribute('cy')), i]));
    if (labels.size !== vertices.length) throw Error('Coincident drawn vertices');
    const edges = [...svg.querySelectorAll('line')].map(e => {
      const u = labels.get(coordinate(e.getAttribute('x1'), e.getAttribute('y1')));
      const v = labels.get(coordinate(e.getAttribute('x2'), e.getAttribute('y2')));
      if (u === undefined || v === undefined || u === v) throw Error('Invalid drawn endpoint');
      return [Math.min(u, v), Math.max(u, v)].join(',');
    });
    return { order: vertices.length, edges: edges.sort() };
  });
  const expected = item.graph.edges.map(([u, v]) => [u, v].join(',')).sort();
  if (drawn.order !== item.graph.n || JSON.stringify(drawn.edges) !== JSON.stringify(expected)) {
    throw Error(item.key + ': drawn topology disagrees with saved edge certificate');
  }
  const rank = item.certificate.rank_exact ?? item.certificate.integer_inverse_rank;
  if (String(rank) !== item.rank) throw Error(item.key + ': displayed rank differs from certificate');
  const [rn, rd] = rational(item.certificate.randic_exact);
  const [bn, bd] = rational(await page.locator('#bound').textContent());
  const factor = item.key === 'initial' ? 3n : 4n;
  if (bn * rd !== factor * rn * bd) throw Error(item.key + ': bound differs from exact certificate');
  const values = await page.locator('#values').textContent();
  const displayedR = values.match(/R = ([0-9./]+)/)?.[1];
  if (!displayedR || !sameRational(displayedR, item.certificate.randic_exact)) throw Error(item.key + ': R value');
  const gap = item.certificate.rank_minus_4R ?? item.certificate.rank_minus_three_randic;
  if (!sameRational(item.gap, gap)) throw Error(item.key + ': gap differs from exact certificate');
  if (!await page.locator('#graph').getAttribute('aria-label')) throw Error('Missing graph description');
  if (await page.evaluate(() => document.documentElement.scrollWidth > innerWidth)) throw Error(item.key + ': overflow');
}

(async () => {
  const browser = await chromium.launch({ channel: 'chrome', headless: true });
  try {
    const page = await browser.newPage({ viewport: { width: 1120, height: 1400 }, deviceScaleFactor: 1 });
    const errors = [];
    page.on('pageerror', error => errors.push(String(error)));
    await page.goto(pathToFileURL(path.join(__dirname, 'index.html')).href);
    if (await page.locator('h1').count() !== 1) throw Error('Duplicate heading');
    if (!(await page.locator('.formula').textContent()).includes('≤ 2 ·')) throw Error('Uniform theorem');
    if (!(await page.locator('footer').textContent()).includes('Weighted edge certificates')) throw Error('Proof description');
    for (const item of cases) await checkCase(page, item);
    await checkCase(page, cases[0]);
    await page.locator('body').screenshot({ path: path.join(__dirname, 'data/visual-checkpoint.png') });
    await page.setViewportSize({ width: 390, height: 844 });
    for (const item of cases) await checkCase(page, item);
    if (errors.length) throw Error(errors.join('\n'));
    console.log('All three drawings match saved edge lists; exact displays, switching and every mobile case passed.');
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
