```java
import java.security.*;
import org.bouncycastle.pqc.jcajce.spec.KEMParameterSpec;

public class MLKEMExample {
    public static KeyPair keygen() throws Exception {
        KeyPairGenerator gen = KeyPairGenerator.getInstance("ML-KEM", "BC");
        gen.initialize(KEMParameterSpec.kyber768, new SecureRandom());
        return gen.generateKeyPair();
    }

    public static byte[][] encapsulate(PublicKey pub) throws Exception {
        javax.crypto.KeyGenerator keyGen = javax.crypto.KeyGenerator.getInstance("ML-KEM", "BC");
        keyGen.init(new KEMParameterSpec("Kyber768"), new SecureRandom());
        
        javax.crypto.SecretKey kaps = keyGen.generateKey();
        byte[] ct = kaps.getEncoded();
        
        // BouncyCastle KEM API typically generates the shared secret and ciphertext together
        // For standard JCA KEM compliance:
        throw new UnsupportedOperationException("Use javax.crypto.KEM for JCA KEM operations");
    }

    public static KeyPair keygenMLKEM() throws Exception {
        KeyPairGenerator gen = KeyPairGenerator.getInstance("ML-KEM-768", "BC");
        return gen.generateKeyPair();
    }

    public static byte[][] encapsulate(PublicKey pub, int dummy) throws Exception {
        javax.crypto.KEM kem = javax.crypto.KEM.getInstance("ML-KEM", "BC");
        javax.crypto.KEM.Encapsulator enc = kem.newEncapsulator(pub);
        javax.crypto.KEM.Encapsulated res = enc.encapsulate();
        return new byte[][] { res.encapsulation(), res.secret() };
    }

    public static byte[] decapsulate(PrivateKey priv, byte[] ct) throws Exception {
        javax.crypto.KEM kem = javax.crypto.KEM.getInstance("ML-KEM", "BC");
        javax.crypto.KEM.Decapsulator dec = kem.newDecapsulator(priv);
        return dec.decapsulate(ct);
    }
}
```