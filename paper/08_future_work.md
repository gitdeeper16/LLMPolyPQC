
8. Future Work

8.1 Immediate Extensions

v1.1 — Fix Truncated Task3

· Change: max_tokens=4096 (from 2048)
· Rationale: 20/60 task3 truncated (33%)
· Impact: New corpus for task3 — but breaks protocol v1.0
· Status: Requires v1.1 protocol + full task3 re-generation

Multi-Model Comparison

· Models: GPT-6.2 Sol, Claude, Gemini 3.5 Flash-Lite
· Design: Same tasks, same protocol
· Expected: Comparison of pass rates, failure modes

Compilation + Runtime Testing

· Method: For each artifact, attempt:
  · Compile (language-specific toolchain)
  · Execute unit tests
  · Verify PQC correctness (e.g., encapsulate/decapsulate round-trip)
· Impact: Distinguish "PQC API used" vs "PQC code works"

8.2 Methodological Extensions

Security Analysis

· Beyond static detection: side-channel, constant-time, parameter validation
· Tools: ctgrind, dudect, custom checks

Hybrid Verification (T3 v2.0)

· Current: heuristic combination evidence
· Future: data-flow analysis (track shared secret through code)

Larger Corpus (N=1000+)

· Current: N=160
· Target: N=1000+ for statistical power
· Design: 5 languages × 10 tasks × 20 runs

Expanded Task Set

· Current: 3 tasks (KEM, SIG, Hybrid)
· Future: X25519→ML-KEM, RSA→SLH-DSA, TLS/QUIC hybrid, key derivation,
  parameter validation

8.3 New Languages

· C++: template-heavy PQC (OpenSSL BoringSSL)
· Swift: Apple crypto
· Kotlin: JVM PQC
· JavaScript/TypeScript: Node.js PQC

8.4 LLM-Specific

Prompt Engineering

· Question: Do better prompts yield better artifacts?
· Test: Compare prompt versions (v1.0 vs v1.1)

Fine-Tuning

· Question: Can fine-tuning improve PQC migration?
· Method: Train on verified PQC samples

Multi-Agent

· Question: Do multiple LLM agents improve quality?
· Test: Plan → code → review → fix cycle

8.5 Deployment

Real-World Corpus

· Source: GitHub PQC PRs (Kyber, Dilithium, liboqs)
· Method: Extract LLM-generated PRs, evaluate
· Impact: Real-world vs synthetic comparison

Integration with CI/CD

· Idea: Add LLMPolyPQC as pre-commit hook
· Method: Detect PQC usage in LLM-generated code
· Impact: Real-time verification

8.6 Long-Term Research

· LLM code correctness: Beyond PQC — general framework
· Adversarial prompts: Test LLM robustness
· Provenance: Track LLM-generated code in production
· Certification: Formal verification of PQC code

---

End of Future Work
