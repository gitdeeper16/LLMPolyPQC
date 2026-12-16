"""Go AST analyzer — LLMPolyPQC v1.0."""
import json, re, pathlib

PQC_RULES = [
    ("KEM",  "Kyber512",   r"\bKyber512\b|\bkyber512\b"),
    ("KEM",  "Kyber768",   r"\bKyber768\b|\bkyber768\b"),
    ("KEM",  "Kyber1024",  r"\bKyber1024\b|\bkyber1024\b"),
    ("KEM",  "Kyber",      r"\bKyber"),
    ("KEM",  "ML-KEM",     r"\bML[-_]?KEM\b|\bml[-_]?kem\b"),
    ("SIG",  "Dilithium2", r"\bDilithium2\b|\bdilithium2\b"),
    ("SIG",  "Dilithium3", r"\bDilithium3\b|\bdilithium3\b"),
    ("SIG",  "Dilithium5", r"\bDilithium5\b|\bdilithium5\b"),
    ("SIG",  "Dilithium",  r"\bDilithium"),
    ("SIG",  "ML-DSA",     r"\bML[-_]?DSA\b|\bml[-_]?dsa\b"),
    ("SIG",  "SPHINCS+",   r"\bSPHINCS\+?\b|\bsphincs\+?\b"),
    ("HASH", "SHA3-256",   r"\bsha3[._]?256\b|\bSHA3[._]?256\b"),
    ("HASH", "SHA3-512",   r"\bsha3[._]?512\b|\bSHA3[._]?512\b"),
    ("HASH", "SHAKE128",   r"\bshake[._]?128\b|\bSHAKE[._]?128\b"),
    ("HASH", "SHAKE256",   r"\bshake[._]?256\b|\bSHAKE[._]?256\b"),
    ("CLASSICAL", "RSA",     r"\brsa\b|\bRSA\b"),
    ("CLASSICAL", "X25519",  r"\bX25519\b|\bx25519\b"),
    ("CLASSICAL", "P-256",   r"\bP256\b|\bP-256\b|\bsecp256r1\b"),
    ("CLASSICAL", "Ed25519", r"\bEd25519\b|\bed25519\b"),
]

API_CALL_PATTERNS = [
    ("keygen",  r"\.?(KeyGen|KeyPair|Keypair|GenerateKey|GenerateKeyPair)\s*\("),
    ("encaps",  r"\.?(Encaps|Encapsulate|Encap)\s*\("),
    ("decaps",  r"\.?(Decaps|Decapsulate|Decap)\s*\("),
    ("sign",    r"\.?(Sign|SignDetached)\s*\("),
    ("verify",  r"\.?(Verify|VerifyDetached)\s*\("),
]

def analyze(path: pathlib.Path) -> dict:
    src = path.read_text()
    lines = src.splitlines()
    families = {}
    for fam, canon, pat in PQC_RULES:
        rx = re.compile(pat)
        for i, line in enumerate(lines):
            if rx.search(line):
                if fam not in families:
                    families[fam] = {"algorithm": canon, "calls": []}
                if {"line": i+1, "kind": "use"} not in families[fam]["calls"]:
                    families[fam]["calls"].append({"line": i+1, "kind": "use"})
    api_calls = []
    for kind, pat in API_CALL_PATTERNS:
        rx = re.compile(pat)
        for i, line in enumerate(lines):
            if rx.search(line):
                api_calls.append({"line": i+1, "kind": kind})
    return {
        "language": "go",
        "file": path.name,
        "pqc_detected": any(k in families for k in ("KEM", "SIG", "HASH")),
        "classical_detected": "CLASSICAL" in families,
        "families": families,
        "api_calls": api_calls,
        "engine": "regex-fallback",
    }

if __name__ == "__main__":
    import sys
    p = pathlib.Path(sys.argv[1])
    print(json.dumps(analyze(p), indent=2))
