# Privacy and data

The [Privacy Policy](https://openpb.org/privacy/) is what applies to players. This page explains the design behind it, for developers and partners.

It describes the backend's `main`, and the live service can be a release behind. Where something is on `main` and in no release yet, the page says so.

## What OPEN collects

OPEN collects a field only when a feature needs it ([ADR 0009](https://github.com/openpickleball/backend/blob/main/docs/adr/0009-personal-data.md)). In this table, "staff" means people whose role needs the data.

| Data | Why | Who can see it |
| --- | --- | --- |
| Email address | Signing in and account email | The player and staff |
| Password | Signing in | Nobody. Only a salted hash is stored. |
| First and last name | Identity checks, organizer verification, and building the display name | The player, and staff through an audited reveal |
| Display name | Telling players apart | Every signed-in player |
| Birth year and month | The age rule, age groups, and age divisions | The player, and staff through an audited reveal. Others see at most an age group, never the year or month. On `main`, in no release yet, others and an app the player allows can see at most the age in years ([ADR 0132](https://github.com/openpickleball/backend/blob/main/docs/adr/0132-a-players-age-and-what-partners-see.md)). |
| Gender division (men's or women's) | The doubles formats, and checking which events a player can enter | The player, staff through an audited reveal, and signed-in players if the player's setting allows it. On `main`, in no release yet, also an app the player allows ([ADR 0132](https://github.com/openpickleball/backend/blob/main/docs/adr/0132-a-players-age-and-what-partners-see.md)). |
| City and region (optional) | Telling apart players with the same name, and finding players nearby | The player, staff, moderators, and signed-in players if the player's setting allows it |
| Home club (optional) | Showing where a player plays | The player, and signed-in players if the player's setting allows it |
| Matches | The ledger that ratings come from | Every signed-in player, once a match is confirmed. Before that, its players and the people who can settle it. |
| Demonstration ratings and their history | Showing how the rating method works | Every signed-in player, for singles and doubles |
| Sign-in sessions, with IP address and browser | Letting a player see and end their sessions | The player |

OPEN never asks for a full birthdate. A player's profile, matches, and ratings are never shown to someone who is not signed in, with one exception that is on `main`, in no release yet. An adult can turn on a public rating card ([ADR 0140](https://github.com/openpickleball/backend/blob/main/docs/adr/0140-public-rating-card.md)). It shows anyone their OPEN Code and demonstration ratings, and never a name. It is off by default. The Privacy Policy in effect does not mention the card, and says that demonstration ratings show to signed-in players.

An organizer's name is public only if one of its adult admins turns that on ([ADR 0124](https://github.com/openpickleball/backend/blob/main/docs/adr/0124-public-organizer-listing.md)). The API for this is released. The Privacy Policy says that the listing on openpb.org is not built yet.

Profile pictures are behind a setting ([ADR 0107](https://github.com/openpickleball/backend/blob/main/docs/adr/0107-profile-pictures-behind-a-setting.md)). The production settings turn it on. The Privacy Policy says who can add a picture and who can see it.

The [personal data inventory](https://github.com/openpickleball/backend/blob/main/docs/privacy/personal-data-inventory.md) lists every field, with its purpose, who can see it, how long it is kept, and whether it is encrypted. A backend test fails when a model or a field is missing from it.

## What OPEN does not collect

- Payment data. Players never pay.
- A street address, postcode, or exact location.
- The day of birth.
- Gender identity. OPEN asks only for the division a player plays in.
- A phone number.

## Ages

Players must be 13 or older ([ADR 0017](https://github.com/openpickleball/backend/blob/main/docs/adr/0017-signup-age-screen.md)). Players aged 13 to 17 start with tighter privacy settings, and some stay locked until they turn 18. For example, they cannot appear in player search or show their city. Their confirmed matches and their singles and doubles ratings are visible to signed-in players, like everyone else's ([ADR 0097](https://github.com/openpickleball/backend/blob/main/docs/adr/0097-match-and-rating-history-visible-to-signed-in-players.md)).

On `main`, in no release yet, a profile shows a player's age in years once they turn 18, if their setting allows it. Nobody sees the age of a younger player there. The only age group is `50+` ([ADR 0132](https://github.com/openpickleball/backend/blob/main/docs/adr/0132-a-players-age-and-what-partners-see.md)).

## What partners see

No partner application sends results yet, and the Privacy Policy says that OPEN shares no player data with partners today. This is what the code on `main` returns to an approved application:

- a player's OPEN Code and profile link
- their singles and doubles demonstration ratings, and the history of those ratings, with details such as reliability and matches played ([ADR 0086](https://github.com/openpickleball/backend/blob/main/docs/adr/0086-partner-rating-reads.md))
- the platform's own ID for that player, once it is linked
- the matches the application itself sent ([ADR 0085](https://github.com/openpickleball/backend/blob/main/docs/adr/0085-partner-match-submission-and-reads.md))

It never returns a name, email address, birth year or month, city, or picture. If a player is not available, the answer is the same as for a code that does not exist.

An age and a gender division have one path. With Log in with OPEN, a player can let an app read both, to check which events the player can enter ([ADR 0132](https://github.com/openpickleball/backend/blob/main/docs/adr/0132-a-players-age-and-what-partners-see.md)). The app needs that player's own permission, and then reads both whatever the player's privacy settings say. This covers players aged 13 to 17 too. It is on `main`, in no release yet, and the Privacy Policy describes it.

The public rating card shows an adult's demonstration ratings to anyone, partners included, when that player has turned it on. It is also on `main`, in no release yet.

!!! warning "Players aged 13 to 17"

    The partner API treats players aged 13 to 17 the same way as adults ([ADR 0123](https://github.com/openpickleball/backend/blob/main/docs/adr/0123-players-aged-13-to-17-in-partner-sharing.md)). This is released, and the Privacy Policy in effect says so.

## How long data is kept

OPEN keeps personal data while the account exists, and does not delete accounts for being inactive. Some copies have a shorter life:

- Server logs and error reports are kept at most 30 days, and are built to hold no personal data.
- The email provider keeps a copy of each message for up to 30 days.
- A results file that an organizer uploads holds players' names and OPEN Codes. Nobody can open the raw file through OPEN. It is emptied when processing ends, or after about three days if processing never finishes.
- Deleted data ages out of backups within 30 days.

Audit events are kept for good. They never hold a player's name, email address, or age.

## Getting a copy

A player can ask for a copy of their data in the app, after a recent check that it is really them. OPEN emails a link that lasts 24 hours and works once. The file is JSON, and the [export format](https://github.com/openpickleball/backend/blob/main/docs/data-export.md) describes each part ([ADR 0051](https://github.com/openpickleball/backend/blob/main/docs/adr/0051-player-data-export.md)).

## Deleting an account

A player can delete their account in the app ([ADR 0048](https://github.com/openpickleball/backend/blob/main/docs/adr/0048-account-deletion.md)).

These go at once: email addresses, the password hash, sessions, two-factor methods and passkeys, any waiting data export, organizer and club roles, links to partner apps, and the personal details on the player's profile.

If no match or rating depends on the profile, it is deleted too. Otherwise these stay, because other players' ratings depend on the ledger:

- the player, shown on `main` as "Deleted player" to everyone ([ADR 0139](https://github.com/openpickleball/backend/blob/main/docs/adr/0139-deleted-and-inactive-player-labels.md)). The latest release still shows "Private player" to other players, as the Privacy Policy says.
- their OPEN Code, matches, and ratings
- audit events, and an emptied account row that they point to
