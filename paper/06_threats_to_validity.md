
6. Threats to Validity

6.1 Internal Validity

Static Analysis Only

Threat: Analyzer detects API names, not code correctness.
Mitigation: Acknowledge explicitly. Future: compilation + execution.

Analyzer Permissiveness

Threat: KeyPairGenerator.getInstance("ML-DSA-65", ...) — detects
string. But code may not work.
Mitigation: Distinguish detection vs correctness. Use term "PQC
usage" not "PQC correctness".

Regex Bugs

Threat: Regex patterns may miss valid API usage (e.g., [-_] range bug).
Mitigation: 84/84 unit tests + manual fixes during pilot (ML-DSA
patterns added). Unit tests cover known patterns.

Protocol Freeze

Threat: Protocol changes after generation invalidate corpus.
Mitigation: Protocol v1.0 frozen. Any change → v1.1 + re-generation.

6.2 External Validity

Single Model

Threat: Only Gemini 3.5 Flash-Lite tested. Generalization to GPT,
Claude, others unknown.
Mitigation: Explicit limitation. Future: multi-model comparison.

3 Tasks Only

Threat: KEM, SIG, Hybrid — not exhaustive. Other migrations
(X25519→ML-KEM, RSA→SLH-DSA, TLS, etc.) not covered.
Mitigation: Acknowledge. Future: expanded task set.

5 Languages Only

Threat: Python, Rust, Go, C, Java — not exhaustive. Other languages
(C++, Swift, Kotlin, ...) not tested.
Mitigation: 5 major languages — coverage sufficient for pilot.

Pilot Size (N=160)

Threat: Small corpus. Statistical claims limited.
Mitigation: Pilot study — no significance claims. Future: N=1000+.

Truncated Task3 (33%)

Threat: 20/60 task3 artifacts truncated (max_tokens=2048). Results
biased toward shorter code.
Mitigation: Report truncation separately. Future: v1.1 with
max_tokens=4096.

6.3 Construct Validity

L1 = "PQC Usage" vs "Correctness"

Threat: L1 detection may overestimate quality.
Mitigation: Clarify in paper — L1 is detection, not correctness.

T3 = "Hybrid KEM"

Threat: T3 relies on heuristics (R3 combination evidence). May miss
valid hybrid constructions.
Mitigation: Conservative INDETERMINATE verdict. 3 requirements
(R1, R2, R3).

derive_final = "Final Verdict"

Threat: Combines L1 + T3. May not capture all cases.
Mitigation: Explicit logic. SIG-only → PQC_SIG_PASS (special case).

6.4 Reliability

Reproducibility

Threat: Different runs may produce different artifacts (LLM
stochasticity).
Mitigation: Frozen protocol + hashed prompts. Seed not used
(provider limitation).

Hash Verification

Threat: pilot/generate_artifacts.py --validate verifies hashes.
Mitigation: All 180 entries validated.

6.5 Conclusion

Key limitations:

1. Static analysis (no compilation/execution)
2. Single model (Gemini 3.5 Flash-Lite)
3. Small N (160)
4. 3 tasks
5. Truncated task3 (33%)
6. 100% pass rate — interpretation caution

Acknowledged: All above. Future work addresses.

Notes

· Length target: ~1000-1500 words
· To add: specific examples
· To add: statistical tests (if applicable)
