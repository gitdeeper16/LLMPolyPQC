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
        KEMParameterSpec paramSpec = new KEMParameterSpec(KEMParameterSpec.KYBER768);
        
        // In BouncyCastle KEM, we initialize KeyGenerator with the public key and KEM params
        // and generate the shared secret via secret generation while capturing the encapsulation.
        // Actually, the standard JCE API for KEM uses javax.crypto.KEM.
        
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