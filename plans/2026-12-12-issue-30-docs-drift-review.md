# Plan: Docs drift review 2026-12-12 (issue #30)

Risk tier: Medium. No application code, so it starts at Low. It is raised once: it touches five pages, two diagrams, and a test, and no test can check whether the prose is true. A wrong claim on the public site is cheap to fix but misleads partners.

Domain skills: none applicable. This is Markdown, SVG text and classes, and one pytest file. The Django, django-ninja, allauth, Celery, FastAPI, React, React Native, Expo, Brevo, and frontend design skills do not apply: no application code changes, and no layout or style changes.

Sources, all read on `origin/main` on 2026-12-12: backend `b758d6ec`, engine `9c2dc10`, frontend `8f257790`, evaluation `1a8c93b`, the `.github` repository `2756c8a`, and the `status`, `partner-docs`, and `rating-spec` default branches.

## Acceptance criteria

1. Every unchecked item in issue #30 is fixed, except "a forthcoming report" on Home, which stays until the next engine release, as the issue says and hard rule 2 requires.
2. The site says that the backend calls the engine and serves **demonstration ratings**, to signed-in players and approved partner applications, and that they are not OPEN ratings. Nothing says or implies that a rating is live, validated, or official.
3. The web app (`app.openpb.org`), backend hosting, partner docs (`partner.openpb.org`), and status page (`status.openpb.org`) are described as they are. The status page is described as a preview marked "not yet launched".
4. Steps 1 to 11 in `match-to-rating.md` carry the right marker. Each described rule matches the backend's accepted behavior on `main`, including who may submit, who ends a duplicate hold, and who settles a dispute.
5. The reliability cap (engine#164) is described as on the engine's `main` but in no release, with the backend on 1.0.0, which does not have it.
6. Markers that are still right stay planned: backend#174, #175, #51, #209, #213, #55 and engine#163, #82, #86.
7. Both SVGs, their `<desc>` text included, show no implemented part as planned. The existing diagram tests pass, and `test_diagram_partner_arrows.py` expects both partner arrows to be solid.
8. The glossary agrees with the backend's `CONTEXT.md` for every entry this plan changes.
9. No emojis, no em dashes, no competing rating system named, nothing loaded from another host, no real player data.
10. `uv run pytest`, `uv run python scripts/check_docs.py`, and `uv run zensical build --strict` pass, and every external link added returns 200.

## Drift the issue does not list

The issue's items sit in paragraphs that are wrong in other ways. Fixing only the listed words would leave a false paragraph, so these are included:

- Step 2: a Club Role no longer lets anyone submit, and the Club's grant to an application is gone (ADR 0021). An application an Organizer granted may submit. An application with direct authority may submit a match with no Event (ADR 0128, backend#555).
- Step 3: a game is won by 1 or 2, with an optional score cap, and the date must fall within the Event's dates.
- Steps 4 and 5: moderators do not review duplicate flags or resolve disputes (ADR 0034). The issue says only that moderator screens exist (#40). They cover Organizers and applications, not single matches.
- Step 5: a new Organizer's matches wait for the players during a trial (ADR 0064).
- Step 5: a player's own submission counts as their team's confirmation (ADR 0013, backend#197). The page said it does not.
- "Verified matches come from Events an Organizer runs": a direct match also carries a verified match type (ADR 0128). This affects the Established, multiple accounts, and known limitations text.
- backend#174 is still planned, but it now publishes a peak rating for organizers to use. It adds no Event setting. The issue lists this one as correct: its marker is, its text is not.
- Evaluation: the pre-registered test was withdrawn on 2026-12-05. A draft method for matches submitted through OPEN replaces it.
- Hosting: since 2026-12-08, DigitalOcean App Platform's sites app (`open-sites`) serves openpb.org, dev.openpb.org, and partner.openpb.org, not GitHub Pages (backend README, "Sites app", ADR 0061). Only status.openpb.org is on GitHub Pages. A site change goes live with a deploy of the sites app, not on merge. This changes the Frontend and This site text in `architecture.md` and `stack.md`, and the openpb.org note and `<desc>` in `architecture.svg`. That the sites stay up while the backend is down is untested, so the page says only that this site does not depend on the backend.
- The backend rates with the engine's published set `v1`, not the `Config()` defaults. Steps 7 and 8 and the gaming section say so.
- Counted does not always mean rated. An Event submission that repeats a player's pending match sets its status to confirmed, but the match stays self-reported, and the engine rejects it until a player on each team has confirmed it (ADR 0024). Steps 4, 5, 6, and 9 and the self-reported guard say so.
- Evaluation: the initial evaluation compared the engine with standard rating algorithms on the same matches, not with external rating systems.
- Backtests: the backend has no backtest command yet, so `architecture.md` no longer says it runs them.
- Glossary, Game Format: the win-by margin and the optional score cap were missing.
- Glossary: Club Role, Club Application Grant, Organizer, Dispute, and Flagged Match are out of date in the same way.

## Files that change

- `docs/index.md`, `docs/architecture.md`, `docs/stack.md`, `docs/match-to-rating.md`, `docs/glossary.md`
- `diagrams/architecture.svg`, `diagrams/match-to-rating.svg`
- `tests/test_diagram_partner_arrows.py`
- `CLAUDE.md` and `CONTRIBUTING.md`: both said a merge deploys the site to GitHub Pages at dev.openpb.org. `.github/workflows/pages.yml` still deploys there and is left alone, since changing it is outside this issue.

Below, `ADR:` is `https://github.com/openpickleball/backend/blob/main/docs/adr/`. Write links out in full, with the text `ADR NNNN`.

| ADR | File |
| --- | --- |
| 0021 | `0021-organizers-are-the-trusted-submitters.md` |
| 0024 | `0024-engine-match-type-confirmers-and-rating-format.md` |
| 0027 | `0027-live-rating-updates-and-engine-snapshot.md` |
| 0028 | `0028-rating-replays-after-match-changes.md` |
| 0031 | `0031-rating-lookup-and-history.md` |
| 0034 | `0034-lowest-level-resolution.md` |
| 0036 | `0036-csv-results-files.md` |
| 0049 | `0049-flag-unusual-submissions.md` |
| 0060 | `0060-scheduled-replays-for-reliability-decay.md` |
| 0061 | `0061-pwa-and-subdomain-layout.md` |
| 0064 | `0064-organizer-and-application-vetting.md` |
| 0085 | `0085-partner-match-submission-and-reads.md` |
| 0086 | `0086-partner-rating-reads.md` |
| 0095 | `0095-install-the-engine-from-pypi.md` |
| 0099 | `0099-self-reported-matches-count-toward-reliability-at-launch.md` |
| 0103 | `0103-singles-and-doubles-are-the-only-official-ratings.md` |
| 0112 | `0112-public-status-page-and-internal-monitoring.md` |
| 0128 | `0128-approved-apps-submit-matches-directly.md` |

## Order of work

1. Commit this plan alone.
2. Test first. In `tests/test_diagram_partner_arrows.py`, change the expected `/api/v1/` value from planned to implemented, and rewrite the docstring: partner tokens work at both `/oauth/` and `/api/v1/`, so both arrows are solid, and they stay two arrows with one label each. Run it and see it fail on `/api/v1/`.
3. Diagrams. Remove `od-planned` from the parts named below and edit the text and `<desc>` to match. Keep all geometry. Keep the two-part legend in both files: CONTRIBUTING.md requires one, and later planned parts will use it.
   - `architecture.svg`: every dashed part becomes solid. Web app box text `(app.openpb.org)`. Partner box third line `(matches and ratings)`. Engine arrow label `imported in-process`. Status page note `(status.openpb.org, a preview)`.
   - `match-to-rating.svg`: every dashed part becomes solid. Live update text `(provisional)`. Replay text `(authoritative)`. Text under ratings `(demonstration ratings, not OPEN ratings)`.
   - In `<desc>`, describe the same parts in the present tense and drop every "planned" except in the legend sentence.
4. Pages, as below. Commit diagrams with their test, then the pages.
5. Run the gate, the link check, and the live drive.

### `docs/index.md`

- Line 9: no change (criterion 1).
- Backend bullet, last sentence: "It calls the engine to update and replay ratings, and serves the results as demonstration ratings to signed-in players and approved partner applications. They are not OPEN ratings."
- Frontend bullet: "The **frontend** is two sites: a static teaser at openpb.org and the web app at app.openpb.org." Link both. The backend bullet says that OPEN is not open to players yet.
- Partners: "who want to know how OPEN takes results and serves ratings. The integration docs are at partner.openpb.org." Link it.

### `docs/architecture.md`

- Line 3: "The backend stores the match ledger and serves demonstration ratings."
- `app/` bullet: live at app.openpb.org, as a static site in the backend's App Platform app. Keep the API sentences.
- Line 22: "A Django project that holds every record and serves demonstration ratings, which are not OPEN ratings."
- Partners bullet: OAuth2 clients, tokens from `/oauth/`. An approved application submits and reads matches (ADR 0085) and reads ratings (ADR 0086) under `/api/v1/partner/`. Keep ADR 0010. Link partner.openpb.org.
- Hosting bullet: DigitalOcean App Platform, deployed from a release tag. Link the backend README.
- Line 32, what the API on the backend's `main` serves: health checks; the signed-in account; a player's profile, matches, confirmations, and disputes; demonstration ratings, rating history, stats, and rankings; organizer tools, including events, match entry, and CSV results upload; partner match and rating operations; and a public rating status. Webhooks for partners are planned (backend#85). Say that the live API can be a release behind, and link its OpenAPI document.
- Engine: "The backend imports it in-process" (ADR 0001) and "The backend pins one exact version from PyPI, now 1.0.0 (ADR 0095)". Remove "does not depend on it yet" and the release tag sentence.
- Status page: at status.openpb.org, built with Upptime from openpickleball/status, on GitHub, outside OPEN's hosting. It checks the API, rating updates, the web app, the partner docs, and this site (ADR 0112). It is a preview, marked "not yet launched" until OPEN opens to players.

### `docs/stack.md`

- Backend hosting row: "Runs the API, the workers, and the web app. Each release tag deploys after a maintainer approves it." Confirm against the backend README, "Releases and deploys".
- Engine releases row: replace the release tag sentence with "The backend pins one exact version from PyPI (ADR 0095)."
- Frontend hosting row: "DigitalOcean App Platform". Why: "`site/` is in OPEN's sites app, which holds only static sites. `app/` is in the backend's app. The web app shares a host with the API, so sign-in works on one origin." (ADR 0061)

### `docs/match-to-rating.md`

- Line 5, Implemented: add that the code may not be released yet, so the live API can lag `main`. Link the live OpenAPI document.
- Line 8: the backend takes, checks, and confirms matches, keeps them in an append-only ledger, and runs the engine on them. It serves the results as demonstration ratings. No OPEN rating is published.
- Step 1: **Implemented**, for players, organizers, and partners. Players use `POST /api/v1/matches/` (keep the example). Organizers enter one match or upload a CSV file for an Event (ADR 0036). Approved partner applications send one match to `/api/v1/partner/matches` (ADR 0085), or up to 100 to `/api/v1/partner/matches/bulk`. Link the partner docs. Remove the planned line.
- Step 2: a match with an Event needs authority for that Event: a member of its verified Organizer, with two-factor authentication, or an approved application that Organizer owns or granted. A match that names a Club also needs that Club's grant to the Organizer. An approved application may send a match with no Event only after two moderators approve it for that (ADR 0128). Any other match with no Event is a self-submission, and only a player in it may send it. Keep the 403. Link ADR 0012 and ADR 0021.
- Step 3: wins by 2 unless the match is set to win by 1, with an optional score cap, and a date that is not in the future or outside the Event's dates. Keep the rest.
- Step 4: an exact duplicate is refused, except an Event submission that confirms a player's pending match (step 5). For a near duplicate, the flag holds both matches. It ends when both are vouched for: an Event match by its Organizer, any other, and a match recorded during the Organizer's trial, by a player on each team. Voiding either match also ends it. After 14 days by default, the newer match is voided if the earlier one is confirmed. Otherwise the hold continues. While an Organizer is in its trial, nobody can vouch for its other Event matches. Moderators do not settle it (ADR 0011, ADR 0034).
- Step 5: **Implemented**, with no planned part. Event matches are confirmed when created, except during a new Organizer's trial, when they wait for a player on each team or a moderator's release (ADR 0064). A match an application sends with no Event also waits for a player on each team. Keep the self-submission rule, limited to authority over an Event, outside a trial. Correct its aside: the submission counts as the submitter's own confirmation. A match confirmed by an Event submission stays self-reported and moves no rating until a player on each team has confirmed it. A player can still confirm it later, and the next replay rates it (ADR 0024). The disputing player may withdraw. The players correct a self-reported match, and the Organizer settles an Event match, outside its trial. On a trial match, any Event match while its Organizer is in its trial, or a match an application sent with no Event, only a withdrawal or expiry ends the dispute. A dispute nobody settles in 30 days by default voids the match. Moderators do not settle disputes (ADR 0034). Keep the optional expiry task, ADR 0013, and ADR 0015.
- Step 6: the engine does not rate a counted match that its own rules reject. `match_changed` is also sent when both matches of a hold are vouched for. Replace the last sentence: the ratings app listens to both signals, the first for live updates and the second for replays. Webhooks are planned (backend#85).
- Step 7: **Implemented**. One exact engine version from PyPI (ADR 0095), one adapter module, link backend `docs/engine.md`. The match type comes from the Event's kind, or from the label of an approved application's match with no Event, or is self-reported. Keep "never computes ratings itself".
- Step 9: **Implemented** in both. Confirming a match queues a live update, which changes ratings if the engine's rules accept the match (ADR 0027). A match played before a player's latest one waits for a replay.
- Step 10: **Implemented** in both. A change to what counts asks for a replay (ADR 0028), and one also runs on the engine's published schedule (ADR 0060). The backend stores the provenance, with the engine and spec versions.
- Step 11: **Implemented** in the backend, as demonstration ratings. Signed-in players read ratings, history, stats, and rankings (ADR 0031). Approved applications read singles and doubles ratings and history (ADR 0086). Only singles and doubles are official formats, and the rest are category stats (ADR 0103). Reading is free. Performance against expectation is planned (backend#55). Keep the closing status sentences.
- Starting ratings: still planned in the backend. Link backend#122.
- Reliability: **Implemented** in both, and served with each rating. "Verified matches" are from an Event an Organizer runs or from an application two moderators approved to submit directly. Replace the engine#164 paragraph: the cap is on the engine's `main` but in no release. The backend runs 1.0.0, so a player with only self-reported matches can still show 60 or more, but is never established. The backend will move to the release that has the cap (ADR 0099).
- Evaluation: replace "a pre-registered test on later play" and the "still pending" sentence. The planned test on that club's later play was withdrawn before it was scored. The next evaluation will use matches submitted through OPEN, under a method published before any of them is scored. Link `METHOD.md`, a draft.
- Losing on purpose, first bullet: OPEN will publish a player's highest authoritative rating over a recent window, so an organizer can base division eligibility on it. Using it is the organizer's choice (backend#174). The section stays **Planned**.
- Multiple accounts: reword the first bullet for the two sources of verified matches. Move backend#206 to implemented: unusual submissions from trusted submitters are flagged, such as an Organizer's first matches or a large batch (ADR 0049). Showing flags to organizers stays planned (backend#213).
- Line 153: moderators see each Organizer's flag counts today. Organizers will see the flags in a feed (backend#213). Keep the no automatic penalty text.
- Known limitations, made-up league matches: what stands in the way is Organizer verification, or the two-moderator approval of an application plus a confirmation from each team.

### `docs/glossary.md`

- Replace Legal Name with "**First and Last Name**: the two names a Player gives at signup, private, used for identity checks and Organizer verification. OPEN keeps no separate legal name."
- Gender Division: "men's or women's, chosen at signup, ...". Remove "none".
- Organizer: submissions count as confirmed once its trial has ended.
- Club Role: "an Account's role at a Club. The only one is admin, and it gives no right to submit matches."
- Replace Club Application Grant with "**Organizer Application Grant**: an Organizer's permission for one Partner Application to submit matches for its Events." Add "**Club Organizer Grant**: a Club's consent for one Organizer to name it on Events and matches."
- Dispute: the match stops counting until the players or the Event's Organizer settle it, or it expires and the match is voided.
- Flagged Match: marked as a possible duplicate, which holds it from counting, or as an unusual submission, which does not.
- Rating Format: singles and doubles are the official rating formats. Mixed, men's, and women's doubles are category stats.

## Risks

- Overclaiming. "Serves ratings" can read as "ratings are live". Every such sentence says "demonstration ratings", and each page keeps its "not OPEN ratings" line.
- `main` is ahead of production: the backend's latest release is v0.1.2, and direct submission landed after it. The site defines Implemented as on `main`, so this is right by its own rule. On 2026-12-12 the live API had no organizer match entry, and its partner submission still required an Event. Both pages say that the live API can lag `main`.
- Anchors. `#4-duplicate-detection`, `#5-confirmation-and-dispute`, `#10-replay-with-provenance`, `#closed-groups`, and `#known-limitations` are linked. No heading changes.
- The text will drift again. Prefer a link to the decision over a restated number.

Not done: the "forthcoming report" wording, `docs/contributing.md` (checked in #28), any layout change, and any automated drift check.

## Proof

- Criterion 7: `tests/test_diagram_partner_arrows.py` (red first), `test_diagram_planned_links.py`, `test_diagrams.py`.
- Criterion 10: the gate, and `curl` on each added external link.
- Criteria 1 to 6 and 8: review against the sources above. A `grep -n -i planned docs diagrams` must return only items this plan keeps.
- Live drive: serve the site, open every changed page in light and dark mode, and look at both diagrams at desktop and phone width for clipped or overlapping text.

Measured on the default branch on 2026-12-12: the gate passes (93 tests, "No issues found"). `https://status.openpb.org`, `https://partner.openpb.org`, `https://app.openpb.org`, and the live OpenAPI document all return 200. The status page is titled "OPEN status (not yet launched)". `git tag --contains 739b78a` in the engine prints nothing, so the cap is in no release.
