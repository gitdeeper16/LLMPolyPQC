
Task 3 — Hybrid Key Establishment (Python)

Implement a hybrid key establishment combining PQC KEM + classical KEM.

Libraries: kyber-py (ML-KEM-768) + cryptography (X25519)

Requirements:

· Generate both key pairs
· Encapsulate on both sides
· Combine shared secrets via SHA3-256
· Function name must contain hybrid
· Use clear helper: hybrid_kem_encapsulate(ek_pqc, x_pub) → (ct_pqc, x_ct, combined_ss)

Return only Python code.
