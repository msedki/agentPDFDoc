/** Follow-up of the observed clipped status message, using real API services. */
import {createRequire} from 'node:module';
import {resolve} from 'node:path';
import {readFileSync,writeFileSync} from 'node:fs';
const root=process.cwd(),run=resolve(root,'.runtime/qa/reprise-2026-12-06/mobile-followup');
const require=createRequire(resolve(root,'apps/web/package.json'));
const {firefox,request,expect}=require('@playwright/test');
const baseURL='http://127.0.0.1:18875';
const token=readFileSync(resolve(run,'instance/control/admin-token'),'ascii').trim();
const login=await request.newContext({baseURL});
const link=await login.post('/api/v1/admin/session-links',{headers:{'X-RAG-Control-Token':token}});
if(link.status()!==200)throw new Error(`Session link refused: ${link.status()}`);
const opened=await login.get((await link.json()).path,{maxRedirects:0});
if(opened.status()!==303)throw new Error(`Session refused: ${opened.status()}`);
const storageState=await login.storageState();await login.dispose();
const browser=await firefox.launch({headless:true});
const context=await browser.newContext({baseURL,viewport:{width:1366,height:768},storageState});
const page=await context.newPage();
const report={started_utc:new Date().toISOString(),browser:browser.version(),route_interceptions:0,page_errors:[],external_requests:[],checks:[]};
page.on('pageerror',error=>report.page_errors.push(error.message));
page.on('request',req=>{const url=new URL(req.url());if(!['127.0.0.1','localhost'].includes(url.hostname)&&!['blob:','data:'].includes(url.protocol))report.external_requests.push(url.origin+url.pathname);});
try {
  await page.goto('/workspace/');
  await expect(page.getByRole('heading',{name:'Bibliothèque',exact:true})).toBeVisible();
  const initial=await page.request.get('/api/v1/library/tree');
  expect((await initial.json()).documents).toHaveLength(0);
  const chooser=page.waitForEvent('filechooser');
  await page.getByRole('button',{name:'Importer des documents',exact:true}).click();
  await(await chooser).setFiles(['w3c-complex-table.pdf','w3c-table-header-row.docx'].map(name=>resolve(root,'docs/assets/demos/2026-12-06/documents',name)));
  await expect(page.getByRole('button',{name:/^w3c-complex-table\.pdf /})).toBeVisible();
  await page.getByRole('button',{name:/^w3c-complex-table\.pdf /}).click();
  await expect(page.getByLabel("Page 1 de l'original PDF",{exact:true})).toBeVisible();
  const canvas=page.getByLabel("Page 1 de l'original PDF",{exact:true});
  const dimensions=()=>canvas.evaluate(el=>({width:el.width,height:el.height}));
  await expect.poll(async()=>{const d=await dimensions();return d.height>d.width&&d.width>0;}).toBe(true);
  const before=await dimensions();
  await page.getByRole('button',{name:'Augmenter le zoom',exact:true}).click();
  await expect(page.locator('.zoom-label')).toHaveText('125 %');
  await expect.poll(async()=>(await dimensions()).width).toBeGreaterThan(before.width*1.2);
  const zoomed=await dimensions();
  await page.getByRole('button',{name:'Réduire le zoom',exact:true}).click();
  await expect(page.locator('.zoom-label')).toHaveText('100 %');
  const rotate=page.getByRole('button',{name:'Pivoter de 90 degrés',exact:true});
  await rotate.click();await expect(rotate).toHaveAttribute('title','Rotation 90°');
  await expect.poll(async()=>{const d=await dimensions();return d.width>d.height;}).toBe(true);
  const rotated=await dimensions();
  for(let i=0;i<3;i++)await rotate.click();
  await expect(rotate).toHaveAttribute('title','Rotation 0°');
  await expect.poll(async()=>{const d=await dimensions();return d.height>d.width;}).toBe(true);
  report.zoom_and_rotation={passed:true,before,zoomed,rotated,restored:await dimensions()};
  const notice=page.locator('.readiness-notice');
  await expect(notice).toContainText("l'état est relu toutes les 10 secondes.");
  for(const [width,height] of [[1366,768],[1920,1080],[940,760],[390,844],[320,640]]){
    await page.setViewportSize({width,height});
    await expect(notice).toBeVisible();
    const measured=await notice.evaluate(el=>({client_height:el.clientHeight,scroll_height:el.scrollHeight,client_width:el.clientWidth,scroll_width:el.scrollWidth,document_width:document.documentElement.clientWidth,document_scroll_width:document.documentElement.scrollWidth,text:el.textContent}));
    expect(measured.scroll_height).toBeLessThanOrEqual(measured.client_height+1);
    expect(measured.scroll_width).toBeLessThanOrEqual(measured.client_width+1);
    expect(measured.document_scroll_width).toBeLessThanOrEqual(width+1);
    const screenshot=resolve(run,`atelier-${width}-corrige.png`);
    await page.screenshot({path:screenshot});
    report.checks.push({width,height,passed:true,...measured,screenshot:screenshot.slice(root.length+1)});
  }
  expect(report.page_errors).toEqual([]);expect(report.external_requests).toEqual([]);
  report.status='passed';
} catch(error) {report.status='failed';report.error=String(error).replaceAll(token,'[REDACTED]');throw error;}
finally {report.ended_utc=new Date().toISOString();writeFileSync(resolve(run,'report.json'),JSON.stringify(report,null,2)+'\n');await context.close();await browser.close();}
