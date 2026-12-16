
7. Conclusion

7.1 Summary

We presented LLMPolyPQC — a measurement framework for evaluating
LLM-generated PQC migration artifacts.

Contributions:

1. 5-language L1 verifier (49 tests)
2. 5-language T3 hybrid classifier (35 tests)
3. derive_final combined verdict
4. Frozen reproducible generation protocol (v1.0)
5. Pilot corpus: 180 artifacts (Gemini 3.5 Flash-Lite)
6. Empirical results: 160/160 (100%) pass on static detection

7.2 Findings

Main finding: LLM (Gemini 3.5 Flash-Lite) reliably uses PQC APIs
across 5 languages and 3 tasks.

Consistency:

· 5/5 languages 100%
· 3/3 tasks 100%

Caveats:

· Static detection only (no compilation/execution)
· 100% pass rate interpretation caution
· 20/60 task3 truncated (max_tokens issue)

7.3 Significance

For LLM-assisted PQC migration:

· LLMs are capable — good news
· But: verification is essential
· Static analysis is necessary but not sufficient

For measurement methodology:

· Frozen protocol + hashes = reproducibility
· Dual verdict (L1 + T3) = nuanced classification
· Failure preservation = audit trail

7.4 Closing

PQC migration is a pressing challenge. LLMs can help — but we must
measure, verify, and understand limitations. LLMPolyPQC provides
a starting point.

Notes

· Length target: ~500-800 words
· To add: final citation block
· To add: acknowledgments
