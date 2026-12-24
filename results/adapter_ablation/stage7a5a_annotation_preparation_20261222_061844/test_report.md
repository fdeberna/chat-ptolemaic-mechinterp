# Structural validation report

**12/12 synthetic tests passed.** See [captured output](test_output.txt). The test run used fabricated word sequences only. All synthetic workspaces and returns were temporary. No production answer received a score.

Eight pre-existing tests from tests/test_contextual_batch.py cover blank versus completed mode, boundary crossings, exact evidence locations, immutable fields and coverage, frame derivation, malformed structures, timelines and qualified passages. Four new workflow tests cover release and packet-range gates, clean seven-file extraction, resumable staging, extra and altered files, rejection of blank submissions and false reports, retry reports, atomic collection, duplicate prevention, missing files and detection of subsequent corruption.

The production verification was read-only. The independent checker matched the seven sealed files, every ordered manifest row, per-file and embedded record hashes, the frozen plan, runtime, tokenizer, cache trace and restoration fields. All 44 prepared inputs passed the canonical packet verifier and blank-mode schema check. A second pass reloaded the saved files, recalculated prefixes independently from non-whitespace spans and compared the complete blank object to the frozen template for each input. Structural verification cannot judge semantic correctness or guarantee reviewer isolation outside the workspace.

From the repository root the following read-only recheck and synthetic tests are available. Do not use the builder to regenerate IDs.

```bash
X=results/adapter_ablation/stage7a5a_annotation_preparation_20261222_061844
P=/home/fdebe/miniconda3/envs/copernicus2/bin/python
CUDA_VISIBLE_DEVICES="" USE_TORCH=0 USE_TF=0 TRANSFORMERS_VERBOSITY=error PYTHONPATH=src:scripts:tests "$P" -B "$X/prepare.py" verify
PYTHONPATH=src:scripts:tests "$P" -B "$X/test_workflow.py"
```

The full initial CPU source verification also checked the original model-shard hashes without loading weights. The packet recheck skips rehashing those large original shards. It revalidates the sealed generation data and the approved plan. No inference or annotation session was launched.
