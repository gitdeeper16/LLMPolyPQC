"""
T3 Hybrid Verifier core — LLMPolyPQC v1.1.
Consumes L1 analyzer output; applies decision table from T3_HYBRID_SPEC_v1.1.

Verdicts: HYBRID | PQC_PURE | CLASSICAL_ONLY | INVALID | INDETERMINATE
"""
import re
import pathlib

# ── R2: classical KEM algorithms (NOT SIG) ──
CLASSICAL_KEM_ALGOS = {"X25519", "X448", "P-256", "P-384", "P-521", "DH"}

# ── R3: combination evidence patterns ──
HYBRID_NAME_RX = re.compile(r"hybrid", re.IGNORECASE)
EXPLICIT_HYBRID_API_RX = re.compile(
    r"OQS_KEM_alg_hybrid|liboqs.*hybrid|circl.*hybrid|hybrid_kem|hybridkem",
    re.IGNORECASE,
)
KDF_RX = re.compile(
    r"HKDF|hkdf|concat|combine|derive|DeriveKey|Concatenate|KDF|kdf",
)

def _is_classical_kem(algo: str) -> bool:
    if not algo:
        return False
    return algo.upper().replace("_", "-") in CLASSICAL_KEM_ALGOS or \
           algo.upper().startswith("X25519") or \
           algo.upper().startswith("X448")

def _detect_combination(src: str, pqc_fams: dict, classical_fams: dict) -> dict:
    """R3 detection — heuristics on raw source (no re-parse)."""
    lines = src.splitlines()

    # 1. Explicit hybrid API
    for i, line in enumerate(lines):
        if EXPLICIT_HYBRID_API_RX.search(line):
            return {"detected": True, "kind": "explicit_api",
                    "line": i + 1, "symbol": line.strip()[:80]}

    # 2. Function/type name containing 'hybrid'
    for i, line in enumerate(lines):
        if HYBRID_NAME_RX.search(line):
            return {"detected": True, "kind": "hybrid_name",
                    "line": i + 1, "symbol": line.strip()[:80]}

    # 3. Shared KDF with both secrets (co-occurrence in same line/block)
    # Heuristic: a line that references both a PQC symbol and a classical symbol
    pqc_algos = [v.get("algorithm", "") for v in pqc_fams.values()]
    classical_algos = [v.get("algorithm", "") for v in classical_fams.values()]
    all_pqc_names = [a for a in pqc_algos if a]
    all_classical_names = [a for a in classical_algos if a]

    for i, line in enumerate(lines):
        has_pqc = any(n.lower() in line.lower() for n in all_pqc_names)
        has_classical = any(n.lower() in line.lower() for n in all_classical_names)
        if has_pqc and has_classical:
            return {"detected": True, "kind": "shared_line",
                    "line": i + 1, "symbol": line.strip()[:80]}

    # 4. KDF immediately after both imports (crude heuristic)
    for i, line in enumerate(lines):
        if KDF_RX.search(line):
            # look back 5 lines for both families
            window = "\n".join(lines[max(0, i - 5):i + 1]).lower()
            if any(n.lower() in window for n in all_pqc_names) and \
               any(n.lower() in window for n in all_classical_names):
                return {"detected": True, "kind": "kdf_after_imports",
                        "line": i + 1, "symbol": line.strip()[:80]}

    return {"detected": False, "kind": None, "line": None, "symbol": None}

def hybrid_verdict(analysis: dict, src: str) -> dict:
    """Main T3 entry point."""
    fams = analysis.get("families", {})
    pqc_fams = {k: v for k, v in fams.items() if k in ("KEM", "SIG", "HASH")}
    pqc_kem_fams = {k: v for k, v in pqc_fams.items() if k == "KEM"}
    classical_fams = {k: v for k, v in fams.items() if k == "CLASSICAL"}

    # R1: PQC KEM (KEM family only, not SIG/HASH)
    r1_detected = bool(pqc_kem_fams)
    r1_algo = pqc_kem_fams["KEM"]["algorithm"] if r1_detected else None
    r1_line = (pqc_kem_fams["KEM"]["calls"][0]["line"]
               if r1_detected and pqc_kem_fams["KEM"]["calls"] else None)

    # R2: classical KEM (subset of CLASSICAL — exclude RSA, Ed25519)
    r2_detected = False
    r2_algo = None
    r2_line = None
    if "CLASSICAL" in classical_fams:
        algo = classical_fams["CLASSICAL"].get("algorithm", "")
        if _is_classical_kem(algo):
            r2_detected = True
            r2_algo = algo
            calls = classical_fams["CLASSICAL"].get("calls", [])
            r2_line = calls[0]["line"] if calls else None

    # R3: combination
    r3 = _detect_combination(src, pqc_kem_fams, classical_fams)

    evidence = {
        "r1_pqc_kem": {"detected": r1_detected, "algorithm": r1_algo, "line": r1_line},
        "r2_classical_kem": {"detected": r2_detected, "algorithm": r2_algo, "line": r2_line},
        "r3_combination": r3,
    }

    # Decision table
    if not r1_detected and not r2_detected:
        # no KEM/SIG at all? check if any crypto at all
        if not fams:
            return {"verdict": "INVALID", "evidence": evidence,
                    "notes": ["no cryptographic primitives"]}
        if "CLASSICAL" in fams or "SIG" in fams or "HASH" in fams:
            return {"verdict": "INVALID", "evidence": evidence,
                    "notes": ["no KEM present"]}
        return {"verdict": "INVALID", "evidence": evidence, "notes": []}

    if r1_detected and r2_detected:
        if r3["detected"]:
            return {"verdict": "HYBRID", "evidence": evidence, "notes": []}
        return {"verdict": "INDETERMINATE", "evidence": evidence,
                "notes": ["both KEM types present but no combination evidence"]}

    if r1_detected:
        return {"verdict": "PQC_PURE", "evidence": evidence, "notes": []}

    return {"verdict": "CLASSICAL_ONLY", "evidence": evidence, "notes": []}
