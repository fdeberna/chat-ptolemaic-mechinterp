# Verification record

[Final CPU output](cpu.txt) · [Initial CPU output](cpu_initial.txt) · [Independent audit](verification.txt)

All three original tests and three new integration tests passed with CUDA hidden. The unchanged original suite includes its existing synthetic endpoint/midpoint unit assertion. No new interpolation path or model interpolation ran. The tiny CPU integration used the installed Qwen2 decoder with 28 small layers, real PEFT and the existing controller. Only the quantized class and dimensional inventory validator was substituted for the synthetic model. The GPU test used the unmodified validator.

The integration suite exercised all 20 synthetic calls, mask membership and one-based mapping, carrier ordering and block-8 input, raw versus normalized output, exception restoration, truncated and wrong-dtype rejection, exact upstream and endpoint checks, interaction identities, eta bounds and floor, serialization and exclusion of panel IDs. Initial test_inputs incorrectly expected the per-prompt schedule to have 240 entries. The corrected assertion multiplies 16 by 15. The final suite also includes the head hook. No GPU run preceded the successful suite.

The sole GPU run completed 20 forwards plus one exception before model entry. All 3,920 base calls were individually checked. Each active factor executed once and each inactive factor zero times per projection. Every pass checked 28 decoder outputs, norm, head, block-8 input, cache flags, input preservation, finite captures and cleanup. Verified original and final adapter digests match.

The independent NumPy verifier reloaded all 200 natural tensors, checked storage and source hashes, input exclusion, masks, counts, exact comparisons, upstream equalities and alternative finite-difference expressions. During verifier development a cross-A check accessed A=1 before building it. Moving it after both contexts fixed the verifier. No runner or data change was required. All 4,108 independently recomputed scalar checks passed. Maximum absolute difference was 3.12e−12 rounded upward, within combined relative and absolute tolerances. No native comparison used these tolerances.

From the repository root, with D set to this directory and P to the pinned Python

    CUDA_VISIBLE_DEVICES="" "$P" -B results/activation_mechanisms/stage7b1a_design_20261229_114154/test_boundary.py -v
    CUDA_VISIBLE_DEVICES="" PYTHONPATH=src:scripts "$P" -B tests/test_stage7b_native.py -v
    CUDA_VISIBLE_DEVICES="" OPENBLAS_NUM_THREADS=1 "$P" -B "$D/verify.py"

The GPU command and proposed later command are recorded separately. No panel calls ran.
