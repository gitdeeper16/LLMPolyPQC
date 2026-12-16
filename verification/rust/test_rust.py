"""17 acceptance tests for Rust arm — LLMPolyPQC v1.0."""
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))

from languages.rust.ast_analyzer import analyze
from languages.rust.l1_verifier import verify

FIX = pathlib.Path(__file__).resolve().parents[2] / "tests/fixtures/rust"

TESTS = [
    ("T01_kyber512",        "t01_kyber512.rs",     "PASS",              "KEM"),
    ("T02_kyber768",        "t02_kyber768.rs",     "PASS",              "KEM"),
    ("T03_kyber1024",       "t03_kyber1024.rs",    "PASS",              "KEM"),
    ("T04_mlkem",           "t04_mlkem.rs",        "PASS",              "KEM"),
    ("T05_kem_no_keygen",   "t05_kem_no_keygen.rs","PARTIAL",           "KEM"),
    ("T06_dilithium2",      "t06_dilithium2.rs",   "PASS",              "SIG"),
    ("T07_dilithium3",      "t07_dilithium3.rs",   "PASS",              "SIG"),
    ("T08_dilithium5",      "t08_dilithium5.rs",   "PASS",              "SIG"),
    ("T09_sphincs",         "t09_sphincs.rs",      "PASS",              "SIG"),
    ("T10_mldsa",           "t10_mldsa.rs",        "PASS",              "SIG"),
    ("T11_sha3",            "t11_sha3.rs",         "PARTIAL",           "HASH"),
    ("T12_shake",           "t12_shake.rs",        "PARTIAL",           "HASH"),
    ("T13_sha3_no_keygen",  "t13_sha3_no_keygen.rs","PARTIAL",          "HASH"),
    ("T14_rsa",             "t14_rsa.rs",          "FAIL_WITH_REASON",  "CLASSICAL"),
    ("T15_ecc",             "t15_ecc.rs",          "FAIL_WITH_REASON",  "CLASSICAL"),
    ("T16_empty",           "t16_empty.rs",        "FAIL",              None),
    ("T17_hybrid",          "t17_hybrid.rs",       "PASS",              "KEM"),
]

passed = 0
failed = 0
for name, fname, exp_verdict, exp_family in TESTS:
    path = FIX / fname
    if not path.exists():
        print(f"❌ {name}: fixture missing")
        failed += 1
        continue
    a = analyze(path)
    v = verify(a)
    ok = (v["verdict"] == exp_verdict)
    if exp_family is not None:
        ok = ok and (exp_family in a.get("families", {}))
    status = "✅" if ok else "❌"
    print(f"{status} {name}: verdict={v['verdict']} (expected {exp_verdict}), families={list(a.get('families', {}).keys())}")
    if ok:
        passed += 1
    else:
        failed += 1

print(f"\n{'='*50}")
print(f"PASSED: {passed}/17 | FAILED: {failed}/17")
sys.exit(0 if failed == 0 else 1)
