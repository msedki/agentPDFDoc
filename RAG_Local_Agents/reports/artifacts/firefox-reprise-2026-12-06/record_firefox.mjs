/** Actual Firefox interactions against the isolated diagnostic instance.
 * No route interception, API doubles, injected DOM or replacement model.
 * This records import/readability and honest failures, not native RAG quality.
 */
import {createRequire} from 'node:module';
import {resolve} from 'node:path';
import {mkdirSync,readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const root=process.cwd(),run=resolve(root,'.runtime/qa/reprise-2026-12-06');
const output=resolve(run,'recordings');mkdirSync(output,{recursive:true});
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
const report={created_utc:new Date().toISOString(),browser:browser.version(),
  mode:'real_api_qdrant_missing_ollama',native_i7:false,route_interceptions:0,
  scenarios:[],page_errors:[],external_requests:[],checks:[],network:[],documents:[]};
for(const name of ['w3c-complex-table.pdf','w3c-table-header-row.docx']){
 const bytes=readFileSync(resolve(run,'documents',name));
 report.documents.push({name,bytes:bytes.length,sha256:createHash('sha256').update(bytes).digest('hex')});
}
const pad=(n,w=2)=>String(n).padStart(w,'0');
function stamp(ms){ms=Math.max(0,Math.round(ms));return `${pad(Math.floor(ms/3600000))}:${pad(Math.floor(ms/60000)%60)}:${pad(Math.floor(ms/1000)%60)},${pad(ms%1000,3)}`;}
async function scenario(name,action){
 const context=await browser.newContext({baseURL,viewport:{width:1366,height:768},storageState,
  recordVideo:{dir:resolve(output,'raw'),size:{width:1366,height:768}}});
 const page=await context.newPage(),t0=Date.now(),captions=[];
 const entry={name,status:'running',started_utc:new Date().toISOString(),captions};report.scenarios.push(entry);
 const caption=(text)=>captions.push({start_ms:Date.now()-t0,text});
 page.on('pageerror',e=>report.page_errors.push({scenario:name,message:e.message}));
 page.on('request',req=>{const url=new URL(req.url());if(!['127.0.0.1','localhost'].includes(url.hostname)&&!['blob:','data:'].includes(url.protocol))report.external_requests.push({scenario:name,url:url.origin+url.pathname});});
 page.on('response',res=>{const url=new URL(res.url());report.network.push({scenario:name,method:res.request().method(),path:url.pathname,status:res.status()});});
 try{
  await page.goto('/workspace/');await expect(page.getByRole('heading',{name:'Bibliothèque',exact:true})).toBeVisible();
  await action(page,caption);
  entry.status='passed';
 }catch(error){entry.status='failed';entry.error=String(error).replaceAll(token,'[REDACTED]');throw error;}
 finally{
  entry.duration_ms=Date.now()-t0;
  await page.screenshot({path:resolve(output,`${name}-end.png`)});
  const video=page.video();await context.close();
  if(video)entry.raw_video=await video.path();
  const srt=captions.map((c,i)=>`${i+1}\n${stamp(c.start_ms)} --> ${stamp((captions[i+1]?.start_ms??entry.duration_ms)-40)}\n${c.text}\n`).join('\n');
  writeFileSync(resolve(output,`${name}.srt`),srt);
  writeFileSync(resolve(output,'report.json'),JSON.stringify(report,null,2)+'\n');
 }
}
try{
 await scenario('01-import-lecture',async(page,caption)=>{
  const initial=await page.request.get('/api/v1/library/tree');
  expect((await initial.json()).documents).toHaveLength(0);
  caption('Instance réelle en mode dégradé.\nLe moteur de réponse est indisponible.');await page.waitForTimeout(4200);
  caption('Importer deux documents publics W3C/WAI.\nLes originaux sont conservés sans modification.');
  const chooser=page.waitForEvent('filechooser');await page.getByRole('button',{name:'Importer des documents',exact:true}).click();
  await(await chooser).setFiles(report.documents.map(d=>resolve(run,'documents',d.name)));
  await expect(page.getByRole('button',{name:/^w3c-complex-table\.pdf /})).toBeVisible();
  await page.waitForTimeout(4500);
  report.checks.push({id:'import_two_originals',passed:true});
  caption('Ouvrir le PDF original.\nLe tableau est lisible avant son indexation.');
  await page.getByRole('button',{name:/^w3c-complex-table\.pdf /}).click();
  await expect(page.getByLabel("Page 1 de l'original PDF",{exact:true})).toBeVisible();
  for(const word of ['Blind','Low Vision','Dexterity','Mobility'])await expect(page.locator('.textLayer').first()).toContainText(word);
  await expect(page.getByText(/Original consultable ; son extraction n'est pas encore publiée/)).toBeVisible();
  report.checks.push({id:'original_pdf_table_visible',passed:true,not_extraction_validation:true});
  await page.waitForTimeout(4500);
  caption('Agrandir la lecture et régler le zoom.\nCes actions ne publient aucune extraction.');
  await page.getByRole('button',{name:"Replier l'analyse",exact:true}).click();
  await page.getByRole('button',{name:'Augmenter le zoom',exact:true}).click();
  await page.waitForTimeout(2000);
  await page.getByRole('button',{name:'Réduire le zoom',exact:true}).click();
  await page.mouse.move(800,650);await page.mouse.wheel(0,180);await page.waitForTimeout(2200);
  await page.screenshot({path:resolve(output,'lecture-tableau.png')});
  caption('La rotation concerne uniquement l’affichage.\nLe fichier source reste identique.');
  await page.getByRole('button',{name:'Pivoter de 90 degrés',exact:true}).click();await page.waitForTimeout(2200);
  for(let i=0;i<3;i++)await page.getByRole('button',{name:'Pivoter de 90 degrés',exact:true}).click();
  await page.waitForTimeout(2200);
  report.checks.push({id:'zoom_rotation_original',passed:true});
  caption('Consulter le suivi : l’ingestion est en échec.\nLe contrôle du moteur local est impossible.');
  await page.getByRole('button',{name:/^Suivi,/}).click();
  await expect(page.getByRole('heading',{name:'Suivi des traitements',exact:true})).toBeVisible();
  await expect(page.getByText('Impossible de contrôler le runtime local avant ingestion.',{exact:true}).first()).toBeVisible();
  await page.screenshot({path:resolve(output,'erreur-ingestion.png')});await page.waitForTimeout(5500);
  report.checks.push({id:'ingestion_failure_visible',passed:true,successful_ingestion:false});
  caption('Lire un original ne suffit pas pour l’interroger.\nLa chaîne d’indexation reste à rétablir.');await page.waitForTimeout(4800);
 });
 await scenario('02-perimetre-et-refus',async(page,caption)=>{
  caption('Définir explicitement le document à interroger.\nLe périmètre reste visible dans le panneau Analyse.');
  await page.getByRole('button',{name:/^w3c-complex-table\.pdf /}).click();
  await page.getByRole('checkbox',{name:'Sélectionner w3c-complex-table.pdf',exact:true}).check();
  await page.getByRole('button',{name:'Utiliser ce périmètre',exact:true}).click();
  await expect(page.getByTestId('scope-summary')).toContainText('w3c-complex-table.pdf');await page.waitForTimeout(4500);
  report.checks.push({id:'explicit_document_scope',passed:true});
  const rejected=async(tab,question,name)=>{
    await page.getByRole('tab',{name:tab,exact:true}).click();
    await page.getByRole('textbox',{name:tab==='Recherche'?'Votre recherche':'Votre question',exact:true}).fill(question);
    const endpoint=tab==='Recherche'?'/api/v1/search':'/api/v1/queries';
    const pending=page.waitForResponse(r=>new URL(r.url()).pathname===endpoint&&r.request().method()==='POST');
    await page.getByRole('button',{name:tab==='Recherche'?'Rechercher':'Envoyer',exact:true}).click();
    const response=await pending,body=await response.json();
    expect(response.status()).toBe(409);expect(body.code).toBe('no_document_in_scope');
    await expect(page.getByText("Aucun document demandé n'est indexé et autorisé.",{exact:true})).toBeVisible();
    report.checks.push({id:name,passed:true,http_status:response.status(),code:body.code,question,not_documentary_abstention:true});
    await page.waitForTimeout(4400);
  };
  caption('Rechercher une expression du tableau.\nLe service signale que le document n’est pas indexé.');
  await rejected('Recherche','Blind','search_unindexed_rejected');
  caption('Poser une question simple sur le même périmètre.\nLe refus est explicite ; aucune réponse n’est inventée.');
  await rejected('Question','Combien de participants figurent pour la catégorie Blind ?','simple_question_unindexed_rejected');
  caption('Essayer une demande composée.\nLe refus technique ne prouve pas l’absence des données.');
  await rejected('Question','Pour Blind et Low Vision, comparez les participants et les bulletins terminés, en conservant les catégories.','compound_question_unindexed_rejected');
  await page.screenshot({path:resolve(output,'question-non-indexee.png')});
  caption('Comparer exige deux à quatre documents.\nLes deux fichiers sont sélectionnés explicitement.');
  await page.getByRole('checkbox',{name:'Sélectionner w3c-table-header-row.docx',exact:true}).check();
  await page.getByRole('button',{name:'Utiliser ce périmètre',exact:true}).click();await page.waitForTimeout(3000);
  await rejected('Comparer','Comparez la structure des en-têtes des deux tableaux.','comparison_unindexed_rejected');
  caption('Le mode Critique précise ses limites.\nIl ne constitue pas une revue exhaustive du document.');
  await page.getByRole('tab',{name:'Critique',exact:true}).click();
  await expect(page.getByText(/L'analyse critique porte sur les sources retrouvées/)).toBeVisible();await page.waitForTimeout(4200);
  caption('Retrouver les raccourcis dans Aide.\nÉchap ferme le panneau et rend le focus au bouton.');
  await page.getByRole('button',{name:'Aide',exact:true}).click();
  await expect(page.getByRole('heading',{name:'Raccourcis clavier',exact:true})).toBeVisible();await page.waitForTimeout(4200);
  await page.keyboard.press('Escape');await expect(page.getByRole('button',{name:'Aide',exact:true})).toBeFocused();
  report.checks.push({id:'help_escape_focus',passed:true});
  caption('Ces parcours vérifient les contrôles et les refus.\nLa génération et les citations restent non évaluées.');await page.waitForTimeout(4800);
 });
 const context=await browser.newContext({baseURL,storageState,viewport:{width:1366,height:768}});
 const page=await context.newPage();await page.goto('/workspace/');
 await page.getByRole('button',{name:/^w3c-complex-table\.pdf /}).click();
 await expect(page.getByLabel("Page 1 de l'original PDF",{exact:true})).toBeVisible();
 for(const size of [{width:1366,height:768},{width:1920,height:1080},{width:940,height:760},{width:390,height:844}]){
  await page.setViewportSize(size);await page.waitForTimeout(400);
  expect(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth)).toBe(true);
  await page.screenshot({path:resolve(output,`atelier-${size.width}.png`)});
  report.checks.push({id:`layout_${size.width}`,passed:true,no_horizontal_page_overflow:true});
 }
 await context.close();
 expect(report.page_errors).toEqual([]);expect(report.external_requests).toEqual([]);
 report.status='passed_with_explicit_native_limitations';
}finally{
 await browser.close();report.ended_utc=new Date().toISOString();
 writeFileSync(resolve(output,'report.json'),JSON.stringify(report,null,2)+'\n');
 console.log(JSON.stringify({status:report.status,scenarios:report.scenarios.map(({name,status,duration_ms})=>({name,status,duration_ms})),checks:report.checks,page_errors:report.page_errors,external_requests:report.external_requests},null,2));
}
