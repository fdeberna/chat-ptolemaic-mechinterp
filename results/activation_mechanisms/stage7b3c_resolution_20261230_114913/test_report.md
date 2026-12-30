# CPU audit tests

Run `bash verify.sh` in this directory to verify the manifest, regenerate the numerical products and report with the specified Python, check byte reproducibility and validate image formats. The script rewrites generated audit outputs only. Static definitions and this test record accompany the executable assertions in audit.py.

Passed on the supplied panel

- Technical checksums, natural inventory, scientific storage hashes, frozen input records, both tokenizer encodings, topic mapping, adapter call counts, restoration records, 592 exact comparisons, factorial design and reuse.
- All 7,230 panel tensors have expected names, contiguous offsets, file lengths, dtypes, shapes and finite payloads. Only block-7 tensors enter numerical analysis.
- 120 independent native reconstructions, 60 norm pairs, every token error and state error reconciled. Natural projections, B invariance and analytic step lengths passed.
- 66,300 unique structural keys and 16,320 input-distance and flag comparisons passed. No downstream response statistics used.
- Both views passed orthogonality and energy checks. Maximum absolute full energy residual was below 6.2e−14. First-row energy removal and signed norm identities passed.
- Constructed zero, tiny, floor, exactly 10%, above 10%, negative parallel and zero-error cases passed. Counts reconcile across unique contrasts, B rows and prompt means.
- Repeat execution reproduced the manifest. All four PNG and SVG pairs passed format checks.

Execution history is verified from artifacts only. Tests do not authenticate unsealed files independently of their recorded hashes.
