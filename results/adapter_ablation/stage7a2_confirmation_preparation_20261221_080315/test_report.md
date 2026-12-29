# CPU validation | Stage 7A.2

**16/16 focused tests passed.** See [captured unittest output](test_output.txt). The default CPU validation entry point reconstructed the 480 planned records exactly. The current release state rejected both technical and production authorization at the metadata gate. Neither GPU execution path was invoked.

From the repository root the CPU commands used the existing copernicus2 environment. It is Python 3.10.19, below the project's general 3.11 packaging target but consistent with the previous sweep environment. Scripts were run directly from source. No dependency installation or environment change was made.

```bash
export CUDA_VISIBLE_DEVICES="" PYTHONPATH=src:scripts:tests OPENBLAS_NUM_THREADS=1
/home/fdebe/miniconda3/envs/copernicus2/bin/python -B tests/test_stage7_confirmation.py -v
/home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/run_stage7_confirmation.py
```

## Real metadata and CPU calculations

- Independent enumeration of 16 masks matched the Stage 7A.1 sets plus explicit cutoff complements. Verified all factorial codes, unique active sets, shared endpoints, 196 projection paths, block indices, module counts and complementary sets. Malformed sets and panels were rejected.
- Confirmed exactly four revised IDs and unchanged remaining text, unique prompt IDs, five strata of three, 30 unique derived seeds and full prompt × sample × condition coverage. Verified known seed values for the first and last keys. Nonpanel fixture metadata contains 16 distinct mask specifications and no panel text.
- Both local tokenizer JSON encodings agreed. In a separate CPU process with USE_TORCH=0 and USE_TF=0, both Transformers AutoTokenizers matched all 480 planned input sequences, EOS/pad 151643, and the effective GenerationConfig round-tripped exactly. PyTorch was absent from that process. Static parsing covered locked Python files. CPU imports of the new modules did not load torch.
- Confirmed adapter hash, factor coverage, finite FP32 inputs and float64 Gram calculations. Checked a tiny synthetic dense reference only. No dense adapter update or base weights were materialized.
- Regenerated private allocation exactly. Verified all 40 primary and four repeat packets for unique prompt and condition membership, exact record coverage and topic balance. A temporary all-blank synthetic packet with whitespace fixtures passed the unchanged v2.1 packet verifier and blank validator. No completed labels were fabricated.

## Simulation boundary

The real controller was exercised against simulated modules with its model inventory lookup mocked. Every mask restored state after normal exits and injected exceptions. A minimal synthetic token fixture exercised atomic output, cache metadata, checksums, immutable runtime and resume rejection. Synthetic binary arrays tested cell reconstruction, effect modifications, isolated/intact control cancellations, aggregate identities, stratified resampling, practical margins and quality-transition accounting. These validate the implementation on test inputs only.

Still unverified are actual GPU loading, device and dtype behavior, live PEFT mask selection, numerical logit comparisons, cache hooks and restoration during real decoding, runtime compatibility after a GPU session restart, the four technical generations, production output handling and completed human/AI returns. No full repository suite, inference, GPU smoke test, probe training or production review was run.
