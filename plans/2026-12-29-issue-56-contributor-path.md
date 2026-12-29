# Plan: Give new contributors a path from choosing a repository to a pull request (issue #56)

Risk tier: Low. Prose on one Markdown page, `docs/contributing.md`, plus one small test. No build configuration, theme, workflow, or script changes. The strict build covers internal links. The risk is a wrong command or claim, handled by the sources and measurements below.

Domain skills: none applicable. This is Markdown and one pytest file. The Django, django-ninja, allauth, Celery, FastAPI, React, React Native, Expo, Brevo, and frontend design skills do not apply: no application code, layout, or style changes.

## Acceptance criteria

1. The page opens with a short path in this order: choose a repository, set it up, find an issue, open a pull request.
2. A table helps to choose: every public repository in the organization, what it is for, and what skills help. Each row links to that repository's section on the page.
3. The page links the organization's `good first issue` search, and Discussions for questions.
4. The page has sections for partner-docs, clients, evaluation, and status.
5. Each setup problem in the issue is on the page with its fix: backend test time, the one-at-a-time command, and ports 5432 and 6379; the engine's missing `python` and `python3-venv`; the frontend's Node 26, `pnpm exec playwright install chromium`, the backend or `PUBLIC_API_MOCK=all`, and `pnpm dev` in `site/` only rebuilding the CSS.
6. The backend section suggests `uv run pytest --no-cov apps/accounts` first.
7. The engine section shows the uv route first.
8. The page links the AI-assisted contributions rules.
9. Each section links the repository's own guide for the details. Every external link and anchor resolves.
10. The pilot wording rules hold, nothing says a rating is official or live, no other rating system is named, no emojis, no em dashes. `docs/index.md` is not touched (openpickleball/developers#55 owns it). The full gate passes.

## Files that change

- `docs/contributing.md`: new order and content, target text below.
- `tests/test_contributing.py`: new. See Proof.

### Target text

Order of sections: intro (unchanged), "Your first contribution", "Choose a repository", "Rules for every repository", then one section for each repository in the table's order. The existing section headings keep their names, so their anchors do not change.

> ## Your first contribution
>
> 1. **Choose a repository.** The [table below](#choose-a-repository) says what each one is for and what skills help.
> 2. **Set it up.** Fork the repository on GitHub and clone your fork. Then follow the repository's section on this page, and its own guide. Run its tests once before you change anything, so you know that your setup works.
> 3. **Find an issue.** Pick one from the [`good first issue` search](https://github.com/search?q=org%3Aopenpickleball+label%3A%22good+first+issue%22+is%3Aopen+is%3Aissue&type=issues), which covers every OPEN repository. Skip an issue labeled `status:blocked`. Comment on the one you pick, so two people do not do the same work.
> 4. **Open a pull request.** Work on a branch in your clone, sign off each commit with `git commit -s`, and push the branch to your fork. Link the issue in the pull request's description. The organization guide says [what happens next](https://github.com/openpickleball/.github/blob/main/CONTRIBUTING.md#what-happens-after-you-open-a-pull-request).
>
> Questions are welcome at any step. Ask in the issue, or in [Discussions](https://github.com/openpickleball/.github/discussions) when there is no issue yet.
>
> ## Choose a repository
>
> | Repository | What it is for | Skills that help |
> | --- | --- | --- |
> | [Backend](#backend) | The API, accounts, matches, and the rating ledger | Python, Django, Postgres |
> | [Engine](#engine) | The reference implementation of the OPEN rating method | Python, statistics |
> | [Frontend](#frontend) | The web app and the openpb.org site | TypeScript, Svelte, CSS, accessibility |
> | [Rating spec](#rating-spec) | The rules of the rating method, and how they change | Statistics, clear writing |
> | [Evaluation](#evaluation) | How well the engine predicts matches: the method and the results | Statistics, Python |
> | [Partner docs](#partner-docs) | The guides and API reference for platforms, at partner.openpb.org | Clear writing, APIs, some Python |
> | [Clients](#clients) | Python and TypeScript clients for the partner API | Python, TypeScript |
> | [Status](#status) | The public status page, at status.openpb.org | YAML, GitHub Actions |
> | [This site](#this-site) | How OPEN works, for developers | Clear writing, Markdown |
> | [Brand assets](#brand-assets) | The logo, colors, fonts, and images | Design |
> | [Organization files](#organization-files) | The charter, governance, roadmap, and shared rules | Clear writing |

"Rules for every repository": keep the list and add one item after the sign-off item:

> - You may use AI tools. You are responsible for the whole change, and you say so when a tool wrote a meaningful part of it. Read the [AI-assisted contributions](https://github.com/openpickleball/.github/blob/main/CONTRIBUTING.md#ai-assisted-contributions) rules first.

Repository sections. Keep "Rating spec", "This site", and "Organization files" as they are. Commands go in fenced `bash` blocks. Facts to state, in plain short sentences:

- **Backend.** Keep the links to its guide, README, ADRs, and `CONTEXT.md`. Needs uv and Docker. Ports 5432 and 6379 must be free on your machine: stop any other Postgres, Redis, or Valkey that uses them. Block: `cp .env.example .env`, `uv sync`, `docker compose up -d --wait`, `uv run python manage.py migrate`, `uv run pytest --no-cov apps/accounts`. Without the `.env` copy, the commands have no settings. The last command runs one app's tests, about 3 minutes on a fast computer. `--no-cov` is needed because the coverage floor counts the whole suite. The full suite is `uv run pytest`, which runs one test at a time. `uv run pytest -n auto` runs it in parallel, one worker for each CPU. With 10 workers on a fast 24-core computer it took 22 minutes. CI runs the whole suite on every pull request. Link the README's Quick start and Tests sections.
- **Engine.** Keep the README link and "It has no guide of its own, so the organization guide applies." Block with the uv route: `uv sync --locked --extra dev`, `source .venv/bin/activate`, `pytest`. The tests take about 90 seconds. Before a pull request also run `ruff check .`, `ruff format .`, and `mypy src`. The README also has a pip route. If `python` is not found there, use `python3`; on Debian and Ubuntu, `python3 -m venv` needs the `python3-venv` package.
- **Frontend.** Keep both links. `site/` and `app/` are separate projects: run `pnpm` inside the one you change. Node 26 and pnpm. In `app/`, `pnpm install` stops on any other Node version; the `.nvmrc` file holds the version for a tool such as nvm. App block: `cd app`, `pnpm install`, `pnpm exec playwright install chromium`, `pnpm test`, `PUBLIC_API_MOCK=all pnpm dev`. The tests need the Chromium that the third command downloads, and take a few minutes. The app needs an API: `PUBLIC_API_MOCK=all` answers with made-up data in the browser, so no backend is needed. To use a real local backend, follow the [app's README](https://github.com/openpickleball/frontend/blob/main/app/README.md). In `site/`, `pnpm dev` only rebuilds the CSS. Serve the pages with a second command from the repository's root: `python3 -m http.server --directory site/public`.
- **Evaluation.** [openpickleball/evaluation](https://github.com/openpickleball/evaluation): the method, code, and results of testing the engine. No guide of its own, so the organization guide applies. You need uv, and no private data. Block: `uv sync --locked`, `uv run pytest -n auto`. The tests took about 5 minutes with 10 workers. Link the README's [Running it](https://github.com/openpickleball/evaluation/blob/main/README.md#running-it). To question a result, follow [Challenging a result](https://github.com/openpickleball/evaluation/blob/main/README.md#challenging-a-result); no code needed. Never add real match data.
- **Partner docs.** [openpickleball/partner-docs](https://github.com/openpickleball/partner-docs): the source of [partner.openpb.org](https://partner.openpb.org). Link its contributing guide. You need uv. Block: `uv sync --locked`, `uv run pytest`, `uv run python -m builder`. Both the tests and the last command build the site into `site/`, so both need a network connection: the build downloads the API documents of published backend releases. The first build also downloads cosign, the tool that checks the documents' signatures, which is about 100 to 150 MB. The pages describe the backend release that the site is pinned to, not unreleased changes.
- **Clients.** [openpickleball/clients](https://github.com/openpickleball/clients): link its contributing guide. You need uv, Node 24, Docker, and the GitHub CLI. Most of the code is generated from a backend release and is not in the repository, so follow [Set up](https://github.com/openpickleball/clients/blob/main/CONTRIBUTING.md#set-up) to generate it before you run the tests: without it they fail with a missing module. A change to one language's hand-written code needs the same change in the other.
- **Status.** [openpickleball/status](https://github.com/openpickleball/status): the source of [status.openpb.org](https://status.openpb.org), built with Upptime. No guide of its own, so the organization guide applies. Nothing to install and no test suite: most changes are to `.upptimerc.yml` or the docs. Read [how the page works](https://github.com/openpickleball/status/blob/main/docs/operations.md) first. Do not edit `history/`, `api/`, `graphs/`, or the status table in the README: the workflows write those. Issues labeled `status` there are live incidents, which only Upptime and people with write access post.
- **Brand assets.** [openpickleball/brand-assets](https://github.com/openpickleball/brand-assets): read the [brand guidelines](https://github.com/openpickleball/brand-assets/blob/main/GUIDELINES.md) first. The OPEN name and logo have no open license. A logo change starts in the frontend repository, where the logo is generated.

## Order of work

1. Write `tests/test_contributing.py` and see it fail on the current page.
2. Rewrite the page until it passes.
3. Run the gate, then check that every external link on the page and its anchor resolves (GitHub README anchors against the file's headings).

## Risks

- A copied command goes out of date with its repository. Each section shows only the commands for a first run and links the guide for the rest.
- Two open good first issues change what the sources say: openpickleball/engine#251 (uv first in the README) and openpickleball/backend#908 (test time in the Quick start). The target text is true before and after both.
- Not done: no edit to `docs/index.md`, which openpickleball/developers#55 owns, and no diagram, which openpickleball/developers#58 adds.

## Proof

`tests/test_contributing.py`, run on the page's text:

- The four path steps are in order, before the first repository's section, and the setup step says to clone your fork (criterion 1).
- Every row in the "Choose a repository" table links a `##` heading on the page, and every section that links a repository as its subject is in the table. The rows cover the eleven repositories by name (2, 4).
- The page contains the `good first issue` search URL, the Discussions URL, and the AI-assisted contributions URL (3, 8).
- The backend section has the `apps/accounts` command before the full suite, and the engine section has `uv sync` before any mention of pip or venv, then the `python3-venv` fix (6, 7).

Criteria 5, 9, and 10 are checked by review, the link check, and the existing tests. No live drive: the strict build covers the page's structure, which uses only elements other pages already use (headings, tables, lists, code blocks).

Sources, read on 2026-12-29 on `main`: backend `5a3eb29`, engine `14a4f7f`, frontend `5861dce`, partner-docs `f260220`, clients `cb8f334`, evaluation `1c336ab`, status `aa9c75a`, `.github` `446fea2`, and brand-assets.

Measured on 2026-12-29 on one 24-core Linux computer, besides the issue's own table:

- Backend, `uv run pytest --no-cov apps/accounts`: 2704 passed in 160 seconds, against separate Postgres and Valkey containers.
- Engine, uv route, then `pytest`: 8737 passed in 55 seconds. The issue measured about 90, and the page keeps the longer time.
- Evaluation, `uv run pytest -n 10`: 7589 passed in 4 minutes 43 seconds.
- Partner docs, `uv run pytest`: 372 passed in 57 seconds. `uv run python -m builder`: 5 seconds, with cosign already downloaded by the test run before it.
- Clients, `uv sync --locked` then `uv run pytest` with no generated code: fails with `No module named 'openpickleball_client.api'`.
- Frontend on Node 24.18: `pnpm install` in `app/` stops with "Unsupported engine". In `site/` it works. So the page limits the Node failure to `app/`.
