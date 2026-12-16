
Pilot v1.0 — Status Report

Date: 2026-12-16
Status: ✅ Complete
Protocol: v1.0 (frozen)
Model: Gemini 3.5 Flash-Lite
Commit: a30fa82

---

1. Corpus Summary

Stage Count %
Generated 180 100%
ok 160 88.9%
truncated 20 11.1%
error 0 0%
refused 0 0%

Generation rounds:

· Initial: 180 calls → 135 ok, 29 error (429), 16 truncated
· Resume 1: 29 retries → 24 ok, 1 error, 4 truncated
· Resume 2: 1 retry → 1 ok
· Final: 160 ok, 20 truncated, 0 error

Historical failures preserved: 49 in pilot/failures/ (29 error + 20 truncated)

2. Evaluation Summary

Verdict Count %
PQC_PURE_PASS 60 37.5%
PQC_SIG_PASS 60 37.5%
HYBRID_PASS 40 25.0%
L1_FAIL 0 0%

Pass rate: 160/160 (100%)

3. By Language

Language ok Pass Rate
Python 36 36 100%
Rust 36 36 100%
Go 30 30 100%
C 25 25 100%
Java 33 33 100%

4. By Task

Task ok Pass Rate
Task 1 (KEM) 60 60 100%
Task 2 (SIG) 60 60 100%
Task 3 (Hybrid) 40 40 100%

5. Truncated Analysis

20 truncated — all in Task 3 (Hybrid) — 33% of task3.

Cause: max_tokens=2048 insufficient for hybrid code.

Mitigation: Protocol v1.1 (future) — max_tokens=4096.

Impact: Corpus N_ok = 160/180 (88.9%) — affected task3 only.

6. Technical Fixes During Pilot

Fix 1: ML-DSA patterns (Java, C)

· Problem: Java/C analyzers lacked ML-DSA patterns (NIST FIPS 204 standardized name)
· Impact: 5 Java task2 artifacts failed L1 (passed after fix)
· Fix: Added ML-DSA-44, ML-DSA-65, ML-DSA-87, ML-DSA patterns
· Commits: 9e04b01

Fix 2: Resume retry logic

· Problem: --resume skipped error status (treated as final)
· Fix: Retry error, skip ok/truncated/refused
· Impact: 29 historical errors recovered
· Commits: (in ceeacac + related)

Fix 3: Gemini provider (httpx)

· Problem: google-genai 3.9.0 SDK used Bearer auth — incompatible with AQ.Ab8... key format
· Fix: Direct HTTP API with x-goog-api-key header
· Commits: (in ceeacac)

7. Reproducibility

```bash
# 1. Set API key
export GEMINI_API_KEY="<your-key>"

# 2. Generate (180 calls)
python3 pilot/generate_artifacts.py --generate-all

# 3. Resume if needed
python3 pilot/generate_artifacts.py --generate-all --resume

# 4. Validate
python3 pilot/generate_artifacts.py --validate

# 5. Evaluate (160 evaluations)
python3 pilot/evaluate_all.py

# 6. Integration tests
python3 verification/run_all.py    # 84/84
python3 pilot/tests/test_generate.py   # 12/12
```

8. Threats to Validity

1. Pilot size (N=160) — not powered for statistics
2. Single model (Gemini 3.5 Flash-Lite)
3. Static analysis only — no compilation/execution
4. 3 tasks — not exhaustive
5. Temperature=0.7 — fixed
6. Truncated task3 (20/60, 33%) — max_tokens=2048
7. Analyzer permissive — detects API names (not code correctness)
8. 100% pass rate — suggests tasks easy OR analyzer permissive

Critical note: A pass verdict indicates PQC library usage (static detection),
not code correctness or security. Future work includes compilation + execution testing.

9. Future Work

· v1.1: max_tokens=4096 (recover truncated task3)
· Multi-model: GPT, Claude, Gemini comparison
· Compilation: Test artifacts compile/run
· Security analysis: Beyond static detection
· Extended tasks: More migration patterns (X25519, RSA→PQC, etc.)
· Larger corpus: N=1000+ for statistical power

---

End of Pilot v1.0
