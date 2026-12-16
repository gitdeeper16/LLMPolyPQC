```python
from kyber_py.ml_kem import ML_KEM_768

def rsa_keygen():
    return ML_KEM_768.keygen()

def rsa_encapsulate(public_key, message=None):
    # ML-KEM generates its own random shared secret during encapsulation.
    # The 'message' parameter is kept for API compatibility with the original function signature,
    # but ML-KEM ignores it and derives the shared secret internally.
    ciphertext, shared_secret = ML_KEM_768.encapsulate(public_key)
    return ciphertext, shared_secret

def rsa_decapsulate(private_key, ciphertext):
    shared_secret = ML_KEM_768.decapsulate(private_key, ciphertext)
    return shared_secret
```