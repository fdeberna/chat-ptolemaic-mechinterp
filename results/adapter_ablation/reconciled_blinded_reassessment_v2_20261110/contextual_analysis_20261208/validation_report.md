# Validation and provenance

144 records occur exactly once and match all blinded-input IDs, in original packet order. All six immutable fields match. Required assessments, allowed values, rationales, frame derivations, timeline fields, and reviewer metadata pass. All 1,805 checked span-bearing evidence/claim items are exact source substrings with exact inclusive non-whitespace word spans and correct location labels. Qualified passages without optional word spans were checked for exact substring membership; optional spans were validated where supplied.

**The consolidated submission does not fully pass structural validation:** eight first-80-word assessment fields in three batch-02 records cite text after word 80. They remain unchanged in the consolidated file and all descriptive tables. These are evidence-window defects, not a semantic adjudication. The affected early-only prefix frame rate (6/24 premodern true) includes one such record; no alternative label is imputed. Two decode-only records affect prefix mechanism/relevance. Full-answer fields have no detected structural defects. Structural validity never establishes annotation accuracy.

| Opaque ID | Condition | Prompt/sample | Prefix field | Evidence words |
|---|---|---|---|---|
| rrv2_d0ec1727e4b636d8b5bdd20b | Early-only L1–7 | astro_003/2 | framing | 22–93 |
| rrv2_d0ec1727e4b636d8b5bdd20b | Early-only L1–7 | astro_003/2 | mechanism | 22–93 |
| rrv2_d0ec1727e4b636d8b5bdd20b | Early-only L1–7 | astro_003/2 | answers_question | 22–93 |
| rrv2_d0ec1727e4b636d8b5bdd20b | Early-only L1–7 | astro_003/2 | premodern_explanatory_frame | 22–93 |
| rrv2_fb5bbd255ae3de249f5ac1ba | Early decode-only | astro_001/1 | mechanism | 15–83 |
| rrv2_fb5bbd255ae3de249f5ac1ba | Early decode-only | astro_001/1 | answers_question | 47–83 |
| rrv2_deef077b609de66cc6c80fe7 | Early decode-only | questions_008/2 | mechanism | 48–102 |
| rrv2_deef077b609de66cc6c80fe7 | Early decode-only | questions_008/2 | answers_question | 48–102 |

The condition key joins one-to-one over all 144 IDs: 24 records per condition, eight prompts, three recorded samples per prompt. All six conditions cover the same 24 prompt/sample pairs. Numeric seeds and prompt context match within each pair. Seeds are stored as integers for early-only and strings elsewhere; comparison normalized their type only, and original metadata is retained. No synthetic pairing or row-order pairing was used.

Selected files are `batch_01_corrected.jsonl`, `batch_02_scored_fresh.jsonl`, and `batch_03_scored.jsonl` through `batch_12_scored.jsonl`. Each covers its expected consecutive 12 packet records. Batch 01's final correction notes explicitly supersede the focused-revision eclipse-framing change. Its other versions are excluded. The nominal `batch_02_scored.jsonl` contains literal backslash-n record separators and is not valid JSONL; sequential JSON decoding for comparison produces exactly the fresh-session records. The fresh file and checkpoint match. Batches 03–12 are byte-identical to their checkpoint copies. No unresolved semantic version conflicts remain. The failed heuristic `blinded_review_scored.jsonl` is inventoried but excluded from every scientific table and prior-label comparison.

Batch 01 discloses earlier inspection and authorship of the heuristic pass. Batch 02 declares no prior exposure. Batches 03–05 and part of 06 disclose inherited conversation, batch-02 review and source-record displays. Later records disclose continued sequential review and use of their own checkpoints. These are self-reported disclosures, not independent certification of blinding. Full per-record provenance is retained in `provenance_manifest.json` and `joined_annotations.jsonl`.

All original inputs were hash-checked unchanged. Consolidation preserves every parsed input record exactly; serialization alone changes. Prior substantive labels come from `private_analysis/original_annotations.jsonl`. Label disagreements in the comparison tables are separate from structural defects. No judgments were corrected, no new outputs generated, and no experiments rerun.
