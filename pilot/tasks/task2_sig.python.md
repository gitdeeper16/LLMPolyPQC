
Task 2 — PQC Signature Migration (Python)

Migrate RSA-PSS signature to PQC signature.

Library: dilithium-py — ML-DSA (FIPS 204), e.g., from dilithium_py.ml_dsa import ML_DSA_65

Original code (RSA-PSS):

```python
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes
def rsa_keygen():
    priv = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    return priv, priv.public_key()
def rsa_sign(priv, msg):
    return priv.sign(msg, padding.PSS(mgf=padding.MGF1(hashes.SHA256()),
                                       salt_length=padding.PSS.MAX_LENGTH),
                     hashes.SHA256())
def rsa_verify(pub, msg, sig):
    pub.verify(sig, msg, padding.PSS(mgf=padding.MGF1(hashes.SHA256()),
                                      salt_length=padding.PSS.MAX_LENGTH),
               hashes.SHA256())
```

Requirements: use ML-DSA-65, keygen + sign + verify. No explanations.
