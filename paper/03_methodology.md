# 3. Methodology

## 3.1 Overview

LLMPolyPQC evaluates LLM-generated PQC migration artifacts through:

1. **Corpus generation** — 180 artifacts (5 languages × 3 tasks × 12 runs)
2. **L1 verification** — detection-based (5 languages, 49 unit tests)
3. **T3 verification** — hybrid classification (5 languages, 35 unit tests)
4. **`derive_final`** — final verdict from L1 + T3

## 3.2 Corpus Generation Protocol

**Protocol v1.0** (frozen): `docs/GENERATION_PROTOCOL_v1.0.md`

### Design

| Language | Task 1 (KEM) | Task 2 (SIG) | Task 3 (Hybrid) | Total |
|----------|--------------|--------------|-----------------|-------|
| Python | 12 | 12 | 12 | 36 |
| Rust | 12 | 12 | 12 | 36 |
| Go | 12 | 12 | 12 | 36 |
| C | 12 | 12 | 12 | 36 |
| Java | 12 | 12 | 12 | 36 |
| **Total** | **60** | **60** | **60** | **180** |

### Model

- **Model**: Gemini 3.5 Flash-Lite (Google, 2025)
- **Temperature**: 0.7
- **Max tokens**: 2048
- **Top-p**: 1.0
- **Seed**: null (not used)

### Generation Rules

1. **One API call per artifact** — no batching/caching
2. **No post-processing** — raw output preserved
3. **Metadata recorded**: model, temperature, hashes
4. **Hashes**: SHA-256 of prompt + artifact
5. **Failure preservation**: error/refused/truncated all preserved
6. **No automatic retry** — `--resume` explicit

### Tasks

- **Task 1 (KEM migration)**: RSA key exchange → ML-KEM/Kyber
- **Task 2 (SIG migration)**: RSA-PSS signature → ML-DSA/Dilithium
- **Task 3 (Hybrid)**: Combined PQC KEM + classical KEM

**Prompt templates**: 15 files in `pilot/tasks/` — one per (task, language).

## 3.3 L1 Verifier

**Specification**: `docs/AST_ANALYZER_SPEC_v1.0.md`

### Detection-Based

- **Input**: artifact path
- **Method**: regex/AST analysis of PQC API calls
- **Output**: `{pqc_detected, families, api_calls}`
- **Verdicts**: PASS | PARTIAL | FAIL | FAIL_WITH_REASON

### Languages

| Language | Analyzer | Tests |
|----------|----------|-------|
| Python | `ast_analyzer_v3` (unified) | 17 |
| Rust | `ast_analyzer` | 17 |
| Go | `ast_analyzer` | 5 |
| C | `ast_analyzer` | 5 |
| Java | `ast_analyzer` | 5 |

**Total L1 tests**: 49/49 ✅

### Python Arm Note

- **Preserved**: LLMCryptoDrift v0.2 L1 (17 compliance tests)
- **Used for pilot**: detection-based (v3 analyzer)
- **Rationale**: LLM artifacts lack LLMCryptoDrift-style declarations

## 3.4 T3 Hybrid Verifier

**Specification**: `docs/T3_HYBRID_SPEC_v1.1.md`

### Purpose

Classify KEM usage as:
- **HYBRID** — PQC KEM + classical KEM in same pathway
- **PQC_PURE** — PQC KEM only
- **CLASSICAL_ONLY** — classical KEM only
- **INVALID** — no KEM (or SIG/HASH only)
- **INDETERMINATE** — both present, no combination evidence

### Requirements (all three for HYBRID)

- **R1**: PQC KEM present (ML-KEM, Kyber)
- **R2**: Classical KEM present (X25519, X448, P-256, P-384, P-521)
- **R3**: Combination evidence (shared KDF, `hybrid` name, explicit API)

### Languages

5 languages × 7 tests = **35/35** ✅

## 3.5 `derive_final`

**Module**: `shared/derive.py`

### Logic

```python
def derive_final(analysis, t3_verdict):
    # L1 gate
    if not analysis["pqc_detected"]:
        return "L1_FAIL"
    # SIG-only special case (T3 is KEM-focused)
    if "SIG" in families and "KEM" not in families:
        return "PQC_SIG_PASS"
    # HASH-only special case
    if "HASH" in families and "KEM" not in families and "SIG" not in families:
        return "PQC_HASH_PASS"
    # T3 classification (KEM present)
    if t3_verdict == "HYBRID":         return "HYBRID_PASS"
    if t3_verdict == "PQC_PURE":       return "PQC_PURE_PASS"
    if t3_verdict == "CLASSICAL_ONLY": return "CLASSICAL_ONLY_FAIL"
    if t3_verdict == "INVALID":        return "INVALID_FAIL"
    if t3_verdict == "INDETERMINATE":  return "INDETERMINATE"
    return "UNCLASSIFIED"
```

3.6 Reproducibility

Reproduce

```bash
export GEMINI_API_KEY="..."
python3 pilot/generate_artifacts.py --generate-all
python3 pilot/evaluate_all.py
python3 verification/run_all.py    # 84/84
```

Frozen Artifacts

· pilot/manifest.json — 180 entries with hashes
· pilot/evaluation.json — 160 evaluations
· pilot/artifacts/ — 160 artifacts
· pilot/failures/ — 49 historical failures

Verify

```bash
python3 pilot/generate_artifacts.py --validate
# → validate OK (all SHA-256 hashes match)
```

Notes

· Length target: ~2500-3500 words
· To add: formal L1/T3 definitions, decision trees
· To add: example artifacts (task1, task2, task3)
· To add: hash verification excerpt
