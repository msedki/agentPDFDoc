"""Real API/Qdrant diagnostic instance; generator intentionally unavailable.

No backend injection or simulated response. This is not the native I7 recipe.
Only ports and data locations differ from enhanced-4b; budgets stay unchanged.
"""
import hashlib
import json
import os
from pathlib import Path
import secrets
import shutil
import signal
import socket
import subprocess
import sys
import time

import httpx
import psutil
import yaml

ROOT = Path.cwd().resolve()
RUN = ROOT / '.runtime/qa/reprise-2026-12-06/mobile-followup'
DATA = RUN / 'instance'
CONTROL = DATA / 'control'
for path in (DATA, CONTROL, DATA / 'qdrant', DATA / 'home'):
    path.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(ROOT))
from services.runtime.supervisor import (
    acquire_qdrant_lock, environment, issue_qdrant_key,
    qdrant_environment, write_qdrant_config, write_runtime_secret,
)
from services.runtime.source_manifest import capture

for port in (18875, 16345, 11478):
    with socket.socket() as probe:
        probe.bind(('127.0.0.1', port))
profile = yaml.safe_load((ROOT / 'config/enhanced-4b.yaml').read_text())
profile['app'].update(port=18875, data_dir=str(DATA))
profile['sqlite']['path'] = str(DATA / 'app.sqlite3')
profile['qdrant']['url'] = 'http://127.0.0.1:16345'
profile['qdrant']['storage_dir'] = str(DATA / 'qdrant')
profile['llm']['base_url'] = 'http://127.0.0.1:11478'
profile_path = RUN / 'profile.yaml'
profile_path.write_text(yaml.safe_dump(profile, sort_keys=False), encoding='utf8')
env = environment(profile, DATA, profile_path)
key = issue_qdrant_key(CONTROL)
token = secrets.token_urlsafe(32)
write_runtime_secret(CONTROL / 'admin-token', token)
qconfig = write_qdrant_config(profile, DATA, CONTROL)
q_lock = acquire_qdrant_lock(DATA / 'qdrant')
stop = RUN / 'stop-instance'
api_stop = CONTROL / 'api-stop'
if stop.exists() or api_stop.exists():
    raise RuntimeError('Use a new run directory or explicitly inspect the prior stop receipt')
children = []
logs = []
started = time.time()
record = {'started_epoch': started, 'mode': 'real_api_qdrant_missing_ollama',
          'not_i7_native_recipe': True, 'profile_sha256': hashlib.sha256(profile_path.read_bytes()).hexdigest(),
          'models_substituted': False, 'resource_budgets_changed': False,
          'available_mib_before': psutil.virtual_memory().available / 1048576,
          'children': {}, 'stop_results': []}
(RUN / 'source-manifest.json').write_text(json.dumps(capture(), indent=2), encoding='utf8')

def launch(name, command, child_env, cwd):
    log = (RUN / f'{name}.log').open('wb')
    logs.append(log)
    child = subprocess.Popen(command, cwd=cwd, env=child_env, stdout=log,
                             stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
    children.append((name, child))
    record['children'][name] = {'pid': child.pid, 'command': command}
    return child

def wait_http(url, child):
    until = time.monotonic() + 45
    with httpx.Client(trust_env=False, timeout=2) as client:
        while time.monotonic() < until:
            if child.poll() is not None:
                raise RuntimeError(f'Service exited {child.returncode}')
            try:
                result = client.get(url)
                if result.status_code == 200:
                    return
            except httpx.HTTPError:
                pass
            time.sleep(.25)
    raise TimeoutError(url)

try:
    qdrant = launch('qdrant', [str(ROOT / '.runtime/bin/qdrant-1.19.1/qdrant'),
                   '--config-path', str(qconfig), '--disable-telemetry'],
                   qdrant_environment(env, key), DATA / 'qdrant')
    wait_http('http://127.0.0.1:16345/healthz', qdrant)
    api_env = {**env, 'RAG_CONTROL_TOKEN': token, 'RAG_QDRANT_API_KEY': key,
               'RAG_SHUTDOWN_MARKER': str(api_stop)}
    api = launch('api', [sys.executable, '-m', 'services.runtime.api_entry'], api_env, ROOT)
    wait_http('http://127.0.0.1:18875/api/v1/health', api)
    (RUN / 'instance-start.json').write_text(json.dumps(record, indent=2), encoding='utf8')
    print('Real diagnostic instance ready on 127.0.0.1:18875; missing generator; no doubles.', flush=True)
    task_number = 0
    while not stop.exists():
        if any(child.poll() is not None for _, child in children):
            raise RuntimeError('A child exited during the diagnostic recipe')
        task = RUN / 'run-browser'
        if task.exists():
            task.unlink()
            task_number += 1
            task_log = RUN / f'browser-task-{task_number}.log'
            with task_log.open('wb') as stream:
                completed = subprocess.run(
                    ['/opt/codex/runtimes/codex-primary-runtime/dependencies/node/bin/node',
                     str(RUN / 'browser_task.mjs')], cwd=ROOT,
                    env={**os.environ, 'PLAYWRIGHT_BROWSERS_PATH': str(ROOT / '.runtime/browsers')},
                    stdout=stream, stderr=subprocess.STDOUT, timeout=240,
                )
            task_log.write_text(task_log.read_text().replace(token, '[CONTROL_TOKEN_REDACTED]'))
            (RUN / f'browser-task-{task_number}.json').write_text(json.dumps({
                'exit_code': completed.returncode, 'finished_epoch': time.time(),
                'log': task_log.name,
            }, indent=2))
        time.sleep(.5)
finally:
    api_stop.touch()
    for name, child in reversed(children):
        forced = False
        try:
            if name == 'api':
                child.wait(timeout=20)
            else:
                child.send_signal(signal.SIGTERM)
                child.wait(timeout=15)
        except subprocess.TimeoutExpired:
            child.terminate()
            try:
                child.wait(timeout=10)
            except subprocess.TimeoutExpired:
                forced = True
                child.kill()
                child.wait(timeout=5)
        record['stop_results'].append({'service': name, 'returncode': child.returncode,
                                       'forced_kill': forced, 'exited': child.poll() is not None})
    for log in logs:
        log.close()
    q_lock.close()
    record['listeners_closed'] = {}
    for port in (18875, 16345):
        with socket.socket() as probe:
            probe.settimeout(1)
            record['listeners_closed'][str(port)] = probe.connect_ex(('127.0.0.1', port)) != 0
    record['ended_epoch'] = time.time()
    record['available_mib_after'] = psutil.virtual_memory().available / 1048576
    (RUN / 'instance-stop.json').write_text(json.dumps(record, indent=2), encoding='utf8')
