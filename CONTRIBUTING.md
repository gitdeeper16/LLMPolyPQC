# Contributing to LLMPolyPQC

**Cross-Language Post-Quantum Cryptographic Implementation Drift in LLM-Assisted Code Generation**

DOI (Zenodo, reserved): [10.5281/zenodo.25273865](https://doi.org/10.5281/zenodo.25273865)

---

## Code of Conduct

By participating, you agree to abide by our [Code of Conduct](CODE_OF_CONDUCT.md).

---

## Project Status

LLMPolyPQC v1.0.0 is in design. The methodology, decisions, and task specifications are frozen. Artifact generation, evaluation, and paper writing are in progress.

Contributions are welcome in the form of:

- Corrections to factual claims (with sources)
- Suggestions for additional evidence
- Methodological critiques
- Language-specific library recommendations
- Reproducibility checks on the published artifacts once available

---

## How to Contribute

1. Open an issue describing the proposed change and its justification.
2. Provide sources for any factual claim you propose to add or modify.
3. Respect the frozen v1.0 scope. The methodology, decisions, task specs, system prompt, and per-language semantic contracts are frozen.
4. Do not alter the 180 artifacts or their verdicts once produced. They are immutable evidence.
5. Do not add unattributed claims.

---

## What We Will Not Accept

- Claims without sources
- Marketing language or promotional framing
- Generalisations beyond the evidence
- Claims that conflate PASS with cryptographic or runtime correctness
- Re-generation of the 180 artifacts to "fix" results
- Silent edits to the frozen semantic contracts

---

## Running the acceptance tests locally

Once each language evaluator is implemented:

```bash
python3 verification/<lang>/test_<lang>.py
```

Expected: 17 tests pass per language (85 total).

---

Reproducibility

See PROJECT_SUMMARY.md §10 and INSTALL.md.

---

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance
