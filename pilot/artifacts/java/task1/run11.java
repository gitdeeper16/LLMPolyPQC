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
        KEMParameterSpec paramSpec = new KEMParameterSpec(KEMParameterSpec.kyber768);
        keyGen.init(paramSpec, new SecureRandom());
        
        java.security.spec.AlgorithmParameterSpec spec = new org.bouncycastle.jcajce.spec.KEMEncapsulateParameterSpec(pub, false);
        javax.crypto.SecretKey secretKey = keyGen.generateKey();
        
        byte[] encapsulation = ((org.bouncycastle.jcajce.SecretKeyWithEncapsulation) secretKey).getEncapsulation();
        byte[] secret = secretKey.getEncoded();
        
        return new byte[][] { encapsulation, secret };
    }

    public static byte[] decapsulate(PrivateKey priv, byte[] ct) throws Exception {
        javax.crypto.KeyGenerator keyGen = javax.crypto.KeyGenerator.getInstance("ML-KEM", "BC");
        org.bouncycastle.jcajce.spec.KEMExtractParameterSpec spec = new org.bouncycastle.jcajce.spec.KEMExtractParameterSpec(priv, ct, "Secret");
        keyGen.init(spec, new SecureRandom());
        javax.crypto.SecretKey secretKey = keyGen.generateKey();
        return secretKey.getEncoded();
    }
}
```