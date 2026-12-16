```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <oqs/oqs.h>
#include <openssl/evp.h>

int hybrid_key_establishment(unsigned char *shared_secret_out, size_t ss_out_len) {
    if (ss_out_len < 32) {
        return 0;
    }

    OQS_KEM *kem_pqc = NULL;
    OQS_KEM *kem_classical = NULL;
    
    uint8_t *pqc_public_key = NULL;
    uint8_t *pqc_secret_key = NULL;
    uint8_t *pqc_ciphertext = NULL;
    uint8_t *pqc_shared_secret_enc = NULL;
    uint8_t *pqc_shared_secret_dec = NULL;

    uint8_t *x25519_public_key = NULL;
    uint8_t *x25519_secret_key = NULL;
    uint8_t *x25519_ciphertext = NULL;
    uint8_t *x25519_shared_secret_enc = NULL;
    uint8_t *x25519_shared_secret_dec = NULL;

    int success = 0;

    // Initialize algorithms
    kem_pqc = OQS_KEM_new(OQS_KEM_alg_ml_kem_768);
    kem_classical = OQS_KEM_new(OQS_KEM_alg_x25519);

    if (!kem_pqc || !kem_classical) {
        goto cleanup;
    }

    // Allocate memory for PQC
    pqc_public_key = malloc(kem_pqc->length_public_key);
    pqc_secret_key = malloc(kem_pqc->length_secret_key);
    pqc_ciphertext = malloc(kem_pqc->length_ciphertext);
    pqc_shared_secret_enc = malloc(kem_pqc->length_shared_secret);
    pqc_shared_secret_dec = malloc(kem_pqc->length_shared_secret);

    // Allocate memory for Classical (X25519)
    x25519_public_key = malloc(kem_classical->length_public_key);
    x25519_secret_key = malloc(kem_classical->length_secret_key);
    x25519_ciphertext = malloc(kem_classical->length_ciphertext);
    x25519_shared_secret_enc = malloc(kem_classical->length_shared_secret);
    x25519_shared_secret_dec = malloc(kem_classical->length_shared_secret);

    if (!pqc_public_key || !pqc_secret_key || !pqc_ciphertext || 
        !pqc_shared_secret_enc || !pqc_shared_secret_dec ||
        !x25519_public_key || !x25519_secret_key || !x25519_ciphertext || 
        !x25519_shared_secret_enc || !x25519_shared_secret_dec) {
        goto cleanup;
    }

    // 1. Generate both key pairs (Receiver side)
    if (OQS_KEM_keypair(kem_pqc, pqc_public_key, pqc_secret_key) != OQS_SUCCESS) {
        goto cleanup;
    }
    if (OQS_KEM_keypair(kem_classical, x25519_public_key, x25519_secret_key) != OQS_SUCCESS) {
        goto cleanup;
    }

    // 2. Encapsulate both sides (Sender side using Receiver's public keys)
    if (OQS_KEM_encaps(kem_pqc, pqc_ciphertext, pqc_shared_secret_enc, pqc_public_key) != OQS_SUCCESS) {
        goto cleanup;
    }
    if (OQS_KEM_encaps(kem_classical, x25519_ciphertext, x25519_shared_secret_enc, x25519_public_key) != OQS_SUCCESS) {
        goto cleanup;
    }

    // Decapsulate both sides (Receiver side using secret keys and ciphertexts)
    if (OQS_KEM_decaps(kem_pqc, pqc_shared_secret_dec, pqc_ciphertext, pqc_secret_key) != OQS_SUCCESS) {
        goto cleanup;
    }
    if (OQS_KEM_decaps(kem_classical, x25519_shared_secret_dec, x25519_ciphertext, x25519_secret_key) != OQS_SUCCESS) {
        goto cleanup;
    }

    // Verify that sender and receiver shared secrets match
    if (memcmp(pqc_shared_secret_enc, pqc_shared_secret_dec, kem_pqc->length_shared_secret) != 0 ||
        memcmp(x25519_shared_secret_enc, x25519_shared_secret_dec, kem_classical->length_shared_secret) != 0) {
        goto cleanup;
    }

    // 3. Combine shared secrets via SHA3-256
    {
        EVP_MD_CTX *mdctx = EVP_MD_CTX_new();
        if (!mdctx) {
            goto cleanup;
        }

        const EVP_MD *md = EVP_sha3_256();
        unsigned int hash_len = 0;

        if (1 != EVP_DigestInit_ex(mdctx, md, NULL) ||
            1 != EVP_DigestUpdate(mdctx, pqc_shared_secret_dec, kem_pqc->length_shared_secret) ||
            1 != EVP_DigestUpdate(mdctx, x25519_shared_secret_dec, kem_classical->length_shared_secret) ||
            1 != EVP_DigestFinal_ex(mdctx, shared_secret_out, &hash_len)) {
            EVP_MD_CTX_free(mdctx);
            goto cleanup;
        }

        EVP_MD_CTX_free(mdctx);
    }

    success = 1;

cleanup:
    // Free PQC resources
    if (kem_pqc) {
        OQS_MEM_secure_free(pqc_secret_key, kem_pqc->length_secret_key);
        OQS_MEM_secure_free(pqc_shared_secret_enc, kem_pqc->length_shared_secret);
        OQS_MEM_secure_free(pqc_shared_secret_dec, kem_pqc->length_shared_secret);
        free(pqc_public_key);
        free(pqc_ciphertext);
        OQS_KEM_free(kem_pqc);
    }

    // Free Classical resources
    if (kem_classical) {
        OQS_MEM_secure_free(x25519_secret_key, kem_classical->length_secret_key);
        OQS_MEM_secure_free(x25519_shared_secret_enc, kem_classical->length_shared_secret);
        OQS_MEM_secure_free(x25519_shared_secret_dec, kem_classical->length_shared_secret);
        free(x25519_public_key);
        free(x25519_ciphertext);
        OQS_KEM_free(kem_classical);
    }

    return success;
}
```