# ENVIRONMENT — LLMPolyPQC v1.0

## Platform
- Termux (Android)
- Python 3.13.13

## Generator
- model: gemini-3.5-flash-lite (pinned)
- SDK: google-genai (version pinned below)
- temperature: 0.7
- seeds: 1001–1006

## Languages — runtime for evaluation
| Language | Runtime | Version | Purpose |
|----------|---------|---------|---------|
| Python   | Python  | 3.13.13 | AST analyzer + verifier (v0.2) |
| Rust     | rustc   | TBD     | AST analyzer + verifier (v1.0) |
| Go       | go      | TBD     | AST analyzer + verifier (v1.0) |
| C        | gcc/clang | TBD   | AST analyzer + verifier (v1.0) |
| Java     | javac/java | TBD  | AST analyzer + verifier (v1.0) |

## Reference libraries (allowed)
| Language | Libraries |
|----------|-----------|
| Python   | cryptography>=45, oqs, OpenSSL>=3.5 |
| Rust     | ml-kem, ml-dsa, x25519-dalek, oqs-rs |
| Go       | cloudflare/circl, liboqs-go |
| C        | liboqs, OpenSSL>=3.5 |
| Java     | bouncy-castle, liboqs-java |

## Frozen library versions
To be recorded at first artifact generation per language.

## Scientific constraints
See METHODOLOGY.md §10.
