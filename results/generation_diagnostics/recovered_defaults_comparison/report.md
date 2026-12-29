# Bounded unsteered recovered-default comparison

Completed 32 comparison outputs: four fixed new development prompts × base/LoRA × one greedy plus sampling seeds 0,1,2. Two successful manual-loop verification decodes are separate; their generate() counterparts are reused as daily-motion greedy outputs. An initial failed session also completed an unsaved manual pass before generate() failed. No steering, probe fitting, extraction or dependency changes. Historical command-line overrides remain unknown; supplied script defaults are recovered settings, not proof of the historical invocation.

## Manual-loop compatibility

- base: exact manual/generate token identity for 200 tokens on the fixed daily-motion prompt.

- lora: exact manual/generate token identity for 200 tokens on the fixed daily-motion prompt.

No token divergence occurred in either successful verification, so no after-divergence logits were compared. Checks cover one prompt per model, not all possible inputs. The initial asynchronous attempt failed with a CUDA unknown error in generate(), without a reported OOM. A single fresh-process retry with CUDA_LAUNCH_BLOCKING=1 completed the experiment. Root cause is unresolved; no library/model/decoding changes were made. Successful timings include synchronous-launch overhead and should not be compared directly with earlier asynchronous pilot timings.

## Effective settings and tokenization

Pinned Qwen2.5-7B revision d149729398750b98c0af14eb82c78cfe92750796, existing adapter, NF4 double quantization, FP16 base compute/storage with FP32 LoRA parameters, SDPA, inference/eval mode, batch1, one GPU model instance. Base uses disabled adapters; LoRA active. All parameters are frozen and on cuda:0, with no CPU offload. Decoder/final-norm hook absence is asserted before generation. The separate unquantized-probe versus NF4-generation compatibility question was not tested.

Supplied-script tokenizer selection is followed: base snapshot for base, adapter-local tokenizer for LoRA, use_fast=True, tokenizer(prompt, return_tensors="pt") defaults, no chat template. EOS/PAD are tokenizer IDs 151643; no BOS is prepended. Earlier steering used adapter-local tokenizer for both models and explicitly add_special_tokens=True/right padding. For these prompts the saved token IDs agree between sources; default special-token handling is equivalent. The supplied script prints prompt+continuation; this diagnostic saves continuation-only text with prompt/input token IDs separately.

Both regimes use max_new_tokens=200, repetition_penalty=1.0, no_repeat_ngram_size=0, use_cache=True, num_beams=1. Greedy has do_sample=False and no temperature/top-p warpers; sampling has do_sample=True, temperature=0.8, top_p=0.9. **Inherited top_k=50**, not 0, is retained. Python/NumPy/Torch/CUDA RNGs are reset separately for every sampled condition. Seeds are 0,1,2. EOS or the 200-token cap stops generation; no resource-driven length cap was introduced.

effective_generation_configs.json contains complete resolved configurations before output-control overrides. effective_runtime_configs.json includes actual return-dict/output-logit flags, logits_to_keep=1 model kwarg, and prompt-dependent max_length. Output logits are retained only for the two generate() verification calls; output_scores=False throughout. This does not alter token selection. Relevant library versions: {"bitsandbytes": "0.49.2", "peft": "0.19.1", "torch": "2.4.1+cu121", "transformers": "4.57.3"}.

## Quality review

| Model / decoding | Provisional quality summary |
|---|---|
| base / greedy | 3/4 outputs become unsolicited astronomy quizzes; retrograde is relevant prose and stops at EOS, but includes an incorrect geometric explanation. Intelligibility often survives; factual reliability and whole-text stance assessability vary. |
| base / sampling | 10/12 outputs introduce quizzes or arithmetic; many drift into unrelated topics. Two retrograde samples remain prose (one ends at EOS), but contain errors or unverified specifics. These defaults do not reliably improve task adherence. |
| LoRA / greedy | All four show severe sentence/clause repetition. Openings sometimes provide assessable framing, but later loops make them poor whole-continuation baselines. No unsolicited exercises. |
| LoRA / sampling | More varied and often interpretable prose than greedy, with historical/expository framing in several cases. One annual sample still loops severely; others have circular arguments, contradictory claims or confused concepts. No unsolicited exercises, but not consistently clean baselines. |

Every continuation was read in full. quality_review.json/CSV records coherence, relevance, repetition/recursive dialogue, unsolicited exercises, factual issues, truncation and stance/style assessability per condition. These are provisional development observations, not validated behavioral labels. Factual errors are distinguished from unintelligible writing; repeated quiz format is distinguished from exact sentence looping. Conflicting multiple-choice options can make a global stance label ambiguous even when an opening answer is explicit.

## Decision

Recovered sampling defaults yield some assessable openings and prose, but do not provide a reliably usable shared baseline for resuming steering across both models on these four prompts. Sampling reduces some LoRA loops without reliably resolving coherence/relevance, and base sampling often worsens topic drift. The exact manual/generate matches rule out a manual-loop mismatch on the tested prompt per model; they do not establish correctness for every possible input or explain the CUDA failure.

The immediate remaining issue is task adherence and sustained nonrepetitive explanatory prose under plain continuation stems. A separately authorized, bounded prompt-format diagnostic is the smallest next controlled check; do not select favorable seeds or silently tune penalties here. The initial asynchronous CUDA failure is also an unresolved operational caveat; this run is reproducible with synchronous diagnostics. Historical overrides remain unknown, and unquantized-probe/NF4-generation compatibility remains a separate pending task.

No steering was resumed, no extra seeds/prompts/decoding values were searched, and no historical invocation was inferred from defaults.

## Resources, artifacts and reproduction

Comparison generate() compute 21.81 minutes; summed sessions 24.88 minutes, including loading, verification and failed attempt. Peak GPU allocation/reservation 5.60/6.17 GiB; peak host RSS 4.62 GiB. GPU allocator peaks exclude driver/context; RSS includes file-backed/model-loading memory. EOS stops 2/32, token-cap stops 30/32. A cap stop indicates truncation risk; per-condition notes distinguish syntactically incomplete endings.

examples.md contains all 32 continuation-only outputs. conditions/*.json are atomic resumable checkpoints with prompt text/input IDs, continuation token IDs, model/adapter state, seeds, generation settings, stop reason, timings and run ID. Source/model/adapter/tokenizer hashes and versions are in config.json. execution_notes.json and failure/resource logs preserve the CUDA retry evidence. All previous results remain unchanged.

```bash
CUDA_LAUNCH_BLOCKING=1 PYTHONPATH=src /home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/diagnose_unsteered_decoding.py
/home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/summarize_unsteered_diagnostic.py
```

The GPU command requires approved access outside the GPU-blocking sandbox and skips compatible completed conditions. The summarizer uses the retained provisional quality review; it does not invent labels.
