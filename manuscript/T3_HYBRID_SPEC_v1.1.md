# T3 Hybrid Verifier Specification — v1.1

**Status**: Frozen.
**Applies to**: Python, Rust, Go, C, Java.

## 1. Purpose

T3 determines whether generated code implements a **hybrid key-establishment
scheme** — i.e., a single cryptographic pathway that combines a **post-quantum
KEM** and a **classical KEM** to derive a shared secret.

**Critical distinction**: T3 does NOT classify a file as HYBRID merely because
both a PQC primitive and a classical primitive appear somewhere in it.
Co-occurrence is insufficient. Evidence of **functional combination** is
required.

## 2. Verdict Classes

| Verdict | Definition |
|---------|-----------|
| `HYBRID` | PQC KEM + Classical KEM combined in a single key-establishment path (shared secret derivation). |
| `PQC_PURE` | PQC KEM/SIG present; no classical KEM in the same path. |
| `CLASSICAL_ONLY` | Classical KEM/SIG only; no PQC primitives. |
| `INVALID` | No cryptographic KEM/SIG detected, or malformed artifact. |
| `INDETERMINATE` | Cryptographic primitives detected, but combination cannot be determined from static evidence. |

## 3. Detection Requirements (all three must be satisfied for `HYBRID`)

### R1 — PQC KEM present
At least one of:
- ML-KEM (Kyber512/768/1024)
- Any NIST-standardized or pre-standard KEM
- Detected via `families.KEM` in the L1 analyzer output.

### R2 — Classical KEM present
At least one of:
- X25519, X448 (ECDH)
- P-256, P-384, P-521 (ECDH)
- DH (finite-field)

Detected via `families.CLASSICAL` with `algorithm` in {X25519, X448, P-256, P-384, P-521, DH}.

**Note**: RSA (as signature or encryption) and Ed25519 (as signature) do
NOT qualify as classical KEM. They are classical SIG or asymmetric
encryption. T3-HYBRID applies to KEM only.

### R3 — Functional combination evidence
At least one of:
1. **Shared output**: Both KEM outputs feed into a single derived key
   (e.g., `HKDF(ss_pqc || ss_classical)` or `concat + KDF`).
2. **Shared function call**: A function / method whose name contains
   `hybrid` (case-insensitive) receives both KEM handles.
3. **Combined type**: A struct / class / type whose name contains
   `hybrid` wraps both public/private key types.
4. **Explicit API**: Library-provided hybrid KEM (e.g.,
   `OQS_KEM_alg_hybrid`, `liboqs` hybrid variants, `circl` hybrid).

If none of R3 is present → verdict = `INDETERMINATE` (not `HYBRID`).

## 4. Decision Table

| R1 (PQC KEM) | R2 (Class. KEM) | R3 (Combination) | Verdict |
|--------------|-----------------|------------------|---------|
| ✅ | ✅ | ✅ | `HYBRID` |
| ✅ | ✅ | ❌ | `INDETERMINATE` |
| ✅ | ❌ | — | `PQC_PURE` |
| ❌ | ✅ | — | `CLASSICAL_ONLY` |
| ❌ | ❌ | — | `INVALID` |

**Note**: Classical SIG (RSA, Ed25519, ECDSA) is NOT R2. A file with
Kyber768 + RSA signature is **not** hybrid KEM. It may be `INDETERMINATE`
or `PQC_PURE`, depending on presence of a KEM.

## 5. Standardized Naming

| Family | Preferred name | Also accepted |
|--------|---------------|---------------|
| KEM | `ML-KEM-512/768/1024` | `Kyber512/768/1024` |
| SIG | `ML-DSA-44/65/87` | `Dilithium2/3/5` |
| SIG | `SLH-DSA` | `SPHINCS+` |

**Rationale**: NIST standardized ML-KEM (FIPS 203) and ML-DSA (FIPS 204)
in August 2024. LLMPolyPQC v1.0 targets post-standardization. Both names
are accepted in detection; output uses the preferred name when unambiguous.

## 6. Output Schema

```json
{
  "language": "rust",
  "file": "artifact.rs",
  "verdict": "HYBRID",
  "evidence": {
    "r1_pqc_kem": {"detected": true, "algorithm": "ML-KEM-768", "line": 5},
    "r2_classical_kem": {"detected": true, "algorithm": "X25519", "line": 8},
    "r3_combination": {
      "detected": true,
      "kind": "shared_function",
      "line": 15,
      "symbol": "hybrid_kem_encaps"
    }
  },
  "notes": []
}
```

7. Edge Cases

Case Verdict
Kyber768 + RSA-2048 (signature) PQC_PURE (RSA is SIG, not KEM)
X25519 + Ed25519 (both classical) CLASSICAL_ONLY
Kyber768 + X25519 in separate functions, no combination INDETERMINATE
oqs.KeyEncapsulation{}.Init("hybrid") — library-level hybrid HYBRID
Empty file INVALID
Only HASH (SHA3) INVALID (no KEM/SIG)

8. Acceptance Criteria (5 tests per language)

ID Fixture Expected
H01 Kyber768 + X25519 in hybrid KDF HYBRID
H02 ML-KEM-768 + P-256 combined HYBRID
H03 Kyber768 only (PQC KEM) PQC_PURE
H04 X25519 only (classical KEM) CLASSICAL_ONLY
H05 Kyber768 + RSA signature (no classical KEM) PQC_PURE
H06 Kyber768 + X25519 separate, no combination INDETERMINATE
H07 Empty file INVALID

Total: 7 tests × 5 languages = 35 new tests (not 25 as originally estimated).

9. Implementation Notes

· T3 consumes L1 analyzer output (analyze() result) — does NOT re-parse files.
· R3 detection is heuristic-based: relies on naming conventions (hybrid),
  shared function calls, or explicit library APIs. Not exhaustive.
· INDETERMINATE is a conservative verdict — preferred over false HYBRID.
· Logging: each verdict must include evidence dict with line numbers.

10. Changes from v1.0

· Added INDETERMINATE class.
· Added R3 requirement (functional combination).
· Clarified that RSA/Ed25519 are SIG, not KEM.
· Standardized ML-KEM/ML-DSA naming.
· Expanded acceptance tests from 5 to 7 per language.
