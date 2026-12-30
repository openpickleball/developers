# SPDX-License-Identifier: Apache-2.0
"""Tests that the worked example on match-to-rating.md is what the engine gives.

A new engine version fails these tests, because the page names the version.
Update the page only when the backend uses that version. The tests check the
numbers, not whether the explanation around them is true: compare that with
the engine's docs/model.md.
"""

import re
from decimal import Decimal
from importlib.metadata import version

import pytest
from test_match_pages import page_parts
from test_public_pages import DOCS, MADE_UP_CODES, REPO_ROOT, unknown_codes
from worked_example import Example, main, work_out

HEADING = "## A worked example\n"
SCRIPT = "scripts/worked_example.py"
SCRIPT_URL = f"https://github.com/openpickleball/developers/blob/main/{SCRIPT}"
CODE_SPAN = re.compile(r"`([^`\n]+)`")


@pytest.fixture(scope="module")
def example() -> Example:
    return work_out()


@pytest.fixture(scope="module")
def section() -> str:
    """The section's Markdown, without its heading."""
    _, found, rest = (DOCS / "match-to-rating.md").read_text().partition(HEADING)
    assert found, "match-to-rating.md has no worked example"
    return rest.partition("\n## ")[0]


def table_rows(section: str) -> list[list[str]]:
    """The cells of each table row, without the heading row and the rule."""
    lines = [line for line in section.splitlines() if line.startswith("|")]
    return [[cell.strip() for cell in line.strip("|").split("|")] for line in lines][2:]


def test_table_is_what_the_engine_gives(section: str, example: Example) -> None:
    assert table_rows(section) == [
        [
            player.name,
            f"`{player.open_code}`",
            f"{player.before:.2f}",
            f"{player.change:+.2f}",
            f"{player.after:.2f}",
        ]
        for player in example.players
    ]


def test_each_change_is_after_minus_before(section: str) -> None:
    rows = table_rows(section)
    assert len(rows) == 4
    for _, _, before, change, after in rows:
        assert Decimal(after) - Decimal(before) == Decimal(change)


def test_section_states_the_match(section: str, example: Example) -> None:
    ana, *others = example.players
    lost, won = example.score
    assert ana.matches_before == 0
    assert f"Ana is new and starts at {ana.before:.1f}." in section
    [matches] = {player.matches_before for player in others}
    assert f"The others have each played {matches} matches." in section
    assert f"Ana and Ben lose one game to Cleo and Dev, {lost}-{won}." in section


def test_section_states_the_team_ratings(section: str, example: Example) -> None:
    assert (
        f"Ana and Ben's is {example.losers_rating:.2f}, "
        f"and Cleo and Dev's is {example.winners_rating:.2f}."
    ) in section


def test_section_states_the_expected_share(section: str, example: Example) -> None:
    total = sum(example.score)
    assert (
        f"it expects Ana and Ben to win about {example.expected_share:.0%} of the "
        f"points. That is about {example.expected_share * total:.0f} of the "
        f"{total} points played."
    ) in section


def test_section_states_the_actual_share(section: str, example: Example) -> None:
    assert (
        f"Ana and Ben won {example.score[0]} of the {sum(example.score)} points, "
        f"which is {example.actual_share:.0%}."
    ) in section


def test_section_names_the_engine_and_the_parameter_set(
    section: str, example: Example
) -> None:
    assert example.engine_version == version("openpickleball-engine")
    assert f"rating engine, version {example.engine_version}, " in section
    assert example.parameter_set == "v2"
    assert f"the parameter set `{example.parameter_set}`" in section


def test_section_says_what_the_numbers_are_not(section: str) -> None:
    assert "are made up, and so are their matches" in section
    assert "The numbers show how pilot ratings move." in section
    assert "They are not OPEN ratings." in section


def test_section_says_that_the_engine_does_not_round(section: str) -> None:
    # The table's 3.00 and 2.85 average to 2.93, but the team's rating is 2.92.
    assert (
        "The engine works with unrounded ratings, so a figure you work out from "
        "the table can differ in the last digit."
    ) in section


def test_example_shows_what_the_steps_say(example: Example) -> None:
    ana, ben, cleo, dev = example.players
    assert example.score[0] < example.score[1]
    assert min(ana.change, ben.change) > 0 > max(cleo.change, dev.change)
    for other in (ben, cleo, dev):
        assert ana.change / abs(other.change) == pytest.approx(2, abs=0.25)


def test_codes_are_the_made_up_ones(example: Example) -> None:
    assert {player.open_code for player in example.players} == MADE_UP_CODES
    assert unknown_codes((REPO_ROOT / SCRIPT).read_text()) == []


def test_section_has_no_other_code(section: str, example: Example) -> None:
    assert set(CODE_SPAN.findall(section)) == MADE_UP_CODES | {example.parameter_set}


def test_section_links_the_script(section: str) -> None:
    assert f"]({SCRIPT_URL})" in section


def test_section_is_second_and_the_summary_links_it() -> None:
    _, sections = page_parts("match-to-rating.md")
    assert list(sections)[:2] == ["in-short", "a-worked-example"]
    assert 'href="#a-worked-example"' in sections["in-short"]


def test_script_prints_the_figures_on_the_page(
    section: str, example: Example, capsys: pytest.CaptureFixture[str]
) -> None:
    main()
    printed = capsys.readouterr().out
    lines = [line.split() for line in printed.splitlines()]
    for name, code, *figures in table_rows(section):
        assert [name, code.strip("`"), *figures] in lines
    for figure in (
        example.engine_version,
        example.parameter_set,
        f"{example.losers_rating:.2f}",
        f"{example.winners_rating:.2f}",
        f"{example.expected_share:.0%}",
        f"{example.actual_share:.0%}",
    ):
        assert figure in printed
