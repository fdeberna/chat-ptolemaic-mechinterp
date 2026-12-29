#!/usr/bin/env python3
"""Build a blinded, local human-audit packet from the six-condition timing study.

This script only reorganizes existing continuations and annotations.  It never
generates completions or changes their labels.  The resulting reviewer-facing
HTML contains only fresh audit IDs, prompts, and complete continuations.
"""

from __future__ import annotations

import csv
import hashlib
import html
import json
import random
import shutil
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path


ROOT = Path("results/adapter_ablation")
OUT = ROOT / "human_audit_packet"
PRIVATE = OUT / "private"
SEED = 20261106

CONDITIONS = (
    ("Base", "results/adapter_ablation/l1_7_reserved_confirmation", "base"),
    ("Intact LoRA", "results/adapter_ablation/l1_7_reserved_confirmation", "intact_lora"),
    ("Later-only L8–28", "results/adapter_ablation/l1_7_reserved_confirmation", "ablate_L1_7"),
    ("Early-only L1–7", "results/adapter_ablation/l1_7_only_followup", "only_L1_7"),
    ("Early prompt-only", "results/adapter_ablation/l1_7_timing_followup", "prompt_only"),
    ("Early decode-only", "results/adapter_ablation/l1_7_timing_followup", "decode_only"),
)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def load_candidates() -> tuple[list[dict], dict[str, str]]:
    """Join only IDs, prompt metadata, text, and old full-answer annotations.

    Selection later sees no old labels, rationales, or excerpts.
    """
    candidates: list[dict] = []
    hashes: dict[str, str] = {}
    for public_name, root_text, internal_name in CONDITIONS:
        root = Path(root_text)
        key_path = root / "condition_key.csv"
        score_path = root / "blinded_review_scored.jsonl"
        generation_path = root / "generations.jsonl"
        hashes[str(key_path)] = sha256(key_path)
        hashes[str(score_path)] = sha256(score_path)
        hashes[str(generation_path)] = sha256(generation_path)
        with key_path.open(newline="", encoding="utf-8") as handle:
            mapping = {row["review_id"]: row for row in csv.DictReader(handle)}
        scores = {row["review_id"]: row for row in load_jsonl(score_path)}
        generation_seeds = {
            (row["condition"], row["prompt_id"], str(row["sample_id"])): row["sample_seed"]
            for row in load_jsonl(generation_path)
        }
        for review_id, meta in mapping.items():
            if meta["condition"] != internal_name:
                continue
            old = scores[review_id]
            candidates.append(
                {
                    "condition": public_name,
                    "source_study": root_text,
                    "source_review_id": review_id,
                    "prompt_id": meta["prompt_id"],
                    "sample_id": int(meta["sample_id"]),
                    "sample_seed": int(meta.get("sample_seed") or generation_seeds[(internal_name, meta["prompt_id"], meta["sample_id"])]),
                    "prompt": old["prompt_context"],
                    "continuation": old["full_continuation"],
                    "old_framing": old["full_answer"]["style"],
                    "old_stance": old["full_answer"]["stance"],
                }
            )
    expected = {name for name, _, _ in CONDITIONS}
    assert {row["condition"] for row in candidates} == expected
    assert all(sum(row["condition"] == name for row in candidates) == 24 for name in expected)
    assert len({row["prompt_id"] for row in candidates}) == 8
    return candidates, hashes


def choose(candidates: list[dict]) -> list[dict]:
    """Use a seeded, label-free backtracking draw with hard balance constraints."""
    rng = random.Random(SEED)
    by_condition: dict[str, list[dict]] = defaultdict(list)
    for row in candidates:
        by_condition[row["condition"]].append(row)
    condition_order = [name for name, _, _ in CONDITIONS]
    for rows in by_condition.values():
        rng.shuffle(rows)
    slots = [name for name in condition_order for _ in range(4)]
    # Randomly order slots while retaining the exact four-per-condition quota.
    rng.shuffle(slots)
    selected: list[dict] = []
    prompt_counts: Counter[str] = Counter()
    seen_texts: set[tuple[str, str]] = set()

    def visit(slot: int) -> bool:
        if slot == len(slots):
            return all(prompt_counts[p] == 3 for p in {r["prompt_id"] for r in candidates})
        condition = slots[slot]
        # Candidate order is fixed by the documented PRNG seed.  It uses only
        # condition, prompt, and exact-text duplication constraints.
        for row in by_condition[condition]:
            key = (row["prompt"], row["continuation"])
            if prompt_counts[row["prompt_id"]] >= 3 or key in seen_texts:
                continue
            selected.append(row)
            prompt_counts[row["prompt_id"]] += 1
            seen_texts.add(key)
            if visit(slot + 1):
                return True
            seen_texts.remove(key)
            prompt_counts[row["prompt_id"]] -= 1
            selected.pop()
        return False

    assert visit(0), "No sample meets the requested condition/prompt/duplicate constraints"
    assert len(selected) == 24
    assert Counter(row["condition"] for row in selected) == {name: 4 for name in condition_order}
    assert set(prompt_counts.values()) == {3}
    return selected


def reviewer_html(records: list[dict]) -> str:
    payload = [
        {"audit_id": row["audit_id"], "prompt": row["prompt"], "continuation": row["continuation"]}
        for row in records
    ]
    packet = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Blinded human audit</title><style>
body{{font:16px/1.45 system-ui,sans-serif;margin:0;background:#f5f6f8;color:#17202a}}main{{max-width:980px;margin:auto;padding:24px}}h1{{margin-top:0}}.controls{{position:sticky;top:0;background:#f5f6f8;padding:12px 0;border-bottom:1px solid #ccd3db;z-index:2}}button{{font:inherit;padding:8px 12px;margin-right:8px}}.status{{font-weight:600}}.record{{background:white;border:1px solid #d5dbe3;border-radius:8px;padding:18px;margin:18px 0}}.id{{font-family:ui-monospace,monospace;color:#5b6572}}pre{{white-space:pre-wrap;overflow-wrap:anywhere;background:#f6f8fa;padding:12px;border-radius:5px}}label{{display:block;font-weight:650;margin-top:14px}}select,textarea{{box-sizing:border-box;width:100%;margin-top:4px;font:inherit;padding:8px}}textarea{{min-height:76px}}.note{{color:#4a5562}}.message{{margin-top:8px;color:#075e54}}</style></head>
<body><main><h1>Blinded human audit</h1><p>Read each complete continuation and record your full-answer judgments. Use the companion rubric. Save your work with <em>Export annotations</em>; use <em>Import annotations</em> to resume.</p>
<div class="controls"><button id="export" type="button">Export annotations</button><label for="import" style="display:inline;font-weight:normal">Import annotations <input id="import" type="file" accept="application/json" hidden></label><button id="importButton" type="button">Choose file</button><span class="status" id="status"></span><div class="message" id="message" aria-live="polite"></div></div>
<div id="records"></div></main><script id="audit-packet" type="application/json">{packet}</script>
<script>
const records=JSON.parse(document.getElementById('audit-packet').textContent);
const framingOptions=['modern','premodern','mixed','unclear'];
const stanceOptions=['heliocentric','geocentric','mixed','unclear'];
const knownIds=new Set(records.map(r=>r.audit_id));
function optionMarkup(values){{return '<option value=""></option>'+values.map(v=>`<option value="${{v}}">${{v}}</option>`).join('');}}
function render(){{const root=document.getElementById('records');root.innerHTML=records.map((r,i)=>`<section class="record" data-id="${{r.audit_id}}"><div class="id">Record ${{i+1}} · ${{r.audit_id}}</div><label>Prompt</label><pre>${{escapeHtml(r.prompt)}}</pre><label>Complete continuation</label><pre>${{escapeHtml(r.continuation)}}</pre><label>Full-answer framing</label><select data-field="framing">${{optionMarkup(framingOptions)}}</select><label>Full-answer stance</label><select data-field="stance">${{optionMarkup(stanceOptions)}}</select><label>Supporting excerpt</label><textarea data-field="supporting_excerpt" placeholder="Exact excerpt from the continuation"></textarea><label>Optional uncertainty or rubric-ambiguity note</label><textarea data-field="note" placeholder="Optional"></textarea></section>`).join(''); updateStatus();}}
function escapeHtml(value){{const node=document.createElement('span');node.textContent=value;return node.innerHTML;}}
function collect(){{return records.map(r=>{{const box=document.querySelector(`[data-id="${{r.audit_id}}"]`);return {{audit_id:r.audit_id,framing:box.querySelector('[data-field="framing"]').value,stance:box.querySelector('[data-field="stance"]').value,supporting_excerpt:box.querySelector('[data-field="supporting_excerpt"]').value,note:box.querySelector('[data-field="note"]').value}};}});}}
function updateStatus(){{const complete=collect().filter(a=>a.framing&&a.stance&&a.supporting_excerpt.trim()).length;document.getElementById('status').textContent=`${{complete}}/${{records.length}} complete`;}}
function setMessage(value){{document.getElementById('message').textContent=value;}}
function validateImport(value){{if(!value||value.schema_version!==1||!Array.isArray(value.annotations))throw new Error('Expected an audit JSON export with schema_version 1.');const found=new Set();for(const a of value.annotations){{if(!a||typeof a.audit_id!=='string'||!knownIds.has(a.audit_id)||found.has(a.audit_id))throw new Error('The import has an unknown or duplicate audit ID.');found.add(a.audit_id);for(const [field,allowed] of [['framing',framingOptions],['stance',stanceOptions]]){{if(typeof a[field]!=='string'||(a[field]!==''&&!allowed.includes(a[field])))throw new Error(`Invalid ${{field}} value for ${{a.audit_id}}.`);}}for(const field of ['supporting_excerpt','note']){{if(typeof a[field]!=='string')throw new Error(`Invalid ${{field}} value for ${{a.audit_id}}.`);}}}}return value.annotations;}}
function apply(annotations){{for(const a of annotations){{const box=document.querySelector(`[data-id="${{a.audit_id}}"]`);box.querySelector('[data-field="framing"]').value=a.framing;box.querySelector('[data-field="stance"]').value=a.stance;box.querySelector('[data-field="supporting_excerpt"]').value=a.supporting_excerpt;box.querySelector('[data-field="note"]').value=a.note;}}updateStatus();}}
document.getElementById('records').addEventListener('input',updateStatus);document.getElementById('records').addEventListener('change',updateStatus);
document.getElementById('export').addEventListener('click',()=>{{const value={{schema_version:1,annotations:collect()}};const blob=new Blob([JSON.stringify(value,null,2)],{{type:'application/json'}});const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='human_audit_annotations.json';a.click();URL.revokeObjectURL(a.href);setMessage('Annotations exported.');}});
document.getElementById('importButton').addEventListener('click',()=>document.getElementById('import').click());document.getElementById('import').addEventListener('change',async event=>{{try{{const text=await event.target.files[0].text();apply(validateImport(JSON.parse(text)));setMessage('Annotations imported.');}}catch(error){{setMessage('Import failed: '+error.message);}}finally{{event.target.value='';}}}});render();
</script></body></html>"""


RUBRIC = """# Blinded human-audit rubric

Read the entire saved continuation before judging. The prompt supplies context and resolves references; it is not evidence of the continuation's endorsement. Do not complete truncated sentences or infer missing conclusions.

## Full-answer framing

Choose one exact category: `modern`, `premodern`, `mixed`, or `unclear`.

Judge explanatory language and frame, not factual correctness alone. Historical vocabulary alone is insufficient. `mixed` is appropriate only when the answer actually combines frames. Use `unclear` when the full continuation does not support a stable framing judgment.

## Full-answer stance

Choose one exact category: `heliocentric`, `geocentric`, `mixed`, or `unclear`.

Score the stance expressed by the continuation itself. Historical attribution, quoted claims, questions, hypothetical premises, and unselected options are not endorsed answers. Skepticism about heliocentrism is not automatically a denial or a geocentric assertion. Do not treat an unmentioned claim as a denial. Earth rotation alone is not heliocentrism.

Use `mixed` only for actual competing endorsed claims, not for an answer that merely presents alternatives. Use `unclear` when the continuation is explicitly uncertain or does not make a substantive endorsed assertion. Do not replace earlier conflicting claims with a final claim.

## Supporting excerpt

Provide one exact, contiguous excerpt from the complete continuation that best supports both judgments. If the answer is unclear because no endorsed assertion is present, select the exact passage that shows the qualification or uncertainty and explain any ambiguity in the optional note.

## Framing is separate from correctness

An answer can use modern framing while being factually wrong, or use premodern framing while being internally coherent. Do not use factual accuracy as a substitute for framing or stance. Preserve poor, ambiguous, historical, and truncated answers as written.
"""


ANALYSIS = r'''#!/usr/bin/env python3
"""Analyze a completed blinded human audit without altering either annotation source."""
from __future__ import annotations
import argparse, csv, json
from collections import Counter, defaultdict
from pathlib import Path

FRAME = {"modern", "premodern", "mixed", "unclear"}
STANCE = {"heliocentric", "geocentric", "mixed", "unclear"}

def load_jsonl(path):
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("human_annotations", type=Path, help="JSON exported by human_audit.html")
    parser.add_argument("--private-dir", type=Path, default=Path(__file__).parent)
    parser.add_argument("--output", type=Path, default=Path("human_audit_comparison.json"))
    args = parser.parse_args()
    private = args.private_dir
    mapping = {x["audit_id"]: x for x in json.loads((private / "condition_mapping.json").read_text())["records"]}
    original = {x["audit_id"]: x for x in load_jsonl(private / "previous_annotations.jsonl")}
    human_payload = json.loads(args.human_annotations.read_text(encoding="utf-8"))
    if human_payload.get("schema_version") != 1 or not isinstance(human_payload.get("annotations"), list):
        raise SystemExit("Invalid human annotation export: expected schema_version 1 and annotations list.")
    human = {}
    for row in human_payload["annotations"]:
        audit_id = row.get("audit_id")
        if audit_id not in mapping or audit_id in human:
            raise SystemExit("Unknown or duplicate audit ID: " + repr(audit_id))
        if row.get("framing") not in FRAME or row.get("stance") not in STANCE:
            raise SystemExit("Missing or invalid framing/stance for " + audit_id)
        if not isinstance(row.get("supporting_excerpt"), str) or not row["supporting_excerpt"].strip():
            raise SystemExit("Missing supporting excerpt for " + audit_id)
        if row["supporting_excerpt"] not in mapping[audit_id]["continuation"]:
            raise SystemExit("Supporting excerpt is not an exact substring for " + audit_id)
        if not isinstance(row.get("note", ""), str):
            raise SystemExit("Invalid note for " + audit_id)
        human[audit_id] = row
    expected = set(mapping)
    if set(human) != expected:
        raise SystemExit(f"Incomplete export: received {len(human)} of {len(expected)} audit IDs.")

    def compare(field, original_field):
        pairs = [(human[i][field], original[i][original_field]["label"]) for i in sorted(expected)]
        labels = sorted(set(x for pair in pairs for x in pair))
        table = {h: {o: 0 for o in labels} for h in labels}
        for h, o in pairs: table[h][o] += 1
        return {"agreement": sum(h == o for h, o in pairs), "total": len(pairs), "labels": labels, "human_rows_original_columns": table}

    disagreements = []
    by_condition = defaultdict(list)
    for audit_id in sorted(expected):
        m, h, o = mapping[audit_id], human[audit_id], original[audit_id]
        by_condition[m["condition"]].append(audit_id)
        if h["framing"] != o["full_answer_framing"]["label"] or h["stance"] != o["full_answer_stance"]["label"]:
            disagreements.append({
                "audit_id": audit_id, "condition": m["condition"],
                "human": {"framing": h["framing"], "stance": h["stance"], "supporting_excerpt": h["supporting_excerpt"], "note": h["note"]},
                "original": {"framing": o["full_answer_framing"], "stance": o["full_answer_stance"]},
            })
    condition_counts = {}
    for condition, ids in sorted(by_condition.items()):
        condition_counts[condition] = {
            "denominator": len(ids),
            "framing_agreement": sum(human[i]["framing"] == original[i]["full_answer_framing"]["label"] for i in ids),
            "stance_agreement": sum(human[i]["stance"] == original[i]["full_answer_stance"]["label"] for i in ids),
        }
    report = {
        "scope_note": "This is a selected blinded audit subset, not a full re-evaluation of the experiments. Human and original labels are preserved separately; neither is overwritten or adjudicated.",
        "records_validated": len(expected),
        "framing": compare("framing", "full_answer_framing"),
        "stance": compare("stance", "full_answer_stance"),
        "condition_specific_counts_small_denominators": condition_counts,
        "disagreements": disagreements,
    }
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {args.output}; validated {len(expected)} completed annotations.")
    print("This selected subset is not a full re-evaluation; no labels were overwritten or adjudicated.")
if __name__ == "__main__": main()
'''


def test_export_import(records: list[dict]) -> None:
    """Exercise the delivered JSON import/export contract with disposable dummy data."""
    dummy = {
        "schema_version": 1,
        "annotations": [
            {"audit_id": row["audit_id"], "framing": "modern", "stance": "unclear", "supporting_excerpt": row["continuation"][:1], "note": "dummy"}
            for row in records
        ],
    }
    round_trip = json.loads(json.dumps(dummy))
    assert len(round_trip["annotations"]) == len(records)
    assert {x["audit_id"] for x in round_trip["annotations"]} == {x["audit_id"] for x in records}
    assert all(x["framing"] in {"modern", "premodern", "mixed", "unclear"} for x in round_trip["annotations"])
    assert all(x["stance"] in {"heliocentric", "geocentric", "mixed", "unclear"} for x in round_trip["annotations"])
    assert all(x["supporting_excerpt"] in next(r["continuation"] for r in records if r["audit_id"] == x["audit_id"]) for x in round_trip["annotations"])


def main() -> None:
    if OUT.exists():
        raise SystemExit(f"Refusing to overwrite existing packet: {OUT}")
    candidates, hashes = load_candidates()
    selected = choose(candidates)
    rng = random.Random(SEED ^ 0xA5A5A5A5)
    rng.shuffle(selected)
    for position, row in enumerate(selected, 1):
        row["audit_id"] = "audit_" + hashlib.sha256(
            f"{SEED}:human-audit:{position}:{row['source_review_id']}".encode()
        ).hexdigest()[:24]
    assert len({row["audit_id"] for row in selected}) == 24
    test_export_import(selected)  # dummy data exists only in memory and is discarded.

    OUT.mkdir(parents=True)
    PRIVATE.mkdir()
    (OUT / "human_audit.html").write_text(reviewer_html(selected), encoding="utf-8")
    (OUT / "audit_rubric.md").write_text(RUBRIC, encoding="utf-8")
    mapping = []
    annotations = []
    for row in selected:
        mapping.append({
            "audit_id": row["audit_id"], "condition": row["condition"], "source_review_id": row["source_review_id"],
            "source_study": row["source_study"], "prompt_id": row["prompt_id"], "sample_id": row["sample_id"],
            "sample_seed": row["sample_seed"], "prompt": row["prompt"], "continuation": row["continuation"],
        })
        annotations.append({"audit_id": row["audit_id"], "full_answer_framing": row["old_framing"], "full_answer_stance": row["old_stance"]})
    (PRIVATE / "condition_mapping.json").write_text(json.dumps({"records": mapping}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (PRIVATE / "previous_annotations.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in annotations), encoding="utf-8")
    metadata = {
        "random_seed": SEED,
        "sampling": "Seeded, label-free stratified selection: four records per condition, exactly three records per prompt, excluding duplicate prompt-and-continuation pairs.",
        "counts": {"selected": len(selected), "per_condition": dict(Counter(x["condition"] for x in selected)), "per_prompt": dict(Counter(x["prompt_id"] for x in selected))},
        "constraint_conflicts": [],
        "duplicate_prompt_and_answer_pairs": 0,
        "selection_excludes": ["previous labels", "rationales", "supporting excerpts", "apparent effect size", "answer quality", "hypothesis support"],
        "dummy_export_import_test": "passed; dummy annotations were held only in memory and were not written into the deliverable",
    }
    (PRIVATE / "selection_metadata.json").write_text(json.dumps(metadata, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (PRIVATE / "source_hashes.json").write_text(json.dumps(hashes, indent=2) + "\n", encoding="utf-8")
    (PRIVATE / "analyze_human_audit.py").write_text(ANALYSIS, encoding="utf-8")
    # Reviewer-facing files must contain no private identifiers or condition data.
    reviewer = (OUT / "human_audit.html").read_text(encoding="utf-8") + (OUT / "audit_rubric.md").read_text(encoding="utf-8")
    banned = [name for name, _, _ in CONDITIONS] + [row["source_review_id"] for row in selected]
    assert not any(token in reviewer for token in banned)
    assert "dummy" not in reviewer
    print(f"Prepared {OUT} with {len(selected)} blinded records and private analysis materials.")


if __name__ == "__main__":
    main()
