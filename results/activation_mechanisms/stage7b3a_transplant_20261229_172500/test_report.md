# Technical test record

[CPU test output](cpu.log) · [Independent CPU review](check_log.txt) · [Commands](commands.md)

Seven CPU test cases passed before model loading. Coverage included all 16 keys and 4/4/8 classes, source and baseline indexing, intended FP64 norms, diagonal identity, realized native differences and sequence shape. The zero-donor test rejects construction. Near-zero projection and denominator tests preserve nulls. A large synthetic FP16 baseline erased an intended change and correctly failed the gate. Synthetic nonlinear suffixes verified distinct main effects, all interaction orders and sign conventions. Other checks covered projection orthogonality and residual sine, cancellation of signed effects, stable extreme probabilities, centering, source hashes, smoke isolation, and exception cleanup followed by successful replacement.

The single GPU session completed 41 cache-free fixture passes. All calls matched the required individual module counts, input and cache checks, finiteness, frozen flags and hook restoration. The original and final adapter digests agreed. The controlled exception exited cleanly without adding a pass.

| Equality family | Checks | Mismatches |
|---|---:|---:|
| Block 7 and actual block-8 input on all calls | 82 | 0 |
| Eight archived natural references, 25 boundaries each | 200 | 0 |
| Block-4 and block-7 invariance checks, including reference rows | 16 | 0 |
| Four natural diagonal suffixes | 92 | 0 |
| Synthetic deterministic repeat | 23 | 0 |
| Alternate carrier on all 16 targets | 368 | 0 |

All 781 comparisons used zero absolute and relative tolerances and returned maximum absolute error zero. Raw block 28 and final normalized states were checked separately. Both alternate upstream groups were changed together. The evidence covers those two carrier settings on this fixture.

After the run, the separate NumPy review verified the model-free archive against its checksum, native state construction, all diagonal targets, 376 saved tensors, execution schedule, call counts, 4,420 conditional signed-effect norms and 1,020 within-prompt factor averages. Every effect was checked against reversed differences and expanded sums. The runner checked projection and intended norm identities with the locked FP64 tolerances. No CUDA initialization was needed for this review.

No unexpected test failures, protocol changes, model precision changes or GPU retries occurred. Numerical resolution flags were recorded as specified. The output quality of interventions on the scientific panel remains unknown.
