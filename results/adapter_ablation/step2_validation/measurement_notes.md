## Measurement notes

All logit comparisons concern the final prompt position (the next-token vocabulary
vector), not every prompt position. The linear-operation checks cover all prompt
positions in that forward. Cache observers check all196 modules on the prefill
and each of seven subsequent one-token processing steps in every run.

Recorded cached-generation timings include per-module observation and repeated
frozen-parameter assertions; selective-forward timings include analytical branch
observers. They are diagnostic wall times, not an uninstrumented throughput
benchmark or a full behavioral-experiment cost estimate. Overall elapsed time
includes model loading, state hashing and checkpoint writing. No timings are used
to make scientific claims.
