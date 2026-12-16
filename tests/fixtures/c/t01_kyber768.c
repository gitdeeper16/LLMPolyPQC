#include <oqs/oqs.h>
int main() {
    OQS_KEM *kem = OQS_KEM_new(OQS_KEM_alg_kyber_768);
    uint8_t *pk = malloc(kem->length_public_key);
    uint8_t *sk = malloc(kem->length_secret_key);
    OQS_KEM_keypair(kem, pk, sk);
    return 0;
}
