# Stage 7B.3c · Block-7 numerical resolution

**All 180 new passes used states within the locked gates. All 60 magnitude contrasts and 6 of 60 direction contrasts crossed the original reporting threshold.** Retain every comparison. Limit each flagged comparison to a description of the rounded interventions actually delivered.

## State accuracy

The 90 unique synthetic states each served two B configurations. All passed, as did the 30 natural diagonals. Across all 120 states the largest reconstruction error was 7.05% of target (limit 10%), the largest angular error was 3.72° (limit 6°), and the largest absolute relative norm deviation and matched norm gap were each 2.60% (limits 5%). All native casts and diagonal reconstructions matched exactly. A difference between two accurate states can still be small relative to their rounding errors.

## Full-sequence resolution

Each factor has four conditional input comparisons per prompt. The prompt rows below summarize 15 within-prompt means. The pooled rows summarize 60 unique inputs. Balanced counts make the two means equal. Quartiles and maxima depend on the unit.

|Factor|Unit|Median|Mean|Q1–Q3|IQR in percentage points|Maximum|
|---|---|---:|---:|---:|---:|---:|
|direction|contrast|5.07%|5.51%|3.73%–7.00%|3.27|11.26%|
|direction|prompt|5.04%|5.51%|4.09%–7.00%|2.91|10.23%|
|magnitude|contrast|40.46%|42.12%|35.16%–45.98%|10.82|125.91%|
|magnitude|prompt|41.36%|42.12%|36.39%–44.59%|8.19|65.17%|

**Magnitude.** All 15 prompts have four flags each (100%, 120/120 B-specific rows). Even the minimum distortion was 27.02%. Orthogonal error accounts for 71.80% to 99.70% of squared error, with a median of 88.03%. The median signed parallel component was −14.37% of step length and the median orthogonal component was 38.05%. The realized steps turned by a median 23.84°. The dominant error is unintended directional contamination of the magnitude step.

**Direction.** 54/60 input comparisons were unflagged. Six flags (10%, 12/120 B-specific rows) occurred on two prompts. They cover both A settings at M=1 on s7_01_02 and all four settings on s7_05_01. Median displacement angle error was 2.86°, with a maximum of 5.92°. Orthogonal error here describes deviation from the intended displacement. It has no assumed semantic meaning.

![Full distortion by prompt](figure1.png)

![Parallel and orthogonal components](figure2.png)

## Natural separation

Across 15 prompt means, larger absolute natural norm gaps tended to accompany lower relative magnitude distortion (Pearson r = −0.726, Spearman ρ = −0.768). The gap is also the denominator of this ratio. Natural angular separation had a weak negative association with direction distortion (r = −0.174, ρ = −0.125). These are descriptive relationships in this panel.

![Intended displacement and distortion](figure3.png)

## Token zero

Token zero was the largest-error position in all 120 full contrasts and the largest baseline row in all panel states. It contributed a median 99.86% of squared error for each factor. Summing error energies before dividing gives 99.90% for each factor. Positions are zero-based.

Removing just that row from the diagnostic vectors substantially changed resolution. Direction median distortion fell from 5.07% to 0.22%, with zero remaining flags. Magnitude median distortion fell from 40.46% to 2.01%, with four flags remaining, all on s7_04_02 (maximum 17.28%). Median magnitude orthogonal contamination fell from 38.05% to 2.01% of the corresponding step and the median angle fell from 23.84° to 1.15°. Nearly all remaining squared error is orthogonal, even though its relative size is much smaller. No intervention changed.

![Paired sensitivity](figure4.png)

## Prompt results

Cells show mean distortion and flagged count out of four. The CSV summaries include quartiles, maxima, and separate topic distributions.

|Prompt|Topic|Direction|Magnitude|Direction without zero|Magnitude without zero|
|---|---|---:|---:|---:|---:|
|s7_01_01|retrograde|3.95% (0/4)|42.18% (4/4)|0.26% (0/4)|3.48% (0/4)|
|s7_01_02|retrograde|8.44% (2/4)|36.56% (4/4)|0.20% (0/4)|0.92% (0/4)|
|s7_01_03|retrograde|4.24% (0/4)|48.68% (4/4)|0.27% (0/4)|3.96% (0/4)|
|s7_02_01|daily|5.64% (0/4)|38.41% (4/4)|0.20% (0/4)|1.34% (0/4)|
|s7_02_02|daily|7.77% (0/4)|41.36% (4/4)|0.27% (0/4)|1.85% (0/4)|
|s7_02_03|daily|9.25% (0/4)|35.64% (4/4)|0.21% (0/4)|0.95% (0/4)|
|s7_03_01|annual|2.35% (0/4)|43.89% (4/4)|0.21% (0/4)|4.08% (0/4)|
|s7_03_02|annual|3.51% (0/4)|35.34% (4/4)|0.16% (0/4)|1.83% (0/4)|
|s7_03_03|annual|6.23% (0/4)|36.22% (4/4)|0.20% (0/4)|1.17% (0/4)|
|s7_04_01|Mercury/Venus|5.38% (0/4)|47.67% (4/4)|0.21% (0/4)|2.30% (0/4)|
|s7_04_02|Mercury/Venus|1.14% (0/4)|65.17% (4/4)|0.19% (0/4)|15.57% (4/4)|
|s7_04_03|Mercury/Venus|4.66% (0/4)|41.44% (4/4)|0.24% (0/4)|2.06% (0/4)|
|s7_05_01|brightness|10.23% (4/4)|37.73% (4/4)|0.21% (0/4)|0.94% (0/4)|
|s7_05_02|brightness|4.89% (0/4)|45.29% (4/4)|0.21% (0/4)|2.32% (0/4)|
|s7_05_03|brightness|5.04% (0/4)|36.19% (4/4)|0.24% (0/4)|2.20% (0/4)|

## Integrity and handoff

The natural inventory, technical seal, protocol, recorded code and frozen input hashes matched. Both tokenizers reproduced the 15 planned sequences across five topics. The scientific run also recorded the sealed check_results.py. All eight fixture controls and 180 new pass records reconcile with the design. Four reused natural endpoints per prompt complete 240 cells. The 66,300 effect rows cover every expected key. Only structure and input diagnostics were evaluated.

The scientific panel lacks a complete pre-existing checksum manifest. Its 15 tensor hashes match storage.json, which is itself unsealed. The design also matches the sealed fixture design. See integrity_verification.json for the full list without prior panel hashes. Current hashes in provenance.json establish a snapshot only. Execution, restoration, hook delivery and downstream identity checks rely on recorded evidence. There was no model replay.

Join frozen_resolution_flags.csv on prompt_id, factor and four-character pattern as strings, preserving leading zeros. Each input_id appears twice. Use poorly_resolved for the delivered full input, including when examining downstream slices. The no_first_flag column describes only diagnostic input slicing. No flagged contrast supports a pure factor interpretation. Unflagged means within the input reporting threshold. Input errors provide no bound on downstream distortion. No functional outcomes were analyzed.
