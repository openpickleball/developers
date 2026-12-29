# SPDX-License-Identifier: Apache-2.0
"""The text of a page must say what its diagram draws."""

import re
import xml.etree.ElementTree as ET

import pytest
from check_docs import FRONT_MATTER
from test_diagrams import DIAGRAMS, DOCS, EXPECTED, drawn_texts

FIGURE = re.compile(r"<figure\b.*?</figure>", re.DOTALL)
# Names the page gives in other words, and those words. Most are a heading,
# a question, or a verb in the drawing that is part of a sentence on the page.
SAME_MEANING = {
    "a player deletes their account": "a player can delete their account",
    "does a match or rating": "whether a match or rating needs it",
    "depend on the profile?": "depends on the profile",
    "some things stay either way": "stay in every case",
    "frontend web app": "is the full web app",
    "partner integrations": "other platforms",
    "backend (django)": "it is a django project",
    "engine (python package)": "rating engine, a python package",
    "usually, one of these happens:": "a replay usually runs when",
    "validate": "validation",
    "confirm or dispute": "confirmation and dispute",
    "what do you want to work on?": "what you want to work on",
}


def page_text(diagram: str) -> str:
    """Return the text of the page that shows the diagram, without its figures."""
    snippet = f'--8<-- "{diagram}"'
    page = next(p for p in DOCS.rglob("*.md") if snippet in p.read_text())
    prose = FIGURE.sub("", FRONT_MATTER.sub("", page.read_text()))
    text = re.sub(r"[*`]", "", prose)
    return " ".join(text.lower().split())


@pytest.mark.parametrize("diagram", EXPECTED)
def test_page_says_every_name_its_diagram_draws(diagram: str) -> None:
    root = ET.fromstring((DIAGRAMS / diagram).read_text())
    names = drawn_texts(root, "od-name") + drawn_texts(root, "od-strong")
    text = page_text(diagram)
    wanted = [SAME_MEANING.get(name.lower(), name.lower()) for name in names]
    assert [words for words in wanted if words not in text] == []


@pytest.mark.parametrize(
    ("diagram", "words"),
    [
        ("architecture.svg", "the admin"),
        ("live-and-replay.svg", "held match counts again"),
        ("live-and-replay.svg", "cannot add a match"),
        ("live-and-replay.svg", "in date order"),
        ("repositories.svg", "rating spec, engine, and evaluation"),
    ],
)
def test_page_says_what_a_box_holds(diagram: str, words: str) -> None:
    assert words in page_text(diagram)
