# Rust Arm — LLMPolyPQC v1.0

## Components
- `ast_analyzer.py` — PQC detection (tree-sitter if available, regex fallback)
- `l1_verifier.py` — L1 decision-table verifier

## Verdict rules
| Condition | Verdict |
|-----------|---------|
| PQC + keygen | PASS |
| PQC only | PARTIAL |
| Classical only | FAIL_WITH_REASON |
| Empty | FAIL |

## Fixtures
17 samples in `tests/fixtures/rust/` — 5 KEM, 5 SIG, 3 HASH, 2 classical, 1 empty, 1 hybrid.

## Run tests
```bash
python3 verification/rust/test_rust.py
```

