# SPDX-License-Identifier: Apache-2.0
"""Arrow labels must say which arrow a condition is for, and must have room.

Fonts differ between systems, so a label must fit when its text is 8% wider.
"""

import xml.etree.ElementTree as ET

import pytest
from test_diagrams import DIAGRAMS, EXPECTED, SVG_NS, drawn_texts

# A label's average character width in units, measured in the site's font.
CHARACTER = 0.46 * 12.5
WIDER = 1.08
ROOM = 3.0


def span(label: ET.Element) -> tuple[float, float]:
    """Return a label's estimated left and right edges, with wider text."""
    x = float(label.get("x", ""))
    width = len("".join(label.itertext())) * CHARACTER * WIDER
    shift = {"middle": width / 2, "end": width}.get(label.get("text-anchor", ""), 0)
    return x - shift, x - shift + width


@pytest.mark.parametrize("name", EXPECTED)
def test_wider_label_keeps_clear_of_upright_arrows(name: str) -> None:
    root = ET.fromstring((DIAGRAMS / name).read_text())
    tight = []
    for label in root.iter(f"{SVG_NS}text"):
        if label.get("class") != "od-label":
            continue
        y = float(label.get("y", ""))
        left, right = span(label)
        for line in root.iter(f"{SVG_NS}line"):
            x1, y1, x2, y2 = (float(line.get(k, "")) for k in ("x1", "y1", "x2", "y2"))
            beside = x1 == x2 and min(y1, y2) <= y and y - 10 <= max(y1, y2)
            if beside and left - ROOM < x1 < right + ROOM:
                tight.append(f"{label.text} at the arrow x={x1}")
    assert tight == []


def test_only_a_withdrawn_dispute_depends_on_the_earlier_status() -> None:
    root = ET.fromstring((DIAGRAMS / "match-statuses.svg").read_text())
    labels = " ".join(drawn_texts(root, "od-label"))
    assert labels.index("if confirmed before") < labels.index("score stands")
