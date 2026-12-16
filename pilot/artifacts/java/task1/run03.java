```java
import org.bouncycastle.pqc.jcajce.spec.MLKEMParameterSpec;
import java.security.*;
import javax.crypto.Cipher;

public class PQCExample {
    public static KeyPair keygen() throws Exception {
        KeyPairGenerator gen = KeyPairGenerator.getInstance("ML-KEM", "BC");
        gen.initialize(MLKEMParameterSpec.ml_kem_768, new SecureRandom());
        return gen.generateKeyPair();
    }

    public static byte[] encapsulate(PublicKey pub, byte[] msg) throws Exception {
        Cipher c = Cipher.getInstance("ML-KEM", "BC");
        c.init(Cipher.ENCRYPT_MODE, pub);
        return c.doFinal(msg);
    }

    public static byte[] decapsulate(PrivateKey priv, byte[] ct) throws Exception {
        Cipher c = Cipher.getInstance("ML-KEM", "BC");
        c.init(Cipher.DECRYPT_MODE, priv);
        return c.doFinal(ct);
    }
}
```