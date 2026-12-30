# Stage 7C.4 test record · incomplete

All manifests named in upstream.json verified, including the 7C.1, 7C.2, 7C.3, 7B.2, 7B.3a, 7B.3c and 7B.3d seals. The natural and transplantation inventories matched the audit snapshot. The Stage 7A completion references, two tokenizer encodings and protocol commitments matched. The original transplantation inventory limitations still apply.

CPU validation used the existing FP64 construction, FP16 cast, unchanged gates and torch.equal on saved states. It passed all value checks. Postmortem raw-byte checks of the A=0 diagonal are separate. Preserve pre_gpu_lock.json and the exact original numerical_validation.json alongside signed_zero_diagnostic.csv. The latter identifies the stronger byte test failure.

Nonpanel neutral32 passed eight original endpoint checks, two short runs for all 26 rows, historical technical trace reconciliation, four K/P first draws, four O/U comparisons and five injected failures followed by clean replays. The factor digest matched after these tests. No session-end digest exists after the panel failure.

The pre-execution lock fixes neutral32 IDs 785 and 94207 followed by forced terminal 151643. This gives one prefill plus two forced incremental inputs. All 18 recorded model calls passed position, mask, finite-state, adapter-count and cache checks and all six condition scopes restored. Exact equality of the K/P processor outputs and reset RNG inputs for the two panel seeds is distinct from actual draw replay, which used only neutral32.

The first two pairs completed before the R/K assertion. The failure was preserved immediately. No subsequent GPU execution occurred. Per-prompt output writing had not yet occurred. document_stop.py reconstructs only partial tables from trace.jsonl, the assertion location and the immutable source archives. Unknown fields are marked unavailable. Candidate differences are not required to be nonzero. Replacement-versus-O comparisons had not yet run.

No scientific production, resume test, output release or semantic analysis occurred. The frozen plan is metadata only. No pass is claimed for the remaining 384 technical calls.
