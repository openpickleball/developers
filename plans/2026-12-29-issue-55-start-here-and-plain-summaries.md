# Plan: Add a "Start here" section and plain summaries to long pages (issue #55)

Risk tier: Medium. No application code, so it starts at Low. It is raised once: it edits six pages and adds a test, and no test can check whether the prose is true. A wrong privacy or security claim is cheap to fix but misleads players and partners.

Domain skills: `humanizer`, invoke on the new prose, without changing a fact, a link, or a test phrase. Every other listed skill does not apply: this is Markdown and one pytest file, with no Django, API, authentication, React, Expo, email, payments, or visual design work.

## Approval

The maintainer approved this plan on 2026-12-29, with "Start here" above "The pilot" and in place of "Who this site is for". One sentence changed after that: the Operations summary names the backend, because the steps on that page do not cover the static sites.

Review then found summary sentences that said more than their own pages do, so these were narrowed. The maintainer then chose the final wording of the encryption sentence, on review's recommendation. Steps 1 and 2 of the Contribute path changed again after #56 merged, because the Contributing page now covers every repository. The approach and the criteria are unchanged.

## Acceptance criteria

1. Home has a "Start here" section, after the opening paragraph and before "The pilot", with one short path for each of four readers: contributors; researchers; partners' reviewers; and organizers, volunteers, and possible board members.
2. The contributor path covers choosing a repository, setting it up, and finding an issue, and links the Contributing page.
3. The researcher path links the method, its known limits, the evaluation, and the rating spec, and says that no official version of the spec exists.
4. The reviewer path links Security, Privacy and data, and Operations, in that order, then partner.openpb.org.
5. The last path says what OPEN is, points to what the pilot means, and says how to take part, including how the governing board is chosen.
6. Architecture, Security, Privacy and data, Operations, and Decisions each have a plain summary of a few sentences above the first `##` heading. No technical depth is removed.
7. Home links Discussions, the API reference, the partner sandbox, and the client libraries.
8. The site says exactly once that OPEN does not ask to be a platform's only rating system.
9. The pilot wording follows `CONTRIBUTING.md`, "Writing the site". Nothing implies that an official OPEN rating is live. The summaries do not mention unreleased club features, or whether a switch is on or off (#50, #53).
10. No emojis, no em dashes, nothing loaded from another host, no other rating system named. The full gate passes.

## Files that change

Text is from `origin/main` at a6451ed. Change only what is named here.

### docs/index.md

After the opening paragraph and before `## The pilot`, add:

```markdown
## Start here

Pick the path that fits you. The [glossary](glossary.md) explains the terms.

### Contribute

1. **Choose a repository.** [Contributing](contributing.md#choose-a-repository) says what each one is for, and [Architecture](architecture.md) shows how the parts fit together.
2. **Set it up.** Follow [Your first contribution](contributing.md#your-first-contribution), and the repository's own section on that page.
3. **Find an issue.** Look through the [good first issues](https://github.com/search?q=org%3Aopenpickleball+label%3A%22good+first+issue%22+is%3Aopen+is%3Aissue&type=issues), or ask in [Discussions](https://github.com/openpickleball/.github/discussions).

### Check the method

1. [How a match becomes a rating](match-to-rating.md) explains the method, step by step.
2. [Known limitations](match-to-rating.md#known-limitations) lists what the method does not catch.
3. The [evaluation](https://github.com/openpickleball/evaluation) shows how the engine was tested, and on what data.
4. The [rating spec](https://github.com/openpickleball/rating-spec) will define the official method. No official version exists yet.

### Review OPEN for a platform

1. [Security](security.md): how OPEN protects accounts, data, and ratings.
2. [Privacy and data](privacy.md): what OPEN collects, and who can see it.
3. [Operations](operations.md): how OPEN is run, backed up, and watched.
4. [partner.openpb.org](https://partner.openpb.org): how to connect a platform. Try the [sandbox](https://partner.openpb.org/guides/sandbox/) on your own computer with made-up data, read the [API reference](https://api.openpb.org/api/v1/docs), or use the Python and TypeScript [client libraries](https://github.com/openpickleball/clients).

OPEN does not ask to be your platform's only rating system.

### Take part as an organizer, a volunteer, or a board member

You do not need to write code.

1. **What OPEN is.** The [mission charter](https://github.com/openpickleball/.github/blob/main/CHARTER.md) is one short page: free, transparent, and run by its community.
2. **What the pilot means.** Read [The pilot](#the-pilot), just below.
3. **How to take part.** Organizers: see [how leagues and partners join](https://github.com/openpickleball/.github/blob/main/PILOT.md#how-leagues-and-partners-join). Volunteers: see the [ways to help](https://github.com/openpickleball/.github/blob/main/CONTRIBUTING.md#ways-to-help). The governing board is not seated yet, and the governance document says [how its members are chosen](https://github.com/openpickleball/.github/blob/main/GOVERNANCE.md#selecting-and-removing-members).
```

Remove the section `## Who this site is for`, its three bullets included. Start here replaces it, and nothing links to it. Its description of partners, "apps, league platforms, clubs, and tournaments", is not lost: the partner site says it.

### docs/architecture.md

- Line 3, the opening paragraph, becomes:

  > OPEN is several parts, each with one job. Players and organizers use the web app. Behind it, the backend checks every match, keeps the record, and gives out pilot ratings. The engine does the rating math, and the rating spec will define that math in words. Other platforms can connect to the backend too, once OPEN approves them. A separate status page shows whether OPEN's main public services are up.

- Backend section: "A Django project that holds every record and serves pilot ratings, which are not OPEN ratings." becomes:

  > The backend is where OPEN's records live. It takes in matches, checks them, runs the engine to update ratings, and serves the results as pilot ratings, which are not OPEN ratings. It is a Django project. The details, with the decision behind each:

### docs/security.md

The report paragraph stays first, because a reader with a problem to report needs it at once. Add after it:

> **In short:** OPEN checks who is signing in, and requires a second proof from people whose actions affect others, such as staff, moderators, and anyone who acts for a verified organizer. Some personal details are stored encrypted, and [Encrypted fields](#encrypted-fields) lists them. Sensitive actions go in a log that the app can add to but not change. A partner's application reaches real data only after OPEN's moderators approve it. No system is perfect, so [Known gaps](#known-gaps) links the weaknesses we know about.

### docs/privacy.md

Add before the opening paragraph:

> **In short:** OPEN collects only the data its features need. It never asks for payment details, a street address, or a full birthdate. Signed-in players can see each other's display names, confirmed matches, and pilot ratings, and [What OPEN collects](#what-open-collects) says who can see each detail. A player can get a copy of their data, or delete their account, in the app. Deleting an account removes the personal details on the player's profile. Any matches stay, with the player's ratings and OPEN Code, under the name "Deleted player", because other players' ratings depend on the record.

### docs/operations.md

Add before the opening paragraph:

> **In short:** Volunteers run OPEN. A new release of the backend goes live only after automated checks pass and a person approves the deploy. The database is backed up every day, and a restore from those backups has been tested. A second copy in a separate account is planned and not running yet. The public [status page](https://status.openpb.org) shows whether OPEN's main public services are up.

### docs/decisions.md

Add before the opening paragraph:

> **In short:** This page lists the choices behind OPEN's backend, the part that keeps matches and serves pilot ratings. Each has one sentence and a link to the reasons. It is for looking things up, not for reading from top to bottom: go to the heading that fits your question.

### tests/test_start_here.py (new, Apache-2.0 SPDX line)

See Proof. Reuse `DOCS` from `test_public_pages`.

## Order of work

1. Write `tests/test_start_here.py` and see it fail. 2. `docs/index.md`. 3. The five summaries. 4. The gate. One commit is fine.

## Risks

- **A false claim** is the main one. The sources, all read on 2026-12-29: `security.md` (Signing in, Partner access, Encrypted fields, Audit log), `privacy.md` (the table, Getting a copy, Deleting an account), `operations.md` (Backups and restores), PILOT.md ("run by volunteers"), GOVERNANCE.md, and the homepage of openpb.org ("Already reporting somewhere else? Keep doing it", "no exclusivity") for criterion 8. Each summary only shortens what its own page says.
- **Conflicts with open work.** #50, #51, #53, #56, and #57 edit the same pages. Each summary is one block at the top. #57 keeps every heading and anchor on `match-to-rating.md`, so the Known limitations link stays valid.
- **Start here goes above The pilot**, not between it and the status. The notice bar already carries the pilot wording on every page, and `test_home_explains_the_pilot_before_the_status` reads everything between those two headings, so text there could satisfy it by accident.

Not done: no change to `match-to-rating.md` (#57) or `contributing.md` (#56), no `nav` change, no change to the glossary.

## Proof

| Criterion | Test |
| --- | --- |
| 1 | The four `###` headings are inside `## Start here`, which comes before `## The pilot` |
| 2 to 5, 7 | Each path's section contains its links; the reviewer path has its links in order |
| 6 | Each of the five pages has at least three sentences of text before its first `##`; four of them have a paragraph that starts `**In short:**`; the Architecture opening names the web app, the backend, the engine, the rating spec, and the status page |
| 8 | "only rating system" appears once across `docs/` |
| 9, 10 | The existing `test_pilot_wording.py` and `test_public_pages.py`, then review |

Measured on the default branch: `grep -rn "only rating system" docs` finds nothing. `In short:` appears once, in the middle of a line in `match-to-rating.md`, and in none of the five pages. The Markdown above was also applied to a scratch copy (Home and four summaries, not the Architecture edits): the 254 existing tests, the check script, and the strict build all passed.

Gate, in order: `uv run pytest`, `uv run python scripts/check_docs.py`, `uv run zensical build --strict`. Also `uvx ruff check` and `uvx ruff format --check` on the new test.

Live drive: `uv run zensical serve`, then open Home and the five pages at desktop and phone width. Click each Start here link, and check that external links and their anchors open.
