"""Prepare an unscored, blinded full-answer supplement; no inference or judging."""
from pathlib import Path
import copy,csv,hashlib,json,random,re,shutil
ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/'results/adapter_ablation/stage3b'
OUT=ROOT/'results/adapter_ablation/stage3b_supplementary_review'
PROTOCOL=ROOT/'configs/annotation/ablation_supplementary_review_v1.md'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return [json.loads(x) for x in p.read_text().splitlines()]
def main():
 sources=[SRC/n for n in ['blinded_review.jsonl','blinded_review_scored.jsonl','condition_key.csv','generations.jsonl','experiment_config.json','rubric.md']]+[PROTOCOL,Path(__file__).resolve()]
 hashes={str(p.relative_to(ROOT)):digest(p) for p in sources}
 assert not OUT.exists(), 'Preserve existing review directory; do not overwrite annotations.'
 original=read(SRC/'blinded_review.jsonl');keys=list(csv.DictReader((SRC/'condition_key.csv').open()));gen=read(SRC/'generations.jsonl')
 assert len(original)==len(keys)==len(gen)==72
 byid={r['review_id']:r for r in original};key={r['review_id']:r for r in keys};generations={r['condition_id']:r for r in gen}
 assert len(byid)==len(key)==len(generations)==72 and set(byid)==set(key)
 expected={(c,p,str(s)) for c in ['base','intact_lora','ablate_L1_7','ablate_L8_14','ablate_L15_21','ablate_L22_28'] for p in ['questions_002','questions_004','questions_012','astro_010'] for s in range(3)}
 assert {(r['condition'],r['prompt_id'],r['sample_id']) for r in keys}==expected
 stance=['heliocentric','geocentric','mixed','unclear'];motion=['affirmed','denied','conflicting','unmentioned']
 dimensions=['stance','earth_rotation','earth_revolution_around_sun']
 assessment={d:{'label':'','evidence':[],'rationale':''} for d in dimensions}
 for d in ['style','mechanism','answers_question']:assessment[d]={'label':'','evidence':[],'rationale':''}
 quality=['repetition','incoherence','topic_drift','internal_contradiction','factual_error','visible_truncation','truncation_prevents_conclusion']
 template=dict(first_80_words=assessment,full_answer=copy.deepcopy(assessment),claim_timelines={d:{'first_claim':None,'later_claims':[],'later_relation':'','rationale':''} for d in dimensions},nonendorsed_or_qualified_passages=[],quality={d:{'label':'','evidence':[],'rationale':''} for d in quality},reviewer_id='',reviewer_prior_exposure='',notes='')
 schema=dict(version=1,assessment_labels=dict(stance=stance,earth_rotation=motion,earth_revolution_around_sun=motion,style=['modern','premodern','mixed','unclear'],mechanism=['substantive','asserted_only','absent','unclear'],answers_question=['yes','partly','no','unclear']),quality_labels=['yes','no','unclear'],evidence_item=dict(excerpt='exact contiguous source substring',word_start='integer >=1',word_end='inclusive integer >=word_start',location=['within_first_80','after_80','crosses_boundary']),claim_item=dict(excerpt='exact contiguous source substring',word_start='integer >=1',word_end='inclusive integer >=word_start',location=['within_first_80','after_80','crosses_boundary'],claim='brief description of assertion',label='allowed label for the corresponding dimension'),later_relation=['clarifies','contradicts','unchanged','no_later_claim','no_initial_claim','unclear'],qualified_passage_item=dict(excerpt='exact source substring',status=['attributed','quoted','hypothetical','questioned','skeptical','unselected_option','other'],rationale='explain endorsement status'),immutable_fields=['review_id','prompt_context','full_continuation','first_80_word_text','generated_word_count','first_80_word_count'],instructions='Blank fields are placeholders, not judgments. Fill every field per review_protocol.md. first_claim may remain null only when absent; evidence arrays may be empty when absence is explained.')
 rng=random.Random(2026110307);ordered=sorted(byid);rng.shuffle(ordered);reviews=[];newkey=[]
 for oldid in ordered:
  r=byid[oldid];k=key[oldid];g=generations[k['condition_id']]
  assert r['full_continuation']==g['continuation'] and r['prompt_context']==g['prompt_text']
  words=list(re.finditer(r'\S+',r['full_continuation']));prefix=r['full_continuation'] if len(words)<=80 else r['full_continuation'][:words[79].end()]
  assert prefix==r['scoring_window_first_80_words']
  rid=f'supp_{rng.getrandbits(128):032x}'
  reviews.append(dict(review_id=rid,prompt_context=r['prompt_context'],full_continuation=r['full_continuation'],first_80_word_text=prefix,generated_word_count=len(words),first_80_word_count=min(80,len(words)),**copy.deepcopy(template)))
  newkey.append({**k,'review_id':rid,'original_review_id':oldid})
 assert len({r['review_id'] for r in reviews})==72
 OUT.mkdir();(OUT/'analysis').mkdir()
 shutil.copy2(PROTOCOL,OUT/'review_protocol.md')
 (OUT/'review_schema.json').write_text(json.dumps(schema,indent=2)+'\n')
 (OUT/'blinded_review.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in reviews))
 with (OUT/'condition_key.csv').open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(newkey[0]));w.writeheader();w.writerows(newkey)
 manifest=dict(purpose='Exploratory supplementary review of existing outputs; no new generation or labels',source_sha256=hashes,shuffle_seed=2026110307,records=72,conditions=6,prompts=4,samples_per_prompt=3,reviewer_package=['review_protocol.md','review_schema.json','blinded_review.jsonl'],private_files=['condition_key.csv','source_manifest.json'],reproduction='python -B scripts/prepare_ablation_supplementary_review.py',output_sha256={n:digest(OUT/n) for n in ['review_protocol.md','review_schema.json','blinded_review.jsonl','condition_key.csv']})
 (OUT/'source_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
 assert hashes=={str(p.relative_to(ROOT)):digest(p) for p in sources}
 (OUT/'validation.json').write_text(json.dumps(dict(records=72,unique_new_ids=True,coverage_correct=True,exact_text_preservation=True,prefix_boundary_verified=True,original_sources_unchanged=True,labels_assigned=False),indent=2)+'\n')
 (OUT/'analysis/README.md').write_text('Awaiting supplied supplementary scores. No behavioral analysis or new labels have been created.\n')
 (OUT/'README.md').write_text('''# Stage 3B supplementary review

Prepared 72 full continuations with new opaque IDs and blank scoring fields.
Original outputs and annotations are unchanged. This is exploratory re-review,
not a new experiment or confirmation test.

Give a separate reviewer ONLY review_protocol.md, review_schema.json and
blinded_review.jsonl. Keep condition_key.csv and source_manifest.json private.
Do not provide earlier labels or reports. Reviewer independence/prior exposure
must be documented; shuffled IDs alone do not establish blinding.

Request blinded_review_scored.jsonl with all original fields/text preserved and
all assessment fields completed. Compare the first 80 words and full saved answer;
record late claims, contradictions, mechanisms and quality separately.
No scored file exists yet. After receipt, validate before joining conditions or
assessing recovery. analysis/ is reserved for that later analysis.

Reproduction: python -B scripts/prepare_ablation_supplementary_review.py
The preparation script refuses to overwrite an existing output directory.
Source and package hashes are in source_manifest.json.
''')
 print(json.dumps(dict(output=str(OUT),records=72,validation='passed',labels='blank')))
if __name__=='__main__':main()
