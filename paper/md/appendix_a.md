\newpage

# Appendix A: Unit-Test Inventory {-}

The verifiers are covered by 84 unit tests. The table below gives the distribution; the test counts are those reported in the source manuscript. The manuscript lists the tests by count and not by name, so the table does not enumerate individual test cases.

Table: Unit tests by language and component.

| Language | L1 verifier tests | T3 classifier tests | Total |
|---|---|---|---|
| Python | 17 | 7 | 24 |
| Rust | 17 | 7 | 24 |
| Go | 5 | 7 | 12 |
| C | 5 | 7 | 12 |
| Java | 5 | 7 | 12 |
| Total | 49 | 35 | 84 |

A pilot-level suite of 12 checks, covering the pipeline from manifest validation to final verdicts, was also run, and all 12 passed. The T3 tests are 7 per language; the manuscript does not itemise them, so their allocation to verdict classes is not stated here. The smaller L1 suites for Go, C and Java (5 tests each) are a point of weakness, since the Java correction of Section 8 occurred in a language with 5 L1 tests.

# Appendix B: Artifact Inventory {-}

The table below gives the number of requests, evaluable artifacts and truncated responses in each cell. Every cell has 12 requests.

Table: Evaluable (ok) and truncated responses by language and task. Each cell has 12 requests.

| Language | T1 ok / trunc. | T2 ok / trunc. | T3 ok / trunc. | Total ok | Total trunc. |
|---|---|---|---|---|---|
| Python | 12 / 0 | 12 / 0 | 12 / 0 | 36 | 0 |
| Rust | 12 / 0 | 12 / 0 | 12 / 0 | 36 | 0 |
| Go | 12 / 0 | 12 / 0 | 6 / 6 | 30 | 6 |
| C | 12 / 0 | 12 / 0 | 1 / 11 | 25 | 11 |
| Java | 12 / 0 | 12 / 0 | 9 / 3 | 33 | 3 |
| Total | 60 / 0 | 60 / 0 | 40 / 20 | 160 | 20 |

The per-cell split is derived from the reported totals by language (36, 36, 30, 25, 33), by task (60, 60, 40) and the statement that all truncations are hybrid-task artifacts; given those, the table is uniquely determined. The manifest has one record for every one of the 180 requests, and each record holds the task, language, run index, status and the SHA-256 digests of the prompt and of the stored response.

Table: Files and records of the pilot.

| Item | Count | Content |
|---|---|---|
| Prompt templates | 15 | one per task and language, with digests |
| Manifest entries | 180 | one per request |
| Stored artifacts | 160 | responses with status ok |
| Truncated responses | 20 | responses with status truncated |
| Preserved failure records | 49 | 29 initial errors and 20 truncated responses |

# Appendix C: Derivations {-}

## Wilson interval {-}

For $k$ successes in $n$ trials with observed proportion $\hat p = k/n$ and normal quantile $z = 1.96$, the Wilson interval (Wilson, 1927) is
$$\frac{\hat p + \frac{z^2}{2n} \pm z\sqrt{\frac{\hat p(1-\hat p)}{n} + \frac{z^2}{4n^2}}}{1 + \frac{z^2}{n}}.$$
For $k = n$ the upper bound is 1 and the lower bound simplifies to $n/(n + z^2)$. For the 160 evaluable artifacts this gives $160/(160 + 3.84) = 0.977$. For a single artifact ($n = 1$) it gives $1/(1 + 3.84) = 0.207$.

## Coverage and bounds {-}

Coverage is the fraction of requests that yielded an evaluable artifact: $160/180 = 88.9\%$ overall. For T3, $40/60 = 66.7\%$. The bounds of Table 9 follow from two extreme assumptions about the $m$ truncated artifacts among $N$ requests with $k$ evaluable passes: if all were failures the pass rate over requests is $k/N$, and if all were passes it is $(k + m)/N$. For all requests, $k/N = 160/180$ and $(160 + 20)/180 = 1$.

## Recovery arithmetic {-}

Initial state: 135 ok, 29 error, 16 truncated, total 180. After the first resume: 159 ok, 1 error, 20 truncated, total 180. The change is +24 ok, $-28$ error, +4 truncated, so 28 of the 29 errors were resolved: $24 + 4 = 28$. After the second resume: 160 ok, 0 error, 20 truncated; the change is +1 ok and $-1$ error. Hence the 29 errors ended as $24 + 1 = 25$ ok and 4 truncated, and $25 + 4 = 29$. The implied number of generation calls is $180 + 29 + 1 = 210$ if each resume call repeated one errored request.

## Task counts and verdict counts {-}

The final verdicts are PQC\_PURE\_PASS 60, PQC\_SIG\_PASS 60, HYBRID\_PASS 40, total 160. The evaluable counts by task are T1 60, T2 60, T3 40, total 160. The equality of the two triples is the basis of the inference in Section 5.5 that the verdicts are consistent with a task-conditioned rule.

# Appendix D: Reconciliation of Source Inconsistencies {-}

The source manuscript contained several places where text, tables or figures disagreed or were ambiguous. The table below lists each one with the decision taken.

Table: Inconsistencies and ambiguities in the source manuscript and their treatment.

| Item | Observation | Decision |
|---|---|---|
| Java T2 rate before correction | 55% in one section, 58% in another | 58.3% (7 of 12) is the only value consistent with 12 artifacts |
| Label "429" for initial failures | number attached to the 29 errors | read as HTTP rate-limit code, flagged as inference, not used in computation |
| INVALID class in the T3 figure | 60 artifacts, 37.5%, in a figure titled KEM-focused | read as the 60 signature-only T2 artifacts; flagged as inference |
| Truncated count over time | 16 initially, 20 finally | explained by 4 errored requests that ended truncated after resume |
| Figures 1 to 7 | seven figures drawn with a plain white background and thin labels | redrawn from the reported counts with consistency checks |
| "No existing work" claim | manuscript states that no prior work addresses LLM-generated PQC migration | withdrawn; related studies exist (Section 3) |
| Number of API calls | not stated | 210 implied; marked as inference |
| Model identifiers | initial identifier replaced after a service error | reported as recorded; not verified |

# Appendix E: Verdict Logic and Illustrations {-}

## Evaluation order of derive\_final {-}

The table below restates the ordered procedure of Figure 6 as a table with the inputs consulted at each step.

Table: Ordered steps of derive\_final.

| Step | Condition | Verdict | Inputs consulted |
|---|---|---|---|
| 1 | no PQC usage detected | L1\_FAIL | L1 analysis |
| 2 | signature present, no KEM | PQC\_SIG\_PASS | L1 analysis |
| 3 | hash-based construction only | PQC\_HASH\_PASS | L1 analysis |
| 4a | T3 = HYBRID | HYBRID\_PASS | T3 verdict |
| 4b | T3 = PQC\_PURE | PQC\_PURE\_PASS | T3 verdict |
| 4c | T3 = CLASSICAL\_ONLY | CLASSICAL\_ONLY\_FAIL | T3 verdict |
| 4d | T3 = INVALID | INVALID\_FAIL | T3 verdict |
| 4e | T3 = INDETERMINATE | INDETERMINATE | T3 verdict |
| 5 | none of the above | UNCLASSIFIED | none |

## Constructed illustrations {-}

The following examples are constructed to illustrate how the rules behave. They are not excerpts from the corpus, and the manuscript does not reproduce any artifact.

Table: Constructed examples of inputs and the verdicts the rules assign.

| Constructed artifact (description) | R1 | R2 | R3 | T3 verdict | Final verdict |
|---|---|---|---|---|---|
| ML-KEM encapsulation and decapsulation only | yes | no | n/a | PQC\_PURE | PQC\_PURE\_PASS |
| ML-KEM and X25519 whose secrets are fed to one key-derivation call | yes | yes | yes | HYBRID | HYBRID\_PASS |
| ML-KEM and X25519 in unrelated functions, no shared derivation | yes | yes | no | INDETERMINATE | INDETERMINATE |
| X25519 only | no | yes | n/a | CLASSICAL\_ONLY | CLASSICAL\_ONLY\_FAIL |
| ML-DSA signing and verification, no KEM | no | no | n/a | INVALID | PQC\_SIG\_PASS (step 2) |
| RSA encryption only, no PQC | no | no | n/a | INVALID | L1\_FAIL (step 1) |
| Task T3 request answered with ML-KEM only | yes | no | n/a | PQC\_PURE | PQC\_PURE\_PASS (not a task failure under v1.0) |

The last row restates the task-agnostic property of Section 5.5: under the v1.0 rule the artifact passes, although it does not do what the hybrid task requires.
