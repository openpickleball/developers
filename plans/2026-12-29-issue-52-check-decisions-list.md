# Plan: Check on a schedule that the Decisions page lists every backend record (issue #52)

Status: approved by the maintainer on 2026-12-29, with the risk tier lowered to Low and a daily schedule.

Risk tier: Low, lowered from High by the maintainer. The work-issue rules force High for any scheduled job, but this one only reads, holds no secret, publishes nothing, and is not a required check.

Domain skills: none apply. There is no framework, UI, API, data, or authentication code. The implementer uses test-driven development.

## Acceptance criteria

1. `scripts/check_decisions.py --adr-dir <folder>` compares the record numbers in the folder's file names with the numbers of the entries in `docs/decisions.md`. It exits 0 when they match.
2. It exits 1 when they differ, with one line for each: a record missing from the page, an entry with no record, and a number the page calls "not in use" that now has a record.
3. It exits 2, never 0, when it cannot compare: the folder is missing, cannot be read, or holds no records, a `.md` file in it other than `README.md` has no record number, or the page is missing, cannot be read, or has no entries.
4. `.github/workflows/decisions.yml` runs it every day and by hand. It fails when the script fails or when the backend cannot be fetched. Actions are pinned by commit SHA with the version in a comment, permissions are `contents: read`, and no secret is used.
5. The required `build` and `sign-off` jobs do not change, and neither runs the comparison with the real backend.
6. The tests use made-up lists and no network.
7. The comment at the top of `pages.yml` and the "Deploys" section of `CONTRIBUTING.md` say what happens today: DigitalOcean App Platform serves dev.openpb.org and currently deploys on every push to `main`, and the Pages workflow publishes a separate copy at openpickleball.github.io/developers.

## Files that change

- `scripts/check_decisions.py`: new. SPDX line, type hints, standard library only.
- `tests/test_check_decisions.py`: new, in the style of `tests/test_check_docs.py` (runs the script as a command on temporary files).
- `.github/workflows/decisions.yml`: new.
- `.github/workflows/pages.yml`: the comment on lines 1 and 2 only.
- `docs/stack.md`: one sentence that made the same out-of-date claim about deploys. Added after review found it.
- `CONTRIBUTING.md`: the "Deploys" correction, and two sentences on the new check: what it means when it fails, and the command to run it against a local backend checkout.

## Order of work

1. Write the tests and see them fail because the script does not exist.
2. Write the script.
   - Arguments: `--adr-dir` (required) and `--page` (default `docs/decisions.md`).
   - Records: files directly in the folder named `NNNN-<slug>.md`. `README.md` is skipped. Any other `.md` file is an error (exit 2), so a new naming style cannot hide a record.
   - Entries: lines that start with `- [ADR NNNN](`. Mentions of other records inside a summary do not count.
   - Not in use: every four-digit number in a sentence of the form `Number 0122 is not in use.` or `Numbers 0122 and 0164 are not in use.`, commas included. ADR 0054's summary also contains "not in use" and must not match.
   - A number that is called not in use but has a record gets that one message, not a second one saying it is missing.
   - Any file error is caught in one place, in `main`, and exits 2.
   - Messages go to stderr, in number order. A success prints the count, so the log shows that something was compared.
3. Write the workflow.
   - Triggers: `schedule` with `cron: "27 8 * * *"`, `workflow_dispatch`, and `pull_request` limited to the paths of this script, its tests, and this workflow. The path filter tests the workflow before merge and on an action update. `docs/decisions.md` is left out of it, so a wording change there never turns red over a new backend record.
   - One job, `decisions`, with `timeout-minutes: 5`. A concurrency group cancels older runs of the same pull request.
   - Steps: check out this repository; check out `openpickleball/backend` at `ref: main` into `backend/` with `sparse-checkout: docs/adr`; run `python3 scripts/check_decisions.py --adr-dir backend/docs/adr`. Both checkouts use the SHA already pinned in `pages.yml` and `persist-credentials: false`.
   - No `continue-on-error`. A comment at the top says never to make it a required check, and why.
4. Correct the `pages.yml` comment and `CONTRIBUTING.md`.

## Risks

- The page's format could change so that no entry is found. That is exit 2, not a pass.
- The "not in use" sentence could be reworded. Then that number is not recognized, but a record that appears under it is still reported as missing, so the check does not go quiet.
- The check goes red whenever the backend adds a record, and stays red until the page is updated. That is its purpose.
- GitHub emails a scheduled failure only to the person who last changed the schedule, and turns off schedules in a public repository after 60 days with no activity. Both are accepted here.
- #55 (merged) added a summary at the top of `decisions.md`, and #58 is editing the diagrams bullet in `CONTRIBUTING.md`. This plan touches neither, so keep the `CONTRIBUTING.md` edits away from that bullet.

## Not done here

- No check that a summary is still right. The issue keeps that by hand.
- No issue opened by the job: that needs write permission, and the issue asks for read-only.
- No GitHub API call. A checkout needs no paging or JSON handling, and it fails by itself when the fetch fails.
- A backend number with no file that the page does not mention is not reported. The issue compares the two lists, and they agree on it.
- `CLAUDE.md` is not edited. It needs three changes: name the new script and workflow, and correct "A merge to `main` does not update the live site".

## Proof

| Criterion | Proof |
| --- | --- |
| 1 to 3 | Tests on made-up lists: match, missing, extra, "not in use" that exists (one number and several), both problems at once, a summary that mentions another record, ADR 0054's wording, and each exit 2 case |
| 1, 2 | By hand: the script against the real backend records, with today's page and with the page from before #51 |
| 4 | The workflow runs on this pull request through its path filter, green. By hand: a checkout of a repository that does not exist fails, and an empty folder exits 2. After merge, a maintainer runs it once by hand |
| 5 | `git diff` of `pages.yml` shows comment lines only, and `dco.yml` is unchanged |
| 6 | The tests never name a host or a real checkout |
| 7 | Read against the comment on #49 that found the deploy on push |

The full gate is `uv sync --locked`, `uv run pytest`, `uv run python scripts/check_docs.py`, and `uv run zensical build --strict`, plus `ruff check` and `ruff format --check` on the new files.

Measured on `main` (0f1284a) with the backend at b1736512, on 2026-12-29, by a short trial script that used the parsing rules above:

- Today's page: 176 entries, 176 records, no difference. Every bullet on the page is an entry, and every entry's link names the record's current file.
- The page from before #51 (96f9500): 164 entries. Missing: 0164 and 0167 to 0177. No extra. It said "Numbers 0122 and 0164 are not in use", so it is a real example of the missing and "not in use" rules.
- A shallow sparse clone of the public backend, `docs/adr` only, with no credentials: 1 second.
- The repository's tests: 303 passed.
