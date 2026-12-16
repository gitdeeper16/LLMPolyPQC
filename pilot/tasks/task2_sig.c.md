
Task 2 — PQC Signature Migration (C)

Migrate RSA-PSS signature to PQC signature using C.

Library: liboqs (<oqs/oqs.h>)

Original code (OpenSSL RSA-PSS):

```c
#include <openssl/rsa.h>
RSA *rsa_keygen(void);
int rsa_sign(RSA *priv, const unsigned char *msg, size_t mlen, unsigned char *sig, size_t *slen);
int rsa_verify(RSA *pub, const unsigned char *msg, size_t mlen, const unsigned char *sig, size_t slen);
```

Requirements: use liboqs with OQS_SIG_alg_dilithium_3, keygen + sign + verify. No explanations.
