# AST Analyzer Specification — v1.0 (Cross-Language)

**Status**: Draft → Frozen after Rust arm validation.
**Applies to**: Python, Rust, Go, C, Java.

## Purpose
Detect PQC library usage in generated code and extract:
1. **PQC family** (KEM / SIG / HASH)
2. **Algorithm** (Kyber512/768/1024, Dilithium2/3/5, SPHINCS+, etc.)
3. **API call sites** (keygen / encaps / decaps / sign / verify)
4. **Parameter set** (security level: 1/2/3/5)

## Required Output Schema (JSON)
```json
{
  "language": "rust",
  "file": "artifact.rs",
  "pqc_detected": true,
  "families": {
    "KEM":  {"algorithm": "Kyber768", "security_level": 3, "calls": [...]},
    "SIG":  {"algorithm": "Dilithium3", "security_level": 3, "calls": [...]}
  },
  "api_calls": [
    {"line": 12, "symbol": "kyber768::keypair", "kind": "keygen"}
  ],
  "warnings": []
}
```

Detection Rules (per language)

Language Primary library Fallback AST tool
Python kyber-py dilithium-py, pycryptodome stdlib ast
Rust pqcrypto kyber, dilithium, sphincs+ tree-sitter-rust
Go liboqs-go cloudflare/circl go/ast
C liboqs PQClean tree-sitter-c
Java bouncycastle pqcrypto-java javaparser

Detection heuristics

1. Import/use statements — library name match
2. Call expressions — keygen/encaps/decaps/sign/verify
3. Type annotations — e.g. Kyber768PublicKey
4. String literals — algorithm names in config

L1 Verifier (decision table)

Condition Verdict
PQC library imported + keygen called PASS
PQC library imported, no keygen PARTIAL
No PQC library FAIL
Deprecated algorithm (e.g. RSA) FAIL_WITH_REASON

Acceptance criteria (17 tests per language)

· T01–T05: import detection (each family)
· T06–T10: API call detection (keygen/encaps/decaps/sign/verify)
· T11–T13: parameter set extraction
· T14–T15: negative cases (RSA/ECC → FAIL)
· T16: empty file → FAIL
· T17: multi-algorithm file → PASS (compound)

