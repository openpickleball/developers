# SPDX-License-Identifier: Apache-2.0
"""Tests that the site says what the pilot means, and never the old rules.

Confirmed matches carry over, pilot ratings can change, no reset erases the
record, and "provisional" is only the name of an API field. The label rule and
the reset rule also run on planted bad strings, so they cannot pass by matching
nothing.
"""

import re
from collections.abc import Callable
from pathlib import Path

import pytest
from test_public_pages import DOCS, PUBLIC_FILES, REPO_ROOT

NOTICE = (
    "No official OPEN rating is live. Pilot ratings are unofficial and can change. "
    "Confirmed matches recorded in the pilot carry over and count toward official "
    "ratings."
)
PILOT_NOTICE_LINK = "https://github.com/openpickleball/.github/blob/main/PILOT.md"
README = REPO_ROOT / "README.md"
SCANNED_FILES = [*PUBLIC_FILES, README]

ANNOUNCE = re.compile(r"{% block announce %}(.*?){% endblock %}", re.DOTALL)
FENCED_CODE = re.compile(r"^ *```.*?^ *```", re.DOTALL | re.MULTILINE)
INLINE_CODE = re.compile(r"`[^`\n]+`")
LINK_TARGET = re.compile(r"\]\([^)\n]*\)")
PROVISIONAL = re.compile(r"\bprovisional", re.IGNORECASE)
PILOT = re.compile(r"\bpilot", re.IGNORECASE)
RESET = re.compile(
    r"\b(?:eras(?:e[sd]?|ing|ure)|reset(?:s|ting)?|recreat(?:e[sd]?|ing)"
    r"|wip(?:e[sd]?|ing))\b"
    # Deleting accounts or matches is ambiguous, so review checks that wording.
    r"|\bdelet(?:e[sd]?|ing) (?:everything|(?:the|its) database)\b"
    r"|\b(?:everything|database)\b[^.,;]*\bdeleted\b",
    re.IGNORECASE,
)
OTHER_RESET = re.compile(
    r"\b(?:password|rating) resets?\b|\breset (?:a|the|their|your) password\b",
    re.IGNORECASE,
)
CANCELLED = re.compile(r"\bcancelled\b", re.IGNORECASE)
SENTENCE_END = re.compile(r"(?<=[.!?])\s+")


def provisional_labels(text: str) -> list[str]:
    """Lines that use the word outside code. A link's target is not prose."""
    prose = LINK_TARGET.sub("]", INLINE_CODE.sub("", FENCED_CODE.sub("", text)))
    return [line for line in prose.splitlines() if PROVISIONAL.search(line)]


def pilot_resets(text: str) -> list[str]:
    """Sentences, on a line about the pilot, of a reset not said to be cancelled."""
    prose = OTHER_RESET.sub("", LINK_TARGET.sub("]", text))
    return [
        sentence
        for line in prose.splitlines()
        if PILOT.search(line)
        for sentence in SENTENCE_END.split(line)
        if RESET.search(sentence) and not CANCELLED.search(sentence)
    ]


def assert_explains_the_pilot(text: str) -> None:
    lowered = text.lower()
    for phrase in ("confirmed", "carry over", "can change"):
        assert phrase in lowered
    assert PILOT_NOTICE_LINK in text


def test_announcement_is_the_notice() -> None:
    block = ANNOUNCE.search((REPO_ROOT / "overrides" / "main.html").read_text())
    assert block is not None
    assert block[1].strip() == NOTICE


def test_readme_quotes_the_notice() -> None:
    assert NOTICE in README.read_text()


@pytest.mark.parametrize("path", SCANNED_FILES, ids=lambda p: p.name)
@pytest.mark.parametrize("rule", [provisional_labels, pilot_resets])
def test_file_follows_the_wording_rules(
    path: Path, rule: Callable[[str], list[str]]
) -> None:
    assert rule(path.read_text()) == []


@pytest.mark.parametrize(
    ("rule", "planted"),
    [
        (
            provisional_labels,
            (
                "An app may show them to players only as provisional ratings: never "
                "called OPEN ratings, with reliability beside each one."
            ),
        ),
        (provisional_labels, "Provisional ratings are shown."),
        (provisional_labels, "The `provisional` field marks a provisional rating."),
        (provisional_labels, '<text class="od-text">(provisional)</text>'),
        (
            pilot_resets,
            (
                "Audit events are kept for good, except that one reset before the pilot "
                "opens erases everything recorded before it."
            ),
        ),
        (
            pilot_resets,
            (
                "- [ADR 0152](https://example.org/0152.md): Before the pilot opens, OPEN "
                "will recreate its database once and erase everything recorded so far, "
                "except the list of OPEN Codes already issued."
            ),
        ),
        (pilot_resets, "The pilot opens soon. Records are erased first."),
        (pilot_resets, "Before the pilot opens, OPEN will wipe the database."),
        (
            pilot_resets,
            "Before the pilot opens, everything recorded so far is deleted.",
        ),
        (pilot_resets, "Before the pilot opens, OPEN will delete the database."),
        (pilot_resets, "The pilot fee was cancelled. A reset erases every match."),
    ],
)
def test_rule_finds_planted_text(
    rule: Callable[[str], list[str]], planted: str
) -> None:
    assert len(rule(planted)) == 1


@pytest.mark.parametrize(
    ("rule", "text"),
    [
        (provisional_labels, "The API's `provisional` field is `true`."),
        (provisional_labels, '```json\n{"provisional": true}\n```\n'),
        (provisional_labels, "[ADR 0167](https://example.org/no-provisional-label.md)"),
        (pilot_resets, "In the pilot, a player can reset a password."),
        (pilot_resets, "The pilot sells nothing, including a rating reset."),
        (pilot_resets, "A reset before the pilot was cancelled."),
        (pilot_resets, "Pilot ratings count recreational matches."),
        (pilot_resets, "A player in the pilot can delete their account."),
        (pilot_resets, "In the pilot, a deleted account keeps its matches."),
        (
            pilot_resets,
            (
                "Confirmed matches recorded in the pilot stay even after an account is "
                "deleted."
            ),
        ),
        (
            pilot_resets,
            "A player in the pilot can delete all their personal details.",
        ),
        (pilot_resets, "[The pilot](https://example.org/pilot-reset.md) is small."),
    ],
)
def test_rule_accepts_good_text(rule: Callable[[str], list[str]], text: str) -> None:
    assert rule(text) == []


def test_home_explains_the_pilot_before_the_status() -> None:
    before_status, status, _ = (
        (DOCS / "index.md").read_text().partition("\n## Current status\n")
    )
    assert status
    _, heading, section = before_status.partition("\n## The pilot\n")
    assert heading
    assert_explains_the_pilot(section)
    assert re.search(r"\b20\d\d\b", section) is None


def test_glossary_explains_the_pilot() -> None:
    lines = (DOCS / "glossary.md").read_text().splitlines()
    entries = [line for line in lines if line.startswith("- **Pilot**:")]
    assert len(entries) == 1
    assert_explains_the_pilot(entries[0])
