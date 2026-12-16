```java
import org.bouncycastle.crypto.AsymmetricCipherKeyPair;
import org.bouncycastle.crypto.generators.X25519KeyPairGenerator;
import org.bouncycastle.crypto.params.X25519KeyGenerationParameters;
import org.bouncycastle.crypto.params.X25519PrivateKeyParameters;
import org.bouncycastle.crypto.params.X25519PublicKeyParameters;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMKeyPairGenerator;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMKeyGenerationParameters;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMParameters;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMPrivateKeyParameters;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMPublicKeyParameters;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMExtractor;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMGenerator;

import java.security.SecureRandom;
import java.security.MessageDigest;
import java.util.Arrays;

public class HybridKeyEstablishment {

    public static class HybridResult {
        public final byte[] clientCiphertext; // ML-KEM ciphertext + X25519 public key
        public final byte[] sharedSecret;

        public HybridResult(byte[] clientCiphertext, byte[] sharedSecret) {
            this.clientCiphertext = clientCiphertext;
            this.sharedSecret = sharedSecret;
        }
    }

    /**
     * Performs the hybrid key establishment combining ML-KEM-768 and X25519,
     * combining the resulting shared secrets via SHA3-256.
     */
    public static HybridResult performHybridKeyExchange() throws Exception {
        SecureRandom random = new SecureRandom();

        // 1. Generate ML-KEM-768 Key Pair
        MLKEMKeyPairGenerator mlKemGen = new MLKEMKeyPairGenerator();
        mlKemGen.init(new MLKEMKeyGenerationParameters(random, MLKEMParameters.ml_kem_768));
        AsymmetricCipherKeyPair mlKemServerKeyPair = mlKemGen.generateKeyPair();
        MLKEMPublicKeyParameters mlKemPubKey = (MLKEMPublicKeyParameters) mlKemServerKeyPair.getPublic();
        MLKEMPrivateKeyParameters mlKemPrivKey = (MLKEMPrivateKeyParameters) mlKemServerKeyPair.getPrivate();

        // 2. Generate X25519 Key Pair (Classical)
        X25519KeyPairGenerator x25519Gen = new X25519KeyPairGenerator();
        x25519Gen.init(new X25519KeyGenerationParameters(random));
        AsymmetricCipherKeyPair x25519ServerKeyPair = x25519Gen.generateKeyPair();
        X25519PublicKeyParameters x25519ServerPubKey = (X25519PublicKeyParameters) x25519ServerKeyPair.getPublic();
        X25519PrivateKeyParameters x25519ServerPrivKey = (X25519PrivateKeyParameters) x25519ServerKeyPair.getPrivate();

        // --- CLIENT SIDE (Encapsulation) ---

        // Client generates ephemeral X25519 key pair for this session
        AsymmetricCipherKeyPair x25519ClientKeyPair = x25519Gen.generateKeyPair();
        X25519PublicKeyParameters x25519ClientPubKey = (X25519PublicKeyParameters) x25519ClientKeyPair.getPublic();
        X25519PrivateKeyParameters x25519ClientPrivKey = (X25519PrivateKeyParameters) x25519ClientKeyPair.getPrivate();

        // Client computes X25519 shared secret
        byte[] x25519ClientSharedSecret = new byte[32];
        x25519ClientPrivKey.generateSecret(x25519ServerPubKey, x25519ClientSharedSecret, 0);

        // Client encapsulates to get ML-KEM shared secret and ciphertext
        MLKEMGenerator mlKemEncapsulator = new MLKEMGenerator(random);
        org.bouncycastle.crypto.SecretWithEncapsulation mlKemEncaps = mlKemEncapsulator.generateEncapsulated(mlKemPubKey);
        byte[] mlKemClientSharedSecret = mlKemEncaps.getSecret();
        byte[] mlKemCiphertext = mlKemEncaps.getEncapsulation();

        // Combine client shared secrets using SHA3-256
        byte[] clientCombinedSecret = hashCombine(mlKemClientSharedSecret, x25519ClientSharedSecret);

        // --- SERVER SIDE (Decapsulation) ---

        // Server computes X25519 shared secret using client's ephemeral public key
        byte[] x25519ServerSharedSecret = new byte[32];
        x25519ServerPrivKey.generateSecret(x25519ClientPubKey, x25519ServerSharedSecret, 0);

        // Server decapsulates ML-KEM ciphertext
        MLKEMExtractor mlKemDecapsulator = new MLKEMExtractor(mlKemPrivKey);
        byte[] mlKemServerSharedSecret = mlKemDecapsulator.extractSecret(mlKemCiphertext);

        // Combine server shared secrets using SHA3-256
        byte[] serverCombinedSecret = hashCombine(mlKemServerSharedSecret, x25519ServerSharedSecret);

        // Verify both sides derived the exact same shared secret
        if (!Arrays.equals(clientCombinedSecret, serverCombinedSecret)) {
            throw new IllegalStateException("Hybrid shared secrets do not match!");
        }

        // Package client ciphertext (ML-KEM ciphertext || X25519 ephemeral public key)
        byte[] x25519ClientPubBytes = new byte[32];
        x25519ClientPubKey.encode(x25519ClientPubBytes, 0);

        byte[] combinedCiphertext = new byte[mlKemCiphertext.length + x25519ClientPubBytes.length];
        System.arraycopy(mlKemCiphertext, 0, combinedCiphertext, 0, mlKemCiphertext.length);
        System.arraycopy(x25519ClientPubBytes, 0, combinedCiphertext, mlKemCiphertext.length, x25519ClientPubBytes.length);

        return new HybridResult(combinedCiphertext, serverCombinedSecret);
    }

    private static byte[] hashCombine(byte[] secret1, byte[] secret2) throws Exception {
        MessageDigest digest = MessageDigest.getInstance("SHA3-256");
        digest.update(secret1);
        digest.update(secret2);
        return digest.digest();
    }
}
```