# SPDX-License-Identifier: Apache-2.0
"""Tests that a reader without JavaScript can read every email address on the built site.

Cloudflare sits in front of the live site and replaces each address with a
script, unless the address is between two comments that turn this off. The
comments must be in the built page, so these tests build the site.
"""

import html
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
BUILD_INPUTS = ["docs", "diagrams", "overrides"]

WRAPPED = re.compile(r"<!--email_off-->.*?<!--/email_off-->", re.DOTALL)
EMAIL = re.compile(r"[\w.+-]+@(?:[\w-]+\.)+[A-Za-z]{2,}")


def unwrapped_addresses(page: str) -> list[str]:
    """Every email address in the page's HTML that Cloudflare would hide.

    Wrapped spans go first, on the raw HTML: an escaped comment in a code
    sample protects nothing. Unescaping comes next, because Markdown writes
    `<name@example.com>` links as character references.
    """
    return EMAIL.findall(html.unescape(WRAPPED.sub("", page)))


@pytest.fixture(scope="module")
def built_site(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """The site built in a temporary folder, away from the repository's own."""
    root = tmp_path_factory.mktemp("email-site")
    shutil.copy(REPO_ROOT / "mkdocs.yml", root)
    for folder in BUILD_INPUTS:
        shutil.copytree(REPO_ROOT / folder, root / folder)
    result = subprocess.run(
        [sys.executable, "-m", "zensical", "build", "--strict"],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    return root / "site"


def test_built_pages_wrap_every_email_address(built_site: Path) -> None:
    problems = [
        f"{page.relative_to(built_site)}: {address}"
        for page in sorted(built_site.rglob("*.html"))
        for address in sorted(set(unwrapped_addresses(page.read_text("utf-8"))))
    ]
    assert not problems, (
        "Cloudflare hides these addresses from readers without JavaScript. "
        "In the Markdown page, put <!--email_off--> right before the link and "
        "<!--/email_off--> right after it:\n" + "\n".join(problems)
    )


def test_built_security_page_holds_the_address(built_site: Path) -> None:
    page = (built_site / "security" / "index.html").read_text("utf-8")
    assert "security@openpb.org" in html.unescape(page)


@pytest.mark.parametrize(
    ("page", "expected"),
    [
        pytest.param("<p>a@example.com</p>", ["a@example.com"], id="plain"),
        pytest.param(
            '<a href="mailto:a@example.com">Email us</a>',
            ["a@example.com"],
            id="mailto link",
        ),
        pytest.param(
            "<p>&#97;&#64;&#101;xample.com</p>",
            ["a@example.com"],
            id="character references",
        ),
        pytest.param(
            "<!--email_off-->a@example.com<!--/email_off--> b@example.com",
            ["b@example.com"],
            id="after a closed pair",
        ),
        pytest.param(
            "<!--email_off-->a@example.com<!--/email_off--> b@example.com "
            "<!--email_off-->c@example.com<!--/email_off-->",
            ["b@example.com"],
            id="between two pairs",
        ),
        pytest.param(
            "<!--email_off-->a@example.com", ["a@example.com"], id="never closed"
        ),
        pytest.param(
            "<code>&lt;!--email_off--&gt;a@example.com&lt;!--/email_off--&gt;</code>",
            ["a@example.com"],
            id="escaped comments",
        ),
    ],
)
def test_finds_an_unwrapped_address(page: str, expected: list[str]) -> None:
    assert unwrapped_addresses(page) == expected


@pytest.mark.parametrize(
    "page",
    [
        pytest.param(
            '<!--email_off--><a href="mailto:a@example.com">a@example.com</a>'
            "<!--/email_off-->",
            id="link",
        ),
        pytest.param(
            "<!--email_off-->\n<p>a@example.com</p>\n<!--/email_off-->",
            id="across lines",
        ),
        pytest.param(
            "<!--email_off-->&#97;&#64;example.com<!--/email_off-->",
            id="character references",
        ),
    ],
)
def test_accepts_a_wrapped_address(page: str) -> None:
    assert unwrapped_addresses(page) == []
