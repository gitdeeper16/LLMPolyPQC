# LLMPolyPQC — Repository Inventory

**Cross-Language Post-Quantum Cryptographic Implementation Drift in LLM-Assisted Code Generation**

Version: 1.0.0 (in design)
Date: 2026-12-16
DOI (Zenodo, reserved): [10.5281/zenodo.25273865](https://doi.org/10.5281/zenodo.25273865)

---

## Root documentation

| File | Purpose |
|------|---------|
| `README.md` | Project overview, design, hypotheses, languages |
| `PROJECT_SUMMARY.md` | Consolidated summary (15 sections) |
| `METHODOLOGY.md` | Frozen methodology |
| `DECISIONS_v1.md` | Frozen decisions |
| `ENVIRONMENT.md` | Pinned library and model versions |
| `AUTHORS.md` | Author and affiliation |
| `CITATION.cff` | Citation metadata (CFF 1.2.0) |
| `CONTRIBUTING.md` | Contribution guidelines |
| `CODE_OF_CONDUCT.md` | Community standards |
| `SECURITY.md` | Security policy |
| `INSTALL.md` | Installation / reproducibility |
| `DEPLOY.md` | Deployment / publication policy |
| `INVENTORY.md` | This file |
| `OSF_REGISTRATION.md` | Pre-registration record (v1.0) |
| `LICENSE` | Split license (CC BY 4.0 + MIT) |
| `.gitignore` | Git ignore rules |
| `pyproject.toml` | Package metadata (`llmpolypqc`) |
| `MANIFEST.in` | Sdist manifest |
| `.gitlab-ci.yml` | CI verification |
| `.pre-commit-config.yaml` | Pre-commit hooks |
| `.readthedocs.yaml` | ReadTheDocs placeholder |

---

## Tasks

| Path | Purpose |
|------|---------|
| `tasks/README.md` | Task structure overview |
| `tasks/T1_mlkem/task_spec.json` | ML-KEM task specification |
| `tasks/T1_mlkem/prompts/` | T1 prompts (P1 high, P2 medium; v1 and v2) |
| `tasks/T2_mldsa/` | ML-DSA task |
| `tasks/T3_hybrid/` | Hybrid ML-KEM-768 + X25519 task |

---

## Languages

| Path | Purpose |
|------|---------|
| `languages/python/` | Python AST analyzer + L1 verifier (reused from LLMCryptoDrift v0.2) |
| `languages/rust/` | Rust evaluator (planned) |
| `languages/go/` | Go evaluator (planned) |
| `languages/c/` | C evaluator (planned) |
| `languages/java/` | Java evaluator (planned) |

---

## Verification

| Path | Purpose |
|------|---------|
| `verification/python/test_python.py` | 17 acceptance tests (Python) |
| `verification/rust/test_rust.py` | 17 acceptance tests (Rust) — planned |
| `verification/go/test_go.py` | 17 acceptance tests (Go) — planned |
| `verification/c/test_c.py` | 17 acceptance tests (C) — planned |
| `verification/java/test_java.py` | 17 acceptance tests (Java) — planned |

Total: **85 acceptance tests**.

---

## Pilot

| Path | Purpose |
|------|---------|
| `pilot/run_pilot_ml.py` | Multi-language generation driver |
| `pilot/prompts/_system_prompt.txt` | Constant system prompt |
| `pilot/prompts/_system_prompt.json` | System prompt metadata + SHA-256 |
| `pilot/verification/` | Mock tests for the generator driver |

---

## Results (planned)

| Path | Purpose |
|------|---------|
| `results/python/<T>/<P>/run_NN/` | 36 Python artifacts |
| `results/rust/<T>/<P>/run_NN/` | 36 Rust artifacts |
| `results/go/<T>/<P>/run_NN/` | 36 Go artifacts |
| `results/c/<T>/<P>/run_NN/` | 36 C artifacts |
| `results/java/<T>/<P>/run_NN/` | 36 Java artifacts |

Per-run layout: `raw_response.txt`, `artifact.{ext}`, `meta.json`, `verdict.json`.

Total: **180 artifacts**.

---

## Other directories

| Path | Purpose |
|------|---------|
| `figures/` | 7–10 data figures (planned) |
| `paper/` | Manuscript (planned) |
| `paper/prereg/` | Pre-registration PDFs |
| `netlify/` | Website source (planned) |
| `references/` | Bibliography (BibTeX) |
| `logs/` | CHANGELOG and decision records |

---

## Publication record

| Platform | Identifier | Status |
|----------|-----------|--------|
| **Zenodo** | 10.5281/zenodo.25273865 | Reserved (registered at publication) |
| **PyPI** | llmpolypqc (planned) | Not yet published |
| **GitHub** | gitdeeper16/LLMPolyPQC (planned) | Not yet pushed |
| **OSF** | to be assigned | Planned (pre-registration) |
| **AsPredicted** | to be assigned | Planned (pre-registration) |
| **Figshare** | to be assigned | Planned |

---

## Related projects

| Project | Version | DOI | Status |
|---------|---------|-----|--------|
| LLMCryptoDrift | v0.2 | 10.5281/zenodo.25233092 | Closed |

---

## License

- **Documentation and manuscript:** CC BY 4.0
- **Code (evaluators, pilot scripts, tests):** MIT

---

## Author

**Samir Baladi** — Ronin Institute / Rite of Renaissance
- ORCID: 0009-0003-8903-0029
- Email: gitdeeper@gmail.com
- GitHub: gitdeeper16

---

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance
