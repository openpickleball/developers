# SPDX-License-Identifier: Apache-2.0
"""Prepare each page's HTML for the files that language models read.

Zensical's ``llmstxt`` plugin calls ``preprocess`` before it turns a page into
Markdown for ``llms-full.txt`` and ``<page>/index.md``. It drops SVG, so each
diagram is replaced here by its title and description. Each page also gets the
site's notice and its own address, because a reader may see only that page.
An error stops the build.
"""

import html
import re
from pathlib import Path

import yaml

# Zensical runs this file by path, so the current directory can be another one.
ROOT = Path(__file__).resolve().parent.parent

ANNOUNCE = re.compile(r"{% block announce %}(.*?){% endblock %}", re.DOTALL)
SVG = re.compile(r"<svg\b.*?</svg>", re.DOTALL)


def svg_text(svg: str, tag: str) -> str:
    """Return the escaped text of the SVG's first title or desc."""
    match = re.search(rf"<{tag}\b[^>]*>(.*?)</{tag}>", svg, re.DOTALL)
    text = " ".join(html.unescape(match[1]).split()) if match else ""
    if not text:
        raise ValueError(f"a diagram has no {tag}: {svg[:80]}")
    return html.escape(text, quote=False)


def describe_diagram(svg: re.Match[str]) -> str:
    title, desc = svg_text(svg[0], "title"), svg_text(svg[0], "desc")
    return f"<p><strong>Diagram: {title}</strong></p>\n<p>{desc}</p>"


def notice() -> str:
    """Return the text of the notice, whose one source is the theme override."""
    match = ANNOUNCE.search((ROOT / "overrides" / "main.html").read_text())
    if match is None or not match[1].strip():
        raise ValueError("overrides/main.html has no text in its announce block")
    return match[1].strip()


def page_url(output: str) -> str:
    """Return a page's public address from its Markdown copy's path."""
    config = yaml.safe_load((ROOT / "mkdocs.yml").read_text())
    return config["site_url"] + output.removesuffix("index.md")


def preprocess(html: str, output: str) -> str:
    page = SVG.sub(describe_diagram, html)
    if "<svg" in page:
        raise ValueError(f"a diagram in {output} was not replaced")
    return f"<p>{notice()}</p>\n<p>Page: {page_url(output)}</p>\n{page}"
