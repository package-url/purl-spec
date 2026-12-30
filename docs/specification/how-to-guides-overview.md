---
id: how-to-guides-overview
title: PURL How-to Guides
sidebar_label: How-to Guides
hide_table_of_contents: true
---

# PURL How-to Guides

*Many links in this draft are provisional because they will ultimately
be converted to internal links on the website with many in a new How-to
section under Specification. For some future links square brackets "[]"
indicate a link to be provided later.*

## Context

The core specification for PURL (Package-URL) is
[ECMA-427 2nd Edition Clause 5](https://ecma-tc54.github.io/ECMA-427/#sec-purl-specification).
Another key specification reference is the set of PURL `type` definitions
which define the structure of specific PURL `types` as documented in
[ECMA-427: PURL type definitions](https://ecma-tc54.github.io/ECMA-427/#sec-purl-specification-type-definitions).

There are two rules related to the set of registered PURL `type` definitions
for conforming PURL implementations to validate the PURL `type` component of a
PURL:

- If the PURL `type` is registered, then the PURL is invalid if it does not
  conform to all of the rules from the corresponding PURL `type` definition.
- If the PURL `type` is not registered, then the `type` component is valid if
  it conforms to the rules stated in the component rules in [ECMA-427: Rules for each PURL component](https://ecma-tc54.github.io/ECMA-427/#sec-purl-specification-component-rules).
  In this case an implementation should report a warning that the PURL `type`
  is not registered.

The PURL How-to guides are informed by the [Diátaxis](https://diataxis.fr/how-to-guides/)
approach for technical documentation.

## Overview

The PURL How-to guides are closely related to the [PURL test suite](https://www.packageurl.org/docs/purl/test-suite) because the PURL test cases document the expected
behavior for the primary functions of software that implements PURL support:
building, parsing or validating a PURL. The two most prominent test case
properties related to the How-to guides are:
- `test_group`:
  - 'required': A test case to demonstrate conformance with ECMA-427 and the
    current set of registered PURL `type` definitions.
  - 'recommended': A test case that is recommended to identify common errors
    in PURL data and report or normalize these errors in order to update the
    data to pass the 'required' tests. The use of 'recommended' test cases is
    optional for a PURL tool.
- `test_type`:
  - 'build': A test case for the function of building a valid PURL output
    string from an input of decoded PURL components.
  - 'parse': A test case for the function of parsing a PURL input string into
    a output set of decoded PURL components.
  - 'validate': A test case for the function of validating a PURL input
    string. The input is a PURL string (in valid form or not) and the output
    is a PURL string in valid form or an error message.

See [PURL test cases](https://www.packageurl.org/docs/purl/test-cases) for
more details about the structure (schema) of PURL test cases.

### Build, parse, and validate functions
The key distinction between PURL test cases and How-to guides for the build,
parse, and validate functions is that the test cases define inputs and outputs
and the How-to guides document a set of processes where each requires some
combination of build, parse, and validate functions. These processes are:

- The **How to build a PURL** process requires:
  - Validating that each of the PURL components in the input data is in valid
    form
  - Building a valid PURL string from the component input data
- The **How to parse a PURL** process requires:
  - Parsing a PURL string into a set of PURL components
  - Validating that each PURL component is in valid form
  - Creating an output set (JSON object) of the PURL components
- The **How to validate a PURL** process requires:
  - Parsing a PURL string into a set (JSON object) of PURL components
  - Validating that each PURL component is in valid form
  - Building a valid PURL string from the components

For each process a PURL implementation needs to:
  - Report an error message for invalid input data (`test_group`: 'required')
  - Report a message describing any normalization applied to correct invalid
    input data (`test_group: 'recommended)

## How-to guide table of contents

There are five How-to guides for PURL:
- [How to parse a PURL]
- [How to validate a PURL]
- [How to build a PURL]
- [How to use the PURL test suite]
- [How to write a PURL test case]
