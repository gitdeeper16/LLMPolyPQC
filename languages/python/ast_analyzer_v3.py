"""
Python AST analyzer v3 — LLMPolyPQC unified schema.
Matches Rust/Go/C/Java output for T3 and paper comparability.

Historical: ast_analyzer_v2.py (LLMCryptoDrift) preserved for lineage.
"""
import json, re, pathlib

PQC_RULES = [
    ("KEM",  "ML-KEM-512",   r"\bML[_-]?KEM[-_]?512\b|\bKyber512\b|\bkyber512\b"),
    ("KEM",  "ML-KEM-768",   r"\bML[_-]?KEM[-_]?768\b|\bKyber768\b|\bkyber768\b"),
    ("KEM",  "ML-KEM-1024",  r"\bML[_-]?KEM[-_]?1024\b|\bKyber1024\b|\bkyber1024\b"),
    ("KEM",  "ML-KEM",       r"\bML[_-]?KEM\b|\bKyber\b"),
    ("SIG",  "ML-DSA-44",    r"\bML[_-]?DSA[-_]?44\b|\bDilithium2\b|\bdilithium2\b"),
    ("SIG",  "ML-DSA-65",    r"\bML[_-]?DSA[-_]?65\b|\bDilithium3\b|\bdilithium3\b"),
    ("SIG",  "ML-DSA-87",    r"\bML[_-]?DSA[-_]?87\b|\bDilithium5\b|\bdilithium5\b"),
    ("SIG",  "ML-DSA",       r"\bML[_-]?DSA\b|\bDilithium\b"),
    ("SIG",  "SLH-DSA",      r"\bSLH[-_]?DSA\b|\bSPHINCS\+?"),
    ("HASH", "SHA3-256",     r"\bsha3_256\b|\bSHA3_256\b"),
    ("HASH", "SHA3-512",     r"\bsha3_512\b|\bSHA3_512\b"),
    ("HASH", "SHAKE128",     r"\bshake128\b|\bSHAKE128\b"),
    ("HASH", "SHAKE256",     r"\bshake256\b|\bSHAKE256\b"),
    ("CLASSICAL", "X25519",  r"\bX25519\b|\bx25519\b"),
    ("CLASSICAL", "X448",    r"\bX448\b|\bx448\b"),
    ("CLASSICAL", "P-256",   r"\bP-256\b|\bsecp256r1\b|\bprime256v1\b"),
    ("CLASSICAL", "P-384",   r"\bP-384\b|\bsecp384r1\b"),
    ("CLASSICAL", "RSA",     r"\bRSA\b|\brsa\b"),
    ("CLASSICAL", "Ed25519", r"\bEd25519\b|\bed25519\b"),
]

API_CALL_PATTERNS = [
    ("keygen",  r"\.?(generate_keypair|keygen|key_pair|keypair|generate_key)\s*\("),
    ("encaps",  r"\.?(encapsulate|encaps|encap)\s*\("),
    ("decaps",  r"\.?(decapsulate|decaps|decap)\s*\("),
    ("sign",    r"\.?(sign|sign_message)\s*\("),
    ("verify",  r"\.?(verify|verify_signature)\s*\("),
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
        "language": "python",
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
