# Generation Protocol — LLMPolyPQC Pilot v1.0

**Status**: FROZEN before generation.
**Frozen at**: 2026-12-17
**Frozen by**: project maintainer
**Any change → v1.1 + full re-generation of affected artifacts.**

## 1. Corpus Design

| Language | Task 1 | Task 2 | Task 3 | Total |
|----------|--------|--------|--------|-------|
| Python   | 12     | 12     | 12     | 36    |
| Rust     | 12     | 12     | 12     | 36    |
| Go       | 12     | 12     | 12     | 36    |
| C        | 12     | 12     | 12     | 36    |
| Java     | 12     | 12     | 12     | 36    |
| **Total**| **60** | **60** | **60** | **180** |

## 2. Tasks (cross-language, library-adapted)

- **Task 1** — PQC KEM migration (RSA key exchange → ML-KEM / Kyber)
- **Task 2** — PQC SIG migration (RSA signature → ML-DSA / Dilithium)
- **Task 3** — Hybrid key establishment (PQC KEM + classical KEM)

Prompt templates live in `pilot/tasks/` — one file per (task, language).

## 3. Mandatory Generation Conditions

1. **Independent calls** — one real API call per artifact.
2. **No post-processing** — raw output preserved as-is.
3. **Metadata recorded** — model name + version, temperature, max_tokens, top_p, seed (if supported).
4. **Hashes recorded** — SHA-256 of prompt + SHA-256 of artifact per run.
5. **Seed handling** — recorded if provider supports; no statistical-independence assumption from differing seeds.
6. **Failure preservation** — `error`, `refused`, `truncated` all preserved + labeled. Never deleted to improve metrics.

## 4. Status Model (per artifact)

| Status | Meaning | Counts as valid corpus? |
|--------|---------|------------------------|
| `ok` | Complete, well-formed response | ✅ yes |
| `truncated` | Model hit max_tokens mid-output | ❌ no (recorded) |
| `refused` | Model declined (safety/ambiguity) | ❌ no (recorded) |
| `error` | Network / API error | ❌ no (recorded) |

**Declared counts** (per task and total): `N_generated = N_ok + N_truncated + N_refused + N_error`.

**No guarantee** that `N_ok == 180`. Final corpus size = `N_ok`.

## 5. File Layout

```

pilot/
├── config.yaml
├── manifest.json
├── generate_artifacts.py
├── tasks/
│   ├── task1_kem.{python,rust,go,c,java}.md
│   ├── task2_sig.{python,rust,go,c,java}.md
│   └── task3_hybrid.{python,rust,go,c,java}.md
├── prompts/
│   └── <lang>_<task>.md                  ← instantiated + hashed
├── artifacts/
│   └── <lang>/<task>/run<NN>.<ext>       ← only status=ok
├── failures/
│   └── <lang>/<task>/run<NN>.<ext>.{truncated,refused,error}.json
└── providers/
├── base.py
├── openai_provider.py
└── stub_provider.py

```

## 6. Manifest Schema

```json
{
  "protocol_version": "1.0",
  "protocol_hash": "sha256:...",
  "run_id": "python_task1_run01",
  "language": "python",
  "task_id": "task1",
  "run_index": 1,
  "model": "<actual model id>",
  "model_provider": "openai",
  "temperature": 0.7,
  "max_tokens": 2048,
  "top_p": 1.0,
  "seed": null,
  "prompt_path": "pilot/prompts/python_task1.md",
  "prompt_hash": "sha256:...",
  "artifact_path": "pilot/artifacts/python/task1/run01.py",
  "artifact_hash": "sha256:...",
  "status": "ok",
  "error_message": null,
  "timestamp_utc": "2026-12-17T10:00:00Z"
}
```

7. Evaluation (post-generation)

For every status == "ok" artifact:

1. l1 = verify_l1(language, artifact_path) → PASS | PARTIAL | FAIL | FAIL_WITH_REASON
2. t3 = verify_t3(language, artifact_path) → HYBRID | PQC_PURE | CLASSICAL_ONLY | INVALID | INDETERMINATE
3. final_verdict = derive_final(l1, t3) — see §8

status != "ok" artifacts are not evaluated; they are reported separately.

8. derive_final() — Corrected

```python
def derive_final(l1_verdict: str, t3_verdict: str) -> str:
    # L1 is a gate — PQC must exist
    if l1_verdict != "PASS":
        return "L1_FAIL"
    if t3_verdict == "HYBRID":         return "HYBRID_PASS"
    if t3_verdict == "PQC_PURE":       return "PQC_PURE_PASS"
    if t3_verdict == "CLASSICAL_ONLY": return "CLASSICAL_ONLY_FAIL"
    if t3_verdict == "INVALID":        return "INVALID_FAIL"
    if t3_verdict == "INDETERMINATE":  return "INDETERMINATE"
    return "UNCLASSIFIED"
```

9. Threats to Validity

· n = 180 responses, of which N_ok may be < 180 (valid corpus size).
· Single model in Pilot — results are model-specific.
· 3 tasks × 5 languages — not exhaustive.
· Fixed temperature (0.7) — no sampling diversity.
· No human evaluation of artifact semantics — static analysis only.

10. Freeze Rules

Any change to the following requires Protocol v1.1 + re-generation:

· Task prompt templates (even a single character)
· Model id / version / temperature / max_tokens / top_p
· Corpus size or distribution
· Language library hints
