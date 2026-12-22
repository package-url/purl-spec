#!/usr/bin/env python3
"""
- This script is based on chats with ChatGPT and Claude, guided and tested by
  a human.
- The goal: Add sequential test_case_id values to PURL test cases, track
  and report issues/errors, and exit with a non-zero status when any issues
  are found.
- Modifies files only if the --write flag is supplied (intended for a later automation stage).
- Sample command:
    python \
    ~/dev/check_tests.py \
    ~/dev/package-url/purl-spec/tests
"""


import argparse
import json
from pathlib import Path


def prepare_file(path: Path):
    """Read one file and return corrected text, case count, and problems."""

    prefix = path.name.removesuffix("-test.json")
    structural_errors = []
    missing_ids = []
    incorrect_ids = []

    try:
        original = path.read_text(encoding="utf-8")
        document = json.loads(original)
    except (OSError, json.JSONDecodeError) as error:
        return None, 0, [f"{path}: {error}"], [], []

    if not isinstance(document, dict):
        return None, 0, [f"{path}: expected a top-level JSON object"], [], []

    cases = document.get("tests")
    if not isinstance(cases, list):
        return None, 0, [f"{path}: expected a 'tests' array"], [], []

    updated_cases = []

    for number, case in enumerate(cases, start=1):
        if not isinstance(case, dict):
            structural_errors.append(
                f"{path}: tests[{number - 1}] is not a JSON object"
            )
            continue

        identifier = f"{prefix}-{number:03d}"

        if "test_case_id" not in case:
            missing_ids.append(
                f"{path}: tests[{number - 1}] is missing test_case_id "
                f"(expected {identifier!r})"
            )
            updated_cases.append({"test_case_id": identifier, **case})

        elif case["test_case_id"] != identifier:
            incorrect_ids.append(
                f"{path}: tests[{number - 1}] has ID "
                f"{case['test_case_id']!r}; expected {identifier!r}"
            )
            updated_cases.append(case)

        else:
            updated_cases.append(case)

    # Do not modify a file if any of its test cases are structurally invalid.
    if structural_errors:
        return None, len(cases), structural_errors, missing_ids, incorrect_ids

    document["tests"] = updated_cases
    updated = json.dumps(document, indent=2, ensure_ascii=False) + "\n"

    return updated, len(cases), [], missing_ids, incorrect_ids


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check and optionally add missing sequential "
                    "test_case_id values in PURL test cases."
    )
    parser.add_argument("tests_dir", type=Path, help="the tests/ directory")
    parser.add_argument(
        "--write",
        action="store_true",
        help="write missing test_case_id values (default is report-only)",
    )
    args = parser.parse_args()

    if not args.tests_dir.is_dir():
        parser.error(f"not a directory: {args.tests_dir}")

    files = []
    for name in ("spec", "types"):
        folder = args.tests_dir / name
        if not folder.is_dir():
            parser.error(f"directory not found: {folder}")
        files.extend(sorted(folder.glob("*-test.json")))

    if not files:
        parser.error("no *-test.json files found")

    prepared = []
    structural_errors = []
    missing_ids = []
    incorrect_ids = []
    skipped_files = 0
    total_cases = 0

    # Inspect every file before deciding what to write.
    for path in files:
        updated, count, structure, missing, incorrect = prepare_file(path)

        structural_errors.extend(structure)
        missing_ids.extend(missing)
        incorrect_ids.extend(incorrect)

        if updated is None:
            skipped_files += 1
        else:
            prepared.append((path, updated, count))
            total_cases += count

    print(f"\nChecked {len(files)} file(s), {total_cases} test case(s).")

    for heading, problems in (
        ("Structural problem(s)", structural_errors),
        ("Missing ID(s)", missing_ids),
        ("Incorrect existing ID(s)", incorrect_ids),
    ):
        if problems:
            print(f"\n{heading} ({len(problems)}):")
            for problem in problems:
                print(f"  - {problem}")

    changed_files = []
    added_ids = 0

    if args.write:
        if missing_ids:
            try:
                for path, updated, _ in prepared:
                    original = path.read_text(encoding="utf-8")
                    if updated != original:
                        path.write_text(updated, encoding="utf-8")
                        changed_files.append(path)
                        added_ids += updated.count('"test_case_id":') - original.count(
                            '"test_case_id":'
                        )
            except OSError as error:
                print(f"\nERROR writing file: {error}")
                return 1

        print("\nChanges made:")
        if changed_files:
            print(f"  Added {added_ids} missing ID(s).")
            print(f"  Modified {len(changed_files)} file(s):")
            for path in changed_files:
                print(f"    {path}")
        else:
            print("  No files modified.")

    else:
        print("\nReport-only mode: no files modified.")

    if skipped_files:
        print(f"\n{skipped_files} file(s) skipped due to structural problems.")

    if not missing_ids and not incorrect_ids and not structural_errors:
        print("\nAll good: no problems found.")

    return 1 if structural_errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
