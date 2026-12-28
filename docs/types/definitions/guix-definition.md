<!--  NOTE: Auto-generated from the JSON PURL type definition.
Do not manually edit this file. Edit the JSON type definition instead. -->

# PURL Type Definition: guix

- **Type Name:** GNU Guix
- **Description:** Packages defined for GNU Guix, including packages provided by the official and third-party Guix channels.
- **Schema ID:** `https://packageurl.org/purl-types/guix-definition.json`

## PURL Syntax

The structure of a PURL for this package type is:

    pkg:guix/<namespace>/<name>@<version>?<qualifiers>#<subpath>

## Repository Information

- **Use Repository:** Yes
- **Default Repository URL:** https://git.guix.gnu.org/guix.git
- **Note:** The default repository is the official GNU Guix channel. Additional channels can be identified using the namespace and repository_url qualifier.

## Namespace definition

- **Requirement:** Required
- **Case Sensitive:** Yes
- **Native Label:** channel name
- **Note:** The namespace identifies the Guix channel providing the package. It is required for consistency across all Guix PURLs. Use 'guix' for the official GNU Guix channel, yielding PURLs such as pkg:guix/guix/<name>. For packages from other channels, use the corresponding channel name (e.g. 'nonguix' or 'guix-science') as the namespace and provide the repository_url qualifier to identify the channel's Git repository. Channel names are not globally unique, so the repository_url qualifier helps distinguish channels with the same name.

## Name definition

- **Requirement:** Required
- **Case Sensitive:** Yes
- **Native Label:** package name
- **Note:** The name is the Guix package record's 'name' field.

## Version definition

- **Requirement:** Optional
- **Native Label:** version
- **Note:** The version is the Guix package record's 'version' field, including Guix 'git-version' strings (such as '1.4.0-1.9e8c3d2').

## Qualifiers Definition

| Key  | Requirement | Native name | Default Value | Description |
|------|-------------|-------------|---------------|-------------|
| commit | Optional |  |  | The full Git commit ID of the Guix channel repository containing the package definition (identified by repository_url for non-default channels, or the official 'guix' channel repository otherwise). This identifies the channel revision, not the upstream source commit that may appear in 'git-version' strings. Pinning a single channel's commit does not by itself guarantee build reproducibility when cross-channel dependencies are involved. Reproducing the complete environment requires compatible revisions of all relevant channels, typically recorded in a channel specification such as 'channels.scm'. |
| module | Optional |  |  | The Guile module containing the package definition, expressed as a slash-separated path relative to the channel's module directory, without the .scm suffix (e.g., 'gnu/packages/inkscape', corresponding to the Guile module '(gnu packages inkscape)'). Use together with 'variable' to identify a specific package definition. |
| output | Optional |  | out | The selected output of the Guix package. Output names are package-specific; examples include 'out', 'bin', 'lib', 'doc', and 'debug'. When omitted, the default 'out' output is assumed. |
| repository_url | Optional |  |  | The URL of the Git repository containing the Guix channel and package definitions. This qualifier should be provided for non-default channels to identify their repository. It is not the upstream source repository URL or a binary substitute server URL. |
| system | Optional |  |  | The Guix system identifier selected with the --system option specifying the build system architecture (e.g., 'x86_64-linux' or 'aarch64-linux'). |
| target | Optional |  |  | The GNU configuration triplet selected with the --target option when cross-compiling a Guix package (e.g., 'aarch64-linux-gnu' or 'x86_64-w64-mingw32'). |
| variable | Optional |  |  | The Scheme variable name bound to the package definition within the specified Guile module (e.g., 'inkscape/pinned'). Use together with 'module' to identify a specific package definition. |

## Examples

- `pkg:guix/guix/drawing@1.0.2`
- `pkg:guix/guix/bvi@1.5.0`
- `pkg:guix/guix/glib?output=doc`
- `pkg:guix/guix/glib?output=bin`
- `pkg:guix/guix/inkscape@1.4.4?commit=e4fa74f7478d9d53f95a8b78ef1d1be5a5e01039&module=gnu%2Fpackages%2Finkscape&system=x86_64-linux&variable=inkscape%2Fpinned`
- `pkg:guix/guix/hello@2.12.1?system=x86_64-linux&target=aarch64-linux-gnu`
- `pkg:guix/nonguix/linux-firmware@20261019?repository_url=https:%2F%2Fgitlab.com%2Fnonguix%2Fnonguix`
- `pkg:guix/guix-science/python-scanpy@1.10.2?repository_url=https:%2F%2Fcodeberg.org%2Fguix-science%2Fguix-science.git`
