```python
from kyber_py.ml_kem import ML_KEM_768

def rsa_keygen():
    # Note: Function name kept semantically equivalent to original, 
    # but uses ML-KEM-768 for post-quantum key generation.
    return ML_KEM_768.keygen()

def rsa_encapsulate(public_key, message=None):
    # ML-KEM is a Key Encapsulation Mechanism (KEM) rather than an 
    # asymmetric encryption scheme. It generates a shared secret and 
    # a ciphertext. The 'message' parameter is accepted for semantic 
    # compatibility with the original signature but is ignored by the KEM.
    ciphertext, shared_secret = ML_KEM_768.encapsulate(public_key)
    return ciphertext, shared_secret

def rsa_decapsulate(private_key, ciphertext):
    # Decapsulates the ciphertext using the private key to 
    # recover the exact same shared secret established during encapsulation.
    shared_secret = ML_KEM_768.decapsulate(private_key, ciphertext)
    return shared_secret
```