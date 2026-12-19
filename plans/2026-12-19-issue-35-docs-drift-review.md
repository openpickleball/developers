# Plan: Docs drift review 2026-12-19 (issue #35)

Risk tier: Medium. No application code, so it starts at Low. It is raised once: it touches seven pages, and no test can check whether the prose is true. A wrong privacy or security claim is cheap to fix but misleads players and partners.

Domain skills: none applicable. This is Markdown. The Django, django-ninja, allauth, Celery, FastAPI, React, React Native, Expo, Brevo, and frontend design skills do not apply: no application code changes, and no layout or style changes.

Sources, all read on 2026-12-19: backend `origin/main` `92a9ccd9` and tag `v0.1.3` (the latest release, 2026-12-13), engine `origin/main` `f1ad2d9` and tag `v1.0.0`, the `rating-spec` README, the live OpenAPI document, and the Privacy Policy in effect (version 20, effective December 15, 2026).

## Acceptance criteria

1. Every unchecked item in issue #35 is fixed, or is listed under "Where this plan departs from the issue" with evidence.
2. Webhooks are described as implemented on `main`, in no release yet, with a link to the backend's `docs/partners/webhooks.md`. No page calls them planned.
3. What is on `main` but not in `v0.1.3` says "on `main`, in no release yet": webhooks, the rating card, void disputes, the 30-day limit, the age and eligibility changes (ADR 0132), the "Deleted player" label, club application grants, and everything that depends on an application's own trial (backend#557 and #558, merged after the release). What is in `v0.1.3` is not called unreleased: ADR 0123 and ADR 0124.
4. Every sentence about the Privacy Policy matches version 20.
5. `docs/decisions.md` lists ADR 0129 to 0142, has a Webhooks group, and gives December 19, 2026 as its date.
6. The replay provenance names the parameter set version and the parameter fingerprint as well as the config version and config fingerprint.
7. No page says or implies that a rating is live, validated, or official. Every mention of the rating card says "demonstration ratings".
8. No competing rating system is named in any file, plans included.
9. No exact limit of an abuse defense, no emojis, no em dashes, nothing loaded from another host, no real player data.
10. `uv run pytest`, `uv run python scripts/check_docs.py`, and `uv run zensical build --strict` pass, and every external link added returns 200.

## Where this plan departs from the issue

- **Privacy Policy.** The issue says the policy in effect does not allow what `main` does. Version 20 replaced that policy on December 15. It now covers partners seeing players aged 13 to 17, the age and gender division a player lets an app read, the age on a profile, and profile pictures. It does not mention the rating card. The page follows version 20.
- **Spec versions.** The issue asks to change "will name the config version and fingerprint" in `architecture.md`, `match-to-rating.md`, and the `architecture.svg` description. The `rating-spec` README says each published version records "the config version and config fingerprint". These sentences describe that repository, so they stay (hard rule 4).
- **Network health.** The issue lists `network-health.md:18`. That line describes the public rating status, whose field is `last_replay_config_version`. It is right and stays.
- **Home.** Drop "forthcoming report" and link the published evaluation, as the issue asks. Hard rule 2 says to match the engine's latest release, and the 1.0.0 README still says "forthcoming". The report is published, so the sentence is false, and hard rule 4 wins. "Must not be used to rate real players" stays until the next engine release, as the issue says.

## Drift the issue does not list

- `v0.1.3` shipped after the last review. It holds ADR 0123 and ADR 0124, which `privacy.md` calls not released.
- Direct matches (ADR 0128, backend#556 to #558): an application out of its trial has its matches confirmed when recorded, may vouch for them, and may end a dispute by a void or a correction. A club must grant the application before a direct match names it. Steps 2, 4, and 5 and Known limitations say otherwise. `v0.1.3` has direct submission but not the application trial, so there a direct match always waits for its players. The page gives both.
- backend#647 (ADR 0024) rates a confirmed self-reported match as soon as the last team confirms it, not at the next replay. Step 5 now says only that OPEN then rates it, which is true of the release too.
- ADR 0132 replaced the age bands with an age in years and one group, `50+`. The glossary and `privacy.md` still describe bands.
- ADR 0139 replaced "Private player" with "Deleted player" or "Inactive player".
- Webhook URLs and signing secrets are encrypted (ADR 0134). `security.md` lists encrypted fields without them.
- The glossary lacks Club Application Grant, Void Dispute, Webhook Endpoint, and Rating Card.
- ADR 0142 (generated partner clients) merged during this work. It is a proposal, and nothing in it is built.
- Step 4 gives one exception to the 409 for an exact duplicate. On `main`, an application out of its trial can also confirm a player's pending match (ADR 0128).
- backend#647 also added the signal `match_teams_confirmed`, which asks for a live update. Step 6 lacks it.
- The gender division row in `privacy.md` omits an app the player allows (ADR 0132).
- The glossary's Dispute entry and the ADR 0034 line omit that an application out of its trial can end a dispute on a match it sent with no Event (ADR 0128).
- The ADR 0040 and ADR 0052 lines do not name the later records that changed them (ADR 0140 and ADR 0133).

## Files that change

`docs/index.md`, `docs/architecture.md`, `docs/match-to-rating.md`, `docs/privacy.md`, `docs/security.md`, `docs/decisions.md`, `docs/glossary.md`, and `plans/2026-11-25-issue-15-update-match-to-rating-for-engine-1-0-0.md`. No diagram, test, or configuration changes.

`ADR:` is `https://github.com/openpickleball/backend/blob/main/docs/adr/`. Write links out in full, with the text `ADR NNNN`. File names for the new records:

| ADR | File |
| --- | --- |
| 0129 | `0129-api-reference-page.md` |
| 0130 | `0130-organizer-members-change-matches-they-played-in.md` |
| 0131 | `0131-players-dispute-an-organizers-void.md` |
| 0132 | `0132-a-players-age-and-what-partners-see.md` |
| 0133 | `0133-matches-older-than-30-days-are-refused.md` |
| 0134 | `0134-webhook-endpoint-registration.md` |
| 0135 | `0135-webhook-events-outbox.md` |
| 0136 | `0136-signed-webhook-delivery.md` |
| 0137 | `0137-failing-webhook-endpoints-are-turned-off.md` |
| 0138 | `0138-webhook-test-events-in-the-sandbox.md` |
| 0139 | `0139-deleted-and-inactive-player-labels.md` |
| 0140 | `0140-public-rating-card.md` |
| 0141 | `0141-rating-card-script.md` |
| 0142 | `0142-generated-partner-clients.md` |

## Order of work

1. Commit this plan alone.
2. Edit the pages as below, one commit per page or pair of related pages.
3. Run the gate, the link check, and the live drive.

### `docs/index.md`

Line 9: replace "It was evaluated on one club's closed pool, and a forthcoming report describes that evaluation." with "It was evaluated on one club's closed pool, and the [published evaluation](https://github.com/openpickleball/evaluation) describes it."

### `docs/architecture.md`

- Partners bullet: after the ratings clause, add that an application can register webhook endpoints to hear about rating and match changes (ADR 0134), on `main`, in no release yet.
- List of what the API on `main` serves: disputes "of a score, or of an organizer's void"; club tools, including the grants that let an organizer or an application name the club; partner match, rating, and webhook operations.
- After the list: the backend also serves a public rating card at `/embed/v1/players/{code}/card`, outside `/api/v1/`. It shows an adult's demonstration ratings to anyone, only if that player turned it on (ADR 0140).
- Replace the "Webhooks for partners are planned" line: webhooks, void disputes, application grants from clubs, and the rating card are on `main`, in no release yet. Link the backend's webhooks guide, `https://github.com/openpickleball/backend/blob/main/docs/partners/webhooks.md`.

### `docs/match-to-rating.md`

- Step 2, application bullet: such a match may name a Club only if that Club granted the application.
- Step 3: a match played more than 30 days before OPEN receives it is refused with the code `too_old` (ADR 0133). A correction may keep the old date. On `main`, in no release yet.
- Step 4, exact duplicates: an application out of its trial can also confirm a player's pending match, by sending the same match on its own with no Event. On `main`, in no release yet.
- Step 4, vouching: an application out of its trial also vouches for a match it sent with no Event, unless the match had to wait for its players. On `main`, in no release yet.
- Step 5:
  - A match an application sent with no Event is confirmed when recorded once the application is out of its trial. During the trial it stays pending until a player on each team confirms it or a moderator releases it. After the trial, one that repeats an earlier trial or disputed match also waits for the players (ADR 0128). On `main`, in no release yet: in `v0.1.3` the match always waits for the players.
  - Self-submission: an application out of its trial can confirm one too, by sending the same match on its own with no Event. The match stays self-reported, as before. On `main`, in no release yet.
  - Disputes: out of its trial, the application can end a dispute on its own match by a void or a correction, never by confirming it. During the trial, only withdrawal or expiry ends it. After the trial this covers its trial matches too (`settles_direct_dispute`, and the backend's `docs/partners/match-payload.md`). On `main`, in no release yet.
  - Add: a player can dispute a void made by a member of the Event's Organizer for 30 days, unless the void settled an earlier dispute. The voided match stays voided. The Organizer upholds the void or brings the result back as a new match. If nobody settles it, the void stands (ADR 0131). On `main`, in no release yet.
- Step 6: replace the last sentence. Two more signals, `match_corrected` and `match_voided`, are sent whether or not the match counted (ADR 0135). A third, `match_teams_confirmed`, is sent when a player's confirmation completes both teams on a self-reported match that was already confirmed, and asks for a live update (backend#647). An approved application can register webhook endpoints, and OPEN sends it signed events about rating and match changes. On `main`, in no release yet. Link the webhooks guide.
- Step 10: the provenance is the as-of date, the config version and fingerprint, the parameter set version and parameter fingerprint, and match counts. A published rating is identified by the engine version, the parameter set version, and the parameter fingerprint: link `https://github.com/openpickleball/engine/blob/main/docs/parameters.md#identity`. The spec sentence stays.
- Step 11: an adult can turn on a public rating card that shows their demonstration ratings to anyone (ADR 0140). On `main`, in no release yet.
- Known limitations, made-up league matches: for an application that submits directly, approval by two moderators and a check on its matches. In `v0.1.3`, a player on each team must confirm every such match. On `main`, in no release yet, only during the application's trial, when a moderator may release it instead, and for the later matches step 5 names.

### `docs/privacy.md`

- Line 5: replace the second sentence with "Where something is on `main` and in no release yet, the page says so."
- Birth year and month row: others see at most an age group, never the year or month. On `main`, in no release yet, others and an app the player allows can see at most the age in years (ADR 0132).
- Gender division row: the why adds checking which events a player can enter. Who can see it adds an app the player allows, on `main`, in no release yet (ADR 0132).
- Line 25: never shown to someone who is not signed in, with one exception on `main`, in no release yet. An adult can turn on a public rating card (ADR 0140). It shows anyone their OPEN Code and demonstration ratings, never a name. It is off by default. The Privacy Policy in effect does not mention the card, and says that ratings show to signed-in players. The organizer sentence: the API for it is released, and the Privacy Policy says the listing on openpb.org is not built yet.
- Line 27: the production settings turn pictures on, and the Privacy Policy says who can add and see one.
- Add to the paragraph on ages: on `main`, a profile shows a player's age in years from 18, if their setting allows it, and one age group, `50+` (ADR 0132). In no release yet.
- What partners see:
  - First paragraph: no partner application sends results yet, and the policy says OPEN shares no player data with partners today. Drop "The policy has to change before any sharing starts."
  - The "never returns" sentence: name, email address, birth year or month, city, or picture. An age and a gender division have one path, below.
  - Add: with Log in with OPEN, a player can let an app read their age and gender division, to check which events they can enter (ADR 0132). It needs that player's own permission, whatever their privacy settings, and it covers players aged 13 to 17. On `main`, in no release yet. The Privacy Policy describes it.
  - Add: the rating card is open to anyone, partners included, when an adult turned it on.
  - Warning box: partners see players aged 13 to 17 the same way as adults (ADR 0123). This is released, and the Privacy Policy in effect says so. Drop the frontend#523 text, which is closed.
- Line 81: "Deleted player" to everyone on `main` (ADR 0139). The latest release still shows "Private player" to other players, as the Privacy Policy says.

### `docs/security.md`

- Encrypted fields: add a partner's webhook address and signing secret (ADR 0134), on `main`, in no release yet.
- Framing: no other site can frame a backend page, except the rating card, which any site may frame (ADR 0140). The card has no form, script, or sign-in. On `main`, in no release yet.
- Outbound client: accepts only HTTPS, with one exception. In the partner sandbox, a webhook may reach the partner's own machine over plain HTTP (ADR 0138).

### `docs/decisions.md`

- Date: December 19, 2026.
- Changed lines: 0031 (ADR 0140 lets an adult show current ratings without sign-in), 0034 (ADR 0128 lets an application out of its trial end a dispute on its own match), 0040 (ADR 0140 lets any site frame the card), 0052 (ADR 0133 refuses old matches), 0065 (ADR 0138 allows the partner's own machine in the sandbox), 0080 (ADR 0132 shows the age in years and one age group), 0123 (present tense, no waiting on the policy), 0128 (drop "parts of this are still being built").
- Platform and API: 0129. Players and privacy: 0132, 0139. Matches and the ledger: 0130, 0131, 0133. Ratings: 0140, 0141. Partners: 0142, as a proposal with nothing built.
- New group "Webhooks" after Partners: 0134 to 0138. One sentence each, in number order within the group, with no limits or timings.

### `docs/glossary.md`

- Age Group: `50+`, for a Player aged 50 or older. It is the only one. OPEN stores the birth year and month, never the day.
- Dispute: an application out of its trial can also end one on a match it sent with no Event. On `main`, in no release yet.
- OPEN Code: for a Player, Club, Event, Organizer, Match, or Results File. On `main`, in no release yet, a Webhook Endpoint has one too.
- Replay Info: add the parameter set version and parameter fingerprint.
- Add Club Application Grant, Void Dispute (of a void made by a member of the Event's Organizer), Webhook Endpoint, and Rating Card, one line each, from `CONTEXT.md`.

### `plans/2026-11-25-issue-15-update-match-to-rating-for-engine-1-0-0.md`

Lines 20 and 76: replace each grep pattern with "a case-insensitive search of `docs` and `overrides` for the names of other rating systems". Keep the measured result.

## Risks

- Saying that a feature is live when it is only on `main`. Criterion 3 and the review check each one against `v0.1.3`.
- Saying that the Privacy Policy allows something it does not. Each sentence is checked against version 20.
- The rating card could read as "ratings are public". Every mention says demonstration ratings, adults only, off by default.
- Anchors: no existing heading changes.

Not done: `docs/stack.md`, `docs/operations.md`, and `docs/contributing.md` (the audit found no drift), the diagrams, the backend's `CONTEXT.md`, whose Replay Info entry lacks the parameter fields, and any automated drift check. No test pins the new prose: it would only repeat the wording.

## Proof

- Criteria 1 to 7 and 9: review against the sources above.
- Criterion 2: `grep -rn -i 'webhook' docs | grep -i planned` prints nothing. On `origin/main` (01de5f7) it prints two lines.
- Criterion 5: `tests/test_public_pages.py` checks links, order, and repeats. The set of ADR numbers on the page must equal the files in the backend's `docs/adr/`.
- Criterion 8: a case-insensitive search for the names, kept out of this file. On `origin/main` it finds only the issue 15 plan.
- Criterion 10: the gate, and `curl` on each added external link.
- Live drive: serve the site and open every changed page, in light and dark mode, at desktop and phone width.

Measured on the default branch on 2026-12-19: the gate passes (185 tests, "No issues found"). The live OpenAPI document has `/api/v1/organizers/listing` and no webhook, void dispute, or eligibility path. `https://api.openpb.org/embed/v1/players/P-7K3M-QX9H/card` returns 404.
