# SPDX-License-Identifier: Apache-2.0
"""A list in a diagram must not read as complete when the backend has more.

The desc is checked apart from the drawing, because it must stand alone.
"""

import xml.etree.ElementTree as ET

import pytest
from test_diagrams import DIAGRAMS, SVG_NS
from test_match_pages import page_parts

BACKEND_ADRS = "https://github.com/openpickleball/backend/blob/main/docs/adr/"
BULK_VOID_ADR = f"{BACKEND_ADRS}0032-submission-batches-and-bulk-void.md"
REVOCATION_ADR = f"{BACKEND_ADRS}0128-approved-apps-submit-matches-directly.md"


def drawing_and_desc(name: str) -> tuple[str, str]:
    root = ET.fromstring((DIAGRAMS / name).read_text())
    texts = ["".join(text.itertext()) for text in root.iter(f"{SVG_NS}text")]
    return " ".join(texts).lower(), root.findtext(f"{SVG_NS}desc", "").lower()


def status_moves() -> tuple[str, str]:
    """Return the page's line before its list of moves, and the text after it."""
    section = page_parts("match-to-rating.md")[1]["5-confirmation-and-dispute"]
    before, after = section.split("<strong>Recorded to pending", 1)
    exceptions = after.split("</ul>", 1)[1].split("The players settle", 1)[0]
    return before.rsplit("<p>", 1)[1], exceptions


@pytest.mark.parametrize(
    "words", ["usually", "a held match counts again", "cannot add", "if it counts"]
)
def test_replay_diagram_covers_every_kind_of_cause(words: str) -> None:
    drawing, desc = drawing_and_desc("live-and-replay.svg")
    assert words in drawing
    assert words in desc


def test_status_diagram_says_its_moves_are_the_usual_ones() -> None:
    drawing, desc = drawing_and_desc("match-statuses.svg")
    assert "usual" in drawing
    assert "usual" in desc


@pytest.mark.parametrize("exception", ["alone", "many matches at once", "revoke"])
def test_status_exceptions_are_named(exception: str) -> None:
    _, desc = drawing_and_desc("match-statuses.svg")
    assert exception in desc
    assert exception in status_moves()[1]


@pytest.mark.parametrize(
    "target", ["match-rules.md#confirmation", BULK_VOID_ADR, REVOCATION_ADR]
)
def test_status_exceptions_link_their_source(target: str) -> None:
    assert f'href="{target}"' in status_moves()[1]


def test_status_section_says_its_moves_are_the_usual_ones() -> None:
    assert "usual" in status_moves()[0]


def test_deletion_lists_are_only_the_main_things() -> None:
    drawing, desc = drawing_and_desc("account-deletion.svg")
    section = page_parts("privacy.md")[1]["deleting-an-account"]
    for text in (drawing, desc, section):
        assert "main things that go at once" in text
    for text in (drawing, desc):
        assert "these stay either way" not in text
    assert "main things that stay" in section


def test_architecture_lists_are_examples() -> None:
    drawing, desc = drawing_and_desc("architecture.svg")
    assert "ratings, and more" in drawing
    assert "ratings, and more" in desc
    assert "three services" not in desc
