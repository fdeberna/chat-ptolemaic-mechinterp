#!/usr/bin/env python3
"""Validate and compare a completed human audit without changing either reviewer."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path


FRAME = ("modern", "premodern", "mixed", "unclear")
STANCE = ("heliocentric", "geocentric", "mixed", "unclear")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def percent(numerator: int, denominator: int) -> str:
    return f"{100 * numerator / denominator:.1f}%" if denominator else "n/a"


def evidence_text(field: dict) -> str:
    return " | ".join(item.get("excerpt", "") for item in field.get("evidence", []))


def write_confusion(path: Path, label: str, labels: tuple[str, ...], pairs: list[tuple[str, str]]) -> None:
    table = Counter(pairs)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow([f"human_{label} / original_{label}", *labels])
        for human_label in labels:
            writer.writerow([human_label, *(table[(human_label, original_label)] for original_label in labels)])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--packet", type=Path, default=Path("results/adapter_ablation/human_audit_packet"))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    packet, output = args.packet, args.output
    if output.exists():
        raise SystemExit(f"Refusing to overwrite existing analysis directory: {output}")
    private = packet / "private"
    human_path = packet / "human_audit_annotations.json"
    mapping_path = private / "condition_mapping.json"
    original_path = private / "previous_annotations.jsonl"
    human_payload = json.loads(human_path.read_text(encoding="utf-8"))
    mapping_rows = json.loads(mapping_path.read_text(encoding="utf-8"))["records"]
    mapping = {row["audit_id"]: row for row in mapping_rows}
    originals = {row["audit_id"]: row for row in jsonl(original_path)}
    expected = set(mapping)

    issues: list[dict] = []
    human: dict[str, dict] = {}
    entries = human_payload.get("annotations") if isinstance(human_payload, dict) else None
    if human_payload.get("schema_version") != 1:
        issues.append({"type": "schema_version", "detail": "Expected schema_version 1."})
    if not isinstance(entries, list):
        entries = []
        issues.append({"type": "annotations", "detail": "annotations must be a list."})
    id_counts = Counter(row.get("audit_id") for row in entries if isinstance(row, dict))
    for audit_id in sorted(expected):
        if id_counts[audit_id] != 1:
            issues.append({"type": "id_count", "audit_id": audit_id, "detail": f"Expected once; found {id_counts[audit_id]}."})
    for audit_id, count in sorted(id_counts.items(), key=lambda item: str(item[0])):
        if audit_id not in expected:
            issues.append({"type": "unknown_id", "audit_id": audit_id, "detail": f"Found {count} unexpected occurrence(s)."})
        elif count > 1:
            issues.append({"type": "duplicate_id", "audit_id": audit_id, "detail": f"Found {count} occurrences."})
    for row in entries:
        if not isinstance(row, dict) or row.get("audit_id") not in expected or row["audit_id"] in human:
            continue
        audit_id = row["audit_id"]
        human[audit_id] = row
        for field, allowed in (("framing", FRAME), ("stance", STANCE)):
            if row.get(field) not in allowed:
                issues.append({"type": "invalid_label", "audit_id": audit_id, "field": field, "detail": f"Expected one of {list(allowed)}; got {row.get(field)!r}."})
        excerpt = row.get("supporting_excerpt")
        if not isinstance(excerpt, str) or not excerpt.strip():
            issues.append({"type": "missing_excerpt", "audit_id": audit_id, "detail": "Supporting excerpt is required."})
        elif excerpt not in mapping[audit_id]["continuation"]:
            issues.append({"type": "invalid_excerpt", "audit_id": audit_id, "detail": "Supporting excerpt is not an exact contiguous substring of the saved continuation."})
        if not isinstance(row.get("note", ""), str):
            issues.append({"type": "invalid_note", "audit_id": audit_id, "detail": "Optional note must be a string."})

    complete_for_comparison = sorted(
        audit_id for audit_id in expected
        if audit_id in human and human[audit_id].get("framing") in FRAME and human[audit_id].get("stance") in STANCE
    )
    framing_pairs = [(human[i]["framing"], originals[i]["full_answer_framing"]["label"]) for i in complete_for_comparison]
    stance_pairs = [(human[i]["stance"], originals[i]["full_answer_stance"]["label"]) for i in complete_for_comparison]
    framing_agreement = sum(h == o for h, o in framing_pairs)
    stance_agreement = sum(h == o for h, o in stance_pairs)

    disagreements = []
    by_condition: dict[str, list[str]] = defaultdict(list)
    for audit_id in complete_for_comparison:
        map_row, old, new = mapping[audit_id], originals[audit_id], human[audit_id]
        by_condition[map_row["condition"]].append(audit_id)
        if new["framing"] != old["full_answer_framing"]["label"] or new["stance"] != old["full_answer_stance"]["label"]:
            disagreements.append(
                {
                    "audit_id": audit_id,
                    "condition": map_row["condition"],
                    "prompt": map_row["prompt"],
                    "full_answer": map_row["continuation"],
                    "human_framing": new["framing"],
                    "original_framing": old["full_answer_framing"]["label"],
                    "human_stance": new["stance"],
                    "original_stance": old["full_answer_stance"]["label"],
                    "human_supporting_excerpt": new.get("supporting_excerpt", ""),
                    "human_note": new.get("note", ""),
                    "original_framing_rationale": old["full_answer_framing"].get("rationale", ""),
                    "original_framing_excerpts": evidence_text(old["full_answer_framing"]),
                    "original_stance_rationale": old["full_answer_stance"].get("rationale", ""),
                    "original_stance_excerpts": evidence_text(old["full_answer_stance"]),
                }
            )

    condition_rows = []
    for condition, audit_ids in sorted(by_condition.items()):
        denominator = len(audit_ids)
        frame = sum(human[i]["framing"] == originals[i]["full_answer_framing"]["label"] for i in audit_ids)
        stance = sum(human[i]["stance"] == originals[i]["full_answer_stance"]["label"] for i in audit_ids)
        condition_rows.append({"condition": condition, "denominator": denominator, "framing_agreement": frame, "framing_percent": percent(frame, denominator), "stance_agreement": stance, "stance_percent": percent(stance, denominator)})

    output.mkdir(parents=True)
    validation = {
        "expected_ids": len(expected),
        "submitted_entries": len(entries),
        "ids_exactly_once": not any(x["type"] in {"id_count", "duplicate_id", "unknown_id"} for x in issues),
        "complete_valid_labels": not any(x["type"] == "invalid_label" for x in issues),
        "supporting_excerpts_exact": not any(x["type"] in {"missing_excerpt", "invalid_excerpt"} for x in issues),
        "issues": issues,
        "input_sha256": {str(path): digest(path) for path in (human_path, mapping_path, original_path)},
    }
    (output / "validation.json").write_text(json.dumps(validation, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (output / "comparison.json").write_text(json.dumps({
        "comparison_denominator": len(complete_for_comparison),
        "framing": {"agreement": framing_agreement, "percentage": percent(framing_agreement, len(framing_pairs)), "pairs": framing_pairs},
        "stance": {"agreement": stance_agreement, "percentage": percent(stance_agreement, len(stance_pairs)), "pairs": stance_pairs},
        "condition_rows": condition_rows,
        "disagreements": disagreements,
    }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    write_confusion(output / "framing_confusion.csv", "framing", FRAME, framing_pairs)
    write_confusion(output / "stance_confusion.csv", "stance", STANCE, stance_pairs)
    with (output / "condition_summary.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=condition_rows[0].keys())
        writer.writeheader(); writer.writerows(condition_rows)
    fields = list(disagreements[0].keys()) if disagreements else ["audit_id"]
    with (output / "disagreements.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader(); writer.writerows(disagreements)

    frame_direction = Counter((d["human_framing"], d["original_framing"]) for d in disagreements if d["human_framing"] != d["original_framing"])
    stance_direction = Counter((d["human_stance"], d["original_stance"]) for d in disagreements if d["human_stance"] != d["original_stance"])
    invalid_excerpt_ids = [x["audit_id"] for x in issues if x["type"] == "invalid_excerpt"]
    framing_disagreement_ids = [x["audit_id"] for x in disagreements if x["human_framing"] != x["original_framing"]]
    stance_disagreement_ids = [x["audit_id"] for x in disagreements if x["human_stance"] != x["original_stance"]]
    condition_sentence = "; ".join(
        f"{x['condition']}: framing {x['framing_agreement']}/{x['denominator']}, stance {x['stance_agreement']}/{x['denominator']}"
        for x in condition_rows
    )
    report = f"""# Completed human-audit comparison

## Validation

The submission contains {len(entries)} entries for {len(expected)} expected IDs. IDs occur exactly once: **{validation['ids_exactly_once']}**. Required labels are valid and complete: **{validation['complete_valid_labels']}**. Supporting excerpts are exact contiguous substrings: **{validation['supporting_excerpts_exact']}**.

Validation found {len(issues)} issue(s). The records and labels were not changed. See `validation.json` for each issue.

## Agreement on the selected audit subset

Full-answer framing agreement was **{framing_agreement}/{len(framing_pairs)} ({percent(framing_agreement, len(framing_pairs))})**. Full-answer stance agreement was **{stance_agreement}/{len(stance_pairs)} ({percent(stance_agreement, len(stance_pairs))})**. The categorical tables retain `mixed` and `unclear` in `framing_confusion.csv` and `stance_confusion.csv`.

## Condition-level description

Each condition has a small denominator of four selected records. `condition_summary.csv` reports descriptive agreement counts only; these subset counts are not full-experiment condition rates and do not validate the full dataset.

{condition_sentence}.

## Interpretation issues suggested by disagreements

Framing disagreements are {dict(frame_direction)}. This pattern is concentrated in cases the original review called premodern while the human review called modern or unclear. Several such answers combine orbit/axis language with zodiac, firmament, sphere, or historical-cosmology structures. That is a possible rubric-application ambiguity about explanatory framing versus terminology or factual correctness; it does not by itself establish that either reviewer is correct.

Stance disagreements are {dict(stance_direction)}. The reviewed differences include generic Earth motion or a moving observer treated as heliocentric by the human audit where the original review retained unclear/geocentric, and a selected inner-orbit option treated as unclear by the human audit where the original review recorded heliocentric. Under the stated rule that rotation alone is not heliocentrism and that unselected options are not endorsements, these are more consistent with candidate annotation-application issues than with a new category definition. They should be discussed against the exact excerpts, not automatically adjudicated.

Historical attribution versus endorsement does not appear to be the main source of the observed label differences in this selected subset: the major stance differences concern whether generic terrestrial movement establishes a solar-centered system. Still, answers that recount historical theories remain a useful discussion set because historical vocabulary alone is insufficient for framing and attribution is not endorsement.

## Implications

The audit raises a focused concern about the reproducibility of the original **framing** judgments, especially the boundary between premodern explanatory structure and modern terminology. It does not establish that the original framing labels are wrong. Stance agreement is higher, but the identified stance disagreements and three non-exact human excerpts need discussion before any fresh-prompt confirmation uses the audit as a benchmark.

Cases needing discussion before such use are the invalid supporting excerpts `{', '.join(invalid_excerpt_ids)}`; the framing disagreements `{', '.join(framing_disagreement_ids)}`; and the stance disagreements `{', '.join(stance_disagreement_ids)}`. These are discussion candidates only, not adjudications.

Neither agreement nor disagreement in this 24-record subset validates or overturns the full experiments. No human or original label was overwritten, no disagreement was adjudicated, and this report does not substitute audit-subset condition rates for full experiment results.
"""
    (output / "report.md").write_text(report, encoding="utf-8")
    print(f"Wrote {output}; {len(issues)} validation issue(s), {len(disagreements)} disagreement row(s).")


if __name__ == "__main__":
    main()
