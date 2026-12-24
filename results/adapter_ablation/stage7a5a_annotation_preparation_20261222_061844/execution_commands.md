# Organizer runbook | contextual v2.1

**Preparation only. No annotation authorized yet.** The read-only status and selection commands work now. Assignment, verification of a staged workspace and collection require the separate Stage 7A.5b primary release. That release must document the investigator's authorization in private/primary_release.json, with stage 7A.5b, scope primary, approved true, approved_by and provenance_sha256 matching this preparation. There is no approval file now. No repeat packet can be selected by the helper.

## Organizer setup and progress

Run in a local organizer terminal, outside any annotation session.

```bash
cd /home/fdebe/projects/chat-ptolemaic-mechinterp
X=results/adapter_ablation/stage7a5a_annotation_preparation_20261222_061844
P=/home/fdebe/miniconda3/envs/copernicus2/bin/python
"$P" -B "$X/organizer.py" status
"$P" -B "$X/organizer.py" next
```

Status rechecks canonical packet hashes and completed returns. It lists numbers by state. Only complete counts toward progress. next selects the first not_started number, or none. It does not stage a packet. The following commands are for **after approval**.

## Stage one fresh assignment

```bash
N=$("$P" -B "$X/organizer.py" next)
printf 'Next packet %s\n' "$N"
W=$("$P" -B "$X/organizer.py" start "$N") && printf 'Workspace %s\n' "$W"
"$P" -B "$X/organizer.py" verify "$N"
```

Stop on any error or if next returns none. Require passed=true. The organizer can instead set N to a specific not_started number, e.g. `N=1`. Use a single organizer to assign packets serially. The workspace is a randomly named, owner-only directory under /tmp. The helper copies exactly seven canonical files, never organizer data. Use a new directory for each assignment. Collect before a host reboot or /tmp cleanup.

## Fresh session boundary

Expose only the contents of W to a fresh, isolated annotation environment. Use a file-access boundary that permits only this assignment and necessary runtime tools. A working-directory change alone cannot isolate another process using the same account. If the client can read the research repository, other assignments or prior sessions, use a separate disposable account/container or an isolated workspace with only W mounted. Do not attach the organizer terminal, this document, prior conversations, result trees, archive files or any additional folders. Do not share the path of the organizer directory. Require no access to other packets or completed reviews.

In the organizer terminal display the reusable prompt with

```bash
cat "$X/reusable_annotation_prompt.md"
```

Paste only that prompt as the user message in the assigned session after explicit authorization. Do not add it as a file. The assigned session's first command must be `python -B verify_packet.py`. This is a clean-input check only. It allows the existing runtime directories specified by the verifier. Annotation uses the entire frozen rubric and session instructions. Return outputs to the same W. Never reuse a session across packets.

## Check a completed packet

In W the assigned reviewer runs the following once, unless already run successfully. The fixed local filename is intentional for every assignment.

```bash
python -B validate_batch.py --schema review_schema_v2.json --template batch_01.jsonl --scored batch_01_v2_1_scored.jsonl --report batch_01_v2_1_validation.json
```

No --blank. Require exit 0 and passed=true. Preserve failed reports. For a retry use a new --report name such as retry_02.json. Correct only by revisiting the assigned record. Do not change the seven source files. After output creation the clean-input verifier should no longer be used on that workspace.

## Organizer validation and collection

From the organizer terminal with the assigned number N, use the **actual** successful report filename. No need to reopen an annotation session for a valid submitted return.

```bash
R=batch_01_v2_1_validation.json
"$P" -B "$X/organizer.py" validate "$N" --report "$R" &&
"$P" -B "$X/organizer.py" collect "$N" --report "$R"
"$P" -B "$X/organizer.py" status
```

For a retry replace R with the successful filename. The organizer checks the immutable inputs and the returned report against an independent completed validation. It copies only the scored file, successful report, original manifest, organizer report and their checksums to private/workflow/collected. Reports have a standard name in the archive. Valid returns are never overwritten. A structural pass does not establish semantic correctness.

## Resume without repeating valid work

Repeat setup and status. Handle outstanding statuses before selecting another number.

- **complete** requires no action. The helper refuses reassignment.
- **ready_to_collect** means set N to that number, select its successful report and validate and collect as above. Do not spend another review session.
- **assigned** means the original workspace is tracked. Recover its path with the following, replacing 1 with the actual N.

```bash
N=1
W=$("$P" -B "$X/organizer.py" start "$N") && printf '%s\n' "$W"
```

This returns the same path. Verify clean inputs only if no outputs have been written. If the session is interrupted after scoring, preserve its work and finish structural checks in that workspace. If an isolated fresh session is required for a repair, explicitly disclose the same-packet prior exposure and avoid any claim of independence.

- **needs_validation_or_repair** means no passing completed report could be matched. Check the original workspace for an unfinished submission, missing report or errors. Preserve earlier attempts.
- **invalid_or_missing_files** means the input, tracked workspace or collected return failed integrity checks. Stop on that packet and investigate. Do not delete the tracker, overwrite a valid return, or silently repeat a review.
- **not_started** is eligible after authorization. Check next again. Completion requires 40 complete packets and 480 records. Stop before repeat assignment or analysis.
