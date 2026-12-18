# Early-adapter timing protocol (frozen before generation)

Exploratory follow-up on the same eight inspected prompts, sample IDs 0,1,2 and
exact derived seeds in prompt_selection.json. Framing is primary; stance, Earth
motion and quality remain separate judgments. No new scoring or prompt selection.

L8–28 (zero-based blocks 7–27), all 147 adapter modules, stay disabled. All base
transformer blocks operate. L1–7 (blocks 0–6), all 49 modules together, retain
trained scaling when active. Prompt-only: early ON for full-prompt prefill and OFF
for all subsequent forwards. Decode-only: early OFF for prefill and ON thereafter.
Prefill produces the cache AND logits sampling the first answer token. Switch
before the forward that processes that first answer token and predicts the second.
Preserve the cache object/tensors across the switch, then append normally. This
does not isolate cache effects from first-token effects. If EOS ends generation
at the first token, no decode forward/switch occurs; record that explicitly.

Use unchanged model.generate sampling, processors, stopping, tokenizer, preset,
NF4/FP16/SDPA, one frozen model, batch1 and fresh cache per generation. Reset all
sampling RNGs before each condition. No RNG consumption from the switch.

Validation set fixed before inference: astro_001/sample0 and questions_010/sample0.
Run constant OFF/ON schedules with full unchanged token limit; compare all token IDs
against saved base/early-only outputs. Then run both timing conditions on those
pairs, which count toward the 48, requiring exact prefill-logit hashes and first
tokens to match the same-state constant. Check trace lengths, 49/147 mask, cache
identity/length growth/storage continuity and state restoration. Exercise exception
cleanup without a model forward. Do not launch remaining grid until checks pass.

Primary comparison links constant OFF (saved base), constant ON (saved early-only),
prompt-only and decode-only. Existing intact and later-only may be contextual links.
No reference regeneration except four bounded constant-schedule validation runs.
Review only 48 new outputs with unchanged protocol/schema and blank fields; the
legacy review protocol mentions 72, while this package contains 48. Preserve it.
