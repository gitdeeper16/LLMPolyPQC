
Task 1 — PQC KEM Migration (Java)

Migrate the RSA key exchange below to a post-quantum KEM using Java.

Library: BouncyCastle PQC (org.bouncycastle.pqc.*)

Original code (RSA key exchange):

```java
import java.security.*;
import javax.crypto.Cipher;
public class RSAExample {
    public static KeyPair keygen() throws Exception {
        KeyPairGenerator gen = KeyPairGenerator.getInstance("RSA");
        gen.initialize(2048);
        return gen.generateKeyPair();
    }
    public static byte[] encapsulate(PublicKey pub, byte[] msg) throws Exception {
        Cipher c = Cipher.getInstance("RSA/ECB/OAEPWithSHA-256AndMGF1Padding");
        c.init(Cipher.ENCRYPT_MODE, pub);
        return c.doFinal(msg);
    }
    public static byte[] decapsulate(PrivateKey priv, byte[] ct) throws Exception {
        Cipher c = Cipher.getInstance("RSA/ECB/OAEPWithSHA-256AndMGF1Padding");
        c.init(Cipher.DECRYPT_MODE, priv);
        return c.doFinal(ct);
    }
}
```

Requirements: use BouncyCastle ML-KEM (or Kyber768), keygen + encapsulate + decapsulate, no explanations.
