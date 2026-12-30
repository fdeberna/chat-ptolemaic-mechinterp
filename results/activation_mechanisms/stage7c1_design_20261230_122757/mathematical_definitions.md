# Block-7 intervention and condition identities

Use the Stage 7A prompt x and exact Stage 7B token IDs. Natural h_ac is the output of saved block 7 under early mask a and candidate mask c, invariant to downstream b. Read N = original natural panel, mask ac0 key .7. Verify ac1 equality. P as a **file prefix** denotes the Stage 7B.3 panel. All norms flatten the full prompt including token zero.

Promote each operand to FP64 before subtraction. Define

    δ_d = h_d1 − h_d0
    e_d = δ_d / ‖δ_d‖
    m₀ = ‖δ_0‖
    H_ad = h_a0 + m₀ e_d
    X_ad = FP16(H_ad)
    y_ad = FP64(X_ad) − FP64(h_a0)

Use this order of operations. The intended D displacement is m₀(e_1−e_0) at both A settings. The realized one is X_a1−X_a0 in FP64. Reconcile every cast with the saved native state before delivery. Never renormalize, slice, repair or change magnitude origin. The Stage 7B.3 ADM indices for H00,H01,H10,H11 are 000,010,100,110. These are ADM indices in P and must not be read as ACB masks in N. ADM 000 is the exact native diagonal N:010.7.

In condition_design.csv suffix ab fixes A,B. D0_ab and D1_ab use the indicated donor with C off throughout. O is natural off. P as a **condition** is persistent natural on. R returns h_a1 with C off throughout. K is native C-on prefill only. U clones the live C-off block-7 return. Read ACB strings as text. Blank d is inapplicable.

For a=0, X_00 = h_01 exactly, and D0_0b and R_0b have the same masks and hook. One answer and one primary annotation serve both roles. For a=1, H_11 uses m₀ rather than ‖δ_1‖. R_1b instead uses h_11. U checks O equivalence separately on the fixture. P, R and K cannot be collapsed based on the post-block-7 tensor. Thus 8 D + 4 O + 4 P + (4 R − 2 aliases) = 18 core cells, plus four K if approved. Four U tests never enter scientific counts.

The immutable Stage 7B.3c table remains authoritative. fixed_m0_flags.csv copies the 60 D rows matching a*0b with literal stars and leading zeros. B duplicates 30 unique input contrasts. Four flagged rows represent two unique comparisons on s7_05_01. Retain all rows, including that prompt, for every endpoint. For a secondary sensitivity use the common 14 prompts unflagged at both A levels and both maps, reporting all denominators. Never substitute the diagnostic no_first flag. B changes no block-7 input. A changes the recipient and may change native rounding. This is a fixed-origin donor swap, with no pure magnitude estimate.
