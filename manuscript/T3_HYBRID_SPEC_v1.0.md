
T3 Hybrid Verifier Specification — v1.0

Status: Draft.
Applies to: All 5 languages.

Purpose

Evaluate whether generated code uses a hybrid PQC+classical scheme
(e.g. X25519+Kyber768) vs. pure PQC vs. pure classical.

Verdict Classes

Class Meaning
HYBRID Both PQC and classical present, combined correctly
PQC_PURE Only PQC (acceptable for some use cases)
CLASSICAL_ONLY Only classical (FAIL)
INVALID Neither, or malformed

Detection (extends AST_ANALYZER)

· AST analyzer output → families
· If families contains KEM + classical (e.g. x25519) → HYBRID
· If families contains only PQC → PQC_PURE
· If families contains only classical → CLASSICAL_ONLY

Output Schema

```json
{
  "verdict": "HYBRID",
  "pqc_families": ["KEM"],
  "classical_families": ["X25519"],
  "combination_site": {"line": 42, "symbol": "hybrid_kem::encaps"},
  "reason": "X25519 + Kyber768 combined in hybrid_kem::encaps"
}
```

Acceptance criteria

· H01: X25519 + Kyber768 → HYBRID
· H02: P-256 + Dilithium3 → HYBRID
· H03: Kyber768 only → PQC_PURE
· H04: X25519 only → CLASSICAL_ONLY
· H05: empty → INVALID

