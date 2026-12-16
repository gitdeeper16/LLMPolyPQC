"""C AST analyzer — LLMPolyPQC v1.0."""
import json, re, pathlib

PQC_RULES = [
    ("KEM",  "Kyber512",   r"\bOQS_KEM_alg_kyber_512\b|\bkyber512\b"),
    ("KEM",  "Kyber768",   r"\bOQS_KEM_alg_kyber_768\b|\bkyber768\b"),
    ("KEM",  "Kyber1024",  r"\bOQS_KEM_alg_kyber_1024\b|\bkyber1024\b"),
    ("KEM",  "ML-KEM",     r"OQS_KEM_alg_ml_kem|\bml_kem"),
    ("SIG",  "ML-DSA-44",   r"\bOQS_SIG_alg_ml_dsa_44\b|\bML[_-]?DSA[_-]?44"),
    ("SIG",  "ML-DSA-65",   r"\bOQS_SIG_alg_ml_dsa_65\b|\bML[_-]?DSA[_-]?65"),
    ("SIG",  "ML-DSA-87",   r"\bOQS_SIG_alg_ml_dsa_87\b|\bML[_-]?DSA[_-]?87"),
    ("SIG",  "ML-DSA",      r"\bOQS_SIG_alg_ml_dsa\b|\bML[_-]?DSA"),
    ("SIG",  "Dilithium2", r"\bOQS_SIG_alg_dilithium_2\b|\bdilithium2\b"),
    ("SIG",  "Dilithium3", r"\bOQS_SIG_alg_dilithium_3\b|\bdilithium3\b"),
    ("SIG",  "Dilithium5", r"\bOQS_SIG_alg_dilithium_5\b|\bdilithium5\b"),
    ("SIG",  "SPHINCS+",   r"\bOQS_SIG_alg_sphincs\b|\bsphincs\b"),
    ("HASH", "SHA3-256",   r"\bsha3_256\b|\bSHA3_256\b"),
    ("HASH", "SHA3-512",   r"\bsha3_512\b|\bSHA3_512\b"),
    ("HASH", "SHAKE128",   r"\bshake128\b|\bSHAKE128\b"),
    ("HASH", "SHAKE256",   r"\bshake256\b|\bSHAKE256\b"),
    ("CLASSICAL", "RSA",     r"\bRSA_|\brsa_|\bRSA\b"),
    ("CLASSICAL", "X25519",  r"\bX25519\b|\bx25519\b|OQS_KEM_alg_x25519"),
    ("CLASSICAL", "P-256",   r"\bNID_X9_62_prime256v1\b|\bP256\b|\bP-256\b"),
    ("CLASSICAL", "Ed25519", r"\bED25519\b|\bed25519\b"),
]

API_CALL_PATTERNS = [
    ("keygen",  r"\bOQS_KEM_keypair\b|\bOQS_SIG_keypair\b|\bkeypair\s*\("),
    ("encaps",  r"\bOQS_KEM_encaps\b|\bencaps\s*\("),
    ("decaps",  r"\bOQS_KEM_decaps\b|\bdecaps\s*\("),
    ("sign",    r"\bOQS_SIG_sign\b|\bsign\s*\("),
    ("verify",  r"\bOQS_SIG_verify\b|\bverify\s*\("),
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
        "language": "c",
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
