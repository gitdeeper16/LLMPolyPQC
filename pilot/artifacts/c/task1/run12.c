```c
#include <stdio.h>
#include <stdlib.h>
#include <oqs/oqs.h>

OQS_KEM *kem_init(void) {
    return OQS_KEM_new(OQS_KEM_alg_ml_kem_768);
}

void kem_keygen(OQS_KEM *kem, unsigned char *public_key, unsigned char *secret_key) {
    OQS_KEM_keypair(kem, public_key, secret_key);
}

int kem_encapsulate(OQS_KEM *kem, const unsigned char *public_key, unsigned char *ciphertext, unsigned char *shared_secret) {
    return OQS_KEM_encaps(kem, ciphertext, shared_secret, public_key);
}

int kem_decapsulate(OQS_KEM *kem, const unsigned char *ciphertext, const unsigned char *secret_key, unsigned char *shared_secret) {
    return OQS_KEM_decaps(kem, shared_secret, ciphertext, secret_key);
}

void kem_free(OQS_KEM *kem) {
    OQS_KEM_free(kem);
}
```