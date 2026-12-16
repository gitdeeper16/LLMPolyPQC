"""C L1 Verifier — decision table (same logic as Rust/Go)."""
from .ast_analyzer import analyze
def verify(analysis: dict) -> dict:
    pqc = analysis.get("pqc_detected", False)
    classical = analysis.get("classical_detected", False)
    api = analysis.get("api_calls", [])
    fams = analysis.get("families", {})
    if not pqc and not classical:
        return {"verdict": "FAIL", "reason": "no primitives"}
    if not pqc and classical:
        return {"verdict": "FAIL_WITH_REASON", "reason": f"classical-only ({fams.get('CLASSICAL',{}).get('algorithm','?')})"}
    kinds = {c["kind"] for c in api}
    if pqc and "keygen" in kinds:
        return {"verdict": "PASS", "reason": f"PQC with keygen ({', '.join(sorted(kinds))})"}
    if pqc:
        return {"verdict": "PARTIAL", "reason": "PQC imported, no keygen"}
    return {"verdict": "FAIL", "reason": "unclassified"}
