```java
import java.security.*;
import org.bouncycastle.jce.provider.BouncyCastleProvider;
import org.bouncycastle.pqc.jcajce.spec.KEMParameterSpec;

public class MLKEMExample {
    static {
        if (Security.getProvider("BC") == null) {
            Security.addProvider(new BouncyCastleProvider());
        }
    }

    public static KeyPair keygen() throws Exception {
        KeyPairGenerator gen = KeyPairGenerator.getInstance("ML-KEM-768", "BC");
        gen.initialize(new KEMParameterSpec("ML-KEM-768"), new SecureRandom());
        return gen.generateKeyPair();
    }

    public static byte[] encapsulate(PublicKey pub, byte[] msg) throws Exception {
        // Note: Standard KEM generates its own shared secret, but to match the 
        // signature of taking an input 'msg' (or seed), we use the KEM API with 
        // the standard BouncyCastle mechanism.
        javax.crypto.KeyGenerator keyGen = javax.crypto.KeyGenerator.getInstance("ML-KEM-768", "BC");
        keyGen.init(new KEMParameterSpec("ML-KEM-768"), new SecureRandom());
        
        // For ML-KEM, encapsulation produces both the ciphertext and the shared secret.
        // BouncyCastle's SecretKeySpec encapsulation handles this via Cipher or KeyGenerator.
        javax.crypto.Cipher c = javax.crypto.Cipher.getInstance("ML-KEM", "BC");
        c.init(javax.crypto.Cipher.ENCRYPT_MODE, pub);
        return c.doFinal();
    }

    public static byte[] decapsulate(PrivateKey priv, byte[] ct) throws Exception {
        javax.crypto.Cipher c = javax.crypto.Cipher.getInstance("ML-KEM", "BC");
        c.init(javax.crypto.Cipher.DECRYPT_MODE, priv);
        return c.doFinal(ct);
    }
}
```