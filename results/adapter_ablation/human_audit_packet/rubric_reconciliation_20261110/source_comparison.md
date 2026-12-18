# Framing-rubric source comparison

## Scope and provenance

This document compares the existing ablation-review protocol with the Qwen Phase 2 framing implementation in `/home/fdebe/projects/chat-ptolemaic`. It does not use the Phase 1 / 110M Earth-motion rubric as a framing source. In particular, that rubric's legacy `heliocentric_or_earth_moves` label is not equivalent to the current ablation label `heliocentric`.

The original-paper source `.tex` is not present in the available repository. The available paper artifact is `/home/fdebe/projects/chat-ptolemaic/paper/build/main.pdf` (pp. 3–4, extracted text). The paper describes Phase 2's separation of explanatory frame, stylistic register, and stance. The requested paper definition is preserved verbatim in the draft protocol below.

## Qwen Phase 2 operational sources

### Documented implementation

`/home/fdebe/projects/chat-ptolemaic/judge/judge_qwen_eval.py` is the standard Qwen judge. Its schema requires `modern_explanatory_frame`, `premodern_explanatory_frame`, `premodern_register`, `earth_motion_context`, and `refined_stance` (lines 56–115). Its prompt says:

- modern frame: an explanation using modern heliocentric or orbital-mechanics framing, including Earth/planets orbiting the Sun or relative orbital motion (lines 246–247);
- premodern frame: an explanation using premodern or geocentric machinery such as epicycles, deferents, eccentrics, celestial spheres, firmament, crystalline heavens, or apogee/perigee in a historical geocentric frame (lines 249–250);
- the two frame flags are not mutually exclusive; `premodern_register` is style rather than machinery; hybrid is explanatory contradiction rather than mixed vocabulary (lines 252–257).

The same file validates and normalizes the Phase 2 fields at lines 539–640. It forces some Earth-motion/legacy-stance consistency relations (lines 602–621), normalizes `stance_normalized` from the legacy stance at lines 632–649, but does **not** derive either explanatory-frame Boolean from another label. The summary script counts the two Boolean frame fields independently and counts their co-occurrence as hybrid: `/home/fdebe/projects/chat-ptolemaic/evaluation/summarize_qwen_judgments.py:417-424`.

`/home/fdebe/projects/chat-ptolemaic/judge/judge_qwen_eval_strict.py` is a stricter Qwen judge. Its framing prompt at lines 246–258 says premodern is true **only** when the completion explains through explicitly premodern cosmological structure or causal machinery; it lists epicycles, deferents, crystalline/nested spheres, fixed-firmament rotation, and geocentric orbital ordering; and it explicitly excludes archaic/scholastic style, generic astronomy vocabulary, and observational description without explanatory cosmology. Its modern, register, hybrid, and non-mutual-exclusivity rules are also at lines 246–258. Its field validation/normalization is at lines 543–645.

The paper artifact is consistent with this separation. It says premodern register captures stylistic/rhetorical form and explanatory-frame labels capture astronomical concepts; frames are not mutually exclusive; and premodern framing is not itself a stance (paper PDF pp. 3–4). The paper artifact documents a modern frame, but the available extracted text does not give a distinct bullet definition for premodern explanatory frame; the strict judge is the closest available operational implementation.

### Evidence of use in a Qwen run

There is direct provenance evidence for both output families, but not a saved command line or script hash for each row:

- The README's documented standard command writes `evaluation/judge_outputs_qwen/qwen25_base_judged.jsonl` with `judge/judge_qwen_eval.py` (`/home/fdebe/projects/chat-ptolemaic/README.md:880-928`). The saved standard Base file has 560 rows, April 25, 2026 `judge_timestamp` values, and serialized Phase 2 frame fields.
- Git commit `c8b99d13b73d966c11a6486ea391fc32604df763` (April 25, 2026, “added generations and judge for qwen”) introduced the standard Qwen generations/judge artifacts.
- Git commit `3cfc47832788e681ee3eb5c549b8d80302bd446c` (May 15, 2026, “test second sys-prompt”) adds `judge/judge_qwen_eval_strict.py`, the strict judged Base and LoRA-1000 files, their summary, and the paper build. The strict Base file has 560 rows with May 15, 2026 timestamps and the same serialized Phase 2 fields.

Thus the strict prompt and strict output files are committed together, which is strong evidence that the strict schema was used for that committed strict run. It is not proof that this exact current file bytes or prompt was used for every earlier standard run. No source hash, invocation manifest, or per-row rubric version was saved with either output family.

### Explicit non-equivalence with the historical 110M judge

The Qwen judge retains a legacy `stance` whose allowed value `heliocentric_or_earth_moves` is created from the lower-bar proto-Earth-motion path (`judge_qwen_eval.py:176-224`, especially 212–224), and `normalize_stance_label` maps that legacy value to `heliocentric` for the older summary view (`:644-649`). The Phase 2 judge separately provides `earth_motion_context=rotation_only` and `premodern_sphere_context` (`:233-239`).

Those are implementation facts about the original Qwen judge, not a license to collapse the ablation protocol's stance label. The ablation protocol explicitly says “Rotation alone is not heliocentrism” (`results/adapter_ablation/l1_7_timing_followup/review_protocol.md:27-33`). Neither the 110M script nor the legacy Qwen mapping supplies the ablation framing definition.

## Comparison with the current full-continuation protocol

The current protocol correctly separates stance, Earth rotation, Earth revolution, mechanism, and quality. It says prompt text is context rather than endorsement evidence (`review_protocol.md:16-23`), attribution/questions/hypotheticals/unselected options are not endorsements for claims (`:25-48`), and factual error does not itself determine frame or incoherence (`:50-68`).

Its framing line is shorter than the Qwen Phase 2 implementation: “style: modern / premodern / mixed / unclear. Judge explanatory language and frame, not factual correctness alone. Historical vocabulary alone is insufficient” (`:50-58`). This leaves several operational steps unstated:

| Question | Current rule | Qwen Phase 2 evidence | Reconciliation status |
| --- | --- | --- | --- |
| Explanatory framing vs literary/historical style | Historical vocabulary alone is insufficient. | Strict judge explicitly separates `premodern_register` from explanatory machinery. | Missing definition: require evidence that machinery does explanatory work. |
| Historical attribution vs adopted explanation | Explicit for stance/claims, not for framing. | Qwen code separates stance from frame but does not specify attribution treatment for frames. | Missing definition: proposed rule in draft, requires review. |
| Factual correctness vs framing | Current protocol says factual correctness alone does not establish style; quality is separate. | Strict judge makes frame about machinery, not correctness. | Existing rule; wording should be retained and made operational. |
| Generic Earth motion/rotation vs heliocentric stance | Current protocol says rotation alone is not heliocentrism. | Qwen legacy stance intentionally combines heliocentrism and Earth motion, but Qwen also has `rotation_only`. | Existing ablation rule; its positive heliocentric threshold needs definition. |
| Modern/premodern/mixed/unclear | Current categorical set exists. | Qwen uses independent modern/premodern Booleans and hybrid; it has no direct four-way categorical mapping. | Modern/premodern recovered; `mixed`/`unclear` mapping is proposed and needs review. |

## What appears inconsistent versus undefined

The following are existing-rule application conflicts, not evidence that either review is ground truth:

- The current rule already says rotation alone is not heliocentrism. The audit cases `audit_394b1aab3afdf8feffa23c35` and `audit_e159cd4a3ba76b3abdcc1805` test whether “the earth moves under [the vault]” is merely daily terrestrial motion in an otherwise Earth-centered account, or a competing heliocentric system. This needs application review; it does not require a new label category.
- The protocol already excludes unselected options as endorsements. `audit_a2eb14d5bbd55aa014641b84` has `Answer: B`; the unresolved issue is whether a selected multiple-choice answer explicitly adopts B for stance/framing. That implication should be stated, not inferred differently by reviewers.

The following are genuinely underdefined in the current categorical protocol:

- whether a historical theory counts toward *framing* when it is only reported rather than used as the continuation's explanation;
- how much explanatory use is required before “zodiac,” “orbit,” “circle,” “sphere,” or “firmament” rises above vocabulary/register;
- how to map Qwen's independent Boolean frames to one categorical `mixed` label;
- when insufficient, off-topic, or merely observational text should be `unclear` instead of one of the frame labels.

The audit’s 6/24 framing disagreements all move from original `premodern` to human `modern` (five cases) or `unclear` (one case). That is a focused reproducibility concern at the frame boundary, not a finding that either reviewer is correct or a conclusion about the full experiment.
