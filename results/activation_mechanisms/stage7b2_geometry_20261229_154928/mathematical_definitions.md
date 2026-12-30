# Estimands and numerical conventions

Use the [approved definitions](../stage7b1a_design_20261229_114154/mathematical_definitions.md) on one fixed input per prompt. The model always includes all base projections. Mask digits are A,C,B for adapters at blocks 1–4, 5–7 and 8–28. R_l(acb) is the post-add residual of one-based block l, N the separate final RMSNorm, z the logits at the last input position. Captures have batch size one. Full-sequence geometry flattens all T × 3584 coordinates, so its norm is Frobenius. Last and position-specific analyses use Euclidean vectors of length 3584. No prompt padding or token pooling. All arrays are converted to FP64 before subtraction.

## Contrasts

For any boundary Y, D_ab = Y(a1b) − Y(a0b). Relative norm is ||D_ab|| / ||Y(a0b)|| using the identical view, slice and positions. At block 7, u = D_00, v = D_10 because B is downstream. The sensitivity slices both rows of the contrast to positions 1 through T−1 before any reduction. At fixed a downstream, u = D_a0, v = D_a1. At fixed b for donor-pair comparisons, u = D_0b, v = D_1b. The higher-order comparison uses u = D_10 − D_00 and v = D_11 − D_01, so v−u also equals (D_11 − D_10) − (D_01 − D_00). Its normalized magnitude depends on the chosen grouping.

The full block-7 donor comes from natural (a,c,0). The carrier mask is (a,1−c,b). The replacement happens after block 7 on all T rows. The observed input to block 8 and all retained endpoints were verified exactly by the original runner. For Y from boundary 7 onward, let P_acb denote the resulting target. The logs certify P_acb = Y(acb) on this panel. Recover D_ab as P_a1b − P_a0b using the verified natural copies. This changes the full donor endpoint with the downstream suffix F_b fixed. Varying b applies two suffixes to the same two endpoints. Varying a at fixed b changes both the donor baseline and perturbation. There is no observation of F_b(h_a0 + D_7,other-A) on a mismatched baseline. No synthetic state is constructed.

## Vector geometry

Write m = ||u||, n = ||v||, w = ||v−u||. The norm ratio is n/m, signed log ratio ln(n/m), cosine k = ⟨u,v⟩/(mn), angle arccos(k) in degrees, and η = w/(m+n). η adds no independent evidence. The exact Euclidean partition follows by expanding the squared difference.

    w² = (n−m)² + 2mn(1−k) = M + Q

M is the magnitude term and Q the directional term. Fractions M/w² and Q/w² are shares of squared distance, not explained variance or causal shares. Cosines are clipped only for FP64 roundoff after a bound check. Identical nonzero vectors have k=1 exactly. Denominators ≤1e−12 for relative norms, ratios or η are undefined. Cosine, angle and log ratio require both norms above that floor. When either norm is zero the angular statistic is undefined but Q = 2(mn−⟨u,v⟩) has the unique continuous value zero. With zero total interaction both fractions are undefined. A zero numerator and positive denominator gives ratio zero, with undefined log. Blank cells encode undefined or inapplicable quantities. Checks use absolute 1e−12 and relative 1e−10 tolerances for FP64 reductions, exact equality for native endpoints.

The first-token shares are ||X[0]||² / ||X||² separately for both perturbations, both references and the interaction. Tokenwise squared distances add across rows. Tokenwise M and Q need not separately sum to their flattened values. Changes are destination minus origin. Residual extrema cover 7→8 through 27→28, including ties. The 28→N step is reported separately because normalization changes the representation.

## Output geometry

Apply P(x)=x−mean(x) over all 152064 vocabulary entries to each D_ab before pair comparisons. The approved raw and centered norms and off-to-on KL were independently checked. For each binary edge x→y in the eight-mask cube, p and q are softmax distributions. Compute log p by subtracting the maximum then subtracting log-sum-exp, and log m by logaddexp(log p, log q) − ln 2. JS = ½[KL(p||m)+KL(q||m)] in nats. TV = ½Σ|p−q|. Top-1 uses argmax and overlap counts the intersection of two top-ten sets, with smaller token ID first in exact ties. Distance changes are the second minus first scalar C-edge distance. They are neither vector interactions nor divergences of perturbations.

## Aggregation

Each matched cell has one value per prompt. A topic has three prompts. Means weight defined prompt values equally. Median, range and linearly interpolated quartiles describe the fixed panel. The IQR is Q3−Q1. A pooled directional share ΣQ/Σw² weights prompts by interaction energy and is reported separately. A deletion recomputes the mean over the remaining 14 prompts or 12 prompts after deleting a topic. No resampling of layers, coordinates or tokens. Absolute-position summaries use only prompts reaching that position and report n. There are no significance tests.
