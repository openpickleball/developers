# Plan: Publish llms.txt, a full-text file, and a description for each page (issue #59)

Status: approved by the orchestrator on 2026-12-29, delegated by the maintainer.

Risk tier: Medium. It starts at Low, because the change adds files and alters no page's text, and a build in the tests covers the output. It touches more than a few files, which raises it one tier.

Domain skills: `humanizer`, invoke on the descriptions and new prose. Context7, used for Zensical while planning; use it again before relying on any other option. Django, API, authentication, Celery, React, Expo, UI, chart, payment, and email skills, not applicable: no application code and no visual change.

## Acceptance criteria

1. Every page in `docs/` has its own non-empty `description` in front matter, and it is that page's meta description. `scripts/check_docs.py` fails when one is missing, empty, or the same as another page's.
2. A clean `zensical build --strict`, and nothing else, writes `/llms.txt`, `/llms-full.txt`, and `/robots.txt`.
3. `llms.txt` lists every page in `nav`, in `nav` order, each with its front matter description. It has the pilot notice, all eleven repositories, and the partner site's `llms.txt`.
4. `llms-full.txt` has the text of every page in `nav` order: every heading, list item, and table row.
5. In `llms-full.txt`, each of the six diagrams is replaced by its SVG `title` and `desc`. There is no raw SVG and no `--8<--` line.
6. The pilot notice in the generated files cannot differ from `overrides/main.html`: it is read from there, or CI fails when a copy differs.
7. `robots.txt` allows everything and names `https://dev.openpb.org/sitemap.xml`.
8. A later edit to a page, a description, a diagram, `nav`, or the notice reaches the files on the next build, or fails CI.
9. No backend or hosting change is needed.

## Approach

Zensical 0.1.7, the pinned version, has a built-in [`llmstxt` plugin](https://github.com/zensical/docs/blob/master/docs/compatibility/mkdocs/plugins.md). Turned on in `mkdocs.yml`, it writes `llms.txt`, a full-text file, and a Markdown copy of each page during `zensical build`. Its `preprocess` option runs a Python function from this repository on each page's HTML before it becomes Markdown. So production's command stays as it is.

Not chosen:

- **`builder/pages.py` from partner-docs.** That site runs its own builder in production. Here it needs either a new build command (a backend pull request and a change to the live app), or about 180 KB of generated text committed under `docs/`, which every page edit would have to regenerate. The plugin does the same work as `llms_index` and `llms_full`.
- **A theme template for `llms.txt`.** A template can loop over `nav` and read each description, so it would need no second copy. But it cannot turn HTML into Markdown for the full text, and the plugin that can also writes `llms.txt`. With both on, the plugin's file won in six builds out of six.

What the plugin costs, and the answer:

- It takes pages, order, and descriptions from its own `sections` setting, not from `nav` and front matter. So each description is written twice, in front matter and in `mkdocs.yml`. `check_docs.py` fails when the two lists differ in pages, order, or words, and prints which.
- The notice in `llms.txt` can come only from the `markdown_description` setting, which is a copy. A test compares it with `overrides/main.html`.
- It also publishes `<page>/index.md` for each page, and `llms.txt` links those. Each HTML page gets a `<link rel="alternate" type="text/markdown">`. A reader can land on one directly, so `preprocess` puts the notice at the top of each. As a result the notice appears once per page in the full text, which is wanted: a tool often reads only a part of the file.

## Files that change

- `docs/*.md` (12): front matter with only `description`, then a blank line, then the page as it is now.
- `mkdocs.yml`: a `plugins` block with `search` (naming `plugins` drops the default otherwise) and `llmstxt`:
  - `full_output: llms-full.txt`, `preprocess: scripts/llms_text.py`.
  - `markdown_description`: the notice, word for word; one line saying that engine outputs are not OPEN ratings; a line saying `https://dev.openpb.org/llms-full.txt` has every page in one file; a list of the eleven repositories with a few words each, from the table in `docs/contributing.md`; and the partner site's `https://partner.openpb.org/llms.txt`. Use lists and paragraphs, no headings, as the llms.txt format asks before the first section.
  - `sections`: one section, `Pages`, with each page in `nav` order as `file.md: description`.
  - A comment saying what must match, and what checks it.
- `scripts/llms_text.py` (new, SPDX line, type hints): `preprocess(html: str, output: str) -> str`.
  - Zensical loads it with `runpy.run_path`, so it cannot import a sibling script. It finds the repository from `__file__`, not the current directory.
  - Replaces each `<svg>...</svg>` with a paragraph `Diagram: <title>` in bold, and a paragraph with the `desc`, both HTML-escaped. It raises `ValueError` when a title or desc is missing or empty, or when any `<svg` is left. An error here stops the build.
  - Puts two paragraphs first: the text of the `announce` block in `overrides/main.html`, and `Page: <URL>`, the page's public address from `site_url` and `output` (`index.md` is the root, `stack/index.md` is `stack/`). It raises when the block is not found.
- `docs/robots.txt` (new): `User-agent: *`, `Allow: /`, and the `Sitemap` line. Zensical copies it as it is.
- `scripts/check_docs.py`: the checks in criterion 1, and that the `llmstxt` pages match `nav` and front matter. `Renderer.render` drops front matter before rendering, as Zensical does. The description and `llmstxt` checks run only when the config has that plugin, so the existing fixtures, which have no front matter, still pass. Update the docstring.
- `tests/test_check_docs.py`: a case for each new problem.
- `tests/test_llms_text.py` (new): unit tests for `preprocess`, and tests on one real build (below).
- `tests/test_match_pages.py`: no change. Both tests that front matter broke render the page with `Renderer`, so they pass once it drops front matter.
- `tests/test_start_here.py`, `tests/test_diagram_page_text.py`: skip front matter when they read a page. Otherwise a description would count as the page's own text, and a page could lose its opening words with no test failing. No assertion changes.
- `tests/conftest.py` (new) and `tests/test_email_addresses.py`: the email tests already build the site in a temporary folder, without `scripts/`, which that build now needs. Their fixture moves to `conftest.py` with `scripts` added, and both test files share one build.
- `tests/test_public_pages.py`: `public_files` also returns `mkdocs.yml` when it exists, because its text is now published. That brings it under the rules for private data and pilot wording.
- `CONTRIBUTING.md`: a new page needs a description in both places; what the check script now catches; the notice copy in `mkdocs.yml`.
- `README.md`: one sentence saying the site publishes `llms.txt` and `llms-full.txt`.

`CLAUDE.md` is left alone. It says the notice's one source is `overrides/main.html`, which stays true. The pull request suggests wording for the maintainer to add.

## Descriptions

One plain sentence each, under about 160 characters. The implementer checks each against its page.

- index: What OPEN is, where to start as a contributor, reviewer, platform, or organizer, and the current status of the pilot and its ratings.
- architecture: The parts of OPEN, what each one does, and how they connect: the web app, the backend, the engine, the rating spec, and the status page.
- stack: The languages, frameworks, and tools behind OPEN's backend, engine, web app, rating spec, and this site, with the reasons for the main choices. (The page covers five of the eleven repositories, and gives no reasons for the last two.)
- match-to-rating: How a match result is sent, checked, confirmed, and turned into a pilot rating, step by step, with the method's known limitations.
- match-rules: The exact rules for sending, checking, confirming, and disputing a match, with the unusual cases.
- security: How OPEN protects accounts, partner access, and personal data, the known gaps, and how to report a security problem.
- privacy: What data OPEN collects, who can see it, and what happens to it when a player deletes their account.
- operations: How OPEN's backend and web app are released, backed up, and monitored, and what happens when something breaks.
- decisions: Every architecture decision behind OPEN's backend, in one sentence each, with a link to the full record.
- network-health: Where to see how OPEN is doing now: the status page, the rating status, and the network stats.
- contributing: How to make a first contribution to OPEN, which repository to choose, and how to set each one up.
- glossary: What OPEN's terms mean, one line each, for players, matches, ratings, and records.

## Order of work

1. Test, then change, `check_docs.py`: front matter, description checks, and the match with `llmstxt`.
2. Front matter on the 12 pages, with the change to the two tests that read a page's text.
3. Test, then write, `scripts/llms_text.py`.
4. `mkdocs.yml`, `docs/robots.txt`, the build tests, and the `test_public_pages.py` change.
5. `CONTRIBUTING.md` and `README.md`.
6. The full gate, then the live drive.

Gate: `uvx ruff check scripts tests` and `uvx ruff format --check scripts tests` (the repository does not pin ruff), then CI's own steps: `uv sync --locked`, `uv run pytest`, `uv run python scripts/check_docs.py`, `uv run zensical build --strict`.

## Risks

- **The converter drops content without a warning.** It drops SVG today. This is the riskiest part, so criterion 4 is tested against each page's rendered HTML, not only its title.
- **A Zensical upgrade changes the plugin.** The version is pinned, and the build tests run on the Dependabot pull request.
- **Production differs from CI.** Production runs the same command on the same lock file. The build test runs only that command, in a clean copy. After the merge, someone still has to check the live addresses, which answer 404 now.
- **The Markdown copies are new public addresses.** They hold only what the pages hold, and the sitemap does not list them.

## Proof

| Criterion | Test |
| --- | --- |
| 1 | `test_check_docs.py`: missing, empty, and repeated description. Build test: each HTML page has its own meta description. |
| 2, 9 | A session fixture copies `docs`, `diagrams`, `overrides`, `scripts`, and `mkdocs.yml` to a temporary folder, runs only `zensical build --strict` there, and finds the three files. |
| 3 | Build test: page titles, order, and descriptions in `llms.txt` against `nav` and front matter; every repository linked in `docs/contributing.md`'s setup sections; the partner address. `check_docs` tests: a page missing from `llmstxt`, out of order, and with other words. |
| 4 | Build test: for each page, every heading, paragraph, list item, table row, and code block in the rendered HTML is in that page's part of `llms-full.txt`, compared as plain text. |
| 5 | Build test: each SVG's title and desc is in the file; `<svg`, `<path`, and `--8<--` are not. Unit tests: missing desc raises, `&` and `<` in a desc survive. |
| 6 | Build test: the notice, read from `overrides/main.html`, is in `llms.txt` and in every `index.md`. Unit test: no announce block raises. |
| 7 | Build test: the `Sitemap` line equals `site_url` plus `sitemap.xml`, and that file was built. |
| 8 | Live drive: with a warm cache, edit an SVG desc, a page, and the notice, rebuild, and find each edit in `llms-full.txt`. Change one description in one place only, and see `check_docs.py` fail. Change the notice in `mkdocs.yml` only, and then in `overrides/main.html` only, and see the build test fail each time. |

The live drive also serves `site/` over HTTP, fetches the three files, one `index.md`, and one HTML page, and reads `llms.txt` and the start of `llms-full.txt` as a person would.

Measured before this plan, in a scratch copy of `origin/main` at `dfac3ca`:

- All 12 built pages have the same meta description, and the build writes no `llms.txt`, `llms-full.txt`, or `robots.txt`. `https://dev.openpb.org/robots.txt` answers 404.
- With the plugin on and no `preprocess`: `llms-full.txt` is 166 KB, has no `<svg` and no `--8<--`, and has nothing in place of the diagrams. So the "no raw SVG" test passes even without our code, and only the "desc is present" test proves the replacement.
- With a trial `preprocess`: the title and desc of the architecture diagram, and the notice, are in the output. An edited notice reached the file on a rebuild with a warm cache.
- A `preprocess` that raises, and a page in `sections` that does not exist, each stop the strict build with exit code 1.
- With front matter added to all pages, 454 tests pass and 2 fail, both in `test_match_pages.py`, for the reasons above. `check_docs.py` passes.
