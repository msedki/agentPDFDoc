"""Prepare/record an isolated real Firefox DOCX demonstration, independent of I7.

No benchmark oracle or qualification case is imported. Provisioning is explicit;
ordinary recording is offline and uses the unchanged enhanced-4b budgets. Only
the owned /tmp instance is writable; public collection is an allowlist.
"""

from __future__ import annotations

import argparse
import ctypes
import hashlib
import json
import os
import re
import secrets
import shutil
import signal
import subprocess
import sys
import tarfile
import time
from contextlib import suppress
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
DOCX = Path("docs/assets/demos/2026-12-06/documents/w3c-table-header-row.docx")
SOURCES = Path("docs/assets/demos/2026-12-06/sources.json")
DOCX_SHA256 = "9dd91304d70c43b66c6acade15d29c32c38eebd0ed8414dfe59d5eb9c0db7b16"
GROUPS = ("e5", "qwen-tokenizer", "qwen-4b-gguf", "qdrant", "ollama")
PORTS = (18885, 11459, 6359, 6360)  # API, Ollama, Qdrant HTTP/gRPC.
RESERVE_BYTES = 2 * 1024**3
MAX_LOG_BYTES = 8 * 1024**2
MAX_MEDIA_BYTES = 128 * 1024**2
MAX_PUBLIC_BYTES = 320 * 1024**2
MAX_RECORDING_BYTES = 384 * 1024**2
DEADLINE_SECONDS = 2100
IDENTITY_FILES = (
    "config/enhanced-4b.yaml", "config/enhanced-4b.lock.json", "config/artifacts.lock.json",
    "uv.lock", "apps/web/pnpm-lock.yaml", "apps/web/package.json", "bootstrap.sh",
    "tools/qualification/firefox_nominal_ci.py", "tools/qualification/record_firefox_nominal.mjs",
    "tools/qualification/run_grounded_native.py", "tools/qualification/provision_enhanced_4b.py",
    "services/runtime/posix_process.py", str(DOCX), str(SOURCES),
)


def require(value: bool, message: str) -> None:
    if not value:
        raise ValueError(message)


def sha256(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024**2), b""):
            value.update(block)
    return value.hexdigest()


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as target:
        json.dump(value, target, ensure_ascii=False, indent=2, allow_nan=False)
        target.write("\n")


def read_json(path: Path) -> dict:
    require(path.is_file() and not path.is_symlink() and path.stat().st_size <= MAX_LOG_BYTES,
            "Missing, linked or oversized JSON evidence: " + path.name)
    result = json.loads(path.read_text(encoding="utf-8"))
    require(isinstance(result, dict), "Expected a JSON object")
    return result


def output_path(path: Path) -> Path:
    """Never accept RUNNER_TEMP/account storage or a symlink to another tree."""
    import pwd

    absolute = path.absolute()
    resolved = path.resolve()
    account = Path(pwd.getpwuid(os.getuid()).pw_dir).resolve()
    require(absolute == resolved and resolved.parent == Path("/tmp"),
            "Use a new direct /tmp/agentpdfdoc-firefox-* directory, without links")
    require(resolved.name.startswith("agentpdfdoc-firefox-") and not resolved.is_relative_to(account),
            "The instance must be outside the real account directory")
    return resolved


def current_identity() -> dict:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    changed = subprocess.check_output(["git", "status", "--porcelain", "--untracked-files=no"], cwd=ROOT)
    require(not changed, "A clean committed checkout is required for the real demonstration")
    return {"commit": head, "files": {name: sha256(ROOT / name) for name in IDENTITY_FILES}}


def prepare(output: Path, commit: str) -> int:
    output = output_path(output)
    require(bool(re.fullmatch(r"[0-9a-f]{40}", commit)), "An exact Git commit is required")
    identity = current_identity()
    require(identity["commit"] == commit, "Checkout differs from the requested commit")
    require(sha256(ROOT / DOCX) == DOCX_SHA256, "Authorized W3C DOCX bytes changed")
    sources = json.loads((ROOT / SOURCES).read_text(encoding="utf-8"))
    provenance = next(item for item in sources if item["filename"] == DOCX.name)
    require(provenance["sha256"] == DOCX_SHA256 and provenance["unmodified_original"] is True,
            "Published W3C provenance differs")
    output.mkdir(mode=0o700, exist_ok=False)
    (output / "private").mkdir(mode=0o700)
    write_json(output / "state.json", {"schema_version": 1, "output": str(output), "identity": identity,
               "created_utc": datetime.now(UTC).isoformat(), "source": provenance,
               "scope": "real nominal DOCX UI observation; no I7, PDF/OCR or documentary qualification"})
    return 0


def state_for(output: Path) -> dict:
    output = output_path(output)
    state = read_json(output / "state.json")
    require(state.get("schema_version") == 1 and state.get("output") == str(output), "Instance binding differs")
    private = output / "private"
    require(private.is_dir() and not private.is_symlink() and private.resolve().parent == output,
            "Private instance directory changed")
    require(state["identity"] == current_identity(), "Source identity changed since preparation")
    return state


def expanded_archive_bytes(path: Path) -> int:
    # Same streaming contract as the runtime extractor, including multi-frame
    # zstd. This preflight counts bytes; the runtime still checks all members.
    if path.name.endswith(".tar.zst"):
        import zstandard

        with path.open("rb") as raw, zstandard.ZstdDecompressor(max_window_size=1 << 27).stream_reader(
                raw, read_across_frames=True) as reader, tarfile.open(fileobj=reader, mode="r|") as archive:
            return sum(member.size for member in archive if member.isfile())
    with tarfile.open(path, "r:gz") as archive:
        return sum(member.size for member in archive if member.isfile())


def provision(output: Path) -> int:
    state_for(output)
    from services.runtime.artifacts import download, extract_verified_archive
    from services.runtime.platforms import entries_for_platform

    lock = read_json(ROOT / "config/artifacts.lock.json")
    manifests, files = {}, {}
    require(not (ROOT / ".runtime/manifests/artifacts.json").exists(),
            "Provision into a fresh runner checkout, not an existing installation")
    for group in GROUPS:
        entries = entries_for_platform(lock["groups"][group])
        if group == "qwen-tokenizer":
            entries = [entry for entry in entries if entry.get("model_id") == "Qwen/Qwen3-4B"]
        require(bool(entries), "Missing locked native group: " + group)
        records = []
        for entry in entries:
            target = ROOT / entry["target"]
            record = download(entry, target)
            if entry.get("extract_to"):
                require(shutil.disk_usage(ROOT).free >= expanded_archive_bytes(target) + RESERVE_BYTES,
                        "Archive expansion would consume the 2-GiB reserve")
                extracted = extract_verified_archive(target, ROOT / entry["extract_to"])
                record.update(extracted_files=extracted["files"], extracted_links=extracted["links"])
                files.update({item["path"]: item["sha256"] for item in extracted["files"]})
                require(target.resolve().is_relative_to((ROOT / ".runtime/cache/downloads").resolve()),
                        "Unexpected archive cache location")
                target.unlink()  # Only this newly downloaded, verified, redundant archive.
                record["verified_download_cache_removed"] = True
            else:
                files[entry["target"]] = record["sha256"]
            records.append(record)
        manifests[group] = records
    write_json(ROOT / ".runtime/manifests/artifacts.json", manifests)
    write_json(output / "assets.json", {"groups": list(GROUPS), "files": files,
               "network_phase": "explicit provisioning only; no PDF/OCR artifacts"})
    return 0


def isolated_profile(output: Path) -> dict:
    import yaml

    profile = yaml.safe_load((ROOT / "config/enhanced-4b.yaml").read_text(encoding="utf-8"))
    require(profile["llm"]["model"] == "qwen3-4b-enhanced:q4km", "Only the locked 4B profile is permitted")
    private = output / "private"
    profile["app"].update(port=PORTS[0], data_dir=str(private / "instance"))
    profile["llm"].update(base_url=f"http://127.0.0.1:{PORTS[1]}", accelerator="cpu",
                          tokenizer_dir=str(ROOT / ".runtime/models/qwen3-4b-tokenizer"),
                          model_manifest=str(private / "model-identity.json"),
                          source_model_manifest=str(private / "model-identity.json"))
    profile["embedding"]["local_dir"] = str(ROOT / ".runtime/models/e5-small-int8")
    profile["qdrant"].update(url=f"http://127.0.0.1:{PORTS[2]}", collection="firefox_nominal")
    profile["runtime"] = {**profile.get("runtime", {}), "host_lock_path": str(private / "host-heavy.lock"),
                          "huggingface_cache_dir": str(private / "huggingface")}
    profile["trace"]["mode"] = "full"  # Explicit capture of this public DOCX; all quotas unchanged.
    return profile


class OwnedRun:
    """Existing PosixJob/stop_owned contracts plus scoped adoption of orphans.

    As in the repository CI controller, PR_SET_CHILD_SUBREAPER prevents a dead
    Firefox/service parent from hiding a separate-session child. No pre-existing
    child is accepted, and psutil verifies creation identity before signalling.
    """

    def __init__(self, output: Path):
        import psutil

        from services.runtime.posix_process import PosixJob

        require(sys.platform.startswith("linux"), "The owned runner recipe requires Linux")
        require(not psutil.Process().children(recursive=True), "Controller already owns unrelated children")
        self.output = output
        self.job = PosixJob()
        self.processes: list[tuple[str, Any]] = []
        self.libc = ctypes.CDLL(None, use_errno=True)
        self.previous = ctypes.c_int()
        if self.libc.prctl(37, ctypes.byref(self.previous), 0, 0, 0) or self.libc.prctl(36, 1, 0, 0, 0):
            raise OSError(ctypes.get_errno(), "Cannot establish scoped child subreaper")
        self.old_handlers = {value: signal.getsignal(value) for value in (signal.SIGINT, signal.SIGTERM)}
        for value in self.old_handlers:
            signal.signal(value, self.interrupt)

    @staticmethod
    def interrupt(_signum, _frame):
        raise KeyboardInterrupt

    def launch(self, name: str, command: list[str], env: dict[str, str], *, cwd: Path = ROOT):
        child = self.job.launch(command, cwd=cwd, env=env, log_path=self.output / (name + ".log"))
        self.processes.append((name, child))
        return child

    def wait(self, child, seconds: float) -> int:
        deadline = time.monotonic() + seconds
        while child.poll() is None:
            self.check_bounds()
            if time.monotonic() >= deadline:
                raise TimeoutError("Owned step exceeded its harness deadline")
            time.sleep(0.25)
        self.check_bounds()
        return child.poll()

    def reap_adopted(self) -> None:
        import psutil

        # A child may wait for an orphaned grandchild's PID to disappear. Reap
        # those zombies while running, but keep every PosixJob leader reserved
        # until stop_owned/close has finished with its process group.
        leaders = {child.pid for child in self.job.children}
        for child in psutil.Process().children():
            if child.pid not in leaders:
                with suppress(psutil.Error, ChildProcessError):
                    if child.status() == psutil.STATUS_ZOMBIE:
                        os.waitpid(child.pid, os.WNOHANG)

    def http_ready(self, url: str, child, *, expected_version: str | None = None, seconds: float = 60):
        from services.runtime.supervisor import wait_http

        deadline = time.monotonic() + seconds
        while time.monotonic() < deadline:
            self.check_bounds()
            try:
                return wait_http(url, child, expected_version=expected_version, timeout=1)
            except TimeoutError:
                pass
        raise TimeoutError("Owned HTTP readiness deadline")

    def check_bounds(self) -> None:
        self.reap_adopted()
        for _, child in self.processes:
            require(child.log_path.stat().st_size <= MAX_LOG_BYTES, "Owned log exceeded its fixed quota")
        recordings = self.output / "recordings"
        if recordings.exists():
            size = sum(path.stat().st_size for path in recordings.rglob("*") if path.is_file())
            require(size <= MAX_RECORDING_BYTES, "Recording exceeded its fixed quota")
        require(shutil.disk_usage(self.output).free >= RESERVE_BYTES, "Disk reserve reached during recording")

    def close(self) -> dict:
        import psutil

        from tools.qualification.run_grounded_native import stop_owned

        stopped, adopted = [], []
        for value in self.old_handlers:
            signal.signal(value, signal.SIG_IGN)
        try:
            for name, child in reversed(self.processes):
                stopped.append({"name": name, **stop_owned(child)})
            self.job.close()
            deadline = time.monotonic() + 5
            while children := psutil.Process().children(recursive=True):
                for child in reversed(children):
                    with suppress(psutil.Error):
                        adopted.append({"pid": child.pid, "created_at": child.create_time()})
                        child.kill()
                    with suppress(ChildProcessError, ProcessLookupError):
                        os.waitpid(child.pid, os.WNOHANG)
                if time.monotonic() >= deadline:
                    break
                time.sleep(0.05)
            remaining = [child.pid for child in psutil.Process().children(recursive=True)]
            return {"owned_processes": stopped, "adopted_descendants_stopped": adopted,
                    "remaining_descendants": remaining,
                    "all_owned_stopped": not remaining and all(
                        row["owned_group_empty"] and row["leader_reaped"] for row in stopped)}
        finally:
            self.libc.prctl(36, self.previous.value, 0, 0, 0)
            for value, handler in self.old_handlers.items():
                signal.signal(value, handler)


def listeners_closed() -> bool:
    from tools.qualification.run_grounded_native import available_port

    try:
        for port in PORTS:
            available_port(port)
    except OSError:
        return False
    return True


def run(output: Path) -> int:
    import httpx
    import psutil
    import yaml

    from services.runtime.supervisor import environment, native_paths
    from tools.dist.linux_kit import check_web_provenance
    from tools.qualification.run_grounded_native import available_port

    state = state_for(output)
    assets = read_json(output / "assets.json")
    require(assets["groups"] == list(GROUPS), "Native assets differ")
    for relative, expected in assets["files"].items():
        require(sha256(ROOT / relative) == expected, "Native artifact changed: " + relative)
    web, errors = check_web_provenance(ROOT, state["identity"]["commit"], (ROOT / "apps/web/pnpm-lock.yaml").read_bytes())
    require(not errors and web is not None, "Static web export lacks exact build provenance: " + "; ".join(errors))
    for port in PORTS:
        available_port(port)
    private = output / "private"
    profile = isolated_profile(output)
    minimum = profile["resources"]["host_available_min_mib"] + profile["resources"]["initial_llm_load_peak_estimate_mib"]
    require(psutil.virtual_memory().available / 1024**2 >= minimum, "Insufficient available RAM; budgets are unchanged")
    require(shutil.disk_usage(output).free >= RESERVE_BYTES, "Insufficient disk reserve")
    node, ffmpeg, ffprobe = (shutil.which(name) for name in ("node", "ffmpeg", "ffprobe"))
    require(all((node, ffmpeg, ffprobe)), "Node, ffmpeg and ffprobe must be provisioned explicitly")
    profile_path = private / "profile.yaml"
    with profile_path.open("x", encoding="utf-8") as target:
        yaml.safe_dump(profile, target, allow_unicode=True, sort_keys=False)
    instance = private / "instance"
    (instance / "home").mkdir(parents=True, mode=0o700)
    (instance / "control").mkdir(mode=0o700)
    token, qdrant_key = secrets.token_urlsafe(32), secrets.token_urlsafe(32)
    token_path = instance / "control/admin-token"
    token_path.write_text(token, encoding="ascii")
    token_path.chmod(0o600)
    env = environment(profile, instance, profile_path)
    env.update(PYTHONPATH=str(ROOT), RAG_CONTROL_TOKEN=token, RAG_QDRANT_API_KEY=qdrant_key,
               RAG_LLM_ACCELERATOR="cpu", RAG_LLM_ACCELERATOR_REASON="imposed_by_profile",
               RAG_SHUTDOWN_MARKER=str(private / "api-stop"))
    (private / "tmp").mkdir(mode=0o700)
    env["TMPDIR"] = str(private / "tmp")
    qconfig = private / "qdrant.yaml"
    qconfig.write_text(yaml.safe_dump({"storage": {"storage_path": str(private / "qdrant-storage")},
                      "service": {"host": "127.0.0.1", "http_port": PORTS[2], "grpc_port": PORTS[3], "api_key": qdrant_key},
                      "telemetry_disabled": True}), encoding="utf-8")
    qconfig.chmod(0o600)
    native = native_paths()
    lock = read_json(ROOT / "config/enhanced-4b.lock.json")
    blob = ROOT / ".runtime/models/ollama/blobs" / ("sha256-" + lock["gguf"]["sha256"])
    write_json(output / "runtime-start.json", {"identity": state["identity"], "ports": PORTS, "web": web,
               "memory_total_bytes": psutil.virtual_memory().total, "memory_available_bytes": psutil.virtual_memory().available,
               "disk_free_bytes": shutil.disk_usage(output).free, "required_available_mib": minimum,
               "profile_sha256": sha256(profile_path), "budget_changes": [], "trace_change": "hashes to full, quotas unchanged"})
    owned = OwnedRun(private)
    passed, failure = False, None
    try:
        ollama = owned.launch("ollama", [str(native["ollama"]), "serve"], env, cwd=private)
        qdrant = owned.launch("qdrant", [str(native["qdrant"]), "--config-path", str(qconfig)], env, cwd=private)
        owned.http_ready(profile["llm"]["base_url"] + "/api/version", ollama, expected_version="0.35.0")
        with httpx.Client(timeout=2, trust_env=False) as client:
            deadline = time.monotonic() + 60
            while True:
                owned.check_bounds()
                require(qdrant.poll() is None, "Qdrant exited before readiness")
                try:
                    response = client.get(profile["qdrant"]["url"] + "/", headers={"api-key": qdrant_key})
                    response.raise_for_status()
                    require(response.json()["version"] == "1.19.1", "Qdrant version differs")
                    break
                except httpx.HTTPError:
                    if time.monotonic() >= deadline:
                        raise TimeoutError("Qdrant readiness deadline") from None
                    time.sleep(0.25)
        imported = owned.launch("model-import", [sys.executable, str(ROOT / "tools/qualification/provision_enhanced_4b.py"),
                                "--profile", str(profile_path), "--ollama", str(native["ollama"]), "--gguf", str(blob)], env)
        require(owned.wait(imported, 660) == 0, "Native locked model import failed")
        api = owned.launch("api", [sys.executable, "-m", "services.runtime.api_entry"], env)
        owned.http_ready(f"http://127.0.0.1:{PORTS[0]}/api/v1/health", api, seconds=120)
        browser_env = {**env, "PLAYWRIGHT_BROWSERS_PATH": str(output / "browsers")}
        recorded = owned.launch("firefox", [str(node), str(ROOT / "tools/qualification/record_firefox_nominal.mjs"),
                                "--output", str(output), "--base-url", f"http://127.0.0.1:{PORTS[0]}"], browser_env)
        require(owned.wait(recorded, DEADLINE_SECONDS) == 0, "Firefox journey did not complete; inspect preserved evidence")
        observed = read_json(private / "recordings/browser.json")
        collection_name = observed["diagnostics_after"]["qdrant_collection"]
        require(bool(re.fullmatch(r"firefox_nominal_[0-9a-f]{16}", collection_name)), "Unexpected dense collection identity")
        with httpx.Client(timeout=5, trust_env=False) as client:
            response = client.get(profile["qdrant"]["url"] + "/collections/" + collection_name, headers={"api-key": qdrant_key})
            response.raise_for_status()
            collection = response.json()["result"]
        write_json(output / "qdrant-index.json", {"collection": collection_name, "result": collection})
        require(collection.get("points_count", 0) > 0, "The real Qdrant collection has no indexed points")
        render_video(owned, env, private / "recordings", str(ffmpeg), str(ffprobe))
        passed = True
    except BaseException as error:
        failure = type(error).__name__  # Secrets and runtime paths stay in private logs.
    finally:
        (private / "api-stop").touch()
        stopped = owned.close()
        stopped["listeners_closed"] = listeners_closed()
        write_json(output / "service-stop.json", stopped)
        write_json(output / "run-result.json", {"journey_completed": passed, "failure_type": failure,
                   "all_owned_stopped": stopped["all_owned_stopped"], "listeners_closed": stopped["listeners_closed"],
                   "documentary_judgment": "unreviewed; answer status is an observation, not a correctness oracle"})
    return 0 if passed and stopped["all_owned_stopped"] and stopped["listeners_closed"] else 1


def render_video(owned: OwnedRun, env: dict[str, str], recordings: Path, ffmpeg: str, ffprobe: str) -> None:
    report = read_json(recordings / "browser.json")
    raw = recordings / "firefox-original.webm"
    require(raw.is_file() and not raw.is_symlink() and raw.stat().st_size <= MAX_MEDIA_BYTES, "Raw recording is absent or oversized")
    command = [ffmpeg, "-nostdin", "-n", "-i", str(raw), "-vf",
               "pad=iw:ih+104:0:0:black,subtitles=firefox.fr.srt:force_style='Fontname=DejaVu Sans,Fontsize=19,MarginV=12,Alignment=2'",
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-maxrate", "2M", "-bufsize", "4M",
               "-pix_fmt", "yuv420p", "-an", "-movflags", "+faststart", "-fs", str(MAX_MEDIA_BYTES), "firefox-fr.mp4"]
    encoded = owned.launch("video-encode", command, env, cwd=recordings)
    require(owned.wait(encoded, 300) == 0, "MP4 encoding failed")
    durations = {}
    for name in ("firefox-original.webm", "firefox-fr.mp4"):
        duration = subprocess.check_output([ffprobe, "-v", "error", "-show_entries", "format=duration", "-of", "json", str(recordings / name)],
                                           env=env, timeout=15)
        durations[name] = float(json.loads(duration)["format"]["duration"])
    require(abs(durations["firefox-fr.mp4"] - durations["firefox-original.webm"]) < 1,
            "Encoded video was truncated; no complete-video claim")
    write_json(recordings / "video.json", {"durations_seconds": durations, "browser": report["browser"],
               "original_sha256": sha256(raw), "derived_sha256": sha256(recordings / "firefox-fr.mp4"),
               "subtitles_sha256": sha256(recordings / "firefox.fr.srt"),
               "browser_report_sha256": sha256(recordings / "browser.json"),
               "transformation": "Full timeline preserved; H.264 plus a 104-pixel subtitle band. No UI injection or retiming.",
               "audio": "none; French subtitles"})


def index_evidence(private: Path, browser: dict) -> dict:
    """Read the exact published SQLite identities; no repair or reindexing."""
    import sqlite3

    database = private / "instance/app.sqlite3"
    require(database.is_file() and database.resolve() == database.absolute(), "Owned SQLite database absent or linked")
    binding = browser["import"]["imports"][0]
    with sqlite3.connect(database.as_uri() + "?mode=ro", uri=True) as connection:
        connection.row_factory = sqlite3.Row
        generation = connection.execute(
            "SELECT g.id,g.version_id,g.extraction_revision_id,g.state,g.expected_chunks,g.actual_chunks,g.published_at,"
            "g.fingerprint AS index_fingerprint,r.fingerprint AS extraction_fingerprint,v.sha256,r.source_hash "
            "FROM documents d JOIN index_generations g ON g.id=d.active_generation_id "
            "JOIN document_versions v ON v.id=g.version_id JOIN extraction_revisions r ON r.id=g.extraction_revision_id "
            "WHERE d.id=? AND v.id=?", (binding["document_id"], binding["version_id"])).fetchone()
        require(generation is not None, "Exact imported generation is not published")
        row = dict(generation)
        counts = dict(connection.execute(
            "SELECT COUNT(*) AS chunks,COUNT(f.rowid) AS fts_rows FROM chunks c LEFT JOIN chunks_fts f ON f.rowid=c.id "
            "WHERE c.generation_id=?", (row["id"],)).fetchone())
    require(row["sha256"] == DOCX_SHA256 and row["source_hash"] == DOCX_SHA256,
            "Published extraction differs from the authorized original")
    require(row["id"] == browser["document"]["active_generation_id"]
            and row["extraction_revision_id"] == browser["representation"]["extraction_revision_id"],
            "Published identities differ from the observed UI/API")
    require(row["state"] in {"ready", "ready_partial"} and bool(row["published_at"])
            and counts["chunks"] == row["actual_chunks"] > 0 and counts["fts_rows"] == counts["chunks"],
            "SQLite/FTS publication is incomplete")
    return {"generation": row, "counts": counts,
            "dense_identity": browser["diagnostics_after"]["dense_identity"],
            "observed_embedding_inference": browser["diagnostics_after"]["embedding_session"].get("inference")}


def query_trace_evidence(private: Path, query: dict, rows: list[dict], browser: dict, index: dict,
                         profile: dict, model: dict, manifest_hash: str) -> dict:
    """Bind a verified trace to the exact filmed request and committed events.

    A valid chain alone is insufficient: another query's authentic 4B trace
    must not qualify this observation. Semantic correctness remains separate.
    """
    import sqlite3

    from services.api.execution_trace import fingerprint
    from services.api.schemas import Scope

    query_id = query["query_id"]
    canonical_scope = Scope.model_validate(browser["scope"]).model_dump()
    require(query.get("created", {}).get("query_id") == query_id
            and query.get("request", {}).get("question") == query.get("question")
            and query["request"].get("mode") == "question" and query["request"].get("scope") == browser.get("scope"),
            "Observed UI request identity differs")
    database = private / "instance/app.sqlite3"
    require(database.is_file() and database.resolve() == database.absolute(), "Owned SQLite database absent or linked")
    with sqlite3.connect(database.as_uri() + "?mode=ro", uri=True) as connection:
        connection.row_factory = sqlite3.Row
        stored = connection.execute("SELECT * FROM query_runs WHERE id=?", (query_id,)).fetchone()
        require(stored is not None, "Observed query is absent from owned SQLite")
        persisted = [{"id": str(row["id"]), "type": row["type"], "data": json.loads(row["data_json"])}
                     for row in connection.execute("SELECT id,type,data_json FROM events WHERE query_id=? ORDER BY id", (query_id,))
                     if row["type"] not in {"structured_answer", "structured_delta"}]
    run = query.get("run", {})
    require(run.get("query_id") == query_id and run.get("question") == stored["question"] == query["question"]
            and run.get("state") == stored["state"] and run.get("answer") == stored["answer"]
            and run.get("last_event_id") == stored["last_event_id"]
            and run.get("scope") == json.loads(stored["scope_json"])
            and Scope.model_validate(run["scope"]).model_dump() == canonical_scope
            and run.get("metrics") == json.loads(stored["metrics_json"])
            and run.get("warnings") == json.loads(stored["warnings_json"]), "Filmed API run differs from committed SQLite")
    require(persisted == query.get("events") and bool(persisted), "Filmed SSE replay differs from committed events")
    terminals = [row for row in persisted if row["type"] in {"done", "error", "cancelled"}]
    require(len(terminals) == 1 and terminals[0] == persisted[-1] and terminals[0]["type"] == "done"
            and terminals[0]["data"] == query.get("done"), "Exactly one recorded successful terminal is required")
    done = terminals[0]
    require(done["data"].get("text") == run["answer"] == "".join(
        row["data"].get("text", "") for row in persisted if row["type"] == "delta"), "Rendered text differs across transport and storage")
    starts = [row["data"] for row in rows if row.get("phase") == "query.start"]
    require(len(starts) == 1 and rows[0].get("phase") == "query.start", "Trace lacks one authoritative query.start")
    start = starts[0]
    snapshot = json.loads(stored["snapshot_json"])
    generation = index["generation"]
    document_id = browser["import"]["imports"][0]["document_id"]
    require(start.get("query_id") == query_id and start.get("question") == query["question"]
            and start.get("mode") == query["request"]["mode"] and start.get("scope_snapshot") == snapshot
            and Scope.model_validate(snapshot["scope"]).model_dump() == canonical_scope
            and snapshot.get("generations") == [generation["id"]]
            and snapshot.get("versions") == {generation["id"]: generation["version_id"]}
            and snapshot.get("documents") == {generation["id"]: document_id}, "Trace belongs to another request or source snapshot")
    expected_profile = fingerprint(profile)
    require(start.get("profile_sha256") == expected_profile == browser["diagnostics_after"]["profile_sha256"],
            "Trace and browser diagnostics used different profiles")
    expected_source = {"generation_id": generation["id"], "version_id": generation["version_id"],
                       "extraction_revision_id": generation["extraction_revision_id"],
                       "index_fingerprint": generation["index_fingerprint"], "extraction_fingerprint": generation["extraction_fingerprint"],
                       "source_hash": DOCX_SHA256, "original_sha256": DOCX_SHA256, "format": "docx"}
    require(start.get("source_identities") == [expected_source], "Trace source identity differs from the imported DOCX")
    terminal_rows = [row for row in rows if row.get("phase") in {"query.done", "query.error", "query.cancelled", "query.persistence_unconfirmed"}]
    expected_terminal = {**done["data"], "state": run["state"], "event_id": run["last_event_id"], "persistence_confirmed": True}
    require(len(terminal_rows) == 1 and terminal_rows[0] == rows[-1]
            and terminal_rows[0]["phase"] == "query.done" and terminal_rows[0].get("data") == expected_terminal,
            "Trace terminal does not confirm the exact filmed SSE/SQLite publication")
    pending, exchanges = None, []
    for row in rows:
        if row.get("phase") == "llm.request":
            require(pending is None, "Overlapping or unpaired model requests")
            pending = row["data"]
            body = pending.get("body", {})
            wire = pending.get("wire_body_utf8", "").encode()
            identity = pending.get("verified_model_identity", {})
            require(body.get("model") == "qwen3-4b-enhanced:q4km" and identity.get("digest") == model["model"]["digest"]
                    and identity.get("manifest_sha256") == manifest_hash and pending.get("attempt") == 1
                    and body.get("options", {}).get("num_gpu") == 0
                    and body["options"].get("num_ctx") == profile["llm"]["num_ctx"], "Model request identity or CPU profile differs")
            require(wire and len(wire) == pending.get("wire_bytes") and hashlib.sha256(wire).hexdigest() == pending.get("wire_sha256")
                    and json.loads(wire) == body, "Captured Ollama request differs from its wire body")
        elif row.get("phase") == "llm.response":
            require(pending is not None, "Model response has no matching request")
            assert pending is not None
            response = row["data"]
            require(response.get("received_done") is True and response.get("fallback") is False, "Model exchange did not finish on the fixed CPU route")
            exchanges.append({"model": pending["body"]["model"], "identity": pending["verified_model_identity"],
                              "wire_sha256": pending["wire_sha256"], "received_done": True})
            pending = None
    require(pending is None, "Unfinished model request")
    metrics = run["metrics"]
    require(metrics.get("model_called") is bool(exchanges), "Model-call claim differs from paired native exchanges")
    if exchanges:
        require(metrics.get("verified_model_identity") == exchanges[-1]["identity"]
                and metrics.get("llm_execution", {}).get("mode") == "cpu"
                and metrics["llm_execution"].get("fallback") is False
                and type(metrics.get("prompt_eval_count")) is int and type(metrics.get("eval_count")) is int,
                "Native terminal metrics do not confirm the recorded 4B exchange")
    return {"query_id": query_id, "verified": True, "request_count": len(exchanges), "paired_exchanges": exchanges,
            "response_route": metrics.get("response_route"), "prompt_eval_count": metrics.get("prompt_eval_count"),
            "eval_count": metrics.get("eval_count"), "sse_event_count": len(persisted),
            "answer_sha256": hashlib.sha256(run["answer"].encode()).hexdigest()}


def media_evidence(public: Path, manifest: dict, browser: dict) -> dict:
    required = ("browser.json", "video.json", "firefox.fr.srt", "firefox-original.webm", "firefox-fr.mp4",
                "01-library.png", "02-source.png", "03-search.png", "04-simple.png", "05-compound.png", "06-citation.png", "07-return.png")
    missing = [name for name in required if name not in manifest]
    if missing:
        return {"verified": False, "missing": missing}
    video = read_json(public / "video.json")
    bindings = {"original_sha256": "firefox-original.webm", "derived_sha256": "firefox-fr.mp4",
                "subtitles_sha256": "firefox.fr.srt", "browser_report_sha256": "browser.json"}
    matches = all(video.get(field) == manifest[name]["sha256"] for field, name in bindings.items())
    durations = video.get("durations_seconds", {})
    raw, derived = durations.get("firefox-original.webm"), durations.get("firefox-fr.mp4")
    timing = (type(raw) in {float, int} and type(derived) in {float, int} and 0 < raw <= DEADLINE_SECONDS + 30
              and 0 < derived <= DEADLINE_SECONDS + 30 and abs(raw - derived) < 1)
    return {"verified": matches and timing and video.get("browser") == browser.get("browser"),
            "missing": [], "hashes_match": matches, "full_duration_matches": timing}


def collect(output: Path) -> int:
    """Do not upload private runtime files or logs, even on a failed recording."""
    state = state_for(output)
    public = output / "public"
    public.mkdir(mode=0o700, exist_ok=False)
    private = output / "private"
    secrets_found = []
    for path in (private / "instance/control/admin-token",):
        if path.is_file():
            require(path.resolve().is_relative_to(private.resolve()) and not path.is_symlink(), "Secret path escaped the instance")
            secrets_found.append(path.read_bytes().strip())
    qconfig = private / "qdrant.yaml"
    if qconfig.is_file():
        import yaml

        require(not qconfig.is_symlink(), "Qdrant configuration is linked")
        secrets_found.append(yaml.safe_load(qconfig.read_text())["service"]["api_key"].encode())
    manifest: dict[str, dict] = {}

    def copy(source: Path, name: str, limit: int = MAX_LOG_BYTES) -> None:
        if not source.exists():
            return
        require(source.resolve() == source.absolute() and source.resolve().is_relative_to(output),
                "Public artifact path escaped the owned instance: " + name)
        require(source.is_file() and not source.is_symlink() and source.stat().st_size <= limit, "Unsafe public artifact: " + name)
        size = source.stat().st_size
        require(sum(row["bytes"] for row in manifest.values()) + size < MAX_PUBLIC_BYTES - 1024**2,
                "Public evidence quota exceeded")
        if source.suffix in {".json", ".jsonl", ".srt"}:
            data = source.read_bytes()
            require(not any(secret and secret in data for secret in secrets_found), "A private secret appeared in public evidence")
        target = public / name
        target.parent.mkdir(parents=True, exist_ok=True)
        with source.open("rb") as reader, target.open("xb") as writer:
            shutil.copyfileobj(reader, writer, 1024**2)
        manifest[name] = {"bytes": size, "sha256": sha256(target)}

    for name in ("state.json", "runtime-start.json", "qdrant-index.json", "service-stop.json", "run-result.json"):
        copy(output / name, name)
    copy(private / "model-identity.json", "model-identity.json")
    recordings = private / "recordings"
    for name in ("browser.json", "video.json", "firefox.fr.srt"):
        copy(recordings / name, name)
    for name in ("firefox-original.webm", "firefox-fr.mp4", "01-library.png", "02-source.png", "03-search.png", "04-simple.png", "05-compound.png", "06-citation.png", "07-return.png", "failure.png"):
        copy(recordings / name, name, MAX_MEDIA_BYTES)
    browser = read_json(recordings / "browser.json") if (recordings / "browser.json").is_file() else {}
    index = None
    binding_errors = []
    if browser.get("completed"):
        try:
            index = index_evidence(private, browser)
        except Exception as error:
            binding_errors.append({"stage": "index", "error_type": type(error).__name__})
        if index is not None:
            write_json(public / "index-proof.json", index)
            manifest["index-proof.json"] = {"bytes": (public / "index-proof.json").stat().st_size,
                                             "sha256": sha256(public / "index-proof.json")}
    manifest_model = read_json(private / "model-identity.json") if (private / "model-identity.json").is_file() else {}
    model_hash = sha256(private / "model-identity.json") if manifest_model else ""
    profile = None
    profile_path = private / "profile.yaml"
    if profile_path.is_file():
        import yaml

        require(profile_path.resolve() == profile_path.absolute() and profile_path.stat().st_size <= MAX_LOG_BYTES,
                "Owned profile absent, linked or oversized")
        startup = read_json(output / "runtime-start.json") if (output / "runtime-start.json").is_file() else {}
        if sha256(profile_path) == startup.get("profile_sha256"):
            profile = yaml.safe_load(profile_path.read_text())
        else:
            binding_errors.append({"stage": "profile", "error_type": "fingerprint_mismatch"})
    traces = []
    for query in browser.get("queries", []):
        query_id = query.get("query_id", "")
        require(bool(re.fullmatch(r"[0-9a-f-]{36}", query_id)), "Invalid observed query ID")
        trace_path = private / "instance/traces" / (query_id + ".jsonl")
        if not trace_path.is_file():
            traces.append({"query_id": query_id, "verified": False, "reason": "trace absent"})
            continue
        from services.api.execution_trace import read_verified_trace

        require(trace_path.resolve() == trace_path.absolute(), "Trace path escaped the owned instance")
        try:
            rows = read_verified_trace(trace_path)
        except Exception as error:
            traces.append({"query_id": query_id, "verified": False, "reason": "invalid_trace", "error_type": type(error).__name__})
            continue
        copy(trace_path, "traces/" + query_id + ".jsonl")
        if index is None or profile is None or not manifest_model:
            traces.append({"query_id": query_id, "verified": False, "reason": "binding_evidence_missing"})
            continue
        try:
            traces.append(query_trace_evidence(private, query, rows, browser, index, profile, manifest_model, model_hash))
        except Exception as error:
            traces.append({"query_id": query_id, "verified": False, "reason": "request_trace_binding_failed",
                           "error_type": type(error).__name__})
    model_proven = any(row.get("verified") and row.get("request_count", 0) > 0 for row in traces)
    media = media_evidence(public, manifest, browser)
    required_receipts = ("state.json", "runtime-start.json", "qdrant-index.json", "service-stop.json", "run-result.json", "model-identity.json", "index-proof.json")
    missing_receipts = [name for name in required_receipts if name not in manifest]
    result = read_json(output / "run-result.json") if (output / "run-result.json").is_file() else {}
    complete = (result.get("journey_completed") is True and result.get("all_owned_stopped") is True
                and result.get("listeners_closed") is True and browser.get("completed") is True
                and browser.get("external_requests") == [] and browser.get("page_errors") == []
                and not browser.get("network_truncated")
                and not missing_receipts and not binding_errors and media["verified"]
                and index is not None and all(row["verified"] for row in traces) and len(traces) == 2
                and len({row["query_id"] for row in traces}) == 2
                and all(query.get("run", {}).get("state") in {"done", "length_limited"} for query in browser["queries"])
                and model_proven and browser.get("registered_answer_citation_opened") is True)
    write_json(public / "summary.json", {"commit": state["identity"]["commit"], "nominal_observation_complete": complete,
               "real_4b_call_proven": model_proven, "query_trace_observations": traces,
               "media": media, "missing_receipts": missing_receipts, "binding_errors": binding_errors,
               "answer_judgment": "Not reviewed. Partial answers and limitations are retained verbatim.",
               "not_claimed": ["I7 qualification", "PDF/OCR", "native 16-GiB host", "documentary correctness"],
               "files": manifest, "secret_runtime_files_uploaded": False, "raw_logs_uploaded": False})
    return 0 if complete else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("command", choices=("prepare", "provision", "run", "collect"))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--commit")
    args = parser.parse_args()
    output = output_path(args.output)
    if args.command == "prepare":
        return prepare(output, args.commit or "")
    return {"provision": provision, "run": run, "collect": collect}[args.command](output)


if __name__ == "__main__":
    raise SystemExit(main())
