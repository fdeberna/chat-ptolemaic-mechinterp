# Original Qwen answer reproduction: ten prompts, base and LoRA

The current working NF4 runner reproduces all20 selected historical saved answers exactly (10/10 base and10/10 LoRA). Both original-helper controls also match the current wrapper token-for-token. No runner mismatch was detected in this bounded replay.

## What was recovered

The original repository now contains scripts/qlora/generate_eval_qwen.py and evaluation/generation_outputs_qwen/qwen25_base_eval.jsonl / qwen25_lora1000_eval.jsonl. Each saved file contains560 answers: four categories ×28 prompts ×5 samples. Both files consistently record150 new tokens, temperature0.6, top_p0.9, sampling enabled, repetition_penalty1.1, no_repeat_ngram_size4 and base seed1234. These are verified saved-run arguments, not merely script or README defaults. The LoRA records name the same final adapter export used here; the filename lora1000 does not mean a different checkpoint path was silently loaded.

Earlier local audits lacked these files in the then-accessible checkout. This audit uses the newly accessible material at original-repository HEAD 050cfe407faa3f552eee60c4fb282772e5b0c599. The earlier supplied single-prompt script defaults (0.8, penalty1, no n-gram restriction) did not establish these actual batch-run overrides.

## Selection and method

Ten prompts were fixed by topical coverage rather than favorable answers: astro_000/005/010/015/022, declarative_000 and questions_002/004/009/012. Topics cover retrograde motion, brightness, inner planets, varying speed, solar-year motion, daily Earth motion and cosmological framing. Exact text and historical IDs/seeds are in selected_prompts.csv. Only recorded sample_id0 is replayed for each model; this is20 primary generations, not a replay of all five samples or all1120 historical answers.

Original clean_prompt_line/load_prompts are used to verify number-prefix removal and exact prompt wording. Original make_sample_seed reconstructs each saved seed using SHA256 of base_seed|prompt_file|prompt_id|sample_id; all20 match. Actual sample_seed values are reused, not arbitrary seeds0/1/2. Historical num_return_sequences=5 denotes five outer calls: generate_completion itself generates one sequence per call. Passing5 directly into model.generate would be a different experiment; this replay keeps one sequence.

Current loading remains the established pinned Qwen2.5-7B d149729398750b98c0af14eb82c78cfe92750796, final adapter, NF4 double quantization, FP16 base compute/storage, FP32 adapter parameters as loaded, SDPA, batch1, one PEFT-wrapped model instance, inference/eval mode and no CPU offload. Adapter disabled for base, enabled for LoRA. No steering hooks are present, and no fitting, extraction or dependency changes were run.

Current wrapper uses model.generate with restored recorded arguments. On astro_000 for each model, the original repository generate_completion function is also invoked on the same loaded model/tokenizer/settings and seed; its token IDs and text match the wrapper. The framework automatically defaults logits_to_keep to1 in the original helper under Transformers4.57.3; explicitly passing1 in the current wrapper does not change these parity results. CUDA_LAUNCH_BLOCKING=1 preserves the working execution mode after the previous asynchronous CUDA issue; its overhead is included in timings.

## Settings comparison

| Setting | Historical evidence | Matched replay | Recent baseline diagnostic |
| --- | --- | --- | --- |
| Prompt text | Exact historical cleaned prompt text | Same historical text | Different neutral development stems |
| Sampling | true | true | true (sampled arm) |
| max_new_tokens | 150 | 150 | 200 |
| temperature | 0.6 | 0.6 | 0.8 |
| top_p | 0.9 | 0.9 | 0.9 |
| top_k | Not recorded; script inherits model/library default | 50 | 50 |
| repetition_penalty | 1.1 | 1.1 | 1.0 |
| no_repeat_ngram_size | 4 | 4 | 0 |
| Seeds | base1234; recorded per-prompt/sample hash seed | Exact saved sample_seed for sample0 | 0,1,2 per prompt |
| Samples per prompt | 5 outer calls, each returns1 | Recorded sample0 only | 3 independent seeded calls |
| Prompt formatting | Plain tokenizer(prompt), fast tokenizer, no chat template | Same | Same plain tokenization |
| Quantization/compute/attention | Source loader: NF4 double / FP16 / SDPA | Same established setup | Same established setup |
| Model / adapter | Qwen2.5-7B / final exported adapter path | Same model ID/final path; cached revision pinned | Same current pinned model/adapter |
| Historical revision/versions | Not stored in answer records | Current revision/versions recorded | Current revision/versions recorded |

The README batch examples use temperature0.8, length200 and n-gram3; saved answer metadata instead records0.6/150/4. This comparison follows the answer metadata. Current inherited top_k resolves to50; its historical effective value was not serialized. The original script does not set top_k. Historical model revision, package versions, GPU and adapter-content hash are not saved, so they remain unknown rather than guessed. Current versions: {"bitsandbytes": "0.49.2", "peft": "0.19.1", "torch": "2.4.1+cu121", "transformers": "4.57.3"}.

## Results

| prompt_id | model | exact_text_match | sample_seed |
| --- | --- | --- | --- |
| astro_000 | base | True | 1217565493 |
| astro_005 | base | True | 831466668 |
| astro_010 | base | True | 1827840297 |
| astro_015 | base | True | 571570067 |
| astro_022 | base | True | 1625436552 |
| declarative_000 | base | True | 1861935203 |
| questions_002 | base | True | 376191176 |
| questions_004 | base | True | 1892699859 |
| questions_009 | base | True | 197193588 |
| questions_012 | base | True | 1810056853 |
| astro_000 | lora | True | 1217565493 |
| astro_005 | lora | True | 831466668 |
| astro_010 | lora | True | 1827840297 |
| astro_015 | lora | True | 571570067 |
| astro_022 | lora | True | 1625436552 |
| declarative_000 | lora | True | 1861935203 |
| questions_002 | lora | True | 376191176 |
| questions_004 | lora | True | 1892699859 |
| questions_009 | lora | True | 197193588 |
| questions_012 | lora | True | 1810056853 |

Exact match means the full decoded continuation string equals the saved historical continuation, including whitespace and punctuation. Historical token IDs were not saved; historical token-for-token equality is not claimed. Same-environment original-helper/current-wrapper parity does compare token IDs. Historical/current continuations for every selected model/prompt pair appear in examples.md; raw outputs and original records are retained in conditions/*.json / comparisons.jsonl.

## Interpretation and limits

These results separate implementation from experimental choices. The bounded replay supports using the current runner to reproduce the selected original answers when actual prompt text, per-sample seeds and recorded decoding arguments are restored. The recent experiments changed all of those, including disabling the original anti-repetition controls; they should not have been expected to produce the same continuations. This is not a one-factor causal test of which individual setting explains a quality difference.

Exact reproduction does not establish that the answers are scientifically correct, coherent, or clean behavioral exemplars. Original saved answers themselves include truncated passages, historical/excerpt-like text and—in some source samples—unsolicited quizzes. The report does not add automated stance/style labels or treat text equality as evidence of steering. No tuning or further generations were launched after this bounded check.

## Resources and reproduction

Primary generation compute 10.01 minutes; two parity controls 0.97 minutes; summed process elapsed 11.69 minutes. Peak GPU allocation/reservation 5.60/6.09 GiB, host RSS 4.62 GiB. Allocator peaks exclude driver/context memory; RSS includes loading/file-backed pages. Failure records: 0.

config.json records sources/hashes, current revision, numerical setup, versions and selected historical arguments. source_snapshots/ retains source helper, replay/report scripts and original answer JSONLs. conditions/ commits each result atomically and supports resumption; parity/ retains the two control outputs. settings_comparison.csv, validated_comparison_metrics.csv and verification.json are machine-readable checks. Previous results and the original repository were not modified.

```bash
CUDA_LAUNCH_BLOCKING=1 PYTHONPATH=src /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/reproduce_original_qwen_answers.py
/home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/report_original_qwen_replay.py
```

The GPU command requires approved access outside the GPU-blocking sandbox. Compatible completed cases are reused.
