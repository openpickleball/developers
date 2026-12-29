# SPDX-License-Identifier: Apache-2.0
"""Tests for scripts/llms_text.py, and for the files for language models in a real build."""

import runpy
import shutil
from collections.abc import Callable
from pathlib import Path

import pytest
from test_public_pages import REPO_ROOT

Preprocess = Callable[[str, str], str]

SVG = "<figure><svg><title>{title}</title><desc>{desc}</desc><path d='M0'/></svg></figure>"


def load_preprocess(root: Path, override: str) -> Preprocess:
    """Load the script the way Zensical does, from a made-up repository."""
    for folder in ("scripts", "overrides"):
        (root / folder).mkdir()
    script = shutil.copy(REPO_ROOT / "scripts" / "llms_text.py", root / "scripts")
    (root / "mkdocs.yml").write_text("site_url: https://example.org/\n")
    (root / "overrides" / "main.html").write_text(override)
    return runpy.run_path(str(script))["preprocess"]


@pytest.fixture
def preprocess(tmp_path: Path) -> Preprocess:
    override = "{% block announce %}\n  A notice.\n{% endblock %}\n"
    return load_preprocess(tmp_path, override)


@pytest.mark.parametrize(
    ("output", "url"),
    [
        ("index.md", "https://example.org/"),
        ("stack/index.md", "https://example.org/stack/"),
    ],
)
def test_page_starts_with_the_notice_and_its_address(
    preprocess: Preprocess, output: str, url: str
) -> None:
    start = f"<p>A notice.</p>\n<p>Page: {url}</p>\n"
    assert preprocess("<h1>A page</h1>", output) == start + "<h1>A page</h1>"


def test_diagram_becomes_its_title_and_desc(preprocess: Preprocess) -> None:
    svg = SVG.format(title="Q &amp; A", desc="One &lt; two,\n  &amp; three.")
    page = preprocess(f"<p>Before</p>{svg}<p>After</p>", "index.md")
    assert page.endswith(
        "<p>Before</p><figure><p><strong>Diagram: Q &amp; A</strong></p>\n"
        "<p>One &lt; two, &amp; three.</p></figure><p>After</p>"
    )


@pytest.mark.parametrize(
    ("page", "message"),
    [
        (SVG.format(title="A", desc=" "), "no desc"),
        (SVG.format(title="", desc="B"), "no title"),
        ("<svg><title>A</title></svg>", "no desc"),
        ("<svg><title>A</title><desc>B</desc>", "not replaced"),
    ],
    ids=["empty-desc", "empty-title", "missing-desc", "unclosed"],
)
def test_diagram_that_would_be_lost_stops_the_build(
    preprocess: Preprocess, page: str, message: str
) -> None:
    with pytest.raises(ValueError, match=message):
        preprocess(page, "index.md")


def test_missing_notice_stops_the_build(tmp_path: Path) -> None:
    preprocess = load_preprocess(tmp_path, '{% extends "base.html" %}\n')
    with pytest.raises(ValueError, match="announce"):
        preprocess("<h1>A page</h1>", "index.md")
