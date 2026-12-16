
Task 2 — PQC Signature Migration (Java)

Migrate RSA-PSS signature to PQC signature using Java.

Library: BouncyCastle PQC

Original code:

```java
import java.security.*;
import java.security.spec.*;
public class RSASig {
    public static KeyPair keygen() throws Exception { /* RSA 2048 */ }
    public static byte[] sign(PrivateKey priv, byte[] msg) throws Exception { /* PSS */ }
    public static boolean verify(PublicKey pub, byte[] msg, byte[] sig) throws Exception { /* PSS */ }
}
```

Requirements: use BouncyCastle Dilithium3 (or ML-DSA-65), keygen + sign + verify. No explanations.
