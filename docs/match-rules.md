---
description: The exact rules for sending, checking, confirming, and disputing a match, with the unusual cases.
---

# Exact match rules

This page holds the exact rules for sending, checking, confirming, and disputing a match, with the unusual cases. For the short version, read [How a match becomes a rating](match-to-rating.md) first. The [glossary](glossary.md) explains the terms.

**Implemented** in the backend: every rule on this page. The code is on `main`. It may not be released yet, so the live API can lag `main`.

These words have a set meaning here:

- **Trial**: a first period for a new Organizer, or for an application newly approved to send matches with no Event. The matches the Organizer's Events receive, or that the application sends with no Event, wait until a player on each team confirms them or a moderator releases them. An Organizer that is verified again, or an application that is approved again, starts a new trial.
- **Vouch**: to say that two matches that look alike are two real matches.
- **Fingerprint**: here, a short code worked out from a match's teams, date, and scores, used to find repeats.
- **Side-out**: scoring in which only the serving team can score. In rally scoring, either team can.
- **Replay**: working out every rating again from the start.

## How a match is sent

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

## Who may send a match

The submitter is checked before anything else, so a refused submitter learns nothing about other matches. A refusal is a 403. Who may submit depends on the match:

- **A match with an Event** needs authority for that Event. That is a member of its verified Organizer, with two-factor authentication, or an approved Partner Application that the Organizer owns or granted. If the match or its Event names a Club, that Club must also have granted the Organizer.
- **A match with no Event, from an application**, needs a separate approval by two moderators ([ADR 0128](https://github.com/openpickleball/backend/blob/main/docs/adr/0128-approved-apps-submit-matches-directly.md)). Such a match may name a Club, but only if that Club granted the application.
- **Any other match with no Event** is a self-submission. Only a player in the match may send it.

A role at a Club gives no right to submit. See [ADR 0012](https://github.com/openpickleball/backend/blob/main/docs/adr/0012-match-submission-permissions.md) and [ADR 0021](https://github.com/openpickleball/backend/blob/main/docs/adr/0021-organizers-are-the-trusted-submitters.md).

## Validation rules

One function, `validate_match()`, holds the match rules. In each game, the winner reaches the target and wins by 2 (past the target, by exactly 2), unless the match is set to win by 1 or has a score cap. Team size fits the format, and no player appears twice. A match is best of 1, 3, or 5, with games to 11, 15, or 21 and side-out or rally scoring, and its 1 to 5 games decide it. The date is not in the future or outside the Event's dates. The function reports every problem at once, as a 422 with one item per problem. A validation message never repeats the submitted value.

A match played more than 30 days before OPEN receives it is also refused, with the code `too_old`. A correction may keep the old date ([ADR 0133](https://github.com/openpickleball/backend/blob/main/docs/adr/0133-matches-older-than-30-days-are-refused.md)).

## Duplicates

Each match gets a fingerprint of its teams, date, and scores. An exact duplicate of a match that is not voided is usually refused with a 409. A near duplicate (same teams and date, other scores) is usually saved with a flag that holds both matches from counting. [Repeat matches on one day](#repeat-matches-on-one-day) says when a repeat is treated differently.

A partner's repeated external id is refused with a 409 too. An Event submission that repeats a player's pending match can confirm that match instead of being refused. An application's match never confirms a player's report (see [Confirmation](#confirmation)).

Moderators do not settle duplicates. See [ADR 0011](https://github.com/openpickleball/backend/blob/main/docs/adr/0011-duplicate-match-detection.md) and [ADR 0034](https://github.com/openpickleball/backend/blob/main/docs/adr/0034-lowest-level-resolution.md).

### How a hold ends

A hold can end in these ways:

- Both matches are vouched for. The Organizer vouches for an Event match. A player on each team vouches for a self-reported match, a match an application sent with no Event, or a match recorded during its Organizer's trial (see [Confirmation](#confirmation)). While an Organizer is in its trial, nobody can vouch for its other Event matches. An application that has finished its own trial also vouches for a match it sent with no Event, unless that match had to wait for its players.
- Either match is voided.
- The hold period ends, after 14 days by default, and the earlier match is confirmed. The newer match is then usually voided. If the earlier match is still pending or disputed, the hold continues.

### Repeat matches on one day

The rules above are the usual case. [ADR 0148](https://github.com/openpickleball/backend/blob/main/docs/adr/0148-repeat-matches-on-one-day.md) makes exceptions to them and adds to them:

- One sender can say that two matches of the same teams on one day are two, and then both can count. An application sends two external ids. An organizer lists both in its results file, with a match number for each when the scores are the same. A player names the earlier report, but cannot name a match from an organizer or application.
- A player's report that is not confirmed usually does not stop a match from an organizer or application. That match is recorded beside the report and counts. If the report is confirmed later with the same scores, only the recorded match counts. If it is confirmed with other scores, both are held.
- Between a player's report and such a match with other scores, the hold period starts when the report is confirmed. A report with other scores that nobody has confirmed is not voided at the end of the hold period. Like any pending match, it is voided if nobody confirms it in time.
- A hold can also end when one sender has sent both matches.

None of this ends a hold with a disputed match.

## Confirmation

A player confirms or disputes a match with `POST /api/v1/matches/{code}/confirm` and `/dispute`.

A match has four statuses: pending, confirmed, disputed, and voided. How it is confirmed depends on who sent it:

- **An Event match** is confirmed when it is created. The exception is a new Organizer's trial. Its matches then stay pending until a player on each team confirms them or a moderator releases them ([ADR 0064](https://github.com/openpickleball/backend/blob/main/docs/adr/0064-organizer-and-application-vetting.md)).
- **A match an application sent with no Event** stays pending during the application's own trial, until a player on each team confirms it or a moderator releases it. After the trial, the match is confirmed when it is recorded. The exception is one that repeats an earlier trial match or disputed match, which waits for its players too ([ADR 0128](https://github.com/openpickleball/backend/blob/main/docs/adr/0128-approved-apps-submit-matches-directly.md)).
- **A self-submission** stays pending until a player on each team confirms it. Sending it counts as the submitter's own confirmation. It is also confirmed when someone with authority over an Event, whose Organizer is not in its trial, submits the same match (same teams, date, and scores) as a single match, not in a CSV upload or a bulk request. No application can confirm one: its match is recorded as its own, beside the report. Of the matches that Organizers and applications send, only a single one that an Organizer's member adds confirms a report ([ADR 0148](https://github.com/openpickleball/backend/blob/main/docs/adr/0148-repeat-matches-on-one-day.md)). A report confirmed without a player on each team stays self-reported, and it moves no rating until a player on each team has confirmed it. A player can add that confirmation later, and OPEN then rates the match ([ADR 0024](https://github.com/openpickleball/backend/blob/main/docs/adr/0024-engine-match-type-confirmers-and-rating-format.md)).

## Disputes

A player may dispute a match once, and may withdraw the dispute. A disputed match stops counting until the dispute is settled:

- The players settle a self-reported match, by withdrawing the dispute or correcting the match.
- The Organizer settles an Event match, unless one of the trial limits below applies.
- A dispute ends only by withdrawal or expiry on a match recorded during its Organizer's trial, and on any Event match while its Organizer is in its trial.
- The same is true of a match an application sent with no Event, during the application's own trial. After the trial, the application can also end the dispute by voiding or correcting the match, but never by confirming it.
- A dispute nobody settles expires after 30 days by default, and the match is voided.

Moderators do not settle disputes ([ADR 0034](https://github.com/openpickleball/backend/blob/main/docs/adr/0034-lowest-level-resolution.md)). A daily task voids a match that is still pending after 30 days by default, and no setting turns this off. See [ADR 0013](https://github.com/openpickleball/backend/blob/main/docs/adr/0013-match-confirmation-and-changes.md) and [ADR 0015](https://github.com/openpickleball/backend/blob/main/docs/adr/0015-first-party-match-endpoints.md).

### Disputing a void

A player can also dispute a void made by a member of the Event's Organizer, for 30 days after it, unless the void settled an earlier dispute. The voided match stays voided, whatever the outcome. The Organizer either upholds the void or brings the result back as a new match. If nobody settles the dispute, the void stands ([ADR 0131](https://github.com/openpickleball/backend/blob/main/docs/adr/0131-players-dispute-an-organizers-void.md)).

## Backend signals and webhooks

A signal is a message that one part of the backend sends to another when something happens.

Some changes send a signal inside their transaction, for other parts of the backend to use. Confirming a match sends `match_confirmed`, even when a duplicate flag still holds it, so a receiver checks whether the match counts. Voiding, correcting, or disputing a counting match, or holding it with a new flag, sends `match_changed`, and so does a held match counting again because the match holding it was voided or both matches were vouched for. A correction of a counting match sends `match_changed` instead of `match_confirmed`. The ratings app listens to both: the first asks for a live update, and the second asks for a replay.

There are three more signals. `match_teams_confirmed` is sent when a player's confirmation completes both teams on a self-reported match that was already confirmed, and the ratings app then asks for a live update. `match_corrected` and `match_voided` are sent whether or not the match counted, and webhooks use them ([ADR 0135](https://github.com/openpickleball/backend/blob/main/docs/adr/0135-webhook-events-outbox.md)).

An approved application can register webhook endpoints, and OPEN sends them signed events about rating and match changes. The backend's [webhooks guide](https://github.com/openpickleball/backend/blob/main/docs/partners/webhooks.md) has the details.
