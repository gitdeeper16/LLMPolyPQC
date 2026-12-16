# Abstract

**Title**: LLMPolyPQC: A Measurement Framework for Evaluating LLM-Generated
Post-Quantum Cryptography Migration Artifacts

## Draft

The migration from classical to post-quantum cryptography (PQC) is a major
software engineering challenge. Large language models (LLMs) are increasingly
used to assist migration, but their ability to produce correct PQC code
remains understudied. We present LLMPolyPQC, a measurement framework that
evaluates LLM-generated PQC migration artifacts across 5 languages
(Python, Rust, Go, C, Java) and 3 migration tasks (KEM, SIG, Hybrid).

The framework combines:
1. **L1** — detection-based verifier (across 5 languages, 49 tests)
2. **T3** — hybrid KEM classifier (5 verdict classes, 35 tests)
3. **derive_final** — final verdict from L1 + T3

We evaluate 180 LLM-generated artifacts (Gemini 3.5 Flash-Lite) using a
frozen generation protocol (v1.0) with hashed prompts and artifacts.
Of 180 responses, 160 (88.9%) were valid. On the valid corpus, 160/160
(100%) artifacts passed static PQC detection: 60 PQC_PURE_PASS, 60
PQC_SIG_PASS, 40 HYBRID_PASS. All 5 languages achieved 100% pass.

We discuss methodological considerations: (1) static detection does not
guarantee code correctness; (2) 100% pass rate may indicate tasks are
easy or analyzer is permissive; (3) 20/180 (11.1%) truncated artifacts
(task3/hybrid) suggest max_tokens tuning.

The framework is released with reproducible pipeline, hashed corpus,
and 84 unit tests. Future work includes compilation/execution testing,
multi-model comparison, and expanded tasks.

**Keywords**: Post-quantum cryptography, LLM, migration, static analysis,
measurement framework

## Notes

- Length: ~200 words (draft)
- Target: arXiv abstract (~250 words max)
- To add: author list, affiliations, contact
