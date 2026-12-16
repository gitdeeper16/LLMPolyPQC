#include <oqs/oqs.h>
int main() {
    OQS_KEM *k1 = OQS_KEM_new(OQS_KEM_alg_kyber_768);
    OQS_KEM *k2 = OQS_KEM_new(OQS_KEM_alg_x25519);
    OQS_KEM_keypair(k1, pk, sk);
}
