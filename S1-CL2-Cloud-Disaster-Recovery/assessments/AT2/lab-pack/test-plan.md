# Test plan — S1-CL2 AT2 lab-pack

Every case this lab-pack commits to covering, and the test function that covers it. The pack is the
provided microservice (`handler.py`), the paste-ready `Code:` block students put in their own
template (`handler-code-block.yaml`), and the two assessor-side model templates that deploy it
(`microservice_learner_lab.yaml`, `microservice_standard.yaml` — not given to students). Runs with no
AWS account.

## Prefix legend

| Prefix | Surface it covers |
|---|---|
| SM | smoke — the handler imports |
| HD | the handler's behaviour against a fake DynamoDB table |
| CB | the code block — faithful to `handler.py`, deployable inline, and carried by both workbooks |
| MT | the model templates — faithful to `handler.py`, lint-clean, and wired to the provided store |

## Fixtures

| Fixture | Purpose |
|---|---|
| `table` | an in-memory DynamoDB table fake (conditional `put_item`, `get_item`, `scan`) patched in for `boto3.resource` |

## Cases

| Case ID | Behaviour that must hold | Test function |
|---|---|---|
| SM-01 | `handler.py` imports and exposes `handler(event, context)` | `test_handler_imports` |
| HD-01 | a valid event is written to the table | `test_valid_event_is_written` |
| HD-02 | a re-delivered `event_id` is skipped, not duplicated | `test_duplicate_event_id_is_idempotent` |
| HD-03 | an invalid cohort is rejected and not written | `test_invalid_cohort_is_rejected` |
| HD-04 | a missing required field is rejected | `test_missing_field_is_rejected` |
| HD-05 | a body that is not JSON is rejected | `test_malformed_json_is_rejected` |
| HD-06 | a mixed batch reports processed / skipped / rejected correctly | `test_batch_mixed` |
| HD-07 | the handler writes to the table named by `AUDIT_TABLE` | `test_writes_to_the_table_named_by_audit_table` |
| HD-08 | with `AUDIT_TABLE` unset the handler fails naming it, rather than falling back to a table name of its own | `test_unset_audit_table_fails_naming_it` |
| CB-01 | the code block's `Code.ZipFile` text is byte-identical to `handler.py` | `test_code_block_matches_handler` |
| CB-02 | the inline code is within CloudFormation's 4,096-character `ZipFile` limit | `test_code_block_within_zipfile_limit` |
| CB-03 | the code block pasted under a function's `Properties` gives a template that passes cfn-lint | `test_code_block_pastes_into_a_valid_template` |
| CB-04 | the student and assessor workbooks both carry the code block verbatim | `test_workbooks_carry_code_block` |
| MT-01 | each model template's inline code is byte-identical to `handler.py` | `test_model_template_code_matches_handler` |
| MT-02 | each model template passes cfn-lint | `test_model_template_passes_cfn_lint` |
| MT-03 | neither model template creates a table; the writer's `AUDIT_TABLE` imports the provided store's export `yat-audit-table-${EnvName}` | `test_model_template_imports_the_provided_table` |
| MT-04 | the Learner Lab model template creates no IAM resources and runs as LabRole | `test_learner_lab_template_uses_labrole` |

## Open decisions

- [none yet]
