# DECISIONS — LLMPolyPQC v1.0 (Frozen)

Date: 2026-12-16
Status: FROZEN before artifact generation

## D1 — Generator model
- provider: Google
- model_id: gemini-3.5-flash-lite (pinned; see ENVIRONMENT.md)
- rationale: available, reproducible, context-independent
- constraint: single model across all 180 artifacts

## D2 — Seeds
- 6 fixed seeds per (language, task, prompt): 1001–1006
- seed value recorded per run in meta.json

## D3 — API key
- env var: GOOGLE_API_KEY
- never printed, never logged, never committed

## D4 — Scope
- 5 languages × 3 tasks × 2 prompts × 6 runs = 180 artifacts
- No re-generation of any artifact once produced

## D5 — Response handling
- raw_response.txt: full response, verbatim
- artifact.{ext}: extracted source, no correction
- extraction_method, extraction_status, extraction_notes in meta.json

## D6 — Verdict classification
- PASS | FAIL | INDETERMINATE
- identical semantics to LLMCryptoDrift v0.2

## D7 — System prompt
- constant across all 180 runs
- text in pilot/prompts/_system_prompt.txt
- SHA-256 in pilot/prompts/_system_prompt.json

## D8 — Isolation
- generator receives: system prompt + user prompt only
- evaluator receives: artifact + task_spec only

## D9 — Independence
- separate repository (gitdeeper16/LLMPolyPQC)
- separate DOIs (Zenodo 10.5281/zenodo.25273865; Figshare pending)
- separate pre-registration (OSF + AsPredicted)
- Python v0.2 evaluator reused verbatim for the Python arm only

## D10 — SDK
- google-genai (pinned version in ENVIRONMENT.md)
