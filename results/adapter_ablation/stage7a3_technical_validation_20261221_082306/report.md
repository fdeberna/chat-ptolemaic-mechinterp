# Stage 7A.3 | Technical validation passed

**The protocol is released under the investigator amendment. Production remains closed.** The [technical pass](technical_pass.json) covers six nonpanel conditions and one replay, with no answers generated for the 15 confirmation prompts. No scoring or annotation was performed.

## Release and preflight

The [prospective amendment](protocol_amendment.md) replaces two outstanding independent full-panel reviews with [documented investigator acceptance](investigator_acceptance.json) following the prior screening and discussion. Independent reviews documented remain zero. The investigator accepted conceptual overlap for s7_03_03 as a fresh formulation of an established phenomenon, the intended northern arc comparison for s7_02_01 and conventional opposition wording for s7_04_03. The historical warnings and pending status remain unchanged. The adapter diagnostics were accepted without extension.

The [release status](updated_protocol_status.json) and [provenance](provenance.json) bind the amendment, warning dispositions, unchanged panel, original protocol and tests to lock `c77ab921477fc85c74475117c281434aea896f99eca319d019528dadd5c3064e`. The parent lock ends in ec78146. All scientific definitions, conditions, generation settings and annotation arrangements are unchanged.

[CPU preflight](preflight_checks.json) passed all 21 tests and verified the original hash sets, model snapshot and four shard digests, final adapter, 16 masks including eight factorial cells and four paired controls, 30 matched keys and 480 planned records. The 40 primary and four repeat packet assignments reconstructed exactly. Both tokenizers matched planned IDs before model loading. Zero production records were found before and after validation. See [test report and exact commands](test_report.md) for the separation of static checks, simulations and actual GPU work.

## GPU evidence

Qwen/Qwen2.5-7B revision `d149729398750b98c0af14eb82c78cfe92750796` and adapter SHA256 `df5f659bb1cc494a5f3aad237b9a4a3e218898c8da8708c01ec428a16d17d647` ran on one NVIDIA GeForce RTX 3070 Laptop GPU. The [runtime checks](runtime_validation.json) confirmed NF4 nested quantization, FP16 base computation, FP32 LoRA, SDPA, frozen evaluation, scaling 2 and placement on cuda:0. The original 150-token generation contract was retained. Model load took 27.04 seconds. The measured GPU session including load and checks took 245.30 seconds (4 min 5 s). Maximum PyTorch memory across load, validation and generation was 5,739.13 MiB allocated and 6,236 MiB reserved. This establishes feasibility for this fixture only.

- [Mask checks](mask_validation.csv) matched each disabled projection set exactly. All 196 underlying base projections executed once per mask forward, including those with disabled adapters. The inventory confirmed seven per block, mapping block i to model.layers[i−1].
- [Endpoint equivalence](endpoint_equivalence.json) was exact for empty mask versus direct intact and controller all-disabled versus global adapter disable. Maximum absolute last-token logit difference was 0 for both, with absolute and relative tolerances 1e−5.
- [Restoration](restoration_checks.json) was exact for candidate-only → candidate-removed → candidate-only, candidate-removed reentry and intact after an injected exception. All three maxima were 0. No stale state or hooks remained. Factor-byte hashes agreed at load, after mask checks and after generation. Scaling was unchanged.
- [Cache and replay](cache_and_replay_checks.json) covered every forward of each saved execution. Each began at cache length zero, followed by contiguous single-token decoding. With seed 969220767, candidate-only replay matched all 150 IDs after intervening masks. This tests within-session reproducibility.

| Technical condition | Generated tokens | Seconds |
|---|---:|---:|
| Base | 150 | 28.56 |
| Intact | 150 | 49.27 |
| Candidate only | 150 | 29.82 |
| Candidate removed | 150 | 43.22 |
| E7 bridge | 7 | 1.35 |
| Blocks 8–10 only | 150 | 30.10 |
| Candidate only replay | 150 | 25.80 |

Both EOS and length-limit paths were exercised. No answer content informed the protocol. The initial sandbox device query was blocked. Approved GPU access resolved it before model loading. A loader deprecation warning required no configuration change. No preflight or runtime check failed.

## Isolation and remaining authorization

The [isolation check](isolation.json) used the shared Stage 6 record writer and validator, then the Stage 7 production resume reader against technical_only/smoke and technical_only/repeat. Both directories were rejected for unrecognized IDs. All technical prompt IDs, texts, seeds and record IDs are disjoint from production. The independent postrun check reconciled all 23 proof digests. Resume integrity was checked on CPU and by reading real technical records. Restarting a production GPU session was outside scope.

The versioned files scripts/stage7a3_release.py, scripts/run_stage7a3.py, scripts/stage7a3_runtime.py and tests/test_stage7a3_release.py leave the earlier runner and historical lock intact. The new gate accepts only the technical scope. Its one-shot directory is consumed. A separate Stage 7A.4 release must bind explicit production authorization to this amended lock and technical proof before the 480-answer run. The historical runner still enforces its original prerequisites and must not be used as a shortcut. No further independent text reviews are required by the amendment.
