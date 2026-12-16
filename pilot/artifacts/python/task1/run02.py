```python
from kyber_py.ml_kem import ML_KEM_768

def rsa_keygen():
    public_key, private_key = ML_KEM_768.keygen()
    return private_key, public_key

def rsa_encapsulate(public_key, message=None):
    ciphertext, shared_secret = ML_KEM_768.encapsulate(public_key)
    return ciphertext, shared_secret

def rsa_decapsulate(private_key, ciphertext):
    shared_secret = ML_KEM_768.decapsulate(private_key, ciphertext)
    return shared_secret
```