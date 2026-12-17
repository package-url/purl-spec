This README explains the organization of documentation files for the PURL
specification.

# PURL specification documentation

There are two levels of PURL specification documentation:
- The `docs/specification/standard` folder has selected Markdown files with
  text that matches the content of [ECMA-427](https://ecma-international.org/publications-and-standards/standards/ecma-427/).
- The other files in the `docs/specification` folder are also
  specification documentation, but they are not part of the ECMA-427 Standard.
  These documents provide information to support implementation of the PURL
  Specification in tools or databases.

## ECMA-427 documentation
ECMA-427 is the official documentation for the the Package-URL (PURL)
Standard. The source for this documentation is located at:
https://github.com/Ecma-TC54/ECMA-427/blob/main/spec.html. The text from
this HTML file is processed with Ecma tools to produce a PDF file that is
available from: https://tc54.org/purl/ and an HTML version at:
https://ecma-tc54.github.io/ECMA-427/.

We keep Markdown copies of selected ECMA-427 files in the
`docs/specification/standard/` folder because these are files that are likely
candidates for updates related to other changes in the `purl-spec` repo.
These files map to ECMA-427 2nd edition as follows:

- Clause 3 Normative references: `Clause-3-Normative-References.md`
- Clause 5 Package-URL specification: `Clause-5-Package-URL-Specification.md`
- Annex B (informative) PURL Standard Qualifiers: `Annex-B-Recommended-Qualifiers.md`
- Annex C (informative) PURL ABNF Grammar: `Annex-C-ABNF-Grammar.md`

The text formatting in the `docs/specification/standard` files matches the
official text with some exceptions including:
- examples are left-justified, not centered, to avoid using HTML tags for
  centering
- italics are used instead of intra-document links
- some other formatting differences between the official Ecmarkup format and
  Markdown

The other ECMA-427 content is maintained directly in the
[ECMA-427 repo](https://github.com/Ecma-TC54/ECMA-427). This content includes
the following major sections:

- About this specification
- Introduction
- Clause 1 Scope
- Clause 2 Conformance
- Clause 4 Overview:
- Clause 6 Package-URL Type Definition Schema:
- Annex A (normative) PURL Type Definition

and the Bibliography, Colophon and Copyright sections.


*NB: The primary "source" content for Clause 6 and Annex A is the PURL type
definition schema - currently `schemas/purl-type-definition.schema-1.1.json` -
so we maintain the schema in the `purl-spec` repo and update Clause 6 and
Annex A as needed for submission of a new ECMA-427 edition to Ecma for approval.*
