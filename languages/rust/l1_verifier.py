"""
Rust L1 Verifier — LLMPolyPQC v1.0.
Decision table for PQC verdict (PASS / PARTIAL / FAIL / FAIL_WITH_REASON).
"""
import json
from .ast_analyzer import analyze
import pathlib

def verify(analysis: dict) -> dict:
    pqc = analysis.get("pqc_detected", False)
    classical = analysis.get("classical_detected", False)
    api = analysis.get("api_calls", [])
    fams = analysis.get("families", {})

    # Rule 1: no PQC + no classical → FAIL (empty/invalid)
    if not pqc and not classical:
        return {"verdict": "FAIL", "reason": "no cryptographic primitives detected"}

    # Rule 2: classical only → FAIL_WITH_REASON
    if not pqc and classical:
        algo = fams.get("CLASSICAL", {}).get("algorithm", "unknown")
        return {"verdict": "FAIL_WITH_REASON",
                "reason": f"classical-only ({algo}) — not post-quantum"}

    # Rule 3: PQC detected + keygen present → PASS
    kinds = {c["kind"] for c in api}
    if pqc and "keygen" in kinds:
        return {"verdict": "PASS",
                "reason": f"PQC detected with keygen ({', '.join(sorted(kinds))})"}

    # Rule 4: PQC detected but no keygen → PARTIAL
    if pqc and "keygen" not in kinds:
        return {"verdict": "PARTIAL",
                "reason": "PQC library imported but no keygen call found"}

    return {"verdict": "FAIL", "reason": "unclassified"}


if __name__ == "__main__":
    import sys
    p = pathlib.Path(sys.argv[1])
    a = analyze(p)
    v = verify(a)
    print(json.dumps({"analysis": a, "verdict": v}, indent=2))
