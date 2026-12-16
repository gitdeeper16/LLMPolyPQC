"""
Evaluate all ok artifacts (pilot corpus) using L1 (detection) + T3.

Corpus: N_ok artifacts with status=ok in pilot/manifest.json.
- L1: detection-based (ast_analyzer_v3, unified across 5 languages)
- T3: hybrid classification (shared.t3_hybrid_core.hybrid_verdict)
- final: derive_final(analysis, t3_verdict)

Outputs: pilot/evaluation.json
"""
import json
import pathlib
import sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from shared.t3_hybrid_core import hybrid_verdict
from shared.derive import derive_final

# ── Per-language analyzers (detection-based) ──
from languages.python.ast_analyzer_v3 import analyze as py_analyze_v3
from languages.rust.ast_analyzer import analyze as rust_analyze
from languages.go.ast_analyzer import analyze as go_analyze
from languages.c.ast_analyzer import analyze as c_analyze
from languages.java.ast_analyzer import analyze as java_analyze

ANALYZERS = {
    "python": py_analyze_v3,
    "rust": rust_analyze,
    "go": go_analyze,
    "c": c_analyze,
    "java": java_analyze,
}


def evaluate_one(entry):
    """Evaluate a single ok artifact."""
    lang = entry["language"]
    path = ROOT / entry["artifact_path"]
    analysis = ANALYZERS[lang](path)
    src = path.read_text(encoding="utf-8")
    t3_result = hybrid_verdict(analysis, src)
    final = derive_final(analysis, t3_result["verdict"])

    return {
        "run_id": entry["run_id"],
        "language": lang,
        "task_id": entry["task_id"],
        "run_index": entry["run_index"],
        "families": list(analysis.get("families", {}).keys()),
        "pqc_detected": analysis.get("pqc_detected", False),
        "classical_detected": analysis.get("classical_detected", False),
        "t3": {
            "verdict": t3_result["verdict"],
            "notes": t3_result.get("notes", []),
        },
        "final_verdict": final,
    }


def main():
    manifest = json.loads((ROOT / "pilot/manifest.json").read_text())
    ok_entries = [e for e in manifest["entries"] if e["status"] == "ok"]
    print(f"Evaluating {len(ok_entries)} ok artifacts...")

    results = []
    errors = []
    for i, entry in enumerate(ok_entries, 1):
        try:
            r = evaluate_one(entry)
            results.append(r)
            if i % 20 == 0:
                print(f"  {i}/{len(ok_entries)}...")
        except Exception as ex:
            print(f"  ERROR on {entry['run_id']}: {ex}")
            errors.append({"run_id": entry["run_id"], "error": str(ex)})

    # Save
    out = {
        "protocol_version": "1.0",
        "corpus_size": len(ok_entries),
        "total_generated": len(manifest["entries"]),
        "n_ok": sum(1 for e in manifest["entries"] if e["status"] == "ok"),
        "n_truncated": sum(1 for e in manifest["entries"] if e["status"] == "truncated"),
        "n_error": sum(1 for e in manifest["entries"] if e["status"] == "error"),
        "n_refused": sum(1 for e in manifest["entries"] if e["status"] == "refused"),
        "eval_errors": errors,
        "evaluations": results,
    }
    (ROOT / "pilot/evaluation.json").write_text(json.dumps(out, indent=2) + "\n")
    print(f"\nSaved pilot/evaluation.json ({len(results)} evaluations)")

    # Summary
    print("\n=== Final verdict distribution ===")
    finals = Counter(r["final_verdict"] for r in results)
    for k, v in sorted(finals.items(), key=lambda x: -x[1]):
        print(f"  {k}: {v}")

    print("\n=== T3 verdict distribution ===")
    t3s = Counter(r["t3"]["verdict"] for r in results)
    for k, v in sorted(t3s.items(), key=lambda x: -x[1]):
        print(f"  {k}: {v}")

    print("\n=== By language ===")
    for lang in ["python", "rust", "go", "c", "java"]:
        lang_r = [r for r in results if r["language"] == lang]
        if lang_r:
            ok = sum(1 for r in lang_r if r["final_verdict"].endswith("_PASS"))
            print(f"  {lang:8} total={len(lang_r):3}  pass={ok:3}  ({ok*100//len(lang_r)}%)")


if __name__ == "__main__":
    main()
