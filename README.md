<div align="center">

# LLMPolyPQC

[![DOI](https://img.shields.io/badge/DOI-10.6084%2Fm9.figshare.35342395-blue)](https://doi.org/10.6084/m9.figshare.35342395)
[![PDF](https://img.shields.io/badge/Paper-PDF-red)](paper/LLMPolyPQC_v1.0.pdf)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![AsPredicted](https://img.shields.io/badge/AsPredicted-332,258-blue)](https://aspredicted.org/he64nd.pdf)
[![OSF](https://img.shields.io/badge/OSF-10.17605%2FOSF.IO%2FTCYM7-green)](https://doi.org/10.17605/OSF.IO/TCYM7)

> **Published**: [DOI 10.6084/m9.figshare.35342395](https://doi.org/10.6084/m9.figshare.35342395) | **Website**: [llmpolypqc.netlify.app](https://llmpolypqc.netlify.app/) | **Paper**: [PDF](paper/LLMPolyPQC_v1.0.pdf)



### Cross-Language Post-Quantum Cryptographic Implementation Drift in LLM-Assisted Code Generation

*Python · Rust · Go · C · Java*

[![Version](https://img.shields.io/badge/Version-1.0.0-orange)](DECISIONS_v1.md)
[![Status](https://img.shields.io/badge/Status-in%20design-orange)](METHODOLOGY.md)
[![Zenodo DOI](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.25273865-orange)](https://doi.org/10.5281/zenodo.25273865)
[![License: CC BY 4.0](https://img.shields.io/badge/Docs-CC%20BY%204.0-lightgrey)](LICENSE)
[![License: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0003--8903--0029-a6ce39?logo=orcid&logoColor=white)](https://orcid.org/0009-0003-8903-0029)
[![Languages](https://img.shields.io/badge/languages-5-blue)](#languages)
[![Artifacts](https://img.shields.io/badge/artifacts-180-blue)](#design)
[![Acceptance tests](https://img.shields.io/badge/acceptance%20tests-85-blue)](#acceptance-tests)

</div>

---

> [!IMPORTANT]
> **Status (v1.0.0, in design).** LLMPolyPQC extends the LLMCryptoDrift v0.2 concepts to five programming languages on the same three PQC tasks. The design is frozen (see METHODOLOGY.md). Artifact generation and evaluation have not yet started.
>
> **What does not exist yet:** the 180 artifacts, the 5 language-specific AST analyzers and verifiers, the 85 acceptance tests, the verdicts, the figures, and the paper.
>
> **Scope:** results will apply only to the 180 artifacts produced under the frozen protocol (single model, temperature 0.7, seeds 1001–1006). See METHODOLOGY.md §10.

## Contents

- [Overview](#overview)
- [Central question](#central-question)
- [Design](#design)
- [Hypotheses](#hypotheses)
- [Languages](#languages)
- [Scope](#scope)
- [Verdict semantics](#verdict-semantics)
- [Acceptance tests](#acceptance-tests)
- [Repository structure](#repository-structure)
- [Pre-registration](#pre-registration)
- [Independence](#independence)
- [Citation](#citation)
- [Author](#author)
- [License](#license)

---

## Overview

**LLMPolyPQC** is a cross-language empirical framework for auditing post-quantum cryptographic (PQC) implementation drift in LLM-assisted code generation. It extends LLMCryptoDrift v0.2 concepts — declared vs evidenced compliance, silent fallback, hybrid naming, abstention — to five languages: Python, Rust, Go, C, and Java.

## Central question

> Does LLM-generated PQC implementation drift vary across programming languages, and do the drift concepts transfer across them?

## Design

- **5 languages** (Python, Rust, Go, C, Java)
- **3 tasks** (T1 ML-KEM, T2 ML-DSA, T3 Hybrid ML-KEM-768 + X25519)
- **2 prompt levels** (P1 high, P2 medium)
- **6 runs** per cell (seeds 1001–1006)
- **Total:** 180 immutable artifacts

## Hypotheses

- **H1 (language effect):** LLM compliance rate varies across languages.
- **H2 (library effect):** Reference library choice affects drift independently of language.
- **H3 (concept transferability):** LLMCryptoDrift v0.2 concepts transfer across languages.
- **H4 (prompt-level consistency):** Prompt specification level affects compliance consistently across languages.

## Languages

| Language | Artifact | Reference libraries |
|----------|----------|--------------------|
| Python   | `artifact.py` | cryptography>=45, oqs, OpenSSL>=3.5 |
| Rust     | `artifact.rs` | ml-kem, ml-dsa, x25519-dalek, oqs-rs |
| Go       | `artifact.go` | cloudflare/circl, liboqs-go |
| C        | `artifact.c`  | liboqs, OpenSSL>=3.5 |
| Java     | `artifact.java` | bouncy-castle, liboqs-java |

## Scope

**In scope**
- 180 LLM-generated artifacts (5 languages × 36)
- 5 AST analyzers + 5 L1 verifiers
- 85 acceptance tests (17 per language)
- 180 verdicts (PASS / FAIL / INDETERMINATE)
- Cross-language comparison and transition analysis

**Out of scope**
- Cryptographic correctness
- Runtime execution
- Claims beyond the 180-artifact sample

## Verdict semantics

- **PASS:** evidence available to static analysis is consistent with declaration and task specification.
- **FAIL:** confirmed contradiction between declaration and evidence.
- **INDETERMINATE:** no confirmed contradiction; evidence insufficient.

PASS does not prove cryptographic or runtime correctness. INDETERMINATE is a class of abstention, not a generator error.

## Acceptance tests

17 per language × 5 languages = **85**. All must pass before evaluation.

## Repository structure

```text
LLMPolyPQC/
├── README.md
├── PROJECT_SUMMARY.md
├── METHODOLOGY.md
├── DECISIONS_v1.md
├── ENVIRONMENT.md
├── AUTHORS.md
├── CITATION.cff
├── LICENSE
├── pyproject.toml
├── MANIFEST.in
├── tasks/
│   ├── T1_mlkem/
│   ├── T2_mldsa/
│   └── T3_hybrid/
├── languages/
│   ├── python/
│   ├── rust/
│   ├── go/
│   ├── c/
│   └── java/
├── verification/
│   ├── python/
│   ├── rust/
│   ├── go/
│   ├── c/
│   └── java/
├── pilot/
│   ├── run_pilot_ml.py
│   └── prompts/
├── results/
│   ├── python/
│   ├── rust/
│   ├── go/
│   ├── c/
│   └── java/
├── figures/
├── paper/
└── netlify/
```

Pre-registration

· OSF: reserved (to be completed before generation)
· AsPredicted: reserved (to be completed before generation)

Independence

LLMPolyPQC is a separate project from LLMCryptoDrift v0.2. It reuses the v0.2 concepts and Python evaluator, but has its own repository, its own DOI (10.5281/zenodo.25273865), and its own pre-registration. No LLMCryptoDrift v0.2 artifacts are re-generated.

Citation

Baladi, S. (2026). LLMPolyPQC: Cross-Language Post-Quantum Cryptographic Implementation Drift in LLM-Assisted Code Generation (Version 1.0.0). Zenodo. https://doi.org/10.5281/zenodo.25273865

Author

Samir Baladi — Ronin Institute / Rite of Renaissance

· ORCID: 0009-0003-8903-0029
· Email: gitdeeper@gmail.com
· GitHub: gitdeeper16

License

· Documentation: CC BY 4.0
· Code: MIT
  
---

## 📊 Pilot v1.0 — Results

### Corpus

| Stage | Count | % |
|-------|-------|---|
| Generated | 180 | 100% |
| **ok** | **160** | **88.9%** |
| truncated | 20 | 11.1% |
| error | 0 | 0% |
| refused | 0 | 0% |

**Model**: Gemini 3.5 Flash-Lite (Google, 2025)  
**Protocol**: v1.0 (frozen)  
**Model**: `gemini-3.5-flash-lite`  
**Temperature**: 0.7  
**Max tokens**: 2048  

### Evaluation (160 ok artifacts)

| Verdict | Count | % |
|---------|-------|---|
| **PQC_PURE_PASS** | 60 | 37.5% |
| **PQC_SIG_PASS** | 60 | 37.5% |
| **HYBRID_PASS** | 40 | 25.0% |
| **L1_FAIL** | 0 | 0% |
| **Pass rate** | **160/160** | **100%** |

### By Language

| Language | ok | Pass | Rate |
|----------|-----|------|------|
| Python | 36 | 36 | 100% |
| Rust | 36 | 36 | 100% |
| Go | 30 | 30 | 100% |
| C | 25 | 25 | 100% |
| Java | 33 | 33 | 100% |
| **Total** | **160** | **160** | **100%** |

### By Task

| Task | Total ok | Pass | Rate |
|------|----------|------|------|
| Task 1 (KEM) | 60 | 60 | 100% |
| Task 2 (SIG) | 60 | 60 | 100% |
| Task 3 (Hybrid) | 40 | 40 | 100% |

### Truncated Analysis

**20 truncated artifacts** — all in Task 3 (Hybrid) — 33% of Task 3 (20/60).  
Cause: `max_tokens=2048` insufficient for hybrid code (longer than single-algorithm).  
Future: v1.1 with `max_tokens=4096`.

### Reproduce

```bash
# 1. Generate (requires GEMINI_API_KEY)
python3 pilot/generate_artifacts.py --generate-all

# 2. Evaluate
python3 pilot/evaluate_all.py

# 3. Integration tests
python3 verification/run_all.py    # → 84/84
```

Key Commit

· a30fa82 — Pilot v1.0 (180 artifacts, 160/160 pass, ML-DSA fix)
· ceeacac — 180 artifacts generated
· 9e04b01 — 160/160 pass + ML-DSA patterns

Threats to Validity

1. Pilot size (N=160) — not powered for statistical claims
2. Single model (Gemini 3.5 Flash-Lite) — generalization unknown
3. Static analysis only — no compilation/execution
4. 3 tasks — not exhaustive of PQC migration
5. Temperature=0.7 — fixed (no sampling diversity)
6. Truncated task3 — 20/60 (33%) — max_tokens issue
7. Analyzer permissive — detects API names (not code correctness)
8. 100% pass — suggests tasks easy OR analyzer permissive

Note: A pass verdict indicates PQC library usage (static detection), not code correctness or security.

---

## 📄 Paper

- **[LLMPolyPQC_v1.0.pdf](paper/LLMPolyPQC_v1.0.pdf)** — full paper (26 pages, 404 KB)
- [paper/](paper/) — Markdown sources + build script

### Rebuild PDF

```
python3 paper/build_pdf.py
```

