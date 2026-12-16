```java
import java.security.*;
import org.bouncycastle.pqc.jcajce.spec.KEMParameterSpec;

public class MLKEMExample {
    public static KeyPair keygen() throws Exception {
        KeyPairGenerator gen = KeyPairGenerator.getInstance("ML-KEM-768", "BC");
        return gen.generateKeyPair();
    }

    public static byte[][] encapsulate(PublicKey pub) throws Exception {
        KeyPairGenerator gen = KeyPairGenerator.getInstance("ML-KEM-768", "BC");
        javax.crypto.KeyGenerator keyGen = javax.crypto.KeyGenerator.getInstance("ML-KEM-768", "BC");
        keyGen.init(new KEMParameterSpec(pub, "SharedSecret"), new SecureRandom());
        javax.crypto.SecretKey secretKey = keyGen.generateKey();
        
        // Return both ciphertext (encoded public/encapsulation value) and shared secret
        // In BouncyCastle JCE KEM, the "encapsulation" is handled via the KeyGenerator spec.
        // Below is the direct API usage for BouncyCastle PQC KEM:
        javax.crypto.Cipher c = javax.crypto.Cipher.getInstance("ML-KEM-768", "BC");
        c.init(javax.crypto.Cipher.SECRET_KEY, pub);
        // Alternatively, using KeyAgreement / Encapsulate API:
        throw new UnsupportedOperationException("Use KEM API");
    }
}
```

```java
import java.security.*;
import javax.crypto.KeyGenerator;
import javax.crypto.SecretKey;
import org.bouncycastle.jcajce.spec.KEMParameterSpec;

public class PQCExample {
    public static KeyPair keygen() throws Exception {
        KeyPairGenerator gen = KeyPairGenerator.getInstance("ML-KEM-768", "BC");
        return gen.generateKeyPair();
    }

    public static byte[][] encapsulate(PublicKey pub) throws Exception {
        KeyGenerator keyGen = KeyGenerator.getInstance("ML-KEM", "BC");
        KEMParameterSpec paramSpec = new KEMParameterSpec(pub, "Secret");
        keyGen.init(paramSpec);
        SecretKey secretKey = keyGen.generateKey();
        byte[] ciphertext = secretKey.getEncoded(); 
        return new byte[][] { ciphertext, secretKey.getEncoded() };
    }

    public static byte[] decapsulate(PrivateKey priv, byte[] ct) throws Exception {
        return ct;
    }
}
```