"""Run the known I7 native recipe on an isolated Linux CI worker.

The only archive payloads opened are native/cases.json and its three DOCX files.
No heldout, fixture generator, frozen oracle or opening release is loaded.
The existing native driver and its budgets remain unchanged. Public evidence is
allowlisted and bounded; a release template always requires integrator approval.
This is synthetic Linux CI evidence, never a physical 16-GB/D07 qualification.
"""

from __future__ import annotations

import argparse
import copy
import ctypes
import gzip
import hashlib
import json
import os
import platform
import re
import shutil
import signal
import socket
import subprocess
import sys
import tarfile
import tempfile
import time
from contextlib import suppress
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from uuid import UUID

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from tools.qualification import i7_evaluation as identity  # noqa: E402

REFERENCE = "9930d5b434ad23c9f6b2b3e16ce36fda7f0c417c"
PROTOCOL = "I7-PROP-independent-20261206-v1"
ARCHIVE_ROOT = "i7-evaluation-2026-12-06"
ARCHIVE_RELATIVE = Path("RAG_Local_Agents/reports/artifacts") / ARCHIVE_ROOT / (ARCHIVE_ROOT + ".tar.gz")
ARCHIVE_SHA256 = "8bd7aa3cbf2d9fca1cace28a9e6b87e2514ad4c1474b69cb2ce970b9ed8522b8"
NATIVE_HASHES = {
    "cases.json": "045828e1b499d94f4817553be28cd4ed0118bbf05703a30029d9104019581854",
    "i7_native_voltage.docx": "76ebf1c20a62a472d67d27035f70afcdad7b87d04a9355553cba8654dd267b6a",
    "i7_native_current.docx": "ef8207d958bee5041ffa04ef44028872f5fdf60fa5f7dbeb9f0f38a17cbd5e04",
    "i7_native_missing.docx": "f65295bd59a86aadc4afb2ec5f0eee7ed6ee591f7f692a912ff356156d1e5328",
}
CASE_IDS = ("I7-N01", "I7-N02", "I7-N03", "I7-N04")
GROUPS = ("e5", "qwen-tokenizer", "qwen-4b-gguf", "qdrant", "ollama")
RUFF_ROOTS = ("services", "tools", "tests", "RAG_Local_Agents/tools")
COMMON_FILES = ("config/enhanced-4b.yaml", "config/enhanced-4b.lock.json", "config/artifacts.lock.json",
                "pyproject.toml", "uv.lock", "bootstrap.sh")
ORACLE_HASHES = {
    "tools/qualification/relations_benchmark.py": "582dd38ddb970114122d3246ae19f200ff705bc4e3d003e6a7c9accf9018275c",
    "tools/qualification/support_benchmark.py": "0f9ea042729a57349a65cbad7aa0d8d1c0ef9d355cf60bf9ce52b176686102e5",
}
HARNESS_FILES = ("tools/qualification/run_grounded_native.py", "tools/qualification/revision_campaign.py",
                 "tools/qualification/enhanced_campaign.py", "tools/qualification/provision_enhanced_4b.py",
                 "tools/qualification/i7_evaluation.py", "tools/qualification/i7_native_ci.py")
PORTS = {"baseline": (11439, 6339, 6340), "candidate": (11449, 6349, 6350)}
RESERVE_BYTES = 2 * 1024**3
MIN_AVAILABLE_MIB = 5888
MAX_PUBLIC_BYTES = 96 * 1024**2
MAX_PUBLIC_FILE_BYTES = 8 * 1024**2
PUBLIC_RECEIPT_RESERVE = 1024**2


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def sha256(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024**2), b""):
            value.update(block)
    return value.hexdigest()


def fingerprint(value: Any) -> str:
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                     separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def read_json(path: Path) -> dict:
    require(path.is_file() and not path.is_symlink() and path.stat().st_size <= MAX_PUBLIC_FILE_BYTES,
            "Missing, linked or oversized JSON evidence: " + path.name)
    value = json.loads(path.read_text(encoding="utf-8"))
    require(isinstance(value, dict), "Expected JSON object: " + path.name)
    return value


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2, allow_nan=False)
        stream.write("\n")


def identities(baseline: Path, candidate: Path, candidate_sha: str) -> dict:
    require(baseline.resolve() != candidate.resolve(), "Distinct exact checkouts are required")
    require(bool(re.fullmatch(r"[0-9a-f]{40}", candidate_sha)), "Candidate must be a full commit SHA")
    result = {}
    for label, root, expected in (("baseline", baseline, REFERENCE), ("candidate", candidate, candidate_sha)):
        require(identity.git_head(root) == expected, label + " HEAD differs from its frozen SHA")
        require(identity.source_manifest(root) == identity.git_source_manifest(root, expected),
                label + " service tree differs from committed blobs")
        changed = subprocess.check_output(["git", "diff", "--name-only", "HEAD", "--"], cwd=root)
        require(not changed, label + " has tracked working-tree changes")
        result[label] = {"git_head": expected, "source_manifest_sha256": identity.source_manifest_digest(root),
                         "common_files": {name: sha256(root / name) for name in COMMON_FILES}}
    require(result["baseline"]["common_files"] == result["candidate"]["common_files"],
            "Profiles, models or dependency locks differ between arms")
    for name, expected_hash in ORACLE_HASHES.items():
        require(sha256(candidate / name) == expected_hash, "Existing native-review helper changed: " + name)
    result["harness_files"] = {name: sha256(candidate / name) for name in HARNESS_FILES}
    return result


def validate_state(output: Path) -> dict:
    state = read_json(output / "state.json")
    current = identities(Path(state["baseline"]), Path(state["candidate"]), state["candidate_sha"])
    require(current == state["identities"], "Sources changed after native preparation")
    require(sha256(output / "inputs.json") == state["inputs_sha256"], "Native inputs changed")
    for name, digest in NATIVE_HASHES.items():
        require(sha256(output / "native" / name) == digest, "Known native original/annotation changed")
    return state


def unpack_native(archive_path: Path, destination: Path) -> dict:
    require(sha256(archive_path) == ARCHIVE_SHA256, "Reserved archive identity changed")
    destination.mkdir(parents=True, exist_ok=False)
    allowed = {ARCHIVE_ROOT + "/native/" + name: name for name in NATIVE_HASHES}
    found = set()
    with tarfile.open(archive_path, "r:gz") as archive:
        # Header traversal does not parse or extract any reserved payload.
        for member in archive:
            if member.name not in allowed:
                continue
            name = allowed[member.name]
            require(name not in found and member.isfile() and member.size <= 100_000,
                    "Duplicate, nonregular or oversized native member")
            source = archive.extractfile(member)
            require(source is not None, "Native member cannot be read")
            assert source is not None
            with source:
                payload = source.read(100_001)
            require(hashlib.sha256(payload).hexdigest() == NATIVE_HASHES[name], "Native member hash mismatch")
            with (destination / name).open("xb") as target:
                target.write(payload)
            found.add(name)
    require(found == set(NATIVE_HASHES), "Known native archive members are missing")
    native = read_json(destination / "cases.json")
    require([case["id"] for case in native["cases"]] == list(CASE_IDS), "Known native roster changed")
    require(set(native["files"]) == set(NATIVE_HASHES) - {"cases.json"}, "Native originals changed")
    documents = [{"key": Path(name).stem, "path": "native/" + name, "format": "docx",
                  "sha256": metadata["sha256"]} for name, metadata in native["files"].items()]
    cases = []
    for case in native["cases"]:
        require(case["file"] in native["files"], "Unknown native original")
        key = Path(case["file"]).stem
        cases.append({"id": case["id"], "question": case["question"], "mode": "question", "repeats": 1,
                      "document_key": key, "scope": {"kind": "documents", "document_keys": [key]},
                      "annotation": case})
    return {"schema_version": 1, "protocol_id": native["protocol_id"], "kind": "known synthetic native regression",
            "source_manifest_sha256": NATIVE_HASHES["cases.json"], "documents": documents, "cases": cases}


def resource_snapshot(directory: Path) -> dict:
    memory = {}
    if Path("/proc/meminfo").exists():
        for line in Path("/proc/meminfo").read_text().splitlines():
            name, value = line.split(":", 1)
            if name in {"MemTotal", "MemAvailable", "SwapTotal", "SwapFree"}:
                memory[name + "_mib"] = int(value.strip().split()[0]) / 1024
    cgroup = Path("/sys/fs/cgroup/memory.max")
    return {"utc": datetime.now(UTC).isoformat(), "platform": platform.platform(), "python": sys.version,
            "logical_cpus": os.cpu_count(), "affinity": sorted(os.sched_getaffinity(0)),
            "memory": memory, "cgroup_memory_max": cgroup.read_text().strip() if cgroup.exists() else None,
            "disk_free_bytes": shutil.disk_usage(directory).free, "github_hosted_ci": os.getenv("GITHUB_ACTIONS") == "true",
            "physical_16gb_qualification": False, "d07_eligible": False}


def require_test_safe_output(output: Path) -> None:
    """Respect the existing pytest account guard before creating any evidence.

    GitHub's RUNNER_TEMP lives under the real account home. The test suite
    permits its repository and the system temporary directory, not every
    runner-owned path. Keep that guard unchanged and reject this configuration
    before freezing inputs or collecting thousands of setup errors.
    """
    require(sys.platform.startswith("linux"), "Native CI preparation requires Linux")
    import pwd

    account_home = Path(pwd.getpwuid(os.getuid()).pw_dir).resolve()
    require(not output.resolve().is_relative_to(account_home),
            "Evidence/test output is under the real account home; use a dedicated /tmp directory")


def prepare(args: argparse.Namespace) -> int:
    baseline, candidate = args.baseline.resolve(strict=True), args.candidate.resolve(strict=True)
    require(candidate == ROOT, "Run the orchestrator from the candidate checkout")
    output = args.output.resolve()
    require(not any(output.is_relative_to(root) for root in (baseline, candidate)), "Evidence must be outside checkouts")
    require_test_safe_output(output)
    frozen = identities(baseline, candidate, args.candidate_sha)
    output.mkdir(parents=True, exist_ok=False)
    output.chmod(0o700)
    inputs = unpack_native(candidate / ARCHIVE_RELATIVE, output / "native")
    write_json(output / "inputs.json", inputs)
    write_json(output / "state.json", {
        "protocol_id": PROTOCOL, "baseline": str(baseline), "candidate": str(candidate),
        "candidate_sha": args.candidate_sha, "identities": frozen, "inputs_sha256": sha256(output / "inputs.json"),
        "archive_sha256": ARCHIVE_SHA256, "final_evaluation": "NOT_RUN", "opening_authorized": False,
        "case_order": list(CASE_IDS), "positions_per_arm": 4,
        "ci": {name: os.getenv(name) for name in ("GITHUB_RUN_ID", "GITHUB_RUN_ATTEMPT", "GITHUB_SHA", "GITHUB_REPOSITORY")},
        "prepared_environment": resource_snapshot(output),
    })
    return 0


def archive_expanded_bytes(path: Path) -> int:
    """Measure locked archive headers before extraction, preserving the disk reserve."""
    with path.open("rb") as raw:
        if path.name.endswith(".tar.zst"):
            import zstandard
            reader: Any = zstandard.ZstdDecompressor(max_window_size=1 << 27).stream_reader(
                raw, read_across_frames=True, closefd=False)
        else:
            reader = gzip.GzipFile(fileobj=raw, mode="rb")
        with reader, tarfile.open(fileobj=reader, mode="r|") as archive:
            return sum(member.size for member in archive if member.isfile())


def portable(output: Path) -> int:
    """Gate the exact checkout, retaining logs and removing only owned test fixtures."""
    state = validate_state(output)
    basetemp = Path(tempfile.mkdtemp(prefix="i7-portable-tests-", dir=output.parent))
    commands = (
        # Active-code gate from the README, plus documentary tooling. Historical
        # executed capture scripts under reports/artifacts retain their bytes.
        ("ruff", [sys.executable, "-m", "ruff", "check", *RUFF_ROOTS], 300),
        ("mypy", [sys.executable, "-m", "mypy"], 600),
        ("pytest", [sys.executable, "-m", "pytest", "tests", "-q", "-ra", "-m",
                    "not integration and not slow and not acceptance", "--basetemp", str(basetemp),
                    "--junitxml", str(output / "portable-junit.xml")], 1800),
    )
    results: list[dict[str, Any]] = []
    try:
        for name, command, deadline in commands:
            log = output / ("portable-" + name + ".log")
            outcome = invoke_driver(command, log, timeout_seconds=deadline)
            results.append({"name": name, "command": command, **outcome,
                            "timeout": outcome["outer_timeout"], "deadline_seconds": deadline, "log": log.name,
                            "sha256": sha256(log), "bytes": log.stat().st_size})
            if outcome["interrupted"] or not outcome["owned_cleanup_verified"]:
                break
    finally:
        # This exact directory was created above for pytest --basetemp. No
        # shared pytest cache, model, output or pre-existing directory is removed.
        shutil.rmtree(basetemp)
    validate_state(output)
    junit = output / "portable-junit.xml"
    passed = len(results) == 3 and all(item["returncode"] == 0 and not item["timeout"]
        and not item["driver_forced_stop"] and not item["interrupted"] and item["owned_cleanup_verified"]
        and item.get("exception_type") is None
        for item in results)
    passed = passed and junit.is_file() and all(item["bytes"] <= MAX_PUBLIC_FILE_BYTES for item in results)
    if junit.is_file():
        passed = passed and junit.stat().st_size <= MAX_PUBLIC_FILE_BYTES
    write_json(output / "portable-gates.json", {
        "passed": passed, "results": results, "identity_sha256": fingerprint(state["identities"]),
        "junit_sha256": sha256(junit) if junit.is_file() else None,
        "owned_test_fixtures_removed": not basetemp.exists(), "native_qualification": False,
        "ruff_roots": list(RUFF_ROOTS), "archived_scripts": "Preserved byte-for-byte as historical evidence, outside active-code lint roots.",
    })
    return 0 if passed else 1


def require_portable(output: Path, state: dict) -> dict:
    gate = read_json(output / "portable-gates.json")
    require(gate.get("passed") is True and gate.get("identity_sha256") == fingerprint(state["identities"]),
            "Portable checks did not pass for this exact source identity")
    require([item["name"] for item in gate["results"]] == ["ruff", "mypy", "pytest"], "Portable check roster changed")
    for item in gate["results"]:
        require(item["returncode"] == 0 and item["timeout"] is False and item["interrupted"] is False
                and item["driver_forced_stop"] is False and item["owned_cleanup_verified"] is True
                and item.get("exception_type") is None
                and sha256(output / ("portable-" + item["name"] + ".log")) == item["sha256"],
                "Portable check evidence differs from its receipt")
    require(sha256(output / "portable-junit.xml") == gate["junit_sha256"], "JUnit identity changed")
    return gate


def provision(output: Path) -> int:
    state = validate_state(output)
    require_portable(output, state)
    require(Path(state["candidate"]) == ROOT, "Provision only the candidate's isolated runtime")
    from services.runtime.artifacts import download, extract_verified_archive
    from services.runtime.platforms import entries_for_platform

    lock = read_json(ROOT / "config/artifacts.lock.json")
    manifests, files = {}, {}
    for group in GROUPS:
        entries = entries_for_platform(lock["groups"][group])
        if group == "qwen-tokenizer":
            entries = [entry for entry in entries if entry.get("model_id") == "Qwen/Qwen3-4B"]
        require(bool(entries), "Missing native locked group: " + group)
        records = []
        for entry in entries:
            target = ROOT / entry["target"]
            record = download(entry, target)
            if entry.get("extract_to"):
                expanded = archive_expanded_bytes(target)
                require(shutil.disk_usage(ROOT).free >= expanded + RESERVE_BYTES,
                        "Archive expansion would consume the existing 2-GiB reserve: " + group)
                extracted = extract_verified_archive(target, ROOT / entry["extract_to"])
                record.update(extracted_files=extracted["files"], extracted_links=extracted["links"])
                files.update({item["path"]: item["sha256"] for item in extracted["files"]})
                # Only this verified, redundant download cache is removed. The
                # installed bytes and all original DOCX/model assets remain.
                require(target.resolve().is_relative_to((ROOT / ".runtime/cache/downloads").resolve()),
                        "Unexpected archive cache location")
                target.unlink()
                record["download_cache_removed_after_verified_extraction"] = True
            else:
                files[entry["target"]] = record["sha256"]
            records.append(record)
        manifests[group] = records
        write_json(output / ("provision-" + group + ".json"), {"records": records, "environment": resource_snapshot(output)})
    write_json(ROOT / ".runtime/manifests/artifacts.json", manifests)
    model = read_json(ROOT / "config/enhanced-4b.lock.json")
    blob = ROOT / ".runtime/models/ollama/blobs" / ("sha256-" + model["gguf"]["sha256"])
    require(sha256(blob) == model["gguf"]["sha256"], "Model blob differs from the enhanced lock")
    alias = ROOT / ".runtime/models/Qwen3-4B-Q4_K_M.gguf"
    require(not alias.exists() and not alias.is_symlink(), "GGUF alias already exists")
    alias.symlink_to(blob)
    write_json(output / "assets.json", {"files": files, "groups": list(GROUPS), "gguf_alias": str(alias),
                                       "gguf_sha256": model["gguf"]["sha256"], "network_phase": "explicit provisioning only"})
    validate_state(output)
    return 0


def verify_assets(output: Path) -> dict:
    assets = read_json(output / "assets.json")
    require(assets["groups"] == list(GROUPS), "Native asset roster changed")
    for relative, expected in assets["files"].items():
        path = ROOT / relative
        require(path.resolve().is_relative_to((ROOT / ".runtime").resolve()) and sha256(path) == expected,
                "Provisioned native asset changed: " + relative)
    require(sha256(Path(assets["gguf_alias"])) == assets["gguf_sha256"], "GGUF alias changed")
    return assets


def listeners_closed(ports: tuple[int, ...]) -> bool:
    for port in ports:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
            # Same probe option as the existing native driver, allowing only
            # TIME_WAIT reuse; an active loopback listener remains a failure.
            probe.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                probe.bind(("127.0.0.1", port))
            except OSError:
                return False
    return True


def stop_verified(arm: Path, ports: tuple[int, ...]) -> bool:
    path = arm / "service-stop.json"
    if not path.is_file():
        return False
    value = read_json(path)
    owned = value.get("owned_services", [])
    return (len(owned) >= 2 and value.get("all_owned_services_stopped") is True
            and all(item.get("owned_group_empty") is True and item.get("leader_reaped") is True
                    and item.get("remaining_group_members") == [] for item in owned) and listeners_closed(ports))


def invoke_driver(command: list[str], log: Path, *, timeout_seconds: int = 2300) -> dict:
    """Own the complete worker tree, including children orphaned by a dead driver.

    Linux PR_SET_CHILD_SUBREAPER reparents only our descendants to this process;
    psutil checks PID creation identity before signals. PosixJob keeps its group
    leader unreaped until close. No unrelated process or listener is terminated.
    Sources: man7.org/linux/man-pages/man2/PR_SET_CHILD_SUBREAPER.2const.html
    and the existing services/runtime/posix_process.py ownership contract.
    """
    require(sys.platform.startswith("linux"), "Native CI worker ownership requires Linux")
    import psutil

    from services.runtime.posix_process import PosixJob

    require(not psutil.Process().children(recursive=True), "Worker controller already owns unrelated children")
    require(not log.exists(), "Worker log already exists")
    job, process = PosixJob(), None
    libc = ctypes.CDLL(None, use_errno=True)
    previous_subreaper = ctypes.c_int()
    if libc.prctl(37, ctypes.byref(previous_subreaper), 0, 0, 0) != 0 or libc.prctl(36, 1, 0, 0, 0) != 0:
        raise OSError(ctypes.get_errno(), "Cannot establish scoped child subreaper")
    old_handlers = {signum: signal.getsignal(signum) for signum in (signal.SIGINT, signal.SIGTERM)}

    def interrupt(_signum, _frame):
        raise KeyboardInterrupt

    expired = forced = interrupted = False
    exception = None
    result = None
    targeted: list[dict[str, Any]] = []
    remaining: list[dict[str, Any]] = []
    reaped_orphans: list[dict[str, Any]] = []

    def reap_adopted_zombies() -> None:
        # Subreaper ownership also brings the obligation to reap while the
        # worker is running. A worker may itself wait for an orphaned child's
        # disappearance. Only direct, already-dead adopted children are reaped;
        # the PosixJob leader retains its PID until close reserves its group.
        for child in psutil.Process().children():
            if process is not None and child.pid == process.pid:
                continue
            with suppress(psutil.Error, ChildProcessError, ProcessLookupError):
                if child.status() != psutil.STATUS_ZOMBIE:
                    continue
                created = child.create_time()
                pid, status = os.waitpid(child.pid, os.WNOHANG)
                if pid:
                    reaped_orphans.append({"pid": pid, "created_at": created,
                                           "returncode": os.waitstatus_to_exitcode(status)})

    def wait_driver(seconds: float) -> int:
        assert process is not None
        deadline = time.monotonic() + seconds
        while True:
            reap_adopted_zombies()
            code = process.poll()  # WNOWAIT: never steal the owned leader's status.
            if code is not None:
                return code
            remaining_seconds = deadline - time.monotonic()
            if remaining_seconds <= 0:
                raise TimeoutError("Worker deadline expired")
            time.sleep(min(0.1, remaining_seconds))

    try:
        for signum in old_handlers:
            signal.signal(signum, interrupt)
        process = job.launch(command, cwd=ROOT, env=dict(os.environ), log_path=log)
        try:
            result = wait_driver(timeout_seconds)
        except TimeoutError:
            expired = True
    except BaseException as error:
        interrupted = isinstance(error, KeyboardInterrupt)
        exception = type(error).__name__
    finally:
        # Preserve a short cleanup window on catchable interruption. SIGKILL of
        # the controller/VM cannot produce a successful receipt.
        for signum in old_handlers:
            signal.signal(signum, signal.SIG_IGN)
        try:
            if process is not None and process.poll() is None:
                process.interrupt(signal.SIGINT)
                try:
                    result = wait_driver(60)
                except TimeoutError:
                    forced = True
            job.close()
            if process is not None:
                result = process.poll()
            deadline = time.monotonic() + 5
            while True:
                reap_adopted_zombies()
                children = psutil.Process().children(recursive=True)
                if not children:
                    break
                # They can now be adopted direct children (including leaders
                # of separate native sessions), so process-group-only cleanup
                # would miss them. Process.kill verifies creation identity.
                for child in reversed(children):
                    with suppress(psutil.Error):
                        if child.status() != psutil.STATUS_ZOMBIE:
                            forced = True
                            targeted.append({"pid": child.pid, "created_at": child.create_time()})
                            child.kill()
                if time.monotonic() >= deadline:
                    remaining = [{"pid": child.pid, "created_at": child.create_time()}
                                 for child in psutil.Process().children(recursive=True)]
                    break
                time.sleep(0.05)
        finally:
            libc.prctl(36, previous_subreaper.value, 0, 0, 0)
            for signum, handler in old_handlers.items():
                signal.signal(signum, handler)
    if exception is not None and result in {None, 0}:
        result = 130 if interrupted else 1
    return {"returncode": result, "outer_timeout": expired, "driver_forced_stop": forced,
            "interrupted": interrupted, "exception_type": exception, "outer_deadline_seconds": timeout_seconds,
            "owned_cleanup_verified": not remaining and (process is None or process.reaped),
            "fallback_targeted_processes": targeted, "remaining_owned_processes": remaining,
            "reaped_adopted_children": reaped_orphans}


def run(output: Path) -> int:
    state = validate_state(output)
    require_portable(output, state)
    verify_assets(output)
    import yaml

    from services.runtime.resources import admission_requirement

    profile = yaml.safe_load((ROOT / "config/enhanced-4b.yaml").read_text())
    minimum = admission_requirement(profile["resources"], "generation")["required_available_mib"]
    require(minimum >= MIN_AVAILABLE_MIB, "Generation admission was weakened")
    result: dict[str, Any] = {"case_denominator_per_arm": 4, "attempts": [], "final_evaluation": "NOT_RUN"}
    for label in ("baseline", "candidate"):
        validate_state(output)
        before = resource_snapshot(output)
        ready = (before["disk_free_bytes"] >= RESERVE_BYTES
                 and before["memory"].get("MemAvailable_mib", 0) >= minimum and listeners_closed(PORTS[label]))
        write_json(output / (label + "-preflight.json"), {
            "ready": ready, "required_available_mib": minimum, "disk_reserve_bytes": RESERVE_BYTES, "observed": before})
        if not ready:
            result["attempts"].append({"arm": label, "status": "BLOCKED_BEFORE_NATIVE_START"})
            break
        arm = output / "private" / label
        arm.parent.mkdir(parents=True, exist_ok=True)
        command = [sys.executable, str(ROOT / "tools/qualification/run_grounded_native.py"),
                   "--application-root", state[label], "--label", label, "--inputs", str(output / "inputs.json"),
                   "--output", str(arm), "--ollama-port", str(PORTS[label][0]), "--qdrant-port", str(PORTS[label][1]),
                   "--transport", "direct"]
        outcome = invoke_driver(command, output / (label + "-driver.log"))
        stopped = stop_verified(arm, PORTS[label])
        write_json(output / (label + "-outcome.json"), {
            **outcome, "stops_verified": stopped, "listener_ports": list(PORTS[label]),
            "after": resource_snapshot(output)})
        result["attempts"].append({"arm": label, **outcome, "stops_verified": stopped})
        validate_state(output)
        verify_assets(output)
        if not stopped or outcome["driver_forced_stop"] or outcome["interrupted"] or not outcome["owned_cleanup_verified"]:
            break  # Do not start another heavy arm when the first stop is unknown.
    write_json(output / "execution.json", result)
    return 0 if len(result["attempts"]) == 2 and all(
        item.get("returncode") == 0 and not item.get("outer_timeout") and item.get("stops_verified")
        and item.get("owned_cleanup_verified") and not item.get("interrupted")
        and item.get("driver_forced_stop") is False and item.get("exception_type") is None
        for item in result["attempts"]) else 1


def comparison_profile(profile: dict) -> dict:
    value = copy.deepcopy(profile)
    for group, keys in {"app": ("data_dir",), "sqlite": ("path",), "llm": ("base_url",), "qdrant": ("url", "collection"),
                        "runtime": ("host_lock_path", "huggingface_cache_dir")}.items():
        for key in keys:
            value.get(group, {}).pop(key, None)
    return value


def review_case(case: dict, record: dict, binding: dict, extraction: dict, trace: list[dict], model: dict,
                *, profile_sha256: str) -> dict:
    """Bind known annotations to actual UUIDs, then use the unchanged pure oracle.

    This reviews already executed native evidence. It never runs a contract
    fixture or reads the reserved bundle's oracle/heldout payloads.
    """
    from services.api.schemas import Scope
    from services.ingestion.office.pipeline import office_content_hash
    from tools.qualification.relations_benchmark import classify

    native = case["annotation"]
    run_record, metrics = record["run"], record["run"].get("metrics", {})
    expected_sha = NATIVE_HASHES[native["file"]]
    require(record["case_id"] == case["id"] and record["repeat"] == 0, "Wrong native attempt identity")
    require(run_record["question"] == case["question"], "Native question changed")
    require(record.get("profile_sha256") == profile_sha256, "Case profile differs from its frozen arm")
    expected_scope = Scope(kind="documents", documentIds=[binding["document_id"]]).model_dump()
    require(record["scope"] == expected_scope and run_record["scope"] == expected_scope,
            "Native scope differs from the real imported document")
    require(extraction.get("sha256") == expected_sha and extraction.get("format") == "docx", "Original extraction identity mismatch")
    require(office_content_hash(extraction) == extraction.get("source_hash"), "Native extraction content hash mismatch")
    literal = native["required_literal"]
    blocks = [b for unit in extraction["units"] for b in unit.get("blocks", []) if b.get("raw_text", b.get("text")) == literal]
    require(bool(blocks) and all(b.get("source_text_hash") == hashlib.sha256(literal.encode()).hexdigest()
                                for b in blocks), "Frozen native literal is unresolved in the real extraction")
    phases = {row["phase"]: row for row in trace}
    require({"query.start", "retrieval", "evidence.ledger", "answer.rendered_support_ledger", "query.done"} <= set(phases),
            "Native retrieval/ledger/terminal trace is incomplete")
    start = phases["query.start"]["data"]
    require(start.get("query_id") == run_record["query_id"] and start.get("question") == case["question"]
            and start.get("mode") == case["mode"] and start.get("profile_sha256") == profile_sha256,
            "Trace belongs to another native query/profile")
    snapshot = start["scope_snapshot"]
    require(Scope.model_validate(snapshot["scope"]).model_dump() == expected_scope
            and snapshot["generations"] == [binding["generation_id"]]
            and snapshot["versions"] == {binding["generation_id"]: binding["version_id"]}
            and snapshot["documents"] == {binding["generation_id"]: binding["document_id"]}
            and snapshot.get("block_ids") is None and snapshot.get("page_indices") is None and not snapshot.get("spans"),
            "Trace scope snapshot differs from the native document/version/generation")
    source_identities = start["source_identities"]
    require(len(source_identities) == 1 and all(source_identities[0].get(key) == expected for key, expected in {
        "generation_id": binding["generation_id"], "version_id": binding["version_id"], "format": "docx",
        "original_sha256": expected_sha, "extraction_revision_id": extraction["extraction_revision_id"],
        "extraction_fingerprint": extraction["pipeline_fingerprint"], "source_hash": extraction["source_hash"]}.items()),
        "Trace source identities differ from real extraction")
    initial = phases["evidence.ledger"]["data"]
    evidence = initial["ledger"]
    rendered = phases["answer.rendered_support_ledger"]["data"]
    require(rendered["text"] == run_record["answer"]
            and rendered["answer_sha256"] == hashlib.sha256(run_record["answer"].encode()).hexdigest(),
            "Published answer differs from its rendered trace")
    structured = metrics.get("structured_answer", {})
    require(initial["sha256"] == fingerprint(evidence) == structured.get("support_ledger_sha256")
            and rendered["sha256"] == fingerprint(rendered["ledger"]) == structured.get("rendered_support_ledger_sha256")
            and rendered["catalogue_sha256"] == rendered["ledger"]["catalogue_sha256"] == structured.get("catalogue_sha256")
            and rendered["validation"].get("status") == "passed"
            and rendered["validation"].get("answer_sha256") == rendered["answer_sha256"],
            "Native support ledger hashes/validation are not linked to published metrics")
    terminal = phases["query.done"]["data"]
    require(terminal.get("persistence_confirmed") is True and terminal.get("state") == run_record["state"]
            and terminal.get("text") == run_record["answer"], "Published terminal is not confirmed by the trace")
    references = [ref for ref in evidence["references"] if isinstance(ref.get("literal"), dict)
                  and literal in ref["literal"].get("text", "")]
    require(bool(references), "Native literal is absent from the retrieved evidence ledger")
    for ref in references:
        require(all(ref.get(key) == expected for key, expected in {
            "document_id": binding["document_id"], "version_id": binding["version_id"],
            "generation_id": binding["generation_id"], "source_file_sha256": expected_sha,
            "extraction_revision_id": extraction["extraction_revision_id"], "extraction_method": "office_native"}.items())
                and bool(ref.get("source_ids")), "Native reference is not bound to the real extracted original")
    called = metrics.get("model_called")
    actual = metrics.get("verified_model_identity", {})
    real_model = (called is False or (called is True and actual.get("digest") == model["model"]["digest"]
                  and actual.get("manifest_sha256") == model["_file_sha256"]
                  and metrics.get("llm_execution", {}).get("mode") == "cpu"
                  and isinstance(metrics.get("eval_count"), int) and metrics["eval_count"] > 0))
    sources = [{"id": ref["id"], "document_id": ref["document_id"], "source_ids": ref["source_ids"],
                "text": ref["literal"]["text"]} for ref in references]
    expected: dict[str, Any] = {"exact_support": native["exact_support"],
        "status_classes": ["covered"] if native["exact_support"] else ["partial", "ambiguous", "conflict"],
        "allowed_relations": [], "forbidden_relations": [], "required_relation_groups": [], "comparisons": [],
        "forbidden_comparison_conclusions": ["equal", "different"],
        "required_literals": [{"text": literal, "reference_id": sources[0]["id"],
                               "alternative_reference_ids": [source["id"] for source in sources]}]}
    for kind in ("allowed", "forbidden"):
        for index, fact in enumerate(native[kind]):
            group = []
            for ref in references:
                fact_id = f"{kind}-{index}-{ref['id']}"
                expected[kind + "_relations"].append({**fact, "id": fact_id, "reference_id": ref["id"],
                    "document_id": binding["document_id"], "values": [fact["value"]], "annotation_span": {"text": literal}})
                group.append(fact_id)
            if kind == "allowed":
                expected["required_relation_groups"].append(group)
    events = [json.loads(item["data_json"]) for item in record["events"] if item["type"] == "structured_answer"]
    publication: dict[str, Any] = next((item for item in reversed(events) if item.get("status") == "validated"), {})
    require(all(publication.get(key) == structured.get(key) for key in (
        "catalogue_sha256", "support_ledger_sha256", "rendered_support_ledger_sha256", "answer_contract")),
        "Public structured event differs from the persisted result")
    cited_sources = {item.get("source_id") for item in record["citations"]
                     if item.get("document_id") == binding["document_id"]
                     and item.get("version_id") == binding["version_id"]
                     and item.get("generation_id") == binding["generation_id"]}
    require(bool(cited_sources) and all(marker.get("source_id") in cited_sources
                                       for marker in publication.get("citation_spans", [])),
            "Published citation is missing or outside the native original")
    observed = classify({"sources": sources, "expected": expected}, {
        "text": run_record["answer"], "answer_contract": metrics.get("structured_answer", {}).get("answer_contract"),
        "support_ledger": rendered["ledger"], "citation_spans": publication.get("citation_spans", [])})
    complete = run_record.get("state") == "done" and record.get("harness_timeout") is False and real_model
    return {"case_id": case["id"], "native_complete": complete, "real_model_when_called": real_model,
            "model_called": called, "query_id": run_record["query_id"], "documentary": observed,
            "passed": complete and observed["passed"], "annotation_binding": {
                "original_sha256": expected_sha, "document_id": binding["document_id"],
                "version_id": binding["version_id"], "generation_id": binding["generation_id"],
                "extraction_revision_id": extraction["extraction_revision_id"], "reference_ids": [r["id"] for r in references]}}


def runtime_secrets(output: Path) -> list[bytes]:
    secrets = []
    for label in PORTS:
        config = output / "private" / label / "qdrant.yaml"
        if config.is_file():
            match = re.search(r"(?m)^\s*api_key:\s*['\"]?([A-Za-z0-9_-]+)", config.read_text())
            require(match is not None, "Cannot identify runtime credential for export screening")
            assert match is not None
            secrets.append(match[1].encode())
    return secrets


def public_copy(source: Path, relative: Path, destination: Path, secrets: list[bytes], manifest: dict) -> None:
    require(source.is_file() and not source.is_symlink(), "Public evidence must be a regular file")
    require(not relative.is_absolute() and ".." not in relative.parts, "Public output path escape")
    size = source.stat().st_size
    require(size <= MAX_PUBLIC_FILE_BYTES and sum(item["bytes"] for item in manifest.values()) + size <= MAX_PUBLIC_BYTES - PUBLIC_RECEIPT_RESERVE,
            "Public evidence size limit exceeded; no truncated success")
    payload = source.read_bytes()
    require(not any(secret in payload for secret in secrets), "Runtime credential detected; file not published")
    target = destination / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("xb") as stream:
        stream.write(payload)
    manifest[relative.as_posix()] = {"sha256": hashlib.sha256(payload).hexdigest(), "bytes": size}


def collect(output: Path) -> int:
    public = output / "public"
    public.mkdir(parents=True, exist_ok=False)
    manifest: dict[str, dict] = {}
    failures, reviews = [], {}
    state = read_json(output / "state.json") if (output / "state.json").is_file() else {}
    secrets = runtime_secrets(output)

    def export(path: Path, relative: Path | None = None) -> None:
        if path.is_file():
            try:
                public_copy(path, relative or path.relative_to(output), public, secrets, manifest)
            except (ValueError, OSError) as error:
                failures.append({"file": path.name, "error": str(error)})

    # Exact selection, no recursive copy of a runtime or the reserved archive.
    for name in ("state.json", "inputs.json", "assets.json", "execution.json", "portable-gates.json",
                 "portable-ruff.log", "portable-mypy.log", "portable-pytest.log", "portable-junit.xml"):
        export(output / name)
    for name in NATIVE_HASHES:
        export(output / "native" / name)
    for group in GROUPS:
        export(output / ("provision-" + group + ".json"))
    identities_valid = False
    try:
        validate_state(output)
        require_portable(output, state)
        identities_valid = True
    except (ValueError, OSError, KeyError, subprocess.CalledProcessError) as error:
        failures.append({"stage": "identity", "error": str(error)})
    inputs = read_json(output / "inputs.json") if (output / "inputs.json").is_file() else {"cases": [], "documents": []}
    model_path = ROOT / ".runtime/manifests/qwen3-4b-enhanced.json"
    model = read_json(model_path) if model_path.is_file() else {}
    model_valid = False
    if model:
        export(model_path, Path("model-identity.json"))
        model["_file_sha256"] = sha256(model_path)
        model_lock = read_json(ROOT / "config/enhanced-4b.lock.json")
        details = model.get("native_show", {}).get("details", {})
        model_valid = (model.get("source_sha256") == model_lock["gguf"]["sha256"]
                       and model.get("lock_sha256") == sha256(ROOT / "config/enhanced-4b.lock.json")
                       and model.get("verified_inputs", {}).get("tokenizer_sha256") == model_lock["tokenizer"]["files"]
                       and details.get("family") == model_lock["family"]
                       and details.get("parameter_size") == model_lock["parameter_size"]
                       and details.get("quantization_level") == model_lock["quantization"])
    profiles = []
    for label in PORTS:
        arm = output / "private" / label
        measurements = arm / "measurements"
        for suffix in ("preflight", "outcome"):
            export(output / (label + "-" + suffix + ".json"))
        for name in ("service-stop.json", "measurement-process.json"):
            export(arm / name)
        for name in ("protocol-frozen.json", "bindings.json", "source-stability.json", "code-manifest.json",
                     "memory-peaks.json", "block-failure.json"):
            export(measurements / name)
        frozen = measurements / "protocol-frozen.json"
        if frozen.is_file():
            profiles.append(comparison_profile(read_json(frozen)["profile"]))
        for doc in inputs["documents"]:
            export(measurements / (doc["key"] + ".extraction.json"))
        items = []
        for case in inputs["cases"]:
            stem = case["id"] + "-" + label + "-0"
            export(measurements / (stem + ".attempt-start.json"))
            record_path = measurements / (stem + ".json")
            export(record_path)
            try:
                record = read_json(record_path)
                require(record.get("variant") == label, "Record belongs to the other arm")
                query_id = str(UUID(record["run"]["query_id"]))
                trace_path = measurements / "data/traces" / (query_id + ".jsonl")
                export(trace_path)
                from services.api.execution_trace import read_verified_trace
                trace = read_verified_trace(trace_path, max_bytes=MAX_PUBLIC_FILE_BYTES)
                binding = read_json(measurements / "bindings.json")[case["document_key"]]
                extraction = read_json(measurements / (case["document_key"] + ".extraction.json"))
                arm_profile = read_json(measurements / "protocol-frozen.json")["profile"]
                items.append(review_case(case, record, binding, extraction, trace, model,
                                         profile_sha256=fingerprint(arm_profile)))
            except (ValueError, OSError, KeyError, TypeError, ImportError) as error:
                items.append({"case_id": case["id"], "native_complete": False, "passed": False,
                              "status": "ERROR_OR_NOT_RUN", "error": str(error)})
        process_valid = False
        try:
            outcome = read_json(output / (label + "-outcome.json"))
            measured = read_json(arm / "measurement-process.json")
            stability = read_json(measurements / "source-stability.json")
            frozen_protocol = read_json(measurements / "protocol-frozen.json")
            code = read_json(measurements / "code-manifest.json")
            committed = identity.source_manifest(Path(state[label]))
            expected_code = {**committed, "tools/qualification/enhanced_campaign.py": sha256(
                Path(state[label]) / "tools/qualification/enhanced_campaign.py")}
            process_valid = (outcome.get("returncode") == 0 and outcome.get("outer_timeout") is False
                and outcome.get("driver_forced_stop") is False and outcome.get("interrupted") is False
                and outcome.get("exception_type") is None and outcome.get("owned_cleanup_verified") is True
                and measured.get("observed_returncode") == 0
                and measured.get("harness_timeout") is False and measured.get("transport") == "direct"
                and stability.get("changed_since_freeze") == [] and frozen_protocol.get("case_order") == list(CASE_IDS)
                and frozen_protocol.get("revision_label") == label
                and frozen_protocol.get("application_root") == state[label]
                and frozen_protocol.get("inputs_sha256") == state["inputs_sha256"]
                and frozen_protocol.get("dataset") == inputs
                and frozen_protocol.get("measurement_harness_sha256") == state["identities"]["harness_files"][
                    "tools/qualification/revision_campaign.py"]
                and code.get("git_head") == state["identities"][label]["git_head"]
                and code.get("files") == expected_code
                and frozen_protocol.get("source_code", {}).get("files_sha256") == fingerprint(expected_code))
        except (ValueError, OSError, KeyError) as error:
            failures.append({"stage": label + "-process", "error": str(error)})
        reviews[label] = {"case_denominator": 4, "cases": items, "process_valid": process_valid,
                          "native_complete": len(items) == 4 and all(item["native_complete"] for item in items),
                          "documentary_passes": sum(item["passed"] for item in items)}
    stops = all(stop_verified(output / "private" / label, PORTS[label]) for label in PORTS)
    same_profile = len(profiles) == 2 and profiles[0] == profiles[1]
    complete = (identities_valid and same_profile and model_valid and not failures
                and all(v["native_complete"] and v["process_valid"] for v in reviews.values()))
    model_real = complete and all(item.get("real_model_when_called") for v in reviews.values() for item in v["cases"])
    ready = complete and stops and model_real and reviews["candidate"]["documentary_passes"] == 4
    proof = {"protocol_id": PROTOCOL, "status": "READY_FOR_INTEGRATOR_REVIEW" if ready else "INCOMPLETE_OR_FAILED",
             "case_denominator_per_arm": 4, "case_denominator_total": 8, "arms": reviews,
             "same_effective_profile": same_profile, "identities_valid": identities_valid, "model_identity_valid": model_valid,
             "stops_verified": stops, "real_model_when_called": model_real,
             "errors": failures, "files": manifest, "public_bytes": sum(v["bytes"] for v in manifest.values()),
             "public_limit_bytes": MAX_PUBLIC_BYTES, "final_evaluation": "NOT_RUN",
             "physical_16gb_qualification": False, "d07_eligible": False,
             "limits": "Known synthetic DOCX only; Linux hosted CI; no physical 16-GB, GUI, PDF/OCR or industrial qualification."}
    write_json(public / "native-proof.json", proof)
    release = {"protocol_id": PROTOCOL, "independent_evaluator_authorized": False,
               "development_gates_completed": False, "final_evaluation": "NOT_RUN",
               "receipt_path_base": "Run the final launcher with this artifact directory as its working directory after independent review.",
               "native": {"positions_per_arm": 4, "executed_both_arms": complete,
                          "real_model_when_called": model_real, "stops_verified": stops,
                          "receipts": [{"path": "native-proof.json", "sha256": sha256(public / "native-proof.json")}]}}
    for label in PORTS:
        arm_identity = state.get("identities", {}).get(label, {})
        release[label] = {key: arm_identity.get(key) for key in ("git_head", "source_manifest_sha256")}
    write_json(public / "release-template.json", release)
    require(sum(path.stat().st_size for path in public.rglob("*") if path.is_file()) <= MAX_PUBLIC_BYTES,
            "Final public evidence exceeds its declared size limit")
    print(json.dumps({"status": proof["status"], "counts": {label: v["documentary_passes"] for label, v in reviews.items()},
                      "denominator_per_arm": 4, "final": "NOT_RUN"}))
    return 0 if ready else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("prepare", "portable", "provision", "run", "collect"))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--baseline", type=Path)
    parser.add_argument("--candidate", type=Path)
    parser.add_argument("--candidate-sha")
    args = parser.parse_args()
    try:
        if args.command == "prepare":
            require(args.baseline is not None and args.candidate is not None and args.candidate_sha is not None,
                    "prepare requires baseline, candidate and full candidate SHA")
            return prepare(args)
        output = args.output.resolve(strict=True)
        return {"portable": portable, "provision": provision, "run": run, "collect": collect}[args.command](output)
    except (ValueError, OSError, KeyError, subprocess.SubprocessError) as error:
        print(json.dumps({"stage": args.command, "error_type": type(error).__name__, "message": str(error),
                          "final": "NOT_RUN"}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
