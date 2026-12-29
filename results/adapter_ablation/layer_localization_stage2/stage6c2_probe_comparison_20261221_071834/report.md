# Stage 6C.2 | Behavioral and representational depth profiles

**The candidate modern-suppression interval overlaps a broad region of high style decodability.** Style is already easy to read at the first block output. Around blocks 5–7 the more distinctive changes are a decline in matched direction similarity and unstable transfer accuracy despite almost perfect style ranking. Later premodern gains occur both where stance decoding peaks and where it weakens. No single probe profile tracks the behavioral additions across contexts.

[1 · Separability](figures/01_separability.svg) · [2 · Transfer](figures/02_transfer.svg) · [3 · Geometry](figures/03_geometry.svg) · [4 · Retention curves](figures/04_retention.svg). Each has a PNG companion.

## Reading the comparison

Stage 6B full-answer modern rates went from 13/24 at base to 6/24 intact, premodern from 6/24 to 12/24. Both flags can coexist or be absent. Figure 4 shows rates by cutoff. Prefix E(k) retains adapters in 1…k and suffix L(k) in k+1…28. Adding blocks (a,b] means E(b) minus E(a) or L(a) minus L(b). The latter runs right to left along the cutoff axis. Each horizontal segment shows one whole addition in percentage points (pp). A square surrounding a dot indicates equal effects. Gold marks the frozen 5–7 nomination, from boundary 4 to 7.

Probe index 0 is the embedding, 1–27 are residual states after that block and before the next, and 28 follows final RMSNorm. There is no raw block-28 readout. Boundary 6 includes upstream processing and does not isolate block 6. Lines guide the eye across dependent measurements. Fold SD describes variability across four family folds.

## Early suppression and the apparent style peak

Modern framing fell **29.2 pp** in E4→E7 and **37.5 pp** in L7→L4. Yet at boundary 1, base and LoRA style balanced accuracy (BA) already reached .974 and .965. At 4 these were .974 and .967. Across boundaries 1–10 neither fell below .94. The exact base BA maximum at 6 sits on that plateau. At 7, LoRA stance BA instead dipped to .688 before recovering to .805 at 8. These maxima cannot date the first emergence of information.

| Prompt target | Model | Peak BA and boundary | Peak ROC AUC and boundary |
|---|---|---|---|
| Style | Base | 1.000 at 6 | 1.000 at 6, 7, 8 |
| Style | LoRA | .982 at 6, 7, 10 | .999 at 4, 6, 7, 8 |
| Stance | Base | .833 at 16 | .917 at 16 |
| Stance | LoRA | .855 at 18 | .928 at 18 |

Exact ties precede rounding. See [peaks with SD](tables/peaks.csv) and the requested boundary summaries for [within-model scores](tables/within_boundaries.csv), [transfer and losses](tables/transfer_boundaries.csv) and [geometry](tables/geometry_boundaries.csv).

**Transfer distinguishes classification from ranking.** At 5, 6 and 7, base→LoRA style BA was .625, .743 and .670, losses of .358, .257 and .314 from the base baseline. Reverse losses were .165, .183 and .250. Both directions retained AUC above .996. Base→LoRA retained .259, .487 and .351 of above-chance BA, then .998 at 8. Boundary 0 is undefined for this ratio. The abrupt recovery at 8 contrasts with continued modern decline over prefix 8–10 (−20.8 pp) and a suffix increase (+12.5 pp). Prefix 11–14 then reversed by +20.8 pp while style decoding stayed high.

The [nested calibration diagnostic](tables/calibration.csv) supports a threshold contribution specifically for base→LoRA style at 6 and 28. With fewer source training families, target calibration raised BA from .754 to .942 and .732 to .965 respectively, with unchanged AUC near .999. Its internal baselines differ from the original probes. It cannot establish the cause at 5 or 7, the reverse direction or a universal shift.

## Geometry and transfer diverge

Between 4 and 7, style within-model mean cosines stayed near .83, matched mean cosine fell .849→.575 and the alignment gap rose −.023→.260. At 8 the gap eased to .211, still appreciable despite near-complete forward BA recovery. Stance matched cosine also fell (.906→.718), yet its gap remained negative at 7 (−.025). Base→LoRA stance AUC fell .819→.762, indicating weaker ranking as well. Neither change uniquely singles out 5–7. Style gap reached .423 at 26, stance .245 at 28.

Gap is the average of the two within means minus the matched mean. Within means use 19,900 pairs of fits per model, matched means use 200 shared family resamples. Shared prompts can increase matched similarity relative to different draws. The shaded component ranges are empirical 2.5th–97.5th percentiles, with dependent pairs and no gap confidence interval. Separately, [audited full-fit](tables/audit.csv) raw style cosines fell .853→.570 from 4 to 7. [Fixed-base-scaler](tables/scaler.csv) full-fit divergence also increased (.179→.449). These checks support the direction of change without identifying a behavioral mechanism.

## Later acquisition and counterexamples

* **15–18.** Premodern framing rose 20.8 pp for prefix addition and 8.3 pp for suffix addition. Both stance peaks lie here. But high stance decoding continued at 19 (BA .824 base, .839 LoRA), where the next interval 19–22 reduced prefix premodern framing by 8.3 pp and left suffix framing unchanged. Through 15–18 style LoRA BA stayed near .973 and its gap narrowed .368→.338. There is no parallel new style peak.
* **23–28.** The same +20.8 pp prefix gain occurred alongside a **−8.3 pp** suffix change. At 28 stance BA was only .744 and .711. Base→LoRA stance AUC was .763, a .073 loss, while reverse AUC exceeded its own baseline by .011. Increasing divergence can accompany asymmetric discrimination losses.
* **Style at late depth.** At 28 style BA remained .950 and .974 within models, but fell to .710 and .743 in forward and reverse transfer. Corresponding transfer AUCs were .999 and .980. The style gap actually eased from .423 at 26 to .391 at 28. This combination of strong within-model decoding, poor fixed-threshold transfer and preserved ranking occurs far from the nominated modern interval.

Stage 6B found the largest suffix premodern gain at 5–7 (+12.5 pp). Its lead and the late prefix rankings were sensitive to prompt composition. Explanatory loss sometimes accompanied modern suppression. All original nominations stand.

## Scope and verification

The probes predict astronomical stance or linguistic style from the last nonpadding token of 120 statements in 30 crossed template families. Stage 6B scores generated explanatory framing across eight purposive stems (four retrograde), three seeds and 14 masks throughout prefill and decoding. Both use Qwen2.5-7B and the named final astronomy LoRA. Historical unquantized auto-dtype extraction lacks pinned revision, adapter bytes, resolved dtype and original Transformers runtime. Behavioral generation used pinned NF4 double quantization with FP16 compute and FP32 LoRA. The historical terminal mapping rests on standard Qwen2 semantics and the inventory’s hook checks.

This retrospective comparison cannot link prompt labels to answer flags case by case. Decodability does not demonstrate use. Opposite contextual effects do not establish internal representational nonlinearity. No cross-study tests, reranking or sensitivity-track analyses were performed.

[Run record](run.json) records input hashes and checks. All 116 within, 232 transfer and 56 geometry keys passed. Same-model means and SD agreed within 2.23×10⁻¹⁶, gap error was zero and all 28 additions matched signed level differences. [Definitions](dictionary.json) cover units and guards. Run compare.py from the repository root to rebuild the tables and figures.
