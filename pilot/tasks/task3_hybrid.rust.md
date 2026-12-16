
Task 3 — Hybrid Key Establishment (Rust)

Implement a hybrid key establishment combining PQC KEM + classical KEM.

Libraries: pqcrypto (kyber768 / ml_kem_768) + x25519-dalek

Requirements:

· Generate both key pairs
· Encapsulate both sides
· Combine shared secrets via SHA3-256
· Function name must contain hybrid
· Use hybrid_kem_encapsulate(ek_pqc, x_pub) -> ([u8; 32], ...)

Return only Rust code.
