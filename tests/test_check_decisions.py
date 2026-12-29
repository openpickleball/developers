# SPDX-License-Identifier: Apache-2.0
"""Tests for scripts/check_decisions.py, run as a CLI against made-up lists."""

import subprocess
import sys
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT = REPO_ROOT / "scripts" / "check_decisions.py"


@dataclass
class Result:
    code: int
    stdout: str
    stderr: str


def run_check(adr_dir: Path, page: Path) -> Result:
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), "--adr-dir", str(adr_dir), "--page", str(page)],
        capture_output=True,
        text=True,
        check=False,
    )
    return Result(proc.returncode, proc.stdout, proc.stderr)


def make_records(root: Path, numbers: Iterable[str]) -> Path:
    folder = root / "adr"
    folder.mkdir()
    (folder / "README.md").write_text("# Index\n")
    for number in numbers:
        (folder / f"{number}-made-up.md").write_text("# Made up\n")
    return folder


def entry(number: str, summary: str = "A made-up choice.") -> str:
    return f"- [ADR {number}](records/{number}-made-up.md): {summary}\n"


def make_page(root: Path, entries: Iterable[str], intro: str = "") -> Path:
    page = root / "decisions.md"
    page.write_text(f"# Decisions\n\n{intro}\n\n## Made up\n\n{''.join(entries)}")
    return page


def test_matching_lists_pass_and_print_the_count(tmp_path: Path) -> None:
    records = make_records(tmp_path, ["0001", "0002"])
    page = make_page(tmp_path, [entry("0002"), entry("0001")])
    result = run_check(records, page)
    assert (result.code, result.stderr) == (0, "")
    assert "2 records" in result.stdout


def test_record_missing_from_the_page_fails(tmp_path: Path) -> None:
    records = make_records(tmp_path, ["0001", "0002"])
    result = run_check(records, make_page(tmp_path, [entry("0001")]))
    assert result.code == 1
    assert result.stderr == "ADR 0002: the backend has this record, the page does not\n"


def test_entry_with_no_record_fails(tmp_path: Path) -> None:
    records = make_records(tmp_path, ["0001"])
    result = run_check(records, make_page(tmp_path, [entry("0001"), entry("0002")]))
    assert result.code == 1
    assert result.stderr == "ADR 0002: the page has this entry, the backend does not\n"


@pytest.mark.parametrize(
    "sentence",
    [
        "Number 0002 is not in use.",
        "Numbers 0002 and 0009 are not in use.",
        "Numbers 0008, 0002, and 0009 are not in use.",
        "Numbers 0008, 0009 and 0002 are not in use.",
    ],
)
def test_number_called_not_in_use_that_has_a_record_gets_one_message(
    tmp_path: Path, sentence: str
) -> None:
    records = make_records(tmp_path, ["0001", "0002"])
    page = make_page(tmp_path, [entry("0001")], f"It can be newer. {sentence}")
    result = run_check(records, page)
    assert result.code == 1
    assert result.stderr == (
        "ADR 0002: the page says this number is not in use, "
        "but the backend has this record\n"
    )


def test_number_not_in_use_with_no_record_passes(tmp_path: Path) -> None:
    records = make_records(tmp_path, ["0001"])
    page = make_page(tmp_path, [entry("0001")], "Number 0002 is not in use.")
    assert run_check(records, page).code == 0


def test_every_problem_is_reported_in_number_order(tmp_path: Path) -> None:
    records = make_records(tmp_path, ["0001", "0003", "0004", "0005"])
    page = make_page(
        tmp_path, [entry("0002"), entry("0001")], "Number 0004 is not in use."
    )
    result = run_check(records, page)
    assert result.code == 1
    assert [line[:8] for line in result.stderr.splitlines()] == [
        "ADR 0002",
        "ADR 0003",
        "ADR 0004",
        "ADR 0005",
    ]


def test_record_mentioned_only_in_a_summary_is_missing(tmp_path: Path) -> None:
    records = make_records(tmp_path, ["0001", "0002"])
    summary = "See [ADR 0002](records/0002-made-up.md) and ADR 0002."
    result = run_check(records, make_page(tmp_path, [entry("0001", summary)]))
    assert result.code == 1
    assert result.stderr.startswith("ADR 0002: the backend has this record")


def test_summary_that_says_not_in_use_does_not_mark_a_number(tmp_path: Path) -> None:
    records = make_records(tmp_path, ["0054"])
    summary = "Players can close an organizer that is not in use, without staff help."
    result = run_check(records, make_page(tmp_path, [entry("0054", summary)]))
    assert (result.code, result.stderr) == (0, "")


def test_missing_folder_is_an_error(tmp_path: Path) -> None:
    folder = tmp_path / "adr"
    result = run_check(folder, make_page(tmp_path, [entry("0001")]))
    assert result.code == 2
    assert f"{folder} is not a folder" in result.stderr


def test_folder_with_no_records_is_an_error(tmp_path: Path) -> None:
    folder = make_records(tmp_path, [])
    result = run_check(folder, make_page(tmp_path, [entry("0001")]))
    assert result.code == 2
    assert f"{folder} holds no records" in result.stderr


@pytest.mark.parametrize("name", ["made-up.md", "00002-made-up.md", "0002.md"])
def test_file_with_no_record_number_is_an_error(tmp_path: Path, name: str) -> None:
    folder = make_records(tmp_path, ["0001"])
    (folder / name).write_text("# Made up\n")
    result = run_check(folder, make_page(tmp_path, [entry("0001")]))
    assert result.code == 2
    assert f"{name} is not named NNNN-<slug>.md" in result.stderr


def test_file_that_is_not_markdown_is_ignored(tmp_path: Path) -> None:
    folder = make_records(tmp_path, ["0001"])
    (folder / "made-up.svg").write_text("<svg/>\n")
    assert run_check(folder, make_page(tmp_path, [entry("0001")])).code == 0


def test_missing_page_is_an_error(tmp_path: Path) -> None:
    page = tmp_path / "decisions.md"
    result = run_check(make_records(tmp_path, ["0001"]), page)
    assert result.code == 2
    assert f"{page} is not a file" in result.stderr


def test_page_with_no_entries_is_an_error(tmp_path: Path) -> None:
    page = make_page(tmp_path, ["* ADR 0001: A made-up choice.\n"])
    result = run_check(make_records(tmp_path, ["0001"]), page)
    assert result.code == 2
    assert f"{page} has no entries" in result.stderr


def test_page_that_cannot_be_read_is_an_error(tmp_path: Path) -> None:
    page = tmp_path / "decisions.md"
    page.write_bytes(entry("0001").encode() + b"\xff\n")
    result = run_check(make_records(tmp_path, ["0001"]), page)
    assert result.code == 2
    assert f"{page} cannot be read" in result.stderr


def test_folder_path_that_cannot_be_read_is_an_error(tmp_path: Path) -> None:
    result = run_check(tmp_path / ("a" * 300), make_page(tmp_path, [entry("0001")]))
    assert result.code == 2
    assert "cannot compare" in result.stderr


def test_page_path_that_cannot_be_read_is_an_error(tmp_path: Path) -> None:
    result = run_check(make_records(tmp_path, ["0001"]), tmp_path / ("a" * 300))
    assert result.code == 2
    assert "cannot compare" in result.stderr
