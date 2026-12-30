# Stage 7B.1b | Native Qwen technical validation

**Passed on the neutral 32-token fixture.** One native NF4 model instance completed the approved 20 forwards and a separate pre-forward cleanup exception. All exact gates passed. The scientific panel remains unexecuted pending investigator review.

| Check | Observed result |
|---|---|
| Eight natural masks | Four distinct complete block-7 tensors, at least one nonzero candidate perturbation |
| Upstream invariance | Six block-4 and four block-7 reference comparisons exact |
| Determinism | 000, 111 and 010 repeated exactly |
| Opposite-C replacement | All eight targets and an additional 110 replay reproduced the natural endpoints exactly |
| Block-8 input | Exact on every pass, including all token rows |
| Restoration | Hook sets, frozen adapter states and weight digest restored. Controlled exception passed |
| Tensor identities | Both finite-difference rearrangements passed. Late interaction at block 7 was exactly zero |

Across 320 [endpoint and input checks](endpoint_equivalence.csv) and 10 [upstream checks](upstream_invariance.csv), maximum absolute error and total mismatch count were both **zero**. The 25 outputs compared per replay include raw block 28, final normalized state and native logits separately. All [independent scalar checks](verification.txt) passed. The [diagnostics](numerical_identity_checks.json) serve only as technical checks.

SDPA was configured throughout. CPU-side ATen profiling on pass 9 observed 28 dispatches to the Flash attention operator. Other passes were unprofiled. No kernel was forced. All 196 base projections executed once per forward. [Execution audit](execution_audit.json) · [Implementation](implementation_inventory.md)

## Resources and later budget

| Measurement | Result |
|---|---:|
| Load including validation | 33.03 s |
| Smoke through checks and serialization, excluding interpreter startup | 45.92 s |
| Eight natural / eight patched mean synchronized forwards | 0.388 / 0.282 s |
| All 11 unpatched / 9 patched medians | 0.304 / 0.284 s |
| Resident allocated / overall peak allocated | 5.33 / 5.60 GiB |
| Peak reserved / abort limit | 6.09 / 7.50 GiB |
| Largest per-pass allocation increase | 144.2 MiB |
| Minimum sampled device free / peak host RSS | 826 / 4,607 MiB |

The first forward took 0.988 s. The natural mean includes that cold start. Timing differences do not establish a patching speed advantage. Capture copies are included in forward time. Per pass the 24 retained residual and normalized tensors total 5.25 MiB at T=32, plus a temporary 224 KiB block-8 check and 297 KiB native logits. The incremental allocation includes model workspaces. Capture-only GPU cost was not isolated.

The eight-mask archive occupied 48,922,208 bytes, including 15,968 bytes overhead. Writing took 0.102 s and reload with verification 0.047 s. For 382 prompt tokens, retain 525,729,792 activation bytes and 72,990,720 logit bytes, about **571 MiB** combined before headers, diagnostics and logs. Reserve 1 GiB disk. Replays stream comparisons.

For 120 natural plus 120 patched calls, extrapolating the two eight-pass means gives 80.5 s of synchronized forwards or 138.7 s including loading and measured per-call setup and cleanup. Allow roughly **3 minutes** with preflight, comparisons, serialization and diagnostics. This is an estimate from one fixed length and device session. There is no measured guarantee for other lengths or available VRAM.

No unresolved numerical failure or protocol deviation. The evidence covers the fixture only. No generation, annotation, semantic analysis, model updates or scientific execution occurred.

[Measured budget](measured_resource_budget.json) · [Tests](test_report.md) · [Provenance](provenance.json) · [Proposed command](commands.md) · [Manifest](technical_validation_manifest.json)
