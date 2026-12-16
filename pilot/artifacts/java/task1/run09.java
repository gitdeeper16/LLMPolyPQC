```java
import org.bouncycastle.pqc.jcajce.spec.KEMParameterSpec;
import java.security.*;
import javax.crypto.Cipher;

public class MLKEMExample {
    public static KeyPair keygen() throws Exception {
        KeyPairGenerator gen = KeyPairGenerator.getInstance("ML-KEM-768", "BC");
        return gen.generateKeyPair();
    }

    public static byte[] encapsulate(PublicKey pub, byte[] msg) throws Exception {
        Cipher c = Cipher.getInstance("ML-KEM", "BC");
        c.init(Cipher.WRAP_MODE, pub, new KEMParameterSpec("AES"));
        return c.wrap(new javax.crypto.spec.SecretKeySpec(msg, "AES"));
    }

    public static byte[] decapsulate(PrivateKey priv, byte[] ct) throws Exception {
        Cipher c = Cipher.getInstance("ML-KEM", "BC");
        c.init(Cipher.UNWRAP_MODE, priv, new KEMParameterSpec("AES"));
        Key key = c.unwrap(ct, "AES", Cipher.SECRET_KEY);
        return key.getEncoded();
    }
}
```