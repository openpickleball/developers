# Plan: Docs drift review 2026-12-26 (issue #44)

Risk tier: Medium. No application code, so it starts at Low. It is raised once: it touches ten pages and one diagram, and no test can check whether the prose is true. A wrong privacy or security claim is cheap to fix but misleads players and partners.

Domain skills: none applicable. This is Markdown and one text line in an SVG. The Django, django-ninja, allauth, Celery, FastAPI, React, React Native, Expo, Brevo, and frontend design skills do not apply: no application code, layout, or style changes.

Sources, all read on 2026-12-26: backend `origin/main` `1d83a1f0` and tag `v0.2.0` (the latest release, 2026-12-19), engine tag `v1.1.0` (`origin/main` `1595cf8`), frontend `origin/main` `09fc1c4f`, the `status`, `partner-docs`, and `rating-spec` repositories, the roadmap, the live OpenAPI document, and the published Privacy Policy (version 31).

Local checkouts are in `/home/bradstricherz/PycharmProjects/OPEN-backend` and its siblings. They are on other branches: read with `git show origin/main:<path>` or `git show v0.2.0:<path>`, and change nothing there.

## Acceptance criteria

1. Every unchecked item in issue #44 is fixed, or is listed under "Where this plan departs from the issue" with evidence.
2. A page says "on `main`, in no release yet" only of things that are on backend `main` and not in `v0.2.0`. Nothing in `v0.2.0` carries that label.
3. The engine version is 1.1.0 wherever the latest release or the backend's pin is named. The live service still runs 1.0.0, so no page says that the live service runs 1.1.0.
4. The rating card follows ADR 0149. No page says that a player can turn a card on, that only adults have one, or that any site may frame it, except to describe what `v0.2.0` does and to say so.
5. Every sentence about the Privacy Policy matches version 31.
6. `docs/decisions.md` lists every record in the backend's `docs/adr/`, gives December 26, 2026 as its date, and names 0122 and 0164 as the numbers not in use.
7. No page calls an item Planned when its issue is closed. Work the maintainers put off is marked Deferred.
8. No page says that OPEN is in a pilot. The pilot has not opened.
9. No page says or implies that a rating is live, validated, or official. Every mention of a card, a peak, a prediction, or a simulation makes clear that the ratings are pilot ratings.
10. No competing rating system is named, no exact limit of an abuse defense is given beyond what the pages already state, no emojis, no em dashes, nothing loaded from another host, no real player data.
11. `uv run pytest`, `uv run python scripts/check_docs.py`, and `uv run zensical build --strict` pass, and every external link added returns 200.

## Where this plan departs from the issue

- **ADR 0079** is `Proposed`, but its code is on `main` (`GET /api/v1/players/{code}/peak-ratings`, `include_peaks` on the partner batch). It is not in `v0.2.0`. The page marks it Implemented, on `main`, in no release yet.
- **Engine.** `main` pins 1.1.0. `v0.2.0` pins 1.0.0, and the live rating status answers `"engine_version": "1.0.0"`. The pages say both.
- **Network stats** are on `main` and not in `v0.2.0`, so they carry the marker.
- **Unused ADR numbers.** 0079 is now in use. 0122 and 0164 have no file.
- **Markers.** The issue could not confirm what `v0.2.0` holds. The tag holds every item the markers name: ADR 0123, 0124, and 0128 to 0142 are in it, and so are `too_old`, `match_teams_confirmed`, `match_corrected`, `match_voided`, the application trial, and "Deleted player". The live OpenAPI document has the webhook, void dispute, club grant, and eligibility paths.

## Drift the issue does not list

- **Closed as not planned:** backend#175, #209, #213 (deferred while no rating is live) and engine#82, #86, #163. The pages call them Planned or tracked. evaluation#16 replaced engine#163.
- **backend#55 is built:** `GET /api/v1/players/{code}/stats/performance`, for the player only (ADR 0162). The page says planned.
- **ADR 0148** changed duplicate detection on `main` after `v0.2.0`. One sender can say that two matches are two. An unconfirmed player report no longer stops a trusted match, and an application's match no longer confirms a player's report: it is recorded beside it.
- **Engine 1.1.0** counts repeats of self-reported matches across all doubles formats together, and on both sides of a match's date.
- **Engine status wording.** The 1.1.0 README replaced "Do not use it to rate real players". Hard rule 2 says that Home matches the latest release.
- **Pilot.** The status page says that the pilot has not opened, and the Privacy Policy and ADR 0152 describe a reset before it opens. Home and Architecture say that OPEN is in a pilot.
- **Match predictions and score simulations** are on `main`, off by default (ADR 0146, ADR 0160).
- **Sign in with Google** is on `main` (ADR 0151). The code has it off by default, and the production spec turns it on.
- The rating spec's first version is proposed in RFC 0012. Its file is on `main` with the status Draft. That does not approve it: only the seated board can, and no version is published.
- `diagrams/architecture.svg` also calls openpb.org a static teaser that calls no backend. Its organizer listing reads the API.

## Files that change

`docs/index.md`, `docs/architecture.md`, `docs/stack.md`, `docs/match-to-rating.md`, `docs/network-health.md`, `docs/operations.md`, `docs/privacy.md`, `docs/security.md`, `docs/glossary.md`, `docs/decisions.md`, `diagrams/architecture.svg`. No test or configuration changes.

## Order of work

1. Commit this plan alone.
2. Edit the pages as below, one commit per page or group of related pages.
3. Run the gate, the link check, and the live drive.

`ADR NNNN` below means a link in the form the pages already use, `[ADR NNNN](https://github.com/openpickleball/backend/blob/main/docs/adr/<file>.md)`. Take each file name from `git ls-tree --name-only origin/main docs/adr/` in the backend. "Drop the marker" means: state the `v0.2.0` behavior as plain fact, and delete the text that contrasts it with "the latest release".

### `docs/index.md`

- Status box: replace "and it must not be used to rate real players" with the 1.1.0 rule: an app may show its outputs to players only as provisional ratings, never called OPEN ratings, with reliability beside each one, and rebuilt by a full replay when parameters are retuned.
- Status box, last sentence: no official version of the rating spec exists yet. A draft proposal for the first, [RFC 0012](https://github.com/openpickleball/rating-spec/blob/main/rfcs/0012-spec-1-0-0.md), waits for the governing board, which is not seated.
- Backend bullet: replace "OPEN is in a pilot, and every rating in it is a demonstration rating." with text that says that the pilot has not opened yet, what a pilot rating is, and that every rating is one today.
- Engine bullet: version 1.1.0.
- Frontend bullet: the public site at openpb.org, with a home page, the Terms of Service, the Privacy Policy, and a list of organizers, and the web app at app.openpb.org.
- Pages list: network health is the status page, the public rating status, and the network stats.

### `docs/architecture.md`

- `site/`: the static public site live at openpb.org, with the same pages as above. The rest of the bullet stays.
- `app/`: replace "OPEN is in a pilot" as on Home.
- Partners bullet: drop the webhook marker.
- API list: add peak ratings, public network stats, and a player's own insights, as on `main`.
- Rating card paragraph: rewrite to ADR 0149. The backend serves a card of pilot ratings at `/embed/v2/cards/{token}`, outside `/api/v1/`. An application's server asks for a signed address. The card shows a player's ratings only while that player has linked the application and lets it read ratings, and browsers show it only on the sites the application registered. It covers players aged 13 to 17. It is on `main`, in no release yet, and off until a setting turns it on. The latest release still has the older card (ADR 0140), which shows an adult's ratings only if that player turned it on. On `main` that address shows no rating.
- Marker paragraph: replace it. On `main`, in no release yet: the card above, peak ratings, network stats, and the new insights. Keep the sentence that links the webhooks guide.
- Engine: the backend's `main` pins 1.1.0, and the latest release runs 1.0.0.
- Rating spec: add RFC 0012, as on Home. "No version is published yet" stays.
- Status page: it checks the API, rating updates, email, webhooks, the web app, the partner docs, and this site. It says that the pilot has not opened yet.

### `docs/stack.md`

- Releases row: version 1.1.0.

### `docs/network-health.md`

- Status page list: the seven components, as above.
- Rating status: every sentence holds against `v0.2.0` and `main`. No change.
- Network stats: replace Planned with Implemented, on `main`, in no release yet. `/api/v1/status/network` gives totals for all of OPEN, without sign-in (ADR 0143): matches that count, and those played in the last 30 days, players with a singles and a doubles rating, events and organizers active in the last 30 days, and approved partner applications. Each count is rounded down to the nearest 10. A count under 10, zero included, is hidden (`null`), so that no number points at one person. The answer also names the last replay, and its `demonstration` field is true while the ratings are pilot ratings. Do not link the live path: it is 404 until the next release.

### `docs/operations.md`

- Status page list: the seven components.

### `docs/match-to-rating.md`

- Legend: add "**Deferred**: put off by the maintainers, with no work under way."
- Drop the markers for: a club named by an application (step 2), the 30-day rule (3), an application vouching (4), application confirmation and disputes (5), void disputes (5), the three signals and webhooks (6), and made-up league matches (Known limitations).
- Step 4, exact duplicates: in `v0.2.0` an application out of its trial can confirm a player's pending match. On `main` it cannot. Then add ADR 0148 in a short paragraph, on `main`, in no release yet:
  - One sender can say that two matches of the same teams on one day are two: an application by two external ids, an organizer by its results file, a player by naming the earlier report. A player cannot say it about a match from an organizer or application, and nobody can while one of them is disputed. (Corrected: a player may name another player's report.)
  - A player's report that is not confirmed no longer stops a match from an organizer or application. That match is recorded beside the report and counts. If the report is confirmed later with the same scores, only that match counts. With other scores, both are held. (Corrected: ADR 0148 names cases where one sender can count a match twice, and three where the report still stops the match, so the page says "usually".)
- Step 5, self-submission: the same contrast. In the latest release an application out of its trial can confirm a player's report. On `main` its match is recorded as its own, beside the report (ADR 0148). An Organizer's single match with no external id still confirms one.
- Step 8, predictions: replace the last sentence. The API can give a signed-in player a prediction for a match they would play in (ADR 0146), and show how a score would move their pilot rating (ADR 0160). Both are on `main`, in no release yet, and off by default.
- Step 11: rewrite the card sentence to ADR 0149, one or two sentences, marked. Replace the backend#55 sentence: a player can see their own results against what their rating predicted (ADR 0162), on `main`, in no release yet.
- Reliability: the cap ships in engine 1.1.0. A player without the minimum verified matches stays below 60. The backend's `main` runs 1.1.0 (ADR 0161). The latest release runs 1.0.0, where a player with only self-reported matches can show 60 or more but is never established. A value stored before the change can still show the older number.
- Closed groups: engine#86 was closed without the change, so the cap stays off. Do not say that an issue tracks it.
- Self-reported matches: with 1.1.0 the same two teams share one count across all doubles formats, whichever order their matches arrive in.
- Losing on purpose: Partly implemented, partly deferred.
  - Implemented, on `main`, in no release yet: OPEN publishes a player's peak pilot ratings (ADR 0079): the highest from matches played in the last 12 months, and a lifetime high. Peaks come only from a replay, so a new match can take about a week to count. An organizer can use the recent peak for division rules once OPEN publishes ratings. OPEN itself never checks a division. Link the backend's `docs/peak-ratings.md`.
  - Deferred: flagging results that differ by match type (backend#175). No sentence says that it "will" happen.
- Lopsided matches: the engine has no cap on the rating lost in one match. engine#163 was closed because a cap discards evidence, and evaluation#16 tests another setting instead.
- Multiple and colluding accounts: Partly implemented, partly deferred. engine#82 was closed without the change. backend#209 and backend#213 are deferred until ratings are used for something worth gaming. "Organizers will see the flags themselves" becomes: moderators see each Organizer's flag counts, and a feed for organizers is deferred.
- "Losing on purpose is not detected" stays, since it is true of engine 1.1.0. Add that peak ratings limit what it gains and do not detect it.

### `docs/privacy.md`

- Drop the markers for ages, eligibility, and the "Deleted player" label. A player who deleted their account shows as "Deleted player" to everyone.
- Line 25 and the card paragraph under "What partners see": rewrite to ADR 0149. A profile and matches need sign-in. One exception, on `main`, in no release yet, and off until a setting turns it on: an app that a player has linked and allowed to read their ratings can show their rating card on the sites it registered. The app decides who sees it, and they need no OPEN sign-in. It shows the OPEN Code and singles and doubles pilot ratings, never a name. Players aged 13 to 17 are included. There is no setting for the player: removing the app stops the card. The Privacy Policy describes it. The latest release still has the older card, which an adult turns on through the API and which the policy does not describe.
- Organizer listing: the list is live at openpb.org/organizers. Drop "not built yet".
- Check every other sentence that cites the policy against version 31, and fix only what is wrong. Version 31 is published and takes effect on January 30, 2027, so the page says that and drops "in effect". It also says that an audit event keeps a reason a person typed, so the sentence on audit events changes.
- The list of what partners get on `main` gains the peak ratings (ADR 0079), which a partner can ask for.

### `docs/security.md`

- Signing in: add Sign in with Google (ADR 0151): on `main`, in no release yet, and off by default in the code. It never signs anyone in by matching an email address.
- Drop the markers for webhook encryption and the sandbox exception.
- Framing: no other site can frame a backend page, except the rating card, which only the sites its application registered may frame (ADR 0149), on `main`, in no release yet. In the latest release any site may frame the older card (ADR 0140). The card has no form, script, or sign-in.

### `docs/glossary.md`

- Drop the markers for Age Group, Club Application Grant, Webhook Endpoint, OPEN Code, Dispute, and Void Dispute.
- Rating Card: rewrite to ADR 0149 from `CONTEXT.md`, marked.
- Add Card Origin and Peak Rating from `CONTEXT.md`, one line each, marked.

### `docs/decisions.md`

- Date December 26, 2026. "Numbers 0122 and 0164 are not in use."
- Add one sentence each, in number order within its group. A record whose status is Proposed with nothing built says so. One that is off by default says so.
  - Accounts and security: 0151, 0158.
  - Players and privacy: 0150, 0153.
  - Matches and the ledger: 0148, 0154, 0155.
  - Ratings: 0079, 0146, 0149, 0156, 0160, 0161, 0162, 0163, 0166.
  - Organizers and clubs: 0147.
  - Partners: 0159 (proposed, nothing built).
  - Email and notices: 0145.
  - Operations: 0143, 0144, 0152, 0157, 0165 (proposed, nothing built).
- Read the "Amended by" lines of the records already listed, and change each sentence that is no longer today's answer. Known: 0011 and 0013 (0148), 0031 and 0040 (0149), 0099 (0161 ended it), 0101 and 0106 (0166), 0140 and 0141 (0149), 0032 and 0126 (0154), 0045 (0158). Found while editing: 0014 (0151), 0125 (0154), and 0142, which is now Accepted and not a proposal, with both clients published.

### `diagrams/architecture.svg`

- openpb.org note, both lines and the matching words in `<desc>`: the static public site from the frontend repository on DigitalOcean App Platform. Its organizer list reads the API. Keep each line within the box.

## Pilot rating

On 2026-12-26 the maintainer decided that this site says "pilot rating" where it said "demonstration rating". The term was decided in frontend#911. Every page and the match diagram follow it.

- A pilot rating is not an OPEN rating, and no OPEN rating is live. The name does not mean that the pilot has opened, and no page says that a pilot rating is official, validated, or carries over.
- The API field stays `demonstration`. The backend and the Privacy Policy keep the old term for now (backend#858, frontend#778). The glossary says so.
- The status page still says "demonstration rating", so `docs/architecture.md` repeats only its statement that the pilot has not opened.

## Pilot, not shadow mode

On 2026-12-26 the maintainer decided that there is no shadow mode: OPEN will run a pilot. Home, How a match becomes a rating, and the glossary now describe the pilot and link the pilot notice (`PILOT.md` in the `.github` repository). The roadmap does not mention the pilot, so no page credits it to the roadmap.

Out of scope: `ROADMAP.md`, the organization's `profile/README.md`, and the backend's `CONTEXT.md` still say shadow mode.

## Additions after review

The plan did not name these. Each fixes a summary that dropped an exception its source states.

- `docs/privacy.md`: hiding a gender division does not always keep it secret (ADR 0156, Privacy Policy version 31), and someone who checks an age often could work out the birth month and year (the policy). A loaded or saved card can show for a while after the app is removed (ADR 0149). The reset before the pilot also erases audit events (the policy, ADR 0152).
- `docs/security.md`: the sentence that called parts of the threat model out of date is gone. The threat model is dated December 21, 2026 and says that the pilot is not open.
- `docs/security.md`: any site can still frame the card's older address on `main`, where it shows no rating.
- `docs/match-to-rating.md`: ADR 0148 also changes when the hold period starts, and rating history keeps reliability numbers from before engine 1.1.0 (ADR 0161).
- `docs/match-to-rating.md`: the daily task that voids pending matches is not optional. It voids a match still pending after 30 days by default, and no value turns it off (ADR 0013, amended by backend#646). This is true in `v0.2.0` and on `main`.
- `docs/decisions.md`: the clients of ADR 0142 are published, though the record's own header says that nothing is built. Checked on 2026-12-26: `openpickleball-client` 0.2.0 on PyPI and `@openpickleball/client` 0.2.0 on npm, both from December 22, 2026.
- `docs/decisions.md`: lines that said "every", "only", or "no longer" too broadly now carry the exception.

## Risks

- Saying that something is live when it is only on `main`. Criteria 2 and 3, and the review checks each marker against the `v0.2.0` tag.
- Losing the contrast on ADR 0148 or the card, where the release and `main` differ. Both states are written out.
- The card or the peaks could read as "ratings are public" or "ratings are live". Criterion 9.
- Dropping a marker can leave a sentence that only made sense as a contrast. Read each edited paragraph as a whole.
- Anchors: no existing heading changes.

Not done: the backend's or the frontend's own docs, `docs/contributing.md` (no drift found), a new Privacy section on the engine datasets (ADR 0144 and 0157, only listed on Decisions), and any automated drift check. No test pins the new prose: it would only repeat the wording.

## Proof

- Criteria 1 to 5 and 7 to 10: review against the sources above.
- Criterion 2: `git grep -n 'in no release yet' docs` lists only the card, peaks, network stats, ADR 0148, predictions, simulations, performance stats, insights, Sign in with Google, and the rating change on a match (ADR 0156), which makes a hidden gender division easier to work out. Others can sometimes work one out in `v0.2.0` too (ADR 0073, Consequences), so that sentence has no marker.
- Criterion 3: `git grep -n '1\.0\.0' docs` lists only sentences about the latest backend release.
- Criterion 6: the set of ADR numbers on the page equals the set of files in the backend's `docs/adr/`. `tests/test_public_pages.py` checks links, order, and repeats.
- Criterion 7: `gh issue view` on each issue a page links as Planned says OPEN.
- Criterion 8: `git grep -n 'in a pilot' docs` prints nothing.
- No shadow mode: `git grep -n -i shadow docs diagrams overrides` prints nothing.
- Criterion 11: the gate, and `curl` on each added external link.
- Live drive: serve the site and open every changed page, in light and dark mode, at desktop and phone width, with the changed diagram.

Measured on the default branch (`2163d76`) on 2026-12-26: the gate passes (185 tests, "No issues found"). "in no release yet" appears 31 times, `1.0.0` is on 4 lines, "in a pilot" is on 3 lines, and these records are missing from Decisions: 0079, 0143, 0144, 0145, 0146, 0147, 0148, 0149, 0150, 0151, 0152, 0153, 0154, 0155, 0156, 0157, 0158, 0159, 0160, 0161, 0162, 0163, 0165, 0166.
