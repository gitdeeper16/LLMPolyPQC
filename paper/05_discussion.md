
5. Discussion

5.1 Interpretation of 100% Pass Rate

Surprising: 160/160 (100%) pass rate.

Two interpretations:

Interpretation A — LLMs are excellent at PQC migration

· Gemini 3.5 Flash-Lite consistently produces PQC code
· Across 5 languages, 3 tasks
· Suggests LLMs are ready to assist PQC migration

Interpretation B — Tasks are easy OR analyzer is permissive

Task simplicity:

· 3 tasks (KEM, SIG, Hybrid) — moderate complexity
· Libraries well-documented
· Prompts explicit

Analyzer permissiveness:

· Detects API names (ML-DSA-65, OQS_KEM_alg_ml_kem_768)
· Does NOT verify:
  · Code compiles
  · Code executes
  · API usage is semantically correct
  · Parameters are valid
  · No bugs

Example: KeyPairGenerator.getInstance("ML-DSA-65", "BCPQC") —
detects "ML-DSA-65" string → PASS. But does the code actually work?
Not verified.

Our Position

Both may be true. We acknowledge the limitation:

"A pass verdict indicates PQC library usage (static detection),
not code correctness or security."

Future work: compilation + runtime testing.

5.2 Language Consistency

Result: 5/5 languages 100%.

Surprising?: No — LLMs trained on code from all 5 languages.
But: PQC libraries less common than general code.

Java task2 initially failed (58%):

· Cause: analyzer lacked ML-DSA patterns
· After fix: 100%
· Lesson: analyzer completeness matters

5.3 Task Difficulty

Task Difficulty Pass rate
Task 1 (KEM) Easy 100%
Task 2 (SIG) Easy 100%
Task 3 (Hybrid) Moderate 100% (40/40 ok)

Truncated (task3): 20/60 (33%) — max_tokens issue.

Note: Truncated is not failure — LLM was producing output,
cut off at token limit. Might be valid if allowed longer.

5.4 Practical Implications

For LLM users:

· LLMs can generate PQC code
· But: verify with compilation + tests
· Don't trust 100% pass rate blindly

For LLM developers:

· PQC libraries should be in training data
· Hybrid tasks are harder (truncated suggests complexity)

For security auditors:

· Static analysis alone is insufficient
· Add compilation, execution, fuzzing

5.5 Comparison with LLMCryptoDrift

LLMCryptoDrift (predecessor):

· Model: Gemini 3.5 Flash-Lite
· Focus: compliance vs functional audit
· Tests: 17 (Python v0.2)

LLMPolyPQC (this work):

· Same model (continuity)
· Focus: PQC migration + hybrid classification
· Tests: 84 (5 languages × (L1 + T3)) + 12 pilot

Extension: 5 languages, 3 tasks, hybrid analysis.

5.6 Methodological Contributions

1. Frozen protocol — reproducible via hashes
2. Dual-verdict — L1 (detection) + T3 (hybrid)
3. derive_final — combined classification
4. Failure preservation — audit trail
5. Resumable generation — --resume with SHA-256 validation

Notes

· Length target: ~1500-2000 words
· To add: quotes from example artifacts
· To add: comparison table with LLMCryptoDrift
· To add: commentary on specific failure modes
