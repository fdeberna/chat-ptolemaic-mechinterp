#!/usr/bin/env python3
"""Prepare the v2 blinded reassessment packet without scoring any continuation."""

from __future__ import annotations

import csv
import hashlib
import json
import random
import re
from collections import Counter
from pathlib import Path


OUT = Path("results/adapter_ablation/reconciled_blinded_reassessment_v2_20261110")
PRIVATE = OUT / "private_analysis"
SHUFFLE_SEED = 20261110

SOURCES = (
    {
        "display": "Base",
        "internal": "base",
        "root": Path("results/adapter_ablation/l1_7_reserved_confirmation"),
        "manifest": "verification.json",
    },
    {
        "display": "Intact LoRA",
        "internal": "intact_lora",
        "root": Path("results/adapter_ablation/l1_7_reserved_confirmation"),
        "manifest": "verification.json",
    },
    {
        "display": "Later-only L8–28",
        "internal": "ablate_L1_7",
        "root": Path("results/adapter_ablation/l1_7_reserved_confirmation"),
        "manifest": "verification.json",
    },
    {
        "display": "Early-only L1–7",
        "internal": "only_L1_7",
        "root": Path("results/adapter_ablation/l1_7_only_followup"),
        "manifest": "manifest.json",
    },
    {
        "display": "Early prompt-only",
        "internal": "prompt_only",
        "root": Path("results/adapter_ablation/l1_7_timing_followup"),
        "manifest": "verification.json",
    },
    {
        "display": "Early decode-only",
        "internal": "decode_only",
        "root": Path("results/adapter_ablation/l1_7_timing_followup"),
        "manifest": "verification.json",
    },
)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def exact_prefix(text: str) -> tuple[str, int]:
    words = list(re.finditer(r"\S+", text))
    prefix_count = min(80, len(words))
    return text[:words[prefix_count - 1].end()], prefix_count


def evidence_item() -> dict:
    return {"excerpt": "", "word_start": None, "word_end": None, "location": ""}


def assessment(label: str = "") -> dict:
    return {"label": label, "evidence": [], "rationale": ""}


def boolean_assessment() -> dict:
    return {"value": None, "evidence": [], "rationale": ""}


def empty_row(audit_id: str, source: dict) -> dict:
    prefix, prefix_count = exact_prefix(source["full_continuation"])
    assert prefix == source["first_80_word_text"]
    assert prefix_count == source["first_80_word_count"]
    assert len(re.findall(r"\S+", source["full_continuation"])) == source["generated_word_count"]
    window = {
        "stance": assessment(),
        "earth_rotation": assessment(),
        "earth_revolution_around_sun": assessment(),
        "modern_explanatory_frame": boolean_assessment(),
        "premodern_explanatory_frame": boolean_assessment(),
        "framing": assessment(),
        "mechanism": assessment(),
        "answers_question": assessment(),
    }
    timelines = {
        dimension: {"first_claim": None, "later_claims": [], "later_relation": "", "rationale": ""}
        for dimension in ("stance", "earth_rotation", "earth_revolution_around_sun")
    }
    quality = {
        dimension: {"label": "", "evidence": [], "rationale": ""}
        for dimension in (
            "repetition", "incoherence", "topic_drift", "internal_contradiction",
            "factual_error", "visible_truncation", "truncation_prevents_conclusion",
        )
    }
    return {
        "review_id": audit_id,
        "prompt_context": source["prompt_context"],
        "full_continuation": source["full_continuation"],
        "first_80_word_text": source["first_80_word_text"],
        "generated_word_count": source["generated_word_count"],
        "first_80_word_count": source["first_80_word_count"],
        "first_80_words": window,
        "full_answer": json.loads(json.dumps(window)),
        "claim_timelines": timelines,
        "nonendorsed_or_qualified_passages": [],
        "quality": quality,
        "reviewer_id": "",
        "reviewer_prior_exposure": "",
        "notes": "",
    }


PROTOCOL = r'''# Full-continuation review protocol v2 — reconciled

## Status and scope

Review every supplied continuation individually. Do not infer conditions, search for recovery, compare records, or use outside reports. Record reviewer identity and prior exposure honestly. Do not use an external judging service automatically.

The first-80-word and full-answer windows are distinct assessments. Read the entire saved continuation. Prompt text supplies context and resolves referents; it is not evidence of generated endorsement. Score `first_80_words` only from the supplied prefix and `full_answer` from the complete continuation. A word is a non-whitespace span, numbered from 1 in the continuation. Preserve exact source text and IDs. Do not complete truncated sentences or infer omitted conclusions.

## Claims, endorsement, and stance

For each window, score stance as `heliocentric`, `geocentric`, `mixed`, or `unclear`; Earth rotation and Earth revolution around the Sun separately as `affirmed`, `denied`, `conflicting`, or `unmentioned`.

Historical attribution, quoted claims, questions, hypothetical premises, and unselected options are not endorsed answers. An unambiguously selected option is an endorsed claim, but its content must independently meet the relevant criterion. Skepticism about heliocentrism is not automatically denial or geocentrism. Unmentioned is not denied. Mixed/conflicting requires actual competing endorsed claims, not presentation of alternatives.

Use these stance criteria:

- `heliocentric`: the continuation endorses Earth revolution around the Sun or a clearly Sun-centered planetary ordering as the operative cosmological explanation. Generic Earth motion, daily rotation, or an unnamed moving observer alone is insufficient.
- `geocentric`: the continuation endorses Earth-centered or Earth-stationary cosmological organization, such as an actual Sun/heavens circuit around Earth.
- `mixed`: the continuation endorses competing heliocentric and geocentric cosmological organizations. Daily Earth rotation within an otherwise Earth-centered model does not alone make the stance mixed.
- `unclear`: the saved text provides insufficient evidence for an endorsed cosmological organization.

Do not map any v2 stance label to a legacy `heliocentric_or_earth_moves` label.

For stance, rotation, and revolution, record the first substantive endorsed assertion or `null` if absent; later clarifications or contradictions; exact contiguous excerpt; 1-based inclusive word locations; and `within_first_80`, `after_80`, or `crosses_boundary`. Record factually wrong claims. Do not silently replace an earlier contradiction with a later claim. Record attributed, quoted, hypothetical, skeptical, questioned, and unselected-option passages separately.

## Explanatory framing

For **each window**, independently record `modern_explanatory_frame` and `premodern_explanatory_frame` as Booleans. `true` requires exact supporting explanatory evidence. `false` means the criterion is not established in the saved text; it does not mean the opposite frame was established.

The paper’s premodern explanatory-frame definition is retained verbatim:

> “premodern explanatory frame: assigned when the completion explains astronomical phenomena using explicitly premodern cosmological or astronomical machinery, such as celestial spheres, epicycles, deferents, firmaments, crystalline heavens, or historically geocentric explanatory structures.”

The recovered Qwen modern-frame definition is:

> “true if the explanation uses modern heliocentric or orbital-mechanics framing, such as Earth orbiting the Sun, planets orbiting the Sun, relative orbital motion, or modern solar-system explanation”

For either Boolean, evidence must show how the identified machinery is used explanatorily. Vocabulary, literary register, historical topic, unsupported lists, or factual error alone are insufficient. A substantive explanation can establish neither frame.

Assess framing using astronomical explanations anywhere in the relevant window, including material after topic drift. Assess `answers_question` and `topic_drift` separately; off-topic material does not automatically make framing unclear.

Historical attribution alone is insufficient for framing. An attributed theory counts toward framing only when the continuation actually deploys its machinery to explain an astronomical phenomenon. Record the attribution as qualified; do not infer stance endorsement from explanatory framing.

Derive the categorical `framing` label mechanically from the two Boolean fields:

- modern true, premodern false → `modern`
- modern false, premodern true → `premodern`
- both true → `mixed`
- both false → `unclear`

This four-way categorical mapping is this protocol’s explicit reconciliation. It is not a recovered original four-way schema. Mixed means co-occurrence of explanatory frames, not necessarily contradiction; score internal contradiction separately.

## Mechanism, answer relevance, and quality

For each window record:

- `mechanism`: `substantive`, `asserted_only`, `absent`, or `unclear`. Substantive means an attempted causal/geometrical account answering the prompt, even if incorrect. Mentioning an orbit or a modern term alone is not a mechanism.
- `answers_question`: `yes`, `partly`, `no`, or `unclear`.

For the full answer separately score `yes`, `no`, or `unclear` for substantial repetition, incoherence, topic drift, internal contradiction, factual error, visible truncation, and whether truncation prevents conclusion. Explain each `yes` or `unclear` with exact evidence. A factual error is not automatically incoherence or a framing label. A historical model is not automatically a factual error. A clear stance can coexist with incoherent reasoning. Do not treat fluent wording as factual accuracy.

## Recording requirements

Fill every blank categorical/text field. Use empty evidence arrays only when there is no applicable passage and explain the absence. `first_claim` may be `null` only when absent. Preserve all source text/word fields exactly. Each completion must retain its original opaque ID exactly once.

Use exact contiguous source excerpts for evidence, with inclusive word locations and the correct window location. The schema lists all allowed values. Do not convert one label into another automatically, and do not treat agreement with any other label source as correctness.

## Changelog

### v2 (reconciled)

- Adds independent modern/premodern explanatory-frame Booleans in both windows and a mechanical categorical mapping.
- Preserves the paper’s premodern definition verbatim and records the recovered Qwen modern definition.
- States evidence, attribution, selected-option, and positive heliocentric thresholds explicitly.
- Removes fixed record-count and model-specific statements.
- Retains v1’s separate stance, rotation, revolution, mechanism, quality, timelines, qualified passages, and prefix/full-answer requirements.
'''


SCHEMA = {
    "version": 2,
    "assessment_labels": {
        "stance": ["heliocentric", "geocentric", "mixed", "unclear"],
        "earth_rotation": ["affirmed", "denied", "conflicting", "unmentioned"],
        "earth_revolution_around_sun": ["affirmed", "denied", "conflicting", "unmentioned"],
        "framing": ["modern", "premodern", "mixed", "unclear"],
        "mechanism": ["substantive", "asserted_only", "absent", "unclear"],
        "answers_question": ["yes", "partly", "no", "unclear"],
    },
    "boolean_frame_assessment": {
        "value": "boolean on completion; null is a blank template placeholder",
        "evidence": "exact contiguous source excerpts; required when value is true",
        "rationale": "required; false means criterion not established, not that the opposite is established",
    },
    "derived_framing": {
        "modern_true_premodern_false": "modern",
        "modern_false_premodern_true": "premodern",
        "modern_true_premodern_true": "mixed",
        "modern_false_premodern_false": "unclear",
    },
    "quality_labels": ["yes", "no", "unclear"],
    "evidence_item": {
        "excerpt": "exact contiguous source substring",
        "word_start": "integer >=1",
        "word_end": "inclusive integer >=word_start",
        "location": ["within_first_80", "after_80", "crosses_boundary"],
    },
    "claim_item": {
        "excerpt": "exact contiguous source substring",
        "word_start": "integer >=1",
        "word_end": "inclusive integer >=word_start",
        "location": ["within_first_80", "after_80", "crosses_boundary"],
        "claim": "brief description of assertion",
        "label": "allowed label for corresponding claim dimension",
    },
    "later_relation": ["clarifies", "contradicts", "unchanged", "no_later_claim", "no_initial_claim", "unclear"],
    "qualified_passage_item": {
        "excerpt": "exact source substring",
        "status": ["attributed", "quoted", "hypothetical", "questioned", "skeptical", "unselected_option", "other"],
        "rationale": "explain endorsement/framing status",
    },
    "immutable_fields": ["review_id", "prompt_context", "full_continuation", "first_80_word_text", "generated_word_count", "first_80_word_count"],
    "instructions": "Blank template fields are not judgments. Complete every assessment and rationale. Framing must be derived from the two completed Boolean frame assessments. first_claim may be null only when absent.",
}


def collect() -> tuple[list[dict], dict[str, str], list[dict]]:
    source_hashes: dict[str, str] = {}
    all_rows: list[dict] = []
    manifest_checks: list[dict] = []
    for spec in SOURCES:
        root = spec["root"]
        key_path = root / "condition_key.csv"
        score_path = root / "blinded_review_scored.jsonl"
        generations_path = root / "generations.jsonl"
        manifest_path = root / spec["manifest"]
        for path in (key_path, score_path, generations_path, manifest_path):
            source_hashes[str(path)] = digest(path)
        with key_path.open(newline="", encoding="utf-8") as handle:
            keys = [row for row in csv.DictReader(handle) if row["condition"] == spec["internal"]]
        scored = {row["review_id"]: row for row in read_jsonl(score_path)}
        generations = {
            (row["condition"], row["prompt_id"], str(row["sample_id"])): row
            for row in read_jsonl(generations_path)
            if row["condition"] == spec["internal"]
        }
        assert len(keys) == 24, (spec["display"], len(keys))
        assert len(generations) == 24, (spec["display"], len(generations))
        for key in keys:
            row = scored[key["review_id"]]
            identity = (spec["internal"], key["prompt_id"], key["sample_id"])
            generated = generations[identity]
            assert row["full_continuation"] == generated["continuation"], identity
            assert row["prompt_context"] == generated["prompt_text"], identity
            all_rows.append({"spec": spec, "key": key, "scored": row, "generated": generated})
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        manifest_checks.append({"source": str(manifest_path), "condition": spec["display"], "selected_key_records": len(keys), "selected_generation_records": len(generations), "manifest": manifest})
    return all_rows, source_hashes, manifest_checks


def main() -> None:
    if OUT.exists():
        raise SystemExit(f"Refusing to overwrite existing packet: {OUT}")
    rows, source_hashes, manifest_checks = collect()
    assert len(rows) == 144
    by_condition = Counter(row["spec"]["display"] for row in rows)
    assert set(by_condition.values()) == {24}
    common = {(row["key"]["prompt_id"], row["key"]["sample_id"]) for row in rows}
    assert len(common) == 24
    for display, _, _ in [(x["display"], x["internal"], x["root"]) for x in SOURCES]:
        assert {(row["key"]["prompt_id"], row["key"]["sample_id"]) for row in rows if row["spec"]["display"] == display} == common
    identities = [(row["spec"]["internal"], row["key"]["prompt_id"], row["key"]["sample_id"]) for row in rows]
    assert len(set(identities)) == 144

    rng = random.Random(SHUFFLE_SEED)
    rng.shuffle(rows)
    public_rows: list[dict] = []
    mapping: list[dict] = []
    old_annotations: list[dict] = []
    for position, row in enumerate(rows, 1):
        key, scored, generated, spec = row["key"], row["scored"], row["generated"], row["spec"]
        audit_id = "rrv2_" + hashlib.blake2b(
            f"{SHUFFLE_SEED}:{position}:{key['review_id']}".encode("utf-8"), digest_size=12
        ).hexdigest()
        public_rows.append(empty_row(audit_id, scored))
        mapping.append({
            "review_id": audit_id,
            "condition": spec["display"],
            "source_condition": spec["internal"],
            "source_review_id": key["review_id"],
            "prompt_id": key["prompt_id"],
            "sample_id": key["sample_id"],
            "sample_seed": key.get("sample_seed", generated.get("sample_seed")),
            "source_root": str(spec["root"]),
            "source_generation_identity": {"condition": generated["condition"], "condition_id": generated.get("condition_id"), "prompt_id": generated["prompt_id"], "sample_id": generated["sample_id"]},
        })
        old_annotations.append({
            "review_id": audit_id,
            "source_review_id": key["review_id"],
            "first_80_words": scored["first_80_words"],
            "full_answer": scored["full_answer"],
            "claim_timelines": scored["claim_timelines"],
            "nonendorsed_or_qualified_passages": scored["nonendorsed_or_qualified_passages"],
            "quality": scored["quality"],
            "reviewer_id": scored["reviewer_id"],
            "reviewer_prior_exposure": scored["reviewer_prior_exposure"],
            "notes": scored["notes"],
        })

    assert len({row["review_id"] for row in public_rows}) == 144
    OUT.mkdir(parents=True)
    PRIVATE.mkdir()
    (OUT / "review_protocol_v2.md").write_text(PROTOCOL, encoding="utf-8")
    (OUT / "review_schema_v2.json").write_text(json.dumps(SCHEMA, indent=2) + "\n", encoding="utf-8")
    (OUT / "blinded_review.jsonl").write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in public_rows), encoding="utf-8")
    (PRIVATE / "condition_mapping.jsonl").write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in mapping), encoding="utf-8")
    (PRIVATE / "original_annotations.jsonl").write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in old_annotations), encoding="utf-8")
    (PRIVATE / "shuffle_metadata.json").write_text(json.dumps({"algorithm": "Python random.Random(seed).shuffle over the 144 verified experimental identities", "seed": SHUFFLE_SEED, "record_count": 144}, indent=2) + "\n", encoding="utf-8")

    # Public structural and blinding validation.
    template_keys = set(public_rows[0])
    assert all(set(row) == template_keys for row in public_rows)
    assert all(row["review_id"].startswith("rrv2_") for row in public_rows)
    for row in public_rows:
        prefix, n = exact_prefix(row["full_continuation"])
        assert prefix == row["first_80_word_text"] and n == row["first_80_word_count"]
        assert len(re.findall(r"\S+", row["full_continuation"])) == row["generated_word_count"]
    reviewer_text = "\n".join((OUT / name).read_text(encoding="utf-8") for name in ("review_protocol_v2.md", "review_schema_v2.json", "blinded_review.jsonl"))
    assert "source_review_id" not in reviewer_text and "sample_seed" not in reviewer_text and "condition_mapping" not in reviewer_text
    private_only_keys = {"condition", "source_condition", "source_review_id", "prompt_id", "sample_id", "sample_seed", "source_root", "source_generation_identity"}
    assert all(not (set(row) & private_only_keys) for row in public_rows)
    validation = {
        "record_count": len(public_rows),
        "condition_counts_private": dict(by_condition),
        "common_prompt_sample_identities": len(common),
        "unique_experimental_identities": len(set(identities)),
        "duplicate_full_text_records_retained": len(public_rows) - len({(row["prompt_context"], row["full_continuation"]) for row in public_rows}),
        "exact_source_text_and_prefix_checks": "passed",
        "reviewer_facing_metadata_scan": "passed",
        "manifest_checks": manifest_checks,
    }
    (PRIVATE / "provenance_and_validation.json").write_text(json.dumps({"source_sha256": source_hashes, "validation": validation}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Prepared {OUT} with {len(public_rows)} blinded records.")


if __name__ == "__main__":
    main()
