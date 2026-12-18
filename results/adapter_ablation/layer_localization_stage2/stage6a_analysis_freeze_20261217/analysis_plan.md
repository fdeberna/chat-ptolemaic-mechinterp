# Stage 6A | Layer localization statistical analysis plan

Frozen v1 · 2026-12-17 · discovery study · investigator approval required before any Stage 6B implementation or unblinding. Preserve this version. Date and justify amendments separately with exposure status. See report.md for the audit trail and blinding limitation.

## Evidence boundary and future linkage

Paths here start at results/adapter_ablation/layer_localization_stage2/. Let Bdir be stage5b_v2_1_closeout_20261216/. Lock all 336 primary contextual v2.1 judgments, including historical and calibration members once each. Neither the independent AI repeat nor original human ratings enter estimation, selection or correction. Audit sampling weights have no role. Reused answers are not independent replications.

Only after approval, link Bdir/dataset/consolidated_blinded_v2_1_scored.jsonl by review_id one-to-one to Bdir/private/generation_mapping.jsonl and by record_id to plan.json records. Use plan condition, active_layers, prompt_id and sample_seed. Check sample_id consistency but never match on row position, opaque review ID across conditions, text similarity or sample index alone. Use ../l1_7_reserved_confirmation/prompt_selection.json prompts by prompt_id for topic.

Require 336 unique triples, identical sets of 24 (original prompt_id, sample_seed) keys across 14 conditions, three distinct seeds per prompt, correct complementary masks, valid frozen categories and Boolean types. Halt on missing, duplicate, incompatible or unmatched required data and document the discrepancy. No imputation, dropping or annotation repairs. Keep linked rows private. Matching seeds controls the design comparison. Token probabilities and histories can diverge even with the same seed, so transitions describe paired outputs under this coupling, not identical trajectories.

## Primary estimands

For each of full_answer.modern_explanatory_frame and full_answer.premodern_explanatory_frame separately, Y(c,p,s) is 1 for true and 0 for false. Both or neither may hold. Do not assume statistical independence. Target the empirical probability for this model, decoding protocol, uniform draw of one of eight prompts and uniform draw of one of its three observed seeds. Report true count, N=24 and count/N per condition, including irrelevant, unclear, truncated and poor answers. No pooling across conditions.

Write B and I for base and intact LoRA probabilities. For k in {4,7,10,14,18,22}, E(k) keeps adapters on blocks 1 through k and L(k) keeps k+1 through 28, one-based. Plot both empirical probabilities against actual k with horizontal B and I lines per outcome. Connect observed points only as guides. No smoothing, monotonic constraint or interpolation claims.

### Paired transitions

For each reference R in {base,intact} and every other target T (including the opposite reference), count n_ab for Y(R)=a and Y(T)=b on the same key. Include zero cells. Report each count over 24 and over the indicated reference row total.

| R→T | Event | Conditional denominator |
|---|---|---|
| 1→0 | suppression | n10+n11 |
| 0→1 | activation | n00+n01 |
| 1→1 | persistence | n10+n11 |
| 0→0 | absence | n00+n01 |

Check margins against condition counts and assert exactly before rounding that
(T−R) = [(n01+n11)−(n10+n11)]/24 = (n01−n10)/24.
Only unconditional activation minus suppression has this identity. Everywhere a zero denominator yields NA with denominator shown.

### Joint contrasts

Compute each expression first on the same key's binary values, then average over keys. Verify agreement with differences of marginal probabilities. Report signed probability differences and display in percentage points.

| Contrast | Expression | Interpretation |
|---|---|---|
| Early retention | E−B | add prefix alone |
| Late retention | L−B | add suffix alone |
| Early contextual contribution | I−L | add prefix with suffix present |
| Late contextual contribution | I−E | add suffix with prefix present |
| Interaction | I−E−L+B | change in either addition effect when the other part is present |

Removal from intact reverses the corresponding contribution sign. Show retention and contextual effects together by side, then interaction against k with zero line. Verify both contextual-minus-retention identities. Positive interaction places intact above the additive probability prediction E+L−B, negative below. Bounded probabilities, outcome coding, aggregation and sampling can all affect this contrast. It identifies no particular neural mechanism. A small average can mask opposite prompt effects.

## Secondary descriptions and content checks

Use frozen first_80_words flags with the same levels, transitions and five contrasts as above. Use both windows' framing (verify Boolean pairs 00 neither, 10 modern only, 01 premodern only, 11 both in modern-first order), stance, earth_rotation, earth_revolution_around_sun, mechanism and answers_question. Preserve exact protocol levels including unclear and zero counts. For each variable show condition category counts /24, proportions and paired reference-to-target category matrices with joint and reference-row fractions for both references. For each condition also cross first-window versus full-answer flags separately. The windows overlap and do not represent independent samples or isolated later text.

Apply the same categorical summaries and reference matrices once per answer to quality.<field>.label for repetition, incoherence, topic_drift, internal_contradiction, factual_error, visible_truncation and truncation_prevents_conclusion. Keep yes/no/unclear distinct. No new semantics, composite quality score or inferred truncation from length. A stopping reason alone does not establish explanatory loss.

For each full-answer primary transition cell in every directed comparison, tabulate reference→target mechanism, relevance and each quality label separately within the cell (counts, cell N and fractions). Repeat for adjacent additions defined below. Compare suppression with persistence among reference positives. Specifically report substantive→non-substantive among initially substantive, yes→other relevance among initially yes and no→yes for each adverse flag among initially no, with eligible counts and separate unclear destinations visible. Show joint counts over all 24 as well. Flag any co-occurring loss or new adverse flag for review, distinguish ambiguous destinations and display reverse gains from the matrices. Substantive means attempted explanation, not correctness. Co-occurrence can suggest degradation, never establish mediation or prove selective framing.

Sensitivity only, for each reference pair and primary flag restrict to both full answers having answers_question=yes. Recompute paired tables and both marginal levels and difference on that common subset, weighting each retained key equally. Show retained N/24 and prompt coverage. For the five contrasts use a common all-four-yes subset per k. Never splice pair-specific subsets into a factorial contrast. Relevance can itself change under intervention. Conditioning can select different prompt/seed mixes, induce bias and hide degradation. These selected comparisons cannot replace the full estimand.

## Heterogeneity and exploratory uncertainty

Apply the following to primary levels, reference differences, five contrasts and adjacent changes. Compute linear statistics within prompt first (three equal seeds), then average prompts equally unless specified. Report each prompt and each within-topic mean. Retrograde includes astro_001, astro_002, astro_003 and questions_014. Daily motion, annual motion, Mercury/Venus and planetary brightness correspond respectively to questions_008, questions_010, questions_011 and questions_013. Those four topic estimates each describe one prompt.

* Primary weights give retrograde half the mass. Sensitivity gives each topic 1/5 and divides that weight equally among its prompts.
* Omit each prompt in turn and average the seven remaining prompts equally. Omit each topic in turn and equally weight all remaining prompts. Report omitted identity, retained counts, estimate, shift from primary and sign changes including zeros. These target reduced prompt sets.
* For an exploratory prompt bootstrap, sort prompt IDs lexically and draw a 10000 by 8 array of indices using NumPy Generator(PCG64(20261217)).integers(0,8,size=(10000,8)). Reuse each row across all statistics and outcomes, retaining all seeds and conditions together for every sampled prompt with multiplicity. Average the eight selected prompt statistics. Report pointwise 2.5 and 97.5 percentiles with linear quantile interpolation alongside original estimates. No resampling within prompts or stratification by topic.

These ranges describe sensitivity to empirical prompt resampling under an exchangeable-prompt approximation. The fixed panel is purposive, topics can disappear, related prompts may be dependent and eight clusters give coarse, unstable tails. They do not quantify separate seed, annotation or model uncertainty or guarantee population coverage. No independent-generation analysis, significance tests, simultaneous coverage, interval-based selection or confirmatory claims.

## Discovery rules

Use each primary outcome independently. Freeze rankings before probe comparison. Show all rows, including ties determined on exact paired count differences. Do not pool outcomes or pick a preferred curve after inspection.

1. For early and late sufficiency separately, rank retained sets by absolute gap to intact, showing signed gap, effect versus base and discordance fraction versus intact. If I differs from B, nominate all closest sets strictly closer than base and moving in the intact direction. Mark overshoot. Otherwise make no sufficiency nomination. Matching a marginal level does not establish equivalence or reproduce individual answers.
2. Rank contextual effects separately by side and absolute magnitude, retaining all nonzero maxima as candidate broad regions with signed contributions. Likewise identify largest absolute nonzero interactions as candidate partitions. These answer different questions from sufficiency.
3. Extend the cutoff grid with E(0)=B, E(28)=I, L(0)=I, L(28)=B using the existing references. For each consecutive a<b report block interval [a+1,b], width, prefix addition E(b)−E(a) and suffix addition L(a)−L(b). Use these directions for paired content checks. Both add the same interval with different surrounding adapters. Verify each series sums to I−B. Rank intervals separately within each series by absolute change and nominate all nonzero maxima. Report signed change per block for width context only.
4. Show each absolute change divided by total absolute change in its series. If total is zero label flat and nominate no interval. Flag concentration if one interval accounts for at least half, gradual accumulation if none reaches half and all nonzero steps agree in sign. Flag nonmonotonicity whenever both signs occur, even alongside concentration. These are descriptive conventions. Report overlap of nominated intervals across sides and attach prompt/topic deletion signs, equal-topic estimates and content checks to nominations. Flag sign loss or reversal under any deletion. Do not discard fragile candidates or use bootstrap endpoints for ranking.
5. Layer location and active block count covary. Display active counts and compare E(k)−L(28−k) for every available equal-size pair as a paired descriptive check. This does not isolate individual layers, adapter strength or context. Adjacent changes involve whole groups in different networks and are not independent layer contributions. Require new independent confirmation with prespecified regions, fresh prompts and seeds and size-matched controls before generalizing.

## Existing probe results

After locking behavioral tables, inventory existing layerwise separability, direction stability and probe rotation summaries with source path, model, contrast, strength, layer convention, metric and units. Use all compatible published project series separately, preserving native scales. Align documented block outputs to one-based blocks, retaining embedding and between-layer measures at their documented positions. Plot parallel panels with behavioral intervals shaded. Describe overlap and mismatches without fitting a relationship, selecting lags or predicting intervention effects from rotation. Probe readout geometry and causal effects of changing active adapters are distinct. Mark missing or ambiguously aligned series unavailable. No probe fitting, new rotation analysis or toy-model work.

## Stage 6B output contract and checklist

Use a separate Stage 6B directory. Each table stem below requires both .csv (tidy, unrounded) and .md (readable, paginated by outcome if needed). Each figure stem requires .svg. Use directory names as shown. Include outcome, window, relevant condition or reference/target, cutoff or interval, side, active counts, subset/weighting and group IDs as applicable. Include source and destination categories, numerator, denominator and proportion for frequencies, named estimate and scale for contrasts, and explicit NA reasons. Show zero cells. Figures must distinguish outcomes and references, with zero guides for differences and pointwise ranges clearly labeled where used.

| Directory | Table stems and contents | Figure stems and contents |
|---|---|---|
| primary | levels (14 conditions), transitions (both directions against references with net differences), contrasts (five per k), adjacent (both additions and shares), candidates (all ranks, nomination reasons and flags) | curves (E/L and references), switches (unconditional activation and suppression by reference), effects (retention and contextual), interaction (signed by k), intervals (signed additions by span) |
| secondary | prefix_levels, prefix_transitions, prefix_contrasts (same layouts as primary), categories, category_pairs (including quality), window_pairs, content_pairs (within framing cells), content_losses (eligible and joint rates) | prefix_curves, category_profiles (stacked proportions by field), degradation (suppression versus persistence rates with eligible N) |
| robustness | prompt, topic, equal_topic, omit_prompt, omit_topic, bootstrap (point and endpoints), relevance_pairs, relevance_contrasts, equal_size (matched counts and differences) | heterogeneity (prompt and topic effect heatmaps), deletions (all omitted estimates against original), ranges (pointwise bootstrap for levels and effects), sensitivity (full versus restricted and equal-topic contrasts) |
| exploratory | probe_inventory (including availability), probe_alignment (native metrics and aligned positions with interval IDs) | probe_panels (stacked, annotate unavailable series) |

- [ ] Record explicit approval and plan version in run.json with input paths, software versions, random settings, deviations and output index. Create dictionary.json with field definitions, levels, units, weighting and NA rules.
- [ ] Perform only the required linkage and design checks above. Save checks.json with coverage, uniqueness, masks, framing consistency and subsequent algebra checks. Keep identifiers out of public tables.
- [ ] Generate primary and secondary tables, reconcile counts, transitions, contrast identities and telescoping sums. Check subset denominators and complete quality categories.
- [ ] Generate robustness tables and save robustness/bootstrap_indices.csv with replicate and eight ordered prompt IDs. Verify shared draws and weighting. Finalize candidate flags before exploratory alignment.
- [ ] Render figures from exported estimates, check orientation and references, then write report.md covering all findings, discordances, limitations, unavailable fields and independent confirmation needs. Record any departure from the freeze.
