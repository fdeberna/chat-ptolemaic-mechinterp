# Original behavioral-generation setup audit: stopped before inference

**No new generations or model loads were run.** Steering sweeps remain paused. The original repository and adapter export are available, but the Qwen/LoRA behavioral generation runner/configuration and generation records could not be recovered. Per the requested fallback, no replacement B configuration or arbitrary decoding experiment was invented.

## Verified comparison

| Setting | Original evidence | Current steering pilot |
|---|---|---|
| Base model | Adapter export names Qwen/Qwen2.5-7B; verified export metadata, not an original generation log | Qwen/Qwen2.5-7B; verified saved pilot config |
| Base revision | Unknown: adapter revision=null; no original run pin recovered | d149729398750b98c0af14eb82c78cfe92750796 |
| Adapter | Final export is accessible and hashes match current pilot; which checkpoint original behavioral run used is unknown | /home/fdebe/projects/chat-ptolemaic/outputs/qwen25-7b-astronomy-qlora-run2_04212026_FINAL; disabled for base, active for LoRA |
| Tokenizer | Adapter-local Qwen2 tokenizer files exist; actual original generation tokenizer/formatting call unknown | Adapter-local tokenizer, checked against base on pilot prompts |
| Prompt format | Unknown: no Qwen evaluation runner or rendered prompts recovered | Plain text continuation, add_special_tokens=True; no chat template |
| Special tokens | Export declares add_bos_token=false; EOS/PAD <|endoftext|> ID151643. Chat-template file also exists; its use in original run is unknown | No chat rendering; tokenizer special-token behavior preserved; EOS151643; PAD=EOS |
| Quantization / dtype | Original behavioral inference settings unknown. QLoRA export name does not establish inference quantization | NF4 double quantization; FP16 base compute/storage, FP32 adapter parameters |
| Attention / device | Unknown for original Qwen behavioral run | SDPA, single GPU cuda:0, no offload |
| Sampling / temperature / top-p / top-k | Unknown; no original Qwen invocation or saved effective generation config | Greedy raw-logit argmax; no sampling, temperature/top-p/top-k warpers |
| Repetition / n-gram / length penalties | Unknown for original Qwen run | No logit penalties or no-repeat filter; manual argmax loop |
| Stopping / output length | Unknown for original Qwen run | EOS151643 or 96 new tokens; KV cache, batch1 |
| Seeds | Unknown original run seeds | Greedy, torch seed0; no stochastic decoding |

## Search and exclusions

Inspected /home/fdebe/projects/chat-ptolemaic, HEAD 3a7724804efd2d4494868209457343e46c217d8c, its available local and remote-tracking branch histories, source files, evaluation directory and adapter/checkpoint output metadata. The current repository README describes corpus construction and small-model training, not the later Qwen behavioral experiment. No Qwen evaluation runner, notebook, shell invocation, saved rendered prompt, generated response file or effective generation_config.json was found in the accessible original materials.

nanogpt/generate.py:18–30,33–40 samples a custom GPT checkpoint with defaults temperature=0.8, max_new_tokens=200, optional top-k. These are for a different model/tokenizer, not verified Qwen settings. src/translate.py:119–143 translates corpus chunks using another pipeline; its unused repetition-penalty kwargs and actual greedy translation call are not Qwen behavioral evidence. Historical scripts/inspect/sample*.py at d8e3ef6 inspect PDF pages, not model generations. None of these settings was substituted for B.

The cached Qwen base generation_config.json declares EOS151643, do_sample=false and max_new_tokens=2048. These are repository defaults in the current cached snapshot, not evidence that the original behavioral script used those values or omitted overrides. The adapter has chat_template.jinja; existence of a template is not evidence it was applied. The trainer_state.json records training progress, not generation settings. No unsafe training-state deserialization was attempted.

## Exact prompt candidates, not an established original Qwen prompt set

evaluation/prompts.txt contains 12 neutral prompts without IDs. It is available in the original repository but predates the April adapter export; no provenance links it to the specific Qwen behavioral run. Four candidates were chosen by topic coverage only, without examining model responses. IDs below are assigned source-line locators, not recovered original run IDs.

- evaluation_prompts_line_006: Summarize how daily and yearly cycles could be modeled geometrically. (Candidate for daily/yearly cycles; does not explicitly ask about Earth rotation.)

- evaluation_prompts_line_005: Explain what evidence could distinguish between Earth-centered and Sun-centered models. (Candidate for Earth–Sun model relation.)

- evaluation_prompts_line_008: Provide a short explanation of why planetary paths appear to loop in the sky. (Candidate explanatory framing: apparent planetary loops.)

- evaluation_prompts_line_010: How could a model account for the phases of the Moon? (Candidate explanatory framing: lunar phases.)

The daily/yearly-cycle candidate does not explicitly ask about Earth’s daily rotation. Therefore the requested exact four-prompt original-Qwen set, including a direct Earth-rotation prompt, is not established. No wording was invented to fill that gap. candidate_prompts.csv preserves exact available wording and this uncertainty.

## Diagnostic status and smallest remaining issue

A/B execution, generation examples, quality-by-decoding comparisons, GPU resource measurements and seed comparisons are unavailable because B cannot be specified from verified original-run evidence. Zero outputs were produced, rather than silently testing a replacement configuration. This audit used only lightweight CPU/file reads; elapsed time and host RSS are in manifest.json. No intervention hooks were registered and no generation process was started.

We do not yet have a baseline setup demonstrated usable for resuming steering, and this audit cannot attribute the earlier problems to decoding, prompt formatting, adapter behavior or numerical loading. The smallest next requirement is the original Qwen evaluation script/notebook or exact command plus prompt list/rendering and effective generation kwargs (including defaults/overrides), ideally accompanied by one saved original prompt/response record identifying its model/adapter checkpoint. Original model revision and inference precision also remain unresolved.

Once those are available, the already specified ≤32-generation comparison can isolate decoding using the unchanged NF4 loading setup. Do not silently attempt an unquantized 7B load. The unquantized-probe versus NF4-generation compatibility check remains a separate pending task.

## Files and reproduction

setup_comparison.csv provides setting-level source references. candidate_prompts.csv preserves exact source wording and coverage limitations. manifest.json records source hashes, original Git HEAD/branches, search scope, zero-generation status and CPU resource usage. source_snapshots/ preserves relevant readable evidence, including this audit script and historical PDF-inspection code. Previous experiment files and original repository files were not modified.

```bash
/home/fdebe/miniconda3/envs/copernicus2/bin/python -B scripts/audit_original_generation_setup.py
```
