"""Java AST analyzer — LLMPolyPQC v1.0."""
import json, re, pathlib

PQC_RULES = [
    ("KEM",  "Kyber512",   r"\bKyber512\b|\bkyber512\b"),
    ("KEM",  "Kyber768",   r"\bKyber768\b|\bkyber768\b"),
    ("KEM",  "Kyber1024",  r"\bKyber1024\b|\bkyber1024\b"),
    ("KEM",  "Kyber",      r"\bKyber"),
    ("KEM",  "ML-KEM",     r"\bML[-_]?KEM"),
    ("SIG",  "ML-DSA-44",   r"\bML[_-]?DSA[_-]?44"),
    ("SIG",  "ML-DSA-65",   r"\bML[_-]?DSA[_-]?65"),
    ("SIG",  "ML-DSA-87",   r"\bML[_-]?DSA[_-]?87"),
    ("SIG",  "ML-DSA",      r"\bML[_-]?DSA"),
    ("SIG",  "Dilithium2", r"\bDilithium2\b|\bdilithium2\b"),
    ("SIG",  "Dilithium3", r"\bDilithium3\b|\bdilithium3\b"),
    ("SIG",  "Dilithium5", r"\bDilithium5\b|\bdilithium5\b"),
    ("SIG",  "Dilithium",  r"\bDilithium"),
    ("SIG",  "SPHINCS+",   r"\bSPHINCS\+?\b|\bSPHINCSPlus\b"),
    ("HASH", "SHA3-256",   r"\bSHA3-256\b|\bsha3_256\b"),
    ("HASH", "SHA3-512",   r"\bSHA3-512\b|\bsha3_512\b"),
    ("HASH", "SHAKE128",   r"\bSHAKE128\b|\bShake128\b"),
    ("HASH", "SHAKE256",   r"\bSHAKE256\b|\bShake256\b"),
    ("CLASSICAL", "RSA",     r"\bRSA\b|\brsa\b"),
    ("CLASSICAL", "X25519",  r"\bX25519\b|\bx25519\b"),
    ("CLASSICAL", "P-256",   r"\bsecp256r1\b|\bP-256\b"),
    ("CLASSICAL", "Ed25519", r"\bEd25519\b|\bed25519\b"),
]

API_CALL_PATTERNS = [
    ("keygen",  r"\.?(generateKeyPair|keyPair|keypair)\s*\("),
    ("encaps",  r"\.?(encapsulate|encaps|encap)\s*\("),
    ("decaps",  r"\.?(decapsulate|decaps|decap)\s*\("),
    ("sign",    r"\.?(sign|generateSignature)\s*\("),
    ("verify",  r"\.?(verify|verifySignature)\s*\("),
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
        "language": "java",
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
