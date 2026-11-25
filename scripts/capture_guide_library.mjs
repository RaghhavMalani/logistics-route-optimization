import {createRequire} from 'node:module';
import {resolve,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {writeFile} from 'node:fs/promises';
import {capturePages,guideShot} from './guide_capture_helpers.mjs';
const root = resolve(dirname(fileURLToPath(import.meta.url)),'..');
const require = createRequire(resolve(root,'../ui-overhaul/india-portwatch-terminal/package.json'));
const {chromium,expect} = require('@playwright/test');
const browser = await chromium.launch({headless:false});
const errors = [];
const blocked = [];
const rolePages = {
  Company:['/company/fleet','/company/routes','/company/cargo','/company/risk','/company/missions','/company/advisories','/company/global-eye'],
  Port:['/port/traffic','/port/vessels','/port/operations','/port/forecast','/port/weather','/port/global-eye','/port/twin','/port/cargo','/port/decisions','/port/advisories'],
  Vessel:['/vessel/routes','/vessel/ports','/vessel/alerts'],
  Admin:['/admin/global-eye','/admin/ports','/admin/vessels','/admin/companies','/admin/twins','/admin/scenarios','/admin/missions','/admin/model','/admin/learning','/admin/agents','/admin/data','/admin/system','/sources','/research'],
};
try {
  for (const [role,paths] of Object.entries(rolePages)) {
    const context = await browser.newContext({viewport:{width:1440,height:900},reducedMotion:'reduce',serviceWorkers:'block'});
    await context.route('**/*', route => {
      const url = new URL(route.request().url());
      if (!['http:','https:'].includes(url.protocol) || (['127.0.0.1','localhost'].includes(url.hostname) && ['4264','9299'].includes(url.port))) return route.continue();
      blocked.push(url.hostname); return route.abort('internetdisconnected');
    });
    const page = await context.newPage(); page.setDefaultTimeout(20000);
    page.on('pageerror',error => errors.push({role,message:error.message}));
    page.on('response',response => {if(response.status()>=400 && response.url().includes('/api/')) errors.push({role,path:new URL(response.url()).pathname,status:response.status()});});
    await page.goto('http://127.0.0.1:4264/login');
    await page.getByRole('button',{name:role+' demo',exact:true}).click();
    await page.waitForURL('**/'+role.toLowerCase()+'/**');
    await page.waitForTimeout(1800);
    await guideShot(page,role.toLowerCase()+'-home-ready');
    const layers=page.getByRole('button',{name:'Layers and filters',exact:true});
    if(await layers.count()) {await layers.click(); await guideShot(page,role.toLowerCase()+'-layers'); await layers.click();}
    await capturePages(page,paths,role.toLowerCase());
    if(role==='Port') {
      await page.goto('http://127.0.0.1:4264/port/twin');
      await page.getByTestId('twin-compare-toggle').waitFor();
      await page.getByTestId('twin-compare-toggle').click();
      await page.getByTestId('twin-pane-baseline').waitFor();
      await page.waitForTimeout(2500); await guideShot(page,'twin-split');
      await page.getByTestId('twin-comparison').scrollIntoViewIfNeeded();
      await guideShot(page,'twin-split-kpis');
    }
    await context.close();
  }
  const context = await browser.newContext({viewport:{width:1440,height:900},serviceWorkers:'block'});
  await context.route('**/*',route => {const u=new URL(route.request().url());return !['http:','https:'].includes(u.protocol)||['127.0.0.1','localhost'].includes(u.hostname)?route.continue():route.abort('internetdisconnected');});
  const page = await context.newPage();
  await page.goto('http://127.0.0.1:4264/login');
  await page.getByRole('button',{name:'Start the 3-minute demo'}).click();
  await page.waitForTimeout(1500); await guideShot(page,'story-start');
  await context.close();
} finally {
  await browser.close();
  await writeFile(resolve(root,'docs/guide/screenshots/LIBRARY_REPORT.json'),JSON.stringify({origin:'http://127.0.0.1:4264',errors,blocked:[...new Set(blocked)]},null,2));
}
