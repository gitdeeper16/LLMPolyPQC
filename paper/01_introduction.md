# 1. Introduction

## 1.1 Motivation

Post-quantum cryptography (PQC) migration is a pressing challenge for
software security. NIST standardized ML-KEM (FIPS 203) and ML-DSA
(FIPS 204) in August 2024. Organizations worldwide must migrate from
classical algorithms (RSA, ECC) to quantum-resistant alternatives.

This migration is **non-trivial**:
- New APIs and libraries (kyber-py, pqcrypto, liboqs, BouncyCastle)
- Different parameter sets (ML-KEM-512/768/1024, ML-DSA-44/65/87)
- Hybrid constructions (PQC + classical for defense in depth)
- 5+ languages, each with distinct PQC ecosystems

**LLMs** (GPT-4, Claude, Gemini, ...) are increasingly used to assist
migration. Yet their reliability for PQC code generation is **unknown**.

## 1.2 Research Questions

**RQ1**: Do LLMs produce PQC code that uses correct algorithms and APIs?

**RQ2**: Do LLMs handle hybrid PQC constructions correctly?

**RQ3**: Are results consistent across programming languages?

**RQ4**: What failure modes occur?

## 1.3 Contributions

1. **LLMPolyPQC framework** — measurement infrastructure for LLM-generated
   PQC migration artifacts:
   - L1 verifier (5 languages, 49 tests)
   - T3 hybrid classifier (5 languages, 35 tests)
   - `derive_final` — final verdict
   - Frozen generation protocol

2. **Pilot v1.0 corpus** — 180 artifacts (Gemini 3.5 Flash-Lite):
   - 160 ok (88.9%)
   - 20 truncated (11.1%, all task3)
   - Reproducible via hashed prompts + artifacts

3. **Empirical results**:
   - 160/160 (100%) pass on static detection
   - 5/5 languages 100%
   - 3/3 tasks 100%
   - 0 L1_FAIL after analyzer fixes

4. **Methodological discussion**:
   - Static detection ≠ code correctness
   - 100% pass rate interpretation
   - Threats to validity

## 1.4 Paper Structure

- §2: Related work
- §3: Methodology (L1, T3, derive_final, corpus design)
- §4: Results (160/160 pass)
- §5: Discussion (implications, limitations)
- §6: Threats to validity
- §7: Conclusion
- §8: Future work

## 1.5 Key Claims

**What we claim**:
- LLMs (Gemini 3.5 Flash-Lite) reliably use PQC APIs across 5 languages
- L1/T3 framework detects PQC usage accurately (84/84 tests)
- Pipeline is reproducible (frozen protocol, hashed artifacts)

**What we do NOT claim**:
- Code correctness (no compilation/execution)
- Security of generated artifacts
- Generalization to all LLMs or all tasks
- 100% pass rate as "LLMs solve PQC migration"

## Notes

- Length target: ~1500-2000 words
- Citations: NIST FIPS 203/204, PQC literature, LLM code generation
- Figures: see paper/figures/ (to be created)
