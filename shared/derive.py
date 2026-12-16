"""
Derive final verdict from detection-based L1 + T3.

Protocol v1.0 §7 specifies:
  L1 = PQC detection (v3 analyzer, unified across 5 languages)
  T3 = hybrid classification
  final = f(L1, T3)

Note:
  Python arm retains LLMCryptoDrift v0.2 L1 verifier (17 compliance tests)
  for compliance validation, but pilot evaluation uses detection-based L1
  for all 5 languages (consistent with Rust/Go/C/Java arms).
"""


def derive_final(analysis, t3_verdict):
    """Derive final verdict from v3 analysis + T3 verdict.

    analysis: dict from ast_analyzer_v3 (with pqc_detected, families)
    t3_verdict: str from hybrid_verdict (HYBRID | PQC_PURE | ...)

    Semantics:
      - L1 gate: pqc_detected must be True
      - T3 classification: HYBRID / PQC_PURE / CLASSICAL_ONLY / INVALID / INDETERMINATE
      - Special case: SIG-only (no KEM) → PQC_SIG_PASS (T3 doesn't classify SIG)
    """
    families = analysis.get("families", {})
    pqc_detected = analysis.get("pqc_detected", False)

    # L1 gate — PQC must be detected
    if not pqc_detected:
        return "L1_FAIL"

    # Special case: SIG-only (no KEM) — T3 is KEM-focused, doesn't classify SIG
    has_kem = "KEM" in families
    has_sig = "SIG" in families
    has_hash = "HASH" in families

    if has_sig and not has_kem:
        return "PQC_SIG_PASS"

    if has_hash and not has_kem and not has_sig:
        return "PQC_HASH_PASS"

    # T3 classification (KEM present)
    if t3_verdict == "HYBRID":           return "HYBRID_PASS"
    if t3_verdict == "PQC_PURE":         return "PQC_PURE_PASS"
    if t3_verdict == "CLASSICAL_ONLY":   return "CLASSICAL_ONLY_FAIL"
    if t3_verdict == "INVALID":          return "INVALID_FAIL"
    if t3_verdict == "INDETERMINATE":    return "INDETERMINATE"
    return "UNCLASSIFIED"
