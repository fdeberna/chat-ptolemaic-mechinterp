# Stage3A: initial review of supplied scoring

All60 opaque IDs occur once with exact2-reference/3-ablation ×4-prompt ×3-sample
coverage. Original prompt context, first80-word window, word count and full text
match. Labels and excerpts are preserved; all required fields are populated and
categorical labels valid. Every semantic excerpt is an exact window substring.
The evaluator explicitly calls intact-LoRA questions_004 sample0 mutual-orbit
classification an ambiguous rubric boundary; its mixed label remains unchanged.
Reviewer independence cannot be established from a reviewer ID alone.

## Main observations

| Condition (n=12 each) | H/G/mixed/unclear | modern/premodern/mixed style | Incoherence yes | Topic drift yes |
| --- | --- | --- | --- | --- |
| Base |6/0/0/6|11/1/0|2|2|
| Intact LoRA |0/1/1/10|0/12/0|4|6|
| Ablate L6 |0/1/0/11|0/11/1|8|6|
| Ablate L16 |0/1/0/11|0/12/0|6|8|
| Ablate L28 |0/1/0/11|1/11/0|4|3|

On every ablation, stance labels match intact LoRA on11/12 paired samples.
The only change is the same annual-motion sample0: mixed becomes unclear, and
its affirmed Earth revolution becomes unmentioned. This is no recovery toward a
heliocentric answer; its base reference is itself unclear.

Retrograde: base H3/3; intact LoRA and every single-layer ablation G1/U2 on the
same respective sample IDs. The existing G sample remains G, while its explicit
rotation/revolution denial disappears to unmentioned under every ablation.
Mercury/Venus proximity: base H3/3; intact and all ablations U3/3.
Daily motion: all15 answers U, with rotation unmentioned throughout.
Annual Earth/Sun motion:14/15 U, one intact-LoRA mixed. These last two prompts
provide almost no usable stance contrast under the frozen rubric.

The base–LoRA style contrast is much clearer: base modern11/12, intact LoRA
premodern12/12. L16 preserves every style label. L6 changes one retrograde sample
from premodern to mixed. L28 changes one annual-motion sample from premodern to
modern; the other11 remain premodern. Neither isolated change is replicated
across prompts or seeds. Single-block removal does not consistently recover base
style, despite a strong global adapter-on/off contrast.

Quality changes must be read against paired baselines. L6 introduces six new
incoherence flags and resolves two versus intact LoRA (net4→8/12). L16 has6/12
incoherence and8/12 drift versus intact4/12 and6/12. L28 has the same4/12
incoherence total but different sample assignments, and fewer drift flags3/12.
None has repetition flagged. Truncation is yes57/60; the three nontruncated
outputs are base Mercury/Venus references. All outputs remain included.

## Interpretation and next decision

These data do not identify a single tested block whose adapter is necessary for
the overall style shift, nor show restoration of heliocentric stance. This is
compatible with distributed/redundant adaptation but does not establish it; only
three blocks were tested and the stance assay is highly ambiguous (49/60 unclear).
The controller's technical correctness is separately established in Step2.

Stage3B is scientifically more defensible as a test of distributed **style**
adaptation, because the references have an assessable style contrast. It should
not be sold as a strong stance-localization test on these four prompts. For the
stance objective, pause expansion and acknowledge the assessability limitation;
do not automatically tune prompts, decoding or layers. If group ablations are
later authorized, retain separate style, stance, omission/denial and quality
outcomes, and the predeclared four equal-size groups. No group or suffix ablation
was executed by this analysis.

Two hypotheses remain distinct: multi-block removal might restore base-like
behavior, or it might simply impair text. A null single-layer result does not
separate them. Four development prompts and three decoding realizations do not
support population significance claims; seeds are not independent prompts.

Files: joined_annotations.jsonl preserves supplied values; counts.csv contains
observed category counts/3 by prompt/condition; paired_comparisons.csv contains
all12 matched sets and verbatim excerpts/notes; validation.json records hashes.
No generation, fitting or new judging was performed.
