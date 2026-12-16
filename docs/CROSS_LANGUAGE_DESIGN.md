
Cross-Language Design — LLMPolyPQC v1.0

Mapping table

Concept Python Rust Go C Java
AST tool ast tree-sitter-rust go/ast tree-sitter-c javaparser
Primary KEM lib kyber-py pqcrypto::kyber liboqs-go liboqs bouncycastle
Primary SIG lib dilithium-py pqcrypto::dilithium liboqs-go liboqs bouncycastle
Classical (hybrid) cryptography x25519-dalek circl/x25519 liboqs bouncycastle
Artifact ext .py .rs .go .c .java

Shared modules (to be reused)

1. ast_analyzer_common/ — schema, verdict enum, JSON I/O
2. l1_verifier_common/ — decision table logic
3. t3_hybrid_common/ — hybrid detection

Order of implementation

1. Python (✅ done, v0.1)
2. Rust (in progress)
3. Go (copy from Rust)
4. C (copy from Rust)
5. Java (copy from Rust)

Shared test fixtures

· verification/fixtures/ — 5 synthetic artifacts per language
· Used by all languages' test suites

