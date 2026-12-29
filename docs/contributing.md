---
description: How to make a first contribution to OPEN, which repository to choose, and how to set each one up.
---

# Contributing

Everyone is welcome. You don't need to write code: players, organizers, platform builders, and statisticians can all help. Start with the [organization contributing guide](https://github.com/openpickleball/.github/blob/main/CONTRIBUTING.md), which applies to every repository. A repository's own guide adds to it.

## Your first contribution

1. **Choose a repository.** The [table below](#choose-a-repository) says what each one is for and what skills help.
2. **Set it up.** Fork the repository on GitHub and clone your fork. Then follow the repository's section on this page, and its own guide. Run its tests once before you change anything, so you know that your setup works.
3. **Find an issue.** Pick one from the [`good first issue` search](https://github.com/search?q=org%3Aopenpickleball+label%3A%22good+first+issue%22+is%3Aopen+is%3Aissue&type=issues), which covers every OPEN repository. Skip an issue labeled `status:blocked`. Comment on the one you pick, so two people do not do the same work.
4. **Open a pull request.** Work on a branch in your clone, sign off each commit with `git commit -s`, and push the branch to your fork. Link the issue in the pull request's description. The organization guide says [what happens next](https://github.com/openpickleball/.github/blob/main/CONTRIBUTING.md#what-happens-after-you-open-a-pull-request).

Questions are welcome at any step. Ask in the issue, or in [Discussions](https://github.com/openpickleball/.github/discussions) when there is no issue yet.

## Choose a repository

The repositories fall into four groups: the app and its data (Backend, Frontend, and Clients), the rating method (Rating spec, Engine, and Evaluation), guides and rules (Partner docs, This site, and Organization files), and design and uptime (Brand assets and Status). Start from what you want to work on, then find the repository in the table.

<figure class="open-diagram" tabindex="0" aria-label="Repositories diagram">
--8<-- "repositories.svg"
</figure>

| Repository | What it is for | Skills that help |
| --- | --- | --- |
| [Backend](#backend) | The API, accounts, matches, and the rating ledger | Python, Django, Postgres |
| [Engine](#engine) | The reference implementation of the OPEN rating method | Python, statistics |
| [Frontend](#frontend) | The web app and the openpb.org site | TypeScript, Svelte, CSS, accessibility |
| [Rating spec](#rating-spec) | The rules of the rating method, and how they change | Statistics, clear writing |
| [Evaluation](#evaluation) | How well the engine predicts matches: the method and the results | Statistics, Python |
| [Partner docs](#partner-docs) | The guides and API reference for platforms, at partner.openpb.org | Clear writing, APIs, some Python |
| [Clients](#clients) | Python and TypeScript clients for the partner API | Python, TypeScript |
| [Status](#status) | The public status page, at status.openpb.org | YAML, GitHub Actions |
| [This site](#this-site) | How OPEN works, for developers | Clear writing, Markdown |
| [Brand assets](#brand-assets) | The logo, colors, fonts, and images | Design |
| [Organization files](#organization-files) | The charter, governance, roadmap, and shared rules | Clear writing |

## Rules for every repository

- Open an issue before starting anything large, in the repository it is about.
- Keep each pull request to one change, linked to its issue.
- Sign off every commit under the [Developer Certificate of Origin](https://developercertificate.org/): `git commit -s`. A check rejects pull requests with unsigned commits.
- You may use AI tools. You are responsible for the whole change, and you say so when a tool wrote a meaningful part of it. Read the [AI-assisted contributions](https://github.com/openpickleball/.github/blob/main/CONTRIBUTING.md#ai-assisted-contributions) rules first.
- Never put real player data in code, tests, issues, pull requests, or screenshots. Use made-up names and codes.
- Report security problems privately, as the [security policy](https://github.com/openpickleball/.github/blob/main/SECURITY.md) describes.
- Everyone agrees to the [mission charter](https://github.com/openpickleball/.github/blob/main/CHARTER.md) and the [Code of Conduct](https://github.com/openpickleball/.github/blob/main/CODE_OF_CONDUCT.md).

## Backend

[openpickleball/backend](https://github.com/openpickleball/backend): read its [contributing guide](https://github.com/openpickleball/backend/blob/main/CONTRIBUTING.md) and [README](https://github.com/openpickleball/backend/blob/main/README.md).

You need uv and Docker. Ports 5432 and 6379 must be free on your machine, so stop any other Postgres, Redis, or Valkey that uses them. Then, in your clone:

```bash
cp .env.example .env
uv sync
docker compose up -d --wait
uv run python manage.py migrate
uv run pytest --no-cov apps/accounts
```

Skip the `.env` copy and the commands have no settings. `docker compose` starts Postgres and Valkey. The last command runs one app's tests, which takes about 3 minutes on a fast computer. It needs `--no-cov` because the coverage floor counts the whole suite.

The full suite takes much longer. `uv run pytest` runs it one test at a time. `uv run pytest -n auto` runs it in parallel, with one worker for each CPU. With 10 workers on a fast 24-core computer, it took 22 minutes. CI runs the whole suite on every pull request. The README has more in [Quick start](https://github.com/openpickleball/backend/blob/main/README.md#quick-start) and [Tests](https://github.com/openpickleball/backend/blob/main/README.md#tests).

Check the [architecture decision records](https://github.com/openpickleball/backend/tree/main/docs/adr) and [`CONTEXT.md`](https://github.com/openpickleball/backend/blob/main/CONTEXT.md) before changing a decision or naming a model.

## Engine

[openpickleball/engine](https://github.com/openpickleball/engine): read its [README](https://github.com/openpickleball/engine/blob/main/README.md). It has no guide of its own, so the organization guide applies.

You need uv. In your clone:

```bash
uv sync --locked --extra dev
source .venv/bin/activate
pytest
```

The tests take about 90 seconds. Before you open a pull request, also run `ruff check .`, `ruff format .`, and `mypy src`.

The README's [setup and tests](https://github.com/openpickleball/engine/blob/main/README.md#setup-and-tests) also has a route with pip. If your computer has no `python` command, use `python3` there. On Debian and Ubuntu, `python3 -m venv` needs the `python3-venv` package.

## Frontend

[openpickleball/frontend](https://github.com/openpickleball/frontend): read its [contributing guide](https://github.com/openpickleball/frontend/blob/main/CONTRIBUTING.md) and [README](https://github.com/openpickleball/frontend/blob/main/README.md).

You need Node 26 and pnpm. In `app/`, `pnpm install` stops on any other version of Node. The `.nvmrc` file holds the version for a tool such as nvm. `site/` and `app/` are separate projects, so run `pnpm` inside the one you change.

For the web app, in your clone:

```bash
cd app
pnpm install
pnpm exec playwright install chromium
pnpm test
PUBLIC_API_MOCK=all pnpm dev
```

The tests need the Chromium that the third command downloads. They take a few minutes. The app needs an API to talk to. With `PUBLIC_API_MOCK=all`, made-up data in the browser stands in for it, so you don't need the backend. To use a real backend on your machine, follow the [app's README](https://github.com/openpickleball/frontend/blob/main/app/README.md).

For the openpb.org site, in your clone:

```bash
cd site
pnpm install
pnpm dev
```

Here `pnpm dev` only rebuilds the CSS. To see the pages, serve them from a second terminal, at the top of your clone:

```bash
python3 -m http.server --directory site/public
```

## Rating spec

[openpickleball/rating-spec](https://github.com/openpickleball/rating-spec): anyone can propose or challenge a change by opening an issue with the [rating spec change form](https://github.com/openpickleball/.github/issues/new/choose) in the `.github` repository, with evidence. A change that gets support becomes an RFC under the [RFC process](https://github.com/openpickleball/rating-spec/blob/main/rfcs/README.md). The governing board makes the final decision.

## Evaluation

[openpickleball/evaluation](https://github.com/openpickleball/evaluation): the method, code, and results of testing the engine. Read its [README](https://github.com/openpickleball/evaluation/blob/main/README.md). It has no guide of its own, so the organization guide applies.

You need uv, and no private data. In your clone:

```bash
uv sync --locked
uv run pytest -n auto
```

The tests took about 5 minutes with 10 workers. The README's [Running it](https://github.com/openpickleball/evaluation/blob/main/README.md#running-it) shows what else you can run. Never add real match data.

You can question a result without writing code: follow [Challenging a result](https://github.com/openpickleball/evaluation/blob/main/README.md#challenging-a-result).

## Partner docs

[openpickleball/partner-docs](https://github.com/openpickleball/partner-docs): the source of [partner.openpb.org](https://partner.openpb.org). Read its [contributing guide](https://github.com/openpickleball/partner-docs/blob/main/CONTRIBUTING.md).

You need uv. In your clone:

```bash
uv sync --locked
uv run pytest
uv run python -m builder
```

Both the tests and the last command build the site into `site/`, so both need a network connection: the build downloads the API documents of published backend releases. The first build also downloads cosign, the tool that checks the documents' signatures, which is about 100 to 150 MB. The pages describe the backend release that the site is pinned to, not unreleased changes.

## Clients

[openpickleball/clients](https://github.com/openpickleball/clients): the Python and TypeScript clients for the partner API. Read its [contributing guide](https://github.com/openpickleball/clients/blob/main/CONTRIBUTING.md).

You need uv, Node 24, Docker, and the [GitHub CLI](https://cli.github.com/). Most of the code is generated from a backend release and is not in the repository. Follow [Set up](https://github.com/openpickleball/clients/blob/main/CONTRIBUTING.md#set-up) to generate it before you run the tests. Without it, they fail with a missing module.

When you change one language's hand-written code, make the same change in the other.

## Status

[openpickleball/status](https://github.com/openpickleball/status): the source of [status.openpb.org](https://status.openpb.org), built with [Upptime](https://upptime.js.org). It has no guide of its own, so the organization guide applies.

There is nothing to install and no test suite. Most changes are to `.upptimerc.yml` or the docs. Read [how the page works](https://github.com/openpickleball/status/blob/main/docs/operations.md) first. Do not edit `history/`, `api/`, `graphs/`, or the status table in the README, because the workflows write those. Issues labeled `status` there are live incidents, which only Upptime and people with write access post.

## This site

[openpickleball/developers](https://github.com/openpickleball/developers): read its [contributing guide](https://github.com/openpickleball/developers/blob/main/CONTRIBUTING.md). Preview it with `uv run zensical serve`. CI runs its tests, `scripts/check_docs.py`, and `uv run zensical build --strict` on every pull request.

## Brand assets

[openpickleball/brand-assets](https://github.com/openpickleball/brand-assets): the logo, colors, fonts, and images. Read the [brand guidelines](https://github.com/openpickleball/brand-assets/blob/main/GUIDELINES.md) first. The OPEN name and logo have no open license.

A logo change starts in the [frontend](https://github.com/openpickleball/frontend) repository, where the logo is generated.

## Organization files

[openpickleball/.github](https://github.com/openpickleball/.github) holds the charter, governance, roadmap, licensing policy, and the organization guide.
