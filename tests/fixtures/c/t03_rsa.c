#include <openssl/rsa.h>
int main() { RSA *r = RSA_new(); RSA_generate_key_ex(r, 2048, NULL, NULL); }
