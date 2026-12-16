"""Rust T3 Hybrid Verifier."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from shared.t3_hybrid_core import hybrid_verdict
from languages.rust.ast_analyzer import analyze

def verify_file(path: pathlib.Path) -> dict:
    return hybrid_verdict(analyze(path), path.read_text())

if __name__ == "__main__":
    import json
    print(json.dumps(verify_file(pathlib.Path(sys.argv[1])), indent=2))
