<div align="center">

# LLMPolyPQC

### A Measurement Framework for Evaluating LLM-Generated Post-Quantum Cryptography Migration Artifacts

*Measuring what LLMs generate for PQC migration across 5 languages and 3 tasks — with frozen protocols, hash-verified artifacts, and static analysis.*

[![Version](https://img.shields.io/badge/Version-1.0%20Pilot-orange)](CHANGELOG.md)
[![Status](https://img.shields.io/badge/Status-pilot%20v1.0%20complete-brightgreen)](PROJECT_SUMMARY.md)
[![Figshare DOI](https://img.shields.io/badge/Figshare-10.6084%2Fm9.figshare.35342395-blue)](https://doi.org/10.6084/m9.figshare.35342395)
[![Zenodo DOI](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.25273865-orange)](https://doi.org/10.5281/zenodo.25273865)
[![AsPredicted](https://img.shields.io/badge/AsPredicted-%23332%2C258-blueviolet)](https://aspredicted.org/he64nd.pdf)
[![OSF](https://img.shields.io/badge/OSF-10.17605%2FOSF.IO%2FTCYM7-teal)](https://doi.org/10.17605/OSF.IO/TCYM7)
[![License: CC BY 4.0](https://img.shields.io/badge/Docs-CC%20BY%204.0-lightgrey)](https://creativecommons.org/licenses/by/4.0/)
[![License: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0003--8903--0029-a6ce39?logo=orcid&logoColor=white)](https://orcid.org/0009-0003-8903-0029)
[![Figures](https://img.shields.io/badge/figures-7-blue)](#figures)
[![Acceptance tests](https://img.shields.io/badge/acceptance%20tests-84%2F84-brightgreen)](#acceptance-tests)
[![Artifacts](https://img.shields.io/badge/artifacts-180-blue)](#artifacts)
[![PDF](https://img.shields.io/badge/paper-26%20pages%20%2F%20404%20KB-red)](paper/LLMPolyPQC_v1.0.pdf)
[![PyPI](https://img.shields.io/badge/PyPI-llmpolypqc-blue?logo=pypi&logoColor=white)](https://pypi.org/project/llmpolypqc/)

</div>

---

> [!IMPORTANT]
> **Status (v1.0, pilot complete).** Pilot v1.0 is complete: 180 LLM-generated PQC migration artifacts across 5 languages (Python, Rust, Go, C, Java) and 3 tasks (KEM, SIG, Hybrid). Of 180 responses, 160 are valid (88.9%); 160/160 (100%) pass static detection. The 20 truncated artifacts (all task3/hybrid) are preserved in `pilot/failures/`.
>
> **What does not exist yet:** compilation/runtime testing, cryptographic correctness verification, multi-model comparison, and v1.1 analyses (larger max_tokens). These are open research opportunities, not commitments.
>
> **Scope:** all conclusions apply to the 180 artifacts produced under the frozen protocol v1.0 (Gemini 3.5 Flash-Lite, temperature 0.7, max_tokens 2048, 5 languages × 3 tasks × 12 runs) and do not generalise beyond them. See `PROJECT_SUMMARY.md` §"Threats to Validity".

## Contents

- [Overview](#overview)
- [Central question](#central-question)
- [Version history](#version-history)
- [Task design](#task-design)
- [Evidentiary discipline](#evidentiary-discipline)
- [Scope](#scope)
- [What is measured vs. what is claimed](#what-is-measured-vs-what-is-claimed)
- [Key findings](#key-findings)
- [Results](#results)
- [Figures](#figures)
- [Acceptance tests](#acceptance-tests)
- [Artifacts](#artifacts)
- [Methodological choices](#methodological-choices)
- [Open questions](#open-questions)
- [Manuscript](#manuscript)
- [Repository structure](#repository-structure)
- [Repositories](#repositories)
- [What this project does not claim](#what-this-project-does-not-claim)
- [Limitations](#limitations)
- [Citation](#citation)
- [Author](#author)
- [License](#license)

---

## Overview

**LLMPolyPQC** measures **LLM-generated PQC migration quality** across 5 languages (Python, Rust, Go, C, Java) and 3 tasks (KEM, SIG, Hybrid). It combines:

- **L1** — detection-based verifier (regex/AST analysis of PQC API calls)
- **T3** — hybrid KEM classifier (5 verdict classes)
- **derive_final** — final verdict from L1 + T3

It answers one precise question:

> When LLMs are asked to migrate classical cryptographic code to post-quantum alternatives, do they produce correct PQC usage — consistently across languages and tasks?

The framework separates three verdict classes:

- **PASS:** PQC library usage detected, consistent with task specification.
- **FAIL:** no PQC detected, or confirmed contradiction.
- **INDETERMINATE:** evidence insufficient for classification.

It uses a **two-layer verifier** — an AST Analyzer (L1) and a Hybrid Classifier (T3) — applied to **180 artifacts** across 5 languages × 3 tasks × 12 runs. A frozen generation protocol and 84 acceptance tests pin the verifier's behavior.

## Central question

> When LLMs are asked to migrate classical cryptographic code to post-quantum alternatives, do they produce correct PQC usage — consistently across languages and tasks?

**Core contribution:** *A 5-language measurement framework for LLM-generated PQC migration, with frozen protocols, hash-verified artifacts, and dual-verdict classification (L1 + T3).*

- A naive check asks: *does the code contain a PQC library name?*
- **LLMPolyPQC** asks: *does the code use PQC correctly per task — and consistently across languages and tasks?*

## Version history

| Version | Adds | Status | DOI |
|---|---|---|---|
| **v1.0** | L1 (5 languages, 49 tests), T3 (5 languages, 35 tests), Integration (84/84), Pilot v1.0 (180 artifacts, 160 ok), 160/160 (100%) pass, 7 figures, 26-page PDF | **Current** | [10.6084/m9.figshare.35342395](https://doi.org/10.6084/m9.figshare.35342395) |
| **v0.1** | L1 v0.1 (Python only), 17 acceptance tests | Preserved | — |
| **v1.1** | Planned: max_tokens=4096 (recover 20 truncated task3), multi-model comparison, compilation/runtime testing | Deferred | — |

## Task design

The pilot uses a **5 × 3 × 12 factorial design**:

| Factor | Levels |
|---|---|
| **Language** | Python, Rust, Go, C, Java |
| **Task** | T1 = KEM migration (ML-KEM), T2 = SIG migration (ML-DSA), T3 = Hybrid (ML-KEM + X25519) |
| **Run** | 01 through 12 |

Total: **5 × 3 × 12 = 180 artifacts** (one artifact per cell).

## Evidentiary discipline

**Verdict classes (per artifact):**

| Class | Meaning | Exit code |
|---|---|---|
| **PASS** | PQC library usage detected, consistent with task | 0 |
| **FAIL** | No PQC detected, or confirmed contradiction | 1 |
| **INDETERMINATE** | Evidence insufficient | 2 |

**Truncation (preserved in `pilot/failures/`):**

| Status | Count | % | Task |
|---|---|---|---|
| ok | 160 | 88.9% | all |
| truncated | 20 | 11.1% | all task3 |
| error | 0 | 0% | — |
| refused | 0 | 0% | — |

**Rules:**

- A PASS is detection + classification, not compilation or runtime correctness.
- An INDETERMINATE is a class of abstention, not a model error.
- A FAIL is a confirmed absence or contradiction.

## Scope

**In scope**

- 180 LLM-generated PQC migration artifacts (5 languages × 3 tasks × 12 runs).
- Two-layer verifier (L1 + T3), 84 acceptance tests, 160 evaluations.
- Two-dimension verdict (L1 + T3 → final).
- Frozen generation protocol v1.0 (`docs/GENERATION_PROTOCOL_v1.0.md`).
- 7 data figures, 26-page PDF manuscript.
- Reproducible pipeline (`python3 verification/run_all.py` → 84/84).

**Out of scope**

- Runtime execution and cryptographic correctness.
- Any claim about LLM quality in general.
- Generalisation beyond the 180 artifacts.
- v1.1 analyses (deferred).

**Deferred to future work**

- v1.1: max_tokens=4096 (recover 20 truncated task3).
- Multi-model comparison (GPT, Claude, Gemini).
- Compilation + runtime testing.
- Extended tasks (X25519→ML-KEM, RSA→SLH-DSA).
- Larger corpus (N=1000+).

## What is measured vs. what is claimed

**Documented in v1.0**

- 180 artifacts × 160 valid evaluations under frozen protocol v1.0.
- L1: 49/49 tests; T3: 35/35 tests; Integration: 84/84.
- Results: 60 PQC_PURE_PASS, 60 PQC_SIG_PASS, 40 HYBRID_PASS, 0 L1_FAIL.
- 5/5 languages 100%, 3/3 tasks 100%.
- 20 truncated task3 artifacts (max_tokens=2048).
- 7 data figures, 26-page PDF.

**Analytical (computed, not measured)**

- Pass rate per language (5), per task (3), per cell (15).
- L1 distribution, T3 distribution, final verdict distribution.
- Truncation rate per task.

**Not claimed**

- That PASS implies cryptographic correctness or runtime correctness.
- That INDETERMINATE is a Gemini error.
- That the 180 artifacts form a statistically powered sample.
- That the verifier is complete or free of false positives.
- That hybrid acceptance implies cryptographic equivalence.
- That the 100% pass rate generalises beyond these 3 tasks.
- That the sample size is sufficient for statistical inference.

## Key findings

| # | Observation | Evidence |
|---|---|---|
| O1 | 160/160 (100%) pass on static detection | all 160 ok artifacts |
| O2 | 5/5 languages 100% pass | Python, Rust, Go, C, Java |
| O3 | 3/3 tasks 100% pass | KEM, SIG, Hybrid |
| O4 | 20/60 task3 truncated (max_tokens=2048) | pilot/failures/ |
| O5 | 29 initial 429 errors recovered via --resume | pilot/failures/ |
| O6 | Java ML-DSA patterns added during pilot | git history |
| O7 | Regex range bug ([-_] → [_-]) fixed | git history |

## Results

| Verdict | Count | % |
|---|---|---|
| **PQC_PURE_PASS** | **60** | **37.5%** |
| **PQC_SIG_PASS** | **60** | **37.5%** |
| **HYBRID_PASS** | **40** | **25.0%** |
| **L1_FAIL** | **0** | **0%** |
| **Total** | **160** | **100%** |

**Pass rate: 160/160 (100%)**

![Final verdict distribution](figures/fig2_verdicts.png)

*Figure 2: Final verdict distribution (n = 160).*

## Figures

All figures are stored in `figures/`. The manuscript contains **7 data figures**, referenced via relative paths.

### Figure 1: Corpus generation pipeline

<p align="center">
  <img src="figures/fig1_pipeline.png" alt="Figure 1: Pipeline" width="900">
</p>

> **Figure 1.** Corpus generation pipeline (N = 180 → 160 ok, 20 truncated).

### Figure 2: Final verdict distribution

<p align="center">
  <img src="figures/fig2_verdicts.png" alt="Figure 2: Verdicts" width="900">
</p>

> **Figure 2.** Final verdict distribution (n = 160).

### Figure 3: Pass rate by language

<p align="center">
  <img src="figures/fig3_by_language.png" alt="Figure 3: Language" width="900">
</p>

> **Figure 3.** Pass rate by language — 5/5 languages 100%.

### Figure 4: Pass rate by task

<p align="center">
  <img src="figures/fig4_by_task.png" alt="Figure 4: Task" width="900">
</p>

> **Figure 4.** Pass rate by task — 3/3 tasks 100%.

### Figure 5: T3 verdict distribution

<p align="center">
  <img src="figures/fig5_t3.png" alt="Figure 5: T3" width="900">
</p>

> **Figure 5.** T3 verdict distribution (KEM-focused).

### Figure 6: Truncated by language

<p align="center">
  <img src="figures/fig6_truncated.png" alt="Figure 6: Truncated" width="900">
</p>

> **Figure 6.** Truncated artifacts by language (all task3/hybrid).

### Figure 7: Failure recovery

<p align="center">
  <img src="figures/fig7_recovery.png" alt="Figure 7: Recovery" width="900">
</p>

> **Figure 7.** Failure recovery via `--resume` (29 → 0 errors).

## Acceptance tests

**L1: 49/49** (Python 17, Rust 17, Go 5, C 5, Java 5)
**T3: 35/35** (7 per language)
**Integration: 84/84**
**Pilot: 12/12**

| Layer | Language | Tests | Status |
|---|---|---|---|
| L1 | Python | 17 | ✅ |
| L1 | Rust | 17 | ✅ |
| L1 | Go | 5 | ✅ |
| L1 | C | 5 | ✅ |
| L1 | Java | 5 | ✅ |
| T3 | Python | 7 | ✅ |
| T3 | Rust | 7 | ✅ |
| T3 | Go | 7 | ✅ |
| T3 | C | 7 | ✅ |
| T3 | Java | 7 | ✅ |
| **Total** | — | **84** | ✅ |

## Artifacts

**180 artifacts** under `pilot/artifacts/` (160 ok) and `pilot/failures/` (20 truncated + 49 historical).

Each run directory contains:

- `runNN.{py,rs,go,c,java}` — extracted code (ok only)
- `manifest.json` entry — metadata + SHA-256
- `evaluation.json` entry — L1 + T3 + final verdict

The 160 `ok` artifacts are the authoritative corpus. The 20 `truncated` artifacts are preserved separately.

## Methodological choices

**Model**

| Parameter | Value |
|---|---|
| Unit of analysis | One LLM-generated PQC migration artifact |
| Comparison type | Stratified (5 languages × 3 tasks) |
| Verdict classes | L1 (PASS/PARTIAL/FAIL/FAIL_WITH_REASON) + T3 (HYBRID/PQC_PURE/CLASSICAL_ONLY/INVALID/INDETERMINATE) |
| Evidence extraction | L1 (regex/AST), T3 (hybrid KEM classification) |
| Final verdict | `derive_final(L1, T3)` |
| Protocol | v1.0 (frozen, SHA-256 hashed) |
| Generator | Gemini 3.5 Flash-Lite, temperature 0.7, max_tokens 2048, top_p 1.0 |
| Immutability | 180 artifacts never re-generated |

**Evaluation protocol**

| Step | Method |
|---|---|
| Source selection | 180 artifacts from pilot v1.0 |
| Frozen methodology | `docs/GENERATION_PROTOCOL_v1.0.md` |
| Acceptance tests | 49 L1 + 35 T3 + 12 pilot = 96 |
| Comparative synthesis | Pass rate per language, per task |
| Hypotheses | H1–H3 stated, descriptive only |
| Reproducibility | 160 `evaluation.json`, 7 figures, 84 tests |

## Open questions

The following are **independent research opportunities**, not commitments.

| ID | Question | Status |
|---|---|---|
| **OQ-01** | v1.1: max_tokens=4096 to recover 20 truncated task3 | Open (v1.1) |
| **OQ-02** | Multi-model comparison (GPT, Claude, Gemini) | Open (future) |
| **OQ-03** | Compilation + runtime testing | Open (future) |
| **OQ-04** | Extended tasks (X25519→ML-KEM, RSA→SLH-DSA) | Open (future) |
| **OQ-05** | Larger corpus (N=1000+) | Open (future) |
| **OQ-06** | Hybrid KEM cryptographic equivalence | Open (future) |
| **OQ-07** | Generalisation beyond 3 tasks | Open (future) |
| **OQ-08** | Security analysis beyond static detection | Open (future) |
| **OQ-09** | Adversarial prompts | Open (future) |

## Manuscript

A complete manuscript is included in `paper/`:

| File | Description | Size |
|---|---|---|
| `paper/00_abstract.md` | Abstract | 2 KB |
| `paper/01_introduction.md` | Introduction | 4 KB |
| `paper/02_related_work.md` | Related Work | 4 KB |
| `paper/03_methodology.md` | Methodology | 8 KB |
| `paper/04_results.md` | Results | 6 KB |
| `paper/05_discussion.md` | Discussion | 5 KB |
| `paper/06_threats_to_validity.md` | Threats to Validity | 4 KB |
| `paper/07_conclusion.md` | Conclusion | 2 KB |
| `paper/08_future_work.md` | Future Work | 3 KB |
| `paper/LLMPolyPQC_v1.0.pdf` | Final PDF (26 pages, 7 figures) | 404 KB |
| `paper/LLMPolyPQC_v1.0.html` | HTML rendering | 32 KB |
| `paper/build_pdf.py` | PDF build script | 4 KB |

## Repository structure

```text
LLMPolyPQC/
├── README.md                              ← this file
├── PROJECT_SUMMARY.md                     ← consolidated summary (15 sections)
├── CHANGELOG.md                           ← version history
├── CITATION.cff                           ← CFF 1.2.0
├── OSF_REGISTRATION.md                    ← OSF registration text (v1.0)
├── LICENSE                                ← MIT
├── netlify/                               ← static site (index.html)
│
├── paper/
│   ├── 00_abstract.md ... 08_future_work.md
│   ├── LLMPolyPQC_v1.0.pdf                ← 26 pages, 7 figures, 404 KB
│   ├── LLMPolyPQC_v1.0.html               ← HTML rendering
│   ├── build_pdf.py                       ← PDF build script (WeasyPrint)
│   └── README.md
│
├── figures/
│   ├── fig1_pipeline.png
│   ├── fig2_verdicts.png
│   ├── fig3_by_language.png
│   ├── fig4_by_task.png
│   ├── fig5_t3.png
│   ├── fig6_truncated.png
│   ├── fig7_recovery.png
│   └── generate_all.py                    ← matplotlib script
│
├── docs/
│   ├── GENERATION_PROTOCOL_v1.0.md        ← frozen protocol
│   ├── AST_ANALYZER_SPEC_v1.0.md          ← L1 specification
│   ├── T3_HYBRID_SPEC_v1.1.md             ← T3 specification
│   ├── CROSS_LANGUAGE_DESIGN.md           ← cross-language mapping
│   └── PILOT_STATUS.md                    ← pilot status report
│
├── shared/
│   ├── t3_hybrid_core.py                  ← hybrid KEM classifier
│   └── derive.py                          ← derive_final(L1, T3)
│
├── languages/
│   ├── python/                            ← ast_analyzer_v3 + l1_verifier_v2
│   ├── rust/                              ← ast_analyzer + l1_verifier
│   ├── go/                                ← ast_analyzer + l1_verifier
│   ├── c/                                 ← ast_analyzer + l1_verifier
│   └── java/                              ← ast_analyzer + l1_verifier
│
├── verification/
│   ├── python/test_ast_analyzer_v2.py     ← 17 tests
│   ├── python/test_t3_hybrid.py           ← 7 tests
│   ├── rust/test_rust.py                  ← 17 tests
│   ├── rust/test_t3_hybrid.py             ← 7 tests
│   ├── go/test_go.py                      ← 5 tests
│   ├── go/test_t3_hybrid.py               ← 7 tests
│   ├── c/test_c.py                        ← 5 tests
│   ├── c/test_t3_hybrid.py                ← 7 tests
│   ├── java/test_java.py                  ← 5 tests
│   ├── java/test_t3_hybrid.py             ← 7 tests
│   └── run_all.py                         ← 84/84 integration
│
├── pilot/
│   ├── config.yaml                        ← generation config
│   ├── manifest.json                      ← 180 entries (metadata + hashes)
│   ├── evaluation.json                    ← 160 evaluations
│   ├── generate_artifacts.py              ← generator
│   ├── evaluate_all.py                    ← L1 + T3 + final
│   ├── l1_adapter_python.py               ← Python L1 adapter
│   ├── tasks/                             ← 15 prompt templates
│   ├── providers/                         ← base, openai, gemini, stub
│   ├── tests/test_generate.py             ← 12 tests
│   ├── artifacts/                         ← 160 ok artifacts
│   └── failures/                          ← 20 truncated + 29 error (historical)
│
└── tests/
    └── fixtures/                          ← 60+ synthetic samples
```

Repositories

Platform URL
GitHub https://github.com/gitdeeper16/LLMPolyPQC
GitLab https://gitlab.com/gitdeeper16/LLMPolyPQC
Gitea https://gitea.com/gitdeeper16/LLMPolyPQC
Codeberg https://codeberg.org/gitdeeper16/LLMPolyPQC
Bitbucket https://bitbucket.org/gitdeeper16/LLMPolyPQC
PyPI https://pypi.org/project/llmpolypqc/
Website https://llmpolypqc.netlify.app/

What this project does not claim

· ✖ That PASS implies cryptographic correctness or runtime correctness.
· ✖ That INDETERMINATE is an error by the LLM generator.
· ✖ That the 180 artifacts form a statistically powered sample.
· ✖ That the verifier is complete or free of false positives.
· ✖ That hybrid acceptance implies cryptographic equivalence.
· ✖ That the 100% pass rate generalises beyond 3 tasks.
· ✖ That the sample size is sufficient for statistical inference.
· ✖ That the 180 artifacts are re-generated under any v1.1 or later analysis.
· ✖ That the audit establishes absence of any undocumented behavior.

Limitations

# Limitation Description
L1 Scope boundary Analysis bounded by the 180 artifacts under frozen protocol v1.0
L2 Static analysis only No compilation or runtime testing
L3 Methodology limits Absence of documented evidence does not establish absence of the phenomenon
L4 Sample size N=160 — descriptive, not statistically powered
L5 Single model Gemini 3.5 Flash-Lite only
L6 Truncation 20/60 task3 truncated (max_tokens=2048)
L7 Task coverage 3 tasks (KEM, SIG, Hybrid) — not exhaustive
L8 Analyzer permissive Detects API names, not code correctness
L9 Model coverage Single generator model, single prompt family
L10 Scope boundary Results do not generalise beyond the 180 artifacts

Citation

If you use this project, please cite it as:

Baladi, S. (2026). LLMPolyPQC: A Measurement Framework for Evaluating LLM-Generated PQC Migration Artifacts (Version 1.0). Figshare. https://doi.org/10.6084/m9.figshare.35342395

<details>
<summary><b>BibTeX</b></summary>

```bibtex
@software{baladi2026llmpolypqc,
  author    = {Baladi, Samir},
  title     = {LLMPolyPQC: A Measurement Framework for Evaluating LLM-Generated PQC Migration Artifacts},
  year      = {2026},
  version   = {1.0},
  publisher = {Figshare},
  doi       = {10.6084/m9.figshare.35342395},
  url       = {https://doi.org/10.6084/m9.figshare.35342395},
  license   = {MIT}
}
```

</details>

<details>
<summary><b>OSF Pre-registration</b></summary>

Baladi, S. (2026). LLMPolyPQC: A Measurement Framework for LLM-Generated PQC Migration. OSF. https://doi.org/10.17605/OSF.IO/TCYM7

</details>

<details>
<summary><b>AsPredicted</b></summary>

Baladi, S. (2026). LLMPolyPQC — PQC Migration Pass Rate (5 languages, 3 tasks, N=180). AsPredicted #332,258. https://aspredicted.org/he64nd.pdf

</details>

Author

Samir Baladi — Author and coordinating editor

 
Affiliation Ronin Institute / Rite of Renaissance
Email riteofrenaissance@proton.me
ORCID 0009-0003-8903-0029
GitHub gitdeeper16

License

· Documentation and manuscript: CC BY 4.0 (see LICENSE)
· Code (pilot scripts, verifier modules, tests): MIT

---

<div align="center">

LLMPolyPQC v1.0

A Measurement Framework for Evaluating LLM-Generated Post-Quantum Cryptography Migration Artifacts

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance

DOI (Figshare): 10.6084/m9.figshare.35342395
DOI (OSF): 10.17605/OSF.IO/TCYM7
AsPredicted: #332,258
ORCID: 0009-0003-8903-0029

Pilot v1.0 complete. v1.1 deferred.

</div>

---

Mobile reports view

<p align="center">
  <a href="figures/fig1_pipeline.png">
    <img src="figures/fig1_pipeline.png" alt="LLMPolyPQC v1.0: mobile view" width="320">
  </a>
</p>

<p align="center">
  <em>LLMPolyPQC v1.0: pipeline report on mobile. Select the image to open the full desktop page.</em>
</p>

---


---

## Mobile reports view

<p align="center">
  <a href="figures/site-desktop-v1.0.png">
    <img src="figures/site-preview-v1.0-opt.png" alt="LLMPolyPQC v1.0: mobile view" width="320">
  </a>
</p>

<p align="center">
  <em>LLMPolyPQC v1.0: manuscript reports on mobile. Select the image to open the full desktop page.</em>
</p>

---
