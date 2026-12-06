"""Release-gate tests use fabricated manifests, never the closed I7 final."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path
from types import SimpleNamespace

import pytest

from tools.qualification import i7_evaluation as evaluation


@pytest.fixture
def prepared(tmp_path, monkeypatch):
    bundle, baseline, candidate = [tmp_path / name for name in ("bundle", "baseline", "candidate")]
    bundle.mkdir()
    for root in (baseline, candidate):
        (root / "services").mkdir(parents=True)
        (root / "services" / "fixture.py").write_text("VALUE = 1\n")
    payload = bundle / "payload.txt"
    payload.write_text("A gate unit-test placeholder; no final data.\n")
    fixture = bundle / "heldout/i7-final16.json"
    fixture.parent.mkdir()
    fixture.write_text('{"cases": [{"id": "explicit-test-A"}, {"id": "explicit-test-B"}]}')
    for name in evaluation.REQUIRED_BUNDLE_FILES[1:]:
        path = bundle / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("# Explicit gate-test placeholder, never executed.\n")
    native = tmp_path / "native.json"
    native.write_text('{"explicit_test_double": true}\n')
    frozen = {"protocol_id": "gate-test", "reference_git_head": "baseline-revision", "counts": {"cases": 2},
              "files": {name: {"sha256": evaluation.digest(bundle / name)}
                        for name in (*evaluation.REQUIRED_BUNDLE_FILES, "payload.txt")}}
    evaluation.write_object(bundle / "freeze.json", frozen)
    release = {"protocol_id": "gate-test", "independent_evaluator_authorized": True,
               "development_gates_completed": True,
               "baseline": {"git_head": "baseline-revision", "source_manifest_sha256": evaluation.source_manifest_digest(baseline)},
               "candidate": {"git_head": "candidate-revision", "source_manifest_sha256": evaluation.source_manifest_digest(candidate)},
               "native": {"positions_per_arm": 4, "executed_both_arms": True,
                          "real_model_when_called": True, "stops_verified": True,
                          "receipts": [{"path": str(native), "sha256": evaluation.digest(native)}]}}
    path = tmp_path / "release.json"
    evaluation.write_object(path, release)
    monkeypatch.setattr(evaluation, "git_head", lambda root: root.name + "-revision")
    committed_sources = evaluation.source_manifest(baseline)
    monkeypatch.setattr(evaluation, "git_source_manifest", lambda root, commit: dict(committed_sources))
    return {"bundle": bundle, "baseline": baseline, "candidate": candidate, "release_path": path,
            "release": release, "payload": payload, "native": native, "output": tmp_path / "never-opened"}


def check(prepared):
    return evaluation.validate_release(*(prepared[name] for name in ("bundle", "baseline", "candidate", "release_path")))


def rewrite_release(prepared):
    prepared["release_path"].write_text(json.dumps(prepared["release"]))


def test_gate_accepts_matching_evidence_metadata_without_executing_product(prepared, monkeypatch):
    monkeypatch.setattr(evaluation.subprocess, "run", lambda *a, **kw: pytest.fail("No process permitted in gate-only test"))
    assert check(prepared)["release"]["protocol_id"] == "gate-test"


@pytest.mark.parametrize("field", ["independent_evaluator_authorized", "development_gates_completed"])
def test_missing_authorization_or_development_cannot_open_final(prepared, field):
    prepared["release"][field] = False
    rewrite_release(prepared)
    with pytest.raises(ValueError, match="I7 final remains closed"):
        check(prepared)


@pytest.mark.parametrize(("field", "value"), [("positions_per_arm", 3), ("executed_both_arms", False),
                                               ("real_model_when_called", False), ("stops_verified", False), ("receipts", [])])
def test_incomplete_native_recipe_rejects_before_output_or_subprocess(prepared, monkeypatch, field, value):
    prepared["release"]["native"][field] = value
    rewrite_release(prepared)
    monkeypatch.setattr(evaluation.subprocess, "run", lambda *a, **kw: pytest.fail("Final must not be executed"))
    with pytest.raises(ValueError, match="I7 final remains closed"):
        evaluation.run_paired(*(prepared[name] for name in ("bundle", "baseline", "candidate", "release_path", "output")))
    assert not prepared["output"].exists()


@pytest.mark.parametrize("target", ["payload", "native"])
def test_changed_frozen_input_or_native_receipt_rejects(prepared, target):
    prepared[target].write_text("Changed after attestation")
    with pytest.raises(ValueError, match="changed|mismatch"):
        check(prepared)


@pytest.mark.parametrize("arm", ["baseline", "candidate"])
def test_changed_product_cannot_inherit_earlier_native_validation(prepared, arm):
    (prepared[arm] / "services" / "fixture.py").write_text("VALUE = 2\n")
    with pytest.raises(ValueError, match="service sources (changed|do not match)"):
        check(prepared)


def test_wrong_baseline_cannot_be_substituted_even_with_self_consistent_release(prepared, monkeypatch):
    monkeypatch.setattr(evaluation, "git_head", lambda root: "other-baseline" if root.name == "baseline" else "candidate-revision")
    prepared["release"]["baseline"]["git_head"] = "other-baseline"
    rewrite_release(prepared)
    with pytest.raises(ValueError, match="frozen reference"):
        check(prepared)


def test_bundle_manifest_cannot_point_outside_its_directory(prepared):
    frozen_path = prepared["bundle"] / "freeze.json"
    frozen = json.loads(frozen_path.read_text())
    frozen["files"]["../native.json"] = {"sha256": evaluation.digest(prepared["native"])}
    frozen_path.write_text(json.dumps(frozen))
    with pytest.raises(ValueError, match="escapes bundle"):
        check(prepared)


def test_existing_result_is_never_overwritten(prepared):
    prepared["output"].mkdir()
    marker = prepared["output"] / "prior-result.json"
    marker.write_text('{"retained": true}')
    with pytest.raises(FileExistsError):
        evaluation.run_paired(*(prepared[name] for name in ("bundle", "baseline", "candidate", "release_path", "output")))
    assert marker.read_text() == '{"retained": true}'


def test_no_empty_product_manifest_can_be_attested(tmp_path):
    with pytest.raises(ValueError, match="No product service sources"):
        evaluation.source_manifest_digest(tmp_path)


def test_protocol_identity_cannot_be_reused_for_another_lot(prepared):
    prepared["release"]["protocol_id"] = "different-protocol"
    rewrite_release(prepared)
    with pytest.raises(ValueError, match="protocol mismatch"):
        check(prepared)


@pytest.mark.parametrize("mutation", ["modify", "add", "delete"])
def test_baseline_changes_before_attestation_cannot_be_relabelled_as_the_reference(prepared, mutation):
    service = prepared["baseline"] / "services"
    if mutation == "modify":
        (service / "fixture.py").write_text("VALUE = 999\n")
    else:
        (service / "new_untracked.py").write_text("ADDED = True\n")
        if mutation == "delete":
            (service / "fixture.py").unlink()
    prepared["release"]["baseline"]["source_manifest_sha256"] = evaluation.source_manifest_digest(prepared["baseline"])
    rewrite_release(prepared)
    with pytest.raises(ValueError, match="do not match the frozen commit"):
        check(prepared)


def test_same_working_directory_cannot_supply_both_arms(prepared):
    prepared["candidate"] = prepared["baseline"]
    prepared["release"]["candidate"] = dict(prepared["release"]["baseline"])
    rewrite_release(prepared)
    with pytest.raises(ValueError, match="distinct working directories"):
        check(prepared)


def test_git_blob_manifest_reads_the_committed_bytes_not_modified_working_files(tmp_path):
    """Real disposable Git objects verify the independent reference identity."""
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    service = tmp_path / "services"
    (service / "nested").mkdir(parents=True)
    first = service / "a file.py"
    second = service / "nested" / "other.py"
    first.write_text("# Français\nVALUE = 1\n", encoding="utf-8")
    second.write_text("OTHER = 2\n")
    (service / "ignored.json").write_text('{}')
    expected = evaluation.source_manifest(tmp_path)
    subprocess.run(["git", "add", "services"], cwd=tmp_path, check=True)
    subprocess.run(["git", "-c", "user.name=Qualification fixture", "-c", "user.email=fixture@example.invalid",
                    "commit", "-qm", "Freeze independent identity fixture"], cwd=tmp_path, check=True)
    commit = evaluation.git_head(tmp_path)
    first.write_text("VALUE = 999\n")
    (service / "untracked.py").write_text("NEW = 3\n")
    assert evaluation.git_source_manifest(tmp_path, commit) == expected
    assert evaluation.source_manifest(tmp_path) != expected


def test_unfrozen_oracle_is_rejected_before_any_execution(prepared):
    frozen_path = prepared["bundle"] / "freeze.json"
    frozen = json.loads(frozen_path.read_text())
    del frozen["files"][evaluation.REQUIRED_BUNDLE_FILES[1]]
    frozen_path.write_text(json.dumps(frozen))
    with pytest.raises(ValueError, match="identity missing"):
        check(prepared)


@pytest.mark.parametrize("omit_case", [False, True])
def test_paired_orchestration_keeps_regressions_and_rejects_shared_omission(prepared, monkeypatch, omit_case):
    """Fabricated subprocess reports test orchestration, not RAG performance."""
    labels = []

    def fabricated_process(command, **kwargs):
        label = command[command.index("--label") + 1]
        labels.append(label)
        cases = [{"id": "explicit-test-A", "observed": {"passed": label == "baseline"}},
                 {"id": "explicit-test-B", "observed": {"passed": False}}]
        if omit_case:
            cases.pop()
        report = {"measurement_valid": True, "cases": cases, "summary": {"cases": len(cases), "explicit_test_double": True}}
        evaluation.write_object(Path(command[command.index("--output") + 1]), report)
        return SimpleNamespace(returncode=0)

    monkeypatch.setattr(evaluation.subprocess, "run", fabricated_process)
    args = (prepared[name] for name in ("bundle", "baseline", "candidate", "release_path", "output"))
    if omit_case:
        with pytest.raises(ValueError, match="cases omitted"):
            evaluation.run_paired(*args)
        assert not (prepared["output"] / "comparison.json").exists()
    else:
        result = evaluation.run_paired(*args)
        assert result["regressions"] == 1 and result["gains"] == 0
        assert len(result["pairs"]) == 2
    assert labels == ["baseline", "candidate"]
    assert (prepared["output"] / "baseline.json").exists()
    assert (prepared["output"] / "candidate.json").exists()
