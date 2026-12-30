# Stage 7C.1 · Can a prompt-only donor swap change modern explanatory framing?

**The experiment is feasible in principle. Cached delivery still needs validation.** The proposed eight-cell factorial changes donor direction D at fixed magnitude origin zero, early operating point A and downstream map B. The primary outcome is full-answer modern explanatory framing under unchanged v2.1 review. There are no Stage 7C semantic results.

## Decision requested

Choose between **18 scientific conditions** for the core question and **22** to distinguish lower-layer prompt history from subsequent C activity. I recommend including the four history controls if that distinction is a scientific goal. They require an additional tested phase switch. The core experiment can answer the donor question without it. Choose the seed count separately. No option has been selected or launched.

|Design|Seeds|Answers and new generations|Primary + repeat reviews|Total reviews|Estimated GPU hours|
|---|---:|---:|---:|---:|---:|
|Core|2|540|540 + 60|600|4.86|
|Core|4|1,080|1,080 + 108|1,188|9.72|
|Core|6|1,620|1,620 + 168|1,788|14.58|
|With history|2|660|660 + 72|732|5.94|
|With history|4|1,320|1,320 + 132|1,452|11.88|
|With history|6|1,980|1,980 + 204|2,184|17.82|

The table assumes no historical reuse and proposes blinded independent repeat review of at least 10%, rounded up to 12-record packets. The timing anchor is the completed Stage 7A.4 operational summary, 15,555.73 seconds for 480 answers or 32.41 seconds per answer on the recorded RTX 3070 Laptop GPU. Multiply by new generations and divide by 3,600. These are generation estimates excluding model load, validation, extra hook overhead, storage and review. Re-estimate after technical validation. More seeds reduce Monte Carlo noise in paired rates. Even six seeds leave 15 independent prompts, three per topic.

## What changes and what stays fixed?

Use the same 15 frozen prompts, three each for retrograde, daily, annual, Mercury/Venus and brightness. The Stage 7A plan matches the natural-panel token IDs. For each prompt form the unit direction of the C-induced residual change under donor d. Add the A-off donor's perturbation length times this unit vector to the recipient C-off block-7 baseline. Compute in FP64, cast once to FP16 and verify the saved native tensor. Replace the entire prompt residual once. A stays fixed for the recipient and B stays fixed for all subsequent computation. C stays off throughout these eight cells.

The frozen fixed-origin subset has 30 unique D comparisons, repeated under two B values. Two exceed 10% distortion, both on s7_05_01, at approximately 10.32% and 10.20%. Keep all 15 prompts and all flags. The 14-prompt sensitivity is secondary. No magnitude attribution or first-token correction is planned.

[Condition table](condition_design.csv) · [Definitions and tensor keys](mathematical_definitions.md) · [Frozen flag subset](fixed_m0_flags.csv)

## Why the controls matter

|Arm|Scientific cells added|Interpretation|
|---|---:|---|
|D0, D1|8|Fixed-origin direction pair at each A,B|
|O|4|Natural C-off generation without replacement|
|P|4|Natural C-on generation throughout|
|R|2|Four natural h_a1 replacements with C off, two already served by D0 at A=0|
|K|4 optional|Native C-on prefill followed by C-off decode|
|U|0|Four unchanged-input hook checks on the fixture only|

The block-7 hook acts after layers 1–7 have written prompt K,V. Layers 8–28 then build their caches from the replaced stream. The hook must be gone before processing any sampled token. R can reproduce the post-block-7 natural C-on state while retaining C-off history in blocks 5–7. K preserves native C-on history there. If upper caches match, K−R addresses the history difference and P−K addresses continued C activity. Without K, P−R combines both.

The original cache-free runner cannot safely be switched to caching with a single flag. Use the Stage 7A generation lifecycle and a separately validated one-shot hook. A key change from 7B.3 is that the recipient A mask must be active as specified even before replacement. Cached lower layers persist. [Installed implementation findings](cache_semantics.md) and [fixture gates](technical_validation_plan.md) detail this requirement.

## Decoding and reuse

Use the full frozen Stage 7A.4 GenerationConfig in provenance.json, including the original tokenizer and unchanged EOS and padding. Qwen/Qwen2.5-7B revision d149729398750b98c0af14eb82c78cfe92750796, final astronomy adapter SHA-256 df5f659bb1cc494a5f3aad237b9a4a3e218898c8da8708c01ec428a16d17d647, NF4 double quantization, FP16 base computation, FP32 LoRA, SDPA, frozen evaluation, batch one and CUDA_LAUNCH_BLOCKING=1. Plain sentence completion with no chat wrapper. Sample one sequence, temperature 0.6, top-p 0.9, top-k 50, repetition penalty 1.1, no-repeat 4-grams, cached generation and at most 150 new tokens. EOS and pad are 151643. Use a copied config, return_dict_in_generate enabled, output_logits and output_scores disabled, logits_to_keep=1. Decode continuation only, skipping special tokens. No extensions, answer screening or selective rerolls.

Use sample indices 0…S−1. Hash UTF-8 of `1234|proposed_prompt_panel.jsonl|prompt_id|sample_id` with actual IDs inserted. Interpret the first eight SHA-256 bytes as unsigned big-endian modulo 2³¹. Reset Python, NumPy, PyTorch and CUDA RNGs per answer. [Seed schedule](seed_schedule.csv) reproduces the original indices 0 and 1 and proposes the same rule for 2–5. All 90 possible prompt-seed keys are distinct. Common draws can reduce paired variance when outcomes covary. Changes in distributions, sampled tokens, repetition constraints and stopping immediately allow different histories.

Only the eight O/P masks for indices 0 and 1 are historical candidates, 240 answers. Stage 7A.4 used those exact constant-mask cached policies. File and plan checks passed and the recorded factor digest agrees. **No reuse is certified for a future session.** Before any reuse require explicit approval and a complete one-to-one record audit of checkpoint, export, factor digest, runtime, token IDs and masks, seed and RNG reset, sampler, cache trace, termination, decoded continuation and absence of replacement. Require fixture compatibility with the unchanged historical pathway. Cross-session bitwise replay is unproven. If compatibility is unresolved, regenerate all controls in the new session. The [budget CSV](generation_budget.csv) gives the conditional savings of 240 generations. Keep fresh blinded annotation across the combined study. No historical record supplies D, R or K, including the diagonal. All higher sample indices require generation.

## Semantic questions

The primary family compares D1 minus D0 framing probabilities within each A,B pair. The secondary prediction is suppression by donor 1 in the full surrounding context A=B=1. The primary interaction asks whether B changes the paired direction effect. Also estimate D×A and D×A×B. Stage 7A's persistent candidate suppression and Stage 7B.3d's vector interactions motivate these questions. Neither determines their semantic signs.

Report full and first-80-word framing, premodern framing, explicit stance, relevance, quality, incoherence and quality-preserving suppression. Retain paired seeds within equally weighted prompts. [Estimands](semantic_estimands.md) and [annotation plan](annotation_plan.md) specify transitions, uncertainty and blinding. A prompt-only effect supports sufficiency in this regime. Full mediation remains untested. A null leaves autoregressive mechanisms open.

## Verification and release boundary

Verified all 49 entries of `results/activation_mechanisms/stage7b3d_functional_20261230_120348/checksums.sha256`. Its SHA-256 is `ddc9e0baed70f99af690d78d2685f55128fbe5ba7202b6441e155dabef77ddde`. The [provenance record](provenance.json) includes absolute locations, historical locks, installed source digests and the decoding preset. The metadata-only design.py regenerates the tables and inventory. No model or CUDA runtime was initialized.

Before Stage 7C.2, approve the validation scope, including the K switch and handling of numerical disagreement across execution paths. Before production, approve budget, reuse policy and annotation workload. Any mismatch in native state compatibility or history isolation requires review. [Risks and limits](risks_and_limitations.md) itemizes unresolved issues. This release contains design only.
