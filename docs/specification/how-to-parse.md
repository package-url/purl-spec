---
id: how-to-parse
title: How to parse a PURL
sidebar_label: How to parse a PURL
hide_table_of_contents: false
---

*COMMENT: Many links in this draft are provisional because they will ultimately
be converted to internal links on the website. For some future links
square brackets "[]" indicate a link to be provided later.*

# How to parse a PURL

## Context
In the PURL context "parse" means a process where you analyze a
PURL string to create a data set (JSON object) containing valid PURL component
data. See [How-to Guides] for important definitions and an explanation of how
this parsing process is related to PURL test case of `test_type`: 'parse'.

This process has three major steps documented below:
  - Parsing a PURL string into a set of PURL components
  - Validating that each PURL component is in valid form
  - Creating an output set (JSON object) of the PURL components

## How to parse a PURL string into its components
A PURL is a URL composed of seven components:

`scheme:type/namespace/name@version?qualifiers#subpath`

Components are separated by a specific character for unambiguous parsing.
The process for parsing a PURL string into its components works:
  - from right to left for the `subpath` and `qualifiers` components
  - from left to right for the `scheme` and `type` components
  - from right to left for the `version`, `name`, and `namespace` components

The shifts in right-to-left and left-to-right order are primarily driven by
the flexible and potentially complex relationship between the `namespace`
and `name` components. The identification of the `namespace` and `name`
components may be simplified based on the PURL `type` definition for these
especially if the `namespace` component is 'required' or 'prohibited'.

*COMMENT: It would be very helpful if we could figure out how to organize the
parsing steps as all right-to-left or left-to-right or at least simplifying to
two directions such as left-to-right to get the `scheme` and `type` and then
right-to-left for the rest. This would also have the benefit of identifying
`type` first.*

The steps to parse a PURL string into its components are organized by PURL
component:

*COMMENT: The section numbers below may not be needed.*

### 1. Subpath
- Split the PURL string once from right on '#'.

  - The left side is the **remainder**.
  - Split the right side on '/'.
  - Percent-decode each segment.
  - UTF-8-decode each segment if needed in your programming language.
  - Discard any segment that is empty, or equal to '.' or '..'.
  - Report an error if any segment contains a slash '/'.
  - This list of path segments is the `subpath`.
  - You may escape these path segments if needed by your environment
    (operating system, file system, programming language, shell, etc.).
  - You may join these path segments with the path delimiter of your
    environment (operating system, file system, etc.).

### 2. Qualifiers
- Split the **remainder** once from right on '?'

  - The left side is the **remainder**.
  - The right side is the `qualifiers` string.
  - Split the `qualifiers` on '&'. Each part is a `key`=`value` pair
  - For each pair, split the `key`=`value` once from left on '=':

    - The `key` is the lowercase left side.
    - The `value` is the percent-decoded right side.
    - UTF-8-decode the `value`if needed in your programming language.
    - Discard any `key`/`value` pairs where the `value` is empty.
    - If the `key` is 'checksum', split the `value` on ',' to create
      a list of checksums.

  - This list of `key`/`value` pairs is the `qualifiers` object.

### 3. Scheme
- Split the **remainder** once from left on ':'

  - The left side (lowercase) is the `scheme` with a constant value of 'pkg'.
  - The right side is the **remainder**.

### 4. Type
- Strip all leading '/' characters (e.g., '/', '//', '///' and
  so on) from the **remainder**.

  - Split this once from left on '/'.
  - The left side (lowercase) is the `type`.
  - The right side is the **remainder**.

### 5. Version
- Split the **remainder** once from right on '@'

  - The left side is the **remainder**.
  - Percent-decode the right side. This is the `version`.
  - UTF-8-decode the `version` if needed in your programming language.
  - This is the `version`.

### 6. Name
- Strip all trailing '/' characters (e.g., '/', '//', '///' and
  so on) from the **remainder**.

  - Split this once from right on '/'.
  - The left side is the **remainder**.
  - Percent-decode the right side. This is the `name`.
  - UTF-8-decode this `name` if needed in your programming language.
  - Apply type-specific normalization to the `name` if needed.
  - This is the `name`.

### 7. Namespace
- Split the **remainder** on '/'.

  - Discard any empty segment from that split.
  - Percent-decode each segment.
  - UTF-8-decode each segment if needed in your programming language.
  - Apply `type`-specific normalization to each segment if needed.
  - Join segments back with a '/'.
  - This is the `namespace`.

## How to validate PURL components






## How to build a set (JSON object) of PURL components



