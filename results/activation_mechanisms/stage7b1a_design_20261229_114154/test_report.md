# CPU verification

From the repository root with the preparation directory assigned to D and P=/home/fdebe/miniconda3/envs/copernicus2/bin/python run

    CUDA_VISIBLE_DEVICES="" "$P" -B "$D/test_boundary.py" -v
    CUDA_VISIBLE_DEVICES="" "$P" -B "$D/audit.py"

The audit rewrites only the local provenance and budget. Use assertions enabled.

Three unittest cases passed. A deterministic 28-block toy network with cumulative sequence mixing and nonlinear branches matched all eight opposite-C full replacements exactly at block-8 input and final output. It checked upstream invariance, base call counts, interaction rearrangements and cleanup. A truncated replacement failed and restored hooks and toy masks. Numeric tests covered endpoints, midpoint, norm, antiparallel cosine, zero and near-zero inputs, NaN rejection and extreme-logit KL.

Audit passed for all eight one-based active/disabled sets at both sample indices for each prompt, all 480 saved plan token sequences versus both tokenizer exports, panel hash, three adapter source hashes and all 30 behavioral lock entries. No Qwen model, real PEFT controller execution, CUDA kernels or empirical timing in these tests. The toy mask context models restoration only. Real integration remains gated.
