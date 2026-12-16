# Python Arm — LLMPolyPQC v0.1

**Lineage**: Reused from `LLMCryptoDrift v0.2`.

## Components
- `ast_analyzer.py` — AST analyzer v2 (Python stdlib `ast`)
- `l1_verifier.py` — L1 decision-table verifier

## Status
- ✅ AST analyzer: stable
- ✅ L1 verifier: stable
- ✅ 17 acceptance tests (in `verification/python/`)

## PQC libraries
- `kyber-py` (primary)
- `dilithium-py`
- `pycryptodome` (fallback)
