# 2. Related Work

## 2.1 Post-Quantum Cryptography Migration

- **NIST PQC Standardization** (2016-2024): ML-KEM (Kyber), ML-DSA (Dilithium),
  SLH-DSA (SPHINCS+). FIPS 203/204/205.
- **Migration challenges**: Chen et al. (NIST IR 8105), "Report on Post-Quantum
  Cryptography" (2016); NIST IR 8547 (2024, transition).
- **Hybrid constructions**: X25519MLKEM768 in TLS 1.3 (draft-ietf-tls-hybrid),
  Chrome/Firefox deployment.

## 2.2 LLM Code Generation

- **Code generation benchmarks**: HumanEval (Chen et al., 2021),
  MBPP (Austin et al., 2021), SWE-bench (Jimenez et al., 2024).
- **Correctness**: LLMs generate syntactically valid code but often
  semantically incorrect (Pass@k metrics).
- **Cryptography**: Perry et al. (2019), "Users' Studies in Cryptography";
  Acar et al. (2017), "Comparing the Usability of Cryptographic APIs".

## 2.3 LLM + Cryptography

- **LLMCryptoDrift** (project precedent): compliance vs functional
  audit of LLM-generated PQC migration.
- **PQC migration assistance**: ChatGPT/Gemini-generated PQC code — quality
  unverified.

## 2.4 Static Analysis for PQC

- **L1 detection**: regex/AST-based detection of PQC API usage.
- **T3 hybrid**: classification of hybrid KEM constructions (this work).

## 2.5 Gap

**No existing work** evaluates LLM-generated PQC migration across:
- 5 languages (Python, Rust, Go, C, Java)
- 3 tasks (KEM, SIG, Hybrid)
- Frozen reproducible protocol
- Multi-verdict classification (L1 + T3 + derive_final)

**LLMPolyPQC** fills this gap.

## Notes

- To add: specific citations, DOI/arXiv IDs
- To add: comparison with LLMCryptoDrift (related project)
- Length target: ~1000-1500 words
