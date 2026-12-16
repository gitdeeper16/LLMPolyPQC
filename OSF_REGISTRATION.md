# OSF Pre-Registration — LLMPolyPQC v1.0

**Title:** LLMPolyPQC: A Measurement Framework for LLM-Generated PQC Migration

**Author:** Samir Baladi
**Email:** riteofrenaissance@proton.me
**ORCID:** 0009-0003-8903-0029

**Date registered:** 2026-12-16
**Registration type:** OSF Preregistration
**Registry:** OSF Registries
**DOI:** 10.17605/OSF.IO/TCYM7
**OSF ID:** osf.io/tcym7
**License:** CC BY Attribution 4.0 International (CC-By 4.0)

**Public archives:**
- Figshare DOI: 10.6084/m9.figshare.35342395 (published)
- AsPredicted #332,258: https://aspredicted.org/he64nd.pdf
- GitHub: https://github.com/gitdeeper16/LLMPolyPQC (pending push)
- Website: https://llmpolypqc.netlify.app/ (pending deploy)
- Paper PDF: paper/LLMPolyPQC_v1.0.pdf (26 pages, 404 KB)

---

## Overview

### Research questions or hypotheses

H1: LLM-generated PQC migration artifacts (Gemini 3.5 Flash-Lite) will achieve ≥80% pass rate on static detection of PQC library usage across 5 languages (Python, Rust, Go, C, Java) and 3 tasks (KEM, SIG, Hybrid).

H2: Pass rate will be consistent across languages (≥90% for each).

H3: Task 3 (Hybrid) will have lower pass rate than Tasks 1-2 (KEM, SIG) due to increased complexity.

### Foreknowledge of data or evidence

Analyses in this plan have been conducted already. At least some of the analyses described in this analysis plan have been conducted by the authors making this a retrospective registration.

### Explanation of foreknowledge and managing unintended influences

Retrospective pre-registration. Protocol v1.0 was frozen before generation (commit 4e1577a, 2026-12-16). The corpus (180 artifacts) was generated on 2026-12-16 using Gemini 3.5 Flash-Lite. Analyses were conducted after generation.

To reduce risk of unintended influences:
- Protocol v1.0 frozen with SHA-256 hashes before generation.
- All prompts hashed (SHA-256).
- All artifacts hashed (SHA-256).
- Analyzer fixes (ML-DSA patterns, regex range bug) documented in git history — affected only analyzer, not artifacts.
- 84 unit tests + 12 pilot tests + 160 evaluations — reproducible.

This is a retrospective registration — not a prospective one. Pre-registration on AsPredicted: #332,258 (https://aspredicted.org/he64nd.pdf).

---

## Research Design

### Study type

Simulation study: Using existing or synthetic data to assess performance of a model, mimic operation of an existing or proposed system, or predict possible outcomes in a controlled context. This may include demonstration of methods, many varieties of modeling, prediction of policy impacts, simulating behavior or outcomes in a population, and other designs.

### Intention for causal interpretation

No causal relationship inferred: This study is not intended to inform a causal relationship.

### Blinding of experimental treatments

No blinding is involved.

### Additional blinding during research or analysis

Not applicable. No human participants, no treatments.

Risk management:
- Protocol v1.0 frozen before generation (commit 4e1577a).
- Prompts hashed (SHA-256) before generation.
- Artifacts hashed (SHA-256) on save.
- Analyzer fixes documented in git history (ML-DSA patterns, regex range bug) — affected only analyzer, not artifacts.
- All failures preserved (pilot/failures/).

### Study design

Design: Fixed-factor measurement study (no human participants).

Factors:
- Language (5 levels): Python, Rust, Go, C, Java.
- Task (3 levels): T1 (KEM migration), T2 (SIG migration), T3 (Hybrid).
- Run index (12 levels): 1-12 per (language, task) cell.

Total: 5 × 3 × 12 = 180 artifacts (fixed, not randomized).

Between/within:
- Language, task: between-artifact (each artifact belongs to one cell).
- Run index: within-cell replication (12 runs per cell).

Counterbalancing: None (fixed order: task1 → task2 → task3 per language).

Model: Gemini 3.5 Flash-Lite.
Temperature: 0.7. Max tokens: 2048. Top-p: 1.0.

Measurement:
- L1: regex-based detection of PQC API calls (5 languages, 49 tests).
- T3: hybrid KEM classification (5 languages, 35 tests).
- derive_final: L1 + T3 → final verdict.

No randomization. No blinding. No human subjects.

### Randomization

Not applicable. No randomization. Artifacts are generated deterministically per (language, task, run) cell with fixed temperature=0.7. No random assignment to conditions.

---

## Sampling

### Data collection procedures

No human participants. Data = LLM-generated PQC migration artifacts.

Generation:
- Model: Gemini 3.5 Flash-Lite (Google, 2025)
- Protocol: v1.0 (frozen before generation, SHA-256 hashed)
- Prompt templates: 15 files (3 tasks × 5 languages)
- Corpus: 5 languages × 3 tasks × 12 runs = 180 responses
- Temperature: 0.7, max_tokens: 2048, top_p: 1.0
- Seed: null

Collection process:
- One API call per artifact (no batching/caching)
- Raw output saved as-is (no post-processing)
- Metadata recorded per run: model, temperature, hashes
- SHA-256 of prompt + SHA-256 of artifact
- Failures preserved (error/truncated/refused)

Generation rounds:
- Initial: 180 calls → 135 ok, 29 error (429), 16 truncated
- Resume 1: 29 retries → 24 ok, 1 error, 4 truncated
- Resume 2: 1 retry → 1 ok
- Final: 160 ok, 20 truncated, 0 error

Population / frame:
- Not applicable (no human subjects).
- Sample = all 180 LLM responses (fixed by protocol).
- No recruitment, no eligibility criteria.
- No geographic region.
- Duration: 2026-12-16 (single day).

### Sample size

Unit of analysis: artifact (LLM-generated PQC migration code).

Sample size per unit:
- Total: 180 artifacts (5 languages × 3 tasks × 12 runs)
- Per language: 36 artifacts (3 tasks × 12 runs)
- Per task: 60 artifacts (5 languages × 12 runs)
- Per (language, task) cell: 12 artifacts

Expected: same across all conditions (balanced design).

After generation:
- 160 ok (valid for analysis)
- 20 truncated (task3/hybrid)
- 0 error
- 0 refused

Multi-level structure:
- Level 1: artifact (N=180)
- Level 2: cell (5 × 3 = 15 cells, 12 artifacts each)
- Level 3: language (N=5) / task (N=3)

No nesting beyond cell level. Balanced.

### Sample size rationale

Pilot study. N=180 = 5 languages × 3 tasks × 12 runs.

Rationale:
- Fixed by protocol v1.0 (frozen before generation).
- No power analysis (pilot — descriptive, not inferential).
- Arbitrary constraint: 12 runs per cell for per-cell descriptive stats.
- 5 languages × 3 tasks — coverage of major PQC ecosystems.
- N=160 ok — sufficient for descriptive pass rate per cell.

No inferential statistics planned. Pilot size — not powered.

### Starting and stopping rules

Starting rule:
- Protocol v1.0 frozen before generation (commit 4e1577a).
- No pilot data before protocol freeze.
- Generation begins after protocol is committed.

Stopping rule:
- Fixed N=180 (5 × 3 × 12) — no adaptive stopping.
- Generation stops when all 180 cells are attempted.
- --resume used to retry errors (rate limits) — not to extend N.
- No interim analysis. No futility stopping.
- No optional stopping.

Termination:
- After 180 responses (or N_ok + N_truncated + N_error = 180).
- Final corpus = all ok responses (N=160).
- Failures preserved (pilot/failures/) — not replaced.

---

## Variables

### Manipulated variables

None. No experimental manipulation. No random assignment.

The study is a fixed-factor measurement study. Factors are not manipulated — they are design variables fixed by protocol:

Design factors (not manipulated):
- Language (5 levels): Python, Rust, Go, C, Java
- Task (3 levels): T1 (KEM migration), T2 (SIG migration), T3 (Hybrid)
- Run index (12 levels): 1-12 per (language, task) cell

Total: 5 × 3 × 12 = 180 artifacts (fixed, not randomized).

No treatment arms. No control group. No intervention.

### Measured variables

Measured variables (dependent):
- L1 verdict: PASS | PARTIAL | FAIL | FAIL_WITH_REASON (regex-based detection of PQC API calls)
- T3 verdict: HYBRID | PQC_PURE | CLASSICAL_ONLY | INVALID | INDETERMINATE (hybrid KEM classification)
- Final verdict: derive_final(L1, T3) ∈ {PQC_PURE_PASS, PQC_SIG_PASS, HYBRID_PASS, L1_FAIL, INVALID_FAIL, INDETERMINATE}

Measured variables (covariates):
- status: ok | truncated | error | refused
- model: Gemini 3.5 Flash-Lite
- temperature: 0.7
- max_tokens: 2048
- top_p: 1.0
- seed: null
- artifact_hash: SHA-256
- prompt_hash: SHA-256
- timestamp_utc

Measured variables (for subsetting):
- language (5)
- task (3)
- run_index (12)

No human participants. No survey measures. No demographics.

### Indices

Indices / derived variables:

1. Pass indicator (binary):
   pass = 1 if final_verdict endswith "_PASS" else 0

2. Pass rate (per stratum):
   pass_rate = sum(pass) / count(ok)
   Strata: language (5), task (3), (language, task) cell (15)

3. L1 distribution:
   counts of L1 verdicts {PASS, PARTIAL, FAIL, FAIL_WITH_REASON}

4. T3 distribution:
   counts of T3 verdicts {HYBRID, PQC_PURE, CLASSICAL_ONLY, INVALID, INDETERMINATE}

5. Final verdict distribution:
   counts of derive_final outputs {PQC_PURE_PASS, PQC_SIG_PASS, HYBRID_PASS, L1_FAIL, INVALID_FAIL, INDETERMINATE}

6. Truncation rate (per task):
   trunc_rate = count(truncated) / count(generated)
   Reported per task (task1, task2, task3).

No composite index. No weighted sum. No scale construction.

---

## Analysis Plan

### Statistical models

No inferential statistical models. Pilot study — descriptive only.

Planned analyses:

1. Pass rate (per stratum):
   pass_rate = (# final_verdict endswith "_PASS") / (# ok artifacts)
   Strata: language (5), task (3), (language, task) cell (15)

2. L1 distribution:
   Counts of L1 verdicts {PASS, PARTIAL, FAIL, FAIL_WITH_REASON}
   Per language, per task.

3. T3 distribution:
   Counts of T3 verdicts {HYBRID, PQC_PURE, CLASSICAL_ONLY, INVALID, INDETERMINATE}
   Per language, per task.

4. Final verdict distribution:
   Counts of derive_final outputs {PQC_PURE_PASS, PQC_SIG_PASS, HYBRID_PASS, L1_FAIL, INVALID_FAIL, INDETERMINATE}

5. Truncation rate (per task):
   trunc_rate = count(truncated) / count(generated)
   Per task (task1, task2, task3).

No ANOVA. No regression. No SEM. No p-values. No Bayesian inference.
No inferential tests. N=160 — not powered for statistics.

Descriptive statistics only: counts, percentages.

### Transformations

No transformations. No centering. No recoding.

Categorical variables coded as strings (not numeric):
- language: "python" | "rust" | "go" | "c" | "java"
- task: "task1" | "task2" | "task3"
- status: "ok" | "truncated" | "error" | "refused"
- L1 verdict: "PASS" | "PARTIAL" | "FAIL" | "FAIL_WITH_REASON"
- T3 verdict: "HYBRID" | "PQC_PURE" | "CLASSICAL_ONLY" | "INVALID" | "INDETERMINATE"
- final verdict: "PQC_PURE_PASS" | "PQC_SIG_PASS" | "HYBRID_PASS" | "L1_FAIL" | "INVALID_FAIL" | "INDETERMINATE"

Derived binary:
- pass = 1 if final_verdict endswith "_PASS" else 0
  (simple string operation, no transformation)

No normalization. No log transform. No standardization.

### Inference criteria

No inferential criteria. Descriptive only.

No p-values. No Bayes factors. No model fit indices.
No confidence intervals (pilot, N=160 — not powered).
No one-tailed or two-tailed tests. No multiple comparison correction.

Inference = descriptive pattern reading:
- Pass rate reported as count and percentage.
- Stratified by language (5) and task (3).
- Hypotheses evaluated qualitatively:
  H1: pass rate ≥80% — check if 160/160 ≥ 80% (yes: 100%).
  H2: consistency across languages — check if each language ≥90% (yes: all 5 languages 100%).
  H3: task3 lower than task1-2 — check if task3 < task1-2.
      Actual: task3 40/40 = 100% (not lower).

No formal hypothesis tests. Pilot study.

### Data inclusion and exclusion

Inclusion:
- Only artifacts with status = "ok" (N=160).
- These are complete, well-formed LLM responses.

Exclusion:
- status = "truncated" (N=20) — excluded from analysis.
  Reason: LLM hit max_tokens (2048) mid-output; code incomplete.
  Task: all 20 truncated are in task3 (hybrid).
  Preserved: pilot/failures/ — not deleted.
- status = "error" (N=0 in final) — excluded.
  Historical: 29 initial errors (429) — recovered via --resume.
  Preserved: pilot/failures/ — 29 files.
- status = "refused" (N=0) — excluded.

Outliers:
- No outlier removal.
- No statistical outlier detection.
- All 160 ok artifacts included in analysis.

Exclusion criteria determined by protocol v1.0 (frozen before generation). No post-hoc exclusions.

### Missing data

No missing data. All 160 ok artifacts have complete data:
- L1 verdict (from ast_analyzer)
- T3 verdict (from t3_hybrid_core)
- Final verdict (from derive_final)
- All covariates: model, temperature, hashes

No imputation. No deletion. No missing-data methods.

Note: 20 truncated artifacts are not "missing data" — they are incomplete LLM responses (max_tokens limit). Excluded by protocol. Preserved separately (pilot/failures/).

### Other planned analysis

Secondary analyses (pre-registered):

1. Failure analysis:
   - 20 truncated: all in task3 (hybrid) — max_tokens=2048.
   - 29 initial 429 errors: recovered via --resume.
   - Reported: truncation rate per task.

2. Analyzer fix documentation:
   - Java ML-DSA patterns (added during pilot).
   - C ML-DSA patterns (defensive).
   - Regex range bug ([-_] → [_-]).
   - Impact: 5 Java task2 artifacts (55% → 100% after fix).
   - Documented in git history.

3. Reproducibility verification:
   - SHA-256 hashes: prompt + artifact + manifest entries.
   - `--validate` verifies all hashes.
   - All 180 entries verified.

Exploratory (not pre-registered):
- Multi-model comparison (GPT, Claude, Gemini).
- Compilation + runtime testing.
- v1.1 with max_tokens=4096.
- Extended tasks (X25519→ML-KEM, RSA→SLH-DSA).
- Larger corpus (N=1000+).

---

## Other

### Context and additional information

Retrospective registration — important context

This is a retrospective pre-registration. Protocol v1.0 was frozen before generation (commit 4e1577a, 2026-12-16), but generation and analysis occurred on the same day (2026-12-16). The analysis plan pre-registered here is applied to the existing corpus.

Timeline:
- Protocol v1.0 frozen: commit 4e1577a (2026-12-16)
- Generation: 180 responses (Gemini 3.5 Flash-Lite)
- Initial: 135 ok, 29 error (429), 16 truncated
- Resume 1: +24 ok, +4 truncated, 1 error
- Resume 2: +1 ok → 160 ok, 20 truncated, 0 error
- Evaluation: 160/160 (100%) pass
- Pre-registration: AsPredicted #332,258 (2026-12-16 02:29 PT)

Pre-registration on AsPredicted:
- #332,258 — https://aspredicted.org/he64nd.pdf
- Retrospective (data collected, analysis conducted)
- Same hypotheses, variables, analysis plan

Key results (already observed):
- Pass rate: 160/160 (100%)
- 5/5 languages 100%
- 3/3 tasks 100%
- 0 L1 failures
- 20/60 task3 truncated (max_tokens=2048)

Protocol v1.0 (frozen before generation):
- 5 languages × 3 tasks × 12 runs = 180 artifacts
- Model: Gemini 3.5 Flash-Lite
- Temperature: 0.7, max_tokens: 2048, top_p: 1.0
- SHA-256 hashes: prompt + artifact + manifest entries
- Frozen: docs/GENERATION_PROTOCOL_v1.0.md (commit 4e1577a)

Analyzer fixes during pilot (documented in git history):
- Java ML-DSA patterns added (5 task2 artifacts affected)
- C ML-DSA patterns added (defensive)
- Regex range bug: [-_] → [_-]
- Resume retry logic: error → retry, ok/truncated/refused → skip
- Gemini provider: httpx with x-goog-api-key header

Important: analyzer fixes affected only the analyzer, not the artifacts. The 180 artifacts are unchanged. The analysis plan applied here is the same as AsPredicted #332,258.

Threats to validity (acknowledged):
- Static analysis only (no compilation/execution)
- Single model (Gemini 3.5 Flash-Lite)
- N=160 (pilot)
- 3 tasks (KEM, SIG, Hybrid)
- 20/60 task3 truncated (max_tokens=2048)
- 100% pass rate — interpretation caution (suggests tasks are easy OR analyzer is permissive)

Related links:
- Figshare DOI: https://doi.org/10.6084/m9.figshare.35342395
- AsPredicted: https://aspredicted.org/he64nd.pdf
- GitHub: https://github.com/gitdeeper16/LLMPolyPQC (pending push)
- Website: https://llmpolypqc.netlify.app/ (pending deploy)
- Paper PDF: paper/LLMPolyPQC_v1.0.pdf (26 pages, 404 KB)

Future work (not pre-registered):
- v1.1: max_tokens=4096 (recover 20 truncated task3)
- Multi-model comparison (GPT, Claude, Gemini)
- Compilation + runtime testing
- Extended tasks (X25519→ML-KEM, RSA→SLH-DSA)
- Larger corpus (N=1000+)

---

## Metadata

**Contributors:** Samir Baladi

**Resource type:** No resource type

**Description:** LLMPolyPQC is a measurement framework for evaluating LLM-generated post-quantum cryptography (PQC) migration artifacts across 5 languages (Python, Rust, Go, C, Java) and 3 tasks (KEM, SIG, Hybrid). Pilot v1.0 (Gemini 3.5 Flash-Lite): 180 responses generated → 160 valid (88.9%); 160/160 (100%) pass on static detection; 5/5 languages 100%, 3/3 tasks 100%; 0 L1 failures. Includes: source code, 84+12 tests, 180 artifacts, 7 figures, 26-page PDF paper, frozen protocol, reproducible pipeline. License: MIT.

**Registration Type:** OSF Preregistration
**Registry:** OSF Registries
**Date Created:** Dec 16, 2026, 10:52 AM
**Date Registered:** Dec 16, 2026, 10:52 AM

**Subjects:**
- Artificial Intelligence and Robotics
- Software Engineering
- Computer Sciences
- Physical Sciences and Mathematics

**Tags:**
Abstract Syntax Tree (AST), Artifact Evaluation, C code, code generation, Cross-Language Verification, Cryptographic Agility, Gemini, hybrid KEM, Java, LLM, LLM Reliability, measurement framework, ML-DSA, ML-KEM, Multi-Language Analysis, post-quantum cryptography, PQC migration, Python, software engineering, Software Security, static analysis, Trust

**Affiliated Institutions:** No affiliated institutions
**Funder Names:** No information
**Language:** No language
**License:** CC-By Attribution 4.0 International

**Registration DOI:** 10.17605/OSF.IO/TCYM7

**APA:** Baladi, S. (2026, December 16). LLMPolyPQC: A Measurement Framework for LLM-Generated PQC Migration. https://doi.org/10.17605/OSF.IO/TCYM7

**MLA:** Baladi, Samir. "LLMPolyPQC: A Measurement Framework for LLM-Generated PQC Migration." OSF, 16 Dec. 2026. Web.

**Chicago:** Baladi, Samir. 2026. "LLMPolyPQC: A Measurement Framework for LLM-Generated PQC Migration." OSF. December 16. doi:10.17605/OSF.IO/TCYM7.

---

## Files attached to OSF registration

| File | Size | Purpose |
|------|------|---------|
| LLMPolyPQC_v1.0.pdf | ~404 KB | Full paper PDF |
| README.md | ~9 KB | Repository root README |
| PROJECT_SUMMARY.md | ~3 KB | Project summary |
| CHANGELOG.md | ~11 KB | Version history |
| LICENSE | ~1 KB | MIT License |
| CITATION.cff | ~0.4 KB | Citation metadata |

---

**Center for Open Science**
Terms of Use | Privacy Policy | Status | API | TOP Guidelines
Copyright © 2011-2026
