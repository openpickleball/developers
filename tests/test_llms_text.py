# SPDX-License-Identifier: Apache-2.0
"""Tests for scripts/llms_text.py, and for the files for language models in a real build."""

import html
import re
import runpy
import shutil
import xml.etree.ElementTree as ET
from collections.abc import Callable
from html.parser import HTMLParser
from pathlib import Path

import pytest
import yaml
from check_docs import Renderer, page_description
from test_contributing import REPOSITORIES
from test_pilot_wording import ANNOUNCE
from test_public_pages import DOCS, REPO_ROOT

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


CONFIG = REPO_ROOT / "mkdocs.yml"
SITE_URL = yaml.safe_load(CONFIG.read_text())["site_url"]
LLMS_ENTRY = re.compile(r"^- \[(.+)\]\(<(.+)>\): (.+)$", re.MULTILINE)
META_DESCRIPTION = re.compile(r'<meta name="description" content="([^"]*)">')
SVG_NS = "{http://www.w3.org/2000/svg}"


def nav_pages(entries: list[dict[str, str | list]]) -> dict[str, str]:
    """Return the title of each page in nav, by file name, in order."""
    pages: dict[str, str] = {}
    for title, value in (item for entry in entries for item in entry.items()):
        pages |= nav_pages(value) if isinstance(value, list) else {value: title}
    return pages


PAGES = nav_pages(yaml.safe_load(CONFIG.read_text())["nav"])


def page_folder(page: str) -> str:
    """Return a page's folder on the built site, which is empty for Home."""
    return "" if page == "index.md" else f"{page.removesuffix('.md')}/"


def source_notice() -> str:
    """Return the notice from the theme override, never from a copy of it."""
    match = ANNOUNCE.search((REPO_ROOT / "overrides" / "main.html").read_text())
    assert match is not None
    return match[1].strip()


class BlockCollector(HTMLParser):
    """Collect the plain text of each heading, paragraph, list item, and table row."""

    KINDS = frozenset({"h1", "h2", "h3", "h4", "h5", "h6", "p", "li", "tr", "pre"})

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.blocks: list[list[str]] = []
        self.open: list[list[str]] = []
        self.skipped: str | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if self.skipped is not None:
            return
        if tag == "svg" or ("class", "headerlink") in attrs:
            self.skipped = tag
        elif tag in self.KINDS:
            self.blocks.append([f"{tag}: "])
            self.open.append(self.blocks[-1])
        elif tag in {"td", "th"}:
            self.open[-1].append(" | ")

    def handle_endtag(self, tag: str) -> None:
        if self.skipped is not None:
            self.skipped = None if tag == self.skipped else self.skipped
        elif tag in self.KINDS:
            self.open.pop()

    def handle_data(self, data: str) -> None:
        if self.open and self.skipped is None:
            self.open[-1].append(data)


def text_blocks(renderer: Renderer, markdown: str) -> list[str]:
    collector = BlockCollector()
    collector.feed(renderer.render(markdown)[0])
    collector.close()
    return [" ".join("".join(block).split()) for block in collector.blocks]


@pytest.fixture(scope="module")
def full_text(built_site: Path) -> str:
    return (built_site / "llms-full.txt").read_text()


@pytest.fixture(scope="module")
def page_texts(full_text: str) -> dict[str, list[str]]:
    """Return the text blocks of each page's part of llms-full.txt, by address."""
    parts = re.split(r"^Page: (\S+)$", full_text, flags=re.MULTILINE)[1:]
    plain = Renderer(["tables", "pymdownx.superfences"])
    return {
        url: text_blocks(plain, part)
        for url, part in zip(parts[::2], parts[1::2], strict=True)
    }


def test_each_page_has_its_own_meta_description(built_site: Path) -> None:
    for page in PAGES:
        built = (built_site / page_folder(page) / "index.html").read_text()
        found = [html.unescape(text) for text in META_DESCRIPTION.findall(built)]
        assert found == [page_description((DOCS / page).read_text())], page


def test_llms_txt_lists_every_page_in_nav_order(built_site: Path) -> None:
    listed = LLMS_ENTRY.findall((built_site / "llms.txt").read_text())
    assert listed == [
        (
            title,
            f"{SITE_URL}{page_folder(page)}index.md",
            page_description((DOCS / page).read_text()),
        )
        for page, title in PAGES.items()
    ]


def test_llms_txt_links_every_repository_and_the_partner_file(built_site: Path) -> None:
    text = (built_site / "llms.txt").read_text()
    links = [f"https://github.com/openpickleball/{r}" for r in REPOSITORIES.values()]
    links += ["https://partner.openpb.org/llms.txt", f"{SITE_URL}llms-full.txt"]
    assert [link for link in links if f"]({link})" not in text] == []


def test_generated_files_hold_the_notice_from_the_override(built_site: Path) -> None:
    pages = [built_site / page_folder(page) / "index.md" for page in PAGES]
    for path in [built_site / "llms.txt", *pages]:
        paragraphs = path.read_text().split("\n\n")
        assert source_notice() in paragraphs, path.relative_to(built_site)


def test_full_text_has_the_pages_in_nav_order(page_texts: dict[str, list[str]]) -> None:
    assert list(page_texts) == [f"{SITE_URL}{page_folder(page)}" for page in PAGES]


@pytest.mark.parametrize("page", PAGES)
def test_full_text_keeps_all_of_a_page(
    page_texts: dict[str, list[str]], page: str
) -> None:
    wanted = text_blocks(Renderer.from_config(CONFIG), (DOCS / page).read_text())
    kept = page_texts[f"{SITE_URL}{page_folder(page)}"]
    assert wanted
    assert [block for block in wanted if block not in kept] == []


def test_full_text_describes_every_diagram(
    full_text: str, page_texts: dict[str, list[str]]
) -> None:
    blocks = [block for page in page_texts.values() for block in page]
    diagrams = sorted((REPO_ROOT / "diagrams").glob("*.svg"))
    assert diagrams
    for diagram in diagrams:
        root = ET.fromstring(diagram.read_text())
        assert f"p: Diagram: {root.findtext(f'{SVG_NS}title')}" in blocks
        assert f"p: {root.findtext(f'{SVG_NS}desc')}" in blocks
    assert [raw for raw in ("<svg", "<path", "--8<--") if raw in full_text] == []


def test_robots_txt_allows_everything_and_names_the_sitemap(built_site: Path) -> None:
    lines = (built_site / "robots.txt").read_text().splitlines()
    rules = [line for line in lines if line]
    assert rules == ["User-agent: *", "Allow: /", f"Sitemap: {SITE_URL}sitemap.xml"]
    assert (built_site / "sitemap.xml").is_file()
