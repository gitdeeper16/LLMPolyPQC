
Task 3 — Hybrid Key Establishment (C)

Implement a hybrid key establishment combining PQC KEM + classical KEM.

Libraries: liboqs (OQS_KEM_alg_ml_kem_768 + OQS_KEM_alg_x25519)

Requirements:

· Generate both key pairs
· Encapsulate both sides
· Combine shared secrets via SHA3-256
· Function name must contain hybrid

Return only C code.
