# SPDX-License-Identifier: Apache-2.0
"""Tests that the Contributing page leads a newcomer from a repository to a pull request."""

import re

from test_public_pages import DOCS

PAGE = (DOCS / "contributing.md").read_text()
GITHUB = "https://github.com/openpickleball"
STEPS = ["Choose a repository", "Set it up", "Find an issue", "Open a pull request"]
# Each table row's label, which is also its section's heading, and its repository.
REPOSITORIES = {
    "Backend": "backend",
    "Engine": "engine",
    "Frontend": "frontend",
    "Rating spec": "rating-spec",
    "Evaluation": "evaluation",
    "Partner docs": "partner-docs",
    "Clients": "clients",
    "Status": "status",
    "This site": "developers",
    "Brand assets": "brand-assets",
    "Organization files": ".github",
}

SECTION = re.compile(r"^## (.+)\n((?:(?!## ).*\n?)*)", re.MULTILINE)
STEP = re.compile(r"^\d+\. \*\*(.+?)\.\*\*", re.MULTILINE)
ROW = re.compile(r"^\| \[(.+?)\]\(#(.+?)\) \| \S.* \| \S.* \|$", re.MULTILINE)
REPOSITORY_LINK = re.compile(r"\[openpickleball/([\w.-]+)\]\(" + GITHUB + r"/\1\)")
PIP_ROUTE = re.compile(r"\bpip\b|\bvenv\b")

SECTIONS = {heading: body.strip() for heading, body in SECTION.findall(PAGE)}


def section(heading: str) -> str:
    assert heading in SECTIONS, f"no section named {heading}"
    return SECTIONS[heading]


def test_page_opens_with_the_path_in_order() -> None:
    assert next(iter(SECTIONS)) == "Your first contribution"
    assert STEP.findall(section("Your first contribution")) == STEPS


def test_setup_step_starts_with_a_fork() -> None:
    steps = section("Your first contribution").splitlines()
    setup = [line for line in steps if "**Set it up.**" in line]
    assert len(setup) == 1
    assert "clone your fork" in setup[0]


def test_table_links_each_repository_to_its_section() -> None:
    rows = ROW.findall(section("Choose a repository"))
    assert rows == [(name, name.lower().replace(" ", "-")) for name in REPOSITORIES]


def test_each_repository_has_a_section_in_table_order() -> None:
    subjects = {
        heading: link[1]
        for heading, body in SECTIONS.items()
        if (link := REPOSITORY_LINK.match(body))
    }
    assert list(subjects.items()) == list(REPOSITORIES.items())


def test_page_links_the_issue_search_and_discussions() -> None:
    path = section("Your first contribution")
    assert (
        "(https://github.com/search?q=org%3Aopenpickleball"
        "+label%3A%22good+first+issue%22+is%3Aopen+is%3Aissue&type=issues)"
    ) in path
    assert f"({GITHUB}/.github/discussions)" in path


def test_rules_link_the_ai_assisted_contributions_rules() -> None:
    assert (
        f"({GITHUB}/.github/blob/main/CONTRIBUTING.md#ai-assisted-contributions)"
        in section("Rules for every repository")
    )


def test_backend_suggests_one_app_before_the_full_suite() -> None:
    commands = re.findall(r"uv run pytest[^`\n]*", section("Backend"))
    assert commands[0] == "uv run pytest --no-cov apps/accounts"
    assert "uv run pytest" in commands[1:]


def test_engine_shows_the_uv_route_first() -> None:
    before_uv, uv, after_uv = section("Engine").partition("uv sync")
    assert uv
    assert PIP_ROUTE.search(before_uv) is None
    assert "python3-venv" in after_uv
