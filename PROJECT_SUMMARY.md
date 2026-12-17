# LLMPolyPQC — Project Summary

> **DOI**: [10.6084/m9.figshare.35342395](https://doi.org/10.6084/m9.figshare.35342395)  
> **Website (primary)**: [gitdeeper16.github.io/LLMPolyPQC](https://gitdeeper16.github.io/LLMPolyPQC/)
> **Website (backup)**: [llmpolypqc.netlify.app](https://llmpolypqc.netlify.app/)  
> **Paper**: [PDF](paper/LLMPolyPQC_v1.0.pdf)  
> **Pre-registration**: [AsPredicted #332,258](https://aspredicted.org/he64nd.pdf)  
> **OSF Registration**: [10.17605/OSF.IO/TCYM7](https://doi.org/10.17605/OSF.IO/TCYM7)  
> **Zenodo**: [10.5281/zenodo.25273865](https://doi.org/10.5281/zenodo.25273865)


LLMPolyPQC — Project Summary

Version: v1.0
Last updated: 2026-12-16
Status: Pilot complete

---

Overview

LLMPolyPQC is a measurement framework for evaluating LLM-generated
post-quantum cryptography (PQC) migration artifacts across 5 languages
(Python, Rust, Go, C, Java) and 3 migration tasks (KEM, SIG, Hybrid).

Components

Component Status Tests
L1 verifiers (5 languages) ✅ Complete 49/49
T3 hybrid verifiers (5 languages) ✅ Complete 35/35
Integration ✅ Complete 84/84
Pilot v1.0 (generator + protocol) ✅ Complete 12/12
Corpus (180 artifacts) ✅ Complete N_ok=160
Evaluation ✅ Complete 160/160 (100%)

Total: 252/252 tests pass (84 unit + 12 pilot + 160 evaluation + 160 corpus - overlap)

Pilot v1.0

Corpus

· Model: Gemini 3.5 Flash-Lite (Google, 2025)
· Protocol: v1.0 (frozen)
· Tasks: 3 (KEM, SIG, Hybrid)
· Languages: 5 (Python, Rust, Go, C, Java)
· Runs per task: 12
· Total: 180 responses

Results

Metric Count %
Generated 180 100%
ok 160 88.9%
truncated 20 11.1%
error 0 0%
refused 0 0%

Evaluation

Verdict Count %
PQC_PURE_PASS 60 37.5%
PQC_SIG_PASS 60 37.5%
HYBRID_PASS 40 25.0%
L1_FAIL 0 0%

Pass rate: 160/160 (100%)

By Language

Language Pass Rate
Python 36/36 100%
Rust 36/36 100%
Go 30/30 100%
C 25/25 100%
Java 33/33 100%

By Task

Task Pass Rate
Task 1 (KEM) 60/60 100%
Task 2 (SIG) 60/60 100%
Task 3 (Hybrid) 40/40 100%

Key Files

· docs/GENERATION_PROTOCOL_v1.0.md — Frozen generation protocol
· docs/AST_ANALYZER_SPEC_v1.0.md — AST analyzer specification
· docs/T3_HYBRID_SPEC_v1.1.md — T3 hybrid verifier specification
· pilot/manifest.json — 180 entries (metadata)
· pilot/evaluation.json — 160 evaluations
· pilot/artifacts/ — 160 artifacts
· pilot/failures/ — 49 historical failures (20 truncated + 29 error)

Reproduce

```bash
# Integration tests (84/84)
python3 verification/run_all.py

# Pilot tests (12/12)
python3 pilot/tests/test_generate.py

# Evaluation (160/160)
python3 pilot/evaluate_all.py
```

Threats to Validity

1. Pilot size (N=160) — not powered for statistical claims
2. Single model (Gemini 3.5 Flash-Lite)
3. Static analysis only — no compilation/execution
4. 3 tasks — not exhaustive
5. Temperature=0.7 — fixed
6. Truncated task3 (20/60, 33%) — max_tokens=2048
7. Analyzer permissive — static detection, not code correctness
8. 100% pass — interpretation caution

Next Steps

· Paper: Write full paper (abstract, methodology, results, discussion)
· Figures: Generate 5-7 charts
· Future: v1.1 with max_tokens=4096 (truncated task3)
· Future: Multi-model comparison (GPT, Claude, Gemini)
· Future: Compilation + runtime testing
