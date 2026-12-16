<div align="center">

# LLMPolyPQC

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
  