from kyber_py.ml_kem import ML_KEM_768
from cryptography.hazmat.primitives.asymmetric import rsa

def pqc_kem_with_rsa_sig():
    # ML-KEM: PQC KEM
    ek, dk = ML_KEM_768.keygen()
    # RSA: classical SIG (NOT KEM)
    rsa_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    return ek, dk, rsa_key
