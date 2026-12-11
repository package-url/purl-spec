#!/usr/bin/env python3
"""
- This script is based on chats with ChatGPT and Claude, guided and tested by
  a human.
- The goal: Write all test_case_id values to a text file, one per line.
- Sample command:
    python \
    list_test_case_ids.py \
    ~ dev/package-url/purl-spec/tests \
    <path-to-output-file>list-all-test-case-ids.txt"
"""

import argparse
import json
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(
        description="Write all test_case_id values to a text file."
    )

    parser.add_argument(
        "tests_dir",
        type=Path,
        help="Directory containing the spec/ and types/ directories.",
    )

    parser.add_argument(
        "output_file",
        type=Path,
        help="Path of the output text file.",
    )

    args = parser.parse_args()

    tests_dir = args.tests_dir
    output_file = args.output_file

    ids = []
    for subdirectory in ("spec", "types"):
        for path in sorted((tests_dir / subdirectory).glob("*-test.json")):
            document = json.loads(path.read_text(encoding="utf-8"))
            ids.extend(case["test_case_id"] for case in document["tests"])

    output_file.write_text("\n".join(ids) + "\n", encoding="utf-8")
    print(f"Wrote {len(ids)} test_case_id values to {output_file}")


if __name__ == "__main__":
    main()
