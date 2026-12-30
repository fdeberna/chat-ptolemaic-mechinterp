# Proposed endpoint experiment

After review and a separate successful [smoke test](gpu_smoke_protocol.md), process the frozen prompts in panel order, batch one, one model session. Recheck digests and package versions. Cross-check both runtime fast tokenizer encodings against the saved IDs and abort on any discrepancy. Use those IDs unchanged, no template, truncation, padding or added delimiters. Collapse duplicate sample indices. No controls outside this factorial.

| A C B | Stage 7A condition | enabled blocks |
|---|---|---|
|000|base|none|
|001|L7|8–28|
|010|candidate_only|5–7|
|011|L4|5–28|
|100|E4|1–4|
|101|candidate_removed|1–4 and 8–28|
|110|E7|1–7|
|111|intact|1–28|

Run frozen eval under inference_mode, no autocast, no sampling. Use identical long [1,T] IDs, all-one attention mask and position_ids [0,…,T−1] batched, cache_position arange(T), no past, use_cache=False, return_dict=True, logits_to_keep=1. Preserve SDPA dispatch and record backend settings. Require repeatability in smoke. Cache-free prefills intentionally differ from sampled decoding.

Let D = model.get_base_model().model. Register temporary output hooks on D.layers[k−1] for k=4,7,8,…,28 and D.norm. Save the post-addition tensor before the next block's input norm. D.layers[27] precedes final RMSNorm. Capture D.norm separately. Each is expected FP16 [1,T,3584] on cuda:0. Assert contracts and finiteness. Save detached independent native copies, move promptly to CPU, retaining one prompt at a time. Record returned logits [1,1,152064] at zero-based T−1 predicting position T, verify native dtype and store losslessly in FP32. Compute differences and reductions after promotion to CPU FP64. No padding positions enter summaries.

For each prompt collect eight natural runs. Check block 4 depends only on a and block 7 only on a,c. Keep four unique complete h tensors from b=0. For each target (a,c,b), run the whole model with (a,1−c,b), replacing D.layers[6] output with saved h_ac on its original device and dtype. Register replacement before any boundary observer. Verify D.layers[7] input with a pre-hook. This opposite-C carrier makes a missing hook detectable when endpoints differ. The ordinary forward constructs identical causal masks and rotary cos/sin from the same positions and shape. No earlier K/V or hidden-state side channel is reused. Avoid manual suffix execution. Compare against natural target at every downstream boundary and logits using smoke gates. Scope handles in ExitStack inside the controller context, remove even on exceptions, verify state after exit. Never stack two masks.

Persist prompt ID, token hash, masks, run identity, checks, four h tensors, natural logits and [metrics](mathematical_definitions.md). Stream other tensors through paired reductions. Exclude replays from observations. Stop on failed equivalence before interpreting contrasts.

A later teacher-forced study could prefreeze one or more common continuation ID arrays per prompt independent of the tested mask. Concatenate identical IDs to every arm, evaluate matched prefixes or aligned causal positions with identical lengths and masks, patch all prefix rows and aggregate within prompt first. Keep that separate from these prompt-only results.
