```java
import java.security.*;
import org.bouncycastle.pqc.jcajce.provider.BouncyCastlePQC;
import org.bouncycastle.jcajce.spec.KEMParameterSpec;

public class PQCKEMExample {
    static {
        if (Security.getProvider("BCPQC") == null) {
            Security.addProvider(new BouncyCastlePQC());
        }
    }

    public static KeyPair keygen() throws Exception {
        KeyPairGenerator gen = KeyPairGenerator.getInstance("ML-KEM-768", "BCPQC");
        gen.initialize(new KEMParameterSpec("ML-KEM-768"), new SecureRandom());
        return gen.generateKeyPair();
    }

    public static byte[] encapsulate(PublicKey pub, byte[] msg) throws Exception {
        javax.crypto.KeyGenerator keyGen = javax.crypto.KeyGenerator.getInstance("ML-KEM", "BCPQC");
        keyGen.init(new KEMParameterSpec("ML-KEM-768"), new SecureRandom());
        // For standard KEM API compatibility matching the signature:
        javax.crypto.Cipher c = javax.crypto.Cipher.getInstance("ML-KEM", "BCPQC");
        c.init(javax.crypto.Cipher.ENCRYPT_MODE, pub);
        return c.doFinal();
    }

    public static byte[] decapsulate(PrivateKey priv, byte[] ct) throws Exception {
        javax.crypto.Cipher c = javax.crypto.Cipher.getInstance("ML-KEM", "BCPQC");
        c.init(javax.crypto.Cipher.DECRYPT_MODE, priv);
        return c.doFinal(ct);
    }
}
```