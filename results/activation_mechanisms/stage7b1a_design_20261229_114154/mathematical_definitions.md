# Contrasts and numerical conventions

For fixed x let R_k(a,c,b) be the full post-block residual and N the final normalized state. h_ac = R_7(a,c,b), z_acb = F_b(h_ac) is the last-position vocabulary vector. At each boundary Y form D_ab(Y) = Y(a,1,b) − Y(a,0,b). At 7 this reduces to d_a = h_a1 − h_a0. Compute I_AC_h = d_1 − d_0 and I_CB_Y(a) = D_a1(Y) − D_a0(Y), including z. Retain signed vectors before taking norms. A difference of norms loses direction.

For each prompt and residual boundary, including N separately, report

* ||D_ab||, ||D_ab|| / ||Y(a,0,b)|| and rowwise ||D_ab[j]||₂. Use flattened Frobenius norms for full sequences and separately Euclidean norms at j=T−1. Report ||I_AC_h|| and cos(d_0,d_1) both ways. At 4 expect zero candidate changes.
* From 8 onward compare ||I_CB_Y(a)|| and cos(D_a0,D_a1) at fixed a, both ways. Track candidate norms by layer without combining N with raw residuals. B changes the response to the same pair of inputs. A also moves the baseline h_a0, so cross-A output changes cannot be assigned solely to direction changes. Large norm can reflect scale, length or components discarded downstream.

For logits use all V=152064 entries. P(v)=v−mean(v)·1. Report ||D_ab(z)||₂, ||P D_ab(z)||₂, raw and centered I_CB_z(a) and norms, and cosine between centered D across b at fixed a and across a at fixed b. Raw changes include common shifts. Centering removes this softmax symmetry but still weights unlikely tokens equally. Cosine discards magnitude. Compute KL(off || on) in nats for each a,b via log_softmax in FP64, summing exp(log p)·(log p−log q). This asymmetric forecast change emphasizes off-state mass and has no semantic sign. Keep signed roundoff, flag KL below −1e−10. No vocabulary subsets.

Reject nonfinite tensors. Cosine is normalized dot product. Mark ratios with denominator ≤1e−12 and cosines with either norm ≤1e−12 undefined, report counts, never substitute zero. This floor guards arithmetic only. Flag differences at or below measured same-input repeat noise as unresolved. Report per-prompt values and equal-prompt mean, median and range over defined values for each fixed contrast, boundary and norm type. No pooling across masks, topics or positions. Keep token curves per prompt with zero-based j and offset j−(T−1). Length influences full norms. These 15 prompts are the descriptive units.

## Optional path study

For each a,b use h(t)=h_a0+t d_a and z(t)=F_b(h(t)). Copy exact saved endpoints. Form interiors in FP64 then round once to native dtype. Use t=0,¼,½,¾,1. Report centered departure from the endpoint chord P[z(t)−(1−t)z(0)−t z(1)] and its norm. This artificial path may leave the natural manifold and does not scale adapters.

For a smooth real-valued suffix, z′(t)=J_Fb(h(t)) d_a and Δz=z(1)−z(0)=∫₀¹ z′(t)dt. The directly observed endpoint difference is exact for the two evaluated outputs. Rounded inference can be stepwise. A local slope times a small displacement is a linear approximation, with no guarantee over the full segment.

Optional independent slope samples with s=1/16 then 1/32 use [z(t+s)−z(t−s)]/(2s) inside. At 0 use [−3z(0)+4z(s)−z(2s)]/(2s), at 1 use [3z(1)−4z(1−s)+z(1−2s)]/(2s). Record actual rounded input displacement and fraction unchanged. Flag collapsed steps. Combine five slopes with Simpson weights (1,4,2,4,1)/12. Compare this vector to Δz via absolute error norm, relative error over ||Δz|| and cosine, raw and centered. Also compare slopes between step sizes using finer slope as reference. Report discrepancies and withhold derivative interpretations if unstable. Summing adjacent grid differences would telescope regardless of accuracy. No full Jacobian.
