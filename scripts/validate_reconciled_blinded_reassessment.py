#!/usr/bin/env python3
"""Read-only source verification for the prepared reconciled reassessment packet."""

from __future__ import annotations

import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path


PACKET = Path("results/adapter_ablation/reconciled_blinded_reassessment_v2_20261110")
PRIVATE = PACKET / "private_analysis"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def prefix(text: str) -> tuple[str, int]:
    words = list(re.finditer(r"\S+", text))
    count = min(80, len(words))
    return text[:words[count - 1].end()], count


def main() -> None:
    output = PRIVATE / "final_validation.json"
    if output.exists():
        raise SystemExit(f"Refusing to overwrite existing validation: {output}")
    public = jsonl(PACKET / "blinded_review.jsonl")
    mapping = jsonl(PRIVATE / "condition_mapping.jsonl")
    old = jsonl(PRIVATE / "original_annotations.jsonl")
    provenance = json.loads((PRIVATE / "provenance_and_validation.json").read_text())
    assert len(public) == len(mapping) == len(old) == 144
    assert len({x["review_id"] for x in public}) == 144
    assert {x["review_id"] for x in public} == {x["review_id"] for x in mapping} == {x["review_id"] for x in old}
    assert Counter(x["condition"] for x in mapping) == {
        "Base": 24, "Intact LoRA": 24, "Later-only L8–28": 24,
        "Early-only L1–7": 24, "Early prompt-only": 24, "Early decode-only": 24,
    }
    identities = {(x["source_condition"], x["prompt_id"], str(x["sample_id"])) for x in mapping}
    assert len(identities) == 144
    common = {(x["prompt_id"], str(x["sample_id"])) for x in mapping}
    assert len(common) == 24
    for row in public:
        actual, count = prefix(row["full_continuation"])
        assert actual == row["first_80_word_text"] and count == row["first_80_word_count"]
        assert len(re.findall(r"\S+", row["full_continuation"])) == row["generated_word_count"]
        assert set(row) == {"review_id", "prompt_context", "full_continuation", "first_80_word_text", "generated_word_count", "first_80_word_count", "first_80_words", "full_answer", "claim_timelines", "nonendorsed_or_qualified_passages", "quality", "reviewer_id", "reviewer_prior_exposure", "notes"}
    assert all(sha256(Path(path)) == value for path, value in provenance["source_sha256"].items())

    reserved = json.loads(Path("results/adapter_ablation/l1_7_reserved_confirmation/verification.json").read_text())
    only = json.loads(Path("results/adapter_ablation/l1_7_only_followup/manifest.json").read_text())
    timing_verify = json.loads(Path("results/adapter_ablation/l1_7_timing_followup/verification.json").read_text())
    timing = json.loads(Path("results/adapter_ablation/l1_7_timing_followup/manifest.json").read_text())
    assert reserved["complete"] and reserved["new_generations"] == 72 and reserved["unique_prompts"] == 8 and reserved["samples_per_prompt"] == 3 and reserved["condition_count"] == 3
    assert only["count"] == 24 and list(only["configuration"]["conditions"]) == ["only_L1_7"]
    assert timing_verify["complete"] and timing_verify["new_conditions"] == 48 and timing_verify["primary_reused_references"] == 48
    assert timing["completion"]["complete"] and timing["completion"]["new_conditions"] == 48

    # Check each public record against its selected source record and old annotation.
    by_public = {x["review_id"]: x for x in public}
    by_old = {x["review_id"]: x for x in old}
    source_cache = {}
    for item in mapping:
        root = Path(item["source_root"])
        if root not in source_cache:
            source_cache[root] = {r["review_id"]: r for r in jsonl(root / "blinded_review_scored.jsonl")}
        source = source_cache[root][item["source_review_id"]]
        target = by_public[item["review_id"]]
        for field in ["prompt_context", "full_continuation", "first_80_word_text", "generated_word_count", "first_80_word_count"]:
            assert target[field] == source[field]
        assert by_old[item["review_id"]]["full_answer"] == source["full_answer"]
    result = {
        "passed": True,
        "public_records": 144,
        "private_mapping_records": 144,
        "private_old_annotation_records": 144,
        "conditions": 6,
        "common_prompt_sample_identities": 24,
        "source_manifests_verified": {
            "reserved_confirmation": "72 = 8 prompts × 3 samples × 3 conditions",
            "early_only_followup": "24 = 8 prompts × 3 samples × 1 condition",
            "timing_followup": "48 = 8 prompts × 3 samples × 2 conditions; 48 reused references documented separately",
        },
        "source_hashes_unchanged_since_packet_creation": True,
        "reviewer_facing_source_text_prefix_and_metadata_checks": "passed",
    }
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print("Final reassessment-packet validation passed.")


if __name__ == "__main__":
    main()
