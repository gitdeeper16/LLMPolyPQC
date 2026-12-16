
Task 3 — Hybrid Key Establishment (Go)

Implement a hybrid key establishment combining PQC KEM + classical KEM.

Libraries: liboqs-go (ML-KEM-768) + golang.org/x/crypto/curve25519 (X25519)

Requirements:

· Generate both key pairs
· Encapsulate both sides
· Combine shared secrets via SHA3-256
· Function name must contain hybrid
· Use hybridKEMEncapsulate and comment clearly

Return only Go code.
