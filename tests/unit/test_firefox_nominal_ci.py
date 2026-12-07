"""Development tests for ownership/evidence guards; no Firefox or native-model claim."""

from __future__ import annotations

import json
import os
import signal
import subprocess
import sys
import time
from pathlib import Path
from types import SimpleNamespace

import psutil
import pytest
import yaml

from tools.qualification import firefox_nominal_ci as demo


def wait_for(predicate, seconds=8):
    deadline = time.monotonic() + seconds
    while not predicate():
        if time.monotonic() >= deadline:
            raise AssertionError("Controlled process did not reach its expected state")
        time.sleep(0.02)


@pytest.mark.parametrize("path", ["/home/runner/work/_temp/firefox", "/tmp", "/tmp/other", "/tmp/agentpdfdoc-firefox-case/nested"])
def test_instance_refuses_account_or_ambiguous_output(path):
    with pytest.raises(ValueError):
        demo.output_path(Path(path))


def test_instance_refuses_even_tmp_when_it_is_the_real_account(monkeypatch):
    import pwd

    monkeypatch.setattr(pwd, "getpwuid", lambda _uid: SimpleNamespace(pw_dir="/tmp"))
    with pytest.raises(ValueError, match="account"):
        demo.output_path(Path("/tmp/agentpdfdoc-firefox-account"))


def test_only_isolation_and_trace_mode_change_the_profile(tmp_path):
    original = yaml.safe_load((demo.ROOT / "config/enhanced-4b.yaml").read_text())
    isolated = demo.isolated_profile(tmp_path)
    allowed = {("app", "port"), ("app", "data_dir"), ("llm", "base_url"), ("llm", "accelerator"),
               ("llm", "model_manifest"), ("llm", "source_model_manifest"), ("llm", "tokenizer_dir"),
               ("embedding", "local_dir"), ("qdrant", "url"), ("qdrant", "collection"),
               ("trace", "mode")}
    for section in original:
        if section == "runtime":
            continue
        if not isinstance(original[section], dict):
            assert isolated[section] == original[section]
            continue
        assert original[section].keys() == isolated[section].keys()
        for key, value in original[section].items():
            if (section, key) not in allowed:
                assert isolated[section][key] == value, (section, key)
    assert isolated["resources"] == original["resources"]
    assert isolated["retrieval"] == original["retrieval"]
    assert isolated["trace"]["mode"] == "full"
    assert isolated["llm"]["model"] == "qwen3-4b-enhanced:q4km"


def test_source_is_the_published_unmodified_docx():
    assert demo.sha256(demo.ROOT / demo.DOCX) == demo.DOCX_SHA256
    sources = json.loads((demo.ROOT / demo.SOURCES).read_text())
    entry = next(item for item in sources if item["filename"] == demo.DOCX.name)
    assert entry["sha256"] == demo.DOCX_SHA256
    assert entry["unmodified_original"] is True
    assert entry["source_url"].startswith("https://www.w3.org/")


@pytest.mark.skipif(not sys.platform.startswith("linux"), reason="Linux runner process ownership")
def test_controller_refuses_preexisting_child_without_stopping_it(tmp_path):
    unrelated = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)"],
                                 stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        with pytest.raises(ValueError, match="unrelated children"):
            demo.OwnedRun(tmp_path)
        assert unrelated.poll() is None
    finally:
        unrelated.terminate()
        unrelated.wait(timeout=5)


@pytest.mark.skipif(not sys.platform.startswith("linux"), reason="Linux runner process ownership")
@pytest.mark.parametrize("stop_with_signal", [None, signal.SIGTERM, signal.SIGINT])
def test_owned_run_reaps_separate_session_orphans_and_preserves_foreign_process(tmp_path, stop_with_signal):
    # The controller is a separate process so a sibling represents a genuinely
    # foreign process. Its child creates a new session, then exits first.
    child_ready, controller_ready = tmp_path / "orphan.json", tmp_path / "controller-ready"
    receipt = tmp_path / "receipt.json"
    controller_script = tmp_path / "controller.py"
    orphan_code = (
        "import json,os,signal,sys,time; from pathlib import Path; "
        "signal.signal(signal.SIGTERM,signal.SIG_IGN); "
        "Path(sys.argv[1]).write_text(json.dumps({'pid':os.getpid()})); time.sleep(60)"
    )
    parent_code = (
        "import subprocess,sys,time; "
        f"subprocess.Popen([sys.executable,'-c',{orphan_code!r},sys.argv[1]],start_new_session=True); "
        "time.sleep(0.2)"
    )
    controller_script.write_text(
        "import json,os,sys,time\nfrom pathlib import Path\n"
        "from tools.qualification.firefox_nominal_ci import OwnedRun\n"
        "root=Path(sys.argv[1]); owned=OwnedRun(root)\n"
        "try:\n"
        f" child=owned.launch('parent',[sys.executable,'-c',{parent_code!r},str(root/'orphan.json')],dict(os.environ),cwd=root)\n"
        " while not (root/'orphan.json').exists() or child.poll() is None: time.sleep(.02)\n"
        " (root/'controller-ready').touch()\n"
        + (" while True: time.sleep(.02)\n" if stop_with_signal else " time.sleep(.1)\n")
        + "except KeyboardInterrupt: pass\n"
        "finally:\n (root/'receipt.json').write_text(json.dumps(owned.close()))\n"
    )
    env = {**os.environ, "PYTHONPATH": str(demo.ROOT)}
    foreign = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"], env=env)
    controller = subprocess.Popen([sys.executable, str(controller_script), str(tmp_path)], env=env,
                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    orphan_pid = None
    try:
        wait_for(controller_ready.exists)
        orphan_pid = json.loads(child_ready.read_text())["pid"]
        if stop_with_signal:
            controller.send_signal(stop_with_signal)
        stdout, stderr = controller.communicate(timeout=10)
        assert controller.returncode == 0, (stdout, stderr)
        result = json.loads(receipt.read_text())
        assert result["all_owned_stopped"] is True
        assert result["remaining_descendants"] == []
        assert orphan_pid in {item["pid"] for item in result["adopted_descendants_stopped"]}
        assert not psutil.pid_exists(orphan_pid)
        assert foreign.poll() is None, "The sibling process was outside this controller's ownership"
    finally:
        if controller.poll() is None:
            controller.kill()
            controller.wait(timeout=5)
        if orphan_pid and psutil.pid_exists(orphan_pid):
            psutil.Process(orphan_pid).kill()
        foreign.terminate()
        foreign.wait(timeout=5)


@pytest.mark.skipif(not sys.platform.startswith("linux"), reason="Linux runner process ownership")
def test_timeout_reaches_owned_cleanup_without_leaking_a_process(tmp_path, monkeypatch):
    # The filesystem counter is a development input; the process and signals
    # remain real. This is not a native resource-admission measurement.
    monkeypatch.setattr(demo.shutil, "disk_usage", lambda _path: SimpleNamespace(free=demo.RESERVE_BYTES))
    owned = demo.OwnedRun(tmp_path)
    child = owned.launch("deadline", [sys.executable, "-c", "import time; time.sleep(30)"], dict(os.environ), cwd=tmp_path)
    try:
        with pytest.raises(TimeoutError):
            owned.wait(child, 0.01)
    finally:
        receipt = owned.close()
    assert receipt["all_owned_stopped"]
    assert child.reaped and not psutil.pid_exists(child.pid)


@pytest.mark.skipif(not sys.platform.startswith("linux"), reason="Linux runner process ownership")
@pytest.mark.parametrize("reap_during_wait", [False, True])
def test_worker_waiting_for_orphan_pid_requires_reaping_during_execution(tmp_path, monkeypatch, reap_during_wait):
    monkeypatch.setattr(demo.shutil, "disk_usage", lambda _path: SimpleNamespace(free=demo.RESERVE_BYTES))
    script = tmp_path / "wait-orphan.py"
    helper = (
        "import subprocess,sys,time; from pathlib import Path; "
        "child=subprocess.Popen([sys.executable,'-c','import time; time.sleep(.5)'],start_new_session=True); "
        "Path(sys.argv[1]).write_text(str(child.pid)); time.sleep(.15)"
    )
    script.write_text(
        "import subprocess,sys,time,psutil\nfrom pathlib import Path\n"
        f"helper=subprocess.Popen([sys.executable,'-c',{helper!r},sys.argv[1]])\n"
        "helper.wait()\npid=int(Path(sys.argv[1]).read_text())\n"
        "while psutil.pid_exists(pid): time.sleep(.02)\n"
    )
    owned = demo.OwnedRun(tmp_path)
    if not reap_during_wait:
        # Reproduces the old close-only reaping contract, with real processes.
        monkeypatch.setattr(owned, "reap_adopted", lambda: None)
    child = owned.launch("waiting-worker", [sys.executable, str(script), str(tmp_path / "orphan-pid")],
                         dict(os.environ), cwd=tmp_path)
    try:
        if reap_during_wait:
            assert owned.wait(child, 2) == 0
        else:
            with pytest.raises(TimeoutError):
                owned.wait(child, 2)
    finally:
        receipt = owned.close()
    assert receipt["all_owned_stopped"]
    assert all(row["leader_reaped"] for row in receipt["owned_processes"])


def test_public_collector_does_not_export_runtime_or_logs(tmp_path, monkeypatch):
    private = tmp_path / "private"
    private.mkdir()
    state = {"identity": {"commit": "a" * 40}}
    demo.write_json(tmp_path / "state.json", state)
    demo.write_json(tmp_path / "run-result.json", {"journey_completed": False})
    (private / "api.log").write_text("private runtime log")
    (private / "profile.yaml").write_text("private configuration")
    monkeypatch.setattr(demo, "state_for", lambda _output: state)
    assert demo.collect(tmp_path) == 1
    public = tmp_path / "public"
    assert {path.name for path in public.iterdir()} == {"state.json", "run-result.json", "summary.json"}
    summary = json.loads((public / "summary.json").read_text())
    assert summary["nominal_observation_complete"] is False
    assert summary["real_4b_call_proven"] is False


@pytest.mark.parametrize("escape_parent", [False, True])
def test_public_collector_refuses_linked_evidence(tmp_path, monkeypatch, escape_parent):
    private = tmp_path / "private"
    private.mkdir()
    state = {"identity": {"commit": "b" * 40}}
    monkeypatch.setattr(demo, "state_for", lambda _output: state)
    outside = tmp_path / "outside"
    outside.mkdir()
    demo.write_json(outside / "browser.json", {"private": "must not be copied"})
    recordings = private / "recordings"
    if escape_parent:
        recordings.symlink_to(outside, target_is_directory=True)
    else:
        recordings.mkdir()
        (recordings / "browser.json").symlink_to(outside / "browser.json")
    with pytest.raises(ValueError, match="escaped|Unsafe"):
        demo.collect(tmp_path)
    assert not (tmp_path / "public/browser.json").exists()


def test_public_collector_refuses_secret_in_allowed_evidence(tmp_path, monkeypatch):
    private = tmp_path / "private"
    token = private / "instance/control/admin-token"
    token.parent.mkdir(parents=True)
    token.write_text("owned-secret-test-token")
    state = {"identity": {"commit": "c" * 40}}
    demo.write_json(tmp_path / "run-result.json", {"error": "owned-secret-test-token"})
    monkeypatch.setattr(demo, "state_for", lambda _output: state)
    with pytest.raises(ValueError, match="private secret"):
        demo.collect(tmp_path)
    assert not (tmp_path / "public/run-result.json").exists()


def test_public_collector_refuses_oversize_evidence_before_copy(tmp_path, monkeypatch):
    private = tmp_path / "private"
    recordings = private / "recordings"
    recordings.mkdir(parents=True)
    large = recordings / "firefox-original.webm"
    with large.open("wb") as target:
        target.truncate(demo.MAX_MEDIA_BYTES + 1)  # Sparse: no 128-MiB allocation.
    monkeypatch.setattr(demo, "state_for", lambda _output: {"identity": {"commit": "d" * 40}})
    with pytest.raises(ValueError, match="Unsafe"):
        demo.collect(tmp_path)
    assert not (tmp_path / "public/firefox-original.webm").exists()


def test_video_requires_matching_duration_not_just_successful_encoder(tmp_path, monkeypatch):
    demo.write_json(tmp_path / "browser.json", {"browser": "actual-version"})
    (tmp_path / "firefox-original.webm").write_bytes(b"unit-test-placeholder")
    commands = []

    class Controller:
        def launch(self, name, command, env, *, cwd):
            commands.append(command)
            return object()

        def wait(self, child, seconds):
            return 0

    def probe(command, **_kwargs):
        duration = 150 if command[-1].endswith(".webm") else 99
        return json.dumps({"format": {"duration": duration}}).encode()

    monkeypatch.setattr(subprocess, "check_output", probe)
    with pytest.raises(ValueError, match="truncated"):
        demo.render_video(Controller(), {}, tmp_path, "/usr/bin/ffmpeg", "/usr/bin/ffprobe")
    assert not (tmp_path / "video.json").exists()
    assert "-fs" in commands[0]


@pytest.fixture
def observed_trace_case(tmp_path):
    """Synthetic transport receipts only; never an inference or UI qualification."""
    import asyncio

    import httpx

    from services.api.db import Database
    from services.api.execution_trace import CURRENT_TRACE, fingerprint
    from services.api.ollama import OllamaGateway
    from services.api.query import QueryService
    from services.api.schemas import QueryRequest
    from services.api.scope import ScopeResolver
    from services.api.settings import Settings

    private = tmp_path / "private"
    (private / "instance").mkdir(parents=True)
    question = "Development-only table description?"
    scope = {"kind": "documents", "documentIds": ["dev-doc"]}
    generation = {"id": "dev-gen", "version_id": "dev-version", "extraction_revision_id": "dev-revision",
                  "index_fingerprint": "dev-index", "extraction_fingerprint": "dev-extraction"}
    index = {"generation": generation}
    profile = demo.isolated_profile(tmp_path)
    database = Database(private / "instance/app.sqlite3")
    database.initialize()
    with database.transaction() as connection:
        connection.execute("INSERT INTO documents(id,name,relative_path,state,active_generation_id,created_at,updated_at) "
                           "VALUES(?,?,?,?,?,?,?)", ("dev-doc", "development.docx", "development.docx", "ready", "dev-gen", "dev-time", "dev-time"))
        connection.execute("INSERT INTO document_versions(id,document_id,sha256,blob_path,page_count,format,created_at) "
                           "VALUES(?,?,?,?,?,?,?)", ("dev-version", "dev-doc", demo.DOCX_SHA256, "development-only-not-an-original", None, "docx", "dev-time"))
        connection.execute("INSERT INTO extraction_revisions(id,version_id,fingerprint,source_hash,path,created_at) "
                           "VALUES(?,?,?,?,?,?)", ("dev-revision", "dev-version", "dev-extraction", demo.DOCX_SHA256, "development-only", "dev-time"))
        connection.execute("INSERT INTO index_generations(id,version_id,fingerprint,state,expected_chunks,actual_chunks,"
                           "created_at,published_at,extraction_revision_id) VALUES(?,?,?,?,?,?,?,?,?)",
                           ("dev-gen", "dev-version", "dev-index", "ready", 1, 1, "dev-time", "dev-time", "dev-revision"))
    service = QueryService(database, ScopeResolver(database), None, None, None, Settings(demo.ROOT, profile))
    request_model = QueryRequest(question=question, scope=scope, mode="question")
    created, resolved, actual_snapshot, _ = service.prepare_query(request_model)
    query_id = created["query_id"]
    snapshot = actual_snapshot.as_dict()
    # These tags and bytes are explicitly synthetic. The real gateway produces
    # the request, identity fields, CPU/fallback flags and terminal metric shape.
    model = {"model": {"name": "qwen3-4b-enhanced:q4km", "digest": "a" * 64,
                       "details": {"family": "qwen3", "parameter_size": "4.0B", "quantization_level": "Q4_K_M"}}}
    demo.write_json(private / "model-identity.json", model)
    manifest_hash = demo.sha256(private / "model-identity.json")
    gateway_phases = []

    def transport(request):
        if request.url.path == "/api/ps":
            return httpx.Response(200, json={"models": []})
        if request.url.path == "/api/tags":
            return httpx.Response(200, json={"models": [model["model"]]})
        assert request.url.path == "/api/chat", "No unreviewed or real HTTP endpoint is allowed in this development test"
        packets = [{"message": {"content": "synthetic development output"}, "done": False},
                   {"done": True, "done_reason": "stop", "prompt_eval_count": 12, "eval_count": 8}]
        return httpx.Response(200, content="".join(json.dumps(packet) + "\n" for packet in packets))

    async def gateway_events():
        gateway = OllamaGateway(Settings(demo.ROOT, profile))
        await gateway.client.aclose()
        gateway.client = httpx.AsyncClient(base_url=profile["llm"]["base_url"], transport=httpx.MockTransport(transport))
        collector = SimpleNamespace(mode="full", record=lambda phase, data, **_kwargs: gateway_phases.append((phase, data)) or True)
        token = CURRENT_TRACE.set(collector)
        try:
            return [event async for event in gateway.stream([{"role": "user", "content": question}], asyncio.Event())]
        finally:
            CURRENT_TRACE.reset(token)
            await gateway.close()

    streamed = asyncio.run(gateway_events())
    metrics = {"model_called": True, **streamed[-1]["metrics"], "response_route": "local_4b_generation"}
    answer = "Synthetic development receipt, not a model answer."
    done = {"text": answer, "status": "done", "metrics": metrics, "citations": [], "warnings": []}
    events = [{"id": "1", "type": "delta", "data": {"text": answer}}, {"id": "2", "type": "done", "data": done}]
    database.add_event(query_id, "delta", {"text": answer})
    service.finish(query_id, "done", answer, [], metrics, done)
    query = {"query_id": query_id, "question": question, "created": created,
             "request": {"question": question, "scope": scope, "mode": "question"}, "events": events, "done": done,
             "run": service.run_detail(query_id)}
    browser = {"scope": scope, "import": {"imports": [{"document_id": "dev-doc"}]},
               "diagnostics_after": {"profile_sha256": fingerprint(profile)}}
    source = {"generation_id": generation["id"], "version_id": generation["version_id"],
              "extraction_revision_id": generation["extraction_revision_id"], "index_fingerprint": generation["index_fingerprint"],
              "extraction_fingerprint": generation["extraction_fingerprint"], "source_hash": demo.DOCX_SHA256,
              "original_sha256": demo.DOCX_SHA256, "format": "docx"}
    phases = [("query.start", {"query_id": query_id, "question": resolved.question, "mode": resolved.mode, "scope_snapshot": snapshot,
                                "profile_sha256": fingerprint(profile), "source_identities": [source]}),
              *gateway_phases]
    service.capture_persisted_terminal(query_id, SimpleNamespace(record=lambda phase, data, **_kwargs: phases.append((phase, data))))
    return private, query, browser, index, profile, model, manifest_hash, phases


def verify_development_trace(case):
    from services.api.execution_trace import ExecutionTrace, read_verified_trace

    private, query, browser, index, profile, model, manifest_hash, phases = case
    settings = SimpleNamespace(data_dir=private / "instance", value=lambda section, key, default=None: profile[section].get(key, default))
    trace = ExecutionTrace(settings, query["query_id"])
    for phase, data in phases:
        trace.record(phase, data)
    trace.close()
    rows = read_verified_trace(private / "instance/traces" / (query["query_id"] + ".jsonl"))
    return demo.query_trace_evidence(private, query, rows, browser, index, profile, model, manifest_hash)


def test_real_trace_decoder_accepts_coherent_development_receipts(observed_trace_case):
    result = verify_development_trace(observed_trace_case)
    assert result["verified"] is True
    assert result["request_count"] == 1
    assert result["sse_event_count"] == 2


@pytest.mark.parametrize("changed", ["query_id", "question", "profile", "snapshot", "source", "no_start", "no_terminal", "terminal_text",
                                     "no_response", "orphan_response", "overlapping_requests", "wire_body", "sse"])
def test_another_or_incomplete_valid_trace_never_qualifies_the_filmed_query(observed_trace_case, changed):
    import copy

    case = copy.deepcopy(observed_trace_case)
    query, phases = case[1], case[-1]
    if changed == "query_id":
        phases[0][1]["query_id"] = "22222222-2222-2222-2222-222222222222"
    elif changed == "question":
        phases[0][1]["question"] = "Another actual question"
    elif changed == "profile":
        phases[0][1]["profile_sha256"] = "0" * 64
    elif changed == "snapshot":
        phases[0][1]["scope_snapshot"]["generations"] = ["another-generation"]
    elif changed == "source":
        phases[0][1]["source_identities"][0]["original_sha256"] = "0" * 64
    elif changed == "no_start":
        phases.pop(0)
    elif changed == "no_terminal":
        phases.pop()
    elif changed == "terminal_text":
        phases[-1][1]["text"] = "A different published answer"
    elif changed == "no_response":
        phases.pop(2)
    elif changed == "orphan_response":
        phases.pop(1)
    elif changed == "overlapping_requests":
        phases.insert(2, copy.deepcopy(phases[1]))
    elif changed == "wire_body":
        phases[1][1]["wire_body_utf8"] += " "
    elif changed == "sse":
        query["events"] = query["events"][1:]
    with pytest.raises(ValueError):
        verify_development_trace(case)


@pytest.fixture
def development_media(tmp_path):
    public = tmp_path / "public"
    public.mkdir()
    names = ("browser.json", "firefox.fr.srt", "firefox-original.webm", "firefox-fr.mp4",
             "01-library.png", "02-source.png", "03-search.png", "04-simple.png", "05-compound.png", "06-citation.png", "07-return.png")
    for name in names:
        (public / name).write_text("Development-only bytes; not captured media: " + name)
    manifest = {name: {"sha256": demo.sha256(public / name)} for name in names}
    video = {"browser": "development-browser", "durations_seconds": {"firefox-original.webm": 12.0, "firefox-fr.mp4": 12.04},
             "original_sha256": manifest["firefox-original.webm"]["sha256"], "derived_sha256": manifest["firefox-fr.mp4"]["sha256"],
             "subtitles_sha256": manifest["firefox.fr.srt"]["sha256"], "browser_report_sha256": manifest["browser.json"]["sha256"]}
    demo.write_json(public / "video.json", video)
    manifest["video.json"] = {"sha256": demo.sha256(public / "video.json")}
    return public, manifest, {"browser": "development-browser"}


def test_media_hash_guard_accepts_consistent_development_bytes(development_media):
    assert demo.media_evidence(*development_media)["verified"] is True


@pytest.mark.parametrize("missing", ["firefox-original.webm", "firefox-fr.mp4", "firefox.fr.srt", "video.json", "06-citation.png"])
def test_missing_media_prevents_complete_observation(development_media, missing):
    public, manifest, browser = development_media
    (public / missing).unlink()
    del manifest[missing]
    result = demo.media_evidence(public, manifest, browser)
    assert result["verified"] is False
    assert missing in result["missing"]


@pytest.mark.parametrize("changed", ["firefox-original.webm", "firefox-fr.mp4", "firefox.fr.srt", "browser.json"])
def test_changed_media_or_browser_receipt_cannot_reuse_video_fingerprints(development_media, changed):
    public, manifest, browser = development_media
    (public / changed).write_text("Changed development artifact")
    manifest[changed]["sha256"] = demo.sha256(public / changed)
    result = demo.media_evidence(public, manifest, browser)
    assert result["verified"] is False
    assert result["hashes_match"] is False
