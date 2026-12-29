# Review delivery

Provide a separate evaluator ONLY rubric.md and blinded_review.csv/jsonl.
Do not provide condition_key.csv, initial examples, configurations, other result
files, or this generating-session history. Review IDs are shuffled opaque IDs.
The generating session was NOT blinded and did NOT supply semantic labels.
No genuinely separate evaluator was used; all review fields remain blank.
The initial unblinded quality gate is not a stance/style evaluation.
Support every provisional semantic label with excerpts from the first 80-word
window. Full-continuation quality is a separate assessment. Retain unclear and
poor cases. Three seeds are not independent prompts. Do not compute semantic
counts or paired effects from blank fields, token changes, or probe scores.
