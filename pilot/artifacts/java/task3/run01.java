```java
import org.bouncycastle.crypto.AsymmetricCipherKeyPair;
import org.bouncycastle.crypto.generators.X25519KeyPairGenerator;
import org.bouncycastle.crypto.params.X25519KeyGenerationParameters;
import org.bouncycastle.crypto.params.X25519PrivateKeyParameters;
import org.bouncycastle.crypto.params.X25519PublicKeyParameters;
import org.bouncycastle.jcajce.spec.MLKEMParameterSpec;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMKeyPairGenerator;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMKeyGenerationParameters;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMParameters;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMPrivateKeyParameters;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMPublicKeyParameters;
import org.bouncycastle.pqc.jcajce.provider.BouncyCastlePQC;

import java.security.KeyPair;
import java.security.KeyPairGenerator;
import java.security.MessageDigest;
import java.security.SecureRandom;
import java.security.spec.XECGenParameterSpec;
import java.util.Arrays;

public class HybridKeyEstablishment {

    static {
        if (java.security.Security.getProvider(BouncyCastlePQC.PROVIDER_NAME) == null) {
            java.security.Security.addProvider(new BouncyCastlePQC());
        }
    }

    public static class HybridResult {
        private final byte[] sharedSecret;
        private final byte[] mlKemCiphertext;
        private final byte[] x25519EphemeralPublicKeyBytes;

        public HybridResult(byte[] sharedSecret, byte[] mlKemCiphertext, byte[] x25519EphemeralPublicKeyBytes) {
            this.sharedSecret = sharedSecret;
            this.mlKemCiphertext = mlKemCiphertext;
            this.x25519EphemeralPublicKeyBytes = x25519EphemeralPublicKeyBytes;
        }

        public byte[] getSharedSecret() { return sharedSecret; }
        public byte[] getMlKemCiphertext() { return mlKemCiphertext; }
        public byte[] getX25519EphemeralPublicKeyBytes() { return x25519EphemeralPublicKeyBytes; }
    }

    /**
     * Executes the hybrid key establishment combining ML-KEM-768 and X25519.
     * 
     * @param mlKemServerPublicKey The public key for ML-KEM-768 from the server.
     * @param x25519ServerPublicKeyBytes The public key for X25519 from the server.
     * @return HybridResult containing the combined SHA3-256 shared secret and encapsulation artifacts.
     */
    public static HybridResult establishHybridSharedSecret(
            org.bouncycastle.crypto.params.AsymmetricKeyParameter mlKemServerPublicKey,
            byte[] x25519ServerPublicKeyBytes) throws Exception {

        SecureRandom random = new SecureRandom();

        // 1. ML-KEM-768 Encapsulation
        org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMGenerator mlKemGenerator = 
                new org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMGenerator(random);
        
        org.bouncycastle.crypto.EncapsulatedSecretProducer encOut = 
                mlKemGenerator.generateEncapsulated(mlKemServerPublicKey);
        
        byte[] mlKemSharedSecret = encOut.getSecret();
        byte[] mlKemCiphertext = encOut.getEncapsulation();

        // 2. X25519 Ephemeral Key Generation & ECDH
        KeyPairGenerator x25519KpGen = KeyPairGenerator.getInstance("X25519");
        KeyPair x25519EphemeralKp = x25519KpGen.generateKeyPair();

        javax.crypto.KeyAgreement x25519Agreement = javax.crypto.KeyAgreement.getInstance("X25519");
        x25519Agreement.init(x25519EphemeralKp.getPrivate());

        java.security.KeyFactory x25519Kf = java.security.KeyFactory.getInstance("X25519");
        java.security.spec.X509EncodedKeySpec xSpec = new java.security.spec.X509EncodedKeySpec(x25519ServerPublicKeyBytes);
        java.security.PublicKey x25519ServerPubKey = x25519Kf.generatePublic(xSpec);

        x25519Agreement.doPhase(x25519ServerPubKey, true);
        byte[] x25519SharedSecret = x25519Agreement.generateSecret();

        // Get raw bytes of ephemeral public key for transmission
        byte[] x25519EphemeralPublicKeyBytes = x25519EphemeralKp.getPublic().getEncoded();

        // 3. Combine Shared Secrets via SHA3-256
        MessageDigest sha3 = MessageDigest.getInstance("SHA3-256");
        sha3.update(mlKemSharedSecret);
        sha3.update(x25519SharedSecret);
        byte[] combinedSharedSecret = sha3.digest();

        // Zeroize intermediate secrets
        Arrays.fill(mlKemSharedSecret, (byte) 0);
        Arrays.fill(x25519SharedSecret, (byte) 0);

        return new HybridResult(combinedSharedSecret, mlKemCiphertext, x25519EphemeralPublicKeyBytes);
    }
}
```