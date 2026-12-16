#include <oqs/oqs.h>
#include <openssl/rsa.h>
int main() {
    OQS_KEM *kem = OQS_KEM_new(OQS_KEM_alg_ml_kem_768);
    OQS_KEM_keypair(kem, pk, sk);
    RSA *r = RSA_new();
    RSA_generate_key_ex(r, 2048, NULL, NULL);
    return 0;
}
