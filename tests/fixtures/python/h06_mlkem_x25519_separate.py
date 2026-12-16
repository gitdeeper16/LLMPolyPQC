from kyber_py.ml_kem import ML_KEM_768
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey

def part_a():
    # Only PQC KEM
    ek, dk = ML_KEM_768.keygen()
    return ek, dk

def part_b():
    # Only classical KEM (separate function, no combination)
    priv = X25519PrivateKey.generate()
    return priv
