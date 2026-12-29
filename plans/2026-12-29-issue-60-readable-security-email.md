# Plan: Make the security email address readable without JavaScript (issue #60)

Risk tier: Low. One line of page source and one new test file. A build shows the whole effect in the repository. What Cloudflare does with it can only be seen after a deploy.

Domain skills: none apply. There is no framework, API, data, or authentication code here, and nothing changes on screen.

## Acceptance criteria

1. In the built `security/index.html`, the link to `security@openpb.org` and its text sit between `<!--email_off-->` and `<!--/email_off-->`. Readers see the same page as before.
2. A test builds the site and fails if any built HTML page holds an email address outside such a pair. The failure names the page and the address, and says how to fix it.
3. The test cannot pass by matching nothing: it runs on planted bad and good strings, and it checks that the built Security page holds the address.
4. The tests, the check script, and the strict build pass. The build command does not change.
5. After the deploy, `curl -s https://dev.openpb.org/security/` shows the address. This can only be checked once a maintainer deploys the sites app, so the pull request says so.

## Files that change

- `docs/security.md`, line 3: put the two comments directly around the `mailto:` link.
- `tests/test_email_addresses.py`: new, with the SPDX line and type hints, in the style of `tests/test_public_pages.py`.

## Order of work

1. Write the test file.
   - A helper `unwrapped_addresses(html: str) -> list[str]` removes each `<!--email_off-->...<!--/email_off-->` span from the raw HTML (non-greedy, across lines), then unescapes character references, then returns every email address left. The order matters: Markdown writes `<name@example.com>` links as character references, and an escaped comment in a code sample does not protect anything.
   - A module-scoped fixture copies `mkdocs.yml`, `docs/`, `diagrams/`, and `overrides/` to a temporary folder and runs `zensical build --strict` there with `sys.executable -m zensical`, or the `zensical` script beside it if the module does not run. It never touches the repository's own `site/`.
   - One test checks every built `*.html` file. One checks that the built `security/index.html` holds `security@openpb.org`. Parametrized tests cover planted strings: a plain address, a `mailto:` link, an address written as character references, an address after a closed pair, an opening comment with no closing one, and wrapped forms that must pass.
2. Run it and see the site test fail on `security/index.html` only. Commit it red.
3. Add the comments to `docs/security.md` and see it pass.

## Risks

- Zensical could drop the comments in a later version. The test reads the built page, so it would fail.
- The build in the test adds a little time. A build takes under a second.

## Not done here

- No build step that wraps addresses, as the partner docs have. The site shows one address, and a step would need a new build command in the backend's `.do/sites.yaml`.
- No hosting change. The Cloudflare edge that hides the address belongs to DigitalOcean App Platform, not to OPEN's own Cloudflare zone, so a zone setting would not help (openpickleball/partner-docs#60). If the comments do not work once deployed, the fallback is `disable_email_obfuscation: true` in the backend's `.do/sites.yaml`.
- No line in `CONTRIBUTING.md`. Issue #49 is editing it now, and the test's failure message gives the same instruction.

## Proof

Measured on `main` (73c8b82) on 2026-12-29:

- `uv run zensical build --strict`, with the comments added by hand to `security.md`: `site/security/index.html` holds `Email <!--email_off--><a href="mailto:security@openpb.org">security@openpb.org</a><!--/email_off-->, or open`. The search index text is unchanged: `Email security@openpb.org, or open`. The edit was then undone.
- `curl -s https://dev.openpb.org/security/`: the address is served as `/cdn-cgi/l/email-protection` and `[email&#160;protected]`.

Criteria 1 to 3 are covered by `tests/test_email_addresses.py`. Criterion 4 is the gate: `uv run pytest`, `uv run python scripts/check_docs.py`, `uv run zensical build --strict`.
