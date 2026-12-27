# Plan: Update the release markers for backend v0.3.0 (issue #47)

Risk tier: Medium. Prose only, and no behavior changes, but it edits six pages, and a wrong edit could say that a feature is on when it is off.

Domain skills: none applicable. This is Markdown. The Django, django-ninja, allauth, Celery, FastAPI, React, React Native, Expo, Brevo, and frontend design skills do not apply: no application code, layout, or style changes.

## Acceptance criteria

1. No page says that something in v0.3.0 is in no release yet.
2. No page describes v0.2.0 behavior as the latest release's.
3. Each feature that is off in production is still described as off: rating cards, match predictions, and score simulations. Google sign-in is described as off by default in the code and on in the production settings.
4. Each changed claim is true at the backend tag `v0.3.0`.
5. `docs/network-health.md` no longer opens with "Two public sources", and names the status page, the rating status, and the network stats.
6. The general statements stay: "can be a release behind" (`architecture.md` 49, `operations.md` 3, `privacy.md` 5, `security.md` 7) and the "Implemented" definition (`match-to-rating.md` 5).
7. The status notice stays. Nothing implies that an OPEN rating is live or validated.
8. No emojis, no em dashes, and nothing loaded from another host. The full gate passes.

## Files that change

Line numbers are from `origin/main` at caf3189. Change only the sentences named here, and keep every ADR link that a kept sentence carries. "Drop the marker" means remove "On `main`, in no release yet," (or the same words elsewhere in the sentence) and fix the capital letter.

### docs/architecture.md

- 45: replace the last sentence with: "The card is off until a setting turns it on. It is not on in production yet, so there every card says "Rating not available"."
- 47: replace the paragraph with: "The first version of the card, at `/embed/v1/players/{code}/card` ([ADR 0140](https://github.com/openpickleball/backend/blob/main/docs/adr/0140-public-rating-card.md)), shows no rating to anyone."
- 51: delete the paragraph and one blank line beside it.
- 59: replace "The backend's `main` pins 1.1.0 (ADR 0161 link), and the latest release runs 1.0.0." with "It pins 1.1.0 (same link)."

### docs/glossary.md

- 52: the last sentence becomes "It is off until a setting turns it on, and it is not on in production yet."
- 53: delete the last sentence.
- 54: delete the last sentence. The first sentence becomes: "a Player's highest pilot rating in one Rating Format right after a counted Match that left them with a reliability of 60 or more, from the last 12 months or from all time."

### docs/match-to-rating.md

- 61: replace "In the latest release, so can an application ... On `main`, in no release yet, an application's match never confirms a player's report" with "An application's match never confirms a player's report". Keep the link to Confirmation and dispute. Changed after review: also make the refusal of an exact duplicate and the hold on a near duplicate the usual case ("usually"), and point to the ADR 0148 rules below. Stated flatly, they contradict those rules, which let some repeats count. A partner's repeated external id stays refused, and an application's match still never confirms a report. These go in a paragraph of their own, so "usually" does not reach them. The line after them becomes "A hold can end in these ways:", because the hold is no longer in the paragraph just before it.
- 67: "The newer match is then voided" becomes "The newer match is then usually voided". Added after review, for the same reason: ADR 0148 does not void an unconfirmed report at the end of the hold period when it is beside an organizer's or application's match with other scores.
- 69: the lead-in becomes "The rules above are the usual case. [ADR 0148](same link) makes exceptions to them and adds to them:". Changed after review: "sets four rules for repeat matches" no longer said that the bullets override the rules above. "Adds to them" covers the last bullet, which is one more way that a hold ends. In the bullets under it, "usually no longer stops" becomes "usually does not stop", and "is no longer voided" becomes "is not voided". Change nothing else in them.
- 88: replace the two sentences from "In the latest release, an application" to the ADR 0148 link with: "No application can confirm one: its match is recorded as its own, beside the report. Of the matches that Organizers and applications send, only a single one that an Organizer's member adds confirms a report ([ADR 0148](same link))." Changed while implementing: "only a single match" alone read as if players could not confirm a report.
- 131: the last sentence becomes "Both are off by default, and neither is on in production yet."
- 151: drop both markers. After "The card is off until a setting turns it on" add ", and it is not on in production yet". Delete the sentence about the older card.
- 169: replace the three sentences from "The backend's `main` runs 1.1.0" to "but is never established." with: "The backend runs 1.1.0 ([ADR 0161](same link)). It ran 1.0.0 before, which does not have this cap: a player with only self-reported matches could show 60 or more, but was never established." Keep the rest of the paragraph. It explains the older numbers.
- 193: "Implemented, on `main`, in no release yet:" becomes "Implemented:". After the sentence that names the two peaks, add: "A match counts toward a peak only if it left the player with a reliability of 60 or more."
- 215: delete ", on `main`, in no release yet,".

### docs/privacy.md

- 25: drop the marker, so the sentence reads "This is easier because a match shows how it changed a player's rating (ADR 0156 link)."
- 29: drop the marker. "The card is off until a setting turns it on, and the Privacy Policy describes it." becomes "The card is off until a setting turns it on, and it is not on in production yet. The Privacy Policy describes it."
- 31: delete the paragraph and one blank line beside it.
- 59: delete ", on `main`, in no release yet".
- 67: drop the marker. After the first sentence add: "The card is not on in production yet." Added while implementing: without the marker, the paragraph read as if apps can show the card today.

### docs/security.md

- 20: drop the marker. "the production settings on `main` turn it on" becomes "the production settings turn it on".
- 66: drop the marker. Replace the two sentences about the older card with: "Any site may frame the first version of the card ([ADR 0140](same link)), which shows no rating to anyone."

### docs/network-health.md

- 3: becomes "Three public sources show how OPEN is doing right now: the status page, the rating status, and the network stats. None of them needs an account."

## Order of work

1. Edit the pages in the order above.
2. Run the greps under Proof, then the gate, then check the built pages.
3. Commit.

## Risks

- The riskiest step is the rating card. Its marker carried two facts, unreleased and off, and only the first one is out of date.
- Deleting `architecture.md` 51 loses no fact: line 49 links the live OpenAPI document, which lists what is served.
- Two edits go past the markers: the reliability minimum for a peak (`glossary.md` 54, `match-to-rating.md` 193). Without it those claims are incomplete at `v0.3.0`, which criterion 4 does not allow.

## Not done here

- No changes to `docs/decisions.md`, `diagrams/`, or `overrides/`. They hold no release marker.
- No test that bans the marker words. The next unreleased feature will need them again.
- Merging this does not update dev.openpb.org. A deploy of the sites app does.

## Proof

No new test. The change is prose, and a test that pins its wording would prove nothing about its truth.

Checked on 2026-12-27 against the backend tag `v0.3.0`, which is the same commit as `main` (7e9f316f):

- Engine: `pyproject.toml` pins `openpickleball-engine==1.1.0`. The live rating status answers `"engine_version": "1.1.0"`.
- Cards: `RATING_CARDS_ENABLED` defaults to off in `config/settings.py`, `.do/production.yaml` does not set it, and `docs/partners/rating-card.md` says that every production card says "Rating not available". `apps/embed/views.py` gives the neutral card for every code at the v1 address, and lets any site frame it. The live v1 address does the same.
- Predictions and simulations: both settings default to off outside DEBUG, and `.do/production.yaml` sets neither. Both live operations answer 404 without a sign-in, which is what they do while off.
- Google: `.do/production.yaml` sets `GOOGLE_LOGIN_ENABLED` to true. The live sign-in configuration lists Google.
- Confirming a report: `_confirmable` in `apps/matches/services.py` returns no pending report for a match with an external id, and ADR 0148 says that only a member's single added match confirms one.
- Peaks: ADR 0079 and `CONTEXT.md` hold the reliability minimum of 60.

Commands for the criteria:

- 1 and 2: `grep -rnE 'no release yet|latest release|older card' docs` must print only the general statement at `privacy.md` 5.
- 3: `grep -rnE 'off by default|until a setting|not on in production|in production yet' docs` must show the card on `architecture.md`, `glossary.md`, `match-to-rating.md`, and `privacy.md`, predictions and simulations on `match-to-rating.md`, and Google on `security.md`.
- 6: `grep -rn 'release behind' docs` must print the same four lines as before.
- 8: `uv run pytest`, `uv run python scripts/check_docs.py`, `uv run zensical build --strict`.
- Live drive: serve the built site and read each changed paragraph on the six pages.
