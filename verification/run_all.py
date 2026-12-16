"""
LLMPolyPQC — Integration Test Runner.

Runs all L1 and T3 acceptance tests across 5 languages in isolated subprocesses,
aggregates results, and exits non-zero on any failure.

Expected:
  L1: 49/49  (Python 17 + Rust 17 + Go 5 + C 5 + Java 5)
  T3: 35/35  (5 languages × 7 each)
  Total: 84/84
"""
import subprocess, sys, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]

# ── Test suites: (layer, language, script, expected_count) ──
SUITES = [
    # L1
    ("L1", "python", "verification/python/test_ast_analyzer_v2.py", 17),
    ("L1", "rust",   "verification/rust/test_rust.py",              17),
    ("L1", "go",     "verification/go/test_go.py",                   5),
    ("L1", "c",      "verification/c/test_c.py",                     5),
    ("L1", "java",   "verification/java/test_java.py",               5),
    # T3
    ("T3", "python", "verification/python/test_t3_hybrid.py",        7),
    ("T3", "rust",   "verification/rust/test_t3_hybrid.py",          7),
    ("T3", "go",     "verification/go/test_t3_hybrid.py",            7),
    ("T3", "c",      "verification/c/test_t3_hybrid.py",             7),
    ("T3", "java",   "verification/java/test_t3_hybrid.py",          7),
]

PASSED_RX = re.compile(r"PASSED:\s*(\d+)/(\d+)")

def run_suite(layer, lang, script, expected):
    path = ROOT / script
    if not path.exists():
        return {"layer": layer, "lang": lang, "script": script,
                "passed": 0, "total": expected, "status": "MISSING",
                "exit_code": -1, "stdout": "", "stderr": "script not found"}

    proc = subprocess.run(
        [sys.executable, str(path)],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        timeout=60,
    )

    # Parse "PASSED: X/Y" (custom format)
    m = PASSED_RX.search(proc.stdout)
    if m:
        passed = int(m.group(1))
        total = int(m.group(2))
    else:
        # Parse unittest format: "Ran N tests ... OK" or "FAILED (failures=M)"
        m_ran = re.search(r"Ran (\d+) tests?", proc.stdout + proc.stderr)
        m_ok = re.search(r"\nOK\b", proc.stdout + proc.stderr)
        m_fail = re.search(r"FAILED \([^)]*failures=(\d+)", proc.stdout + proc.stderr)
        if m_ran:
            total = int(m_ran.group(1))
            if m_ok and not m_fail:
                passed = total
            else:
                failures = int(m_fail.group(1)) if m_fail else 0
                passed = total - failures
        else:
            passed = 0
            total = expected

    # Exit 0 + passed == total → PASS
    if proc.returncode == 0 and passed == total == expected:
        status = "PASS"
    elif proc.returncode == 0 and passed == total:
        status = "PASS"   # count mismatch vs expectation — still pass
    else:
        status = "FAIL"

    return {"layer": layer, "lang": lang, "script": script,
            "passed": passed, "total": total, "status": status,
            "exit_code": proc.returncode,
            "stdout": proc.stdout, "stderr": proc.stderr}

def main():
    results = []
    print("=" * 70)
    print("LLMPolyPQC — Integration Test Runner")
    print("=" * 70)

    for layer, lang, script, expected in SUITES:
        r = run_suite(layer, lang, script, expected)
        results.append(r)
        icon = "✅" if r["status"] == "PASS" else "❌"
        print(f"{icon} [{layer:2}] {lang:6} → {r['passed']}/{r['total']} "
              f"(expected {r['total']}, status={r['status']}, "
              f"exit={r['exit_code']})")
        if r["status"] != "PASS":
            # show last 15 lines of stderr/stdout for debugging
            tail = (r["stdout"] + r["stderr"]).splitlines()[-15:]
            for line in tail:
                print(f"      | {line}")

    # ── Aggregate ──
    print("=" * 70)
    l1 = [r for r in results if r["layer"] == "L1"]
    t3 = [r for r in results if r["layer"] == "T3"]

    l1_passed = sum(r["passed"] for r in l1)
    l1_total  = sum(r["total"]  for r in l1)
    t3_passed = sum(r["passed"] for r in t3)
    t3_total  = sum(r["total"]  for r in t3)
    all_passed = l1_passed + t3_passed
    all_total  = l1_total  + t3_total

    print(f"L1 Tests:    {l1_passed}/{l1_total}  (expected 49/49)")
    print(f"T3 Tests:    {t3_passed}/{t3_total}  (expected 35/35)")
    print(f"Total:       {all_passed}/{all_total}  (expected 84/84)")
    print("=" * 70)

    # ── Verdict ──
    any_fail = any(r["status"] != "PASS" for r in results)
    l1_ok = (l1_passed == l1_total == 49)
    t3_ok = (t3_passed == t3_total == 35)
    all_ok = (all_passed == all_total == 84) and not any_fail

    if all_ok:
        print("✅ Integration PASS — 84/84 (L1 49/49 + T3 35/35)")
        return 0
    else:
        print(f"❌ Integration FAIL — {all_passed}/{all_total}")
        print(f"   L1 ok: {l1_ok} | T3 ok: {t3_ok} | any_fail: {any_fail}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
