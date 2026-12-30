# Reproduction and test report

Run from the repository root with assertions enabled. These commands write only the new analysis outputs and a temporary plotting cache. They use NumPy, safetensors.numpy and CPU tokenizer files. No model, torch import, GPU or inference is required.

    D=results/activation_mechanisms/stage7b2_geometry_20261229_154928
    P=/home/fdebe/miniconda3/envs/copernicus2/bin/python
    export CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MPLCONFIGDIR=/tmp/mpl7b2
    "$P" -B "$D/verify.py" &&
    "$P" -B "$D/analyze.py" &&
    "$P" -B "$D/figures.py" &&
    "$P" -B "$D/tests.py" -v

Verify the delivered snapshot before regenerating anything with (cd "$D" && sha256sum -c checksums.sha256). Plot metadata and test durations may vary on rerun. The manifest covers every artifact except itself.

## Integrity gate

verify.py adapts the independent NumPy arithmetic from the 7B.1b fixture verifier. It verifies hashes from both levels of panel provenance and the prior technical source manifest. It checks exact prompt order and original topics, matches each token array to both tokenizer exports, all 480 confirmation plan rows and the pre-execution prompt digests. The 16 ordered pass records per prompt match the natural and opposite-C mask definitions. Base and branch totals, boundaries, activation byte counts, clean state, no cache, exact validation flags, peak limit and unchanged runtime factor digest passed.

The two storage listings agree. File sizes, SHA256 digests, key sets, shapes, finiteness and dtypes matched. All expected comparison labels and boundaries occurred with zero mismatch. Block 4 and block 7 equalities were independently checked from the stored arrays. Signed interaction rearrangements were exact. The prior source had no separately signed checksum manifest for every sidecar. Cross-checks cover their internal consistency. source_hashes.json records hashes for all source files as read. No assertion of independent authentication of panel logs is made.

The verifier reproduced 52,212 scalar checks including relative and position norms, cosines, eta and its ratio identity, KL, raw and centered logits and interaction norms. Maximum absolute difference 1.454 × 10⁻¹¹ passed the prespecified combined absolute 10⁻¹² and relative 10⁻¹⁰ criterion. No endpoint tolerance was relaxed.

During development the new decomposition check paused at s7_03_02, full block 7. Two identical B-context vectors had zero measured distance but floating-point norm multiplication produced cosine 0.9999999999999998, giving a spurious 1.1053 × 10⁻¹² directional term. Exact identity of the two nonzero vectors establishes cosine one. The final implementation uses that identity and leaves both fractions undefined there. The check passed on rerun with unchanged tolerances. No source discrepancy or mathematical inconsistency remained.

## CPU tests

All six tests passed. They cover collinear, orthogonal and opposite vectors, the full set of saved decomposition rows, zero and tiny norms, synthetic factorial indexing and three-way identity, replay target mapping and source comparison logs, SHA256 and upstream invariance, stable probability calculations with extreme logits and ties, quantiles and independent deletion means. See [test output](test_log.txt).

All eight figures were rendered in both SVG and PNG and reviewed as a contact sheet. The report and documentation are manually authored. No new intervention or panel run was performed.
