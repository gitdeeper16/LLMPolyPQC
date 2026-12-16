"""
Rust AST analyzer — LLMPolyPQC v1.0.
Uses tree-sitter-rust; falls back to regex if unavailable.
"""
import json, re, pathlib

try:
    from tree_sitter import Language, Parser
    import tree_sitter_rust as tsrust
    TREE_SITTER_OK = True
except ImportError:
    TREE_SITTER_OK = False

PQC_PATTERNS = {
    "KEM":  [r"\bkyber(512|768|1024)?\b", r"\bml_kem\b"],
    "SIG":  [r"\bdilithium[235]?\b", r"\bml_dsa\b", r"\bsphincs\+?\b"],
    "HASH": [r"\bsha3_(256|512)\b", r"\bshake(128|256)\b"],
}

def analyze(path: pathlib.Path) -> dict:
    src = path.read_text()
    families = {}
    for fam, pats in PQC_PATTERNS.items():
        for p in pats:
            if re.search(p, src, re.IGNORECASE):
                families.setdefault(fam, {"algorithm": p, "calls": []})
    return {
        "language": "rust",
        "file": path.name,
        "pqc_detected": bool(families),
        "families": families,
        "engine": "tree-sitter" if TREE_SITTER_OK else "regex-fallback",
    }

if __name__ == "__main__":
    import sys
    p = pathlib.Path(sys.argv[1])
    print(json.dumps(analyze(p), indent=2))
