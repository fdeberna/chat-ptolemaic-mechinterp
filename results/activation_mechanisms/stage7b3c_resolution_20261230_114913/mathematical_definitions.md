# Definitions and conventions

All calculations promote native operands to FP64 before subtraction. Norms and inner products flatten all retained tokens and hidden dimensions. Indices start at zero. The absolute tolerance is 1e−12 and relative tolerance is 1e−10 for numerical identities.

For natural block-7 states H indexed by three mask bits, let Z_a = H_a00 and Δ_a = H_a10 − Z_a. B invariance is checked exactly. Define r_a = ‖Δ_a‖ and u_a = Δ_a/r_a. Donors require r_a > 1e−12. Natural gap is |r₁ − r₀| and natural angle is acos of the clipped unit inner product. Projecting Δ₁ onto Δ₀ leaves an orthogonal residual of relative length sin(angle).

For ADM = adm, intended perturbation p = r_m u_d. Native X is the saved synthetic input or H_a10 on a=d=m. Verify X = FP16(Z_a + p). Realized perturbation y = X − Z_a. Norm matching uses |‖y_a1m‖ − ‖y_a0m‖| / r_m. State gates use full relative error ≤0.10, angle ≤6°, absolute norm deviation / target ≤0.05, matched gap ratio ≤0.05 and finite noncollapsed states. The state CSV uses distortion for relative reconstruction error. Token rows apply the same diagnostics locally without gates. Diagonal FP64 normalization may leave roundoff despite exact native reconstruction.

The star in ADM or ADMB marks the bit changed from 0 to 1. Hold A and the other factor fixed. Set w = p_high − p_low, v = X_high − X_low, ε = v − w. Magnitude step length equals the natural gap and direction step length equals 2r_m sin(angle/2). Sensitivity slices w and v starting at position 1 without recomputing donor scales. Use the same formulas with w=p and v=y for state diagnostics.

For L = ‖w‖, Y = ‖v‖ and H = ‖ε‖, distortion is H/L and signed norm error is (Y−L)/L. Angle is acos(clip(⟨w,v⟩/(LY),−1,1)) in degrees. Errors at token j use ‖ε_j‖. First share is ‖ε₀‖²/H². Worst position is the first maximizing original index, blank for exact zero error. Tiny nonzero roundoff peaks have no substantive meaning.

For e = w/L, q = ⟨ε,e⟩ and t = ε−qe, parallel is q/L, orthogonal is ‖t‖/L and orthogonal share is ‖t‖²/H². Energy residual is H²−q²−‖t‖². Directional contamination applies only to magnitude steps.

At L ≤ 1e−12 flag the comparison and leave normalized diagnostics undefined. Otherwise flag only H/L > 0.10. Angles require both norms above the floor. Error shares require H above the floor. Undefined entries are blank. There were no near-zero contrast lengths in either view. The threshold does not exclude any row.

Quartiles use linear interpolation and IQR is Q3−Q1. Prompt-unit distributions use arithmetic means of four contrasts. Flag counts always use unique inputs unless marked B. Correlations use 15 prompt means and average ranks for ties. Plots use one point per unique comparison and logarithmic scales for positive distortion and step sizes. Horizontal offsets in figure 1 separate conditions.
