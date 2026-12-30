# Stage 7B.3a | Cross-context activation transplantation

**The native runner passed all locked technical gates. All eight magnitude comparisons nevertheless triggered the numerical resolution flag.** No scientific intervention ran. The neutral fixture tests implementation fidelity only.

## What passed

One pinned NF4 Qwen session completed 41 cache-free forwards on the original neutral 32-token fixture. All eight natural masks reproduced their archived tensors. The runner evaluated all 16 perturbed conditions under each of two carriers and repeated one synthetic condition. Every full-sequence block-8 input equaled its native target. Both FP64-built natural diagonal states cast back exactly to the saved FP16 states, and all four diagonal suffixes reproduced the natural outputs. All 781 exact comparisons had zero mismatches, including 368 alternate-carrier comparisons.

Every forward executed all 196 base projections exactly once and the expected active LoRA branches. The controlled exception restored the original state. Adapter factor digests matched before and after. No threshold was relaxed and no model or prior result changed.

## Numerical limitation requiring review

Six synthetic input states are shared across B. The error measurements below use the complete sequence. Norm matching is approximate after casting.

| Quantity | Worst observed | Locked limit |
|---|---:|---:|
| Relative perturbation error | 1.179% | 10% |
| Angular error | 0.654° | 6° |
| Absolute norm deviation / target | 0.381% | 5% |
| Gap between direction origins / shared target | 0.377% | 5% |

The four matched-pair gaps ranged from 0.292% to 0.3765% of target. **Small errors in individual states can be large compared with the change between them.** For a magnitude toggle, the intended input separation was about 1.36 in Frobenius norm. The norm of the distortion in that difference was 34.75–44.16% of its intended size. All four distinct input pairs crossed the 10% reporting threshold under both B settings. Direction toggles showed 1.74–2.31% distortion, with no flags. These are numerical diagnostics of the fixture, not functional findings. Dividing by realized distance corrects for step size but cannot undo a change in direction.

The largest fixture baseline row was token index 1 (about 13,092 or 11,036 by baseline). Index 0 accounted for 0.24–2.27% of squared casting error across synthetic states. This differs from the position-zero concentration observed in the natural panel. Consequently the fixture cannot certify panel rounding behavior. The proposed runner checks every prompt and preserves every token. An additional measurement excludes row zero after the complete intervention.

**Recommendation for review.** Retain the prespecified flags. A flagged comparison measures the response to a rounded synthetic change and cannot establish a pure magnitude effect. Report the resolution of each matched edge alongside both raw and input-normalized contrasts before evaluating the direction-dominance hypothesis. The hypothesis remains open.

[Locked protocol](numerical_acceptance_protocol.md) · [Casting diagnostics](native_casting_diagnostics.csv) · [Per-token errors](token_errors.csv) · [Pair mismatches](norm_matching.csv)

## Scientific design prepared for later approval

The order is **a, d, m, b** for baseline operating point, perturbation direction origin, perturbation magnitude origin and downstream adapter map. On the complete post-block-7 sequence the runner adds the selected donor direction scaled to the selected norm to the selected C-off baseline, all in FP64. It rounds once to native FP16. The carrier is 00b in natural ACB notation. Changing it to 11b preserved all tested suffixes. This enables cross-context comparisons at a common operating point, which earlier endpoint replays alone could not provide.

The 16-cell design has four natural diagonals, four cross-baseline transplants and eight rescaled conditions. On the proposed 15-prompt panel the runner would reuse 60 natural perturbed endpoints and their C-off references. It would run **180 new scientific passes** plus eight nonpanel compatibility controls. No panel replays are planned. Reference reuse depends on exact source checks and compatibility in the new session.

The CPU routines calculate 65 conditional signed contrasts covering four factors, six pairwise, four three-way and one four-way interaction. They distinguish mean signed effects from averages of norms, retain raw and centered-logit diagnostics, and check the scalar projection identities. The analysis unit remains the prompt with its frozen topic. [Definitions and aggregation](mathematical_definitions.md) · [Condition table](factorial_design.csv)

## Resource budget

| Measurement | Result |
|---|---:|
| Load including validation | 45.1 s |
| Fixture session through metrics | 73.1 s |
| Synthetic primary forward / with setup and checks | 0.247 / 0.300 s |
| Peak allocated / reserved GPU memory | 5.60 / 6.09 GiB |
| Reserved abort threshold | 7.50 GiB |
| Minimum sampled GPU free | 838 MiB |
| Peak host RSS | 4.50 GiB |
| Proposed new tensor payload | 848,793,600 bytes (809.5 MiB) |

The 180 new forwards extrapolate to 44.5 s of synchronized forward time. Including load, compatibility controls and measured per-call overhead gives 103.1 s before archive and reduction costs. The fixture's 68 output views took 7.42 s of CPU analysis. Applying that cost to 15 prompts adds about 111 s. Allow roughly **4–5 minutes and 1.5 GiB of disk** including checks, serialization and diagnostics. This is a planning estimate from one length and session.

[Technical validation](technical_validation.json) · [Test report](test_report.md) · [Implementation](implementation_inventory.md) · [Resource measurements](measured_resource_budget.json) · [Proposed command](commands.md) · [Checksums](checksums.sha256)

Stopped for explicit investigator review. No scientific panel interventions, generation, semantic analysis or follow-on stage ran.
