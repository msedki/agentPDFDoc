"""Open the reserved I7 contract evaluation after an evidenced native-recipe gate.

The reserved bundle is separate from product development. This launcher contains
no I7 final questions or annotations. It preserves both arms, all errors and the
existing oracle's explicit doubles; it cannot qualify the full document chain.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

REQUIRED_BUNDLE_FILES = (
    "heldout/i7-final16.json",
    "evaluator_snapshot/tools/qualification/relations_benchmark.py",
    "evaluator_snapshot/tools/qualification/support_benchmark.py",
)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def source_manifest(root: Path) -> dict[str, str]:
    """Identity shared with the frozen oracle: every Python service source."""
    files = sorted((root / "services").rglob("*.py"))
    if not files:
        raise ValueError("No product service sources found")
    return {str(path.relative_to(root)): digest(path) for path in files}


def source_manifest_digest(root: Path) -> str:
    manifest = source_manifest(root)
    return hashlib.sha256(json.dumps(manifest, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def git_source_manifest(root: Path, commit: str) -> dict[str, str]:
    """Hash committed service blobs, independently of the working directory."""
    listing = subprocess.check_output(["git", "ls-tree", "-rz", "--full-tree", commit, "--", "services"], cwd=root)
    entries = []
    for entry in listing.split(b"\0"):
        if not entry:
            continue
        metadata, path = entry.split(b"\t", 1)
        if not path.endswith(b".py"):
            continue
        mode, kind, oid = metadata.split(b" ")
        require(kind == b"blob" and mode in {b"100644", b"100755"}, "nonregular service source in frozen commit")
        entries.append((oid, path.decode("utf-8")))
    require(bool(entries), "frozen commit contains no Python service sources")
    objects = subprocess.check_output(["git", "cat-file", "--batch"], cwd=root,
                                      input=b"\n".join(oid for oid, _ in entries) + b"\n")
    cursor = 0
    manifest = {}
    for expected_oid, path_name in entries:
        boundary = objects.index(b"\n", cursor)
        oid, kind, size_text = objects[cursor:boundary].split(b" ")
        size = int(size_text)
        start, end = boundary + 1, boundary + 1 + size
        require(oid == expected_oid and kind == b"blob" and objects[end:end + 1] == b"\n",
                "unexpected frozen Git blob response")
        manifest[str(Path(path_name))] = hashlib.sha256(objects[start:end]).hexdigest()
        cursor = end + 1
    require(cursor == len(objects), "unconsumed frozen Git blob data")
    return manifest


def git_head(root: Path) -> str:
    return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError("I7 final remains closed or its measurement is invalid: " + message)


def read_object(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError("Expected a JSON object: " + str(path))
    return value


def bundle_file(bundle: Path, relative: str) -> Path:
    path = (bundle / relative).resolve(strict=True)
    require(path.is_relative_to(bundle), "frozen file escapes bundle")
    return path


def validate_release(bundle: Path, baseline: Path, candidate: Path, release_path: Path) -> dict[str, Any]:
    """Check identities and the integrator's attestation, without loading the final."""
    require(baseline.resolve(strict=True) != candidate.resolve(strict=True), "baseline and candidate must be distinct working directories")
    frozen = read_object(bundle / "freeze.json")
    require(set(REQUIRED_BUNDLE_FILES) <= set(frozen["files"]), "fixture or oracle identity missing from freeze")
    for relative, metadata in frozen["files"].items():
        require(digest(bundle_file(bundle, relative)) == metadata["sha256"], "frozen file changed: " + relative)
    release = read_object(release_path)
    require(git_head(baseline) == frozen["reference_git_head"], "baseline is not the frozen reference commit")
    require(source_manifest(baseline) == git_source_manifest(baseline, frozen["reference_git_head"]),
            "baseline service sources do not match the frozen commit")
    require(release.get("protocol_id") == frozen["protocol_id"], "release protocol mismatch")
    require(release.get("independent_evaluator_authorized") is True, "no explicit integrator release")
    require(release.get("development_gates_completed") is True, "development gates missing")
    for label, root in (("baseline", baseline), ("candidate", candidate)):
        recorded = release.get(label, {})
        require(recorded.get("git_head") == git_head(root), label + " git revision changed")
        require(recorded.get("source_manifest_sha256") == source_manifest_digest(root), label + " service sources changed")
    native = release.get("native", {})
    require(native.get("positions_per_arm") == 4 and native.get("executed_both_arms") is True,
            "four native positions per arm not executed")
    require(native.get("real_model_when_called") is True, "native model substituted or unknown")
    require(native.get("stops_verified") is True, "native stop proof missing")
    receipts = native.get("receipts", [])
    require(bool(receipts), "native receipts absent")
    for receipt in receipts:
        path = Path(receipt["path"]).resolve(strict=True)
        require(digest(path) == receipt["sha256"], "native receipt identity mismatch")
    return {"frozen": frozen, "release": release}


def write_object(path: Path, value: Any) -> None:
    with path.open("x", encoding="utf-8") as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2, allow_nan=False)
        stream.write("\n")


def run_paired(bundle: Path, baseline: Path, candidate: Path, release_path: Path, output: Path) -> dict[str, Any]:
    bundle, baseline, candidate = (path.resolve(strict=True) for path in (bundle, baseline, candidate))
    gate = validate_release(bundle, baseline, candidate, release_path)
    frozen, release = gate["frozen"], gate["release"]
    output.mkdir(parents=True, exist_ok=False)
    write_object(output / "release.json", release)
    write_object(output / "opening.json", {
        "opened_utc": datetime.now(UTC).isoformat(), "freeze_sha256": digest(bundle / "freeze.json"),
        "release_sha256": digest(release_path), "launcher_sha256": digest(Path(__file__)),
        "status": "FINAL_OPENED_AFTER_EVIDENCED_RELEASE",
        "fixture_sha256": frozen["files"]["heldout/i7-final16.json"]["sha256"],
    })
    harness = bundle_file(bundle, "evaluator_snapshot/tools/qualification/relations_benchmark.py")
    for label, root in (("baseline", baseline), ("candidate", candidate)):
        command = [sys.executable, str(harness), "--application-root", str(root),
                   "--fixtures", str(bundle / "heldout/i7-final16.json"), "--output", str(output / (label + ".json")),
                   "--label", label, "--mode", "contract", "--repeats", "3"]
        with (output / (label + ".log")).open("x", encoding="utf-8") as log:
            process = subprocess.run(command, stdout=log, stderr=subprocess.STDOUT, text=True, check=False)
        require(process.returncode == 0, label + " evaluator failed; original log retained")
        require(validate_release(bundle, baseline, candidate, release_path) == gate,
                "release or freeze metadata changed during measurement")
    reports = {label: read_object(output / (label + ".json")) for label in ("baseline", "candidate")}
    require(all(report["measurement_valid"] for report in reports.values()), "measurement identity invalid")
    fixture = read_object(bundle_file(bundle, "heldout/i7-final16.json"))
    expected_ids = [case["id"] for case in fixture["cases"]]
    require(len(expected_ids) == frozen["counts"]["cases"], "frozen case count differs from fixture")
    require(all([case["id"] for case in report["cases"]] == expected_ids for report in reports.values()),
            "case roster changed or cases omitted")
    pairs = [{"id": base["id"], "baseline_passed": base["observed"]["passed"],
              "candidate_passed": cand["observed"]["passed"]}
             for base, cand in zip(reports["baseline"]["cases"], reports["candidate"]["cases"], strict=True)]
    comparison = {
        "created_utc": datetime.now(UTC).isoformat(), "protocol_id": frozen["protocol_id"],
        "summaries": {label: report["summary"] for label, report in reports.items()}, "pairs": pairs,
        "gains": sum(pair["candidate_passed"] and not pair["baseline_passed"] for pair in pairs),
        "regressions": sum(pair["baseline_passed"] and not pair["candidate_passed"] for pair in pairs),
        "limits": "Contract only; synthetic texts; character-counter double; extraction, retrieval and model not measured.",
    }
    write_object(output / "comparison.json", comparison)
    return comparison


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", type=Path, required=True, help="Unpacked reserved bundle, distinct from product tree")
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--candidate", type=Path, required=True)
    parser.add_argument("--release", type=Path, required=True, help="Integrator attestation linked to actual native evidence")
    parser.add_argument("--output", type=Path, required=True, help="New result directory; existing results are never overwritten")
    args = parser.parse_args()
    result = run_paired(args.bundle, args.baseline, args.candidate, args.release, args.output)
    print(json.dumps({"summaries": result["summaries"], "gains": result["gains"], "regressions": result["regressions"]}))


if __name__ == "__main__":
    main()
