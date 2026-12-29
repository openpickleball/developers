# SPDX-License-Identifier: Apache-2.0
"""Text inside a box keeps 10 units clear of both sides, for wider fonts."""

import xml.etree.ElementTree as ET

import pytest
from test_diagrams import DIAGRAMS, EXPECTED, SVG_NS

ROOM = 10.0
# Character widths of Helvetica and Arial, in thousandths of the font size.
REGULAR = {
    "ijl": 222,
    " ,.:;/ftI": 278,
    "()-r": 333,
    '"': 355,
    "ckJsvxyz": 500,
    "FTZ": 611,
    "ABEKPSVXY": 667,
    "CDHNRUw": 722,
    "GOQ": 778,
    "mM": 833,
    "W": 944,
}
BOLD = {
    " ,./ijlI": 278,
    "():-ft": 333,
    "r": 389,
    '"': 474,
    "z": 500,
    "aceksvxyJ0123456789_": 556,
    "EPSVXY": 667,
    "ABCDHKNRU": 722,
    "wGOQ": 778,
    "M": 833,
    "m": 889,
    "W": 944,
}


def text_width(text: str, *, name: bool, bold: bool) -> float:
    table, usual = (BOLD, 611) if bold else (REGULAR, 556)
    widths = {char: width for chars, width in table.items() for char in chars}
    size = 14 if name else 13
    return sum(widths.get(char, usual) for char in text) * size / 1000


def element_width(element: ET.Element) -> float:
    name = element.get("class") == "od-name"
    width = text_width(element.text or "", name=name, bold=name)
    for span in element:
        width += text_width(span.text or "", name=False, bold=True)
        width += text_width(span.tail or "", name=False, bold=False)
    return width


@pytest.mark.parametrize("name", EXPECTED)
def test_boxed_text_has_room_on_both_sides(name: str) -> None:
    root = ET.fromstring((DIAGRAMS / name).read_text())
    boxes = [
        tuple(float(rect.get(k, "")) for k in ("x", "y", "width", "height"))
        for rect in root.iter(f"{SVG_NS}rect")
    ]
    tight = []
    checked = 0
    for element in root.iter(f"{SVG_NS}text"):
        if element.get("class") == "od-label":
            continue
        width = element_width(element)
        middle = element.get("text-anchor") == "middle"
        left = float(element.get("x", "")) - (width / 2 if middle else 0)
        x, y = left + width / 2, float(element.get("y", ""))
        around = [b for b in boxes if b[0] < x < b[0] + b[2] and b[1] < y < b[1] + b[3]]
        if not around:
            continue
        checked += 1
        box_left, _, box_width, _ = min(around, key=lambda box: box[2])
        room = min(left - box_left, box_left + box_width - left - width)
        if room < ROOM:
            tight.append(f"{''.join(element.itertext())}: {room:.1f}")
    assert checked
    assert tight == []
