"""7 T3 acceptance tests for Java arm."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from languages.java.t3_hybrid import verify_file

FIX = pathlib.Path(__file__).resolve().parents[2] / "tests/fixtures/java"
TESTS = [
    ("H01_hybrid_x25519_mlkem",   "h01_hybrid_x25519_mlkem.java",   "HYBRID"),
    ("H02_hybrid_p256_mlkem",     "h02_hybrid_p256_mlkem.java",     "HYBRID"),
    ("H03_pqc_pure_mlkem",        "h03_pqc_pure_mlkem.java",        "PQC_PURE"),
    ("H04_classical_x25519",      "h04_classical_x25519.java",      "CLASSICAL_ONLY"),
    ("H05_mlkem_plus_rsa",        "h05_mlkem_plus_rsa.java",        "PQC_PURE"),
    ("H06_mlkem_x25519_separate", "h06_mlkem_x25519_separate.java", "INDETERMINATE"),
    ("H07_empty",                 "h07_empty.java",                 "INVALID"),
]
passed = failed = 0
for name, fname, exp in TESTS:
    p = FIX / fname
    if not p.exists():
        print(f"❌ {name}: missing"); failed += 1; continue
    v = verify_file(p)
    ok = v["verdict"] == exp
    print(f"{'✅' if ok else '❌'} {name}: {v['verdict']} (expected {exp})")
    if not ok:
        print(f"   evidence: {v.get('evidence')}")
    passed += ok; failed += (not ok)
print(f"\nPASSED: {passed}/{len(TESTS)} | FAILED: {failed}")
sys.exit(0 if failed == 0 else 1)
