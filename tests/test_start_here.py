# SPDX-License-Identifier: Apache-2.0
"""Tests for the paths on Home and the plain summaries on the long pages."""

import re

import pytest
from check_docs import FRONT_MATTER
from test_public_pages import DOCS

ORG = "https://github.com/openpickleball"
PATH_LINKS = {
    "Contribute": [
        "contributing.md#choose-a-repository",
        "architecture.md",
        "contributing.md#your-first-contribution",
        (
            "https://github.com/search?q=org%3Aopenpickleball+label%3A%22good+first+issue%22"
            "+is%3Aopen+is%3Aissue&type=issues"
        ),
        f"{ORG}/.github/discussions",
    ],
    "Check the method": [
        "match-to-rating.md",
        "match-to-rating.md#known-limitations",
        f"{ORG}/evaluation",
        f"{ORG}/rating-spec",
    ],
    "Review OPEN for a platform": [
        "security.md",
        "privacy.md",
        "operations.md",
        "https://partner.openpb.org",
        "https://partner.openpb.org/guides/sandbox/",
        "https://api.openpb.org/api/v1/docs",
        f"{ORG}/clients",
    ],
    "Take part as an organizer, a volunteer, or a board member": [
        f"{ORG}/.github/blob/main/CHARTER.md",
        "#the-pilot",
        f"{ORG}/.github/blob/main/PILOT.md#how-leagues-and-partners-join",
        f"{ORG}/.github/blob/main/CONTRIBUTING.md#ways-to-help",
        f"{ORG}/.github/blob/main/GOVERNANCE.md#selecting-and-removing-members",
    ],
}
IN_SHORT = "**In short:**"
IN_SHORT_PAGES = ["security.md", "privacy.md", "operations.md", "decisions.md"]
SUMMARY_PAGES = ["architecture.md", *IN_SHORT_PAGES]
PARTS = ["web app", "backend", "engine", "rating spec", "status page"]

LINK = re.compile(r"\]\(([^)\s]+)\)")
SENTENCE_END = re.compile(r"[.!?](?=\s|$)")


def sections(text: str, level: int) -> dict[str, str]:
    """Each heading of one level, in page order, with the text up to the next."""
    parts = re.split(rf"^{'#' * level} (.+)$", text, flags=re.MULTILINE)
    return dict(zip(parts[1::2], parts[2::2], strict=True))


def start_here() -> str:
    home = sections((DOCS / "index.md").read_text(), 2)
    assert "Start here" in home
    return home["Start here"]


def paragraphs_before_first_section(page: str) -> list[str]:
    text = FRONT_MATTER.sub("", (DOCS / page).read_text())
    intro = re.split(r"^## ", text, flags=re.MULTILINE)[0]
    return [part for part in intro.split("\n\n") if part and not part.startswith("#")]


def test_start_here_comes_just_before_the_pilot() -> None:
    headings = list(sections((DOCS / "index.md").read_text(), 2))
    assert headings[:2] == ["Start here", "The pilot"]


def test_start_here_has_one_path_for_each_reader() -> None:
    assert list(sections(start_here(), 3)) == list(PATH_LINKS)


@pytest.mark.parametrize("path", PATH_LINKS)
def test_path_has_its_links_in_order(path: str) -> None:
    paths = sections(start_here(), 3)
    assert path in paths
    assert LINK.findall(paths[path]) == PATH_LINKS[path]


def test_researcher_path_says_no_official_spec_exists() -> None:
    paths = sections(start_here(), 3)
    assert "No official version exists yet." in paths["Check the method"]


@pytest.mark.parametrize("page", SUMMARY_PAGES)
def test_page_opens_with_a_few_sentences(page: str) -> None:
    intro = " ".join(paragraphs_before_first_section(page))
    assert len(SENTENCE_END.findall(intro)) >= 3


@pytest.mark.parametrize("page", IN_SHORT_PAGES)
def test_page_has_one_plain_summary(page: str) -> None:
    summaries = [
        paragraph
        for paragraph in paragraphs_before_first_section(page)
        if paragraph.startswith(IN_SHORT)
    ]
    assert len(summaries) == 1
    assert len(SENTENCE_END.findall(summaries[0])) >= 3


@pytest.mark.parametrize("part", PARTS)
def test_architecture_opens_by_naming_each_part(part: str) -> None:
    assert part in " ".join(paragraphs_before_first_section("architecture.md"))


def test_site_says_once_that_open_need_not_be_the_only_rating_system() -> None:
    pages = [path.read_text() for path in sorted(DOCS.rglob("*.md"))]
    assert sum(page.count("only rating system") for page in pages) == 1
