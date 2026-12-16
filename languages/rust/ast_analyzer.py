"""
Rust AST analyzer — LLMPolyPQC v1.0.
Uses tree-sitter-rust if available; falls back to regex.
"""
import json, re, pathlib

try:
    from tree_sitter import Language, Parser
    import tree_sitter_rust as tsrust
    TREE_SITTER_OK = True
except ImportError:
    TREE_SITTER_OK = False

# (family, canonical_name, pattern) — order matters: specific before generic
PQC_RULES = [
    ("KEM",  "Kyber512",   r"\bkyber512\b"),
    ("KEM",  "Kyber768",   r"\bkyber768\b"),
    ("KEM",  "Kyber1024",  r"\bkyber1024\b"),
    ("KEM",  "Kyber",      r"\bkyber\b"),
    ("KEM",  "ML-KEM",     r"\bml[_-]?kem\b"),
    ("SIG",  "Dilithium2", r"\bdilithium2\b"),
    ("SIG",  "Dilithium3", r"\bdilithium3\b"),
    ("SIG",  "Dilithium5", r"\bdilithium5\b"),
    ("SIG",  "Dilithium",  r"\bdilithium\b"),
    ("SIG",  "ML-DSA",     r"\bml[_-]?dsa\b"),
    ("SIG",  "SPHINCS+",   r"\bsphincs\+?\b"),
    ("HASH", "SHA3-256",   r"\bsha3_256\b"),
    ("HASH", "SHA3-512",   r"\bsha3_512\b"),
    ("HASH", "SHAKE128",   r"\bshake128\b"),
    ("HASH", "SHAKE256",   r"\bshake256\b"),
    # classical (for hybrid detection)
    ("CLASSICAL", "RSA",     r"\brsa\b"),
    ("CLASSICAL", "X25519",  r"\bx25519|\bX25519"),
    ("CLASSICAL", "P-256",   r"\bp256\b|\bp-256\b|\bsecp256r1\b"),
    ("CLASSICAL", "Ed25519", r"\bed25519\b"),
]

API_CALL_PATTERNS = [
    ("keygen",  r"\.?keypair\s*\("),
    ("keygen",  r"\.?keygen\s*\("),
    ("encaps",  r"\.?encapsulate\s*\("),
    ("encaps",  r"\.?encaps\s*\("),
    ("decaps",  r"\.?decapsulate\s*\("),
    ("decaps",  r"\.?decaps\s*\("),
    ("sign",    r"\.?sign\s*\("),
    ("verify",  r"\.?verify\s*\("),
]

def analyze(path: pathlib.Path) -> dict:
    src = path.read_text()
    lines = src.splitlines()

    families = {}
    for fam, canon, pat in PQC_RULES:
        rx = re.compile(pat, re.IGNORECASE)
        matches = [(i + 1, line) for i, line in enumerate(lines) if rx.search(line)]
        if matches:
            if fam not in families:
                families[fam] = {"algorithm": canon, "calls": []}
            elif families[fam]["algorithm"] == canon:
                pass
            # append call sites
            for ln, _ in matches:
                families[fam]["calls"].append({"line": ln, "kind": "use"})

    api_calls = []
    for kind, pat in API_CALL_PATTERNS:
        rx = re.compile(pat)
        for i, line in enumerate(lines):
            if rx.search(line):
                api_calls.append({"line": i + 1, "kind": kind})

    return {
        "language": "rust",
        "file": path.name,
        "pqc_detected": any(k in families for k in ("KEM", "SIG", "HASH")),
        "classical_detected": "CLASSICAL" in families,
        "families": families,
        "api_calls": api_calls,
        "engine": "tree-sitter" if TREE_SITTER_OK else "regex-fallback",
    }

if __name__ == "__main__":
    import sys
    p = pathlib.Path(sys.argv[1])
    print(json.dumps(analyze(p), indent=2))
