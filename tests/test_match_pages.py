# SPDX-License-Identifier: Apache-2.0
"""Tests that the match pages keep their anchors, labels, and plain summary.

Other sites and pages link to the sections of match-to-rating.md, so its
anchors must stay. The exact rules are on match-rules.md.
"""

import re

import pytest
from check_docs import Renderer
from test_pilot_wording import PILOT_NOTICE_LINK
from test_public_pages import DOCS, REPO_ROOT

NUMBERED_ANCHORS = [
    "1-submission",
    "2-permission-check",
    "3-validation",
    "4-duplicate-detection",
    "5-confirmation-and-dispute",
    "6-the-append-only-ledger-and-corrections",
    "7-engine-adapter",
    "8-how-the-engine-moves-a-rating",
    "9-live-updates",
    "10-replay-with-provenance",
    "11-serving-ratings",
]
OTHER_ANCHORS = [
    "starting-ratings",
    "reliability-and-established-ratings",
    "evaluation",
    "closed-groups",
    "guarding-against-gamed-ratings",
    "known-limitations",
]
SECTION = re.compile(r'<h2 id="([^"]+)">')
LABEL = re.compile(r"<strong>(?:Implemented|Planned|Deferred)</strong>")


def page_parts(name: str) -> tuple[str, dict[str, str]]:
    """Return a page's HTML before its first section, and each section's by anchor."""
    path = DOCS / name
    assert path.is_file(), f"docs/{name} does not exist"
    html, _ = Renderer.from_config(REPO_ROOT / "mkdocs.yml").render(path.read_text())
    opening, *rest = SECTION.split(html)
    return opening, dict(zip(rest[::2], rest[1::2], strict=True))


@pytest.fixture(scope="module")
def sections() -> dict[str, str]:
    return page_parts("match-to-rating.md")[1]


@pytest.mark.parametrize("anchor", [*NUMBERED_ANCHORS, *OTHER_ANCHORS])
def test_old_anchor_is_a_top_level_section(
    sections: dict[str, str], anchor: str
) -> None:
    assert anchor in sections


@pytest.mark.parametrize("anchor", NUMBERED_ANCHORS)
def test_step_has_a_status_label(sections: dict[str, str], anchor: str) -> None:
    assert LABEL.search(sections[anchor])


def test_exact_rules_have_a_status_label_before_the_first_section() -> None:
    opening, _ = page_parts("match-rules.md")
    assert LABEL.search(opening)


def test_page_opens_with_the_summary(sections: dict[str, str]) -> None:
    assert next(iter(sections)) == "in-short"


@pytest.mark.parametrize(
    "target",
    ["#known-limitations", "match-rules.md", "glossary.md", PILOT_NOTICE_LINK],
)
def test_summary_links(sections: dict[str, str], target: str) -> None:
    assert f'href="{target}"' in sections.get("in-short", "")


def test_summary_has_no_code(sections: dict[str, str]) -> None:
    assert "in-short" in sections
    assert "<code" not in sections["in-short"]


@pytest.mark.parametrize("source", ["page", "desc"])
def test_organizer_confirms_alone_only_what_a_player_reported(
    sections: dict[str, str], source: str
) -> None:
    # The backend refuses an organizer's leftover trial matches, even after
    # the trial, so neither text may promise its own pending event matches.
    if source == "page":
        text = sections["5-confirmation-and-dispute"]
        start, end = "<p>There are exceptions", "</li>"
    else:
        text = (REPO_ROOT / "diagrams" / "match-statuses.svg").read_text()
        start, end = "There are exceptions", "a moderator"
    rule = text.split(start, 1)[1].split(end, 1)[0]
    assert "alone" in rule
    assert "its own event" not in rule
    assert "report" in rule
    assert "sending the same match" in rule
