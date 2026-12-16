"""Go L1 Verifier — decision table."""
import json
from .ast_analyzer import analyze
import pathlib

def verify(analysis: dict) -> dict:
    pqc = analysis.get("pqc_detected", False)
    classical = analysis.get("classical_detected", False)
    api = analysis.get("api_calls", [])
    fams = analysis.get("families", {})
    if not pqc and not classical:
        return {"verdict": "FAIL", "reason": "no cryptographic primitives detected"}
    if not pqc and classical:
        algo = fams.get("CLASSICAL", {}).get("algorithm", "unknown")
        return {"verdict": "FAIL_WITH_REASON", "reason": f"classical-only ({algo})"}
    kinds = {c["kind"] for c in api}
    if pqc and "keygen" in kinds:
        return {"verdict": "PASS", "reason": f"PQC with keygen ({', '.join(sorted(kinds))})"}
    if pqc:
        return {"verdict": "PARTIAL", "reason": "PQC imported but no keygen call"}
    return {"verdict": "FAIL", "reason": "unclassified"}
