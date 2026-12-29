# Plan: Add four diagrams, and make the existing two fit a phone (issue #58)

Status: approved by the maintainer on 2026-12-29, with one single-column layout for every width, risk tier Medium, and one pull request for all six diagrams, including the two corrections (the unpublished rating spec drawn as planned, and audit events kept in every case).

Risk tier: Medium, set by the maintainer. The workflow's count gives High: no test can show how a diagram looks, it redraws two existing diagrams, and it touches more than a few files. A mistake is cheap to fix, and issue #14, the closest earlier work, was Medium.

Domain skills: `humanizer`, invoke on new prose. `dataviz`, `frontend-design` and `impeccable`, not applicable: these are flow diagrams in the existing SVG pattern and classes, with no chart and no new visual style. Django, API, authentication, Celery, React, Expo, email and payment skills, not applicable: no application code.

## Acceptance criteria

1. Four new SVGs are in `diagrams/`, each on its page: match statuses and live update versus replay on `match-to-rating.md`, account deletion on `privacy.md`, and repositories on `contributing.md`.
2. All six diagrams fit without sideways scrolling at 320, 360 and 375 pixel viewports, and no text is drawn outside its box or the `viewBox`. At a 375 pixel viewport, text is at least 12 pixels.
3. All six are readable in light and dark mode at phone and desktop widths.
4. Each has `role="img"`, a title, and a desc that covers everything drawn, because #59 will publish the desc in place of the diagram. The page has text beside it with the same meaning.
5. Implemented parts are solid, planned parts are dashed, and each diagram has a legend.
6. Nothing loads from another host. Colors come only from the classes in `diagrams.css`.
7. Terms match the pages, and the partner docs' `submitted-matches.md`: pending, confirmed, disputed, voided, replay. The rules in `test_pilot_wording.py` hold.
8. The deletion diagram includes the club data from #53: club roles, club memberships, and reports go; a club and its picture stay.

## Decisions the maintainer approved

- **One layout for every width.** Each SVG is a single column, 320 units wide, shown at up to 400 pixels. On a desktop the diagrams become narrower and taller than today. The alternative is a wide and a narrow drawing in each SVG, switched by CSS. That doubles what has to stay true, and puts two copies in the page.
- **One pull request.** The CSS change affects all diagrams at once, so splitting it would leave some of them broken between merges.

## Files that change

- `docs/stylesheets/diagrams.css`: `.open-diagram svg` gets `min-width: 260px` and `max-width: 400px`. The figure keeps `overflow-x: auto` and `tabindex="0"`, as a fallback for a screen narrower than that. No new color class.
- `diagrams/architecture.svg`, `diagrams/match-to-rating.svg`: redrawn at `viewBox="0 0 320 H"`. Ids and prefixes stay.
- New: `diagrams/match-statuses.svg` (prefix `status-`), `diagrams/live-and-replay.svg` (`replay-`), `diagrams/account-deletion.svg` (`deletion-`), `diagrams/repositories.svg` (`repos-`).
- `docs/architecture.md`: the text names the parts it left out and the diagram draws, such as Postgres, Valkey, the email provider, and the admin.
- `docs/match-to-rating.md`, sections 5 and 9; `docs/privacy.md`, "Deleting an account"; `docs/contributing.md`, "Choose a repository".
- `tests/test_diagrams.py`, `tests/test_diagram_planned_links.py`, `tests/test_match_pages.py`.
- New: `tests/test_diagram_lists.py` (no list reads as complete when the backend has more), `tests/test_diagram_label_room.py` (labels keep clear of arrows with text 8% wider), `tests/test_diagram_box_room.py` (text in a box has 10 units spare on each side) and `tests/test_diagram_page_text.py` (a page's text says what its diagram draws).
- `CONTRIBUTING.md`, the diagrams bullet: a diagram is one column, 320 units wide, and is checked at phone width.

## What each diagram says

Font sizes stay 14, 13 and 12.5 units. Measured in the site's font, a 13 unit line of 45 characters is about 262 units, so keep a line under about 48 characters, and shorter inside a box.

**match-statuses.svg.** Boxes: pending, confirmed, disputed, voided. The arrows are the usual ways, not all of them, and the drawing, the desc and the page say so. Arrows:

- recorded to pending: it waits for its players
- recorded to confirmed: from a trusted sender
- pending to confirmed: a player on each team confirms, or a moderator releases a trial match
- pending to disputed, and confirmed to disputed: a player disputes it
- disputed to confirmed: settled, and the score stands
- disputed to its earlier status, pending or confirmed: the dispute is withdrawn. The condition "if confirmed before" belongs only to the withdrawal, so that label puts "score stands" last
- disputed to voided: settled as wrong, corrected, or not settled in 30 days
- pending to voided: withdrawn, corrected, or not confirmed in 30 days
- confirmed to voided: withdrawn or corrected

Notes: only a confirmed match can count, and not while a possible duplicate holds it. Voided is final. A correction is a new match.
Exceptions, named in the desc and on the page but not drawn: an organizer past its trial confirms a player's report alone, by sending the same match, a moderator voids many matches at once, a revoked application's waiting trial matches are voided, and OPEN voids some repeats.
Source: backend `apps/matches/workflow.py`, module docstring, `withdraw_dispute`, `resolve_dispute`, `start_revocation_void`, and the two expiry functions; `_confirm_pending_duplicate` in `services.py`, for the player's report; `can_confirm_as_organizer` in `permissions.py`, which refuses an organizer's own trial matches even after the trial; ADRs 0032 and 0128. Section 5 gets a short list, "What moves a match", with the same transitions. It names the exceptions, links the source of each, and calls 30 days the default.

**live-and-replay.svg.** Two paths, stacked, that end at one "pilot ratings" box.

- A match is confirmed, then live update: rates that one match, if it counts, on top of the current ratings, soon after. The next replay can change the result. The desc adds that a match a player reported is not rated until a player on each team has confirmed it, even when an organizer confirmed it alone, so that it agrees with the match-statuses desc (`match_teams_confirmed` in `apps/matches/signals.py`).
- Usually one of these: a counted match is voided, corrected, disputed or put on hold; a held match counts again; a live update cannot add a match, such as one out of date order; or the scheduled day comes. Then full replay: starts every player from their seed and rates every counted match again, in date order. The result replaces the live one, and its provenance is stored.

Source: ADRs 0027, 0028 and 0060, `MatchChange` in `apps/matches/signals.py`, and `update_ratings_for_match` in `apps/ratings/services.py`. A maintainer can also recompute by hand, so the list says "usually". Place it at the end of section 9, with two sentences before it: one compares the two, and one says what usually starts a replay. Sections 9 and 10 already hold the rest.

**account-deletion.svg.** Three parts.

- The main things that go at once, not all of them: email addresses, password hash, sessions, two-factor methods and passkeys; waiting data export; organizer and club roles, club memberships; reports the player made; links to partner apps; personal details on the profile.
- Does a match or rating depend on the profile? No: the profile is deleted too. Yes: it stays as "Deleted player", with its OPEN Code, matches and ratings.
- Some things stay either way, such as: a club and its picture; audit events.

Source: backend `apps/accounts/deletion.py`, module docstring. The page lists audit events only under "Otherwise these stay", but the code keeps them in both cases. Correct that bullet in the same change. The emptied account row stays only when something still points to it.

**repositories.svg.** One question, "What do you want to work on?", and four groups.

- The app and its data: Backend, Frontend, Clients
- The rating method: Rating spec, Engine, Evaluation
- Guides and rules: Partner docs, This site, Organization files
- Design and uptime: Brand assets, Status

Names match the 11 table rows. Place it above the table, with a sentence that names the four groups and their repositories. All repositories exist, so all are solid.

**architecture.svg.** Same content in one column. The partner box keeps two separate solid arrows, `/oauth/` and `/api/v1/`, which `test_diagram_partner_arrows.py` checks. One correction: the box now says that the engine implements a spec version, but no version is published (rating-spec README, and `architecture.md`, "Rating spec"). Draw that box dashed, and say that the spec will be the official definition. Partner tokens are for matches, ratings "and more", and the three services are the main ones: the backend has other scopes and also stores pictures elsewhere.

**match-to-rating.svg.** Same content: five steps down the page, the ledger, two paths, ratings.

## Order of work

1. Tests first, seen failing: the new names and prefixes, the 320 unit `viewBox`, the CSS width limits, a legend in each diagram, and every `od-name` text present in the desc.
2. CSS and the two existing diagrams.
3. The four new diagrams with their page text, one commit each.
4. `CONTRIBUTING.md`, then the gate and the live drive.

## Risks

- **A diagram says something the code does not do.** This is the largest risk. Check each arrow against the named source, not only the page.
- **Text overflows a box.** Fonts differ between systems, so leave at least 10 units spare on each side, and break a label between two arrows into short lines, so that text 8% wider touches nothing. `test_diagram_box_room.py` estimates the room from character widths, and the live drive measures every text element.
- **Conflicts.** #51 and #55 are merged, and this branch starts from them. The summary #55 added to `privacy.md` says that matches stay, with the player's ratings and OPEN Code, as "Deleted player": the deletion diagram must agree with it. #52 edits "Deploys" in `CONTRIBUTING.md` at the same time. #57's second pull request is blocked on an engine release. #54 changes parameter set names. No diagram names a parameter set or a starting rating, so neither makes one wrong.
- **Not chosen:** links inside an SVG (the tests forbid `href`), and removing the figure's `tabindex`.

## Proof

- Criteria 1, 4, 5 and 6: `tests/test_diagrams.py`, `test_diagram_planned_links.py`, `test_diagram_partner_arrows.py`, `test_public_pages.py`.
- The page's text beside each diagram, part of criterion 4: `test_diagram_page_text.py`, and a read of each drawn item against the page.
- What the lists and exceptions say: `test_diagram_lists.py`, `test_match_pages.py`. Room for the labels and in the boxes, part of criterion 2: `test_diagram_label_room.py`, `test_diagram_box_room.py`.
- Criterion 7: `test_pilot_wording.py`, and a read against `submitted-matches.md`.
- Criteria 2 and 3: a browser drive of the built site for all six diagrams, at 320, 360, 375, 768 and 1280 pixels, in light and dark mode, with a screenshot of each. A script checks that the figure's `scrollWidth` equals its `clientWidth`, and that each text's box is inside the `viewBox` and its rect. Also check 200% zoom.
- Gate, as CI runs it: `uv sync --locked`, `uv run pytest`, `uv run python scripts/check_docs.py`, `uv run zensical build --strict`. Lint: `uvx ruff check` and `uvx ruff format --check` on the changed tests.

Measured on `origin/main` at 96f9500, in headless Chrome on the strict build: 303 tests pass. At 320, 360 and 375 pixel viewports the figures are 273, 313 and 328 pixels wide (a scrollbar takes 15), and both SVGs are 640, so both scroll. At 768 and 1280 neither scrolls.
