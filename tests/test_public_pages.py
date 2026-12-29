# SPDX-License-Identifier: Apache-2.0
"""Tests that the public pages, diagrams, and theme overrides hold nothing that must stay private.

Each rule also runs on a planted bad string, so it cannot pass by matching
nothing. Never list a real internal name here: that would publish it.
"""

import re
from collections.abc import Callable
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS = REPO_ROOT / "docs"
TRUST_SECTION = "Trust and operations"
TRUST_PAGES = [
    "security.md",
    "privacy.md",
    "operations.md",
    "decisions.md",
    "network-health.md",
]
PUBLIC_FOLDERS = {"docs": "*.md", "diagrams": "*.svg", "overrides": "*.html"}


def public_files(root: Path) -> list[Path]:
    """Every file the rules read, subfolders included.

    The build publishes text from mkdocs.yml in llms.txt.
    """
    paths = [
        path
        for folder, pattern in PUBLIC_FOLDERS.items()
        for path in (root / folder).rglob(pattern)
    ]
    return sorted([*paths, *root.glob("mkdocs.yml")])


PUBLIC_FILES = public_files(REPO_ROOT)

PUBLIC_HOSTS = {
    "openpb.org",
    "api.openpb.org",
    "app.openpb.org",
    "dev.openpb.org",
    "partner.openpb.org",
    "status.openpb.org",
}
PUBLIC_EMAIL = "security@openpb.org"
MADE_UP_CODES = {"P-7K3M-QX9H", "P-4TNW-2R8N", "P-2ZC8-VJ5M", "P-9HDQ-6MA2"}

OPEN_HOST = re.compile(r"[\w.-]*openpb\.org[\w-]*(?:\.[\w-]+)*", re.IGNORECASE)
IPV4 = re.compile(r"(?<![\d.])\d{1,3}(?:\.\d{1,3}){3}(?![\d.]*\d)")
DATA_STORE_URL = re.compile(r"\b(?:postgres(?:ql)?|rediss?|valkeys?)://", re.IGNORECASE)
HOSTING_HOST = re.compile(r"\bondigitalocean\b|\bdigitaloceanspaces\b", re.IGNORECASE)
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
OPEN_CODE = re.compile(r"\b[A-Z]-[0-9A-Z]{4}(?:-[0-9A-Z]{4})+\b")

ADR_ENTRY = re.compile(
    r"- \[ADR (?P<number>\d{4})\]"
    r"\(https://github\.com/openpickleball/backend/blob/main/docs/adr/"
    r"(?P<file>\d{4})-[a-z0-9-]+\.md\): \S.*\."
)


def private_hosts(text: str) -> list[str]:
    return [h for h in OPEN_HOST.findall(text) if h.lower() not in PUBLIC_HOSTS]


def private_addresses(text: str) -> list[str]:
    return [
        match
        for pattern in (IPV4, DATA_STORE_URL, HOSTING_HOST)
        for match in pattern.findall(text)
    ]


def private_emails(text: str) -> list[str]:
    return [e for e in EMAIL.findall(text) if e.lower() != PUBLIC_EMAIL]


def unknown_codes(text: str) -> list[str]:
    return [c for c in OPEN_CODE.findall(text) if c not in MADE_UP_CODES]


def adr_entry_problems(text: str) -> list[str]:
    """Check each list item on the Decisions page. Order restarts at a heading."""
    problems: list[str] = []
    seen: set[str] = set()
    previous = ""
    for line in text.splitlines():
        if line.startswith("#"):
            previous = ""
        if not line.lstrip().startswith(("- ", "* ", "+ ")):
            continue
        entry = ADR_ENTRY.fullmatch(line)
        if entry is None:
            problems.append(f"not an ADR entry: {line}")
            continue
        number = entry["number"]
        if number != entry["file"]:
            problems.append(f"{number} links to {entry['file']}")
        if number in seen:
            problems.append(f"{number} is repeated")
        elif number < previous:
            problems.append(f"{number} is after {previous}")
        seen.add(number)
        previous = number
    if not seen:
        problems.append("no ADR entries")
    return problems


def adr_line(number: str, file: str | None = None) -> str:
    base = "https://github.com/openpickleball/backend/blob/main/docs/adr"
    return f"- [ADR {number}]({base}/{file or number}-a-title.md): A sentence.\n"


@pytest.mark.parametrize("page", TRUST_PAGES)
def test_trust_page_exists(page: str) -> None:
    assert (DOCS / page).is_file()


def test_trust_pages_are_in_nav_in_order() -> None:
    nav = yaml.safe_load((REPO_ROOT / "mkdocs.yml").read_text())["nav"]
    sections = {title: value for item in nav for title, value in item.items()}
    assert TRUST_SECTION in sections
    pages = [path for item in sections[TRUST_SECTION] for path in item.values()]
    assert pages == TRUST_PAGES


@pytest.mark.parametrize("folder", ["docs", "diagrams", "overrides"])
def test_each_public_folder_is_scanned(folder: str) -> None:
    assert any(path.is_relative_to(REPO_ROOT / folder) for path in PUBLIC_FILES)


def test_scan_reads_subfolders(tmp_path: Path) -> None:
    names = ["docs/a.md", "diagrams/a.svg", "overrides/a.html"]
    names += ["docs/sub/b.md", "diagrams/sub/b.svg", "overrides/sub/b.html"]
    names += ["mkdocs.yml"]
    for name in names:
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.touch()
    assert public_files(tmp_path) == sorted(tmp_path / name for name in names)


@pytest.mark.parametrize("path", PUBLIC_FILES, ids=lambda p: p.name)
@pytest.mark.parametrize(
    "rule", [private_hosts, private_addresses, private_emails, unknown_codes]
)
def test_public_file_holds_nothing_private(
    path: Path, rule: Callable[[str], list[str]]
) -> None:
    assert rule(path.read_text()) == []


@pytest.mark.parametrize(
    ("rule", "planted"),
    [
        (private_hosts, "https://made-up.openpb.org/path"),
        (private_hosts, "deep.api.openpb.org"),
        (private_hosts, "https://xopenpb.org"),
        (private_hosts, "made_up.openpb.org"),
        (private_hosts, "app.openpb.org.example.com"),
        (private_addresses, "at 192.0.2.10."),
        (private_addresses, "postgres://made-up"),
        (private_addresses, "postgresql://made-up"),
        (private_addresses, "redis://made-up"),
        (private_addresses, "rediss://made-up"),
        (private_addresses, "valkey://made-up"),
        (private_addresses, "valkeys://made-up"),
        (private_addresses, "https://made-up.ondigitalocean.app"),
        (private_addresses, "https://made-up.digitaloceanspaces.com"),
        (private_emails, "[write](mailto:made-up@example.com)"),
        (private_emails, "made-up@openpb.org"),
        (unknown_codes, "player P-0000-0000"),
        (unknown_codes, "match M-0000-0000-0000"),
    ],
)
def test_rule_finds_planted_text(
    rule: Callable[[str], list[str]], planted: str
) -> None:
    assert len(rule(planted)) == 1


def test_rules_accept_public_text() -> None:
    text = "https://api.openpb.org, security@openpb.org, P-7K3M-QX9H, version 1.0.0."
    for rule in (private_hosts, private_addresses, private_emails, unknown_codes):
        assert rule(text) == []


def test_decisions_page_entries_are_well_formed() -> None:
    page = DOCS / "decisions.md"
    assert page.is_file()
    assert adr_entry_problems(page.read_text()) == []


@pytest.mark.parametrize(
    ("text", "problem"),
    [
        (adr_line("0001", file="0002"), "0001 links to 0002"),
        (adr_line("0002") + adr_line("0001"), "0001 is after 0002"),
        (adr_line("0001") + "## Next\n" + adr_line("0001"), "0001 is repeated"),
        (adr_line("0001") + "- ADR 0002: no link.\n", "not an ADR entry"),
        ("No list.\n", "no ADR entries"),
    ],
)
def test_entry_check_finds_planted_problem(text: str, problem: str) -> None:
    problems = adr_entry_problems(text)
    assert len(problems) == 1
    assert problems[0].startswith(problem)


def test_entry_order_restarts_at_each_heading() -> None:
    text = "## A\n" + adr_line("0005") + "## B\n" + adr_line("0001")
    assert adr_entry_problems(text) == []
