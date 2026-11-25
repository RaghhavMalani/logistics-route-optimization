import { mkdir, readFile, writeFile } from 'node:fs/promises';
import { join } from 'node:path';

export const captureRoot = new URL('../docs/guide/screenshots/', import.meta.url);
export const inventory = await readFile(new URL('CAPTURE_INVENTORY.json', captureRoot),'utf8').then(JSON.parse).catch(() => []);

export async function guideShot(page, id) {
  console.log('GUIDE START', id);
  await page.waitForTimeout(650);
  await page.getByText(/^(Loading the fleet|Acquiring port picture|Acquiring fleet picture|Acquiring national picture)$/).waitFor({state:'hidden',timeout:30000}).catch(() => {});
  await page.evaluate(() => Promise.race([document.fonts.ready, new Promise(resolve => setTimeout(resolve,2000))]));
  const record = await page.evaluate(() => {
    const visible = (node) => {
      const rect = node.getBoundingClientRect();
      const style = getComputedStyle(node);
      return rect.width > 0 && rect.height > 0 && style.visibility !== 'hidden' && style.display !== 'none';
    };
    const label = node => (node.getAttribute('aria-label') || node.innerText || node.getAttribute('title') || node.getAttribute('placeholder') || '').replace(/\s+/g, ' ').trim();
    return {
      title: document.title, path: location.pathname + location.search,
      text: document.body.innerText,
      controls: [...document.querySelectorAll('button,a,select,input,summary,[role=tab]')].filter(visible).map(node => ({
        kind: node.getAttribute('role') || node.tagName.toLowerCase(), label: label(node),
        target: node.getAttribute('href'), disabled: Boolean(node.disabled),
        options: node.tagName === 'SELECT' ? [...node.options].map(option => option.text) : undefined,
      })),
    };
  });
  // Number the visible semantic regions; the legend is stored with each figure.
  const callouts = await page.evaluate(() => {
    document.querySelectorAll('[data-guide-pin]').forEach(node => node.remove());
    const candidates = [
      ...document.querySelectorAll('h1,h2,[role=tablist],[role=region],.pw-shell-context,.maplibregl-canvas,main > section,main > div > section'),
    ];
    const used = [];
    const pins = [];
    for (const node of candidates) {
      const r = node.getBoundingClientRect();
      if (r.width < 10 || r.height < 10 || r.bottom < 70 || r.top > innerHeight - 30 || r.right < 40 || r.left > innerWidth - 40) continue;
      const x = Math.min(innerWidth - 24, Math.max(12, r.left + 10));
      const y = Math.min(innerHeight - 24, Math.max(78, r.top + 12));
      if (used.some(p => Math.hypot(p.x - x, p.y - y) < 50)) continue;
      if (pins.length >= 9) break;
      let name = node.getAttribute('aria-label') || document.getElementById(node.getAttribute('aria-labelledby'))?.textContent || (node.tagName === 'CANVAS' ? 'Map: pan, zoom and select' : node.innerText?.split('\n').slice(0, 2).join(' / ')) || 'Workspace region';
      name = name.replace(/\s+/g, ' ').trim().slice(0, 130);
      const n = pins.length + 1;
      const pin = document.createElement('div');
      pin.dataset.guidePin = 'true';
      pin.textContent = String(n);
      Object.assign(pin.style, { position: 'fixed', left: `${x}px`, top: `${y}px`, width: '23px', height: '23px', borderRadius: '50%', background: '#c9461a', border: '2px solid white', color: 'white', boxShadow: '0 1px 5px #332a2260', font: 'bold 12px/19px Arial', textAlign: 'center', zIndex: '2147483647', pointerEvents: 'none' });
      document.body.appendChild(pin);
      used.push({x,y}); pins.push({number:n, label:name, x, y});
    }
    return pins;
  });
  await mkdir(captureRoot, {recursive: true});
  await page.screenshot({path: new URL(`${id}.png`, captureRoot).pathname.replace(/^\/([A-Z]:)/, '$1'), fullPage:false, timeout:20000});
  await page.evaluate(() => document.querySelectorAll('[data-guide-pin]').forEach(node => node.remove()));
  const entry = {id, viewport:page.viewportSize(), callouts, ...record};
  const previous = inventory.findIndex(row => row.id === id);
  if (previous >= 0) inventory[previous] = entry; else inventory.push(entry);
  await writeFile(new URL('CAPTURE_INVENTORY.json', captureRoot), JSON.stringify(inventory,null,2));
  console.log('GUIDE CAPTURE', id, record.path);
}

export async function capturePages(page, paths, prefix) {
  for (const path of paths) {
    await page.goto('http://127.0.0.1:4264' + path, {waitUntil:'domcontentloaded'});
    await page.waitForTimeout(1500);
    await guideShot(page, `${prefix}-${path.split('/').filter(Boolean).join('-')}`);
    // Long pages get viewport-sized continuation figures, not tiny full-page images.
    const height = await page.evaluate(() => document.scrollingElement.scrollHeight);
    for (let y = 740, part = 2; y < Math.min(height, 7000); y += 740, part++) {
      await page.evaluate(scrollY => window.scrollTo(0, scrollY), y);
      await guideShot(page, `${prefix}-${path.split('/').filter(Boolean).join('-')}-${part}`);
    }
  }
}
