---
description: How a match result is sent, checked, confirmed, and turned into a pilot rating, step by step, with the method's known limitations.
---

# How a match becomes a rating

## In short

1. **Someone sends in a result.** A player, an organizer, or an app sends the teams, the date, and the score of each game.
2. **OPEN checks it.** The sender must be allowed to send it, the score must be possible, and OPEN must not already have the match.
3. **The match is confirmed.** A result from a verified organizer's event is usually confirmed at once. A new organizer's results first go through a trial, when the players confirm them. A result that a player sends needs a player on each team to confirm it.
4. **A wrong score can be disputed.** The match stops counting until the dispute is settled.
5. **The rating moves.** OPEN compares the share of the points each team won with the share it expected from the players' ratings. A team that does better than expected goes up, even if it loses. A team that does worse goes down, even if it wins. A new player's rating moves faster than a settled one, and a tournament match counts more than one that players report themselves.
6. **OPEN works every rating out again.** On a schedule, and when a counted match changes, it rebuilds all ratings from the full record of matches. So a rating can change when the player has not played.

These are pilot ratings, not official OPEN ratings. They can change, and confirmed matches recorded in the pilot carry over and count toward official ratings. The [pilot notice](https://github.com/openpickleball/.github/blob/main/PILOT.md) says more.

The method has limits, and you can challenge it: see [Known limitations](#known-limitations). The [exact match rules](match-rules.md) cover unusual matches, and the [glossary](glossary.md) explains the terms. The [worked example](#a-worked-example) follows one match from the score to each player's change.

## A worked example

Ana, Ben, Cleo, and Dev are made up, and so are their matches. Ana is new and starts at 3.0. The others have each played 12 matches. In a tournament, Ana and Ben lose one game to Cleo and Dev, 9-11.

1. **OPEN rates each team.** A team's rating is the average of its two players' ratings. Ana and Ben's is 2.92, and Cleo and Dev's is 3.55.
2. **It works out what to expect.** From that gap, it expects Ana and Ben to win about 35% of the points. That is about 7 of the 20 points played.
3. **It compares that with the score.** Ana and Ben won 9 of the 20 points, which is 45%.
4. **The ratings move.** Ana and Ben did better than expected, so they go up, even though they lost. Cleo and Dev won by less than expected, so they go down.
5. **Each player moves by their own amount.** Ana's rating moves about twice as far as the others', because OPEN knows less about a new player.

| Player | OPEN Code | Rating before | Change | Rating after |
| --- | --- | --- | --- | --- |
| Ana | `P-7K3M-QX9H` | 3.00 | +0.13 | 3.13 |
| Ben | `P-4TNW-2R8N` | 2.85 | +0.06 | 2.91 |
| Cleo | `P-2ZC8-VJ5M` | 3.73 | -0.06 | 3.67 |
| Dev | `P-9HDQ-6MA2` | 3.37 | -0.06 | 3.31 |

These numbers come from OPEN's rating engine, version 1.2.0, with the parameter set `v2`, the published group of settings that OPEN uses. [One script](https://github.com/openpickleball/developers/blob/main/scripts/worked_example.py) holds every match and works the example out again. The engine works with unrounded ratings, so a figure you work out from the table can differ in the last digit. The numbers show how pilot ratings move. They are not OPEN ratings. [How the engine moves a rating](#8-how-the-engine-moves-a-rating) explains the method.

## The steps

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

A player sends a match they played in. An organizer enters one match, or uploads a file of results for an event. An approved partner application sends one match, or many at once. Every path gets the same checks, and players are named by OPEN Code. See [How a match is sent](match-rules.md#how-a-match-is-sent).

## 2. Permission check

**Implemented** in the backend.

OPEN checks the sender before anything else. A match in an event needs authority for that event. An application needs a separate approval to send matches with no event. Any other match with no event can be sent only by a player in it. A role at a club gives no right to submit. See [Who may send a match](match-rules.md#who-may-send-a-match).

## 3. Validation

**Implemented** in the backend.

The score must be possible under the match's own format, the teams must fit it, and the date must make sense. A match played more than 30 days before OPEN receives it is refused, except that a correction may keep the old date. See [Validation rules](match-rules.md#validation-rules).

## 4. Duplicate detection

**Implemented** in the backend.

OPEN compares each new match with the ones it already has.

- **An exact copy** has the same teams, date, and scores. It is usually refused.
- **A near copy** has the same teams and date but other scores. It is usually saved and put on hold, and so is the match it resembles. Neither counts until the hold ends.

Two teams can really play twice in one day. When one sender sent both matches, it can say so, and then both can count. Moderators do not settle duplicates. See [Duplicates](match-rules.md#duplicates) for how a hold ends, and for the exceptions.

## 5. Confirmation and dispute

**Implemented** in the backend.

A match has one of four statuses:

- **Pending**: it waits for its players to confirm it. It does not count yet.
- **Confirmed**: usually, the score is agreed, or it came from a trusted sender. It can count.
- **Disputed**: a player says the score is wrong. It does not count until the dispute is settled.
- **Voided**: usually, it was wrong or a repeat, or nobody confirmed it or settled its dispute in time. It does not count, but OPEN keeps it.

A match from a verified organizer's event is confirmed when it is recorded, and so is a match from an application approved to send its own. A new organizer, and a newly approved application, first go through a **trial**: a first period when these matches wait until a player on each team confirms them, or a moderator releases them. A match that a player sends waits for a player on each team. The sender counts as one of them.

<figure class="open-diagram" tabindex="0" aria-label="Match statuses diagram">
--8<-- "match-statuses.svg"
</figure>

What usually moves a match from one status to another:

- **Recorded to pending**: it waits for its players.
- **Recorded to confirmed**: it comes from a trusted sender.
- **Pending to confirmed**: a player on each team confirms it, or a moderator releases it from a trial.
- **Pending or confirmed to disputed**: a player disputes it.
- **Disputed to confirmed**: the dispute is settled, and the score stands.
- **Disputed back to pending or confirmed**: the dispute is withdrawn, and the match returns to the status it had before. If several players dispute a match, all of them must withdraw.
- **Pending to voided**: the match is withdrawn or corrected, or it is not confirmed in 30 days.
- **Confirmed to voided**: the match is withdrawn or corrected.
- **Disputed to voided**: the dispute is settled as wrong, the match is corrected, or nobody settles the dispute in 30 days.

Each 30 days is the default limit. A voided match never changes status again: a correction is a new match.

There are exceptions:

- An organizer that has finished its trial can [confirm a match alone](match-rules.md#confirmation) when a player reported it, by sending the same match.
- A moderator can void many matches at once: all those of one upload, or of one sender from a chosen day on ([ADR 0032](https://github.com/openpickleball/backend/blob/main/docs/adr/0032-submission-batches-and-bulk-void.md)).
- When an application's approval is revoked, OPEN voids its trial matches that still wait to be confirmed ([ADR 0128](https://github.com/openpickleball/backend/blob/main/docs/adr/0128-approved-apps-submit-matches-directly.md)).
- OPEN voids some matches that [repeat](match-rules.md#duplicates) another one.

The players settle a dispute on a match they reported. The organizer usually settles one on an event match. Moderators do not settle disputes. See [Confirmation](match-rules.md#confirmation) and [Disputes](match-rules.md#disputes) for the exceptions, the trial limits, and the time limits.

## 6. The append-only ledger and corrections

**Implemented** in the backend.

The ledger is the ordered record of every counted match, and it is the source of truth for ratings. A match is never deleted, and only its status ever changes. A wrong match is voided, and a correction is a new match that points to it, so the ledger keeps both. A match counts when it is confirmed and no open duplicate flag holds it. The backend sends every counted match to the engine, but the engine does not rate one that its own rules reject, such as a self-reported match that a player on each team has not confirmed. Every status change writes an Audit Event to an append-only audit log ([ADR 0007](https://github.com/openpickleball/backend/blob/main/docs/adr/0007-append-only-audit-log.md)).

Backend developers can read about the [signals and webhooks](match-rules.md#backend-signals-and-webhooks) that follow a status change.

## 7. Engine adapter

**Implemented** in the backend.

The engine reads its settings from a **config**. In code, `Config()` is the engine's default settings. A **parameter set** is a published group of settings with a name, such as `v2`, and the engine loads one by that name.

The backend pins one exact engine version from PyPI ([ADR 0095](https://github.com/openpickleball/backend/blob/main/docs/adr/0095-install-the-engine-from-pypi.md)). It pins 1.2.0 and loads the engine's published parameter set `v2`, so the pilot ratings come from `v2`, not from the `Config()` defaults ([ADR 0178](https://github.com/openpickleball/backend/blob/main/docs/adr/0178-load-parameter-set-v2.md)). One adapter module maps counted matches to the engine's input. See the backend's [engine guide](https://github.com/openpickleball/backend/blob/main/docs/engine.md). The match type comes from the Event's kind. For a match an approved application sent with no Event, it comes from the application's label: tournament, league, or recreational verified. A player's own submission is self-reported. The backend never computes ratings itself: the math lives in the engine.

## 8. How the engine moves a rating

**Implemented** in the engine.

Three terms help here. In **side-out** scoring, only the serving team can score. **Held-out** matches are kept back while the settings are chosen, so they test the settings on play that had no part in the choice. **Calibration** adjusts a setting to fit real results. For win chances, it means that of the matches where a team is given a 70% chance, it should win about 70%.

The engine is an open-source Python package, `openpickleball-engine`, under AGPL-3.0-or-later. Its [rating model](https://github.com/openpickleball/engine/blob/main/docs/model.md) states every equation it uses and the function that computes each one. In short:

- **Expected result.** A team's rating is the mean of its players' ratings. The gap between the two teams gives each team an expected share of the points.
- **Performance.** By default, a team's performance is its share of all points across the match's games. The rating moves by the difference between that share and the expected share. So a team can win and still lose rating, when it wins by less than expected, and a team that loses by about as much as expected barely moves. See [match performance](https://github.com/openpickleball/engine/blob/main/docs/behavior.md#match-performance).
- **Uncertainty.** Each rating carries a rating deviation (RD). Each player moves by their own K, which sets how far one match can move them, and which grows with their RD, so a new or returning player moves faster than a settled one. RD shrinks with each counted match and grows with inactivity. Inactivity never moves the rating itself.
- **Weight.** The match type sets how much a match counts. Under the current defaults: tournament 1.00, league 0.90, recreational verified 0.75, and self-reported 0.40. The `v2` parameter set below uses the same weights. Longer games and more games add a little weight, up to a cap. These defaults are declared choices or uncalibrated placeholders, as the [parameter table](https://github.com/openpickleball/engine/blob/main/docs/model.md#parameters) marks each one.

The engine also ships published parameter sets, which a caller loads on purpose, for example with `Config.published("v2")`. The backend uses `v2`. Under it, a one-point gap between two teams means that the stronger team should win about 73% of the points, a side-out game of about 11-4. `v2` is `v1` in other units, not a more accurate set: its scale and K are 2.28 times as large, a new player starts at 3.0 instead of 3.5, and the lowest rating is 0.0 instead of 2.0. Its predictions are the same as `v1`'s, except for rounding and at the ends of the scale. So the same number means different things under the two sets: never compare a `v1` rating with a `v2` rating.

`v1` is the first set fitted on match data. It declares a scale of 1.0 in place of the default 2.9, fits the side-out win calibration, and scales K by the fitted side-out scale (1.0 / 1.112). On held-out matches it showed no measurable gain over the defaults, so `Config()` is unchanged. The evaluation's simulations also found that `v1` moves ratings faster than the defaults, so losing on purpose and colluding accounts move ratings further under it. `v2` was not simulated, but it is `v1` in other units, so this applies to the pilot ratings too, as long as no rating reaches an end of the scale. See [PARAMETERS.md](https://github.com/openpickleball/engine/blob/main/PARAMETERS.md).

A **replay** works out every rating again from the start. It begins from each player's **seed**, their rating before any match.

Every result reports the expected share, the actual share, the difference, the weight, and each player's change, so any rating change can be explained from the match that caused it. A replay of the same ledger, seeds, config, and date always gives the same ratings, so any change can also be reproduced (see [Replay with provenance](#10-replay-with-provenance)). The engine can also predict a match before it is played, as an expected point share and a win probability. The API can give a signed-in player a prediction for a match they would play in ([ADR 0146](https://github.com/openpickleball/backend/blob/main/docs/adr/0146-match-prediction.md)), and show how a score would move their own pilot rating ([ADR 0160](https://github.com/openpickleball/backend/blob/main/docs/adr/0160-simulating-how-a-score-moves-a-rating.md)).

## 9. Live updates

**Implemented** in the engine and the backend.

When a match is confirmed between replays, the backend queues a live update, and the engine updates the ratings at once, if its rules accept the match ([ADR 0027](https://github.com/openpickleball/backend/blob/main/docs/adr/0027-live-rating-updates-and-engine-snapshot.md)). The next replay works the rating out again, so it can still change. The backend counts the live updates since the last replay, and the API's `provisional` field is `true` until a replay has taken them in. The field is for developers: do not show the word to players. OPEN's own rating card and rating change emails do not ([ADR 0167](https://github.com/openpickleball/backend/blob/main/docs/adr/0167-no-provisional-label-for-readers.md)). A match played before a player's latest one waits for a replay.

A live update adds one match, if it counts, to the current ratings, while a full replay works out every rating again from the seeds and all the counted matches, in date order. A replay usually runs when a counted match is voided, corrected, disputed, or put on hold, when a held match counts again, when a live update cannot add a match, or on the scheduled day.

<figure class="open-diagram" tabindex="0" aria-label="Live update and full replay diagram">
--8<-- "live-and-replay.svg"
</figure>

## 10. Replay with provenance

**Implemented** in the engine and the backend.

A config or parameter **fingerprint** is a short code worked out from the settings. Two replays with the same fingerprint used the same settings.

Authoritative ratings come from a deterministic replay: the engine rebuilds every rating from the seeds and the full ledger as of a date. The same ledger, seeds, config, and date always give the same result. Each replay returns its provenance: the as-of date, the config version and config fingerprint, the parameter set version and parameter fingerprint, and match counts. The backend stores that provenance with every replay, with the engine and spec versions, so any rating can be reproduced. No OPEN rating is published yet. When one is, the engine version, the parameter set version, and the parameter fingerprint will identify it. See the engine's guide to [parameter identity](https://github.com/openpickleball/engine/blob/main/docs/parameters.md#identity).

The backend asks for a replay when what counts changes, such as a void, a correction, or a dispute ([ADR 0028](https://github.com/openpickleball/backend/blob/main/docs/adr/0028-rating-replays-after-match-changes.md)). It also runs one on the engine's published schedule ([ADR 0060](https://github.com/openpickleball/backend/blob/main/docs/adr/0060-scheduled-replays-for-reliability-decay.md)). Each published version of the [rating spec](https://github.com/openpickleball/rating-spec) will name the engine version, the parameter set version, and the parameter fingerprint that implement it.

## 11. Serving ratings

**Implemented** in the backend, as pilot ratings.

Signed-in players read pilot ratings, rating history, stats, and rankings ([ADR 0031](https://github.com/openpickleball/backend/blob/main/docs/adr/0031-rating-lookup-and-history.md)). Approved partner applications read pilot ratings and their history for singles and doubles ([ADR 0086](https://github.com/openpickleball/backend/blob/main/docs/adr/0086-partner-rating-reads.md)). An application that a player has linked and allowed to read ratings can show that player's pilot ratings on a card, on the websites it registered ([ADR 0149](https://github.com/openpickleball/backend/blob/main/docs/adr/0149-rating-card-only-on-linked-apps.md)). Reading is free. Only singles and doubles are official rating formats. Mixed, men's, and women's doubles are category stats ([ADR 0103](https://github.com/openpickleball/backend/blob/main/docs/adr/0103-singles-and-doubles-are-the-only-official-ratings.md)). A player can also see their own results against what their pilot rating predicted ([ADR 0162](https://github.com/openpickleball/backend/blob/main/docs/adr/0162-store-what-the-engine-reports-for-each-match.md)).

OPEN never sends a rating below 2.0. Under `v2` the engine's own rating can go down to 0.0, and OPEN stores that real rating. It sends a **shown rating** instead: the same number from 2.5 up, and below 2.5 a compressed one that stays at 2.0 or above. So a gap below 2.5 looks smaller than it is, and "one point means about 11-4" holds only from 2.5 up. A change is the difference between the two shown ratings. Replays, predictions, and the order of rankings use the real rating ([ADR 0170](https://github.com/openpickleball/backend/blob/main/docs/adr/0170-shown-ratings-never-below-2.md)).

The engine is the reference implementation of the OPEN rating method, and its outputs are not OPEN ratings. No OPEN rating is live. Ratings go live only after the steps in the [roadmap](https://github.com/openpickleball/.github/blob/main/ROADMAP.md), including published validation results and a seated governing board.

## Starting ratings

**Implemented** in the engine and the backend.

Every player starts at 3.0 in singles and doubles, the default rating of parameter set `v2`, with a high RD, so their first matches move it most. The start is a convention, not a measured average. OPEN takes no rating from another system, typed by the player or verified ([backend#746](https://github.com/openpickleball/backend/issues/746)). The engine package can start a player from an external rating, but the backend never uses that.

## Reliability and established ratings

**Implemented** in the engine and the backend, which serves both with each pilot rating.

Reliability is a score from 0 to 100, earned only from OPEN matches. It combines the player's RD with the variety of their partners and opponents over the last year.

A rating is **established** when its reliability is at least 60 and the player has at least 3 counted verified matches: tournament, league, or recreational verified. Those come from an Event an Organizer runs, or from an application that two moderators approved to submit directly. Self-reported matches can raise reliability, but they never count toward that minimum. The engine reports whether a rating is established with every player summary, so a rating that is not established can be labeled as such. Both thresholds are labels: they change no rating. See [Established](https://github.com/openpickleball/engine/blob/main/docs/behavior.md#established).

Since version 1.1.0, the engine also keeps the reliability number itself below 60 until a player has the minimum verified matches ([engine#164](https://github.com/openpickleball/engine/issues/164)). The backend has this cap ([ADR 0161](https://github.com/openpickleball/backend/blob/main/docs/adr/0161-adopt-engine-1-1-0.md)). Before it, the backend ran 1.0.0, which does not have the cap: a player with only self-reported matches could show 60 or more, but was never established. The next replay corrects current ratings stored before the change. Rating history is never changed, so the history, a player's recaps, and their data export can still show the older number.

## Evaluation

**Implemented** in the engine: the tools. An initial evaluation is published. **Planned**: an evaluation on matches submitted through OPEN, and testing the engine on real matches in the pilot.

A test is **pre-registered** when its plan is published and locked before the results exist, so nobody can fit the plan to the results.

The engine predicts each match from ratings that have not seen it yet, then scores those predictions for error and calibration. It also fits the expectation scale and the win probability calibration, and says when the data do not pin a value down. See [evaluation and calibration](https://github.com/openpickleball/engine/blob/main/docs/model.md#evaluation-and-calibration). The [evaluation repository](https://github.com/openpickleball/evaluation) holds the methodology and results of an initial evaluation on one club's play. The [writeup](https://github.com/openpickleball/evaluation/blob/main/writeup.md) gives its method, results, and limitations. It was not pre-registered, so no result in it is confirmatory. A planned test on that club's later play was withdrawn before it was scored. The next evaluation will use matches submitted through OPEN, under a method published before any of them is scored. That [method](https://github.com/openpickleball/evaluation/blob/main/METHOD.md) is a draft. The initial evaluation compares the engine with standard rating algorithms run on the same matches. OPEN will also use matches from the pilot to test and improve the engine (see the [pilot notice](https://github.com/openpickleball/.github/blob/main/PILOT.md)). Publishing validation results is a step that the [roadmap](https://github.com/openpickleball/.github/blob/main/ROADMAP.md) requires before any rating goes live.

The repository also has newer studies. These two use made-up leagues, not real matches, so they prove nothing about real play:

- **[Self-reported matches](https://github.com/openpickleball/evaluation/blob/main/reports/self-reported-2026-12/self-reported.md)** asks whether the engine would predict better with another weight for a self-reported match, or another limit on repeated matches between the same teams.
- **[Reliability](https://github.com/openpickleball/evaluation/blob/main/reports/reliability-2026-12/reliability.md)** asks whether a higher [reliability](#reliability-and-established-ratings) means a more accurate rating, and whether another input would make it tell more.

## Closed groups

**Implemented** in the engine as a label. Its reliability cap is **off by default**.

Ratings are relative. A group that plays only itself has no matches that tie its scale to anyone else's, so its ratings can drift away from the wider network. RD and variety cannot see this: a closed group can reach low RD, full variety, and established ratings on its own. Matches between players from different groups are what place those groups on one scale.

So the engine reports network connectivity with every player summary: whether the player's group of regular partners and opponents connects to the wider network, through enough outside players on enough dates. When `connectivity_reliability_cap` is set, a player who is not connected has reliability held under the cap, so their rating is not established. The cap is off by default because group sizes can game the rule and it could cap players in a real but smaller community. A proposal to make the rule more robust was closed without the change ([engine#86](https://github.com/openpickleball/engine/issues/86)), so the cap stays off. See [Network connectivity](https://github.com/openpickleball/engine/blob/main/docs/behavior.md#network-connectivity).

## Guarding against gamed ratings

Each guard below is marked like the steps above. None of them costs a player anything or needs a paid verification. The guards are not complete: see [Known limitations](#known-limitations) below.

**Self-reported matches.** **Implemented** in the engine and the backend. A self-reported match moves a rating only when a player on each team confirms it (see [Confirmation](match-rules.md#confirmation)). It weighs 0.40 against a tournament match's 1.00. Under the defaults, `v1`, and `v2`, each earlier self-reported match between the same two teams in the last 90 days halves its weight, and a fifth one in that window is rejected. Since engine 1.1.0, all doubles formats share one count. It also covers matches up to 90 days after a match's date, so sending matches in another order does not avoid the limit.

**Losing on purpose to enter a lower division.** Partly **implemented**, partly **deferred**, in the backend.

- Implemented: signed-in players and approved applications can see a player's peak pilot ratings ([ADR 0079](https://github.com/openpickleball/backend/blob/main/docs/adr/0079-peak-ratings.md)). One is the highest from matches played in the last 12 months, and the other is a lifetime high. A match counts toward a peak only if it left the player with a reliability of 60 or more. Peaks come only from a replay, so a new match can take about a week to count. Once OPEN publishes ratings, an organizer can use the 12-month peak in its division rules, so lowering a rating before an event gains less. That is the organizer's choice, and OPEN itself never checks a division. See the backend's [guidance for organizers](https://github.com/openpickleball/backend/blob/main/docs/peak-ratings.md).
- Deferred: flag a player whose results in self-reported or recreational play are far better than in tournament or league play ([backend#175](https://github.com/openpickleball/backend/issues/175)).

The engine does not cap how far one match can move a rating, beyond the ends of its scale, 0.0 and 8.0 under `v2`. A proposed cap on the rating lost in one lopsided match was closed, because a cap discards evidence ([engine#163](https://github.com/openpickleball/engine/issues/163)). [evaluation#16](https://github.com/openpickleball/evaluation/issues/16) plans to test another engine setting for the same problem.

**Multiple and colluding accounts.** Partly **implemented**, partly **deferred**.

- Implemented: an established rating needs verified matches, from an Event an Organizer runs or from an application approved to submit directly. So accounts that only confirm each other's self-reported matches can never become established.
- Implemented: every replay reports the **net rating** of each rating format, which is all the rating its matches added, less all they removed. So rating created by repeated matches between the same accounts shows up.
- Implemented: flag unusual submissions from trusted submitters, such as an Organizer's first matches or a large batch ([ADR 0049](https://github.com/openpickleball/backend/blob/main/docs/adr/0049-flag-unusual-submissions.md)).
- Deferred: detect rings of accounts that confirm each other's matches, for example a set of players whose matches are almost all against each other, from data OPEN already holds ([backend#209](https://github.com/openpickleball/backend/issues/209)).
- Deferred: show anomaly flags to organizers in a feed ([backend#213](https://github.com/openpickleball/backend/issues/213)).

The deferred work waits until ratings are used for something worth gaming. A proposal to limit the rating that repeated matches between the same accounts can create, beyond the self-reported rule above, was closed without the change ([engine#82](https://github.com/openpickleball/engine/issues/82)).

Moderators see each Organizer's flag counts today. OPEN never applies an automatic penalty for them: an anomaly flag does not change a rating or stop a match counting. (A near duplicate flag is different: it holds a match, as [Duplicate detection](#4-duplicate-detection) says.)

## Known limitations

The guards above do not stop every way to game a rating. The engine README's [Known limitations](https://github.com/openpickleball/engine/blob/main/README.md#known-limitations) lists what the engine does not catch, found by simulating leagues of invented players. Reliability flags none of them.

- **Regular partners end up with the same rating.** Two players who always play together get the same updates, so the engine cannot tell who carries whom.
- **Losing on purpose is not detected.** A thrown match lowers the rating, and nothing in the rating's uncertainty or reliability shows it. Peak ratings limit what a player gains from it only where an organizer uses them, and they do not detect it.
- **Made-up league matches between colluding accounts count without limit.** What stands in the way is Organizer verification or, for an application that submits directly, approval by two moderators and a trial. During the application's trial, a player on each team must confirm each such match, or a moderator may release it. After the trial, only a few matches still wait for their players (see [Confirmation](match-rules.md#confirmation)). For self-reported matches, the repeat rule shrinks the gain but does not remove it.
- **A closed group can be labeled established.** The connectivity cap meant for this is off in `Config()`, `v1`, and `v2` (see [Closed groups](#closed-groups)).
