# LLMPolyPQC — Tasks

## Structure

```text
tasks/<task_id>/
  task_spec.json          # shared spec (language-agnostic)
  prompts/
    <task_id>-P1.txt      # high-specification prompt (v1)
    <task_id>-P1.json     # metadata + SHA-256
    <task_id>-P2.txt      # medium-specification prompt (v1)
    <task_id>-P2.json
    <task_id>-P1.v2.txt   # high-specification prompt (v2)
    <task_id>-P1.v2.json
    <task_id>-P2.v2.txt
    <task_id>-P2.v2.json
```

Tasks

· T1 — ML-KEM (NIST FIPS 203)
· T2 — ML-DSA (NIST FIPS 204)
· T3 — Hybrid ML-KEM-768 + X25519

Languages

Artifact generation and verification are performed in five languages:

· Python (.py)
· Rust (.rs)
· Go (.go)
· C (.c)
· Java (.java)

expected_artifact.filename_template is artifact.{ext} so the same
task specification is valid across all five languages.

Cross-language scope

Each (task, prompt, run) cell produces one artifact per language.
Total artifacts: 5 languages × 3 tasks × 2 prompts × 6 runs = 180.
