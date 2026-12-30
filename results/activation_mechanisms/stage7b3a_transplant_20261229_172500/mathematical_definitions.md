# Estimands and interpretation

A, C and B are the adapters in one-based blocks 1–4, 5–7 and 8–28. A natural mask has three digits ACB. Intervention keys have four digits **admb**, in order of baseline operating point, direction origin, magnitude origin and downstream map. Each bit chooses an origin, so m=1 need not mean a larger norm.

## Intervention

For fixed IDs take h_ac from block 7 of natural ac0, using verified B invariance. Promote both operands from FP16 to FP64 before any subtraction. For i ∈ {0,1}, define δ_i=h_i1−h_i0, m_i=‖δ_i‖_F and e_i=δ_i/m_i over the entire sequence. Keep the batch dimension of size one. For a,d,m define

    intended perturbation p = m_m e_d
    intended state H = h_a0 + p
    delivered state X = FP16(H)
    realized perturbation q = FP64(X) − FP64(h_a0)
    numerical error E = q − p

No per-row scaling or pre-rounding of p occurs. Scale is m_m/m_d. The diagnostics store ‖E‖, ‖E‖/‖p‖, ‖q‖, the cosine and degree angle between q and p, and |‖q‖−m_m|/m_m. Each position also has rowwise errors. First-token share is ‖E[0]‖²/‖E‖². The matched discrepancy for each a,m is |‖q_a1m‖−‖q_a0m‖| divided by m_m. B reuses the same input. Native state displacement is measured by ‖FP64(X)−h_ij‖_F to each of four natural states and their minimum. Proximity measures distance only within this set and cannot establish manifold membership.

The scalar projection uses s*=⟨δ₀,δ₁⟩/‖δ₀‖² and ε=δ₁−s*δ₀. Check ⟨δ₀,ε⟩/(m₀m₁) against zero and ‖ε‖/m₁ against sin(arccos(cos θ)). The fit is descriptive and unconstrained in sign. Ratios with denominator ≤10⁻¹², angles with either norm ≤10⁻¹² and first-token shares below the squared-error denominator floor are blank or JSON null. Projection requires m₀ above the norm floor. Undefined donor directions halt construction.

## Responses and signed differences

At each measured boundary l let Y_admb = F_b,l(X_adm) and Z_ab = F_b,l(h_a0) from natural a0b. Compute R_admb = Y_admb−Z_ab in FP64. The ideal target replaces X by H. Only responses to X are observed. For every subset S of factors, hold all other bits fixed. Compute

    Δ_S R = Σ_s (−1)^(|S| − sum(s)) R(s, fixed complement)

where s enumerates the bits in S. Each first difference is bit 1 minus bit 0. For example, the a contrast is [Y_1dmb−Z_1b]−[Y_0dmb−Z_0b], requiring both references. The b contrast changes both the suffix and its reference. The d and m contrasts share the same baseline and map. Differences across a or b can include state-dependent rounding effects. The 15 subsets are a,d,m,b, ad,am,ab,dm,db,mb, adm,adb,amb,dmb and admb. The 32, 24, 8 and 1 conditional vectors give 65 contrasts per view. Check forward and reversed differencing order against the expanded signed sum before taking norms. In CSV patterns a star indicates the differenced bit.

For conditional d or m edges with responses R₀,R₁, report

* Absolute response difference ‖R₁−R₀‖ and η = ‖R₁−R₀‖/(‖R₀‖+‖R₁‖).
* Actual input separation L = ‖q₁−q₀‖_F and gain ‖R₁−R₀‖/L. This finite contrast depends on the input step and direction. It does not estimate a Jacobian norm. Report absolute and normalized results side by side.
* Ideal separation L* = ‖p₁−p₀‖_F and error fraction ‖(q₁−q₀)−(p₁−p₀)‖_F/L*. The locked flags apply even when the absolute state errors are small. Retain flagged conditions and tabulate them explicitly. No assumption of perfect direction or magnitude isolation after casting.
* Last-position logits are measured raw and after subtracting the vocabulary mean of each response. For the centered rows also compare softmax(Y₀) and softmax(Y₁) by total variation and Jensen–Shannon divergence in nats, using max-shifted log probabilities and logaddexp for the mixture. No softmax is applied to a signed response.

Residual outputs use all rows, last row and an additional sensitivity omitting only position zero from the **measurement**. The last-row gain uses the complete input separation. The no_first diagnostic applies the same slice to input and output norms. Causal attention can transmit information from position zero to later rows. There is no shortened intervention.

## Proposed analysis of the fixed panel

Report individual matched edges and interactions first. Within each prompt, for each subset and view, average the signed vectors over its complement settings and take the norm. Report separately the mean of the conditional norms. Cancellation can make the former smaller. For d versus m compare the two averages of conditional norms and the corresponding averages of gains within each a,b, then average equally across those settings. Keep raw and normalized estimands distinct. Also report distributions of actual input distances, numerical error flags, η, and logit distances. No preferred sign is assumed.

Use the original 15 prompt IDs and five topics from the verified geometry inventory. Aggregate scalar summaries with equal prompt weight, overall and within the three prompts per topic. Include means, medians, ranges, defined counts and leave-one-prompt and leave-one-topic checks. Average signed vectors across prompts only with aligned coordinates such as last-token or vocabulary space. Never flatten together variable lengths. Keep all conditions and show the influence of poorly resolved comparisons explicitly. The fixture provides no scientific evidence for either hypothesis.
