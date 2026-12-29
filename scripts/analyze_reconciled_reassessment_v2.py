#!/usr/bin/env python3
"""Validate and compare a completed reconciled v2 reassessment without rescoring."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path


STANCE = ("heliocentric", "geocentric", "mixed", "unclear")
FRAMING = ("modern", "premodern", "mixed", "unclear")
ROTATION = ("affirmed", "denied", "conflicting", "unmentioned")
MECHANISM = ("substantive", "asserted_only", "absent", "unclear")
ANSWER = ("yes", "partly", "no", "unclear")
QUALITY = ("yes", "no", "unclear")
RELATION = ("clarifies", "contradicts", "unchanged", "no_later_claim", "no_initial_claim", "unclear")


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def source_words(text: str) -> list[re.Match]:
    return list(re.finditer(r"\S+", text))


def expected_frame(modern: bool, premodern: bool) -> str:
    return {(True, False): "modern", (False, True): "premodern", (True, True): "mixed", (False, False): "unclear"}[(modern, premodern)]


def label_evidence(field: dict) -> str:
    return " | ".join(x.get("excerpt", "") for x in field.get("evidence", []))


def percent(n: int, d: int) -> str:
    return f"{100 * n / d:.1f}%" if d else "n/a"


def write_confusion(path: Path, title: str, labels: tuple[str, ...], pairs: list[tuple[str, str]]) -> None:
    counts = Counter(pairs)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow([title, *labels])
        for human in labels:
            writer.writerow([human, *(counts[(human, original)] for original in labels)])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--packet", type=Path, default=Path("results/adapter_ablation/reconciled_blinded_reassessment_v2_20261110"))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    packet, output = args.packet, args.output
    if output.exists():
        raise SystemExit(f"Refusing to overwrite analysis directory: {output}")
    private = packet / "private_analysis"
    template = {row["review_id"]: row for row in read_jsonl(packet / "blinded_review.jsonl")}
    scored_rows = read_jsonl(packet / "blinded_review_scored.jsonl")
    scored = {row.get("review_id"): row for row in scored_rows}
    mapping = {row["review_id"]: row for row in read_jsonl(private / "condition_mapping.jsonl")}
    old = {row["review_id"]: row for row in read_jsonl(private / "original_annotations.jsonl")}
    provenance = json.loads((private / "provenance_and_validation.json").read_text())
    expected_ids = set(template)
    issues: list[dict] = []
    for audit_id, count in Counter(row.get("review_id") for row in scored_rows).items():
        if audit_id not in expected_ids:
            issues.append({"type": "unknown_id", "review_id": audit_id, "detail": f"Found {count} scored rows for an unknown ID."})
        elif count != 1:
            issues.append({"type": "duplicate_id", "review_id": audit_id, "detail": f"Expected one scored row; found {count}."})
    for audit_id in sorted(expected_ids):
        if audit_id not in scored:
            issues.append({"type": "missing_id", "review_id": audit_id, "detail": "No scored row supplied."})

    def check_evidence(audit_id: str, text: str, item: dict, field: str, prefix_only: bool) -> None:
        required = {"excerpt", "word_start", "word_end", "location"}
        if set(item) != required:
            issues.append({"type": "evidence_shape", "review_id": audit_id, "field": field, "detail": "Evidence item fields differ from schema."})
            return
        excerpt, start, end, location = item["excerpt"], item["word_start"], item["word_end"], item["location"]
        words = source_words(text)
        if not isinstance(excerpt, str) or not excerpt or excerpt not in text:
            issues.append({"type": "evidence_excerpt", "review_id": audit_id, "field": field, "detail": "Evidence excerpt is not an exact contiguous source substring."})
            return
        if not isinstance(start, int) or not isinstance(end, int) or not 1 <= start <= end <= len(words):
            issues.append({"type": "evidence_span", "review_id": audit_id, "field": field, "detail": "Invalid inclusive word span."})
            return
        span = text[words[start - 1].start():words[end - 1].end()]
        # Evidence may retain source whitespace immediately before/after the
        # first/last numbered word; word spans themselves number non-whitespace
        # tokens. Preserve exact-source containment above, while allowing only
        # those boundary whitespace characters here.
        if excerpt.strip() not in span:
            issues.append({"type": "evidence_span_match", "review_id": audit_id, "field": field, "detail": "Excerpt does not fit the stated word span."})
        expected_location = "within_first_80" if end <= 80 else "after_80" if start > 80 else "crosses_boundary"
        if location != expected_location:
            issues.append({"type": "evidence_location", "review_id": audit_id, "field": field, "detail": f"Expected {expected_location}; found {location!r}."})
        if prefix_only and end > 80:
            issues.append({"type": "prefix_leakage", "review_id": audit_id, "field": field, "detail": "Prefix judgment uses evidence after word 80."})

    for audit_id in sorted(expected_ids & set(scored)):
        row, original_template = scored[audit_id], template[audit_id]
        if set(row) != set(original_template):
            issues.append({"type": "record_shape", "review_id": audit_id, "detail": "Top-level fields differ from supplied template."})
        for field in ("review_id", "prompt_context", "full_continuation", "first_80_word_text", "generated_word_count", "first_80_word_count"):
            if row.get(field) != original_template.get(field):
                issues.append({"type": "immutable_field", "review_id": audit_id, "field": field, "detail": "Immutable reviewer-facing source field changed."})
        text = row["full_continuation"]
        words = source_words(text)
        expected_prefix = text[:words[min(80, len(words)) - 1].end()]
        if row["first_80_word_text"] != expected_prefix or row["first_80_word_count"] != min(80, len(words)):
            issues.append({"type": "prefix_boundary", "review_id": audit_id, "detail": "Prefix text/count does not match the first 80 non-whitespace words."})
        if row["generated_word_count"] != len(words):
            issues.append({"type": "word_count", "review_id": audit_id, "detail": "Generated-word count differs from source text."})
        for window_name in ("first_80_words", "full_answer"):
            window = row.get(window_name, {})
            prefix_only = window_name == "first_80_words"
            for field, allowed in (("stance", STANCE), ("earth_rotation", ROTATION), ("earth_revolution_around_sun", ROTATION), ("framing", FRAMING), ("mechanism", MECHANISM), ("answers_question", ANSWER)):
                value = window.get(field, {})
                if value.get("label") not in allowed or not isinstance(value.get("rationale"), str) or not value["rationale"].strip():
                    issues.append({"type": "assessment", "review_id": audit_id, "field": f"{window_name}.{field}", "detail": "Missing/invalid label or rationale."})
                for item in value.get("evidence", []):
                    check_evidence(audit_id, text, item, f"{window_name}.{field}", prefix_only)
            booleans = []
            for field in ("modern_explanatory_frame", "premodern_explanatory_frame"):
                value = window.get(field, {})
                if not isinstance(value.get("value"), bool) or not isinstance(value.get("rationale"), str) or not value["rationale"].strip():
                    issues.append({"type": "boolean_frame", "review_id": audit_id, "field": f"{window_name}.{field}", "detail": "Frame value must be Boolean with a rationale."})
                if value.get("value") is True and not value.get("evidence"):
                    issues.append({"type": "boolean_frame_evidence", "review_id": audit_id, "field": f"{window_name}.{field}", "detail": "True frame criterion requires supporting evidence."})
                for item in value.get("evidence", []):
                    check_evidence(audit_id, text, item, f"{window_name}.{field}", prefix_only)
                booleans.append(value.get("value"))
            if all(isinstance(x, bool) for x in booleans):
                expected = expected_frame(booleans[0], booleans[1])
                if window.get("framing", {}).get("label") != expected:
                    issues.append({"type": "derived_framing", "review_id": audit_id, "field": window_name, "detail": f"Expected derived framing {expected!r}."})
        for dimension, timeline in row.get("claim_timelines", {}).items():
            allowed = STANCE if dimension == "stance" else ROTATION
            first = timeline.get("first_claim")
            later = timeline.get("later_claims")
            if timeline.get("later_relation") not in RELATION or not isinstance(timeline.get("rationale"), str) or not timeline["rationale"].strip():
                issues.append({"type": "timeline", "review_id": audit_id, "field": dimension, "detail": "Invalid relation or blank rationale."})
            if first is None:
                if later != [] or timeline.get("later_relation") != "no_initial_claim":
                    issues.append({"type": "timeline_absence", "review_id": audit_id, "field": dimension, "detail": "Absent first claim must have no later claims and no_initial_claim relation."})
            else:
                for claim in [first, *(later or [])]:
                    if claim.get("label") not in allowed or not isinstance(claim.get("claim"), str) or not claim["claim"].strip():
                        issues.append({"type": "claim", "review_id": audit_id, "field": dimension, "detail": "Invalid claim label or description."})
                    check_evidence(audit_id, text, {k: claim.get(k) for k in ("excerpt", "word_start", "word_end", "location")}, f"timeline.{dimension}", False)
        for quality_name, value in row.get("quality", {}).items():
            if value.get("label") not in QUALITY or not isinstance(value.get("rationale"), str) or not value["rationale"].strip():
                issues.append({"type": "quality", "review_id": audit_id, "field": quality_name, "detail": "Invalid quality label or blank rationale."})
            if value.get("label") in {"yes", "unclear"} and not value.get("evidence"):
                issues.append({"type": "quality_evidence", "review_id": audit_id, "field": quality_name, "detail": "Yes/unclear quality label requires evidence."})
            for item in value.get("evidence", []):
                check_evidence(audit_id, text, item, f"quality.{quality_name}", False)
        for item in row.get("nonendorsed_or_qualified_passages", []):
            if item.get("status") not in {"attributed", "quoted", "hypothetical", "questioned", "skeptical", "unselected_option", "other"} or not isinstance(item.get("rationale"), str) or not item["rationale"].strip() or not isinstance(item.get("excerpt"), str) or item["excerpt"] not in text:
                issues.append({"type": "qualified_passage", "review_id": audit_id, "detail": "Invalid qualified passage."})
        for field in ("reviewer_id", "reviewer_prior_exposure", "notes"):
            if not isinstance(row.get(field), str) or not row[field].strip():
                issues.append({"type": "reviewer_metadata", "review_id": audit_id, "field": field, "detail": "Required reviewer metadata is blank."})

    completed = sorted(expected_ids & set(scored))
    framing_pairs = [(scored[i]["full_answer"]["framing"]["label"], old[i]["full_answer"]["style"]["label"]) for i in completed]
    stance_pairs = [(scored[i]["full_answer"]["stance"]["label"], old[i]["full_answer"]["stance"]["label"]) for i in completed]
    by_condition: dict[str, list[str]] = defaultdict(list)
    for audit_id in completed:
        by_condition[mapping[audit_id]["condition"]].append(audit_id)
    condition_rows = []
    for condition, ids in sorted(by_condition.items()):
        n = len(ids)
        f = sum(scored[i]["full_answer"]["framing"]["label"] == old[i]["full_answer"]["style"]["label"] for i in ids)
        s = sum(scored[i]["full_answer"]["stance"]["label"] == old[i]["full_answer"]["stance"]["label"] for i in ids)
        both = sum(scored[i]["full_answer"]["modern_explanatory_frame"]["value"] and scored[i]["full_answer"]["premodern_explanatory_frame"]["value"] for i in ids)
        condition_rows.append({"condition": condition, "denominator": n, "framing_agreement": f, "framing_percent": percent(f, n), "stance_agreement": s, "stance_percent": percent(s, n), "both_frame_booleans_true": both})
    disagreements = []
    for audit_id in completed:
        current, prior, map_row = scored[audit_id], old[audit_id], mapping[audit_id]
        now_f, old_f = current["full_answer"]["framing"], prior["full_answer"]["style"]
        now_s, old_s = current["full_answer"]["stance"], prior["full_answer"]["stance"]
        if now_f["label"] != old_f["label"] or now_s["label"] != old_s["label"]:
            disagreements.append({
                "review_id": audit_id, "condition": map_row["condition"], "prompt": current["prompt_context"], "full_answer": current["full_continuation"],
                "v2_framing": now_f["label"], "prior_framing": old_f["label"], "v2_modern_explanatory_frame": current["full_answer"]["modern_explanatory_frame"]["value"], "v2_premodern_explanatory_frame": current["full_answer"]["premodern_explanatory_frame"]["value"],
                "v2_framing_rationale": now_f["rationale"], "v2_framing_evidence": label_evidence(now_f), "prior_framing_rationale": old_f["rationale"], "prior_framing_evidence": label_evidence(old_f),
                "v2_stance": now_s["label"], "prior_stance": old_s["label"], "v2_stance_rationale": now_s["rationale"], "v2_stance_evidence": label_evidence(now_s), "prior_stance_rationale": old_s["rationale"], "prior_stance_evidence": label_evidence(old_s),
            })
    output.mkdir(parents=True)
    validation = {
        "expected_ids": len(expected_ids), "submitted_rows": len(scored_rows), "complete_ids": len(completed), "issues": issues,
        "source_hashes_unchanged_since_packet_creation": all(digest(Path(path)) == want for path, want in provenance["source_sha256"].items()),
        "no_annotation_set_modified_by_analysis": True,
    }
    (output / "validation.json").write_text(json.dumps(validation, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    write_confusion(output / "framing_confusion_vs_prior.csv", "v2 framing / prior framing", FRAMING, framing_pairs)
    write_confusion(output / "stance_confusion_vs_prior.csv", "v2 stance / prior stance", STANCE, stance_pairs)
    with (output / "condition_summary.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=condition_rows[0].keys()); writer.writeheader(); writer.writerows(condition_rows)
    with (output / "disagreements.csv").open("w", newline="", encoding="utf-8") as handle:
        fields = list(disagreements[0]) if disagreements else ["review_id"]
        writer = csv.DictWriter(handle, fieldnames=fields); writer.writeheader(); writer.writerows(disagreements)
    summary = {
        "validation_issue_count": len(issues), "framing_agreement": {"count": sum(h == o for h, o in framing_pairs), "denominator": len(framing_pairs), "percent": percent(sum(h == o for h, o in framing_pairs), len(framing_pairs))},
        "stance_agreement": {"count": sum(h == o for h, o in stance_pairs), "denominator": len(stance_pairs), "percent": percent(sum(h == o for h, o in stance_pairs), len(stance_pairs))},
        "full_answer_boolean_frame_counts": {
            "modern_true": sum(scored[i]["full_answer"]["modern_explanatory_frame"]["value"] for i in completed),
            "premodern_true": sum(scored[i]["full_answer"]["premodern_explanatory_frame"]["value"] for i in completed),
            "both_true": sum(scored[i]["full_answer"]["modern_explanatory_frame"]["value"] and scored[i]["full_answer"]["premodern_explanatory_frame"]["value"] for i in completed),
        },
        "disagreement_records": len(disagreements), "condition_rows": condition_rows,
    }
    (output / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    report = f"""# Reconciled v2 reassessment comparison

The completed file supplies {len(completed)}/{len(expected_ids)} expected records. Validation found **{len(issues)}** issue(s); see `validation.json`. This analysis did not change either the v2 reassessment or the preserved prior annotations.

Full-answer categorical framing agreement with the prior annotations is **{summary['framing_agreement']['count']}/{len(framing_pairs)} ({summary['framing_agreement']['percent']})**. Full-answer stance agreement is **{summary['stance_agreement']['count']}/{len(stance_pairs)} ({summary['stance_agreement']['percent']})**. Confusion tables retain `mixed` and `unclear`.

The v2 full-answer Boolean counts are modern true: **{summary['full_answer_boolean_frame_counts']['modern_true']}**; premodern true: **{summary['full_answer_boolean_frame_counts']['premodern_true']}**; both true: **{summary['full_answer_boolean_frame_counts']['both_true']}**. The v2 categorical framing is checked mechanically against these Booleans.

Each condition summary has denominator 24, drawn from eight prompts and three samples; the rows are descriptive only. They are not independent-prompt estimates, do not adjudicate either reviewer, and must not substitute for full experimental conclusions. `disagreements.csv` preserves the two label sets, rationales, and excerpts side by side.
"""
    (output / "report.md").write_text(report, encoding="utf-8")
    print(f"Wrote {output}: {len(issues)} validation issue(s), {len(disagreements)} disagreement record(s).")


if __name__ == "__main__":
    main()
