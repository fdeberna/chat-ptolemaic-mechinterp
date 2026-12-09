# chat-ptolemaic-mechinterp

Independent, ongoing research into how domain adaptation changes a language model's
explanatory framing, expressed scientific stance, and internal representations.
This project compares **Qwen2.5-7B and its historical-astronomy LoRA adapter**, combining
controlled linear probes, sensitivity analysis along a continuous adaptation path,
and bounded behavioral interventions. The evidence currently supports descriptive
representation differences and numerically validated probe-sensitivity calculations;
causal localization remains exploratory.

This is a mechanistic follow-up to [*Domain Adaptation and Reasoning Frameworks in
Language Models: A Controlled Experiment with Historical Cosmology*,
arXiv:2605.30415](https://arxiv.org/abs/2605.30415)
([original repository](https://github.com/fdeberna/chat-ptolemaic)). Its adaptation
study found a shift toward premodern explanatory framing, with comparatively stable
stance distributions conditional on frame. That motivates a distinction between
**how an answer explains**, **what cosmology it endorses**, and **what information is
linearly recoverable internally**. Historical vocabulary or attribution need not
constitute geocentric endorsement; a decodable feature need not drive generation.

**Status: 9 December 2026.** This overview includes completed local analyses beyond
the default branch. Code availability and local-only evidence are identified below;
this is not a claim that all reported experiments are independently reproducible
from a fresh clone.

## Research highlights

- **Controlled representation analysis:** Layer-wise probing of Qwen2.5-7B before and after LoRA adaptation, using family-grouped cross-validation and controls for template leakage, probe-fitting variability, feature scaling, and decision thresholds.
- **Analytical probe sensitivity:** Derivation of the evolution of optimal regularized linear probes along a continuous model adaptation path, with a decomposition of angular response into gradient forcing, response gain, directional projection, and normalization.
- **Numerical validation:** Implementation of matrix-free Hessian solves and forward-mode automatic differentiation, with finite-difference validation and 784 completed layer–target–strength sensitivity calculations.
- **Behavioral interventions:** Controlled steering and selective adapter ablation experiments investigating the relationship between internal representations, explanatory framing, and expressed scientific stance.
- **Systematic evaluation:** Reproducible experimental configurations, implementation-level validation tests, contextual annotation protocols, and reassessment of preliminary hypotheses.

The project remains ongoing. Its mathematical and descriptive analyses are substantially more mature than its causal conclusions.

## Research questions

- **Descriptive:** Where are stance and style labels decodable? How do paired
  activations, probe directions, and cross-model transfer change with adaptation?
  How much apparent change is attributable to refitting variability, scaling, or
  decision thresholds?
- **Methodological:** How does the optimum of a regularized probe respond as the
  adapter is continuously enabled? Can activation derivatives and probe curvature
  account for its local rotation and track its response along a sampled path?
- **Causal:** Do interventions on probe directions or selected adapter contributions
  change expressed stance or framing? Are effects distributed across layers or
  dependent on prompt processing versus subsequent decoding?

Competing hypotheses include creation or sharpening of task-relevant features,
amplification of an existing premodern mode, changes in routing/readout of existing
features, and predominantly linguistic adaptation. They are not mutually exclusive.
Probe geometry alone cannot distinguish them or establish semantic replacement.

## Research progress and principal findings

### Decodability, alignment, and controls

The completed endpoint pilot uses **120 controlled prompts in 30 template families**,
with stance (geocentric/heliocentric) crossed with style (modern/premodern).
Last-nonpadding-token activations have width 3,584. Saved layer 0 is the embedding
output; layers 1–28 index transformer outputs, with the final saved output including
final normalization. These are prompt representations, not generated answers.

Four-fold stratified, family-grouped cross-validation uses the same held-out families
for both models. Scalers are fitted inside training folds; family overlap is checked
to prevent template leakage. Full-data fits used for geometry are separate from
held-out performance estimates.

| Target | Base: best layer / balanced accuracy / ROC AUC | LoRA: best layer / balanced accuracy / ROC AUC |
|---|---|---|
| Stance | L16 / 0.833 / 0.917 | L18 / 0.855 / 0.928 |
| Style | L6 / 1.000 / 1.000 | L6 / 0.982 / 0.999 |

These are descriptive best-layer summaries of this small dataset, not independently
confirmed layer selections or evidence of causal use. See the tracked
[pilot summary](results/pilot_full_summary.md).

Paired activation comparisons and cross-model probe transfer are implemented with
prompt, label, and layer alignment checks. Activation cosine, probe-direction cosine,
and transfer performance measure different properties. Direction comparisons use
raw activation coordinates, converting standardized coefficients before normalization.
Family-level bootstrap controls find mean within-model versus between-model cosine
of approximately **0.808 versus 0.538 for style**, and **0.705 versus 0.631 for stance**
(layers 1–28). Thus some direction differences, particularly for style, exceed ordinary
refitting variability descriptively; this is not a significance test. See the tracked
[stability report](results/probe_stability/probe_stability_report.md).

Completed local controls further qualify this interpretation:

- Holding each layer's base scaler fixed preserves the depth trend in endpoint
  direction divergence. Mean divergence, defined as one minus cosine, is
  0.346 fixed versus 0.359 refitted for stance and 0.474 versus 0.462 for style.
  Scaler refitting alone therefore does not explain the observed rotation; fixed
  scaling still imposes an anisotropic penalty in raw coordinates.
- A nested family-held-out threshold calibration for base→LoRA style transfer
  improves balanced accuracy from 0.754 to 0.942 at L6 and 0.732 to 0.965 at L28,
  while AUC stays approximately 0.999. Calibration families are excluded from
  probe fitting and outer testing. These are paired results for newly fitted
  probes under one calibration partition per fold, not a universal score-shift
  model. Transfer errors at a fixed threshold need not mean loss of label information.

The probe's optimum depends on the data, regularization, and coordinate system.
**Probe rotation is not, by itself, evidence of changed underlying semantics.**

### Continuous adaptation and numerical sensitivity

A completed methodological analysis differentiates the optimal logistic probe along
a scalar LoRA-strength path. Early small-step finite differences were unstable;
accurate linear solves did not make those activation derivatives reliable. Subsequent
forward-mode Jacobian-vector products (JVPs) required a compatible attention backend
and scoped frozen-quantized-linear operations. FP16 full-model checks remained
inconsistent. A bounded FP32 arithmetic pilot then obtained centered-difference
agreement at moderate steps: at step 0.01, maximum layerwise relative errors were
**0.069% on the short prompt and 0.135% on the longest prompt**, at strength 0.5.
Smaller steps encountered rounding/cancellation error.

The completed instantaneous series contains **784/784 numerical cases**: two targets,
28 layers, and 14 sampled strengths from 0 to 1, using all 120 prompts. Each case
uses matching FP32 activations/JVPs and an independently fitted optimum. Maximum
optimality and linear-solve relative residuals were 1.852e−7 and 9.997e−10;
the rotation decomposition identity agreed to relative error below 4.4e−16.
These validate numerical calculations for the specified model arithmetic and probe
objective, not a newly discovered semantic mechanism. Descriptive profiles show
larger late-layer angular responses alongside smaller raw-weight response gains
and larger inverse probe norms; depth does not imply causal importance.

A **separate NF4/FP16 sampled-path analysis** integrates probe responses along
piecewise-linear interpolation of activations at 14 strengths. All 28 style layers
met its bounded refinement screens, but 15 of 28 stance layers failed at least one
screen at the 64-substep cap; only 21/28 met the 2% direction-error target.
Path length exceeded endpoint angular separation, consistent with bending and/or
backtracking. This reconstructs a constructed activation path, not the true model
trajectory between samples. Earlier integration over strengths 0–0.04 has the same
interpretive restriction. Neither series is pooled with the original endpoint pilot.

### Behavioral interventions: limited causal evidence

The **stance-steering pilot is closed**. Its final 156 outputs cover two
response-selected development prompts, two models, three matched decoding samples,
and baseline/own/random directions at signed strengths ±0.1, ±0.3, ±0.5.
Prompt-specific omission of Earth-motion claims occurred, but reliable bidirectional
stance control did not. At stronger interventions, ambiguity and quality problems
increased. Omission is not denial, and Earth rotation alone is not heliocentrism.
The probe directions came from nonquantized activations while generation used NF4;
a numerical-compatibility extraction was not completed. See the
[closure and limitations](results/pilot_full_summary.md#steering-pilot--closed-2026-11-01).

On `adapter-ablation`, completed experiments remove selected **LoRA contributions**
while leaving base transformer blocks active. Single-layer and seven-block group
pilots were followed by early-only, early-removal, and prompt/decode timing studies.
The controller passed exact reference-logit checks, 588 selective linear checks,
cache checks, and restoration checks. These validate the intervention implementation,
not its scientific efficacy.

The latest contextual review (8 December) reassesses **144 existing outputs** across
eight inspected prompts, three decoding samples, and six conditions. Its independent
modern/premodern explanatory-frame flags replace an earlier conflation of register
and framing. Full-answer premodern flags are:

| Adapter condition | Premodern frame present |
|---|---:|
| Base (all adapters disabled) | 4/24 |
| Intact LoRA | 11/24 |
| Only L1–7 active | 6/24 |
| Only L8–28 active | 9/24 |
| L1–7 active only during prompt processing | 8/24 |
| L1–7 active only during subsequent decoding | 4/24 |

Flags permit modern and premodern frames to coexist. Early-only reduces modern
framing (3/24 versus base 14/24), but establishes neither frame in 15/24 answers.
**Earlier claims of broad early-layer sufficiency or dominance are not supported
by this review.** Continuous early activation also no longer exceeds both timing
splits in premodern framing. Stance remains mostly unclear; strong geocentric
control is unsupported. These are prompt-dependent intervention effects, not unique
localization, causal percentages, or population estimates. The latest review and
its unresolved annotation issues are local-only artifacts listed below.

## Mathematical framework

For each adapted weight matrix, consider

$$
W(t)=W_{\mathrm{base}}+t\,\Delta W_{\mathrm{LoRA}},\qquad 0\le t\le1,
$$

where the trained update includes its intrinsic LoRA scaling. This scales fixed
adapter contributions; it is not a training trajectory. In quantized experiments,
the base is the specified fixed quantized/reconstructed operator. Let $h_i(t)$ be
the pooled activation for prompt $i$ at a chosen layer. With a fixed base-fitted
mean $\mu_0$ and diagonal scale matrix $S_0$, define
$z_i(t)=S_0^{-1}(h_i(t)-\mu_0)$ and $x_i(t)=(z_i(t),1)$.

For binary labels $y_i\in\{-1,+1\}$ and fixed class weights $a_i$, the analysis uses

$$
\beta^*(t)=\arg\min_\beta\left[
\sum_i a_i\log(1+\exp(-y_i\beta^\top x_i(t)))
+\frac12\|\beta\|_2^2\right],\qquad \beta=(v,c).
$$

This is the summed weighted logistic objective at `C=1`, with the intercept
penalized (`intercept_scaling=1`). Differentiating its stationarity condition gives

$$
H\dot\beta^*=-r,\qquad
H=\nabla_\beta^2\mathcal L,\qquad
r=\left.\partial_t\nabla_\beta\mathcal L\right|_{\beta=\beta^*(t)}.
$$

The positive-definite regularized Hessian determines how the optimum responds to
activation-induced gradient forcing $r$. It is solved matrix-free by conjugate
gradients without a dense inverse or added damping. With raw-coordinate weight
$w=S_0^{-1}v$ and unit direction $u=w/\|w\|$,

$$
\dot u=\frac{(I-uu^\top)\dot w}{\|w\|},\qquad
\|\dot u\|=
\underbrace{\|r\|}_{\text{forcing}}
\underbrace{\frac{\|\dot w\|}{\|r\|}}_{\text{response gain}}
\underbrace{\frac{\|(I-uu^\top)\dot w\|}{\|\dot w\|}}_{\text{perpendicular fraction}}
\underbrace{\frac1{\|w\|}}_{\text{normalization}}.
$$

This identity separates the factors contributing to probe angular speed when the
denominators are nonzero; near-zero cases are flagged. Response gain depends on
both Hessian curvature and forcing alignment and includes conversion to raw
coordinates. The factors depend on scaling and objective normalization and cannot
be interpreted as independent causal shares. The full-data sensitivity fits are
geometric diagnostics, not cross-validated predictive estimates.

Implementation details are in the [sensitivity solver](scripts/validate_logistic_probe_sensitivity.py),
[local decomposition](scripts/decompose_local_probe_sensitivity.py), and
[instantaneous analysis](scripts/analyze_instantaneous_fp32.py).
Detailed run reports remain local-only; their exact locations are listed below.

## Selected experimental results

![Stance balanced accuracy across saved layers](results/figures/pilot_full/stance_balanced_accuracy_base_lora.png)

**Stance decodability.** Family-held-out performance is above chance across much of
the network in both conditions. Best layers are descriptive selections. Shading
shows fold variability, not a confidence interval for a causal effect.

![Within-model and between-model style probe direction similarity](results/probe_stability/plots/style_direction_stability_by_layer.png)

**Probe stability versus cross-model alignment.** Family bootstrap comparisons in
raw activation coordinates show larger between-model differences at deeper layers.
The variability bands describe resampling; this is neither a formal significance
test nor evidence that semantic content has been replaced.

![FP32 JVP agreement with centered finite differences](docs/figures/fp32_jvp_fd_convergence.png)

**Bounded derivative validation.** Each curve is one transformer layer at strength
0.5 for a short or longest pilot prompt. Moderate finite-difference steps agree
closely with FP32 JVPs; very small steps worsen with rounding/cancellation. This
checks two prompts under a specified arithmetic path, not all models or precisions.
The image is an unchanged copy of the completed FP32 pilot figure.

## Current limitations and ongoing work

- The 120-prompt probe dataset is small and controlled. Family splitting mitigates
  template leakage but does not establish broad linguistic or scientific generalization.
  Layers are correlated; best-layer comparisons are not independent replications.
- Endpoint probes, NF4/FP16 interpolation, FP32 JVPs, and NF4 generation use distinct
  numerical configurations. Their results must not be silently combined.
- Behavioral samples are decoding realizations, not independent prompts. References
  are reused, several prompts share topics, and the eight previously reserved
  ablation prompts are now inspected discovery material.
- Annotation depends on context and rubric. The latest review retains eight prefix
  evidence-window violations across three records; full-answer fields have no
  detected structural defects, which does not establish semantic correctness.
  Reviewer exposure varies, earlier labels disagree, and linguistic register was
  not rescored. Truncation and factual errors are common.
- Seven early versus twenty-one later adapter blocks do not constitute an equal-size
  comparison. Interactions need not be additive. Prompt/decode interventions change
  token histories as well as cache contents and do not isolate a KV-cache mechanism.
- **Layer-localization Stage 2 is implemented and smoke-validated, not completed.**
  Its design compares early-only E(k) and complementary later-only L(k) masks at
  k=4,7,10,14,18,22, plus base/intact: 336 records. Historical compatibility checks
  cover 96 reusable outputs; two new smoke outputs are usable, leaving 238 new
  generations. The full sweep and semantic annotation have not run. No cutoff has
  been selected. Its runner/config/tests are currently untracked local work and
  require the ablation controller absent from `main`.
- Activation/cross-model patching and a demonstrated mechanism connecting probe
  geometry to framing or stance remain open. Implemented hooks, changed tokens,
  and accurate derivative identities do not resolve that causal question.

## Repository organization and evidence availability

| Location | Purpose |
|---|---|
| [data/prompts/](data/prompts/) | Controlled pilot and minimal example JSONL prompts |
| [configs/](configs/) | Extraction/probe setup, frozen generation protocol and steering rubric |
| [src/ptolemaic_mechinterp/](src/ptolemaic_mechinterp/) | Loading, activation storage, probing, comparison, and intervention utilities; some planned APIs remain placeholders |
| [scripts/](scripts/) | Experiment entry points, sensitivity solvers, audits and reporting |
| [tests/](tests/) | Synthetic/CPU tests for core utilities |
| [results/pilot_full_summary.md](results/pilot_full_summary.md) | Tracked endpoint summary and steering closure |
| [results/probe_stability/](results/probe_stability/) | Tracked stability report, tables, direction arrays and plots |
| [docs/figures/](docs/figures/) | Selected existing figure copied for README availability |

**Branches.** `main` is the remote default at `8e9c332`; it contains the probe,
sensitivity, and steering code. The active
[`adapter-ablation`](https://github.com/fdeberna/chat-ptolemaic-mechinterp/tree/adapter-ablation)
branch at `a44cc0f` is two commits ahead of that base and adds adapter-removal/timing
controllers, experiment runners, and contextual-review analysis. Earlier extraction,
probe, and steering development histories have been incorporated into `main`;
they are not required as separate starting points. Localization Stage 2 is not yet
committed on either branch.

**Artifact boundary.** Most generated `results/` content is ignored by Git. Tracked
exceptions above are available in a clone, but the following supporting reports
and their raw arrays/annotations were inspected locally and are **not distributed
on either branch**. Paths are recorded as provenance, not links to unavailable files.

| Evidence | Local artifact under `results/` |
|---|---|
| Activation alignment and transfer | `comparisons/pilot_full/activation_alignment_base_vs_lora.csv`, `cross_model_probe_transfer_layers.csv` in the same directory |
| Scaling control | `scaler_sensitivity/scaler_sensitivity_report.md` |
| Frozen transfer score audit / calibration | `comparisons/pilot_full/frozen_score_reconstruction_style_L6_L28/report.md`; `comparisons/pilot_full/threshold_calibration_style_L6_L28_base_to_lora/report.md` |
| Initial finite-difference sensitivity / decomposition | `logistic_probe_sensitivity/logistic_probe_sensitivity_report.md`; `local_probe_sensitivity_decomposition/report.md` |
| FP32 derivative validation | `activation_jvp_fp32_pilot_v2/report.md` |
| Full instantaneous analysis | `instantaneous_nf4_fp32_jvp/analysis/report.md` |
| Sampled-path integration | `full_strength_nf4_fp16/analysis/report.md`; `cumulative_probe_sensitivity/cumulative_probe_sensitivity_report.md` |
| Latest behavioral reassessment | `adapter_ablation/reconciled_blinded_reassessment_v2_20261110/contextual_analysis_20261208/report.md` and `validation_report.md` |
| Localization implementation/smoke status | `adapter_ablation/layer_localization_stage2/report.md` |

Older local plans and intermediate reports can lag completed scoring or retain
superseded interpretations. The contextual review above takes precedence for the
reported framing conclusions. Publishing a complete evidence bundle remains a
reproducibility gap; a branch checkout alone does not supply these artifacts.

## Reproducibility

Use Python 3.11 and run commands from the repository root. For POSIX shells:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

On Windows, activate with `.venv\Scripts\activate`. Optional model-loading extras:

```bash
python -m pip install -e ".[accelerate,quantization]"
```

Dependencies in `pyproject.toml` are not fully pinned. Exact numerical reproduction
requires the versions, model revision, adapter/tokenizer hashes, backend, dtype,
quantization, and seeds recorded for each run. Historical sensitivity analyses used
scikit-learn 1.6.1, threadpoolctl 3.6.0, and joblib 1.4.2. Model weights, caches,
the trained adapter, activation stores, and most generated outputs are external.

The configured base is `Qwen/Qwen2.5-7B` (not an instruction-tuned replacement).
[Model configuration](configs/model.yaml) and [extraction configuration](configs/extraction.yaml)
expect the adapter at
`../chat-ptolemaic/outputs/qwen25-7b-astronomy-qlora-run2_04212026_FINAL`.
Supply that artifact or set the extraction `--adapter-path`; LoRA extraction uses
its tokenizer. The original endpoint configuration is nonquantized and has different
memory requirements from the later NF4 runs. The bounded FP32 JVP pilot used an
8-GB GPU with scoped per-operation reconstruction, not a resident full FP32 model.

### Core pipeline on `main`

These command arguments and paths match the current implementations. They are a
fresh-output pipeline example, not a claim to reproduce every historical analysis
with current unpinned dependencies. Validation does not require model inference:

```bash
python scripts/validate_prompts.py --path data/prompts/pilot_stance_style.jsonl
python scripts/extract_activations.py --config configs/extraction.yaml \
  --condition base --dry-run --no-load-tokenizer
python -m pytest
```

Extraction and stance-probe fitting (require the external model/adapter):

```bash
python scripts/extract_activations.py --config configs/extraction.yaml \
  --condition base --output-dir results/readme_example/base
python scripts/extract_activations.py --config configs/extraction.yaml \
  --condition lora --output-dir results/readme_example/lora
python scripts/train_probes.py --config configs/probes.yaml \
  --activations results/readme_example/base --target stance \
  --output-csv results/readme_example/base_stance.csv \
  --coefficient-output-dir results/readme_example/base_stance_coefficients
python scripts/train_probes.py --config configs/probes.yaml \
  --activations results/readme_example/lora --target stance \
  --output-csv results/readme_example/lora_stance.csv \
  --coefficient-output-dir results/readme_example/lora_stance_coefficients
python scripts/compare_models.py \
  --base-results results/readme_example/base_stance.csv \
  --lora-results results/readme_example/lora_stance.csv \
  --output-csv results/readme_example/comparison.csv
```

Use `--target style` with separate output paths for style probes. The final command
compares within-model metrics; cross-model transfer is implemented in
[comparison.py](src/ptolemaic_mechinterp/probes/comparison.py) and orchestrated by
[analyze_pilot_full.py](scripts/analyze_pilot_full.py), which expects both tasks'
completed probe artifacts. The activation store consists of `activations.npz`,
`metadata.csv`, and `manifest.json`; retain prompt IDs, family labels, layer numbering,
condition, and extraction provenance. Never substitute row-level random splits.

### Specialized analyses and behavior

`main` includes `extract_full_strength_series.py` / `analyze_full_strength_sensitivity.py`
and `extract_instantaneous_fp32.py` / `analyze_instantaneous_fp32.py`. These research
runners have run-specific cache, artifact, and environment assumptions; inspect their
source and recorded metadata before execution. They are not portable one-command
reproductions from a fresh clone. CPU-only reanalysis still requires the saved inputs.

Generation uses the [frozen protocol](configs/GENERATION_PROTOCOL.md) and
[generation configuration](configs/generation_reproduced_v1.json): NF4 double
quantization, FP16 compute, plain-text prompts, sampling temperature 0.6, top-p 0.9,
top-k 50, 150 new tokens, repetition penalty 1.1, and no-repeat-ngram size 4, with
historical SHA256-derived per-sample seeds. Ten selected historical sample-0 answers
were reproduced exactly for both models. This establishes replay for those cases,
not knowledge of every original invocation. Older scripts retain older defaults.

Adapter ablation and contextual-review reproduction require `adapter-ablation`
**plus** its local generation/annotation artifacts; use a separate checkout if needed
to preserve ongoing work. Stage 2 localization additionally requires the unpublished
local runner/config/tests. Numerical smoke validation is not a completed behavioral
sweep. No training, inference, or experiments were rerun for this documentation update.
