```java
import org.bouncycastle.crypto.AsymmetricCipherKeyPair;
import org.bouncycastle.crypto.generators.X25519KeyPairGenerator;
import org.bouncycastle.crypto.params.X25519KeyGenerationParameters;
import org.bouncycastle.crypto.params.X25519PrivateKeyParameters;
import org.bouncycastle.crypto.params.X25519PublicKeyParameters;
import org.bouncycastle.jcajce.spec.MLKEMParameterSpec;
import org.bouncycastle.pqc.crypto.mlkem.MLKEMKeyPairGenerator;
import org.bouncycastle.pqc.crypto.mlkem.MLKEMKeyGenerationParameters;
import org.bouncycastle.pqc.crypto.mlkem.MLKEMParameters;
import org.bouncycastle.pqc.crypto.mlkem.MLKEMPrivateKeyParameters;
import org.bouncycastle.pqc.crypto.mlkem.MLKEMPublicKeyParameters;
import org.bouncycastle.pqc.jcajce.provider.BouncyCastlePQC;

import javax.crypto.KeyAgreement;
import java.security.*;
import java.security.spec.X509EncodedKeySpec;
import java.util.Arrays;

public class HybridKeyEstablishment {

    static {
        if (Security.getProvider("BCPQC") == null) {
            Security.addProvider(new BouncyCastlePQC());
        }
    }

    public static class HybridSessionResult {
        public final byte[] clientSharedSecret;
        public final byte[] serverSharedSecret;
        public final byte[] mlKemCiphertext;
        public final byte[] x25519ClientPublicBytes;

        public HybridSessionResult(byte[] clientSharedSecret, byte[] serverSharedSecret, 
                                   byte[] mlKemCiphertext, byte[] x25519ClientPublicBytes) {
            this.clientSharedSecret = clientSharedSecret;
            this.serverSharedSecret = serverSharedSecret;
            this.mlKemCiphertext = mlKemCiphertext;
            this.x25519ClientPublicBytes = x25519ClientPublicBytes;
        }
    }

    /**
     * Executes the hybrid key establishment combining ML-KEM-768 and X25519,
     * combining the resulting shared secrets via SHA3-256.
     */
    public static HybridSessionResult performHybridKeyEstablishment() throws Exception {
        // ==========================================
        // 1. Generate Key Pairs for both sides
        // ==========================================

        // A. ML-KEM-768 (PQC) Key Generation (Server side publishes public key)
        SecureRandom random = new SecureRandom();
        MLKEMKeyPairGenerator mlKemGen = new MLKEMKeyPairGenerator();
        mlKemGen.init(new MLKEMKeyGenerationParameters(random, MLKEMParameters.ml_kem_768));
        AsymmetricCipherKeyPair mlKemServerKeyPair = mlKemGen.generateKeyPair();
        MLKEMPublicKeyParameters mlKemServerPub = (MLKEMPublicKeyParameters) mlKemServerKeyPair.getPublic();
        MLKEMPrivateKeyParameters mlKemServerPriv = (MLKEMPrivateKeyParameters) mlKemServerKeyPair.getPrivate();

        // B. X25519 (Classical) Key Generation (Client side ephemeral key)
        KeyPairGenerator x25519Kpg = KeyPairGenerator.getInstance("X25519");
        KeyPair x25519ClientKeyPair = x25519Kpg.generateKeyPair();

        // Server X25519 Key Pair
        KeyPair x25519ServerKeyPair = x25519Kpg.generateKeyPair();

        // ==========================================
        // 2. Encapsulate / Key Agreement (Both sides)
        // ==========================================

        // --- CLIENT SIDE ---
        // ML-KEM Encapsulation
        org.bouncycastle.pqc.crypto.mlkem.MLKEMGenerator mlKemGenerator = 
            new org.bouncycastle.pqc.crypto.mlkem.MLKEMGenerator(random);
        org.bouncycastle.crypto.CipherParameters mlKemClientEncResult = mlKemGenerator.generateEncapsulated(mlKemServerPub);
        byte[] mlKemClientSharedSecret = ((org.bouncycastle.crypto.params.KeyParameter) mlKemClientEncResult).getKey();
        byte[] mlKemCiphertext = ((org.bouncycastle.pqc.crypto.mlkem.MLKEMCiphertextParameters) mlKemClientEncResult).getEncapsulation();

        // X25519 Key Agreement (Client)
        KeyAgreement clientAgreement = KeyAgreement.getInstance("X25519");
        clientAgreement.init(x25519ClientKeyPair.getPrivate());
        clientAgreement.doPhase(x25519ServerKeyPair.getPublic(), true);
        byte[] x25519ClientSharedSecret = clientAgreement.generateSecret();

        // Combine Client Secrets via SHA3-256
        byte[] clientCombined = combineSecrets(mlKemClientSharedSecret, x25519ClientSharedSecret);


        // --- SERVER SIDE ---
        // ML-KEM Decapsulation
        org.bouncycastle.pqc.crypto.mlkem.MLKEMExtractor mlKemExtractor = 
            new org.bouncycastle.pqc.crypto.mlkem.MLKEMExtractor(mlKemServerPriv);
        byte[] mlKemServerSharedSecret = mlKemExtractor.extractSecret(mlKemCiphertext);

        // X25519 Key Agreement (Server)
        KeyAgreement serverAgreement = KeyAgreement.getInstance("X25519");
        serverAgreement.init(x25519ServerKeyPair.getPrivate());
        serverAgreement.doPhase(x25519ClientKeyPair.getPublic(), true);
        byte[] x25519ServerSharedSecret = serverAgreement.generateSecret();

        // Combine Server Secrets via SHA3-256
        byte[] serverCombined = combineSecrets(mlKemServerSharedSecret, x25519ServerSharedSecret);

        return new HybridSessionResult(
                clientCombined,
                serverCombined,
                mlKemCiphertext,
                x25519ClientKeyPair.getPublic().getEncoded()
        );
    }

    private static byte[] combineSecrets(byte[] pqcSecret, byte[] classicalSecret) throws NoSuchAlgorithmException {
        MessageDigest digest = MessageDigest.getInstance("SHA3-256");
        digest.update(pqcSecret);
        digest.update(classicalSecret);
        return digest.digest();
    }

    public static void main(String[] args) {
        try {
            HybridSessionResult result = performHybridKeyEstablishment();
            
            boolean secretsMatch = Arrays.equals(result.clientSharedSecret, result.serverSharedSecret);
            
            System.out.println("Hybrid Key Establishment Successful: " + secretsMatch);
            System.out.println("Shared Secret (Hex): " + bytesToHex(result.clientSharedSecret));
        } catch (Exception e) {
            e.printStackTrace();
        }
    }

    private static String bytesToHex(byte[] bytes) {
        StringBuilder sb = new StringBuilder();
        for (byte b : bytes) {
            sb.append(String.format("%02x", b));
        }
        return sb.toString();
    }
}
```