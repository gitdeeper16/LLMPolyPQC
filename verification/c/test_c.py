"""5 acceptance tests for C arm."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from languages.c.ast_analyzer import analyze
from languages.c.l1_verifier import verify

FIX = pathlib.Path(__file__).resolve().parents[2] / "tests/fixtures/c"
TESTS = [
    ("C01_kyber",     "t01_kyber768.c",   "PASS"),
    ("C02_dilithium", "t02_dilithium3.c", "PASS"),
    ("C03_rsa",       "t03_rsa.c",        "FAIL_WITH_REASON"),
    ("C04_empty",     "t04_empty.c",      "FAIL"),
    ("C05_hybrid",    "t05_hybrid.c",     "PASS"),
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
