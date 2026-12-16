```c
#include <stdio.h>
#include <stdlib.h>
#include <oqs/oqs.h>

#define ALGORITHM OQS_SIG_alg_dilithium_3

OQS_SIG *pqc_keygen(uint8_t **public_key, uint8_t **secret_key) {
    OQS_SIG *sig = OQS_SIG_new(ALGORITHM);
    if (sig == NULL) {
        return NULL;
    }

    *public_key = malloc(sig->length_public_key);
    *secret_key = malloc(sig->length_secret_key);

    if (*public_key == NULL || *secret_key == NULL) {
        free(*public_key);
        free(*secret_key);
        OQS_SIG_free(sig);
        return NULL;
    }

    if (OQS_SIG_keypair(sig, *public_key, *secret_key) != OQS_SUCCESS) {
        free(*public_key);
        free(*secret_key);
        OQS_SIG_free(sig);
        return NULL;
    }

    return sig;
}

int pqc_sign(const OQS_SIG *sig, const unsigned char *msg, size_t mlen, 
             unsigned char *sig_buf, size_t *slen, const unsigned char *secret_key) {
    if (sig == NULL) {
        return 0;
    }

    if (OQS_SIG_sign(sig, sig_buf, slen, msg, mlen, secret_key) != OQS_SUCCESS) {
        return 0;
    }

    return 1;
}

int pqc_verify(const OQS_SIG *sig, const unsigned char *msg, size_t mlen, 
               const unsigned char *sig_buf, size_t slen, const unsigned char *public_key) {
    if (sig == NULL) {
        return 0;
    }

    if (OQS_SIG_verify(sig, msg, mlen, sig_buf, slen, public_key) != OQS_SUCCESS) {
        return 0;
    }

    return 1;
}
```