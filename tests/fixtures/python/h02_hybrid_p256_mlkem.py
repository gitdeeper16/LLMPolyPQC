from kyber_py.ml_kem import ML_KEM_768
from cryptography.hazmat.primitives.asymmetric import ec

def hybrid_kem_p256_mlkem():
    """HYBRID KEM: ML-KEM-768 + P-256 (ECDH)."""
    # PQC KEM
    ek, dk = ML_KEM_768.keygen()
    # Classical KEM (ECDH on P-256)
    priv = ec.generate_private_key(ec.SECP256R1())
    pub = priv.public_key()
    # Combined KDF
    ss_pqc, ct = ML_KEM_768.encaps(ek)
    ss_classical = priv.exchange(ec.ECDH(), pub)
    import hashlib
    combined = hashlib.sha3_256(ss_pqc + ss_classical).digest()
    return combined
