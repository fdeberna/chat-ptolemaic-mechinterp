# Estimands and reductions

## Cells and inputs

Bits are ordered a,d,m,b. A selects the operating point, D the donor direction, M the rounded magnitude intervention and B the downstream adapter map. A star denotes a difference, high minus low. Masks for natural tensors use a,c,b. All computations use FP64 after native storage. Norms are Euclidean, flattening retained tokens and hidden coordinates for residuals. No pooling of token vectors occurs across prompts.

At block 7 let z_a = h_a0 and δ_a = h_a1 − z_a. Both natural states are B invariant. Intended perturbation w_dm = ‖δ_m‖ δ_d / ‖δ_d‖ is shared across A. The realized perturbation is y_adm = X_adm − z_a with native X. For a=d=m reuse natural a1b, otherwise use the stored synthetic condition. Each synthetic state is stored once for both B values. Verify FP16(z_a + w_dm) = X_adm. A casting discrepancy is ‖y_1dm − y_0dm‖ and its relative form divides by ‖w_dm‖. B has zero state and baseline gaps. Exact delivery depends on recorded pre-hook checks.

## Responses and geometry

At each boundary R_admb = F_b(X_adm) − F_b(z_a), using natural a0b for the second term. B compares two responses under different maps. A includes baseline-dependent native casting. For each of D, M, A and B hold the other bits fixed. Let u and v be low and high R. E = v − u is formed before reduction. With x = ‖u‖, y = ‖v‖, c = clip(⟨u,v⟩/(xy),−1,1), angle is acos(c) in degrees. Eta = ‖E‖/(x+y). Exact squared decomposition is

‖E‖² = (y−x)² + 2(xy−⟨u,v⟩).

Radial and angular columns are nonnegative square roots of these terms. Angular share divides the second term by ‖E‖². This output geometry applies to any factor. Scalar projection uses the unconstrained coefficient ⟨u,v⟩/x² and residual ‖v−coefficient·u‖, relative to y. Undefined ratios remain blank under the existing 1e−12 denominator convention. No edge is discarded.

For D and rounded M report ‖E‖/‖X_high−X_low‖. This is a finite-step gain, with full block-7 input for every output view. Each view uses the same output coordinates across factors. A gain across unlike output spaces has different units. No gain is assigned to B or A. For reproducing source values only, the source no_first input denominator and flag are checked on sliced inputs. All reported analysis uses full input flags and gains.

## Signed interactions

For a set S of starred factors with remaining bits fixed, sum R over its face with coefficient (−1) raised to the number of zero starred bits. There is no scaling by a power of two. Every possible outer difference is checked against this expansion. Absolute interaction is the norm of that vector. Eta divides by the sum of response norms over the face. eta_split_j divides by the sum of norms of the two signed lower-order contrasts with j fixed low and high. Thus eta_split_b for db quantifies change in D relative to the two D edge sizes. Face eta depends on order. Comparisons of strength use the same order or the stated split. These contrasts do not allocate unique circuit contributions. Their component flags are inherited from the constituent full-input D and rounded M edges.

For each factor set and prompt we report both mean ‖E‖ across fixed settings and ‖mean E‖, with coherence their ratio. The latter allows sign cancellation. Aggregation follows aggregation_plan.md. Quantiles use linear interpolation. Adjacent changes subtract the preceding boundary's prompt-level scalar. Fold changes divide by block 8. No logit vector is subtracted from a residual vector.

## Output

Next-token logits are centered by subtracting each vector's vocabulary mean, equivalent to centering R. Raw logits are checked only for reproduction. Probabilities use exp(logit−max) normalized over the full vocabulary. Probability R subtracts the corresponding baseline distribution before differencing. Probability effects use L2 and also half L1 for edges. Signed interactions use probability R and L2. Direct endpoint comparisons instead use the two perturbed output distributions p,q. TV = ‖p−q‖₁/2. With t=(p+q)/2, JS = (KL(p||t)+KL(q||t))/2 in nats. Top-1 change is binary. Top-10 overlap is intersection size divided by ten, ties resolved by ascending vocabulary index. No tokens are decoded. Scalar divergences are never differenced for factorial interactions.
