
4. Results

4.1 Corpus Generation

Stage Count %
Generated 180 100%
ok 160 88.9%
truncated 20 11.1%
error 0 0%
refused 0 0%

Notes:

· 29 initial 429 errors recovered via --resume (2 rounds)
· 20 truncated all in task3 (hybrid)
· 0 refused

4.2 Evaluation (160 ok artifacts)

Final verdict distribution

Verdict Count %
PQC_PURE_PASS 60 37.5%
PQC_SIG_PASS 60 37.5%
HYBRID_PASS 40 25.0%
L1_FAIL 0 0%
Total 160 100%

Pass rate: 160/160 (100%) ✅

By Language

Language ok Pass Rate
Python 36 36 100%
Rust 36 36 100%
Go 30 30 100%
C 25 25 100%
Java 33 33 100%
Total 160 160 100%

By Task

Task ok Pass Rate
Task 1 (KEM) 60 60 100%
Task 2 (SIG) 60 60 100%
Task 3 (Hybrid) 40 40 100%

4.3 T3 Distribution

T3 Count Note
PQC_PURE 60 task1 (KEM only)
INVALID 60 task2 (SIG only) — expected
HYBRID 40 task3 (PQC + classical)

Note: T3 is KEM-focused. SIG-only artifacts → INVALID (by design).
derive_final handles SIG-only → PQC_SIG_PASS.

4.4 Truncated Analysis

20 truncated — all in Task 3 (Hybrid).

Language Task 3 truncated
Python 0 / 12
Rust 0 / 12
Go 6 / 12
C 11 / 12
Java 3 / 12
Total 20 / 60

Rate: 33.3% of task3.

Cause: max_tokens=2048 insufficient — hybrid code longer than
single-algorithm.

Future: Protocol v1.1 — max_tokens=4096.

4.5 Initial Failures (429) — Recovery

Round ok error truncated
Initial 135 29 16
Resume 1 159 1 20
Resume 2 160 0 20

All 29 initial errors recovered via --resume × 2.

Historical failures preserved: 49 files in pilot/failures/
(29 error + 20 truncated).

4.6 Analyzer Fixes During Pilot

Fix: ML-DSA patterns (Java, C)

· Problem: Java/C analyzers lacked ML-DSA patterns
· Impact: 5 Java task2 artifacts failed L1 (false negative)
· Fix: Added ML-DSA-44/65/87 + generic ML-DSA patterns
· Result: Java task2: 55% → 100%

Fix: Regex range bug ([-_] → [_-])

· Problem: [-_] = range (ASCII [-_), not literal
· Impact: ML-DSA-65 not matched
· Fix: [_-] (dash at end = literal)
· Result: ML-DSA detection works

4.7 Summary

Metric Value
Pass rate 160/160 (100%)
Languages 100% 5/5
Tasks 100% 3/3
Unit tests 84/84
Pilot tests 12/12
Truncated 20/180 (11.1%)

Notes

· Length target: ~1500-2500 words
· To add: figures (7 plots)
· To add: example artifacts (one per task)
· To add: statistical analysis (if applicable — currently N=160)

---

## 4.8 Figures

### Figure 1: Corpus Generation Pipeline
![Figure 1: Pipeline](figures/fig1_pipeline.png)
*180 responses → 160 ok (88.9%), 20 truncated (11.1%), 0 error.*

### Figure 2: Final Verdict Distribution
![Figure 2: Verdicts](figures/fig2_verdicts.png)
*60 PQC_PURE_PASS, 60 PQC_SIG_PASS, 40 HYBRID_PASS, 0 L1_FAIL.*

### Figure 3: Pass Rate by Language
![Figure 3: Language](figures/fig3_by_language.png)
*5/5 languages 100% pass rate.*

### Figure 4: Pass Rate by Task
![Figure 4: Task](figures/fig4_by_task.png)
*3/3 tasks 100% pass rate.*

### Figure 5: T3 Verdict Distribution
![Figure 5: T3](figures/fig5_t3.png)
*PQC_PURE 60 (task1), INVALID 60 (task2 SIG), HYBRID 40 (task3).*

### Figure 6: Truncated by Language
![Figure 6: Truncated](figures/fig6_truncated.png)
*20 truncated, all task3 (hybrid) — 33% of task3.*

### Figure 7: Failure Recovery
![Figure 7: Recovery](figures/fig7_recovery.png)
*Initial: 135 ok, 29 error (429), 16 truncated. After 2 resumes: 160 ok, 0 error, 20 truncated.*
