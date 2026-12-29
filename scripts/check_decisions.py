# SPDX-License-Identifier: Apache-2.0
"""Check that the Decisions page lists every backend decision record.

It compares the record numbers in the file names of the backend's
``docs/adr`` folder with the entries on the page. It prints one line per
difference to stderr and exits 1: a record missing from the page, an entry
with no record, or a number the page calls "not in use" that has a record.
It exits 2 when it cannot compare the lists, else 0.
"""

import argparse
import re
import sys
from pathlib import Path

RECORD_FILE = re.compile(r"(\d{4})-.+\.md")
ENTRY = re.compile(r"^- \[ADR (\d{4})\]\(", re.MULTILINE)
# A list of numbers must come first, so a summary that only says "not in use"
# does not match.
NOT_IN_USE = re.compile(
    r"\bNumbers? (\d{4}(?:(?:, and |, | and )\d{4})*) (?:is|are) not in use\."
)


class CannotCompareError(Exception):
    """One of the two lists could not be read."""


def record_numbers(folder: Path) -> set[str]:
    """Return the number of every record in the folder."""
    if not folder.is_dir():
        raise CannotCompareError(f"{folder} is not a folder")
    numbers: set[str] = set()
    for path in sorted(folder.glob("*.md")):
        if path.name == "README.md":
            continue
        match = RECORD_FILE.fullmatch(path.name)
        if match is None:
            raise CannotCompareError(f"{path} is not named NNNN-<slug>.md")
        numbers.add(match[1])
    if not numbers:
        raise CannotCompareError(f"{folder} holds no records")
    return numbers


def page_numbers(page: Path) -> tuple[set[str], set[str]]:
    """Return the page's entries and the numbers it calls not in use."""
    if not page.is_file():
        raise CannotCompareError(f"{page} is not a file")
    try:
        text = page.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise CannotCompareError(f"{page} cannot be read: {error}") from error
    entries = set(ENTRY.findall(text))
    if not entries:
        raise CannotCompareError(f"{page} has no entries")
    unused = {
        number
        for numbers in NOT_IN_USE.findall(text)
        for number in re.findall(r"\d{4}", numbers)
    }
    return entries, unused


def differences(records: set[str], entries: set[str], unused: set[str]) -> list[str]:
    """Return one message per number that differs, in number order."""
    messages: list[str] = []
    for number in sorted(records | entries):
        if number not in records:
            problem = "the page has this entry, the backend does not"
        elif number in unused:
            problem = (
                "the page says this number is not in use, "
                "but the backend has this record"
            )
        elif number not in entries:
            problem = "the backend has this record, the page does not"
        else:
            continue
        messages.append(f"ADR {number}: {problem}")
    return messages


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--adr-dir", type=Path, required=True, help="the backend's docs/adr folder"
    )
    parser.add_argument("--page", type=Path, default=Path("docs/decisions.md"))
    args = parser.parse_args(argv)
    try:
        records = record_numbers(args.adr_dir)
        entries, unused = page_numbers(args.page)
    except CannotCompareError as error:
        print(f"cannot compare: {error}", file=sys.stderr)
        return 2
    messages = differences(records, entries, unused)
    for message in messages:
        print(message, file=sys.stderr)
    if messages:
        return 1
    print(f"{args.page} lists all {len(records)} records")
    return 0


if __name__ == "__main__":
    sys.exit(main())
