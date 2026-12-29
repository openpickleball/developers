# SPDX-License-Identifier: Apache-2.0
"""One build of the site, shared by the tests that read it."""

import shutil
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
BUILD_INPUTS = ["docs", "diagrams", "overrides", "scripts"]


@pytest.fixture(scope="session")
def built_site(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """The site built in a temporary folder, away from the repository's own."""
    root = tmp_path_factory.mktemp("site")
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
