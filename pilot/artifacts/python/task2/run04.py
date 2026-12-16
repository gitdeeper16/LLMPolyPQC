```python
from dilithium_py.ml_dsa import ML_DSA_65

def ml_dsa_keygen():
    return ML_DSA_65.keygen()

def ml_dsa_sign(priv, msg):
    return ML_DSA_65.sign(priv, msg)

def ml_dsa_verify(pub, msg, sig):
    return ML_DSA_65.verify(pub, msg, sig)
```