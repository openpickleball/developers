# How a match becomes a rating

A match passes through several steps before it can move a rating. Each step below is marked:

- **Implemented**: the code is on `main` in the named repository. It may not be released yet, so the live API can lag `main`. The [live OpenAPI document](https://api.openpb.org/api/v1/openapi.json) shows what the API serves now.
- **Planned**: tracked in an issue, not built yet.
- **Deferred**: put off by the maintainers, with no work under way.

The short version: the backend takes, checks, and confirms matches, and keeps them in an append-only ledger. It runs the engine on that ledger and serves the results as pilot ratings. They are not OPEN ratings. No OPEN rating is published.

<figure class="open-diagram" tabindex="0" aria-label="How a match becomes a rating diagram">
--8<-- "match-to-rating.svg"
</figure>

## 1. Submission

**Implemented** in the backend, for players, organizers, and partners.

Every path that adds a match calls one service, `record_match()`, so every path gets the same checks:

- **Players** send a match they played in to `POST /api/v1/matches/`.
- **Organizers** enter one match or upload a CSV file of results for an Event ([ADR 0036](https://github.com/openpickleball/backend/blob/main/docs/adr/0036-csv-results-files.md)).
- **Partners** with an approved application send one match to `/api/v1/partner/matches` ([ADR 0085](https://github.com/openpickleball/backend/blob/main/docs/adr/0085-partner-match-submission-and-reads.md)), or up to 100 to `/api/v1/partner/matches/bulk`. See the [partner docs](https://partner.openpb.org).

Players are named by OPEN Code. An example body for a player's own match, with made-up codes:

```json
{
  "format": "doubles",
  "played_on": "2026-11-14",
  "team_a": ["P-7K3M-QX9H", "P-4TNW-2R8N"],
  "team_b": ["P-9HDQ-6MA2", "P-2ZC8-VJ5M"],
  "games": [{"team_a": 11, "team_b": 7}, {"team_a": 9, "team_b": 11}, {"team_a": 11, "team_b": 8}]
}
```

## 2. Permission check

**Implemented** in the backend.

The submitter is checked before anything else, so a refused submitter learns nothing about other matches. A refusal is a 403. Who may submit depends on the match:

- **A match with an Event** needs authority for that Event. That is a member of its verified Organizer, with two-factor authentication, or an approved Partner Application that the Organizer owns or granted. If the match or its Event names a Club, that Club must also have granted the Organizer.
- **A match with no Event, from an application**, needs a separate approval by two moderators ([ADR 0128](https://github.com/openpickleball/backend/blob/main/docs/adr/0128-approved-apps-submit-matches-directly.md)). Such a match may name a Club, but only if that Club granted the application.
- **Any other match with no Event** is a self-submission. Only a player in the match may send it.

A role at a Club gives no right to submit. See [ADR 0012](https://github.com/openpickleball/backend/blob/main/docs/adr/0012-match-submission-permissions.md) and [ADR 0021](https://github.com/openpickleball/backend/blob/main/docs/adr/0021-organizers-are-the-trusted-submitters.md).

## 3. Validation

**Implemented** in the backend.

One function, `validate_match()`, holds the match rules. In each game, the winner reaches the target and wins by 2 (past the target, by exactly 2), unless the match is set to win by 1 or has a score cap. Team size fits the format, and no player appears twice. A match is best of 1, 3, or 5, with games to 11, 15, or 21 and side-out or rally scoring, and its 1 to 5 games decide it. The date is not in the future or outside the Event's dates. The function reports every problem at once, as a 422 with one item per problem. A validation message never repeats the submitted value.

A match played more than 30 days before OPEN receives it is also refused, with the code `too_old`. A correction may keep the old date ([ADR 0133](https://github.com/openpickleball/backend/blob/main/docs/adr/0133-matches-older-than-30-days-are-refused.md)).

## 4. Duplicate detection

**Implemented** in the backend.

Each match gets a fingerprint of its teams, date, and scores. An exact duplicate of a match that is not voided is refused with a 409, and so is a partner's repeated external id. There is an exception: an Event submission that repeats a player's pending match can confirm it instead. In the latest release, so can an application that has finished its own trial, by sending the same match on its own with no Event. On `main`, in no release yet, an application's match never confirms a player's report (see [Confirmation and dispute](#5-confirmation-and-dispute)). A near duplicate (same teams and date, other scores) is saved but flagged, and the flag holds both matches from counting.

The hold can end in these ways:

- Both matches are vouched for. The Organizer vouches for an Event match. A player on each team vouches for a self-reported match, a match an application sent with no Event, or a match recorded during its Organizer's trial (see [Confirmation and dispute](#5-confirmation-and-dispute)). While an Organizer is in its trial, nobody can vouch for its other Event matches. An application that has finished its own trial also vouches for a match it sent with no Event, unless that match had to wait for its players.
- Either match is voided.
- The hold period ends, after 14 days by default, and the earlier match is confirmed. The newer match is then voided. If the earlier match is still pending or disputed, the hold continues.

On `main`, in no release yet, [ADR 0148](https://github.com/openpickleball/backend/blob/main/docs/adr/0148-repeat-matches-on-one-day.md) changes four things:

- One sender can say that two matches of the same teams on one day are two, and then both can count. An application sends two external ids. An organizer lists both in its results file, with a match number for each when the scores are the same. A player names the earlier report, but cannot name a match from an organizer or application.
- A player's report that is not confirmed usually no longer stops a match from an organizer or application. That match is recorded beside the report and counts. If the report is confirmed later with the same scores, only the recorded match counts. If it is confirmed with other scores, both are held.
- Between a player's report and such a match with other scores, the hold period starts when the report is confirmed. A report with other scores that nobody has confirmed is no longer voided at the end of the hold period. Like any pending match, it is voided if nobody confirms it in time.
- A hold can also end when one sender has sent both matches.

None of this ends a hold with a disputed match.

Moderators do not settle duplicates. See [ADR 0011](https://github.com/openpickleball/backend/blob/main/docs/adr/0011-duplicate-match-detection.md) and [ADR 0034](https://github.com/openpickleball/backend/blob/main/docs/adr/0034-lowest-level-resolution.md).

## 5. Confirmation and dispute

**Implemented** in the backend, including the player operations `POST /api/v1/matches/{code}/confirm` and `/dispute`.

A match has four statuses: pending, confirmed, disputed, and voided. How it is confirmed depends on who sent it:

- **An Event match** is confirmed when it is created. The exception is a new Organizer's trial. Its matches then stay pending until a player on each team confirms them or a moderator releases them ([ADR 0064](https://github.com/openpickleball/backend/blob/main/docs/adr/0064-organizer-and-application-vetting.md)).
- **A match an application sent with no Event** stays pending during the application's own trial, until a player on each team confirms it or a moderator releases it. After the trial, the match is confirmed when it is recorded. The exception is one that repeats an earlier trial match or disputed match, which waits for its players too ([ADR 0128](https://github.com/openpickleball/backend/blob/main/docs/adr/0128-approved-apps-submit-matches-directly.md)).
- **A self-submission** stays pending until a player on each team confirms it. Sending it counts as the submitter's own confirmation. It is also confirmed when someone with authority over an Event, whose Organizer is not in its trial, submits the same match (same teams, date, and scores) as a single match, not in a CSV upload or a bulk request. In the latest release, an application that has finished its own trial can confirm one too, by sending the same match on its own with no Event. On `main`, in no release yet, no application can: its match is recorded as its own, beside the report, and only a single match that an Organizer's member adds confirms one ([ADR 0148](https://github.com/openpickleball/backend/blob/main/docs/adr/0148-repeat-matches-on-one-day.md)). A report confirmed without a player on each team stays self-reported, and it moves no rating until a player on each team has confirmed it. A player can add that confirmation later, and OPEN then rates the match ([ADR 0024](https://github.com/openpickleball/backend/blob/main/docs/adr/0024-engine-match-type-confirmers-and-rating-format.md)).

A player may dispute a match once, and may withdraw the dispute. A disputed match stops counting until the dispute is settled:

- The players settle a self-reported match, by withdrawing the dispute or correcting the match.
- The Organizer settles an Event match, unless one of the trial limits below applies.
- A dispute ends only by withdrawal or expiry on a match recorded during its Organizer's trial, and on any Event match while its Organizer is in its trial.
- The same is true of a match an application sent with no Event, during the application's own trial. After the trial, the application can also end the dispute by voiding or correcting the match, but never by confirming it.
- A dispute nobody settles expires after 30 days by default, and the match is voided.

A player can also dispute a void made by a member of the Event's Organizer, for 30 days after it, unless the void settled an earlier dispute. The voided match stays voided, whatever the outcome. The Organizer either upholds the void or brings the result back as a new match. If nobody settles the dispute, the void stands ([ADR 0131](https://github.com/openpickleball/backend/blob/main/docs/adr/0131-players-dispute-an-organizers-void.md)).

Moderators do not settle disputes ([ADR 0034](https://github.com/openpickleball/backend/blob/main/docs/adr/0034-lowest-level-resolution.md)). A daily task voids a match that is still pending after 30 days by default, and no setting turns this off. See [ADR 0013](https://github.com/openpickleball/backend/blob/main/docs/adr/0013-match-confirmation-and-changes.md) and [ADR 0015](https://github.com/openpickleball/backend/blob/main/docs/adr/0015-first-party-match-endpoints.md).

## 6. The append-only ledger and corrections

**Implemented** in the backend.

The ledger is the ordered record of every counted match, and it is the source of truth for ratings. A match is never deleted, and only its status ever changes. A wrong match is voided, and a correction is a new match that points to it, so the ledger keeps both. A match counts when it is confirmed and no open duplicate flag holds it. The backend sends every counted match to the engine, but the engine does not rate one that its own rules reject, such as a self-reported match that a player on each team has not confirmed. Every status change writes an Audit Event to an append-only audit log ([ADR 0007](https://github.com/openpickleball/backend/blob/main/docs/adr/0007-append-only-audit-log.md)). Some changes send a signal inside their transaction, for other parts of the backend to use. Confirming a match sends `match_confirmed`, even when a duplicate flag still holds it, so a receiver checks whether the match counts. Voiding, correcting, or disputing a counting match, or holding it with a new flag, sends `match_changed`, and so does a held match counting again because the match holding it was voided or both matches were vouched for. A correction of a counting match sends `match_changed` instead of `match_confirmed`. The ratings app listens to both: the first asks for a live update, and the second asks for a replay.

There are three more signals. `match_teams_confirmed` is sent when a player's confirmation completes both teams on a self-reported match that was already confirmed, and the ratings app then asks for a live update. `match_corrected` and `match_voided` are sent whether or not the match counted, and webhooks use them ([ADR 0135](https://github.com/openpickleball/backend/blob/main/docs/adr/0135-webhook-events-outbox.md)).

An approved application can register webhook endpoints, and OPEN sends them signed events about rating and match changes. The backend's [webhooks guide](https://github.com/openpickleball/backend/blob/main/docs/partners/webhooks.md) has the details.

## 7. Engine adapter

**Implemented** in the backend.

The backend pins one exact engine version from PyPI ([ADR 0095](https://github.com/openpickleball/backend/blob/main/docs/adr/0095-install-the-engine-from-pypi.md)). It loads the engine's published parameter set `v1`, so the pilot ratings come from `v1`, not from the `Config()` defaults. One adapter module maps counted matches to the engine's input. See the backend's [engine guide](https://github.com/openpickleball/backend/blob/main/docs/engine.md). The match type comes from the Event's kind. For a match an approved application sent with no Event, it comes from the application's label: tournament, league, or recreational verified. A player's own submission is self-reported. The backend never computes ratings itself: the math lives in the engine.

## 8. How the engine moves a rating

**Implemented** in the engine.

The engine is an open-source Python package, `openpickleball-engine`, under AGPL-3.0-or-later. Its [rating model](https://github.com/openpickleball/engine/blob/main/docs/model.md) states every equation it uses and the function that computes each one. In short:

- **Expected result.** A team's rating is the mean of its players' ratings. The gap between the two teams gives each team an expected share of the points.
- **Performance.** By default, a team's performance is its share of all points across the match's games. The rating moves by the difference between that share and the expected share. So a team can win and still lose rating, when it wins by less than expected, and a team that loses by about as much as expected barely moves. See [match performance](https://github.com/openpickleball/engine/blob/main/docs/behavior.md#match-performance).
- **Uncertainty.** Each rating carries a rating deviation (RD). Each player moves by their own K, which grows with their RD, so a new or returning player moves faster than a settled one. RD shrinks with each counted match and grows with inactivity. Inactivity never moves the rating itself.
- **Weight.** The match type sets how much a match counts. Under the current defaults: tournament 1.00, league 0.90, recreational verified 0.75, and self-reported 0.40. The `v1` parameter set below uses the same weights. Longer games and more games add a little weight, up to a cap. These defaults are declared choices or uncalibrated placeholders, as the [parameter table](https://github.com/openpickleball/engine/blob/main/docs/model.md#parameters) marks each one.

The engine also ships a published parameter set, `v1`, which a caller loads on purpose with `Config.published("v1")`. It is the first set fitted on match data. It declares a scale of 1.0 in place of the default 2.9, fits the side-out win calibration, and scales K by the fitted side-out scale (1.0 / 1.112). On held-out matches it showed no measurable gain over the defaults, so `Config()` is unchanged. The evaluation's simulations also found that `v1` moves ratings faster, so losing on purpose and colluding accounts move ratings further under it. The backend uses `v1`, so this applies to the pilot ratings. See [PARAMETERS.md](https://github.com/openpickleball/engine/blob/main/PARAMETERS.md).

Every result reports the expected share, the actual share, the difference, the weight, and each player's change, so any rating change can be explained from the match that caused it. A replay of the same ledger, seeds, config, and date always gives the same ratings, so any change can also be reproduced (see [Replay with provenance](#10-replay-with-provenance)). The engine can also predict a match before it is played, as an expected point share and a win probability. The API can give a signed-in player a prediction for a match they would play in ([ADR 0146](https://github.com/openpickleball/backend/blob/main/docs/adr/0146-match-prediction.md)), and show how a score would move their own pilot rating ([ADR 0160](https://github.com/openpickleball/backend/blob/main/docs/adr/0160-simulating-how-a-score-moves-a-rating.md)). Both are on `main`, in no release yet, and off by default.

## 9. Live updates

**Implemented** in the engine and the backend.

When a match is confirmed between replays, the backend queues a live update, and the engine updates the ratings at once, if its rules accept the match ([ADR 0027](https://github.com/openpickleball/backend/blob/main/docs/adr/0027-live-rating-updates-and-engine-snapshot.md)). These live updates are provisional. Each rating carries a count of live updates since the last replay, so a reader can tell a provisional rating from an authoritative one. A match played before a player's latest one waits for a replay.

## 10. Replay with provenance

**Implemented** in the engine and the backend.

Authoritative ratings come from a deterministic replay: the engine rebuilds every rating from the seeds and the full ledger as of a date. The same ledger, seeds, config, and date always give the same result. Each replay returns its provenance: the as-of date, the config version and config fingerprint, the parameter set version and parameter fingerprint, and match counts. The backend stores that provenance with every replay, with the engine and spec versions, so any rating can be reproduced. No OPEN rating is published yet. When one is, the engine version, the parameter set version, and the parameter fingerprint will identify it. See the engine's guide to [parameter identity](https://github.com/openpickleball/engine/blob/main/docs/parameters.md#identity).

The backend asks for a replay when what counts changes, such as a void, a correction, or a dispute ([ADR 0028](https://github.com/openpickleball/backend/blob/main/docs/adr/0028-rating-replays-after-match-changes.md)). It also runs one on the engine's published schedule ([ADR 0060](https://github.com/openpickleball/backend/blob/main/docs/adr/0060-scheduled-replays-for-reliability-decay.md)). Each published version of the [rating spec](https://github.com/openpickleball/rating-spec) will name the config version and fingerprint that implement it.

## 11. Serving ratings

**Implemented** in the backend, as pilot ratings.

Signed-in players read pilot ratings, rating history, stats, and rankings ([ADR 0031](https://github.com/openpickleball/backend/blob/main/docs/adr/0031-rating-lookup-and-history.md)). Approved partner applications read pilot ratings and their history for singles and doubles ([ADR 0086](https://github.com/openpickleball/backend/blob/main/docs/adr/0086-partner-rating-reads.md)). On `main`, in no release yet, an application that a player has linked and allowed to read ratings can show that player's pilot ratings on a card, on the websites it registered ([ADR 0149](https://github.com/openpickleball/backend/blob/main/docs/adr/0149-rating-card-only-on-linked-apps.md)). The card is off until a setting turns it on. The latest release still has an older card, which an adult turns on and anyone can then see ([ADR 0140](https://github.com/openpickleball/backend/blob/main/docs/adr/0140-public-rating-card.md)). Reading is free. Only singles and doubles are official rating formats. Mixed, men's, and women's doubles are category stats ([ADR 0103](https://github.com/openpickleball/backend/blob/main/docs/adr/0103-singles-and-doubles-are-the-only-official-ratings.md)). On `main`, in no release yet, a player can also see their own results against what their pilot rating predicted ([ADR 0162](https://github.com/openpickleball/backend/blob/main/docs/adr/0162-store-what-the-engine-reports-for-each-match.md)).

The engine is the reference implementation of the OPEN rating method, and its outputs are not OPEN ratings. No OPEN rating is live. Ratings go live only after the steps in the [roadmap](https://github.com/openpickleball/.github/blob/main/ROADMAP.md), including published validation results and a seated governing board.

## Starting ratings

**Implemented** in the engine and the backend.

Every player starts at the engine's default rating, 3.5, in singles and doubles, with a high RD, so their first matches move it most. OPEN takes no rating from another system, typed by the player or verified ([backend#746](https://github.com/openpickleball/backend/issues/746)). The engine package can start a player from an external rating, but the backend never uses that.

## Reliability and established ratings

**Implemented** in the engine and the backend, which serves both with each pilot rating.

Reliability is a score from 0 to 100, earned only from OPEN matches. It combines the player's RD with the variety of their partners and opponents over the last year.

A rating is **established** when its reliability is at least 60 and the player has at least 3 counted verified matches: tournament, league, or recreational verified. Those come from an Event an Organizer runs, or from an application that two moderators approved to submit directly. Self-reported matches can raise reliability, but they never count toward that minimum. The engine reports whether a rating is established with every player summary, so a rating that is not established can be labeled as such. Both thresholds are labels: they change no rating. See [Established](https://github.com/openpickleball/engine/blob/main/docs/behavior.md#established).

Engine 1.1.0 also keeps the reliability number itself below 60 until a player has the minimum verified matches ([engine#164](https://github.com/openpickleball/engine/issues/164)). The backend's `main` runs 1.1.0 ([ADR 0161](https://github.com/openpickleball/backend/blob/main/docs/adr/0161-adopt-engine-1-1-0.md)). The latest release runs 1.0.0, which does not have this cap. There, a player with only self-reported matches can show 60 or more, but is never established. The next replay corrects current ratings stored before the change. Rating history is never changed, so the history, a player's recaps, and their data export can still show the older number.

## Evaluation

**Implemented** in the engine: the tools. An initial evaluation is published. **Planned**: an evaluation on matches submitted through OPEN, and testing the engine on real matches in the pilot.

The engine predicts each match from ratings that have not seen it yet, then scores those predictions for error and calibration. It also fits the expectation scale and the win probability calibration, and says when the data do not pin a value down. See [evaluation and calibration](https://github.com/openpickleball/engine/blob/main/docs/model.md#evaluation-and-calibration). The [evaluation repository](https://github.com/openpickleball/evaluation) holds the methodology and results of an initial evaluation on one club's play. It was not pre-registered, so no result in it is confirmatory. A planned test on that club's later play was withdrawn before it was scored. The next evaluation will use matches submitted through OPEN, under a method published before any of them is scored. That [method](https://github.com/openpickleball/evaluation/blob/main/METHOD.md) is a draft. The initial evaluation compares the engine with standard rating algorithms run on the same matches. OPEN will also use matches from the pilot to test and improve the engine (see the [pilot notice](https://github.com/openpickleball/.github/blob/main/PILOT.md)). Publishing validation results is a step that the [roadmap](https://github.com/openpickleball/.github/blob/main/ROADMAP.md) requires before any rating goes live.

## Closed groups

**Implemented** in the engine as a label. Its reliability cap is **off by default**.

Ratings are relative. A group that plays only itself has no matches that tie its scale to anyone else's, so its ratings can drift away from the wider network. RD and variety cannot see this: a closed group can reach low RD, full variety, and established ratings on its own. Matches between players from different groups are what place those groups on one scale.

So the engine reports network connectivity with every player summary: whether the player's group of regular partners and opponents connects to the wider network, through enough outside players on enough dates. When `connectivity_reliability_cap` is set, a player who is not connected has reliability held under the cap, so their rating is not established. The cap is off by default because group sizes can game the rule and it could cap players in a real but smaller community. A proposal to make the rule more robust was closed without the change ([engine#86](https://github.com/openpickleball/engine/issues/86)), so the cap stays off. See [Network connectivity](https://github.com/openpickleball/engine/blob/main/docs/behavior.md#network-connectivity).

## Guarding against gamed ratings

Each guard below is marked like the steps above. None of them costs a player anything or needs a paid verification. The guards are not complete: see [Known limitations](#known-limitations) below.

**Self-reported matches.** **Implemented** in the engine and the backend. A self-reported match moves a rating only when a player on each team confirms it (see [Confirmation and dispute](#5-confirmation-and-dispute)). It weighs 0.40 against a tournament match's 1.00. Under the defaults and `v1`, each earlier self-reported match between the same two teams in the last 90 days halves its weight, and a fifth one in that window is rejected. In engine 1.1.0, all doubles formats share one count. It also covers matches up to 90 days after a match's date, so sending matches in another order does not avoid the limit.

**Losing on purpose to enter a lower division.** Partly **implemented**, partly **deferred**, in the backend.

- Implemented, on `main`, in no release yet: signed-in players and approved applications can see a player's peak pilot ratings ([ADR 0079](https://github.com/openpickleball/backend/blob/main/docs/adr/0079-peak-ratings.md)). One is the highest from matches played in the last 12 months, and the other is a lifetime high. Peaks come only from a replay, so a new match can take about a week to count. Once OPEN publishes ratings, an organizer can use the 12-month peak in its division rules, so lowering a rating before an event gains less. That is the organizer's choice, and OPEN itself never checks a division. See the backend's [guidance for organizers](https://github.com/openpickleball/backend/blob/main/docs/peak-ratings.md).
- Deferred: flag a player whose results in self-reported or recreational play are far better than in tournament or league play ([backend#175](https://github.com/openpickleball/backend/issues/175)).

The engine does not cap how far one match can move a rating, beyond the 2.0 to 8.0 range. A proposed cap on the rating lost in one lopsided match was closed, because a cap discards evidence ([engine#163](https://github.com/openpickleball/engine/issues/163)). [evaluation#16](https://github.com/openpickleball/evaluation/issues/16) plans to test another engine setting for the same problem.

**Multiple and colluding accounts.** Partly **implemented**, partly **deferred**.

- Implemented: an established rating needs verified matches, from an Event an Organizer runs or from an application approved to submit directly. So accounts that only confirm each other's self-reported matches can never become established.
- Implemented: every replay reports the net rating its matches added to or removed from each rating format, so rating created by repeated matches between the same accounts shows up.
- Implemented: flag unusual submissions from trusted submitters, such as an Organizer's first matches or a large batch ([ADR 0049](https://github.com/openpickleball/backend/blob/main/docs/adr/0049-flag-unusual-submissions.md)).
- Deferred: detect rings of accounts that confirm each other's matches, for example a set of players whose matches are almost all against each other, from data OPEN already holds ([backend#209](https://github.com/openpickleball/backend/issues/209)).
- Deferred: show anomaly flags to organizers in a feed ([backend#213](https://github.com/openpickleball/backend/issues/213)).

The deferred work waits until ratings are used for something worth gaming. A proposal to limit the rating that repeated matches between the same accounts can create, beyond the self-reported rule above, was closed without the change ([engine#82](https://github.com/openpickleball/engine/issues/82)).

Moderators see each Organizer's flag counts today. OPEN never applies an automatic penalty for them: an anomaly flag does not change a rating or stop a match counting. (A near duplicate flag is different: it holds a match, as [Duplicate detection](#4-duplicate-detection) says.)

### Known limitations

The guards above do not stop every way to game a rating. The engine README's [Known limitations](https://github.com/openpickleball/engine/blob/main/README.md#known-limitations) lists what the engine does not catch, found by simulating leagues of invented players. Reliability flags none of them.

- **Regular partners end up with the same rating.** Two players who always play together get the same updates, so the engine cannot tell who carries whom.
- **Losing on purpose is not detected.** A thrown match lowers the rating, and nothing in the rating's uncertainty or reliability shows it. Peak ratings, on `main`, in no release yet, limit what a player gains from it only where an organizer uses them, and they do not detect it.
- **Made-up league matches between colluding accounts count without limit.** What stands in the way is Organizer verification or, for an application that submits directly, approval by two moderators and a trial. During the application's trial, a player on each team must confirm each such match, or a moderator may release it. After the trial, only a few matches still wait for their players (see [Confirmation and dispute](#5-confirmation-and-dispute)). For self-reported matches, the repeat rule shrinks the gain but does not remove it.
- **A closed group can be labeled established.** The connectivity cap meant for this is off in `Config()` and in `v1` (see [Closed groups](#closed-groups)).
