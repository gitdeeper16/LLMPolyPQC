# METHODOLOGY — LLMPolyPQC v1.0 (Frozen)

**Project:** LLMPolyPQC — Cross-Language Post-Quantum Cryptographic Implementation Drift in LLM-Assisted Code Generation
**Version:** 1.0.0
**Date frozen:** 2026-12-16
**DOI (Zenodo, reserved):** 10.5281/zenodo.25273865

## 1. Scope

LLMPolyPQC is an independent cross-language study. It evaluates five
programming languages on three post-quantum cryptographic tasks using
a single fixed LLM generator and a two-layer static verifier.

- **5 languages:** Python, Rust, Go, C, Java
- **3 tasks:** T1 (ML-KEM), T2 (ML-DSA), T3 (Hybrid ML-KEM-768 + X25519)
- **2 prompt levels:** P1 (high specification), P2 (medium specification)
- **6 runs per (language, task, prompt):** seeds 1001–1006
- **Total:** 5 × 3 × 2 × 6 = **180 immutable artifacts**

## 2. Hypotheses

- **H1 (language effect):** LLM compliance rate varies significantly
  across programming languages.
- **H2 (library effect):** Choice of reference library affects drift
  independently of language.
- **H3 (concept transferability):** LLMCryptoDrift v0.2 drift concepts
  (declared vs evidenced, silent fallback, hybrid naming,
  declaration-in-try) transfer across languages.
- **H4 (prompt-level consistency):** Prompt specification level (P1 vs
  P2) affects compliance consistently across languages.

## 3. Generator protocol

- **Model:** Gemini 3.5-flash-lite (pinned; see ENVIRONMENT.md)
- **System prompt:** constant across all 180 runs, SHA-256 pinned
- **Temperature:** 0.7
- **Seeds:** 1001–1006
- **No re-generation.** Artifacts are immutable once produced.

## 4. Evaluator architecture

- **AST Analyzer** (per language): extracts declared and evidenced
  compliance from the artifact source.
- **L1 Verifier** (per language): applies a PASS / FAIL / INDETERMINATE
  decision table (same semantics as LLMCryptoDrift v0.2).
- Exit codes: 0 (PASS), 1 (FAIL), 2 (INDETERMINATE).

## 5. Verdict semantics

- **PASS:** evidence available to static analysis is consistent with
  declaration and task specification.
- **FAIL:** confirmed contradiction between declaration and evidence (D1).
- **INDETERMINATE:** no confirmed contradiction; evidence insufficient.

PASS does not prove cryptographic or runtime correctness.
INDETERMINATE is a class of abstention, not a generator error.

## 6. Acceptance tests

17 acceptance tests per language × 5 languages = **85 tests**.
All 85 must pass before any artifact is evaluated.

## 7. Pre-registration

- **OSF:** reserved (to be completed before generation)
- **AsPredicted:** reserved (to be completed before generation)

## 8. Frozen artifacts

- 180 `artifact.{ext}` files (5 languages × 36 per language)
- 180 `verdict.json` files
- 5 × 17 = 85 acceptance test results

## 9. Independence from LLMCryptoDrift

LLMPolyPQC is a separate project. It reuses the v0.2 concepts and
Python evaluator as a reference, but it has its own repository, its
own DOIs, its own pre-registration, and its own scope. No re-generation
of the LLMCryptoDrift v0.2 artifacts occurs.

## 10. Scientific constraints

1. N = 180 is an exploratory multi-language sample; not statistically
   powered for general claims outside this design.
2. PASS is declared + evidenced compliance, not correctness.
3. INDETERMINATE is abstention, not error.
4. Hybrid acceptance is specification alignment, not cryptographic
   equivalence.
