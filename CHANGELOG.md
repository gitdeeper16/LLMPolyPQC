# Changelog

All notable changes to LLMPolyPQC are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.0.0] — 2026-12-16

**Status**: Pilot complete — published on Figshare (DOI: 10.6084/m9.figshare.35342395) and AsPredicted (#332,258).

### Added

- **L1 verifiers** (5 languages)
  - Python: `languages/python/ast_analyzer_v3.py` (17 tests, unified schema)
  - Python (legacy): `ast_analyzer_v2.py` + `l1_verifier_v2.py` (17 compliance tests, LLMCryptoDrift lineage)
  - Rust: `languages/rust/ast_analyzer.py` (17 tests)
  - Go: `languages/go/ast_analyzer.py` (5 tests)
  - C: `languages/c/ast_analyzer.py` (5 tests)
  - Java: `languages/java/ast_analyzer.py` (5 tests)
  - Total: 49/49 L1 tests pass

- **T3 hybrid verifiers** (5 languages)
  - `shared/t3_hybrid_core.py` — hybrid KEM classifier
  - 5 language wrappers (`t3_hybrid.py`)
  - 5 verdict classes: HYBRID, PQC_PURE, CLASSICAL_ONLY, INVALID, INDETERMINATE
  - 35/35 T3 tests pass (7 per language)

- **Integration**
  - `verification/run_all.py` — aggregates all 84 tests (L1 49 + T3 35)
  - 84/84 integration tests pass

- **Pilot v1.0**
  - `docs/GENERATION_PROTOCOL_v1.0.md` — frozen protocol (SHA-256 hashed)
  - `pilot/config.yaml` — generation config (provider: gemini, model: gemini-3.5-flash-lite)
  - `pilot/tasks/` — 15 prompt templates (3 tasks × 5 languages)
  - `pilot/providers/` — base, openai, gemini, stub
  - `pilot/generate_artifacts.py` — generator (supports --dry-run, --limit, --resume, --validate, --generate-all)
  - `pilot/tests/test_generate.py` — 12 pilot tests
  - 12/12 pilot tests pass

- **Corpus (180 artifacts)**
  - 180 responses generated (Gemini 3.5 Flash-Lite)
  - 160 ok (88.9%)
  - 20 truncated (11.1%, all task3/hybrid)
  - 0 error (after --resume × 2)
  - 0 refused
  - `pilot/manifest.json` — 180 entries (metadata + SHA-256)
  - `pilot/artifacts/` — 160 artifacts
  - `pilot/failures/` — 49 historical failures (29 error + 20 truncated)

- **Evaluation**
  - `pilot/evaluate_all.py` — L1 + T3 + derive_final
  - `shared/derive.py` — derive_final() logic
  - `pilot/evaluation.json` — 160 evaluations
  - Results: 60 PQC_PURE_PASS, 60 PQC_SIG_PASS, 40 HYBRID_PASS, 0 L1_FAIL
  - **Pass rate: 160/160 (100%)**
  - All 5 languages 100%
  - All 3 tasks 100%

- **Documentation**
  - `README.md` — project overview + results
  - `PROJECT_SUMMARY.md` — complete summary
  - `docs/PILOT_STATUS.md` — pilot status report
  - `docs/AST_ANALYZER_SPEC_v1.0.md` — L1 specification
  - `docs/T3_HYBRID_SPEC_v1.1.md` — T3 specification
  - `docs/CROSS_LANGUAGE_DESIGN.md` — cross-language mapping

- **Paper**
  - `paper/` — 9 sections (abstract, introduction, related work, methodology, results, discussion, threats, conclusion, future work)
  - `paper/LLMPolyPQC_v1.0.pdf` — 26 pages, 404 KB (WeasyPrint)
  - `paper/LLMPolyPQC_v1.0.html` — HTML source
  - `paper/build_pdf.py` — PDF build script

- **Figures**
  - `figures/fig1_pipeline.png` — corpus generation pipeline
  - `figures/fig2_verdicts.png` — final verdict distribution
  - `figures/fig3_by_language.png` — pass rate by language
  - `figures/fig4_by_task.png` — pass rate by task
  - `figures/fig5_t3.png` — T3 verdict distribution
  - `figures/fig6_truncated.png` — truncated by language
  - `figures/fig7_recovery.png` — failure recovery via --resume
  - `figures/generate_all.py` — matplotlib script

- **License & Citation**
  - `LICENSE` — MIT License
  - `CITATION.cff` — CFF 1.2.0 with DOI + AsPredicted

- **Publishing**
  - Figshare DOI: `10.6084/m9.figshare.35342395`
  - AsPredicted #332,258: https://aspredicted.org/he64nd.pdf
  - GitHub: https://github.com/gitdeeper16/LLMPolyPQC (pending push)
  - Website: https://llmpolypqc.netlify.app/ (pending deploy)

### Fixed

- **Java analyzer**: added `ML-DSA-44/65/87` + generic `ML-DSA` patterns (FIPS 204)
  - Impact: 5 Java task2 artifacts previously failed L1 (false negative)
  - After fix: Java 100% pass rate

- **C analyzer**: added `ML-DSA` patterns (defensive, for future)
  - Impact: none (C artifacts used Dilithium, not ML-DSA)
  - After fix: C 100% pass rate maintained

- **Regex range bug**: `[-_]` → `[_-]`
  - Problem: `[-_]` = range (ASCII `[`-`_`), not literal
  - Impact: `ML-DSA-65` not matched
  - After fix: ML-DSA detection works

- **`--resume` retry logic**:
  - Problem: `--resume` skipped error status (treated as final)
  - Fix: retry `error`, skip `ok`/`truncated`/`refused`
  - Impact: 29 historical errors recovered

- **Gemini provider (httpx)**:
  - Problem: `google-genai 3.9.0` SDK used `Bearer` auth — incompatible with `AQ.Ab8...` key format
  - Fix: direct HTTP API with `x-goog-api-key` header
  - Impact: Gemini 3.5 Flash-Lite works with AQ.Ab8... key

- **Python L1 adapter**:
  - Problem: `l1_verifier_v2` (LLMCryptoDrift lineage) requires `artifact_path` + `task_spec_path`
  - Fix: `pilot/l1_adapter_python.py` generates task_spec per task_id
  - Impact: Python L1 works with pilot corpus

- **`derive_final()` correction**:
  - Problem: initial version ignored L1 (could return HYBRID_PASS even if L1 FAIL)
  - Fix: L1 is a gate — PQC must be detected
  - Impact: SIG-only artifacts → PQC_SIG_PASS (special case)

### Changed

- **Protocol v1.0** — frozen before generation (2026-12-16)
  - Any change to prompts, model, corpus distribution requires v1.1 + re-generation
  - SHA-256 hashes: prompt + artifact + manifest entries

- **Python arm** — v0.1 (LLMCryptoDrift lineage) preserved
  - `ast_analyzer_v2.py` + `l1_verifier_v2.py` — 17 compliance tests
  - `ast_analyzer_v3.py` — unified detection schema (used for pilot)
  - Rationale: LLM artifacts lack LLMCryptoDrift-style declarations

- **Model** — Gemini 3.5 Flash-Lite (Google, 2025)
  - Chosen for continuity with LLMCryptoDrift (commit b0b6b1f)
  - Temperature: 0.7, max_tokens: 2048, top_p: 1.0

### Deprecated

- **`google-genai 3.9.0` SDK** — not used for Gemini provider
  - Replaced by direct HTTP API (`httpx`)
  - Reason: `Bearer` auth incompatible with `AQ.Ab8...` key format

### Security

- **API key** — not committed to git history
  - Verified: `git log --all -p | grep -iE "AQ\.Ab8RN6|AIza"` → no matches
  - Key read from `os.environ["GEMINI_API_KEY"]` only
  - `AQ.Ab8...` prefix appears in comment (not the full key) — sanitized

### Removed

- **Nothing removed** — v1.0 is initial release

---

## [Unreleased]

### Planned

- **v1.1** — `max_tokens=4096` (recover 20 truncated task3)
  - Requires protocol v1.1 + full task3 re-generation
  - Impact: N_ok=160 → ~180 (100%)

- **Multi-model comparison** — GPT-6.2 Sol, Claude, Gemini
  - Same tasks, same protocol
  - Expected: pass rate comparison

- **Compilation + runtime testing**
  - Compile each artifact (language-specific toolchain)
  - Execute unit tests
  - Verify PQC correctness (encaps/decaps round-trip)
  - Impact: distinguish "PQC API used" vs "PQC code works"

- **Extended tasks**
  - X25519→ML-KEM, RSA→SLH-DSA, TLS/QUIC hybrid
  - Parameter validation, key derivation

- **Larger corpus** (N=1000+)
  - Statistical power for inferential claims

- **GitHub push**
  - Repository: https://github.com/gitdeeper16/LLMPolyPQC

- **Netlify site**
  - URL: https://llmpolypqc.netlify.app/

- **arXiv submission**
  - Category: cs.CR
  - Paper: `paper/LLMPolyPQC_v1.0.pdf`

---

## Release Notes — v1.0.0

**LLMPolyPQC v1.0.0** — initial release.

**Main result**: 160/160 (100%) pass rate on static detection across 5 languages and 3 tasks (Gemini 3.5 Flash-Lite).

**Components**:
- 84 unit tests (L1 + T3)
- 12 pilot tests (generator)
- 160 evaluations (corpus)
- 180 artifacts (160 ok, 20 truncated)
- 9-section paper (26 pages PDF)
- 7 figures
- MIT license
- Figshare DOI + AsPredicted #332,258

**Reproducibility**:
```bash
python3 verification/run_all.py       # 84/84
python3 pilot/tests/test_generate.py  # 12/12
python3 pilot/evaluate_all.py         # 160/160
python3 paper/build_pdf.py            # rebuild PDF
```

Threats to validity:

· Static analysis only (no compilation/execution)
· Single model (Gemini 3.5 Flash-Lite)
· N=160 (pilot)
· 3 tasks
· 20/60 task3 truncated (max_tokens=2048)
· 100% pass rate — interpretation caution

Links:

· DOI: https://doi.org/10.6084/m9.figshare.35342395
· AsPredicted: https://aspredicted.org/he64nd.pdf
· GitHub: https://github.com/gitdeeper16/LLMPolyPQC 
· Website: https://llmpolypqc.netlify.app/ 

---

Format

· Added — new features
· Changed — changes in existing functionality
· Deprecated — soon-to-be removed features
· Removed — removed features
· Fixed — bug fixes
· Security — security-related changes

---

End of Changelog
