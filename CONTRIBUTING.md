# Contributing to the developer site

This guide adds to the [organization contributing guide](https://github.com/openpickleball/.github/blob/main/CONTRIBUTING.md). Read both. If you use AI tools, follow its [AI-assisted contributions](https://github.com/openpickleball/.github/blob/main/CONTRIBUTING.md#ai-assisted-contributions) section, which also explains `CLAUDE.md`.

## Preview locally

You need [uv](https://docs.astral.sh/uv/getting-started/installation/). It installs Python 3.13 and the pinned [Zensical](https://zensical.org) packages for you.

```bash
uv sync
uv run zensical serve
```

The site is then at http://localhost:8000. Before you open a pull request, run the same checks CI runs, in the same order:

```bash
uv run pytest
uv run python scripts/check_docs.py
uv run zensical build --strict
```

The strict build fails on a link to a missing page or a missing anchor. The check script, `scripts/check_docs.py`, fails on a page missing from the navigation, a navigation entry that is not a file in `docs/`, an absolute link such as `/stack/`, a link to a directory such as `stack/`, or a relative link to a file that does not exist. It also fails on a page with no description, or with another page's, and when the list of pages under `llmstxt` in `mkdocs.yml` does not match `nav` and the pages' descriptions. CI runs it next to the build.

## Writing the site

- Pages live in `docs/`. Add a new page to `nav` in `mkdocs.yml`.
- Each page starts with front matter that holds its `description`, one plain sentence. Search engines and `llms.txt` show it. Write the same words under `llmstxt` in `mkdocs.yml`, where the pages are in `nav` order. Put the sentence in double quotes if it has a colon.
- Plain, short sentences. No emojis and no em dashes. Prefer "player", "match", and "organizer" over generic words like "user".
- Link to each repository's decisions (ADRs, `CONTEXT.md`, the rating spec) instead of copying them. A one-sentence summary is fine.
- Check every claim against the repository it describes, on `main`. Mark each step of how a match becomes a rating as implemented or planned.
- Keep the status notice as it is in `overrides/main.html`, which is its one source. `README.md` and `markdown_description` in `mkdocs.yml` quote it word for word, and a test fails when a quote differs. The engine is the reference implementation of the OPEN rating method, and its outputs are not OPEN ratings.
- Where a page explains the pilot, say together that confirmed matches carry over and that ratings can change. Say "confirmed": pending, disputed, and voided matches do not count. Link the [pilot notice](https://github.com/openpickleball/.github/blob/main/PILOT.md) for dates instead of copying them.
- An app shows a player the rating, the label "Pilot rating", and its reliability. Use the word `provisional` only as the name of the API field.
- Load nothing from another host: no web fonts, CDN scripts, Mermaid, or remote images. The site must load while every OPEN service is down.
- Diagrams are SVG files in `diagrams/`, which a page pulls in with a `--8<-- "<name>.svg"` line inside a figure. Use the existing figures and SVGs as the model: they carry the attributes for screen readers and keyboard scrolling that the tests require. Take colors from the classes in `docs/stylesheets/diagrams.css`, never hard-coded, so they follow light and dark mode. Draw planned parts dashed and implemented parts solid, with a legend. A diagram is one column, 320 units wide, so it fits a phone: look at it at phone width (375 pixels) in light and dark mode. Its `desc` must cover everything drawn. Keep blank lines out of the figure and the SVG. `zensical serve` does not watch `diagrams/`: after editing an SVG, change the page that includes it to see the edit.

## Hard rules

- No real player data, anywhere. Use made-up names and OPEN Codes, such as `P-7K3M-QX9H`.
- Never name another rating system. Say "standard external rating system".
- Publish how OPEN works, but no secrets, internal hosts, or exact limits of an abuse defense. The [publishing rule](https://github.com/openpickleball/backend/issues/579) has the full list. `tests/test_public_pages.py` catches only some hosts, addresses, and email addresses, and any OPEN Code that is not on its short list of made-up ones. It cannot spot a secret, a limit, a person's name, or other internal hosts, so check for those yourself.

## Sign off your commits

Every commit needs a [DCO](https://developercertificate.org/) sign-off: `git commit -s`. A check rejects pull requests with unsigned commits.

## Deploys

Every pull request runs the tests, the check script, and the strict build. OPEN's [sites app](https://github.com/openpickleball/backend/blob/main/README.md#sites-app) on DigitalOcean App Platform serves [dev.openpb.org](https://dev.openpb.org), and it currently deploys on every push to `main`. So a merge to `main` updates the live site. The Pages workflow (`.github/workflows/pages.yml`) also publishes each push to `main` as a separate copy at [openpickleball.github.io/developers](https://openpickleball.github.io/developers/).

## The daily decisions check

The Decisions workflow (`.github/workflows/decisions.yml`) fails when `docs/decisions.md` and the backend's records do not match, or when it cannot compare them, and its log says which. To run it against a local backend checkout, use `uv run python scripts/check_decisions.py --adr-dir ../OPEN-backend/docs/adr`, with the path to your checkout.
