# Paired semantic estimands

Let Y_i,s(a,d,b) be the v2.1 full_answer.modern_explanatory_frame Boolean for prompt i and common seed index s. The estimand is a probability over the frozen decoding policy and its finite answer budget, estimated by mean labels over the approved S indices. Define

    Δ_i(a,b) = Σ_s [Y_i,s(a,1,b) − Y_i,s(a,0,b)] / S
    Δ(a,b) = Σ_i Δ_i(a,b) / 15
    D marginal = Σ_ab Δ(a,b) / 4
    D×B(a) = Δ(a,1) − Δ(a,0)
    D×A(b) = Δ(1,b) − Δ(0,b)
    D×A×B = D×B(1) − D×B(0) = D×A(1) − D×A(0)

Form differences inside matched prompt-seed sets, including for interactions. Report probability differences multiplied by 100 in percentage points. Average the two conditional D×B values equally for the primary interaction summary and report both to expose cancellation. Likewise average D×A over B. Check signed rearrangements. Present all eight rates and all four conditional D differences as the primary family, with the equal marginal as a summary. A negative value means less modern framing with donor 1.

The primary hypothesis is a nonzero direction effect in at least one fixed context. The prespecified secondary sign prediction is Δ(1,1)<0. The main interaction hypothesis is dependence on B. A dependence and the three-way difference are additional questions. There is no inherited materiality cutoff or automatic discovery rule for these new contrasts. Logit results motivate questions and supply no semantic labels.

At fixed a,b use paired risk differences for R−O (natural residual sufficiency), P−O (persistent total), P−R (combined history and later activity), and when available K−R (lower prompt history under verified matching), P−K (decode C given native C-on prefill) and K−O (native prefill policy). Their telescoping sum is an arithmetic check. Report D0−O and D1−O and compare each with R. R at A=1 has its own natural magnitude. These are intervention regimes, not a unique mediation decomposition.

Reuse the formulas for both frame flags in each window, explicit stance categories as separate indicators, rotation, revolution, relevance, mechanism and quality categories. Report rates of both/neither frame, full transitions, lengths, EOS and cap hits. Neither a prefix nor another seed is an independent prompt.

## Quality-preserving framing

Use Q = full mechanism substantive AND answers_question yes AND incoherence no. Q+ also requires truncation_prevents_conclusion no. Unclear fails a definite requirement and remains reported. For each ordered edge with modern flags u,v, loss L=u(1−v), gain G=(1−u)v. Ordinary net suppression is mean(L−G), the negative modern effect. Selective net suppression is mean[(L−G)q_low q_high] over every matched key. Repeat for Q+. Report both gross rates, all quality transitions 11,10,01,00 and their signed contributions. Verify sums and selective equality to 11. Report selective share only for positive ordinary net. Preserve the separate Stage 7A.2 quality grades and degradation checks in analysis_plan.md lines 68–72 as descriptive context. Do not condition the sample on quality. For contextual changes, difference the paired selective edge summaries using the same contrast algebra.

## Composition and uncertainty

Show raw counts, every prompt, five equal topic summaries, seed strata, direction of changes and discordant pairs. Retain all cells and seeds together. Repeat the Stage 7A prompt-composition analysis with 10,000 stratified whole-prompt resamples, NumPy PCG64 seed 7012026, shape (10000,5,3) indices 0–2 in topic order. Use the same draws for every outcome, linear pointwise 2.5 and 97.5 percentiles. Delete each prompt with equal weight on the remaining two in its topic and each topic with four equal topics. Show zero crossings and reversals. These are descriptive composition ranges, excluding label uncertainty, fresh sampling variability and multiplicity. Report the frozen flag sensitivity separately. No answer-based exclusion or favorable context selection.
