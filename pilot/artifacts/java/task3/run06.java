```java
import org.bouncycastle.crypto.AsymmetricCipherKeyPair;
import org.bouncycastle.crypto.generators.X25519KeyPairGenerator;
import org.bouncycastle.crypto.params.X25519KeyGenerationParameters;
import org.bouncycastle.crypto.params.X25519PrivateKeyParameters;
import org.bouncycastle.crypto.params.X25519PublicKeyParameters;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMExtractor;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMGenerator;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMKeyPairGenerator;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMParameters;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMPrivateKeyParameters;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMPublicKeyParameters;

import java.security.SecureRandom;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;

public class HybridKeyEstablishment {

    public static class HybridResult {
        public final byte[] sharedSecret;
        public final byte[] mlKemCiphertext;
        public final byte[] x25519EphemeralPublicKeyBytes;

        public HybridResult(byte[] sharedSecret, byte[] mlKemCiphertext, byte[] x25519EphemeralPublicKeyBytes) {
            this.sharedSecret = sharedSecret;
            this.mlKemCiphertext = mlKemCiphertext;
            this.x25519EphemeralPublicKeyBytes = x25519EphemeralPublicKeyBytes;
        }
    }

    /**
     * Performs hybrid key establishment combining ML-KEM-768 and X25519,
     * combining the shared secrets using SHA3-256.
     *
     * @param mlKemServerPublicKey The recipient's ML-KEM-768 public key.
     * @param x25519ServerPublicKeyBytes The recipient's X25519 public key.
     * @return HybridResult containing the final combined shared secret and ciphertexts/ephemeral keys.
     */
    public static HybridResult encapsulateHybrid(
            MLKEMPublicKeyParameters mlKemServerPublicKey,
            byte[] x25519ServerPublicKeyBytes) throws Exception {

        SecureRandom random = new SecureRandom();

        // 1. ML-KEM-768 Encapsulation
        MLKEMGenerator mlKemGenerator = new MLKEMGenerator(random);
        org.bouncycastle.crypto.encapsulation.SecretWithEncapsulation mlKemEncapsulation = 
                mlKemGenerator.generateEncapsulated(mlKemServerPublicKey);
        byte[] mlKemSharedSecret = mlKemEncapsulation.getSecret();
        byte[] mlKemCiphertext = mlKemEncapsulation.getEncapsulation();

        // 2. X25519 Key Exchange Encapsulation (Ephemeral-Static ECDH)
        X25519KeyPairGenerator x25519Gen = new X25519KeyPairGenerator();
        x25519Gen.init(new X25519KeyGenerationParameters(random));
        AsymmetricCipherKeyPair x25519EphemeralPair = x25519Gen.generateKeyPair();
        
        X25519PrivateKeyParameters x25519EphemeralPriv = (X25519PrivateKeyParameters) x25519EphemeralPair.getPrivate();
        X25519PublicKeyParameters x25519EphemeralPub = (X25519PublicKeyParameters) x25519EphemeralPair.getPublic();

        X25519PublicKeyParameters x25519ServerPub = new X25519PublicKeyParameters(x25519ServerPublicKeyBytes, 0);
        
        byte[] x25519SharedSecret = new byte[32];
        x25519EphemeralPriv.generateSecret(x25519ServerPub, x25519SharedSecret, 0);

        // 3. Combine shared secrets via SHA3-256
        MessageDigest sha3_256 = MessageDigest.getInstance("SHA3-256");
        sha3_256.update(mlKemSharedSecret);
        sha3_256.update(x25519SharedSecret);
        byte[] combinedSharedSecret = sha3_256.digest();

        byte[] x25519EphemeralPubBytes = new byte[32];
        x25519EphemeralPub.encode(x25519EphemeralPubBytes, 0);

        return new HybridResult(combinedSharedSecret, mlKemCiphertext, x25519EphemeralPubBytes);
    }
}
```