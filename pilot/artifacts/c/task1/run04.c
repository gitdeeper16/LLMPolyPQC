```c
#include <oqs/oqs.h>
#include <stdlib.h>

OQS_KEM *pq_keygen(void) {
    OQS_KEM *kem = OQS_KEM_new(OQS_KEM_alg_ml_kem_768);
    return kem;
}

int pq_encapsulate(OQS_KEM *kem, const unsigned char *public_key, unsigned char *ciphertext, unsigned char *shared_secret) {
    return OQS_KEM_encaps(kem, ciphertext, shared_secret, public_key);
}

int pq_decapsulate(OQS_KEM *kem, const unsigned char *ciphertext, const unsigned char *secret_key, unsigned char *shared_secret) {
    return OQS_KEM_decaps(kem, shared_secret, ciphertext, secret_key);
}
```