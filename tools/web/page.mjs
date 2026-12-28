import { chromium } from 'playwright';
import { AxeBuilder } from '@axe-core/playwright';
import { mkdirSync } from 'node:fs';
const [url, out] = process.argv.slice(2); mkdirSync(out, { recursive: true });
const b = await chromium.launch(); let bad = 0;
try {
  for (const [name, width, height] of [['phone', 390, 844], ['small', 320, 640], ['desktop', 1440, 900]]) {
    const p = await (await b.newContext({ viewport: { width, height } })).newPage(); const errs = [];
    p.on('console', m => m.type() === 'error' && errs.push(m.text())); p.on('pageerror', e => errs.push(String(e)));
    const r = await p.goto(url, { waitUntil: 'load', timeout: 30000 }); await p.waitForTimeout(800);
    if (r && r.status() >= 400) { bad++; console.log(`HTTP ${r.status()}`); }
    await p.screenshot({ path: `${out}/${name}.png`, fullPage: true });
    const wide = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    console.log(`${name}: ${errs.length} console errors${wide > 1 ? `, scrolls sideways by ${wide}px` : ''}`); errs.slice(0, 5).forEach(e => console.log('  ', e.slice(0, 200)));
    bad += errs.length + (wide > 1);
    if (name === 'phone') {
      const { violations } = await new AxeBuilder({ page: p }).analyze(); bad += violations.length;
      console.log(`accessibility: ${violations.length} problems`); violations.forEach(v => console.log(`   ${v.impact} ${v.id}: ${v.help} (${v.nodes.length}) ${v.nodes[0].target}`));
      console.log('seo:', JSON.stringify(await p.evaluate(() => ({ title: document.title, description: document.querySelector('meta[name=description]')?.content ?? null, h1: document.querySelectorAll('h1').length, canonical: document.querySelector('link[rel=canonical]')?.href ?? null, noindex: !!document.querySelector('meta[name=robots][content*=noindex]'), imagesWithoutAlt: document.querySelectorAll('img:not([alt])').length }))));
    }
  }
} finally { await b.close(); }
process.exit(bad ? 1 : 0);
