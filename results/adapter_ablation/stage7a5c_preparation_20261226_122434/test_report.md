# CPU-only structural tests

Synthetic fixtures only. The launcher test mocked the interactive client. A separate real Codex sandbox probe passed in the local host environment with a synthetic workspace and the final trusted workspace configuration. It checked assigned input readability and denial of primary data, linkage, client authentication and client config. The nested runner initially failed socket setup. No interactive inference was launched. Bash syntax and released status passed.

~~~
test_coverage (__main__.Tests) ... ok
test_gates (__main__.Tests) ... ok
test_launch (__main__.Tests) ... ok
test_primary (__main__.Tests) ... ok
test_resume (__main__.Tests) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.147s

OK
Validated and collected 1 tmpn9batqrk.json
Validated and collected 1 retry.json
test_blank_is_not_complete (__main__.Workflow) ... ok
test_hold_and_range (__main__.Workflow) ... ok
test_immutable_and_extra (__main__.Workflow) ... ok
test_validation_and_collection (__main__.Workflow) ... ok
test_completed_and_blank_modes_are_distinct (test_contextual_batch.BatchValidationTests) ... ok
test_exact_excerpt_position_and_location (test_contextual_batch.BatchValidationTests) ... ok
test_full_window_after_80_allowed (test_contextual_batch.BatchValidationTests) ... ok
test_immutable_duplicate_missing_and_extra_records (test_contextual_batch.BatchValidationTests) ... ok
test_malformed_nested_objects_fail_without_crashing (test_contextual_batch.BatchValidationTests) ... ok
test_positive_flag_and_derived_category (test_contextual_batch.BatchValidationTests) ... ok
test_prefix_boundary_violations_rejected (test_contextual_batch.BatchValidationTests) ... ok
test_timeline_and_qualified_evidence (test_contextual_batch.BatchValidationTests) ... ok

----------------------------------------------------------------------
Ran 12 tests in 0.068s

OK
~~~
