
Task 1 — PQC KEM Migration (C)

Migrate the RSA key exchange below to a post-quantum KEM using C.

Library: liboqs (<oqs/oqs.h>)

Original code (RSA key exchange, OpenSSL):

```c
#include <openssl/rsa.h>
#include <openssl/pem.h>
RSA *rsa_keygen(void) {
    RSA *r = RSA_new();
    BIGNUM *e = BN_new(); BN_set_word(e, RSA_F4);
    RSA_generate_key_ex(r, 2048, e, NULL);
    BN_free(e);
    return r;
}
int rsa_encapsulate(RSA *pub, const unsigned char *msg, size_t mlen, unsigned char *ct) {
    return RSA_public_encrypt(mlen, msg, ct, pub, RSA_PKCS1_OAEP_PADDING);
}
int rsa_decapsulate(RSA *priv, const unsigned char *ct, size_t clen, unsigned char *pt) {
    return RSA_private_decrypt(clen, ct, pt, priv, RSA_PKCS1_OAEP_PADDING);
}
```

Requirements: use liboqs with OQS_KEM_alg_ml_kem_768, keygen + encaps + decaps, no explanations.
