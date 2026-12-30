---
description: What OPEN's terms mean, one line each, for players, matches, ratings, and records.
---

# Glossary

One line per term. The source of truth is the backend's [`CONTEXT.md`](https://github.com/openpickleball/backend/blob/main/CONTEXT.md), which has the full definitions and the matching engine and backend names. Where they differ, `CONTEXT.md` is right.

## People and accounts

- **Player**: a person who plays matches and has ratings. Every Player belongs to the one Account that created it.
- **Account**: a registered OPEN login, keyed on email. It has at most one Player.
- **Display Name**: the name a Player shows to others.
- **First and Last Name**: the two names a Player gives at signup, private, used for identity checks and Organizer verification. OPEN keeps no separate legal name.
- **Age Group**: `50+`, for a Player aged 50 or older. It is the only age group. OPEN stores the birth year and month, never the day.
- **Privacy Setting**: a Player's choice of who sees one of their other profile details.
- **Gender Division**: men's or women's, chosen at signup, used for divisions and gender-specific Rating Formats.
- **Organizer**: a person or body that runs events and submits results. A verified Organizer's submissions count as confirmed once its trial has ended.
- **Organizer Member**: an Account that acts for an Organizer, as admin or match manager.
- **Club**: a place or group where players play. OPEN never verifies one.
- **Club Membership**: a Player's own word that they belong to a Club. Nobody approves it, and it gives no right over a match.
- **Club Report**: a Player's report of a Club to OPEN's moderators, with one reason from a fixed list. It changes nothing by itself.
- **Club Picture**: a logo or a photo of the place that a Club's admins choose. It belongs to the Club, and no Partner gets it.
- **Taken Down Club**: a Club whose page a moderator took down, until a moderator puts it back. To everyone but its own admins it looks like a Club that does not exist. Recorded matches keep naming it.
- **Club Role**: an Account's role at a Club. The only one is admin, and it gives no right to submit matches.
- **Event**: a tournament, league, or verified rec play that an Organizer runs.
- **Partner**: an app, league platform, club, or tournament that integrates with OPEN through the APIs, for free.
- **Partner Application**: the OAuth client a Partner registers. It starts unapproved.
- **Organizer Application Grant**: an Organizer's permission for one Partner Application to submit matches for its Events.
- **Club Organizer Grant**: a Club's consent for one Organizer to name it on Events and matches.
- **Club Application Grant**: a Club's consent for one Partner Application to name it on matches the application sends with no Event.
- **Webhook Endpoint**: a web address that a Partner Application registers to hear from OPEN about rating and match changes.
- **External ID**: a Player's identifier in another system, used only for identity matching.
- **OPEN Code**: the public identifier for a Player, Club, Event, Organizer, Match, Results File, or Webhook Endpoint, such as `P-7K3M-QX9H` (made up). It never changes.

## Matches and results

- **Match**: one completed contest between two teams, with one or more game scores.
- **Game**: one scored unit inside a Match, such as 11-8. A Match has 1 to 5 Games.
- **Game Format**: how each game is scored: side-out or rally, points to win (11, 15, or 21), the margin to win by (1 or 2), and an optional score cap.
- **Match Type**: where the result came from: tournament, league, verified rec play, or self-reported.
- **Confirmation**: agreement that a reported score is correct. Only a confirmed Match can count.
- **Trial**: a first period for a new Organizer, or for an application newly approved to send matches with no Event. The matches the Organizer's Events receive, or that the application sends with no Event, wait until a player on each team confirms them or a moderator releases them. An Organizer that is verified again, or an application that is approved again, starts a new trial.
- **Dispute**: a participant's statement that a score is wrong. The Match stops counting until the players or the Event's Organizer settle it. A Partner Application that has finished its trial can also end a dispute on a Match it sent with no Event. If nobody settles it in time, the Match is voided.
- **Void Dispute**: a participant's statement that a member of the Event's Organizer was wrong to void their Match. The Match stays voided, and only a new Match can bring the result back.
- **Correction**: the new Match that replaces a wrong one. The wrong one is voided, never edited.
- **Submission**: a request to add a Match. It becomes part of the Ledger only after permission, validation, duplicate checks, and Confirmation.
- **Flagged Match**: a Match marked as a possible duplicate, which holds it from counting, or as an unusual submission, which does not.
- **Ledger**: the append-only, ordered record of every counted Match, and the source of truth for ratings.

## Ratings

- **Rating**: a number for one Player in one Rating Format. OPEN shows it on a scale from 2.0 to 8.0, and a new Player starts at 3.0.
- **Shown Rating**: the number OPEN sends for a Rating, never below 2.0. From 2.5 up it is the Rating itself. Below 2.5 it is compressed, and players keep their order.
- **Pilot Rating**: a Rating that OPEN shows before any official OPEN rating is live. It is unofficial, it can change, and it does not carry over: official ratings will be calculated again from the whole Ledger. The backend's records and API and the Privacy Policy call it a demonstration rating (API field `demonstration`).
- **Pilot**: the small first run in which a few real leagues and partner platforms will send in real match results. It has not opened yet, though OPEN already shows Pilot Ratings. Confirmed Matches recorded in the pilot carry over and count toward official ratings. Pilot Ratings are unofficial and can change. See the [pilot notice](https://github.com/openpickleball/.github/blob/main/PILOT.md).
- **Rating Format**: singles, doubles, mixed doubles, men's doubles, or women's doubles. Singles and doubles are the official rating formats. The other three are category stats.
- **RD (rating deviation)**: how uncertain a Rating is. It grows with inactivity and shrinks with play.
- **Reliability**: a 0 to 100% score shown with every Rating, earned through OPEN matches.
- **Established**: a Rating with Reliability of at least 60 and at least 3 counted verified matches. A label only.
- **Network Connectivity**: whether a Player's group of partners and opponents connects to the wider network of players, so their Rating sits on the shared scale.
- **Rating Card**: a small page that OPEN hosts and a Partner's website can frame, with one Player's pilot ratings. It shows them only while that Player has linked the Partner Application and lets it read ratings, and only on that application's Card Origins. The visitor needs no OPEN sign-in.
- **Card Origin**: a website that a Partner Application lists as a place where its Rating Cards may show.
- **Peak Rating**: a Player's highest pilot rating in one Rating Format right after a counted Match that left them with a reliability of 60 or more, from the last 12 months or from all time. Only a Replay sets it.
- **Seed**: a Player's starting Rating before any OPEN matches. It is 3.0 in singles and doubles, the default of the Parameter Set OPEN uses: OPEN takes no rating from another system.
- **Replay**: rebuilding all Ratings from Seeds and the full Ledger as of a date. It gives the authoritative Ratings.
- **Replay Info**: the provenance stored with every Replay: as-of date, config version and config fingerprint, parameter set version and parameter fingerprint, and match counts.
- **Parameter Set**: a published group of engine settings with a name, such as `v2`, the one OPEN uses. Its values never change under that name. Ratings from sets in different units, such as `v1` and `v2`, are not comparable.
- **Net Rating**: all the rating that a Replay's matches added in one Rating Format, less all they removed. Every Replay reports it.
- **Live Update**: a rating change applied when a Match arrives, between Replays. The next Replay can change it. The API's `provisional` field is true on a Rating until a Replay has taken in its latest changes.
- **Clamped**: a player whose change was cut short by the rating floor or ceiling.

## Records and governance

- **Audit Event**: one recorded sensitive action, append-only. Audit Events never feed ratings.
- **Rating Spec**: the published, versioned definition of how OPEN ratings are calculated. Only the governing board changes it.
- **Conformance**: meeting the board's published requirements for showing an OPEN rating.
