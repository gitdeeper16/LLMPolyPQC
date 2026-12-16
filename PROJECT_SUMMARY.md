# LLMPolyPQC — Project Summary (v1.0.0)

Title: LLMPolyPQC: Cross-Language Post-Quantum Cryptographic Implementation Drift in LLM-Assisted Code Generation
Author: Samir Baladi — Ronin Institute / Rite of Renaissance
DOI (Zenodo, reserved): 10.5281/zenodo.25273865
Version: 1.0.0
Date: 2026-12-16
License: CC BY 4.0 (documentation) + MIT (code)

1. Project Overview

LLMPolyPQC is an independent cross-language empirical framework for auditing post-quantum cryptographic (PQC) implementation drift in LLM-assisted code generation across Python, Rust, Go, C, and Java.

2. Motivation

LLM-generated PQC code may declare an algorithm and parameter set and use a different mechanism, fall back silently, or name an API close to but not identical with a reference library's real name. LLMCryptoDrift v0.2 measured this in Python. Whether the drift patterns and detection transfer across programming languages is open.

3. Design

· 5 languages (Python, Rust, Go, C, Java)
· 3 tasks (T1 ML-KEM, T2 ML-DSA, T3 Hybrid ML-KEM-768 + X25519)
· 2 prompt levels (P1 high, P2 medium)
· 6 runs per cell (seeds 1001–1006)
· Total: 180 immutable artifacts

4. Hypotheses

· H1: Language effect
· H2: Library effect
· H3: Concept transferability
· H4: Prompt-level consistency

5. Verdict semantics

· PASS: evidence consistent with declaration and task specification
· FAIL: confirmed contradiction (D1)
· INDETERMINATE: no contradiction; evidence insufficient

6. Acceptance tests

17 per language × 5 = 85 tests. All must pass before evaluation.

7. Current status

Design frozen. Artifact generation and evaluation not started.

8. Planned deliverables

· 180 artifacts (5 × 36)
· 180 verdicts (verdict.json per artifact)
· 5 AST analyzers + 5 L1 verifiers
· 85 acceptance test results
· 7–10 figures
· Manuscript (paper/llmpolypqc_v1.0.md + .pdf)
· PyPI package (llmpolypqc==1.0.0)

9. Independence from LLMCryptoDrift v0.2

Separate repository, separate DOIs, separate pre-registration. No LLMCryptoDrift v0.2 artifacts are re-generated.

10. Reproducibility

· tasks/ — task specifications and prompts
· languages/<lang>/ — AST analyzer and verifier per language
· verification/<lang>/ — acceptance tests
· pilot/run_pilot_ml.py — multi-language generation driver
· results/<lang>/ — 36 artifacts per language (to be produced)

11. Experimental environment

See ENVIRONMENT.md. Model: gemini-3.5-flash-lite (pinned). Temperature 0.7. Seeds 1001–1006.

12. Timeline

· 2026-12-16: methodology frozen
· Generation, evaluation, paper: to be completed

13. Scientific constraints

1. N = 180 is an exploratory sample, not statistically powered.
2. PASS is declared + evidenced compliance, not correctness.
3. INDETERMINATE is abstention, not error.
4. Hybrid acceptance is specification alignment, not cryptographic equivalence.

14. References

· NIST FIPS 203 (ML-KEM)
· NIST FIPS 204 (ML-DSA)
· liboqs (Open Quantum Safe)
· pyca/cryptography
· google-genai SDK

15. Status

Component Status
Methodology FROZEN
Decisions FROZEN
Environment PINNED (initial)
Tasks FROZEN
Languages (evaluators) IN DESIGN
Acceptance tests IN DESIGN
Artifacts (180) NOT YET PRODUCED
Verdicts (180) NOT YET PRODUCED
Figures NOT YET PRODUCED
Paper NOT YET WRITTEN
PyPI package NOT YET PUBLISHED
Zenodo DOI RESERVED

