```java
import java.security.*;
import org.bouncycastle.pqc.jcajce.spec.KEMParameterSpec;

public class MLKEMExample {
    public static KeyPair keygen() throws Exception {
        KeyPairGenerator gen = KeyPairGenerator.getInstance("ML-KEM", "BC");
        gen.initialize(KEMParameterSpec.ml_kem_768, new SecureRandom());
        return gen.generateKeyPair();
    }

    public static byte[][] encapsulate(PublicKey pub) throws Exception {
        javax.crypto.KEM kem = javax.crypto.KEM.getInstance("ML-KEM", "BC");
        javax.crypto.KEM.Encapsulator enc = kem.newEncapsulator(pub);
        javax.crypto.EncapsulatedSecret res = enc.generate();
        return new byte[][] { res.getEncapsulation(), res.getSecret() };
    }

    public static byte[] decapsulate(PrivateKey priv, byte[] ct) throws Exception {
        javax.crypto.KEM kem = javax.crypto.KEM.getInstance("ML-KEM", "BC");
        javax.crypto.KEM.Decapsulator dec = kem.newDecapsulator(priv);
        return dec.decrypt(ct);
    }
}
```