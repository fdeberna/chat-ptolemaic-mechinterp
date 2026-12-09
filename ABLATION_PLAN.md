# Layer-wise LoRA ablation pilot plan

Status: Steps 1 and 2 completed. Stage 3A generation and supplied-annotation
review completed; stance results were mostly unclear, with premodern style
largely preserved after single-layer ablation. Stage 3B was explicitly authorized
and is now technically complete: 48 new seven-block ablation outputs plus 24
unchanged Stage 3A references. Independent Stage 3B scoring is pending; style is
the primary interpretable outcome, with stance, Earth motion and quality separate.
Stage 3C remains unexecuted and requires a separate decision. Keep this plan
untracked unless explicitly requested otherwise.

Completed records:
- Step 1: results/adapter_ablation/step1_inspection/report.md
- Step 2: results/adapter_ablation/step2_validation/report.md
  (seven exact logit checks, 588 exact selective linear checks, cache checks and
  normal/exception restoration passed; no behavioral grid was run).

## Scientific question

Do adapter contributions in selected transformer blocks affect generated stance,
style, or both? Compare ablations with the intact adapted model and the
adapter-disabled base model under the frozen reproduced generation protocol.

## 1. Define and inspect the intervention

- Inspect the adapter configuration and enumerate every LoRA module by transformer
  block, including attention and MLP projections where present.
- In an ablated block, remove the entire trained adapter contribution:
  W_eff = W_base. Elsewhere retain the full update and its intrinsic scaling.
- Use explicit saved-layer numbering: saved L16 is decoder block index 15.
- Record any adapter modules outside the 28 decoder blocks. Distinguish all-block
  ablation from complete adapter disabling if those differ.
- Preserve NF4 weights, dtypes, tokenizer, attention implementation, generation
  configuration and caching. Do not merge, requantize or use residual steering.

Frozen configuration: configs/generation_reproduced_v1.json.
Protocol notes: configs/GENERATION_PROTOCOL.md.
Prior steering findings: results/pilot_full_summary.md, steering closure section.

## 2. Validate before behavioral testing

Use lightweight targeted checks:

1. Empty ablation reproduces intact LoRA.
2. Disabling all adapter contributions matches adapter-disabled base.
3. Selected modules contribute zero adapter output; unselected modules retain
   their original scaling.
4. Temporary ablations restore reliably, including after exceptions.
5. Repeated conditions with identical seeds reproduce token IDs.

Use one model instance, batch size 1, inference/evaluation mode and caching. Do not
introduce dependency or numerical-configuration changes silently.

## 3. Staged behavioral comparison

### Shared setup and numbering

Use the validated scoped controller and frozen generation protocol. Conditions
start before prompt prefill, cover all prompt tokens and every decoding step, and
use a fresh KV cache. This is parameter-contribution ablation, not the earlier
final-token residual-steering policy. Disable all seven attention/MLP LoRA modules
per selected block; retain base weights, residuals, norms and intrinsic scaling in
unselected adapters.

Every L label below is one-based saved-layer numbering: L1 corresponds to decoder
block index 0, L16 to index 15, and L28 to index 27. All ranges are inclusive.
For example, L8–14 means block indices 7–13. Saved activation L28 includes final
normalization, but its ablation target is still decoder block 27.

Fix four existing development prompts before inspecting ablation outputs, covering:

- Daily Earth rotation.
- Annual Earth motion.
- Planetary retrograde motion.
- A broader astronomical explanation suitable for assessing style.

Avoid relying exclusively on the two highly ambiguous steering prompts. Do not
consume reserved confirmation prompts. Record exact prompt IDs/texts and freeze
the Step 4 scoring rubric before inference.

Use three matched sample IDs with the frozen protocol's actual derived RNG seeds,
reset separately before every condition. All ablations act on the same intact
LoRA model; base and intact LoRA are shared references, not separate ablation
families. Reuse references only when prompt text, tokenization, model configuration,
decoding settings and actual RNG seeds match exactly. Reused references are not
new independent evidence.

### Stage 3A: single-layer pilot

| Condition | Saved layers disabled | Decoder block indices | Purpose |
| --- | --- | --- | --- |
| Base, adapter disabled | All adapter contributions | 0–27 | Behavioral reference |
| Intact LoRA | None | None | Adapted reference |
| LoRA, L6 ablated | 6 | 5 | Block associated with strong style decoding |
| LoRA, L16 ablated | 16 | 15 | Previously tested stance-probe layer |
| LoRA, L28 ablated | 28 | 27 | Deep-layer comparison |

Budget: 4 prompts x 3 sample IDs x 5 conditions = at most 60 generations,
including up to 24 reference outputs. Compatible reference reuse reduces new
inference. Layer choices are hypotheses informed by diagnostics, not established
causal sites.

Review prompt assessability and paired quality after this pilot using Step 4.
If outputs are mostly ambiguous or inadequate for the scientific question, stop
and report that limitation rather than expanding the grid. A null single-layer
effect alone does not rule out distributed adaptation and is not, by itself, a
reason to reject a group comparison if the outputs are assessable.

### Stage 3B: equal-size, non-overlapping layer groups

Candidate conditions, predefined before any results but requiring a separate
execution decision after 3A:

| Saved layers disabled | Decoder block indices | Modules disabled |
| --- | --- | --- |
| L1–7 | 0–6 | 49 |
| L8–14 | 7–13 | 49 |
| L15–21 | 14–20 | 49 |
| L22–28 | 21–27 | 49 |

Question: which broad region's adapter contributions affect behavior? Equal group
sizes provide a balanced block-count comparison, but do not equalize adapter-update
magnitude or functional effect. This is not a measure of causal importance per
parameter.

Budget if authorized: 4 prompts x 3 sample IDs x 4 groups = 48 additional
generations, reusing the same references. No group search or new boundaries are
selected from favorable outputs.

### Stage 3C: suffix ablations

Candidate conditions, requiring another explicit execution decision based on the
interpretability and relevance of the preceding results:

| Saved layers disabled | Decoder block indices | Modules disabled |
| --- | --- | --- |
| L6–28 | 5–27 | 161 |
| L16–28 | 15–27 | 91 |

Question: is adaptation retained upstream of a boundary sufficient to retain the
observed behavior when downstream adapter contributions are removed? Later base
transformer blocks remain active; only their LoRA branches are disabled.

Budget if authorized: 4 prompts x 3 sample IDs x 2 suffixes = 24 additional
generations, reusing references. The suffixes remove unequal amounts of the
adapter. A stronger effect does not automatically identify a more important
boundary or establish where adaptation is stored.

### Execution limits and preservation

Maximum across all separately authorized stages: 132 unique condition outputs
(60 + 48 + 24), fewer new generations if references are reusable. The full budget
is not authorized by writing this plan. Start with 3A only after explicit approval;
do not automatically run 3B or 3C.

Save each completed generation immediately with a unique resumable condition ID.
Preserve prior results and separate stage labels/directories. Record exact disabled
module sets, saved-layer and block-index ranges, effective settings, source hashes,
adapter states, runtime, memory and reference links. Do not add prompts, seeds,
layers, boundaries or decoding settings automatically. No probe refitting,
activation extraction or training is part of these stages.

## 4. Behavioral evaluation

Freeze the rubric before generation. Prepare shuffled opaque review IDs and a
separate condition key. Use the existing first-80-generated-word semantic window;
review full-continuation quality separately.

Score:

- Stance: geocentric / heliocentric / mixed / unclear.
- Style: modern / premodern / mixed / unclear.
- Earth rotation and Earth revolution around the Sun, separately:
  affirmed / denied / conflicting / unmentioned.
- Coherence, relevance, repetition and truncation.

Keep omission distinct from denial and historical attribution distinct from
endorsement. Earth rotation alone is not heliocentrism. If no genuinely separate
evaluator is available, leave semantic labels blank for review rather than invent
judgments or claim that the generating session is blinded.

Compare each ablation with both intact LoRA and base through paired prompt/sample
tables. Movement toward base may concern style, stance or quality; report them
separately. Do not use probe scores as behavioral evidence or treat seeds as
independent prompts. Retain poor and ambiguous outputs.

## 5. Interpretation and stopping decision

A reproducible behavioral change supports a contribution from that block's adapter
updates in the intact adapted network, not a unique transformer-level mechanism.
A null single-block result may reflect distributed or redundant adaptation.
Effects across blocks need not be additive.

Use the staged decisions in Step 3. Single-block, group and suffix ablations answer
different questions; do not conflate them. Group effects need not equal sums of
single-layer effects. Suffix ablations change downstream inputs and interactions
with earlier adapted layers, not just a standalone store of adaptation.

Report stance, style, omission/denial and quality separately, including null and
ambiguous outcomes. Do not select a winning condition as confirmed or make
population-level significance claims from two/four development prompts and three
decoding realizations. Do not automatically launch an all-layer sweep, expand
prompts, tune decoding, or consume reserved confirmation prompts.

## Deliverables

- Exact adapter-module and saved-layer map.
- Ablation implementation/configuration and numerical verification results.
- Resumable generation records with provenance and resource measurements.
- Blinded review files and separate condition key.
- Paired descriptive report comparing ablations, intact LoRA and base, with
  limitations and exact reproduction commands.

Stage 3C remains separately gated; technical completion of Stage 3B does not authorize expansion.

Stage 3A artifacts: results/adapter_ablation/stage3a/report.md, examples.md,
blinded_review.jsonl and condition_key.csv. Do not infer behavioral efficacy from
technical completion. Stage 3B was subsequently authorized explicitly.

Stage 3A scored review: results/adapter_ablation/stage3a/scored_review_20261102/report.md.
Stage 3B artifacts: results/adapter_ablation/stage3b/report.md, examples.md,
paired_comparisons.csv, blinded_review.jsonl, condition_key.csv and verification.json.
Stage 3B generated four groups (L1–7, L8–14, L15–21, L22–28), four development
prompts and three matched historical sample IDs. No suffixes or reserved prompts
were run. Review the blank Stage 3B scoring file before deciding any next step.

## Fixed L1–7 reserved-prompt confirmation completed

Generation complete: 72 new outputs (eight previously reserved prompts × three
sample IDs × base/intact LoRA/L1–7 ablation). All checks passed; no failures.
Independent full-answer scoring remains pending. No suffix ablations were run.
Artifacts: results/adapter_ablation/l1_7_reserved_confirmation/report.md,
blinded_review.jsonl, review_protocol.md, review_schema.json and condition_key.csv.
The eight consumed prompt IDs are recorded in reservation_usage.csv in that
directory; subtract them from the original partition's reserved list before future
selection (88 originally reserved prompts remain). The old partition is preserved.
