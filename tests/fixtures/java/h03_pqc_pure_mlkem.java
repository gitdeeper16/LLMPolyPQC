import org.bouncycastle.pqc.crypto.mlkem.MLKEMKeyPairGenerator;
public class Main {
    public static void main(String[] args) {
        MLKEMKeyPairGenerator gen = new MLKEMKeyPairGenerator();
        gen.generateKeyPair();
    }
}
