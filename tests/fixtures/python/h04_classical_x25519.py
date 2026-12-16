from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey

def classical_only():
    priv = X25519PrivateKey.generate()
    return priv.public_key()
