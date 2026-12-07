/** Real Firefox / actual API journey. No route interception, substituted model,
 * injected DOM, direct product-state write, or benchmark oracle.
 * The Python owner supplies a fresh bound /tmp instance and owns this process.
 */
import {createRequire} from 'node:module';
import {resolve, dirname, basename} from 'node:path';
import {mkdirSync, readFileSync, writeFileSync, realpathSync, statSync} from 'node:fs';
import {createHash} from 'node:crypto';

const root = process.cwd();
const args = process.argv.slice(2);
if (args.length !== 4 || args[0] !== '--output' || args[2] !== '--base-url') throw new Error('Explicit owned output and origin required');
const output = resolve(args[1]), baseURL = args[3];
if (dirname(output) !== '/tmp' || !basename(output).startsWith('agentpdfdoc-firefox-') || realpathSync(output) !== output) throw new Error('Unowned output');
if (baseURL !== 'http://127.0.0.1:18885') throw new Error('Unexpected isolated origin');
const state = JSON.parse(readFileSync(resolve(output, 'state.json'), 'utf8'));
if (state.output !== output || state.schema_version !== 1) throw new Error('Instance binding differs');
const recordings = resolve(output, 'private/recordings');
mkdirSync(recordings, {mode: 0o700});
const require = createRequire(resolve(root, 'apps/web/package.json'));
const {firefox, request, expect} = require('@playwright/test');
const packageVersion = require('@playwright/test/package.json').version;
if (packageVersion !== '1.63.0') throw new Error('Playwright differs from the published web lock');
const documentPath = resolve(root, 'docs/assets/demos/2026-12-06/documents/w3c-table-header-row.docx');
const documentBytes = readFileSync(documentPath);
const documentHash = createHash('sha256').update(documentBytes).digest('hex');
if (documentHash !== state.source.sha256 || documentBytes.length !== state.source.bytes) throw new Error('Authorized source changed');
const token = readFileSync(resolve(output, 'private/instance/control/admin-token'), 'ascii').trim();
const profileHash = createHash('sha256').update(readFileSync(resolve(output, 'private/profile.yaml'))).digest('hex');
const startup = JSON.parse(readFileSync(resolve(output, 'runtime-start.json'), 'utf8'));
if (profileHash !== startup.profile_sha256) throw new Error('Runtime profile changed');
const report = {
  schema_version: 1, started_utc: new Date().toISOString(), commit: state.identity.commit,
  completed: false, browser: null, playwright: packageVersion, node: process.version,
  source: state.source, route_interceptions: 0, dom_injections: 0, replacement_models: 0,
  queries: [], checks: [], network: [], page_errors: [], external_requests: [], captions: [],
  registered_answer_citation_opened: false,
  documentary_judgment: 'Unreviewed. Status, answer text and limitations are observed verbatim.',
};
const save = () => writeFileSync(resolve(recordings, 'browser.json'), JSON.stringify(report, null, 2) + '\n', {mode: 0o600});
const pause = ms => new Promise(done => setTimeout(done, ms));
const MAX_BODY = 4 * 1024 * 1024;
async function jsonResponse(response, expected = 200) {
  expect(response.status()).toBe(expected);
  const bytes = await response.body();
  if (bytes.length > MAX_BODY) throw new Error('Observed API response exceeds capture quota');
  return JSON.parse(bytes.toString('utf8'));
}
function parseEvents(text) {
  return text.split(/\r?\n\r?\n/).flatMap(block => {
    const lines = block.split(/\r?\n/);
    const type = lines.find(line => line.startsWith('event:'))?.slice(6).trim();
    const data = lines.filter(line => line.startsWith('data:')).map(line => line.slice(5).replace(/^ /, '')).join('\n');
    if (!type || !data) return [];
    return [{type, id: lines.find(line => line.startsWith('id:'))?.slice(3).trim(), data: JSON.parse(data)}];
  });
}
const pad = (value, width = 2) => String(value).padStart(width, '0');
function stamp(ms) {
  ms = Math.max(0, Math.round(ms));
  return `${pad(Math.floor(ms / 3600000))}:${pad(Math.floor(ms / 60000) % 60)}:${pad(Math.floor(ms / 1000) % 60)},${pad(ms % 1000, 3)}`;
}
const sessionSecrets = [token];
const safeError = error => sessionSecrets.reduce((value, secret) => secret ? value.replaceAll(secret, '[REDACTED]') : value, String(error))
  .replace(/(session-links?\/|session\/open\?token=)[^\s"']+/g, '$1[REDACTED]')
  .replace(/\b(cookie|set-cookie|authorization|x-rag-control-token|x-csrf-token)\s*:[^\r\n]*/gi, '$1: [REDACTED]');
let browser, context, page, video, activeQuery, csrfToken;
let started = Date.now();
const caption = text => report.captions.push({start_ms: Date.now() - started, text});
const check = (name, evidence = {}) => { report.checks.push({name, ...evidence}); save(); };
const screenshot = async name => { await page.screenshot({path: resolve(recordings, name), fullPage: false}); };
async function choosePriority(mode) {
  const label = mode === 'ingestion' ? 'Priorité aux imports' : 'Priorité aux questions';
  await page.getByRole('button', {name: 'Suivi', exact: false}).click();
  const changed = page.waitForResponse(response => response.request().method() === 'POST' && new URL(response.url()).pathname === '/api/v1/runtime/mode');
  await page.getByRole('button', {name: label, exact: true}).click();
  expect((await changed).status()).toBe(200);
  await expect(page.getByRole('button', {name: label, exact: true})).toHaveAttribute('aria-pressed', 'true');
  await page.getByRole('button', {name: 'Fermer le suivi', exact: true}).click();
}
const queryTerminal = value => !['queued', 'running'].includes(value.state);
async function question(label, text, imageName) {
  caption(`${label}\nLa réponse et ses limites seront conservées telles qu’affichées.`);
  await page.getByRole('tab', {name: 'Question', exact: true}).click();
  await page.getByRole('textbox', {name: 'Votre question', exact: true}).fill(text);
  await pause(2600);
  const created = page.waitForResponse(response => response.request().method() === 'POST' && new URL(response.url()).pathname === '/api/v1/queries');
  await page.getByRole('button', {name: 'Envoyer', exact: true}).click();
  const response = await created;
  const body = await jsonResponse(response, 202);
  expect(response.request().postDataJSON().mode).toBe('question');
  expect(response.request().postDataJSON().scope).toEqual(report.scope);
  activeQuery = body.query_id;
  const entry = {label, question: text, query_id: body.query_id, created: body, request: response.request().postDataJSON()};
  report.queries.push(entry); save();
  const deadline = Date.now() + 600000;
  while (true) {
    entry.run = await jsonResponse(await page.request.get(`/api/v1/queries/${body.query_id}`));
    if (queryTerminal(entry.run)) break;
    if (Date.now() >= deadline) {
      entry.harness_timeout = true; save();
      throw new Error('Observed question exceeded the recording deadline');
    }
    await pause(1500);
  }
  activeQuery = null;
  const replay = await page.request.get(`/api/v1/queries/${body.query_id}/events?after=0`, {timeout: 15000});
  expect(replay.status()).toBe(200);
  const bytes = await replay.body();
  if (bytes.length > MAX_BODY) throw new Error('SSE capture quota exceeded');
  entry.events = parseEvents(bytes.toString('utf8'));
  entry.done = entry.events.filter(event => event.type === 'done').at(-1)?.data ?? null;
  entry.terminal = entry.events.filter(event => ['done', 'error', 'cancelled'].includes(event.type)).at(-1) ?? null;
  const turn = page.locator(`[data-testid="query-turn"][data-query-id="${body.query_id}"]`);
  await expect(turn).toBeVisible();
  await expect(page.getByRole('button', {name: 'Annuler', exact: true})).toHaveCount(0, {timeout: 15000});
  entry.visible_text = await turn.innerText();
  const citations = turn.locator('.answer-text .inline-citation');
  entry.shown_answer_citations = (await citations.allInnerTexts()).map(value => value.trim());
  entry.registered_answer_citations = (entry.done?.citations ?? []).map(item => item.source_id);
  for (const id of entry.shown_answer_citations) expect(entry.registered_answer_citations).toContain(id);
  caption(`${label} : état observé « ${entry.run.state} ».\nLe statut du service ne remplace pas la vérification documentaire.`);
  await turn.locator('.question-message').scrollIntoViewIfNeeded();
  await screenshot(imageName); await pause(4500);
  const panel = await page.locator('.analysis-history').boundingBox();
  const answer = await turn.locator('.answer-text').count() ? await turn.locator('.answer-text').boundingBox() : null;
  if (panel && answer) {
    // Read geometry only; scrolling is a real mouse action, never a DOM write.
    const step = Math.max(120, Math.floor(panel.height * 0.65));
    entry.answer_scroll_steps = Math.min(16, Math.ceil(answer.height / step) + 1);
    entry.answer_scroll_bounded = Math.ceil(answer.height / step) + 1 > 16;
    await page.mouse.move(panel.x + panel.width / 2, panel.y + panel.height / 2);
    for (let index = 0; index < entry.answer_scroll_steps; index++) {
      await page.mouse.wheel(0, step); await pause(3000);
    }
  }
  save();
  return entry;
}
function navigationIdentity() {
  const url = new URL(page.url());
  return Object.fromEntries(['document', 'version', 'format', 'unit', 'revision', 'citation_query', 'citation_source'].map(key => [key, url.searchParams.get(key)]));
}
try {
  // Administrative session exchange only. The token/link/cookies are neither
  // recorded in the video nor written into public evidence or storageState.
  const login = await request.newContext({baseURL});
  let storageState;
  try {
    const link = await jsonResponse(await login.post('/api/v1/admin/session-links', {headers: {'X-RAG-Control-Token': token}}));
    const opened = await login.get(link.path, {maxRedirects: 0});
    expect(opened.status()).toBe(303);
    storageState = await login.storageState();
    sessionSecrets.push(...storageState.cookies.map(cookie => cookie.value));
    csrfToken = storageState.cookies.find(cookie => cookie.name === 'rag_csrf')?.value;
    if (!csrfToken) throw new Error('Development CSRF session cookie is absent');
  } finally { await login.dispose(); }
  browser = await firefox.launch({headless: true});
  report.browser = browser.version();
  context = await browser.newContext({baseURL, viewport: {width: 1366, height: 768}, storageState,
    locale: 'fr-FR', recordVideo: {dir: resolve(recordings, 'raw'), size: {width: 1366, height: 768}}});
  context.setDefaultTimeout(30000);
  context.setDefaultNavigationTimeout(45000);
  started = Date.now();
  page = await context.newPage();
  video = page.video();
  page.on('pageerror', error => { if (report.page_errors.length < 100) report.page_errors.push(safeError(error)); });
  page.on('request', item => {
    const url = new URL(item.url());
    if (!['data:', 'blob:'].includes(url.protocol) && url.origin !== baseURL && report.external_requests.length < 100)
      report.external_requests.push({origin: url.origin, path: url.pathname});
  });
  page.on('response', item => {
    if (report.network.length < 2000) report.network.push({method: item.request().method(), path: new URL(item.url()).pathname, status: item.status()});
    else report.network_truncated = true;
  });
  await page.goto('/workspace/');
  await expect(page.getByRole('heading', {name: 'Bibliothèque', exact: true})).toBeVisible();
  const initial = await jsonResponse(await page.request.get('/api/v1/library/tree'));
  expect(initial.documents).toEqual([]);
  report.diagnostics_before = await jsonResponse(await page.request.get('/api/v1/diagnostics'));
  caption('Firefox réel et bibliothèque neuve.\nUn seul document public W3C/WAI, conservé sans modification.');
  await screenshot('01-library.png'); await pause(4000);
  await choosePriority('ingestion');
  caption('Importer le DOCX original et suivre son traitement.\nL’index doit être publié avant toute interrogation.');
  const chooser = page.waitForEvent('filechooser');
  const imported = page.waitForResponse(response => response.request().method() === 'POST' && new URL(response.url()).pathname === '/api/v1/documents/import');
  await page.getByRole('button', {name: 'Importer des documents', exact: true}).click();
  await (await chooser).setFiles(documentPath);
  report.import = await jsonResponse(await imported, 202); save();
  expect(report.import.imports).toHaveLength(1);
  expect(report.import.errors ?? []).toEqual([]);
  const binding = report.import.imports[0];
  await page.getByRole('button', {name: 'Suivi', exact: false}).click();
  const deadline = Date.now() + 540000;
  while (true) {
    const jobs = await jsonResponse(await page.request.get('/api/v1/jobs'));
    report.job = jobs.jobs.find(item => item.id === binding.job_id);
    if (!report.job) throw new Error('Exact imported job is absent');
    if (['ready', 'ready_partial', 'error', 'cancelled', 'paused'].includes(report.job.state)) break;
    if (Date.now() >= deadline) throw new Error('Ingestion deadline; no automatic resume or budget increase');
    await pause(2000);
  }
  save();
  expect(['ready', 'ready_partial']).toContain(report.job.state);
  caption(`Traitement observé : ${report.job.state}.\nLa couverture et les avertissements restent ceux du service.`);
  await pause(4000);
  await page.getByRole('button', {name: 'Fermer le suivi', exact: true}).click();
  report.document = await jsonResponse(await page.request.get(`/api/v1/documents/${binding.document_id}`));
  const version = report.document.versions.find(item => item.id === binding.version_id);
  expect(version.sha256).toBe(documentHash); expect(version.format).toBe('docx'); expect(version.page_count).toBeNull();
  expect(report.document.active_generation_id).toBeTruthy();
  report.representation = await jsonResponse(await page.request.get(`/api/v1/versions/${binding.version_id}/representation?cursor=0&limit=50`));
  expect(report.representation.version_id).toBe(binding.version_id);
  const unit = report.representation.units.find(item => item.part === 'word/document.xml');
  expect(unit).toBeTruthy(); expect(report.representation.extraction_revision_id).toBeTruthy();
  const original = await page.request.get(`/api/v1/versions/${binding.version_id}/file`);
  expect(original.status()).toBe(200);
  report.imported_original_sha256 = createHash('sha256').update(await original.body()).digest('hex');
  expect(report.imported_original_sha256).toBe(documentHash);
  check('actual_original_and_published_generation', {document_id: binding.document_id, version_id: binding.version_id,
    generation_id: report.document.active_generation_id, extraction_revision_id: report.representation.extraction_revision_id});
  await choosePriority('interactive');
  await page.getByRole('navigation', {name: 'Arborescence documentaire', exact: true})
    .getByRole('button', {name: /^w3c-table-header-row\.docx /}).click();
  await expect(page.getByTestId('office-reader')).toBeVisible();
  await expect(page.locator('.office-table-block table').first()).toBeVisible();
  await screenshot('02-source.png'); await pause(4500);
  await page.getByRole('checkbox', {name: 'Sélectionner w3c-table-header-row.docx', exact: true}).check();
  await page.getByRole('button', {name: 'Utiliser ce périmètre', exact: true}).click();
  await expect(page.getByTestId('scope-summary')).toContainText('w3c-table-header-row.docx');
  report.scope = {kind: 'documents', documentIds: [binding.document_id]};
  caption('Rechercher « Elm Street » dans le document sélectionné.\nLa recherche utilise l’index réel et conserve les localisateurs.');
  await page.getByRole('tab', {name: 'Recherche', exact: true}).click();
  await page.getByRole('textbox', {name: 'Votre recherche', exact: true}).fill('Elm Street');
  const searched = page.waitForResponse(response => response.request().method() === 'POST' && new URL(response.url()).pathname === '/api/v1/search');
  await page.getByRole('button', {name: 'Rechercher', exact: true}).click();
  const searchResponse = await searched;
  expect(searchResponse.request().postDataJSON().scope).toEqual(report.scope);
  report.search = await jsonResponse(searchResponse);
  await expect(page.getByTestId('source-card').first()).toBeVisible();
  await screenshot('03-search.png'); await pause(5000);
  const simple = await question('Question simple', 'Que présente ce tableau et quels sont ses en-têtes ? Citez le document.', '04-simple.png');
  const compound = await question('Question composée', 'Pour Elm Street et Spruce Street, relevez les effectifs de First grade et Second grade en conservant chaque association école-classe. Distinguez les valeurs données et les limites de ce que le document permet de conclure.', '05-compound.png');
  const cited = [simple, compound].find(item => item.shown_answer_citations.length > 0);
  if (!cited) {
    caption('Aucune citation enregistrée n’a été affichée dans les réponses.\nLe parcours nominal reste incomplet ; aucune citation n’est fabriquée.');
    await pause(6000);
    throw new Error('No registered answer citation available for the requested navigation');
  }
  // Reopen the original through the UI before following the citation, so back
  // must restore a known document/version/unit rather than merely be clickable.
  await page.getByRole('navigation', {name: 'Arborescence documentaire', exact: true})
    .getByRole('button', {name: /^w3c-table-header-row\.docx /}).click();
  await expect(page.getByTestId('office-reader')).toBeVisible();
  await pause(300);
  const before = navigationIdentity();
  const previousUnit = await page.getByRole('combobox', {name: 'Partie du document', exact: true}).inputValue();
  const sourceId = cited.shown_answer_citations[0];
  const button = page.locator(`[data-testid="query-turn"][data-query-id="${cited.query_id}"] .answer-text .inline-citation`).filter({hasText: sourceId}).first();
  await button.scrollIntoViewIfNeeded();
  caption('Ouvrir une citation enregistrée dans la réponse.\nVérifier la version, la révision et l’élément DOCX réellement cités.');
  const resolved = page.waitForResponse(response => response.request().method() === 'GET' && new URL(response.url()).pathname === `/api/v1/citations/${cited.query_id}/${sourceId}`);
  await button.click();
  report.citation = await jsonResponse(await resolved);
  expect(report.citation.source_id).toBe(sourceId);
  expect(report.citation.query_id).toBe(cited.query_id);
  expect(report.citation.document_id).toBe(binding.document_id);
  expect(report.citation.version_id).toBe(binding.version_id);
  expect(report.citation.generation_id).toBe(report.document.active_generation_id);
  expect(report.citation.format).toBe('docx');
  expect(report.citation.extraction_revision_id).toBe(report.representation.extraction_revision_id);
  expect(report.citation.locator.kind).toBe('docx_element');
  await expect(page.locator('.office-element.is-cited').first()).toBeVisible();
  const citedBlock = report.citation.block_ids?.[0];
  if (citedBlock) {
    expect(citedBlock).toMatch(/^[\w-]{1,128}$/);
    await expect(page.locator(`.office-element.is-cited[data-office-block="${citedBlock}"]`)).toBeVisible();
  }
  await expect(page.getByRole('combobox', {name: 'Partie du document', exact: true})).toHaveValue(report.citation.locator.unit_id);
  await expect.poll(() => new URL(page.url()).searchParams.get('citation_source')).toBe(sourceId);
  await screenshot('06-citation.png'); await pause(6000);
  report.registered_answer_citation_opened = true;
  caption('Revenir au passage précédent.\nLe document, la version et le localisateur doivent être restaurés.');
  await page.getByRole('button', {name: 'Retour au passage précédent', exact: true}).click();
  await expect.poll(() => navigationIdentity()).toEqual(before);
  await expect(page.getByRole('combobox', {name: 'Partie du document', exact: true})).toHaveValue(previousUnit);
  await expect(page.getByTestId('scope-summary')).toContainText('w3c-table-header-row.docx');
  report.return_navigation = {before, after: navigationIdentity(), previous_unit: previousUnit, restored: true};
  await screenshot('07-return.png'); await pause(6000);
  report.diagnostics_after = await jsonResponse(await page.request.get('/api/v1/diagnostics'));
  expect(report.diagnostics_after.dense_identity.status).not.toBe('explicit_test_substitute');
  expect(report.diagnostics_after.llm_tokenizer_identity.status).not.toBe('explicit_test_substitute');
  expect(report.diagnostics_after.embedding_session.inference.query_inputs_completed).toBeGreaterThan(0);
  expect(report.external_requests).toEqual([]);
  expect(report.page_errors).toEqual([]);
  report.completed = true;
  caption('Parcours observé terminé.\nLes preuves du modèle et la relecture des réponses sont distinctes de la vidéo.');
  await pause(5500);
} catch (error) {
  report.failure = safeError(error);
  if (page) {
    caption('Le parcours a rencontré une limite.\nLes événements et images réellement obtenus sont conservés.');
    if (activeQuery) {
      try {
        const cancelled = await page.request.post(`/api/v1/queries/${activeQuery}/cancel`, {headers: {'X-CSRF-Token': csrfToken}});
        expect(cancelled.status()).toBe(200); report.cancel_requested = activeQuery;
      }
      catch (cancelError) { report.cancel_error = safeError(cancelError); }
    }
    try { await screenshot('failure.png'); await pause(3500); } catch { /* Preserve original failure. */ }
  }
  process.exitCode = 1;
} finally {
  report.duration_ms = Date.now() - started;
  if (context) {
    try {
      await context.close();
      if (video) {
        await video.saveAs(resolve(recordings, 'firefox-original.webm'));
        await video.delete(); // Only the redundant owned Playwright raw file.
        report.video_bytes = statSync(resolve(recordings, 'firefox-original.webm')).size;
      }
    } catch (error) { report.video_error = safeError(error); report.completed = false; process.exitCode = 1; }
  }
  if (browser) await browser.close();
  const srt = report.captions.map((item, index) => `${index + 1}\n${stamp(item.start_ms)} --> ${stamp(Math.max(item.start_ms + 1, (report.captions[index + 1]?.start_ms ?? report.duration_ms) - 40))}\n${item.text}\n`).join('\n');
  writeFileSync(resolve(recordings, 'firefox.fr.srt'), srt, {mode: 0o600});
  save();
}
