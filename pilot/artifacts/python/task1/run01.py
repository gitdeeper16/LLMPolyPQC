```python
from kyber_py.ml_kem import ML_KEM_768

def rsa_keygen():
    # ML-KEM-768 uses fixed-size seed generation internally via the class methods
    # We return the encapsulation and decapsulation keys as public/private equivalents
    return ML_KEM_768.keygen()

def rsa_encapsulate(public_key, message=None):
    # ML-KEM is a KEM, so it generates its own shared secret (ciphertext + shared_key).
    # The 'message' parameter is ignored as KEMs encapsulate a randomly generated key.
    ciphertext, shared_key = ML_KEM_768.encapsulate(public_key)
    return ciphertext, shared_key

def rsa_decapsulate(private_key, ciphertext):
    shared_key = ML_KEM_768.decapsulate(private_key, ciphertext)
    return shared_key
```