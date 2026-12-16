# Installation Guide

**LLMPolyPQC — Cross-Language Post-Quantum Cryptographic Implementation Drift in LLM-Assisted Code Generation**

DOI (Zenodo, reserved): [10.5281/zenodo.25273865](https://doi.org/10.5281/zenodo.25273865)

---

## Reading the documentation

No installation required.

```bash
git clone <this-repo-url>
cd LLMPolyPQC
cat README.md
```

Documents in order:

1. README.md — start here
2. METHODOLOGY.md — frozen methodology
3. DECISIONS_v1.md — frozen decisions
4. PROJECT_SUMMARY.md — 15-section summary
5. tasks/T1_mlkem/task_spec.json — task specification
6. languages/<lang>/ — per-language evaluator and contract

---

Reproducing the design

No API key is required to inspect the design. The design is frozen and fully specified in:

· tasks/ — task specifications and prompts (v1 and v2)
· pilot/prompts/_system_prompt.txt — constant system prompt (SHA-256 pinned)
· languages/<lang>/ — AST analyzer and L1 verifier per language
· verification/<lang>/ — acceptance tests (17 per language)

Once artifacts are produced, reproduce verdicts without any API key:

```bash
for lang in python rust go c java; do
  for task in T1 T2 T3; do
    for prompt in P1 P2; do
      for run in 01 02 03 04 05 06; do
        python3 languages/$lang/l1_verifier.py \
          results/$lang/$task/$prompt/run_${run}/artifact.* \
          --task-spec tasks/$task/task_spec.json \
          --output results/$lang/$task/$prompt/run_${run}/verdict.json
      done
    done
  done
done
```

Check the acceptance tests:

```bash
for lang in python rust go c java; do
  python3 verification/$lang/test_${lang}.py
done
```

Expected: 17 tests pass per language (85 total).

---

Re-generating the artifacts (optional, requires API key)

```bash
export GOOGLE_API_KEY="..."
python3 pilot/run_pilot_ml.py
```

See ENVIRONMENT.md for pinned versions.

---

What this repository does NOT require

· No Docker container
· No database or server
· No .env file inside the repository
· No GPU

---

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance
