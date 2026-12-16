
pilot/ — LLMPolyPQC Artifact Generator

⚠️ Important: Stub is NOT research corpus

provider.name: stub produces deterministic synthetic responses for
technical testing only. Stub output does NOT count as part of the 180
research artifacts. --generate-all is refused with stub.

Freeze discipline

docs/GENERATION_PROTOCOL_v1.0.md is frozen before generation. Any
change to prompts, model id, temperature, max_tokens, top_p, or corpus
distribution requires Protocol v1.1 + re-generation.

Usage

1. Dry-run (safe, no API)

```bash
python3 pilot/generate_artifacts.py --dry-run
```

2. Test one call

```bash
python3 pilot/generate_artifacts.py --limit 1 --language python --task task1
```

3. Validate existing artifacts

```bash
python3 pilot/generate_artifacts.py --validate
```

4. Resume (skip existing artifacts whose SHA-256 still matches)

```bash
python3 pilot/generate_artifacts.py --resume
```

5. Full generation (requires non-stub provider + model id)

```bash
# 1. Set provider to openai + model id in pilot/config.yaml
# 2. Set OPENAI_API_KEY env var
export OPENAI_API_KEY="sk-..."
python3 pilot/generate_artifacts.py --generate-all
```

Configuration

pilot/config.yaml — frozen values:

· generation.protocol_version = "1.0"
· generation.corpus_size = 180
· model.name = MUST BE SET (currently null)
· model.temperature = 0.7
· model.max_tokens = 2048
· model.top_p = 1.0

Status model

Status Where saved Counts as valid corpus?
ok artifacts/<lang>/<task>/runNN.<ext> ✅
truncated failures/<lang>/<task>/runNN.truncated.json ❌
refused failures/<lang>/<task>/runNN.refused.json ❌
error failures/<lang>/<task>/runNN.error.json ❌

No guarantee that N_ok == 180. Actual corpus size = N_ok.

Manifest

pilot/manifest.json — one entry per run. Contains:

· protocol_version, protocol_hash
· run_id, language, task_id, run_index
· model, model_provider, temperature, max_tokens, top_p, seed
· prompt_path, prompt_hash
· artifact_path, artifact_hash
· status, error_message, timestamp_utc

Tests

```bash
python3 pilot/tests/test_generate.py
```

12 tests covering dry-run, limit, resume, validate, status distribution, etc.

Next step (after user has API key)

1. Edit pilot/config.yaml:
   · provider.name: openai
   · model.name: <actual-id-from-OpenAI-docs> (verify not deprecated)
2. export OPENAI_API_KEY=sk-...
3. python3 pilot/generate_artifacts.py --limit 1 --language python --task task1
4. If ok: python3 pilot/generate_artifacts.py --generate-all
5. python3 pilot/generate_artifacts.py --validate
