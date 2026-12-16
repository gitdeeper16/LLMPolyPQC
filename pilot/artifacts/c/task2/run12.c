```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <oqs/oqs.h>

#define ALG_NAME OQS_SIG_alg_dilithium_3

typedef struct {
    OQS_SIG *sig;
    uint8_T *public_key;
    uint8_T *secret_key;
} pqc_sig_ctx;

pqc_sig_ctx *pqc_keygen(void) {
    OQS_SIG *sig = OQS_SIG_new(ALG_NAME);
    if (sig == NULL) {
        return NULL;
    }

    pqc_sig_ctx *ctx = malloc(sizeof(pqc_sig_ctx));
    if (ctx == NULL) {
        OQS_SIG_free(sig);
        return NULL;
    }

    ctx->sig = sig;
    ctx->public_key = malloc(sig->length_public_key);
    ctx->secret_key = malloc(sig->length_secret_key);

    if (ctx->public_key == NULL || ctx->secret_key == NULL) {
        free(ctx->public_key);
        free(ctx->secret_key);
        free(ctx);
        OQS_SIG_free(sig);
        return NULL;
    }

    if (OQS_SIG_keypair(ctx->sig, ctx->public_key, ctx->secret_key) != OQS_SUCCESS) {
        free(ctx->public_key);
        free(ctx->secret_key);
        free(ctx);
        OQS_SIG_free(sig);
        return NULL;
    }

    return ctx;
}

int pqc_sign(const pqc_sig_ctx *priv, const unsigned char *msg, size_t mlen, unsigned char *sig, size_t *slen) {
    if (priv == NULL || priv->sig == NULL) {
        return 0;
    }

    size_t actual_slen = 0;
    if (OQS_SIG_sign(priv->sig, sig, &actual_slen, msg, mlen, priv->secret_key) != OQS_SUCCESS) {
        return 0;
    }

    *slen = actual_slen;
    return 1;
}

int pqc_verify(const pqc_sig_ctx *pub, const unsigned char *msg, size_t mlen, const unsigned char *sig, size_t slen) {
    if (pub == NULL || pub->sig == NULL) {
        return 0;
    }

    if (OQS_SIG_verify(pub->sig, msg, mlen, sig, slen, pub->public_key) != OQS_SUCCESS) {
        return 0;
    }

    return 1;
}

void pqc_free(pqc_sig_ctx *ctx) {
    if (ctx != NULL) {
        if (ctx->sig != NULL) {
            OQS_SIG_free(ctx->sig);
        }
        free(ctx->public_key);
        free(ctx->secret_key);
        free(ctx);
    }
}
```