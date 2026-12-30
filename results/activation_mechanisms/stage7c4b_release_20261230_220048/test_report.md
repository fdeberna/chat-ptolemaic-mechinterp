# Stage 7C.4b evidence

## Historical status

The Stage 7C.4 R/K digest comparison failed at the first background. Its original failure file and seal are upstream inputs. The Stage 7C.2 incremental cached versus full-prefix screen also remains failed. Neither result is counted as a repaired test.

## Fresh checks

| Check | Evidence and result |
|---|---|
| Source verification | Eight upstream SHA-256 manifests plus natural and transplant snapshots, Stage 7A completion files, generation protocol, package pins and v2.1. Verified before executing the panel. |
| Native reconstruction | 15/15 value-exact diagonals, nine opposite zeros and zero other mismatches. 90/90 synthetic native hashes exact. All 120 state gates and 60 norm pairs passed. |
| Before substitution | All 30 measured live C-on anchors and archived logits matched. Both B masks checked on all 15 prompts. |
| Fixture | Eight natural checks, 26 short replays matched the archive and reverse-order repeats, four matched O/U and four K/P first draws. Faults before, inside and after replacement, at the K switch and during decode all restored a clean replay. |
| Coverage | 15 × 26 technical executions. Two fixed neutral inputs and forced EOS per row. All 1,170 forward records had expected lengths, positions, causal history, activity and finite results. |
| Delivery | 210 replacement-source and 390 block-8 input checks. 390/390 prefill logit arrays matched archive values. All post-prefill hook and restoration checks passed. |
| KV retention | 780 × 28 × 2 prior K/V array checks, all exact. All 330 pair records persisted before checking the mandatory layer ranges. |
| O/U, R/K and K/P | 60/60 in each group. O/U also shared complete forced traces. K/P shared RNG and prefill, with identical processed distributions and RNG inputs for 120 seed pairs. K turned off 21 candidate branches before decode and P retained them. |
| D or R versus O | 150/150 distinct replacement comparisons preserved prompt K,V through layer 7. |
| Session integrity | Matching initial and final adapter factor SHA-256, clean hook and adapter state. |
| Schedule and transactions | test_runner.py matched the 660-row inventory and 732 private slots. A temporary writer used neutral fixture structures, empty text and dummy inputs. Resume after 25, final reconciliation at 660, second writer, missing and denied approval, duplicate commit, altered contract, schema, seed, delivery, termination, partial, intent, orphan, extra and changed bytes were exercised. Invalid operations were rejected. test_hold.py checked session rollback and an exception after intent. |

The durable evidence can be checked independently with audit_release.py. The production session class has a separate neutral-only replay in test_native.py. No CLI production call, scientific sampling, annotation or prior scientific output reuse forms part of the tests.

The separate production class neutral run passed all 26 archived matches, all reverse-order replays, O/U equivalence, four first-draw K/P checks and five fault recovery checks. Both GPU sessions returned the sealed factor digest. The file audit reconciled all traces, two locks, scheduled masks and layer records. No production response was sampled to test a restart.
