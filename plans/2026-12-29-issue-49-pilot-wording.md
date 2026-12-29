# Plan: Say what the pilot means, and drop the cancelled reset (issue #49)

Risk tier: Medium. No application code, so it starts at Low. It is raised once: it touches several pages, a diagram, and the notice on every page, and no test can check whether the prose is true. A wrong claim is cheap to fix but misleads players and partners. The wording and the rules come from "Decided by the maintainer" in the issue.

Domain skills: none applicable. This is Markdown, one theme template block, one SVG label, and a pytest file. The Django, django-ninja, allauth, Celery, FastAPI, React, React Native, Expo, Brevo, and frontend design skills do not apply.

## Acceptance criteria

1. The notice on every page is exactly: "No official OPEN rating is live. Pilot ratings are unofficial and can change. Confirmed matches recorded in the pilot carry over and count toward official ratings." Its one source is `overrides/main.html`. `README.md` quotes it, and a test fails when the two differ.
2. Home has a short, plain pilot section before the status detail. It links the pilot notice and gives no date.
3. Home and the glossary say together that confirmed matches carry over and that ratings can change. They say "confirmed", and that pilot ratings themselves do not carry over.
4. Home says what an app shows a player: the rating, the label "Pilot rating", and its reliability.
5. No page or diagram uses the word "provisional" except as the API field name, in code format, explained in plain words.
6. No page says that a reset will erase records. Decisions says that the reset in ADR 0152 was cancelled on December 28, 2026, and links the comment on backend#711 that cancelled it, because the issue's title and body still describe the reset.
7. The privacy page stays at policy version 31, because openpickleball/frontend#986 is still open, and says how that version differs.
8. `CONTRIBUTING.md` states the same rules.
9. A test fails if the reset or the old labeling rule comes back.
10. Nothing implies that an official OPEN rating is live or validated. No emojis, no em dashes, nothing from another host. The full gate passes.

## Files that change

Line numbers are from `origin/main` at 73c8b82. Change only what is named here.

### overrides/main.html

Line 4 becomes the notice in criterion 1, on one line.

### docs/index.md

- After the opening paragraph and before `## Current status`, add:

  ```markdown
  ## The pilot

  OPEN's pilot is a small first run, in which a few real leagues and partner platforms will send in real match results. It has not opened yet.

  - **Confirmed matches carry over.** They count toward official ratings once those start, and so do confirmed matches recorded before the pilot opens. Pending, disputed, and voided matches do not count.
  - **Pilot ratings can change.** They are unofficial, and they do not carry over. Official ratings will be calculated again from the whole record of matches.

  The [pilot notice](https://github.com/openpickleball/.github/blob/main/PILOT.md) has the dates, how to join, and what happens to a player's data.
  ```
- 7: the box title becomes "No official OPEN rating is live".
- 9: "OPEN publishes no ratings yet." becomes "OPEN publishes no official ratings yet." Replace the sentence that starts "An app may show them to players only as provisional ratings" with: "An app that shows a pilot rating to a player shows three things: the rating, the label "Pilot rating", and its reliability. It never calls it an OPEN rating. Ratings are rebuilt by a full replay when the parameters are retuned."
- 13: replace "They are not OPEN ratings, and they can change. Every rating is a pilot rating today, though OPEN's pilot has not opened yet." with "They are not official OPEN ratings, and they can change, but the confirmed matches behind them carry over. Every rating is a pilot rating today, though OPEN's pilot has not opened yet."
- 17: replace the first three sentences with "OPEN will use matches from the pilot to test and improve the engine." Keep the roadmap sentence.

### docs/glossary.md

- 45, Pilot Rating: the first two sentences become "a Rating that OPEN shows before any official OPEN rating is live. It is unofficial, it can change, and it does not carry over: official ratings will be calculated again from the whole Ledger." Keep the rest.
- 46, Pilot: "Ratings in the pilot will not be OPEN ratings." becomes "Confirmed Matches recorded in the pilot carry over and count toward official ratings. Pilot Ratings are unofficial and can change."
- 58, Live Update: becomes "a rating change applied when a Match arrives, between Replays. The next Replay can change it. The API's `provisional` field is true on a Rating until a Replay has taken in its latest changes."

### docs/match-to-rating.md

- 139: replace the two sentences from "These live updates are provisional." to "an authoritative one." with: "The next replay works the rating out again, so it can still change. The backend counts the live updates since the last replay, and the API's `provisional` field is `true` until a replay has taken them in. The field is for developers: do not show the word to players. OPEN's own rating card and rating change emails do not ([ADR 0167](https://github.com/openpickleball/backend/blob/main/docs/adr/0167-no-provisional-label-for-readers.md))."

### diagrams/match-to-rating.svg

- 3 (`desc`): "live update (provisional)" becomes "live update (until the next replay)".
- 31: "(provisional)" becomes "(until the next replay)". Not named in the issue. It is the same word on the same page, and the test in criterion 9 reads diagrams.

### docs/privacy.md

- 3: add at the end: "One thing differs: version 31 still describes a reset before the pilot, which was cancelled on December 28, 2026 ([backend#711](https://github.com/openpickleball/backend/issues/711#issuecomment-8168372685))." The version number stays 31.
- 80: "Audit events are kept for good, except that one reset before the pilot opens erases everything recorded before it." becomes "Audit events are kept for good."

### docs/decisions.md

- 199: the sentence becomes "This record planned to erase everything recorded before the pilot, but that reset was cancelled on December 28, 2026, so accounts and matches stay ([backend#711](https://github.com/openpickleball/backend/issues/711#issuecomment-8168372685))." The line must still match `ADR_ENTRY` in `tests/test_public_pages.py`.

### README.md

- 7: becomes "> **Project status:** OPEN is in early development. <the notice> The rating engine is the reference implementation of the OPEN rating method, and its outputs are not OPEN ratings."

### CONTRIBUTING.md

- 30: becomes "Keep the status notice as it is in `overrides/main.html`, which is its one source. `README.md` quotes it word for word. The engine is the reference implementation of the OPEN rating method, and its outputs are not OPEN ratings."
- Add after it: "Where a page explains the pilot, say together that confirmed matches carry over and that ratings can change. Say "confirmed": pending, disputed, and voided matches do not count. Link the [pilot notice](https://github.com/openpickleball/.github/blob/main/PILOT.md) for dates instead of copying them."
- Add after that: "An app shows a player the rating, the label "Pilot rating", and its reliability. Use the word `provisional` only as the name of the API field."

### tests/test_pilot_wording.py (new)

Carries the SPDX line. Follow the style of `tests/test_public_pages.py`: small typed rule functions, and each rule also runs on a planted bad string. Reuse `public_files` from there if the test layout allows an import; `tests/diagram_rules.py` shows how a shared helper is imported.

- The announce block's text equals the notice, and `README.md` contains it.
- Label rule, on every public file and `README.md`: "provisional" in any case, outside code (inline or fenced) and link targets, is a problem. ADR 0167's file name holds the word, so targets are skipped. Planted: the old sentence from Home line 9.
- Reset rule, on the same files: a line that speaks of the pilot and of erasing or wiping, of a reset, of recreating the database, or of deleting everything or the database, is a problem unless the sentence that speaks of the reset says that it was cancelled. Link targets are skipped, because ADR 0152's file name holds "pilot-reset". Planted: the old sentences from privacy line 80 and decisions line 199, and the same claim worded with "wipe" and "deleted". A reworded claim about deleting accounts or matches is left to review, because the same words also describe one player's account deletion. The rule is a tripwire for the likely wordings, not a parser: it can miss a rewording ("delete the whole database"), and it can flag a true sentence that puts "database" or "everything" before "deleted", which then needs other words. It must accept plain sentences about one player's account deletion, "reset a password", "a rating reset", and "recreational".
- Home's pilot section comes before `## Current status`, links the pilot notice, says "carry over", "confirmed", and "can change", and names no year. The glossary's Pilot entry says all three too.

## Order of work

1. Write the tests, see them fail on today's text for the expected reason, and commit them red.
2. Change the pages, the notice, the diagram, and the guides. Run the gate.
3. Look at the result in a browser.

## Risks

- Saying that every match counts. The text says "confirmed" each time.
- Contradicting the live Privacy Policy. Version 31 describes the reset until openpickleball/frontend#986 is published, so the privacy page says so.
- The longer notice takes more lines on a phone. It was decided by the maintainer, so the wording stays. The live drive looks at 320 pixels.

## Left out on purpose

- `CLAUDE.md`. The issue lists it, but it holds the instructions that agents follow here, so the maintainer changes it himself or says so directly. The pull request gives the proposed text.
- The policy version on `docs/privacy.md` line 3, and the sentence this plan adds there. Both change once openpickleball/frontend#986 is published.
- So the pull request says "Refs #49", and the issue stays open for those two.
- "No OPEN rating is live" on other pages. It is still true.
- ADR 0167 and later on the Decisions page: issue #51. `docs/security.md`: issue #60.

## Proof

| Criterion | Proof |
| --- | --- |
| 1, 2, 3, 5, 6, 9 | `tests/test_pilot_wording.py`, seen to fail first |
| 4, 7, 8 | Read the diff against this plan |
| 10 | The full gate, and a live drive of Home, the glossary, the privacy page, and the match-to-rating page at 320 and 1280 pixels wide, in light and dark |

Measured on `origin/main` at 73c8b82 with `grep -rniE "provisional|reset" docs diagrams overrides README.md`:

- "provisional" is on `index.md` 9, `glossary.md` 58, `match-to-rating.md` 139 (twice), and `match-to-rating.svg` 3 and 31, never in code format.
- The pilot reset is on `privacy.md` 80 and `decisions.md` 199. The other matches are password resets (`security.md`, `architecture.md`, `stack.md`), "a rating reset" (`index.md` 21), and the file name in ADR 0152's link.

Sources: `PILOT.md` ("Matches are permanent"), the comment of 2026-12-28 on backend#711, ADR 0167, `CONTEXT.md` ("Pilot Rating"), and the `provisional` property in the backend's `apps/ratings/models.py`, which is also true for a rating that was never replayed.
