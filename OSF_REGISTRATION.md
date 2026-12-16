# OSF Pre-Registration — LLMPolyPQC v1.0

**Title:** LLMPolyPQC: Cross-Language Post-Quantum Cryptographic Implementation Drift in LLM-Assisted Code Generation

**Author:** Samir Baladi — Ronin Institute / Rite of Renaissance
**ORCID:** 0009-0003-8903-0029
**Email:** gitdeeper@gmail.com
**Date:** 2026-12-16

**Zenodo DOI (reserved):** 10.5281/zenodo.25273865

---

## 1. Study Information

### Title
LLMPolyPQC: Cross-Language Post-Quantum Cryptographic Implementation Drift in LLM-Assisted Code Generation

### Description
Cross-language extension of LLMCryptoDrift v0.2 to five programming languages (Python, Rust, Go, C, Java). Design: 5 languages × 3 tasks × 2 prompts × 6 runs = 180 immutable LLM-generated artifacts. Static verification examines declared versus evidenced compliance.

### Authors
- Samir Baladi (Ronin Institute / Rite of Renaissance) — ORCID 0009-0003-8903-0029

### License
CC BY 4.0 (documentation) + MIT (code)

---

## 2. Design

### Study type
Other: computational / algorithmic study.

### Blinding
No blinding is involved.

### Study design
Paired cross-language design. Unit of analysis: one LLM-generated source file. N = 180 artifacts (5 languages × 36). Within each language: 3 tasks × 2 prompts × 6 runs. No between-subject condition. No randomization.

### Randomization
Not applicable.

---

## 3. Sampling

### Data collection procedures
No new data collection beyond the LLM-generated artifacts. 180 artifacts produced by a single LLM (Gemini 3.5-flash-lite) under a fixed system prompt, temperature 0.7, seeds 1001–1006. Inclusion criterion: all 180 artifacts. Exclusion criterion: none.

### Sample size
N = 180 (36 per language).

### Sample size rationale
Fixed by the factorial design. Not statistically powered. Results are descriptive.

---

## 4. Variables

### Manipulated variables
None. The only manipulated factor is the programming language (5 levels), applied identically across tasks.

### Measured variables
- Primary outcome: verdict class (PASS, FAIL, INDETERMINATE) per artifact
- Covariates: language, task, prompt level, run, seed, artifact size, generation duration
- Diagnostic: limitations list per artifact

### Indices
- Per-language verdict distribution (PASS/FAIL/INDET counts)
- Transition matrix across languages on the shared task set
- Per-task and per-prompt breakdowns
- Library effect statistics

---

## 5. Analysis Plan

### Statistical models
No inferential statistical models. Descriptive analysis:

- Per-language verdict counts and ratios
- Cross-language comparison (contingency table)
- Library × language interaction
- Task × language interaction

### Transformations
None. Verdict class is a categorical variable.

### Inference criteria
Descriptive only. No p-values, no Bayes factors.

### Data inclusion and exclusion
All 180 artifacts included. No outliers. No exclusions.

### Missing data
No missing data expected. If a verdict is missing, report as-is; no imputation.

---

## 6. Hypotheses

- **H1 (language effect):** LLM compliance rate varies significantly across programming languages.
- **H2 (library effect):** Reference library choice affects drift independently of language.
- **H3 (concept transferability):** LLMCryptoDrift v0.2 drift concepts transfer across languages.
- **H4 (prompt-level consistency):** Prompt specification level affects compliance consistently across languages.

---

## 7. Context

Cross-language extension of LLMCryptoDrift v0.2 (DOI 10.5281/zenodo.25233092). Separate project with its own DOIs, repository, and pre-registration. No LLMCryptoDrift v0.2 artifacts are re-generated.

---

## 8. Status

Pre-registration submitted before artifact generation.

---

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance
