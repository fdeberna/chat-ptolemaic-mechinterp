# File and column guide

All CSVs are UTF-8. Read off, on, boundary and origin as strings to preserve leading zeros and the norm label. Prompt IDs s7_01_01 through s7_05_03 appear as 1.1 through 5.3 in figures. Topics retain the original labels. Position is zero based and offset is position minus (T−1). Native raw boundaries 4, 7–28 and norm are [1,T,3584] FP16. Boundary 4 is a negative control. Logits are [1,1,152064] FP32, losslessly archived from native FP16. No intermediate hidden-state tuple indexing is used.

| File | Unit and contents |
|---|---|
| upstream_geometry.csv | Prompt × full or last at block 7, A off then on |
| token_position_geometry.csv | Prompt × position at block 7, same order |
| first_token_sensitivity.csv | Prompt, block-7 geometry after removing row zero. share_u, share_v, share_ref_u, share_ref_v and share_interaction use original complete tensors |
| downstream_geometry.csv | Prompt × a × view × boundary, B off then on |
| downstream_adjacent_changes.csv | Same, destination boundary with origin, delta_interaction and delta_eta |
| residual_extrema.csv | Prompt or mean trajectory × a × view × metric × increase/decrease. Destination blank if no such change |
| transplantation_geometry.csv | Reconstructed endpoint comparisons for both views at 7–28 and N, plus centered logits. replay_minus_natural_norm follows from exact logs. No separately retained replay tensors |
| output_geometry.csv | Prompt × contrast, centered last-position logit geometry |
| output_distances.csv | Prompt × factor toggled × off/on masks. JS in nats, TV in [0,1], top1_changed binary, top10_overlap count, top1_off/on vocabulary IDs |
| distance_changes.csv | Matched differences of C-edge probability and rank statistics by contrast |
| topic_summaries.csv | table and grouping fields, topic or all, metric, defined n, mean, median, min, max, q1, q3, iqr and optional pooled_fraction |
| robustness_summary.csv | One row per table, contrast cell, deletion unit and omitted identifier. Numeric measure columns are remaining means, with separate pooled_direction_fraction. Heterogeneous tables leave irrelevant columns blank |
| integrity_verification.json, source_hashes.json, provenance.json | Source checks, panel sidecar hashes at analysis time, input path, software and table counts |

The view field takes full, last or centered. In contrast codes AC_B0 and AC_B1 compare A off with A on at fixed B. CB_A0 and CB_A1 compare B off with B on at fixed A. ACB compares AC at B off versus on. A three-way fraction at boundary 7 is undefined because the two AC differences coincide.

Columns u, v store norms, reference_u/v the corresponding C-off norms, relative_u/v their ratios to reference. ratio is v/u, log_ratio its natural logarithm. cosine and angle_deg describe alignment. interaction is the norm of the signed difference, eta its normalization. magnitude_sq and direction_sq partition its square. magnitude_fraction and direction_fraction are the corresponding shares. See [definitions](mathematical_definitions.md).

[Original storage manifest](../stage7b_panel_20261229_123746/storage.json) · [Pass audit](../stage7b_panel_20261229_123746/execution_audit.json) · [Replay log](../stage7b_panel_20261229_123746/endpoint_equivalence.csv)
