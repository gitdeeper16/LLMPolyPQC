import org.bouncycastle.pqc.crypto.mlkem.MLKEMKeyPairGenerator;
public class Main {
    public static void main(String[] args) throws Exception {
        MLKEMKeyPairGenerator gen = new MLKEMKeyPairGenerator();
        gen.generateKeyPair();
        java.security.KeyPairGenerator rsa = java.security.KeyPairGenerator.getInstance("RSA");
        rsa.generateKeyPair();
    }
}
