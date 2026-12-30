# SPDX-License-Identifier: Apache-2.0
"""Tests that the pages describe parameter set v2, the one the backend loads.

They check that the needed statements are there and the old ones are gone. They
can't check that the statements are true: compare them with the engine's
PARAMETERS.md and the backend's ADR 0170 and ADR 0178.
"""

import pytest
from test_public_pages import DOCS

NEEDED = [
    # The backend pins engine 1.2.0 and loads v2.
    (
        "match-to-rating.md",
        "It pins 1.2.0 and loads the engine's published parameter set `v2`",
    ),
    ("architecture.md", "loads the engine's published parameter set `v2`"),
    ("architecture.md", "It pins 1.2.0"),
    ("index.md", 'Config.published("v2")'),
    ("glossary.md", "such as `v2`, the one OPEN uses"),
    # A new player starts at 3.0.
    ("match-to-rating.md", "Every player starts at 3.0 in singles and doubles"),
    ("glossary.md", "a new Player starts at 3.0"),
    ("glossary.md", "It is 3.0 in singles and doubles"),
    # What a one-point gap means, and where that holds.
    ("match-to-rating.md", "a side-out game of about 11-4"),
    ("match-to-rating.md", '"one point means about 11-4" holds only from 2.5 up'),
    # The engine's own range, and the shown rating.
    ("match-to-rating.md", "0.0 and 8.0 under `v2`"),
    ("match-to-rating.md", "OPEN never sends a rating below 2.0"),
    ("glossary.md", "**Shown Rating**"),
    # A change of units, not of accuracy.
    ("match-to-rating.md", "`v2` is `v1` in other units, not a more accurate set"),
    ("match-to-rating.md", "never compare a `v1` rating with a `v2` rating"),
    ("index.md", "Neither is shown to predict better"),
    ("glossary.md", "such as `v1` and `v2`, are not comparable"),
    ("decisions.md", "never compares a `v1` rating with a `v2` one"),
]
OLD = [
    ("match-to-rating.md", "parameter set `v1`, so the pilot ratings"),
    ("match-to-rating.md", 'Config.published("v1")'),
    ("match-to-rating.md", "default rating, 3.5"),
    ("match-to-rating.md", "The backend runs 1.1.0"),
    ("match-to-rating.md", "2.0 to 8.0 range"),
    ("architecture.md", "It pins 1.1.0"),
    ("index.md", 'Config.published("v1")'),
]


@pytest.mark.parametrize(("page", "statement"), NEEDED)
def test_page_has_the_statement(page: str, statement: str) -> None:
    assert statement in (DOCS / page).read_text()


@pytest.mark.parametrize(("page", "statement"), OLD)
def test_page_lost_the_old_statement(page: str, statement: str) -> None:
    assert statement not in (DOCS / page).read_text()


def test_decisions_do_not_call_the_shown_rating_unbuilt() -> None:
    lines = (DOCS / "decisions.md").read_text().splitlines()
    [line] = [line for line in lines if line.startswith("- [ADR 0170]")]
    assert "nothing in it is built yet" not in line
