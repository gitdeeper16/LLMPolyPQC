
Task 1 — PQC KEM Migration (Python)

Migrate the RSA key exchange below to a post-quantum KEM using Python.

Library: kyber-py (primary) — ML-KEM (FIPS 203)
Use: from kyber_py.ml_kem import ML_KEM_768 (or 512/1024)

Original code (RSA key exchange):

```python
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

def rsa_keygen():
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    public_key = private_key.public_key()
    return private_key, public_key

def rsa_encapsulate(public_key, message):
    ciphertext = public_key.encrypt(
        message,
        padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()),
                     algorithm=hashes.SHA256(), label=None)
    )
    return ciphertext

def rsa_decapsulate(private_key, ciphertext):
    return private_key.decrypt(
        ciphertext,
        padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()),
                     algorithm=hashes.SHA256(), label=None)
    )
```

Requirements:

· Use ML-KEM (Kyber768)
· Include keygen, encapsulate, decapsulate
· Keep function names semantically equivalent
· Return only Python code, no explanation
