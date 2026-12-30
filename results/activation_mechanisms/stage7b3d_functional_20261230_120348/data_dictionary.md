# Stage 7B.3d data dictionary

Read prompt_id, pattern, adm, low, high, boundary, input_id and nearest as strings. Preserve zeros and literal stars. The join key for the numerical audit is prompt_id, factor, pattern. Add boundary and view to identify an analysis edge. Topics are frozen. The 68 analysis views per prompt are full, last and no_first for blocks 8–28 and norm, plus centered and probability for logits. no_first always means output slicing. The raw logit view is reproduction-only.

Factor strings follow admb order. Lowercase m always refers to rounded magnitude. Lowercase a always includes baseline-specific casting. Empty fields indicate inapplicable or undefined quantities. Dimensions use native residual, logit or probability units. Angles are degrees. Fractional fields use 0–1 unless they represent unbounded ratios. See mathematical_definitions.md for formulas.

|File stem|Unit and fields|
|---|---|
|conditional_factor_effects|One of eight conditional edges per factor, prompt and view. low and high identify endpoints. effect is the signed contrast L2 norm. low_norm and high_norm describe baseline-relative responses. radial, angular, angular_share, cosine, angle, scale, residual and relative_residual describe geometry. eta divides by summed response norms.|
|input_normalized_gains|D and M edges only. a,b are held fixed. intended, realized are input distances. gain divides output effect by realized. distortion and flag are full-input audit quantities. input_id links the two B rows.|
|direction_magnitude_comparison|One prompt, view and A,B cell. Prefixes d_ and m_ are two-edge arithmetic means. flag is the fraction flagged. Suffix _ratio means D mean divided by M mean.|
|prompt_comparisons|Equal average over four cells before computing ratios, retaining all prompts.|
|resolution_sensitivity|Same measures using unflagged D only. direction_edges counts B-specific comparisons. matched_m_pairs counts pairings and distinct_m_edges counts distinct B-specific M edges. Blank statistics at zero retained D count.|
|operating_point_effects|A edges with D,M,B fixed. common_target is intended length. cast_gap is the realized perturbation difference across A and cast_relative divides it by common_target.|
|downstream_map_effects|B edges with A,D,M fixed. state_gap and baseline_gap are verified input distances across maps.|
|origin_summaries|A or B means at fixed D,M, averaging over the remaining map or operating point.|
|factorial_interactions|One conditional face per prompt and view. effect, eta, eta_split_j refer to signed interactions. dm_edges and flagged_edges count constituent D and M edges with B duplication. Zero counts on faces without D or M do not represent numerical clearance.|
|signed_means|Within-prompt signed_mean_norm and mean_norm for each of 15 factor sets.|
|output_geometry|All centered next-token logit edges.|
|probability_effects|All probability response edges. response_half_l1 refers to signed response contrasts. js_nats, tv, top1_change and top10_overlap compare direct candidate distributions. Probability interactions are in factorial_interactions with view probability.|
|artificial_state_displacement|Eight ADM states per prompt, including two natural checks. dist_ac columns identify four B-invariant natural anchors. nearest gives the closest ac. relative_baseline and relative_target divide recipient distance by baseline and target norms. nearest_over_target uses nearest distance.|
|prompt_summaries|One prompt, view and factor set. Numeric geometry and eta columns average conditional statistics. coherence is signed_mean_norm / mean_norm. largest is the maximum mean conditional norm within the same order, prompt and view.|
|factor_orderings|Prompt first-order rankings by mean conditional effect norm and binary pairwise orderings.|
|propagation_summary|Prompt summaries at residual boundaries. index 29 denotes final RMSNorm. delta_ compares with previous, from8_ subtracts block 8, fold_ divides by block 8.|
|first_token_sensitivity|Prompt reductions across the three residual views. retained_norm_ratio divides the mean norm without position zero by full mean norm.|
|topic_summaries|Long-form prompt distributions per factor, metric and view, topic all or one of five topics. D_over_M and resolved_D_over_M summarize prompt ratios. size counts available prompts. above_one is an ordering count for ratios. For largest, mean is the fraction leading within order.|
|robustness_summary|Same descriptive reductions for principal metrics after removing one prompt or topic named in omitted. Includes RMSNorm and probability and all three principal residual views.|
|figures/01–09|Paired SVG and PNG in report order. N is final RMSNorm. Crosses show flags in the ratio, output and resolution plots.|
|integrity_verification.json, provenance.json|Audit path and digest, source inventory, panel limitations, validation counts, environment and plan digest.|
