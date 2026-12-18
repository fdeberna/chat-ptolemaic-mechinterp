## Validated frozen loader and parameter freezing
/home/fdebe/projects/chat-ptolemaic-mechinterp/scripts/run_reproduced_protocol_stance.py:55-67
```
55:  adapter=Path(preset['adapter']);snapshot=Path.home()/f'.cache/huggingface/hub/models--Qwen--Qwen2.5-7B/snapshots/{preset["revision"]}'
56:  for p in [adapter/'adapter_model.safetensors',adapter/'adapter_config.json',adapter/'tokenizer.json']:assert sha(p)==preset['source_hashes'][str(p)]
57:  tokenizers={}
58:  for m,path in [('base',snapshot),('lora',adapter)]:
59:   tok=AutoTokenizer.from_pretrained(path,use_fast=True,local_files_only=True)
60:   if tok.pad_token is None:tok.pad_token=tok.eos_token
61:   tokenizers[m]=tok;assert tok.eos_token_id==tok.pad_token_id==151643
62:  quant=BitsAndBytesConfig(load_in_4bit=True,bnb_4bit_quant_type='nf4',bnb_4bit_use_double_quant=True,bnb_4bit_compute_dtype=torch.float16)
63:  model=AutoModelForCausalLM.from_pretrained(snapshot,local_files_only=True,torch_dtype=torch.float16,quantization_config=quant,device_map={'':0},attn_implementation='sdpa',low_cpu_mem_usage=True)
64:  model=PeftModel.from_pretrained(model,adapter,is_trainable=False,local_files_only=True);model.eval()
65:  for p in model.parameters():p.requires_grad_(False)
66:  assert {str(p.device) for p in model.parameters()}=={'cuda:0'}
67:  core=model.get_base_model().model;vectors={}
```

## Last non-padding token extraction
/home/fdebe/projects/chat-ptolemaic-mechinterp/src/ptolemaic_mechinterp/activations/extraction.py:104-118
```
104:         token_indices = final_non_padding_token_indices(encoded["attention_mask"])
105:         per_layer: list[torch.Tensor] = []
106:         for hidden in hidden_states:
107:             if hidden.ndim != 3:
108:                 raise RuntimeError(
109:                     "Each hidden-state tensor must have shape [batch, sequence, hidden]."
110:                 )
111:             if hidden.shape[0] != len(batch):
112:                 raise RuntimeError("Hidden-state batch size does not match prompt batch size.")
113:             if hidden_size is not None and int(hidden.shape[-1]) != hidden_size:
114:                 raise RuntimeError("Hidden-state size changed across batches or layers.")
115:             selected = hidden[torch.arange(hidden.shape[0], device=hidden.device), token_indices, :]
116:             per_layer.append(selected.detach().float().cpu())
117: 
118:         stacked = torch.stack(per_layer, dim=1).numpy()
```

## NF4 PEFT forward: base-only disabled branch and scaled BA enabled branch
/home/fdebe/miniconda3/envs/copernicus2/lib/python3.10/site-packages/peft/tuners/lora/bnb.py:509-564
```
509:         def forward(self, x: torch.Tensor, *args, **kwargs) -> torch.Tensor:
510:             self._check_forward_args(x, *args, **kwargs)
511:             adapter_names = kwargs.pop("adapter_names", None)
512:             variant_kwargs = {k: kwargs.pop(k, None) for k in VARIANT_KWARG_KEYS}  # don't pass these to base_layer
513: 
514:             if self.disable_adapters:
515:                 if self.merged:
516:                     self.unmerge()
517:                 result = self.base_layer(x, *args, **kwargs)
518:             elif adapter_names is not None:
519:                 result = self._mixed_batch_forward(x, *args, adapter_names=adapter_names, **variant_kwargs, **kwargs)
520:             elif self.merged:
521:                 result = self.base_layer(x, *args, **kwargs)
522:             else:
523:                 result = self.base_layer(x, *args, **kwargs)
524:                 # As per Tim Dettmers, for 4bit, we need to defensively clone here.
525:                 # The reason is that in some cases, an error can occur that backprop
526:                 # does not work on a manipulated view. This issue may be solved with
527:                 # newer PyTorch versions but this would need extensive testing to be
528:                 # sure.
529:                 result = result.clone()
530: 
531:                 for active_adapter in self.active_adapters:
532:                     if active_adapter not in self.lora_A.keys():
533:                         continue
534:                     lora_A = self.lora_A[active_adapter]
535:                     lora_B = self.lora_B[active_adapter]
536:                     dropout = self.lora_dropout[active_adapter]
537:                     scaling = self.scaling[active_adapter]
538: 
539:                     requires_conversion = not torch.is_autocast_enabled()
540:                     if requires_conversion:
541:                         expected_dtype = result.dtype
542:                         x = self._cast_input_dtype(x, lora_A.weight.dtype)
543: 
544:                     if active_adapter not in self.lora_variant:  # vanilla LoRA
545:                         output = lora_B(lora_A(dropout(x))) * scaling
546:                         if requires_conversion:
547:                             output = output.to(expected_dtype)
548:                         result = result + output
549:                     else:
550:                         result = self.lora_variant[active_adapter].forward(
551:                             self,
552:                             active_adapter=active_adapter,
553:                             x=x,
554:                             result=result,
555:                             **variant_kwargs,
556:                             **kwargs,
557:                         )
558:                         if requires_conversion:
559:                             result = result.to(expected_dtype)
560: 
561:             return result
562: 
563:         def __repr__(self) -> str:
564:             rep = super().__repr__()
```

## Per-module enable_adapters; requires_grad side effects
/home/fdebe/miniconda3/envs/copernicus2/lib/python3.10/site-packages/peft/tuners/tuners_utils.py:1511-1530
```
1511:     def enable_adapters(self, enabled: bool) -> None:
1512:         """Toggle the enabling and disabling of adapters
1513: 
1514:         Takes care of setting the requires_grad flag for the adapter weights.
1515: 
1516:         Args:
1517:             enabled (bool): True to enable adapters, False to disable adapters
1518:         """
1519:         if enabled:
1520:             self.set_adapter(self.active_adapters)
1521:             self._disable_adapters = False
1522:         else:
1523:             # disable grads on all adapter layers
1524:             for layer_name in self.adapter_layer_names:
1525:                 module_dict = getattr(self, layer_name)
1526:                 for layer in module_dict.values():
1527:                     _set_layer_requires_grad(layer, False)
1528:             self._disable_adapters = True
1529: 
1530:     def set_adapter(self, adapter_names: str | list[str], inference_mode: bool = False) -> None:
```

## Rank, alpha, dropout and scaling initialization
/home/fdebe/miniconda3/envs/copernicus2/lib/python3.10/site-packages/peft/tuners/lora/layer.py:183-210
```
183:         lora_variant = self.resolve_lora_variant(config=config)
184:         if lora_variant is not None:
185:             self.lora_variant[adapter_name] = lora_variant
186: 
187:         self.r[adapter_name] = r
188:         self.lora_alpha[adapter_name] = lora_alpha
189:         if lora_dropout > 0.0:
190:             lora_dropout_layer = nn.Dropout(p=lora_dropout)
191:         else:
192:             lora_dropout_layer = nn.Identity()
193: 
194:         self.lora_dropout.update(nn.ModuleDict({adapter_name: lora_dropout_layer}))
195: 
196:         # Actual trainable parameters
197:         self.lora_A[adapter_name] = nn.Linear(self.in_features, r, bias=False)
198:         self.lora_B[adapter_name] = nn.Linear(r, self.out_features, bias=lora_bias)
199: 
200:         # Tying adapters is only implemented for Linear layers
201:         # where the source is the embedding layer.
202:         # Currently, this is the most prevelant way of tying layers (weight tying)
203:         if tied_adapter:
204:             lora_A_params = tied_adapter["lora_A"]
205:             lora_B_params = tied_adapter["lora_B"]
206: 
207:             self.lora_A[adapter_name].weight = torch.nn.Parameter(lora_A_params)
208:             self.lora_B[adapter_name].weight = torch.nn.Parameter(lora_B_params)
209: 
210:         self.lora_bias[adapter_name] = lora_bias
```

## Attention projections and base QKV biases
/home/fdebe/miniconda3/envs/copernicus2/lib/python3.10/site-packages/transformers/models/qwen2/modeling_qwen2.py:122-141
```
122: class Qwen2Attention(nn.Module):
123:     """Multi-headed attention from 'Attention Is All You Need' paper"""
124: 
125:     def __init__(self, config: Qwen2Config, layer_idx: int):
126:         super().__init__()
127:         self.config = config
128:         self.layer_idx = layer_idx
129:         self.head_dim = getattr(config, "head_dim", config.hidden_size // config.num_attention_heads)
130:         self.num_key_value_groups = config.num_attention_heads // config.num_key_value_heads
131:         self.scaling = self.head_dim**-0.5
132:         self.attention_dropout = config.attention_dropout
133:         self.is_causal = True
134:         self.q_proj = nn.Linear(config.hidden_size, config.num_attention_heads * self.head_dim, bias=True)
135:         self.k_proj = nn.Linear(config.hidden_size, config.num_key_value_heads * self.head_dim, bias=True)
136:         self.v_proj = nn.Linear(config.hidden_size, config.num_key_value_heads * self.head_dim, bias=True)
137:         self.o_proj = nn.Linear(config.num_attention_heads * self.head_dim, config.hidden_size, bias=False)
138:         self.sliding_window = config.sliding_window if config.layer_types[layer_idx] == "sliding_attention" else None
139: 
140:     @deprecate_kwarg("past_key_value", new_name="past_key_values", version="4.58")
141:     def forward(
```

## MLP projections
/home/fdebe/miniconda3/envs/copernicus2/lib/python3.10/site-packages/transformers/models/qwen2/modeling_qwen2.py:34-48
```
34: class Qwen2MLP(nn.Module):
35:     def __init__(self, config):
36:         super().__init__()
37:         self.config = config
38:         self.hidden_size = config.hidden_size
39:         self.intermediate_size = config.intermediate_size
40:         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_size, bias=False)
41:         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_size, bias=False)
42:         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_size, bias=False)
43:         self.act_fn = ACT2FN[config.hidden_act]
44: 
45:     def forward(self, x):
46:         down_proj = self.down_proj(self.act_fn(self.gate_proj(x)) * self.up_proj(x))
47:         return down_proj
48: 
```

## Block residual composition
/home/fdebe/miniconda3/envs/copernicus2/lib/python3.10/site-packages/transformers/models/qwen2/modeling_qwen2.py:207-251
```
207: class Qwen2DecoderLayer(GradientCheckpointingLayer):
208:     def __init__(self, config: Qwen2Config, layer_idx: int):
209:         super().__init__()
210:         self.hidden_size = config.hidden_size
211: 
212:         self.self_attn = Qwen2Attention(config=config, layer_idx=layer_idx)
213: 
214:         self.mlp = Qwen2MLP(config)
215:         self.input_layernorm = Qwen2RMSNorm(config.hidden_size, eps=config.rms_norm_eps)
216:         self.post_attention_layernorm = Qwen2RMSNorm(config.hidden_size, eps=config.rms_norm_eps)
217:         self.attention_type = config.layer_types[layer_idx]
218: 
219:     @deprecate_kwarg("past_key_value", new_name="past_key_values", version="4.58")
220:     def forward(
221:         self,
222:         hidden_states: torch.Tensor,
223:         attention_mask: Optional[torch.Tensor] = None,
224:         position_ids: Optional[torch.LongTensor] = None,
225:         past_key_values: Optional[Cache] = None,
226:         use_cache: Optional[bool] = False,
227:         cache_position: Optional[torch.LongTensor] = None,
228:         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = None,  # necessary, but kept here for BC
229:         **kwargs: Unpack[TransformersKwargs],
230:     ) -> torch.Tensor:
231:         residual = hidden_states
232:         hidden_states = self.input_layernorm(hidden_states)
233:         # Self Attention
234:         hidden_states, _ = self.self_attn(
235:             hidden_states=hidden_states,
236:             attention_mask=attention_mask,
237:             position_ids=position_ids,
238:             past_key_values=past_key_values,
239:             use_cache=use_cache,
240:             cache_position=cache_position,
241:             position_embeddings=position_embeddings,
242:             **kwargs,
243:         )
244:         hidden_states = residual + hidden_states
245: 
246:         # Fully Connected
247:         residual = hidden_states
248:         hidden_states = self.post_attention_layernorm(hidden_states)
249:         hidden_states = self.mlp(hidden_states)
250:         hidden_states = residual + hidden_states
251:         return hidden_states
```

## Hidden-state recording target
/home/fdebe/miniconda3/envs/copernicus2/lib/python3.10/site-packages/transformers/models/qwen2/modeling_qwen2.py:263-269
```
263:     _supports_flex_attn = True
264: 
265:     _can_compile_fullgraph = True
266:     _supports_attention_backend = True
267:     _can_record_outputs = {
268:         "hidden_states": Qwen2DecoderLayer,
269:         "attentions": Qwen2Attention,
```

## Final norm after all blocks
/home/fdebe/miniconda3/envs/copernicus2/lib/python3.10/site-packages/transformers/models/qwen2/modeling_qwen2.py:378-397
```
378:         hidden_states = inputs_embeds
379: 
380:         # create position embeddings to be shared across the decoder layers
381:         position_embeddings = self.rotary_emb(hidden_states, position_ids)
382: 
383:         for decoder_layer in self.layers[: self.config.num_hidden_layers]:
384:             hidden_states = decoder_layer(
385:                 hidden_states,
386:                 attention_mask=causal_mask_mapping[decoder_layer.attention_type],
387:                 position_ids=position_ids,
388:                 past_key_values=past_key_values,
389:                 use_cache=use_cache,
390:                 cache_position=cache_position,
391:                 position_embeddings=position_embeddings,
392:                 **kwargs,
393:             )
394: 
395:         hidden_states = self.norm(hidden_states)
396:         return BaseModelOutputWithPast(
397:             last_hidden_state=hidden_states,
```

## Capture block input then outputs
/home/fdebe/miniconda3/envs/copernicus2/lib/python3.10/site-packages/transformers/utils/generic.py:1020-1038
```
1020:             def make_capture_wrapper(module, orig_forward, key, index):
1021:                 @wraps(orig_forward)
1022:                 def wrapped_forward(*args, **kwargs):
1023:                     if key == "hidden_states" and len(collected_outputs[key]) == 0:
1024:                         collected_outputs[key] += (args[0],)
1025:                     if kwargs.get("debug_io", False):
1026:                         with model_addition_debugger_context(
1027:                             module, kwargs.get("debug_io_dir", "~/model_debug"), kwargs.get("prune_layers")
1028:                         ):
1029:                             output = orig_forward(*args, **kwargs)
1030:                     else:
1031:                         output = orig_forward(*args, **kwargs)
1032:                     if not isinstance(output, tuple):
1033:                         collected_outputs[key] += (output,)
1034:                     elif output[index] is not None:
1035:                         if key not in collected_outputs:
1036:                             collected_outputs[key] = (output[index],)
1037:                         else:
1038:                             collected_outputs[key] += (output[index],)
```

## Replace final saved hidden state with normalized last_hidden_state
/home/fdebe/miniconda3/envs/copernicus2/lib/python3.10/site-packages/transformers/utils/generic.py:1092-1103
```
1092:             for key in collected_outputs:
1093:                 if key == "hidden_states":
1094:                     if not tie_last_hidden_states:
1095:                         pass
1096:                     elif hasattr(outputs, "vision_hidden_states"):
1097:                         collected_outputs[key] = collected_outputs[key][:-1]
1098:                         collected_outputs[key] += (outputs.vision_hidden_states,)
1099:                     elif hasattr(outputs, "last_hidden_state"):
1100:                         collected_outputs[key] = collected_outputs[key][:-1]
1101:                         collected_outputs[key] += (outputs.last_hidden_state,)
1102: 
1103:                     outputs[key] = collected_outputs[key]
```
