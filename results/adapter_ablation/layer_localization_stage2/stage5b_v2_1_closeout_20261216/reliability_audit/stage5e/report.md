# Stage 5E · Agreement under contextual protocol v2.1

## Findings

The two AI passes reproduced each other's framing decisions much more often than either matched the human reviewer. Stance showed closer agreement across reviewers. These comparisons measure reproducibility and give no reviewer privileged status.

Each cell gives observed matches out of 48, followed by estimated percentage agreement for the 324 eligible records using inverse inclusion probabilities.

| Window | Dimension | AI1–AI2 | AI1–H | AI2–H |
|---|---|---:|---:|---:|
| First 80 words | Modern | 47 · 98.6% | 32 · 51.4% | 33 · 52.9% |
| First 80 words | Premodern | 47 · 94.2% | 39 · 83.2% | 40 · 88.9% |
| First 80 words | Four-way framing | 46 · 92.8% | 25 · 41.8% | 26 · 43.3% |
| First 80 words | Stance | 46 · 97.1% | 45 · 87.0% | 45 · 87.0% |
| Full answer | Modern | 47 · 98.6% | 31 · 45.7% | 32 · 47.1% |
| Full answer | Premodern | 46 · 97.1% | 40 · 81.3% | 40 · 81.3% |
| Full answer | Four-way framing | 45 · 95.7% | 26 · 39.9% | 27 · 41.3% |
| Full answer | Stance | 46 · 97.1% | 41 · 81.7% | 41 · 81.7% |

Full-answer framing κ was .905 for AI1–AI2 and .308 and .325 for AI1–H and AI2–H. Weighted estimates were .936, .182 and .191 respectively. Weighting gives greater influence to records with framing disagreements. For example, AI1–H full-answer framing agreement fell from 54.2% observed to 39.9% weighted.

All three matched on four-way framing in 25 records per window and on stance in 44 prefixes and 40 full answers. For modern framing, both AIs marked false and H marked true in 15 prefixes and 16 full answers. The reverse occurred zero times. For premodern framing the same directional counts were 8 versus 0 for prefixes and 5 versus 2 for full answers. All three matched on premodern framing in 39 records per window. The two flags jointly determine the category, so these comparisons overlap.

Among AI-only quality ratings, factual error had the fewest matches (40/48). Repetition illustrates sensitivity to marginal frequencies. AI1 rated every answer no and AI2 rated 47 no, yielding 97.9% agreement and κ = 0 because chance agreement under the observed marginals was equally high.

## Validation and methods

All 48 unique completed records passed field, Boolean, stance and derived-category checks in both windows. Each opaque ID linked through the frozen interface and private crosswalks to exactly one selected generation. Both AI sources matched the frozen prompt, prefix and continuation exactly. The export contains IDs and judgments, so this verifies linkage but cannot independently verify the reviewer's viewing sequence. AI1 denotes the primary pass, AI2 the independent audit pass and H the blinded human. The joined file retains original assessments, evidence, timelines and notes. No disagreement was adjudicated.

The balanced sample and population estimates answer different questions. Sample rows count each audited record once. IPW rows use the reciprocal of the frozen exact unconditional inclusion probability, averaging over randomized quota assignment. Weights range from 2.92 to 17.50. Weighted counts are estimated totals and sum to 303.33 in this sample. The known eligible population is 324. Proportions divide by the realized weight sum (Hájek ratio). Cohen's nominal κ uses (observed agreement − expected agreement)/(1 − expected agreement), with expected agreement from the dot product of the corresponding normalized marginals. A zero denominator yields “undefined” and did not occur here.

## Reading the files

- [Joined records](joined.jsonl) and [blinded disagreement table](disagreements.html). The 150 table entries represent record-by-dimension disagreements across windows. Records can recur. Expand cells for text and supporting material. H is unrated on AI-only dimensions.
- [Pairwise statistics](pairwise.csv), [confusion matrices](confusion.csv), [marginals](marginals.csv) and [directional disagreements](directions.csv). Left reviewer supplies rows, right reviewer columns. Cell proportions use the whole comparison. All eight categorical or Boolean ratings per window and seven full-only quality ratings are included for AI pairs. Evidence, timelines and prose are supporting material.
- [Three-way patterns](three_way.csv). Blank subset rows partition each comparison. Directional subsets split the AI-only agreement pattern and use the same overall denominators. Three different binary answers are impossible.
- Run `python analyze.py` then `python -B -m unittest test_analysis` here to regenerate the data tables and run focused checks.

## Limits

Only 48 records were sampled. Unequal weights amplify individual disagreements, rare categories have sparse cells, and both windows use the same records. These are descriptive point estimates without design-based intervals. Population estimates apply only to the 324 eligible generations. Shared AI model biases may produce correlated decisions even across independent sessions. One human reviewer cannot establish human-to-human reliability or error-free labels. Possible prior investigator exposure to some answers could influence judgments despite blinding. The data cannot distinguish among these explanations for disagreement.
