---
id: test-schema-changes
title: PURL test schema v0.2 changes
sidebar_label: Test schema v0.2 changes
hide_table_of_contents: false
---

# PURL test schema v0.2 changes
The PURL test schema was updated to: https://packageurl.org/purl-schemas/purl-test.schema-0.2.json on December 11, 2026. Version v0.2 is a major upgrade to the PURL test
schema and test suite

This update includes an automated update to
all of the PURL test suite files at: `purl-spec/tests/`. See a summary of the
changes below.

The original PURL test suite files for the [PURL test schema v0.1](https://packageurl.org/schemas/purl-test.schema-0.1.json) remain available at: [purl-spec v1.0.1](https://github.com/package-url/purl-spec/releases/tag/v1.0.1).

## `purl_test` subschema

### Test case ids
**Change**: Added `test_case_id` in the `purl_test` subschema. The
`test_case_id` is an identifier for each test case that is unique within a
test file. For version 0.2 of the PURL test schema the `test_case_id`
an optional property for backward compatibility with existing test cases, but
it will be a required property in the future. The format of the `test_case_id`
is an alpha prefix of 'specification' or the PURL `type` name followed by a
numeric string of 3 or more digits.

### Input and expected output properties
**Change**: Added property definitions for `input` and `expected_output` in
the `purl_test` subschema to provide consistency for their usage in the
`allOf` conditional subschema. Previously these properties were defined within
each condition of the conditional subschema. The `input` or `expected_output`
can be `anyOf` a string or an object composed of PURL components.

### Test groups
**Change**: Renamed
- 'base' to 'required'
- 'advanced' to 'recommended'

This change removes the ambiguity of the `test_group` names from the v0.1
PURL test schema by using names that map to the terminology from the
Conformance Clause (2) of ECMA-427.

### Test messages
**Change**: Renamed `expected_failure_reason` to `expected_message`

The terminology of the v0.1 PURL test schema did not provide a
way to provide a test case message in two important use cases:
- When the PURL specification requires normalization of an `input`. This
  applies only to the 'parse' and 'validate' `test_types`. It is important
  to document that the input was not in valid form even when a test case
  passes.
- When an `input` contains an unregistered PURL `type`. This applies to
  all three `test_types`. It is important to document that a PURL `type`
  is not registered because this means that the PURL `type` is effectively
  unknown across the tools and databases that implement PURL.

### Test types
**Change**: Renamed `test_type` 'roundtrip' to 'validate'.

The general meaning of a "roundtrip" test was to confirm that a PURL
tool can parse a valid PURL into its components and then build a valid
PURL from those components - these functions are also known as deserialization
and serialization. The former 'roundtrip' `test_type` did not provide much
value because the input and output are required to be the same. A PURL tool
can easily test this "roundtrip" behavior without a test case.

The 'validate' `test_type` does not require the input PURL string to be in
valid form. There is a high degree of similarity between the 'parse'
and 'validate' `test_types` in terms of the functions a PURL tool performs.
The key difference is that the `expected_output` from a 'parse' test case is
an object composed of decoded PURL components and the `expected_output`
from a 'validate' test case is a PURL string.

## `allOf` Conditional subschema
**Change**: Updated the `allOf` conditional subschema to:
- Add a `title` property for each condition to make it easier to reference
  each condition.
- Implement the new property definitions for `input` and `expected_output` in
  the `purl-test` subschema.
