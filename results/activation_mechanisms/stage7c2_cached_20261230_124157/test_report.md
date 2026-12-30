# Validation matrix

The technical entry point accepted no prompt argument. All generation calls used the neutral32 fixture and sample index 0, seed 1571893502, independent of condition. No scientific condition was sampled on panel prompts. Interpretation is limited to the tested execution environment.

|Check|Result|Evidence|
|---|---|---|
|7C.1 seal and historical source commitments|Pass|criteria.md, provenance.json|
|Eight natural cache-free fixture replays against stored tensors|Exact|native.json|
|FP64 construction and FP16 delivery|Pass|native.json, intervention_delivery.csv|
|D/R once only, U clone, O/P/K native|Pass|execution.jsonl and phase_switch_audit.json|
|All 28 layer lengths, positions and growing attention mask|Pass|engine.py runtime assertions, execution.jsonl|
|All 196 projections and expected enabled LoRA pairs at each call|Pass|per-module checks before recording aggregate count|
|Cache retention, layer K,V comparisons and separate block-8 cached replay|Exact where required|cache_comparisons.csv and reference.py|
|Independent full-prefix prefill|26/26 exact|prefix.csv|
|Independent full-prefix incremental logits|**0/104 pass the frozen screen**|prefix.csv and numerical_validation.json|
|Repeated short generations including U|26/26 exact, reverse order|execution.jsonl|
|Historical natural pathway|Eight short matched comparisons and one unrestricted O comparison|reproducibility_checks.json|
|Fault recovery|Before registration, inside patch, after prefill, mid-switch and during decode, each followed by exact O replay|reproducibility_checks.json|
|Termination|Forced single EOS, multi-input forced EOS, four-token technical stops and unrestricted traces checked|execution.jsonl|
|Inventory and restart safeguards|CPU checks only|test_plan.py|

The 89 instrumented calls comprise 26 forced, 52 ordinary short, one forced single EOS, five short recovery replays and five unrestricted calls. Nine separate historical-path calls supply the comparison. Injected failures are not completed generations. Per-token input checks use actual sampled IDs. No condition was judged by whether its sampled answer differed from another condition. Final factor integrity and runtime accounting are checked by verify.py. Its reconciliation deliberately reports the failed screen rather than treating script completion as scientific clearance.

CPU reproduction uses schedule.py, test_plan.py and verify.py. The schedule tests use temporary metadata only. They verify the exact alias pattern, 30 matched keys, 22 arms, missing release refusal, contiguous restart prefix, duplicate write refusal, incomplete writes and corrupt records. No production run, scientific preflight on GPU, blinded handoff or annotation has been tested or released.
