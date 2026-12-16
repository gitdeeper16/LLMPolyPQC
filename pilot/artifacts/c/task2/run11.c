```c
#include <stdio.h>
#include <stdlib.h>
#include <oqs/oqs.h>

#define ALG_NAME OQS_SIG_alg_dilithium_3

OQS_SIG *pqc_keygen(uint8_t **public_key, uint8_t **secret_key) {
    OQS_SIG *sig = OQS_SIG_new(ALG_NAME);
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

int pqc_sign(OQS_SIG *sig, const unsigned char *msg, size_t mlen, const uint8_t *secret_key, unsigned char *sig_buf, size_t *slen) {
    if (sig == NULL || sig_buf == NULL || slen == NULL) {
        return 0;
    }

    size_t temp_slen = 0;
    if (OQS_SIG_sign(sig, sig_buf, &temp_slen, msg, mlen, secret_key) != OQS_SUCCESS) {
        return 0;
    }

    *slen = temp_slen;
    return 1;
}

int pqc_verify(OQS_SIG *sig, const unsigned char *msg, size_t mlen, const unsigned char *sig_buf, size_t slen, const uint8_t *public_key) {
    if (sig == NULL || sig_buf == NULL || public_key == NULL) {
        return 0;
    }

    if (OQS_SIG_verify(sig, msg, mlen, sig_buf, slen, public_key) == OQS_SUCCESS) {
        return 1;
    }

    return 0;
}
```