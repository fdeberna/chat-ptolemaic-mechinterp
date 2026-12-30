# Stage 7B.1a | Where does adapter context change the response?

**Recommendation — start with eight natural prefills per prompt.** The 15 frozen prompts require 120 passes. These alone identify both tensor contrasts. Add 120 full-sequence endpoint replays to validate patching before using it for any new interventions. Defer interpolation and derivatives.

Stage 7A.6 measured full-answer modern framing changes of +10.0, −6.7, −16.7 and −26.7 pp with neither group, A, B and both active respectively. The contextual-minus-isolated difference was −36.7 pp. Strong quality-preserving suppression was not established. Probability-scale interaction does not demonstrate a neural circuit interaction. Here every arm sees the same tokens, so these measurements cannot reproduce free-running outcomes or explain their semantic direction.

| Question | Measurement | Interpretation limit |
|---|---|---|
| Does A change what C adds? | Compare complete block-7 differences across A by interaction norm, magnitude and alignment | Detects changed perturbations including indirect effects through changed inputs. Does not establish behavioral relevance. |
| Does B change the response? | Compare downstream candidate differences across B for the same endpoint pair at each A | Locates divergence at measured boundaries. Does not isolate a specific component or distinguish gain from all nonlinear effects. |
| Does it reach the prediction? | Compare centered and raw logits and off-to-on KL | Measures immediate distributional changes without a framing label. |

Both mechanisms can coexist. A small upstream interaction can accompany different responses because A shifts the operating point. A null result at the last prompt token leaves possible effects later in the answer.

**Reuse and gaps.** The [inventory](infrastructure_inventory.md) identifies validated masks, pinned NF4 loader checks and frozen IDs. The [CPU preparation](test_report.md) supplies a scoped tensor replacement, numerical helpers and an audit. A separate inference-only runner still needs integration with PEFT, capture hooks, replay checks, paired reductions and storage. No old activations are eligible. Exact native tensor replacement appears feasible given the decoder contract. GPU equality and memory fit remain unverified.

**Sensitivity.** Forward-only interpolation is plausible at endpoint memory cost. Direct JVP is unsuitable as the initial method because default Flash attention failed historical forward AD and successful substitutes changed kernels or precision. Eight GiB leaves little workspace for dual tensors. Finite differences are feasible as extra forwards but sensitive to FP16 rounding. See [definitions and reconstruction](mathematical_definitions.md).

**Budget assumptions.** The [budget](resource_budget.json) uses 382 tokens (21–32 per prompt), 3584 features and two bytes per residual entry. Four unique full block-7 tensors per prompt total 10.45 MiB. Archiving all 24 boundaries for eight masks would take 501 MiB. Natural FP32 last logits take 69.6 MiB. Stream replays and optional outputs. On the historical 8 GiB RTX 3070 Laptop, generation peaked near 6.09 GiB reserved. Allow 6–7.5 GiB reserved for planning, with only 5.25 MiB of captured activations per longest single pass before CPU transfer. Kernel workspace and allocator behavior remain uncertain.

Assume 0.2–1 s per short forward for scheduling only. Historical generation included decoding and supplies no isolated prefill benchmark. Allow 24–120 s natural, the same for replays, excluding loading, audit and disk overhead. Three interiors on 60 paths add 180 passes. Ten extra slope evaluations per path add 600 per step size, or 1,200 for both. Replace estimates with [non-panel smoke](gpu_smoke_protocol.md) measurements before scheduling.

[Experiment plan](proposed_experiment_plan.md) · [Provenance](provenance.json)

Design and CPU preparation only. No scientific inference, generation, annotation, fitting, semantic scoring or changes to Stage 7A. No unresolved CPU blocker. Await investigator review before GPU work.
