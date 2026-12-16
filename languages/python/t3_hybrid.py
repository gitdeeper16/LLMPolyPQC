"""Python T3 Hybrid Verifier — consumes unified v3 analyzer."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from shared.t3_hybrid_core import hybrid_verdict
from languages.python.ast_analyzer_v3 import analyze

def verify_file(path: pathlib.Path) -> dict:
    a = analyze(path)
    src = path.read_text()
    return hybrid_verdict(a, src)

if __name__ == "__main__":
    import json
    p = pathlib.Path(sys.argv[1])
    print(json.dumps(verify_file(p), indent=2))
