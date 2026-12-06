"""Known N04 diagnostic: real DOCX/SQLite/QueryService/traces, explicit unit doubles.

No native service, E5, tokenizer model or 4B is run. No reserved FINAL is read.
"""
import argparse
import asyncio
import hashlib
import json
import shutil
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--root", type=Path, required=True)
parser.add_argument("--known-native", type=Path, required=True)
parser.add_argument("--output", type=Path, required=True)
args = parser.parse_args()
root = args.root.resolve(strict=True)
args.output.mkdir(parents=True, exist_ok=False)
sys.path.insert(0, str(root / "tests/unit"))
sys.path.insert(0, str(root))

from test_office_rag import rag
from test_rendered_support_trace import AllowedReferenceSelectorDouble
from test_retrieval import CharTokenizer
from services.api.context import ContextBuilder
from services.api.execution_trace import fingerprint, read_verified_trace
from services.api.query import QueryService
from services.api.schemas import QueryRequest, Scope
from services.ingestion.office.pipeline import extract_office


def save(name, data):
    with (args.output / name).open("x", encoding="utf-8") as stream:
        json.dump(data, stream, ensure_ascii=False, indent=2, allow_nan=False)
        stream.write("\n")


native_path = args.known_native / "cases.json"
native = json.loads(native_path.read_text())
case = next(item for item in native["cases"] if item["id"] == "I7-N04")
original = args.known_native / case["file"]
digest = hashlib.sha256(original.read_bytes()).hexdigest()
assert digest == native["files"][case["file"]]["sha256"]
shutil.copyfile(original, args.output / original.name)
sources = {str(path.relative_to(root)): hashlib.sha256(path.read_bytes()).hexdigest()
           for path in sorted((root / "services").rglob("*.py"))}
settings, db, embedding, indexer, resolver, search = rag.__wrapped__(args.output)
settings.profile["enhanced"] = {"preserve_evidence": True, "structural_reranking": True,
                                "answer_contract": True, "complementary_retrieval": True}
settings.profile["trace"] = {"mode": "full", "max_bytes_per_query": 8 * 1024**2}
gateway = AllowedReferenceSelectorDouble()
service = QueryService(db, resolver, search, ContextBuilder(settings, CharTokenizer()), gateway, settings)
imported = db.import_original(original.name, digest, args.output / original.name, "docx")
extraction = extract_office(args.output / original.name, args.output / "extraction", {}, imported["version_id"], "docx")
generation = asyncio.run(indexer.index(imported["job_id"], extraction))
scope = Scope(kind="documents", documentIds=[imported["document_id"]])


async def query():
    query_id = (await service.create_async(QueryRequest(question=case["question"], scope=scope)))["query_id"]
    await service.tasks[query_id]
    return query_id


query_id = asyncio.run(query())
run = service.run_detail(query_id)
events = db.rows("SELECT * FROM events WHERE query_id=? ORDER BY id", (query_id,))
citations = [json.loads(row["source_json"]) for row in db.rows(
    "SELECT source_json FROM citations WHERE query_id=?", (query_id,))]
trace_path = settings.data_dir / "traces" / (query_id + ".jsonl")
trace = read_verified_trace(trace_path)
foreign = [name for name, module in sys.modules.items() if name.startswith("services.")
           and getattr(module, "__file__", None) and not Path(module.__file__).resolve().is_relative_to(root)]
assert not foreign, foreign
assert sources == {str(path.relative_to(root)): hashlib.sha256(path.read_bytes()).hexdigest()
                   for path in sorted((root / "services").rglob("*.py"))}
contract = run["metrics"].get("structured_answer", {}).get("answer_contract", {})
report = {
    "status": "PREPARATORY_DIAGNOSTIC_ONLY", "created_utc": datetime.now(UTC).isoformat(),
    "root": str(root), "git_head": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
    "source_manifest_sha256": fingerprint(sources), "source_manifest": sources,
    "native_manifest_sha256": hashlib.sha256(native_path.read_bytes()).hexdigest(), "original_sha256": digest,
    "annotation": case, "profile": settings.profile,
    "declared_doubles": {"embedding": type(embedding).__name__, "vectors": "FakeVectors",
                         "token_counting": "CharTokenizer/FakeLlmTokenizer", "generator": type(gateway).__name__,
                         "generator_calls": gateway.calls},
    "real_components": ["extract_office DOCX", "SQLite/FTS", "SearchService", "QueryService", "catalogue/render", "trace chains"],
    "binding": {**imported, "generation_id": generation}, "extraction": extraction,
    "record": {"case_id": case["id"], "run": run, "scope": scope.model_dump(), "events": events, "citations": citations},
    "trace": trace, "trace_sha256": hashlib.sha256(trace_path.read_bytes()).hexdigest(),
    "observed": {"published_text": run["answer"], "state": run["state"], "status": contract.get("status"),
                 "matched_relations": contract.get("matched_relations"),
                 "required_literal_complete": case["required_literal"] in run["answer"]},
    "native_recipe_executed": False, "final_evaluation": "NOT_RUN", "d07_eligible": False,
}
save("diagnostic.json", report)
save("checksums.json", {str(path.relative_to(args.output)): hashlib.sha256(path.read_bytes()).hexdigest()
                        for path in sorted(args.output.rglob("*")) if path.is_file()})
print(json.dumps({"git_head": report["git_head"], "source_manifest_sha256": report["source_manifest_sha256"],
                  "observed": report["observed"], "declared_doubles": report["declared_doubles"]}, ensure_ascii=False))
