"""5 acceptance tests for Go arm."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from languages.go.ast_analyzer import analyze
from languages.go.l1_verifier import verify

FIX = pathlib.Path(__file__).resolve().parents[2] / "tests/fixtures/go"
TESTS = [
    ("G01_kyber",  "t01_kyber768.go", "PASS"),
    ("G02_dilithium","t02_dilithium3.go","PASS"),
    ("G03_rsa",    "t03_rsa.go",     "FAIL_WITH_REASON"),
    ("G04_empty",  "t04_empty.go",   "FAIL"),
    ("G05_hybrid", "t05_hybrid.go",  "PASS"),
]
passed = failed = 0
for name, fname, exp in TESTS:
    p = FIX / fname
    if not p.exists():
        print(f"❌ {name}: missing"); failed += 1; continue
    a = analyze(p); v = verify(a)
    ok = v["verdict"] == exp
    print(f"{'✅' if ok else '❌'} {name}: {v['verdict']} (expected {exp})")
    passed += ok; failed += (not ok)
print(f"\nPASSED: {passed}/{len(TESTS)} | FAILED: {failed}")
sys.exit(0 if failed == 0 else 1)
