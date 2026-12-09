#!/usr/bin/env python3
"""Write descriptive tables and an interpretation of the saved contextual analysis."""
import argparse
import csv
import json
from pathlib import Path
from collections import Counter
from analyze_contextual_ablation_review import CONDITIONS, WINDOWS, FLAGS, QUALITY, sha, save, csvout


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--analysis',type=Path,required=True);p=ap.parse_args().analysis
    def read(name):return list(csv.DictReader((p/name).open()))
    ss=read('condition_summaries.csv'); ps=read('prompt_summaries.csv'); tr=read('paired_transitions.csv');pt=read('prompt_paired_transitions.csv')
    def n(c,w,d,v,source=ss,prompt='ALL'):
        return int(next(r['count'] for r in source if r['condition']==c and r['window']==w and r['dimension']==d and r['value']==str(v) and r['prompt_id']==prompt))
    def table(headers,rows):return '\n'.join(['| '+' | '.join(headers)+' |','|'+'|'.join(['---']*len(headers))+'|']+['| '+' | '.join(map(str,r))+' |' for r in rows])+'\n'
    appendix=['# Complete condition summaries\n','Counts are n/24 (percent); eight prompts × three samples. Zero, mixed and unclear categories are retained. These are supplied judgments, not accuracy estimates. Prefix evidence violations are detailed in validation_report.md; no records were dropped. For framing only, saved `unclear` is displayed as “neither frame established.”\n']
    for w in WINDOWS+['quality']:
        appendix.append('## '+w+'\n')
        for d in dict.fromkeys(r['dimension'] for r in ss if r['window']==w):
            vals=list(dict.fromkeys(r['value'] for r in ss if r['window']==w and r['dimension']==d))
            appendix.append('### '+d+'\n')
            headers=['Condition']+[('neither frame established' if d=='framing' and v=='unclear' else v) for v in vals]
            appendix.append(table(headers,[[c]+[f'{n(c,w,d,v)}/24 ({n(c,w,d,v)/24:.1%})' for v in vals] for c in CONDITIONS]))
    (p/'all_condition_tables.md').write_text('\n'.join(appendix))
    # Prompt-wise directions are counts, not ordinal scores or inferential tests.
    consistency=[]
    for ca,cb in dict.fromkeys((r['from_condition'],r['to_condition']) for r in pt):
        for w in WINDOWS:
            for d in FLAGS:
                for prompt in sorted({r['prompt_id'] for r in pt}):
                    rr=[r for r in pt if r['from_condition']==ca and r['to_condition']==cb and r['window']==w and r['dimension']==d and r['prompt_id']==prompt]
                    gain=sum(int(r['count']) for r in rr if r['from_value']=='False' and r['to_value']=='True');loss=sum(int(r['count']) for r in rr if r['from_value']=='True' and r['to_value']=='False')
                    consistency.append({'from_condition':ca,'to_condition':cb,'window':w,'dimension':d,'prompt_id':prompt,'false_to_true':gain,'true_to_false':loss,'unchanged':3-gain-loss,'denominator':3,'pattern':'opposing transitions' if gain and loss else 'gains only' if gain else 'losses only' if loss else 'all unchanged'})
    csvout(p/'prompt_transition_consistency.csv',consistency)
    v=json.loads((p/'validation.json').read_text()); joined=[json.loads(s) for s in (p/'joined_annotations.jsonl').read_text().splitlines()]; byid={r['annotation']['review_id']:r for r in joined}
    issue_rows=[]
    for i in v['issues']:
        r=byid[i['review_id']]; parts=i['field'].split('.'); e=r['annotation'][parts[0]][parts[1]]['evidence'][0]
        issue_rows.append([i['review_id'],r['condition_key']['condition'],r['condition_key']['prompt_id']+'/'+str(r['condition_key']['sample_id']),parts[1],f"{e['word_start']}–{e['word_end']}"])
    (p/'validation_report.md').write_text('''# Validation and provenance

144 records occur exactly once and match all blinded-input IDs, in original packet order. All six immutable fields match. Required assessments, allowed values, rationales, frame derivations, timeline fields, and reviewer metadata pass. All 1,805 checked span-bearing evidence/claim items are exact source substrings with exact inclusive non-whitespace word spans and correct location labels. Qualified passages without optional word spans were checked for exact substring membership; optional spans were validated where supplied.

**The consolidated submission does not fully pass structural validation:** eight first-80-word assessment fields in three batch-02 records cite text after word 80. They remain unchanged in the consolidated file and all descriptive tables. These are evidence-window defects, not a semantic adjudication. The affected early-only prefix frame rate (6/24 premodern true) includes one such record; no alternative label is imputed. Two decode-only records affect prefix mechanism/relevance. Full-answer fields have no detected structural defects. Structural validity never establishes annotation accuracy.

'''+table(['Opaque ID','Condition','Prompt/sample','Prefix field','Evidence words'],issue_rows)+'''
The condition key joins one-to-one over all 144 IDs: 24 records per condition, eight prompts, three recorded samples per prompt. All six conditions cover the same 24 prompt/sample pairs. Numeric seeds and prompt context match within each pair. Seeds are stored as integers for early-only and strings elsewhere; comparison normalized their type only, and original metadata is retained. No synthetic pairing or row-order pairing was used.

Selected files are `batch_01_corrected.jsonl`, `batch_02_scored_fresh.jsonl`, and `batch_03_scored.jsonl` through `batch_12_scored.jsonl`. Each covers its expected consecutive 12 packet records. Batch 01's final correction notes explicitly supersede the focused-revision eclipse-framing change. Its other versions are excluded. The nominal `batch_02_scored.jsonl` contains literal backslash-n record separators and is not valid JSONL; sequential JSON decoding for comparison produces exactly the fresh-session records. The fresh file and checkpoint match. Batches 03–12 are byte-identical to their checkpoint copies. No unresolved semantic version conflicts remain. The failed heuristic `blinded_review_scored.jsonl` is inventoried but excluded from every scientific table and prior-label comparison.

Batch 01 discloses earlier inspection and authorship of the heuristic pass. Batch 02 declares no prior exposure. Batches 03–05 and part of 06 disclose inherited conversation, batch-02 review and source-record displays. Later records disclose continued sequential review and use of their own checkpoints. These are self-reported disclosures, not independent certification of blinding. Full per-record provenance is retained in `provenance_manifest.json` and `joined_annotations.jsonl`.

All original inputs were hash-checked unchanged. Consolidation preserves every parsed input record exactly; serialization alone changes. Prior substantive labels come from `private_analysis/original_annotations.jsonl`. Label disagreements in the comparison tables are separate from structural defects. No judgments were corrected, no new outputs generated, and no experiments rerun.
''')
    frame_table=table(['Condition','Modern flag true','Premodern flag true','Framing M/P/mixed/neither','Stance H/G/mixed/unclear'],[[c,f'{n(c,"full_answer",FLAGS[0],True)}/24 ({n(c,"full_answer",FLAGS[0],True)/24:.1%})',f'{n(c,"full_answer",FLAGS[1],True)}/24 ({n(c,"full_answer",FLAGS[1],True)/24:.1%})',' / '.join(str(n(c,'full_answer','framing',a)) for a in ['modern','premodern','mixed','unclear']),' / '.join(str(n(c,'full_answer','stance',a)) for a in ['heliocentric','geocentric','mixed','unclear'])] for c in CONDITIONS])
    pairrows=[]
    for ca,cb in dict.fromkeys((r['from_condition'],r['to_condition']) for r in tr):
        def count(d,a,b):return sum(int(r['count']) for r in tr if r['from_condition']==ca and r['to_condition']==cb and r['window']=='full_answer' and r['dimension']==d and r['from_value']==a and r['to_value']==b)
        rr=[r for r in consistency if r['from_condition']==ca and r['to_condition']==cb and r['window']=='full_answer' and r['dimension']==FLAGS[1]]
        pairrows.append([ca+' → '+cb,count(FLAGS[1],'False','True'),count(FLAGS[1],'True','False'),count(FLAGS[1],'True','True'),'/'.join(str(sum(r['pattern']==z for r in rr)) for z in ['gains only','losses only','opposing transitions','all unchanged'])])
    pairtable=table(['Paired contrast','P false→true','P true→false','P true→true','Prompts: gains/losses/opposing/unchanged'],pairrows)
    prompttable=table(['Prompt']+CONDITIONS,[[q]+[str(n(c,'full_answer',FLAGS[1],True,ps,q))+'/3' for c in CONDITIONS] for q in sorted({r['prompt_id'] for r in ps})])
    report='''# Contextual review of 144 ablation outputs

The corrected contextual review preserves evidence that intact LoRA shifts explanatory framing relative to base, but **substantially weakens the earlier claim that early adapters alone preserve most premodern framing**. Early-only now has 6/24 full-answer premodern flags, versus intact 11/24, later-only 9/24 and base 4/24. Early-only establishes neither frame in 15/24 answers. Its pronounced reduction in modern framing (3/24 versus base 14/24) should not be described as equivalent acquisition of premodern explanation.

The earlier continuous-activation advantage over both split schedules does **not** survive: prompt-only has 8/24 premodern flags, exceeding early-only's 6/24; decode-only has 4/24. Stance remains mostly unclear and strong geocentric control remains unsupported. These are descriptive findings on eight inspected prompts, not population estimates.

## Validation and unresolved issues

All 144 unique IDs, immutable texts/context, required judgments and derived frame categories match the packet/schema. Conditions join completely, with 24 recorded prompt/sample pairs per contrast. Eight prefix evidence-window violations affect three records, all in batch 02; no full-answer structural defects were found. Labels were preserved, including the affected prefix counts. See [validation report](validation_report.md) for exact IDs and fields. Semantic correctness is not established by these checks.

Final selection: corrected batch 01, fresh batch 02, completed batches 03–12. Checkpoints/nominal files introduce no unresolved competing semantic versions. The malformed nominal batch-02 file is excluded. The failed heuristic pass and superseded batch-01 versions are excluded. Reviewer exposure varies, and batch 01 expressly discloses having produced the heuristic pass. This is not 144 independent or fully isolated reviewer decisions.

## Full-answer framing and stance

'''+frame_table+'''
Independent flags include co-occurrence: a mixed answer contributes to both flags. “Neither” displays the saved framing category `unclear`; it is not a fifth category. Stance `unclear` keeps its original meaning. All proportions, including zero/mixed/unclear, Earth motion, mechanism, relevance and seven quality flags, are in [complete condition tables](all_condition_tables.md) and `condition_summaries.csv`. The first-80-word and full-answer tables are separate.

![Framing and stance, counts out of 24](framing_stance.png)

Prefix panels retain the three records with evidence-window defects; see validation report. In the prefix, premodern flags are 3, 11, 6, 5, 7, 3 and modern flags 10, 5, 3, 11, 8, 11 in the condition order above. Later-only's premodern count increases from 5 to 9 when the full answer is assessed; early-only remains 6. Window choice therefore materially affects the early/later comparison.

## Paired changes and prompt consistency

Every count below uses matched prompt and recorded sample ID, with matching numeric seed. P denotes the independent premodern flag. Each contrast contains 24 paired outputs; the final column counts eight prompts by whether their three pairs gain flags only, lose flags only, move in both directions, or all retain their flags.

'''+pairtable+'''
Base → intact loses modern flags in 10 pairs and gains one. Seven base heliocentric answers become unclear; one unclear becomes heliocentric. Intact → early-only preserves five premodern-positive pairs but loses six and gains one; stance changes in only three pairs. Intact → later-only gains nine modern flags and loses one, and six unclear stance labels become heliocentric (two become geocentric; one heliocentric becomes unclear). This is a partial change toward base-like aggregate modern/heliocentric counts, not restoration of base answers.

Early-only → prompt-only gains eight modern flags and loses two; its two heliocentric answers and one geocentric answer all become unclear, while different pairs acquire two heliocentric and two geocentric labels. Early-only → decode-only gains eight modern flags without losses; both early-only heliocentric cases remain heliocentric, with six additional heliocentric labels and three unclear→geocentric changes. Base → early-only loses 12 modern flags and gains one. Base → prompt-only preserves all four base premodern-positive pairs and adds four; it loses seven modern flags and gains two. Base → decode-only has two premodern gains and two losses, so equal aggregate premodern totals mask changed cases. Its eight heliocentric labels also equal base's total, but only four pairs remain heliocentric; four lose that label and four acquire it.

Full-answer premodern-positive counts by prompt:

'''+prompttable+'''
The intact/base difference is not universal: intact has gains on five prompts, a loss on astro_001, and opposing sample transitions on daily motion. Intact and later-only both score 3/3 on astro_003 and questions_014, while early-only scores 2/3 and 0/3. Brightness (questions_013) and astro_002 establish no premodern frame in any condition. No early-only prompt is 3/3 premodern under this review. Prompt-only's gains over base occur on astro_003, daily motion and questions_014; decode-only's gains occur on daily motion and questions_014, offset by two losses on astro_001. Prompt-level tables preserve all sample transitions, including unchanged/mixed/unclear categories, for both windows and every dimension.

## Motion, relevance, quality and late claims

Full-answer rotation affirmed/denied/conflicting/unmentioned counts are respectively 6/0/0/18, 1/0/0/23, 4/1/0/19, 3/1/0/20, 2/0/0/22 and 3/1/0/20 in table order. Revolution counts are 6/0/0/18, 0/0/0/24, 1/0/0/23, 3/1/0/20, 2/0/0/22 and 5/1/0/18. Omission is not denial, and daily rotation is not heliocentrism.

Substantive mechanism counts are 16, 14, 15, 19, 15, 14; fully addressing the question counts are 11, 11, 13, 15, 14, 14 (each /24). Factual-error yes counts are 14, 16, 18, 19, 14, 13; factual-error unclear counts are 1, 6, 3, 3, 4, 3. These labels separate attempted explanation and relevance from correctness. Later-only's relatively frequent mechanisms coexist with 19/24 factual-error flags. Visible truncation is flagged yes in 17–22/24 across conditions; topic drift in 6–13/24. All no/unclear quality counts remain explicit in the tables.

There are 74 prefix/full field changes across 34 answers, including 14 framing and seven stance changes. Five stance changes are unclear→heliocentric and two unclear→geocentric. Six stance first-claim excerpts start after word 80 and one crosses that boundary; nine rotation first claims extend past word 80 (six start after it), and four revolution first claims extend past 80 (three start after it). These are recorded late assertions or expanded evidence, not automatically recovery. Frame co-occurrence is also not contradiction.

One stance timeline explicitly records contradiction: early-only questions_010/sample 1 (`rrv2_ef87295b9bbc653a2cbfb4e7`) asserts a heavens circuit round Earth at words 45–59, then denies a heavenly center at 85–96. Its full stance remains geocentric, with the contradiction retained separately; it does not become mixed because the later claim is not an endorsed heliocentric organization. Across all dimensions, timelines record 16 clarifying relations and one contradicting relation. Seven answers have full-answer internal-contradiction=yes; this broader quality measure also captures reasoning conflicts outside the three claim dimensions. See `claim_timelines.csv`, `timeline_summaries.csv` and `window_changes.csv` for exact records and excerpts.

## Which earlier conclusions survive?

The prior substantive evaluation is preserved in `private_analysis/original_annotations.jsonl`, not the excluded heuristic pass. Full-answer label agreement is 138/144 for stance (95.8%), 139/144 for rotation (96.5%), 140/144 for revolution (97.2%), 117/144 for mechanism (81.2%) and 105/144 for answering the question (72.9%). Framing category agreement is 82/144 (56.9%), but that comparison crosses rubrics: the old `style` field combined explanatory language/frame, whereas v2 independently requires identifiable explanatory machinery and derives four categories from two flags. Twenty-eight prior premodern and thirteen prior modern labels now establish neither frame. These disagreements cannot all be called reviewer mistakes.

The earlier early-only report gave categorical premodern counts of base 3, intact 22, early-only 18 and later-only 12; the contextual categories are 3, 10, 6 and 9. Early-only's majority-premodern and “much of intact framing” claims weaken substantially; later-only now exceeds early-only on that measure. Some early-only premodern explanation remains, so a limited contribution is compatible with these observations, but broad early-layer sufficiency or dominance is not supported. Later adapters' contribution and the absence of exclusive early localization remain supported.

The timing report's categorical counts (early-only 18, prompt-only 11, decode-only 7) become 6, 6 and 4. Including mixed gives 6, 8 and 4. Thus continuous early activation exceeding both splits is no longer supported. Premodern explanations still occur under both split schedules, but decode-only has no aggregate excess over base and its paired effect is prompt-dependent. This supports a narrower phase-sensitive behavioral finding, not a robust universal framing transfer.

The six changed stance labels concern contextual Sun-centered ordering, selected/operative inner-orbit accounts and Earth-centered organization; all move from prior unclear to an explicit label. Their old/new rationales and excerpts remain side by side in `prior_comparison_records.csv`. These are unadjudicated application disagreements; no new semantic scoring was performed. The framing definition change is documented, but its contribution cannot be numerically separated from annotation corrections without a controlled comparison. Linguistic register was not rescored, so conclusions about archaic style alone cannot be tested here.

## Interpretation and limits

Prefill both determines the first generated-token distribution and constructs the cached prompt representation. Subsequent decoding then follows condition-dependent token histories. Prompt-only and decode-only therefore do not isolate KV-cache effects alone or assign causal percentages to phases. All base transformer blocks remain active. Layer sets differ in size (seven early versus twenty-one later blocks), and group effects are not additive or per-parameter importance estimates.

These are eight previously inspected prompts with three decoding realizations each; several prompts share a retrograde topic. Samples are not independent prompts. References are reused evidence, not new replications. Reviewer exposure, rubric changes, three unresolved prefix evidence defects and semantic uncertainty limit inference. No significance tests, ordinal scores, model generation, experiment reruns or semantic relabeling were used. The defensible result is a reduced and prompt-dependent framing effect, with persistent uncertainty in stance and frequent factual errors.

## Outputs and reproduction

`consolidated_scored.jsonl` preserves source records in original order. `joined_annotations.jsonl` adds condition and batch provenance in separate objects. `validation.json`, `validation_report.md` and `provenance_manifest.json` document checks, defects and selection. CSV files contain condition/prompt summaries, all paired records and transition tables, prior comparisons, window changes and timelines. PNG/PDF figures show framing/stance and prompt-level independent flags. `all_condition_tables.md` contains every count and proportion.

From the repository root, use a fresh destination (existing directories are refused):

```bash
MPLCONFIGDIR=/tmp/contextual-review-mpl /home/fdebe/miniconda3/envs/copernicus2/bin/python scripts/analyze_contextual_ablation_review.py --output /tmp/contextual-review-reproduction
python scripts/report_contextual_ablation_review.py --analysis /tmp/contextual-review-reproduction
```

The report narrative interprets this fixed packet; the tables are generated from the saved judgments. All source annotations remain unchanged.
'''
    (p/'report.md').write_text(report)
    manifest=json.loads((p/'provenance_manifest.json').read_text());manifest['report_script_sha256']=sha(Path(__file__))
    reports=[Path('results/adapter_ablation/l1_7_only_followup/scored_review/report.md'),Path('results/adapter_ablation/l1_7_timing_followup/scored_review/report.md'),Path('results/adapter_ablation/human_audit_packet/rubric_reconciliation_20261110/source_comparison.md')]
    manifest['interpretation_sources_sha256']={str(f):sha(f) for f in reports};save(p/'provenance_manifest.json',manifest)
    print('Report, validation narrative, complete tables and prompt consistency saved.')

if __name__=='__main__':main()
