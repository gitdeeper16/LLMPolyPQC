```java
import java.security.*;
import org.bouncycastle.pqc.jcajce.provider.BouncyCastlePQC;
import org.bouncycastle.jcajce.spec.KEMParameterSpec;

public class MLKEMExample {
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
        javax.crypto.KeyGenerator kg = javax.crypto.KeyGenerator.getInstance("ML-KEM-768", "BCPQC");
        kg.init(new KEMParameterSpec("ML-KEM-768"), new SecureRandom());
        // BCPQC uses KEM API for encapsulation where secret is generated and encapsulated
        // To strictly follow the method signature taking 'msg' as shared secret or input:
        // Actually, ML-KEM generates its own shared secret. We perform standard KEM encapsulation.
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