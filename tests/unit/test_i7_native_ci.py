"""Native CI guards; no model/service is downloaded or launched by these tests.

The cross-contract test uses real known DOCX extraction, SQLite, QueryService,
rendering and trace files. Embeddings, vectors, token counting and any selector
are the existing named unit doubles. No reserved FINAL payload is opened.
"""

from __future__ import annotations

import asyncio
import copy
import hashlib
import io
import json
import socket
import subprocess
import sys
import tarfile
from pathlib import Path
from types import SimpleNamespace

import pytest
import yaml
from test_office_rag import rag as rag
from test_rendered_support_trace import AllowedReferenceSelectorDouble
from test_retrieval import CharTokenizer

from services.api.context import ContextBuilder
from services.api.execution_trace import read_verified_trace
from services.api.query import QueryService
from services.api.schemas import QueryRequest, Scope
from services.ingestion.office.pipeline import extract_office
from tools.qualification import i7_native_ci as ci


@pytest.fixture
def known_inputs(tmp_path, monkeypatch):
    original = tarfile.TarFile.extractfile
    opened = []

    def native_only(self, member):
        name = member.name if isinstance(member, tarfile.TarInfo) else member
        assert name.startswith(ci.ARCHIVE_ROOT + "/native/")
        assert Path(name).name in ci.NATIVE_HASHES
        opened.append(name)
        return original(self, member)

    monkeypatch.setattr(tarfile.TarFile, "extractfile", native_only)
    inputs = ci.unpack_native(ci.ROOT / ci.ARCHIVE_RELATIVE, tmp_path / "native")
    assert len(opened) == 4
    return inputs


def test_only_known_native_payloads_are_opened_and_adapter_keeps_exact_roster(known_inputs, tmp_path):
    assert [case["id"] for case in known_inputs["cases"]] == list(ci.CASE_IDS)
    assert len(known_inputs["documents"]) == 3
    assert all(case["repeats"] == 1 and case["scope"]["document_keys"] == [case["document_key"]]
               for case in known_inputs["cases"])
    assert sorted(path.name for path in (tmp_path / "native").iterdir()) == sorted(ci.NATIVE_HASHES)
    assert all(case["question"] == case["annotation"]["question"] for case in known_inputs["cases"])


def test_reserved_payload_is_not_opened_even_when_present_in_a_fabricated_archive(tmp_path, monkeypatch):
    native = {"files": {"tiny.docx": {"sha256": hashlib.sha256(b"docx-double").hexdigest()}},
              "protocol_id": "unit-double", "cases": [{"id": cid, "file": "tiny.docx", "question": "unit question"}
                                                         for cid in ci.CASE_IDS]}
    payloads = {"native/cases.json": json.dumps(native).encode(), "native/tiny.docx": b"docx-double",
                "heldout/never-read.json": b"malformed reserved sentinel"}
    archive = tmp_path / "test.tar.gz"
    with tarfile.open(archive, "w:gz") as stream:
        for name, data in payloads.items():
            entry = tarfile.TarInfo(ci.ARCHIVE_ROOT + "/" + name)
            entry.size = len(data)
            stream.addfile(entry, io.BytesIO(data))
    monkeypatch.setattr(ci, "ARCHIVE_SHA256", ci.sha256(archive))
    monkeypatch.setattr(ci, "NATIVE_HASHES", {Path(name).name: hashlib.sha256(data).hexdigest()
                                             for name, data in payloads.items() if name.startswith("native/")})
    original = tarfile.TarFile.extractfile
    def guarded(self, member):
        assert "/native/" in member.name
        return original(self, member)
    monkeypatch.setattr(tarfile.TarFile, "extractfile", guarded)
    assert len(ci.unpack_native(archive, tmp_path / "out")["cases"]) == 4


def test_altered_archive_is_rejected_before_any_payload_open(tmp_path, monkeypatch):
    archive = tmp_path / "altered.tar.gz"
    archive.write_bytes(b"different archive")
    monkeypatch.setattr(tarfile, "open", lambda *a, **k: pytest.fail("No payload may be opened"))
    with pytest.raises(ValueError, match="identity changed"):
        ci.unpack_native(archive, tmp_path / "out")


def test_native_adapter_and_reviewer_follow_real_query_and_extraction_schemas(known_inputs, rag, tmp_path):
    settings, db, _, indexer, resolver, search = rag
    settings.profile["enhanced"] = {"preserve_evidence": True, "structural_reranking": True,
                                    "answer_contract": True, "complementary_retrieval": True}
    settings.profile["trace"] = {"mode": "full", "max_bytes_per_query": 8 * 1024**2}
    gateway = AllowedReferenceSelectorDouble()
    service = QueryService(db, resolver, search, ContextBuilder(settings, CharTokenizer()), gateway, settings)
    documents = {}
    for document in known_inputs["documents"]:
        path = tmp_path / document["path"]
        imported = db.import_original(path.name, document["sha256"], path, "docx")
        extracted = extract_office(path, tmp_path / document["key"], {}, imported["version_id"], "docx")
        generation = asyncio.run(indexer.index(imported["job_id"], extracted))
        documents[document["key"]] = ({**imported, "generation_id": generation}, extracted)
    for case in known_inputs["cases"]:
        binding, extraction = documents[case["document_key"]]
        scope = Scope(kind="documents", documentIds=[binding["document_id"]])

        async def query(question, query_scope):
            query_id = (await service.create_async(QueryRequest(question=question, scope=query_scope)))["query_id"]
            await service.tasks[query_id]
            return query_id

        query_id = asyncio.run(query(case["question"], scope))
        run = service.run_detail(query_id)
        assert "query_id" in run and "id" not in run  # The public history schema, not the SQLite column name.
        events = db.rows("SELECT * FROM events WHERE query_id=? ORDER BY id", (query_id,))
        citations = [json.loads(row["source_json"]) for row in db.rows(
            "SELECT source_json FROM citations WHERE query_id=?", (query_id,))]
        record = {"case_id": case["id"], "variant": "candidate", "repeat": 0, "scope": scope.model_dump(),
                  "run": run, "events": events, "citations": citations, "harness_timeout": False,
                  "profile_sha256": ci.fingerprint(settings.profile)}
        trace = read_verified_trace(settings.data_dir / "traces" / (query_id + ".jsonl"))
        reviewed = ci.review_case(case, record, binding, extraction, trace,
                                  {"model": {"digest": "explicit-unit-double"}, "_file_sha256": "explicit-unit-double"},
                                  profile_sha256=ci.fingerprint(settings.profile))
        assert reviewed["query_id"] == query_id
        # This is a cross-schema test, not a new gold annotation. The strict
        # frozen-literal verdict is retained even when the product omits a
        # contextual sentence; that failure must remain visible in native CI.
        expected_literal = case["annotation"]["required_literal"]
        assert reviewed["documentary"]["literal_texts_retained"] == int(expected_literal in run["answer"])
        assert reviewed["documentary"]["semantic_passed"]
        # An invoked selector double can never be reported as native 4B.
        if run["metrics"]["model_called"]:
            assert reviewed["real_model_when_called"] is False and reviewed["native_complete"] is False
        else:
            assert reviewed["native_complete"] is True
        corrupt = copy.deepcopy(record)
        corrupt["run"]["scope"]["documentIds"] = ["wrong-document"]
        with pytest.raises(ValueError, match="scope differs"):
            ci.review_case(case, corrupt, binding, extraction, trace, {}, profile_sha256=ci.fingerprint(settings.profile))
        with pytest.raises(ValueError, match="profile differs"):
            ci.review_case(case, record, binding, extraction, trace, {}, profile_sha256="changed-profile")


def git_commit(root):
    subprocess.run(["git", "init", "--quiet", str(root)], check=True)
    subprocess.run(["git", "add", "."], cwd=root, check=True)
    subprocess.run(["git", "-c", "user.name=Unit test", "-c", "user.email=unit@example.invalid",
                    "commit", "--quiet", "-m", "Explicit identity test"], cwd=root, check=True)
    return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()


@pytest.fixture
def checkouts(tmp_path, monkeypatch):
    roots = [tmp_path / name for name in ("baseline", "candidate")]
    for root in roots:
        (root / "services").mkdir(parents=True)
        (root / "services/value.py").write_text("VALUE = 1\n")
        (root / "profile.json").write_text('{"model": "fixed"}\n')
    heads = [git_commit(root) for root in roots]
    monkeypatch.setattr(ci, "REFERENCE", heads[0])
    monkeypatch.setattr(ci, "COMMON_FILES", ("profile.json",))
    monkeypatch.setattr(ci, "HARNESS_FILES", ())
    monkeypatch.setattr(ci, "ORACLE_HASHES", {})
    return roots, heads


def test_committed_identity_cannot_be_forged_by_mutating_before_freeze(checkouts):
    roots, heads = checkouts
    assert ci.identities(*roots, heads[1])["baseline"]["git_head"] == heads[0]
    (roots[0] / "services/value.py").write_text("VALUE = 999\n")
    with pytest.raises(ValueError, match="committed blobs"):
        ci.identities(*roots, heads[1])


def test_same_checkout_and_mismatched_profile_are_rejected(checkouts):
    roots, heads = checkouts
    with pytest.raises(ValueError, match="Distinct"):
        ci.identities(roots[0], roots[0], heads[0])
    (roots[1] / "profile.json").write_text('{"model": "other"}\n')
    with pytest.raises(ValueError, match="working-tree changes"):
        ci.identities(*roots, heads[1])


@pytest.mark.skipif(not sys.platform.startswith("linux"), reason="CI preparation uses the Linux account database")
def test_preparation_rejects_real_account_home_before_freezing_or_writing(tmp_path, monkeypatch):
    import pwd

    account = tmp_path / "account"
    account.mkdir()
    baseline, candidate = tmp_path / "baseline", tmp_path / "candidate"
    baseline.mkdir()
    candidate.mkdir()
    monkeypatch.setattr(pwd, "getpwuid", lambda _: SimpleNamespace(pw_dir=str(account)))
    monkeypatch.setattr(ci, "ROOT", candidate)
    monkeypatch.setattr(ci, "identities", lambda *a: pytest.fail("Freeze must not start under the real account"))
    output = account / "work/_temp/evidence"
    args = SimpleNamespace(baseline=baseline, candidate=candidate, output=output, candidate_sha="a" * 40)
    with pytest.raises(ValueError, match="real account home"):
        ci.prepare(args)
    assert not output.exists()
    alias = tmp_path / "account-link"
    alias.symlink_to(account, target_is_directory=True)
    with pytest.raises(ValueError, match="real account home"):
        ci.require_test_safe_output(alias / "evidence")
    ci.require_test_safe_output(tmp_path / "separate-private-evidence")


def test_profile_normalizes_only_isolation_paths_not_budgets_or_models():
    first = {"llm": {"base_url": "http://127.0.0.1:11439", "num_ctx": 8192, "model": "fixed"},
             "qdrant": {"url": "one", "collection": "baseline"}, "app": {"data_dir": "one"},
             "sqlite": {"path": "one"}, "runtime": {"host_lock_path": "one", "huggingface_cache_dir": "same"},
             "resources": {"host_available_min_mib": 1536}}
    second = copy.deepcopy(first)
    second["llm"]["base_url"] = "http://127.0.0.1:11449"
    second["qdrant"].update(url="two", collection="candidate")
    second["runtime"]["host_lock_path"] = "two"
    second["app"]["data_dir"] = second["sqlite"]["path"] = "two"
    assert ci.comparison_profile(first) == ci.comparison_profile(second)
    second["llm"]["num_ctx"] = 4096
    assert ci.comparison_profile(first) != ci.comparison_profile(second)
    second["llm"]["num_ctx"] = 8192
    second["resources"]["host_available_min_mib"] = 100
    assert ci.comparison_profile(first) != ci.comparison_profile(second)


def test_closed_listener_proof_does_not_accept_a_live_socket(tmp_path):
    arm = tmp_path / "arm"
    ci.write_json(arm / "service-stop.json", {"all_owned_services_stopped": True, "owned_services": [
        {"owned_group_empty": True, "leader_reaped": True, "remaining_group_members": []} for _ in range(2)]})
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        listener.listen()
        port = listener.getsockname()[1]
        assert ci.stop_verified(arm, (port,)) is False
    assert ci.stop_verified(arm, (port,)) is True


@pytest.mark.parametrize("item", [
    {"owned_group_empty": False, "leader_reaped": True, "remaining_group_members": [321]},
    {"owned_group_empty": True, "leader_reaped": False, "remaining_group_members": []},
])
def test_stop_receipt_requires_actual_group_and_reap_checks(tmp_path, item):
    ci.write_json(tmp_path / "service-stop.json", {"all_owned_services_stopped": True, "owned_services": [item, item]})
    assert ci.stop_verified(tmp_path, ()) is False


def test_native_run_never_starts_the_next_arm_after_unverified_stop(tmp_path, monkeypatch):
    monkeypatch.setattr(ci, "validate_state", lambda _: {"baseline": "/unit/baseline", "candidate": "/unit/candidate"})
    monkeypatch.setattr(ci, "verify_assets", lambda _: {"explicit_test_double": True})
    monkeypatch.setattr(ci, "require_portable", lambda *a: {"explicit_test_double": True})
    monkeypatch.setattr(ci, "resource_snapshot", lambda _: {"disk_free_bytes": ci.RESERVE_BYTES + 1,
                                                         "memory": {"MemAvailable_mib": 10000}})
    monkeypatch.setattr(ci, "listeners_closed", lambda _: True)
    monkeypatch.setattr(ci, "stop_verified", lambda *a: False)
    calls = []
    def fake_driver(command, log):
        calls.append(command)
        return {"returncode": 0, "outer_timeout": False, "driver_forced_stop": False,
                "interrupted": False, "owned_cleanup_verified": True}
    monkeypatch.setattr(ci, "invoke_driver", fake_driver)
    assert ci.run(tmp_path) == 1
    assert len(calls) == 1 and calls[0][calls[0].index("--label") + 1] == "baseline"
    assert ci.read_json(tmp_path / "execution.json")["case_denominator_per_arm"] == 4


@pytest.mark.parametrize("forced_arm", ["baseline", "candidate", None])
def test_native_run_rejects_forced_cleanup_even_in_its_last_arm(tmp_path, monkeypatch, forced_arm):
    # Explicit receipts only: this checks the orchestrator exit status and
    # never launches a native service or opens the reserved final corpus.
    monkeypatch.setattr(ci, "validate_state", lambda _: {"baseline": "/unit/baseline", "candidate": "/unit/candidate"})
    monkeypatch.setattr(ci, "verify_assets", lambda _: {"explicit_test_double": True})
    monkeypatch.setattr(ci, "require_portable", lambda *a: {"explicit_test_double": True})
    monkeypatch.setattr(ci, "resource_snapshot", lambda _: {"disk_free_bytes": ci.RESERVE_BYTES + 1,
                                                         "memory": {"MemAvailable_mib": 10000}})
    monkeypatch.setattr(ci, "listeners_closed", lambda _: True)
    monkeypatch.setattr(ci, "stop_verified", lambda *a: True)
    calls = []
    def receipt_double(command, log):
        arm = command[command.index("--label") + 1]
        calls.append(arm)
        return {"returncode": 0, "outer_timeout": False, "driver_forced_stop": arm == forced_arm,
                "interrupted": False, "owned_cleanup_verified": True, "exception_type": None}
    monkeypatch.setattr(ci, "invoke_driver", receipt_double)
    assert ci.run(tmp_path) == (0 if forced_arm is None else 1)
    assert calls == (["baseline"] if forced_arm == "baseline" else ["baseline", "candidate"])
    assert len(ci.read_json(tmp_path / "execution.json")["attempts"]) == len(calls)


def test_insufficient_resources_do_not_start_any_native_driver(tmp_path, monkeypatch):
    monkeypatch.setattr(ci, "validate_state", lambda _: {})
    monkeypatch.setattr(ci, "verify_assets", lambda _: {})
    monkeypatch.setattr(ci, "require_portable", lambda *a: {"explicit_test_double": True})
    monkeypatch.setattr(ci, "resource_snapshot", lambda _: {"disk_free_bytes": ci.RESERVE_BYTES - 1,
                                                         "memory": {"MemAvailable_mib": 10000}})
    monkeypatch.setattr(ci, "invoke_driver", lambda *a: pytest.fail("Native start forbidden"))
    assert ci.run(tmp_path) == 1
    assert ci.read_json(tmp_path / "baseline-preflight.json")["ready"] is False


def test_export_rejects_secret_symlink_oversize_and_overwrite(tmp_path, monkeypatch):
    source = tmp_path / "source.json"
    source.write_text('{"value":"runtime-private-key"}')
    public, manifest = tmp_path / "public", {}
    with pytest.raises(ValueError, match="credential"):
        ci.public_copy(source, Path("record.json"), public, [b"runtime-private-key"], manifest)
    source.write_text("safe evidence")
    link = tmp_path / "linked.json"
    if sys.platform != "win32":
        link.symlink_to(source)
        with pytest.raises(ValueError, match="regular file"):
            ci.public_copy(link, Path("record.json"), public, [], manifest)
    monkeypatch.setattr(ci, "MAX_PUBLIC_FILE_BYTES", 2)
    with pytest.raises(ValueError, match="size limit"):
        ci.public_copy(source, Path("record.json"), public, [], manifest)
    monkeypatch.setattr(ci, "MAX_PUBLIC_FILE_BYTES", 1024)
    ci.public_copy(source, Path("record.json"), public, [], manifest)
    with pytest.raises(FileExistsError):
        ci.public_copy(source, Path("record.json"), public, [], manifest)
    assert manifest["record.json"]["sha256"] == ci.sha256(source)


def test_collect_failure_keeps_all_denominators_and_cannot_authorize_final(tmp_path, monkeypatch):
    ci.write_json(tmp_path / "state.json", {"identities": {"baseline": {}, "candidate": {}}})
    ci.write_json(tmp_path / "inputs.json", {"documents": [], "cases": [
        {"id": cid, "document_key": "explicit-unit-double"} for cid in ci.CASE_IDS]})
    monkeypatch.setattr(ci, "validate_state", lambda _: {})
    monkeypatch.setattr(ci, "require_portable", lambda *a: {"explicit_test_double": True})
    monkeypatch.setattr(ci, "ROOT", tmp_path / "absent-native-runtime")
    assert ci.collect(tmp_path) == 1
    proof = ci.read_json(tmp_path / "public/native-proof.json")
    assert proof["case_denominator_total"] == 8
    assert all(len(value["cases"]) == 4 for value in proof["arms"].values())
    template = ci.read_json(tmp_path / "public/release-template.json")
    assert template["independent_evaluator_authorized"] is False
    assert template["development_gates_completed"] is False
    assert template["native"]["executed_both_arms"] is False
    assert template["native"]["receipts"][0]["sha256"] == ci.sha256(tmp_path / "public/native-proof.json")
    assert proof["final_evaluation"] == "NOT_RUN" and proof["d07_eligible"] is False


def test_native_provisioning_requires_portable_gate_before_any_download(tmp_path, monkeypatch):
    monkeypatch.setattr(ci, "validate_state", lambda _: {"identities": {}})
    with pytest.raises(ValueError, match="Missing"):
        ci.provision(tmp_path)


@pytest.mark.parametrize("failing_gate", [None, "pytest", "internal_exception_with_exit_zero"])
def test_portable_gate_keeps_logs_and_removes_only_its_own_completed_fixtures(tmp_path, monkeypatch, failing_gate):
    state = {"identities": {"explicit_unit_double": True}}
    monkeypatch.setattr(ci, "validate_state", lambda _: state)
    sentinel = tmp_path / "keep-other-work.txt"
    sentinel.write_text("unrelated work")
    output = tmp_path / "evidence"
    output.mkdir()
    calls, temporary = [], []

    def isolated_process_double(command, log, *, timeout_seconds):
        name = command[2]
        calls.append(name)
        if name == "ruff":
            assert command[3:] == ["check", "services", "tools", "tests", "RAG_Local_Agents/tools"]
        log.write_text("explicit unit process double\n")
        if name == "pytest":
            base = Path(command[command.index("--basetemp") + 1])
            temporary.append(base)
            (base / "fixture.txt").write_text("owned temporary fixture")
            Path(command[command.index("--junitxml") + 1]).write_text('<testsuite name="unit-double"/>')
        return {"returncode": 1 if name == failing_gate else 0, "outer_timeout": False,
                "driver_forced_stop": False, "owned_cleanup_verified": True, "interrupted": False,
                "exception_type": "OSError" if failing_gate == "internal_exception_with_exit_zero" else None}

    monkeypatch.setattr(ci, "invoke_driver", isolated_process_double)
    assert ci.portable(output) == int(failing_gate is not None)
    assert calls == ["ruff", "mypy", "pytest"]
    assert sentinel.read_text() == "unrelated work" and not temporary[0].exists()
    assert ci.read_json(output / "portable-gates.json")["ruff_roots"] == list(ci.RUFF_ROOTS)
    if failing_gate:
        with pytest.raises(ValueError, match="did not pass"):
            ci.require_portable(output, state)
    else:
        assert ci.require_portable(output, state)["passed"] is True
        (output / "portable-junit.xml").write_text("changed after validation")
        with pytest.raises(ValueError, match="JUnit identity"):
            ci.require_portable(output, state)


@pytest.mark.skipif(not sys.platform.startswith("linux"), reason="CI ownership is Linux-specific")
@pytest.mark.parametrize("termination", ["driver_exit", "controller_sigterm"])
def test_dead_or_interrupted_driver_cannot_leave_an_orphaned_process_double(tmp_path, termination):
    # A Python process double starts a separate-session child then dies. There
    # is no model or service here. Run the controller in its own process so its
    # child-ownership precondition is independent of pytest/plugin children.
    child = tmp_path / "child.py"
    child.write_text("import time\ntime.sleep(600)\n")
    driver = tmp_path / "driver.py"
    pidfile = tmp_path / "pid.txt"
    driver.write_text("import os, subprocess, sys, time\nfrom pathlib import Path\n"
                      + f"p = subprocess.Popen([sys.executable, {str(child)!r}], start_new_session=True)\n"
                      + f"Path({str(pidfile)!r}).write_text(str(p.pid))\n"
                      + ("time.sleep(0.2)\nos._exit(7)\n" if termination == "driver_exit" else "time.sleep(600)\n"))
    cancellation = ("def cancel_when_ready():\n"
                    + f"    while not Path({str(pidfile)!r}).exists(): time.sleep(0.01)\n"
                    + "    os.kill(os.getpid(), signal.SIGTERM)\n"
                    + "threading.Thread(target=cancel_when_ready, daemon=True).start()\n"
                    if termination == "controller_sigterm" else "")
    controller = ("import json, sys, os, signal, threading, time\nfrom pathlib import Path\n"
                  "from tools.qualification.i7_native_ci import invoke_driver\n"
                  + cancellation
                  + f"print(json.dumps(invoke_driver([sys.executable, {str(driver)!r}], Path({str(tmp_path / 'owned.log')!r}))))\n")
    process = subprocess.run([sys.executable, "-c", controller], cwd=ci.ROOT, capture_output=True, text=True,
                             timeout=15, check=True)
    result = json.loads(process.stdout)
    if termination == "driver_exit":
        assert result["returncode"] == 7 and result["driver_forced_stop"] is True
    else:
        assert result["interrupted"] is True and result["returncode"] != 0
    assert result["owned_cleanup_verified"] is True and result["remaining_owned_processes"] == []
    assert not Path("/proc", pidfile.read_text()).exists()


@pytest.mark.skipif(not sys.platform.startswith("linux"), reason="CI subreaper ownership is Linux-specific")
def test_subreaper_reaps_orphans_while_the_unchanged_fault_test_waits(tmp_path):
    # Exercise the existing real-tree/foreign-process test through the actual
    # CI controller. Reaping only after pytest exits creates a circular wait:
    # pytest waits for a dead grandchild that only the controller can reap.
    command = [sys.executable, "-m", "pytest",
               "tests/unit/test_qualification_fault_check.py::"
               "test_kill_tree_stops_the_whole_tree_without_a_clean_exit_and_spares_other_processes",
               "-q", "-p", "no:cacheprovider", "--basetemp", str(tmp_path / "nested-pytest")]
    log = tmp_path / "worker.log"
    controller = ("import json\nfrom pathlib import Path\n"
                  "from tools.qualification.i7_native_ci import invoke_driver\n"
                  + f"print(json.dumps(invoke_driver({command!r}, Path({str(log)!r}), timeout_seconds=30)))\n")
    result = subprocess.run([sys.executable, "-c", controller], cwd=ci.ROOT, capture_output=True,
                            text=True, timeout=40, check=True)
    receipt = json.loads(result.stdout)
    assert receipt["returncode"] == 0, log.read_text()
    assert receipt["outer_timeout"] is False and receipt["driver_forced_stop"] is False
    assert receipt["owned_cleanup_verified"] is True and receipt["remaining_owned_processes"] == []
    assert receipt["fallback_targeted_processes"] == []
    assert any(item["returncode"] == -9 for item in receipt["reaped_adopted_children"])


def test_workflow_is_minimal_scoped_immutable_and_public_artifact_only():
    workflow = yaml.load((ci.ROOT / ".github/workflows/i7-native.yml").read_text(), Loader=yaml.BaseLoader)
    assert workflow["on"]["push"] == {"branches": ["enhanced_version"], "paths": [".github/workflows/i7-native.yml"]}
    assert set(workflow["on"]) == {"push", "workflow_dispatch"}
    assert workflow["permissions"] == {"contents": "read"}
    assert workflow["concurrency"]["cancel-in-progress"] == "false"
    job = workflow["jobs"]["paired"]
    assert job["runs-on"] == "ubuntu-24.04" and int(job["timeout-minutes"]) <= 210
    uses = [step for step in job["steps"] if "uses" in step]
    assert [step["uses"] for step in uses] == [
        "actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1",
        "actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1",
        "actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9"]
    assert all(step["with"]["persist-credentials"] == "false" for step in uses[:2])
    assert uses[0]["with"]["fetch-depth"] == "0"  # Real source history for documentary freshness checks.
    assert uses[1]["with"]["ref"] == ci.REFERENCE
    assert job["env"]["I7_OUTPUT"] == "/tmp/agentpdfdoc-i7-${{ github.run_id }}-${{ github.run_attempt }}"
    assert uses[-1]["with"]["path"] == "${{ env.I7_OUTPUT }}/public/"
    runs = [step["run"] for step in job["steps"] if "run" in step]
    assert all("$RUNNER_TEMP" not in command for command in runs)
    assert all('--output "$I7_OUTPUT"' in command for command in runs if "i7_native_ci.py" in command)
    assert uses[-1]["with"]["retention-days"] == "1" and uses[-1]["with"]["overwrite"] == "false"
    assert ci.GROUPS == ("e5", "qwen-tokenizer", "qwen-4b-gguf", "qdrant", "ollama")
