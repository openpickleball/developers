---
description: What data OPEN collects, who can see it, and what happens to it when a player deletes their account.
---

# Privacy and data

**In short:** OPEN collects only the data its features need. It never asks for payment details, a street address, or a full birthdate. Signed-in players can see each other's display names, confirmed matches, and pilot ratings, and [What OPEN collects](#what-open-collects) says who can see each detail. A player can get a copy of their data, or delete their account, in the app. Deleting an account removes the personal details on the player's profile. Any matches stay, with the player's ratings and OPEN Code, under the name "Deleted player", because other players' ratings depend on the record.

The [Privacy Policy](https://openpb.org/privacy/) is what applies to players. This page explains the design behind it, for developers and partners. What it says about the policy matches version 31, which takes effect on January 30, 2027. It differs in two ways. Version 31 still describes a reset before the pilot, which was cancelled on December 28, 2026 ([backend#711](https://github.com/openpickleball/backend/issues/711#issuecomment-8168372685)). It also covers only a home club, and says that players aged 13 to 17 can show it. The version after it describes club members, club rankings, club match lists, and club pictures, and says that players that age cannot show their clubs.

It describes the backend's `main`, and the live service can be a release behind. Where something is on `main` and in no release yet, the page says so.

## What OPEN collects

OPEN collects a field only when a feature needs it ([ADR 0009](https://github.com/openpickleball/backend/blob/main/docs/adr/0009-personal-data.md)). In this table, "staff" means people whose role needs the data.

| Data | Why | Who can see it |
| --- | --- | --- |
| Email address | Signing in and account email | The player and staff |
| Password | Signing in | Nobody. Only a salted hash is stored. |
| First and last name | Identity checks, organizer verification, and building the display name | The player, and staff through an audited reveal |
| Display name | Telling players apart | Every signed-in player |
| Birth year and month | The age rule, age groups, and age divisions | The player, and staff through an audited reveal. Others, and an app the player allows, can see at most the age in years ([ADR 0132](https://github.com/openpickleball/backend/blob/main/docs/adr/0132-a-players-age-and-what-partners-see.md)). OPEN never shows them the year or month, but someone who checks the age often could work them out. |
| Gender division (men's or women's) | The doubles formats, and checking which events a player can enter | The player, staff through an audited reveal, signed-in players if the player's setting allows it, and an app the player allows ([ADR 0132](https://github.com/openpickleball/backend/blob/main/docs/adr/0132-a-players-age-and-what-partners-see.md)). |
| City and region (optional) | Telling apart players with the same name, and finding players nearby | The player, staff, moderators, and signed-in players if the player's setting allows it |
| Clubs the player joins, and a home club (optional) | Showing where a player plays | The player, and signed-in players if the player's setting allows it. See [Clubs](#clubs). |
| Matches | The ledger that ratings come from | Every signed-in player, once a match is confirmed. Before that, its players and the people who can settle it. |
| Pilot ratings and their history | Showing how the rating method works | Every signed-in player, for singles and doubles |
| Sign-in sessions, with IP address and browser | Letting a player see and end their sessions | The player |

Hiding a gender division does not always keep it secret. The players in a doubles match can sometimes work it out from their own rating history. Others sometimes can too, when one player in the match shows their division. This is easier because a match shows how it changed a player's rating ([ADR 0156](https://github.com/openpickleball/backend/blob/main/docs/adr/0156-rating-change-on-a-players-match-list.md)). All of this is also true for players aged 13 to 17.

OPEN never asks for a full birthdate. A player's profile, matches, and ratings are never shown to someone who is not signed in, with one exception: a rating card.

An app that a player has linked and allowed to read their ratings can show that player's card on the websites the app registered ([ADR 0149](https://github.com/openpickleball/backend/blob/main/docs/adr/0149-rating-card-only-on-linked-apps.md)). The app decides who sees the card, and they need no OPEN sign-in. The card shows the OPEN Code and the singles and doubles pilot ratings, never a name. Players aged 13 to 17 are included. The player has no setting for the card: removing the app stops it, though a page that is already open, or a copy the browser saved, may still show it for a while. The Privacy Policy describes it.

An organizer's name is public only if one of its adult admins turns that on ([ADR 0124](https://github.com/openpickleball/backend/blob/main/docs/adr/0124-public-organizer-listing.md)). The list is at [openpb.org/organizers](https://openpb.org/organizers).

An adult can add a profile picture ([ADR 0107](https://github.com/openpickleball/backend/blob/main/docs/adr/0107-profile-pictures-behind-a-setting.md)). The Privacy Policy says who can add a picture and who can see it.

The [personal data inventory](https://github.com/openpickleball/backend/blob/main/docs/privacy/personal-data-inventory.md) lists every field, with its purpose, who can see it, how long it is kept, and whether it is encrypted. A backend test fails when a model or a field is missing from it.

## What OPEN does not collect

- Payment data. Players never pay.
- A street address, postcode, or exact location.
- The day of birth.
- Gender identity. OPEN asks only for the division a player plays in.
- A phone number.

## Ages

Players must be 13 or older ([ADR 0017](https://github.com/openpickleball/backend/blob/main/docs/adr/0017-signup-age-screen.md)). Players aged 13 to 17 start with tighter privacy settings, and some stay locked until they turn 18. For example, they cannot appear in player search, show their city, or show their clubs. Their confirmed matches and their singles and doubles ratings are visible to signed-in players, like everyone else's ([ADR 0097](https://github.com/openpickleball/backend/blob/main/docs/adr/0097-match-and-rating-history-visible-to-signed-in-players.md)).

A profile shows a player's age in years once they turn 18, if their setting allows it. Nobody sees the age of a younger player there. The only age group is `50+` ([ADR 0132](https://github.com/openpickleball/backend/blob/main/docs/adr/0132-a-players-age-and-what-partners-see.md)).

## Clubs

A player can join clubs and name one of them as their home club. Joining is the player's own word: nobody approves it, and it gives no right over a match ([ADR 0173](https://github.com/openpickleball/backend/blob/main/docs/adr/0173-players-join-clubs.md)). A profile shows only the home club.

One setting, `club_visibility`, decides whether other signed-in players see a player's clubs. Players under 18 cannot show theirs. The setting covers the home club on the profile and what a club lists:

| What a club lists | Who or what is in it |
| --- | --- |
| Members, and how many there are | Members who show their clubs and appear in player search |
| A ranking of its members ([ADR 0175](https://github.com/openpickleball/backend/blob/main/docs/adr/0175-a-club-ranks-its-members.md)) | Those members who also appear in rankings and have an established rating |
| Matches ([ADR 0176](https://github.com/openpickleball/backend/blob/main/docs/adr/0176-a-club-lists-its-matches.md)) | Confirmed matches that name the club, and confirmed matches that name no club but belong to an event the club's page shows ([ADR 0177](https://github.com/openpickleball/backend/blob/main/docs/adr/0177-a-clubs-match-list-has-its-events-matches.md)). Only those where every player shows their clubs and is known to be 18 or older, and that are not on hold as a possible repeat |

Every signed-in player gets the same lists, the club's admins included. While a moderator has the club's page down, only its admins can open them. A player whose account is not active is in none of them. Nothing says that somebody was left out, but someone who compares the lists with profiles, or checks them often, can sometimes work out what a player changed. When a match is missing from a club's list, that often points to one player. The list does not say why. For example, the player may hide their clubs, be under 18, or have an inactive account. Or the match may be on hold, which says nothing about any player's settings or age.

The match list does not depend on membership. A player can be in it without having joined the club, and one player who hides their clubs takes the whole match off it. Hiding clubs does not hide where a player has played: every signed-in player can still see the match in the match history of each active player in it, with the club or the event it names.

A club's admins can give it a picture, which every signed-in player who can open the club can see ([ADR 0172](https://github.com/openpickleball/backend/blob/main/docs/adr/0172-a-club-has-a-picture.md)). It should be a logo or a photo of the place. OPEN cannot check that it shows no people, so it treats the picture as personal data.

A player can report a club or its picture. OPEN stores who reported it and one reason from a fixed list. The club's admins are never told about a report or who made it. [Security](security.md#clubs-are-not-verified) says what moderators can do.

## What partners see

No partner application sends results yet, and the Privacy Policy says that OPEN shares no player data with partners today. This is what the code on `main` returns to an approved application:

- a player's OPEN Code and profile link
- their singles and doubles pilot ratings, and the history of those ratings, with details such as reliability and matches played ([ADR 0086](https://github.com/openpickleball/backend/blob/main/docs/adr/0086-partner-rating-reads.md))
- their peak singles and doubles pilot ratings, if the application asks for them ([ADR 0079](https://github.com/openpickleball/backend/blob/main/docs/adr/0079-peak-ratings.md))
- the platform's own ID for that player, once it is linked
- the matches the application itself sent ([ADR 0085](https://github.com/openpickleball/backend/blob/main/docs/adr/0085-partner-match-submission-and-reads.md))

It never returns a name, email address, birth year or month, city, picture, or which clubs a player has joined. A club's member list, ranking, match list, and picture are not in the partner API either. If a player is not available, the answer is the same as for a code that does not exist.

An age and a gender division have one path. With Log in with OPEN, a player can let an app read both, to check which events the player can enter ([ADR 0132](https://github.com/openpickleball/backend/blob/main/docs/adr/0132-a-players-age-and-what-partners-see.md)). The app needs that player's own permission, and then reads both whatever the player's privacy settings say. An app that checks the age often could work out the birth month and year. This covers players aged 13 to 17 too, and the Privacy Policy describes it.

An app that a player has linked and allowed to read their ratings can also show their rating card on the websites it registered. [What OPEN collects](#what-open-collects) says what the card shows and how it stops.

!!! warning "Players aged 13 to 17"

    The partner API treats players aged 13 to 17 the same way as adults ([ADR 0123](https://github.com/openpickleball/backend/blob/main/docs/adr/0123-players-aged-13-to-17-in-partner-sharing.md)). This is released, and the Privacy Policy says so.

## How long data is kept

OPEN keeps personal data while the account exists, and does not delete accounts for being inactive. Some copies have a shorter life:

- Server logs and error reports are kept at most 30 days, and are built to hold no personal data.
- The email provider keeps a copy of each message for up to 30 days.
- A results file that an organizer uploads holds players' names and OPEN Codes. Nobody can open the raw file through OPEN. It is emptied when processing ends, or after about three days if processing never finishes.
- Deleted data ages out of backups within 30 days.

Audit events are kept for good. What OPEN writes in them never holds a player's name, email address, or age. A reason that a person typed, such as for voiding a match, stays as they typed it.

## Getting a copy

A player can ask for a copy of their data in the app, after a recent check that it is really them. OPEN emails a link that lasts 24 hours and works once. The file is JSON, and the [export format](https://github.com/openpickleball/backend/blob/main/docs/data-export.md) describes each part ([ADR 0051](https://github.com/openpickleball/backend/blob/main/docs/adr/0051-player-data-export.md)).

## Deleting an account

A player can delete their account in the app ([ADR 0048](https://github.com/openpickleball/backend/blob/main/docs/adr/0048-account-deletion.md)). Some data goes at once, and what happens to the profile depends on whether a match or rating needs it.

<figure class="open-diagram" tabindex="0" aria-label="Account deletion diagram">
--8<-- "account-deletion.svg"
</figure>

The main things that go at once are email addresses, the password hash, sessions, two-factor methods and passkeys, any waiting data export, organizer and club roles, club memberships, the reports the player made, such as of a club or a club's picture, links to partner apps, and the personal details on the player's profile. A club stays, and so does its picture, even when the player who added the picture leaves.

If no match or rating depends on the profile, it is deleted too. Otherwise these are the main things that stay, because other players' ratings depend on the ledger:

- the player, shown as "Deleted player" to everyone ([ADR 0139](https://github.com/openpickleball/backend/blob/main/docs/adr/0139-deleted-and-inactive-player-labels.md))
- their OPEN Code, matches, and ratings

Audit events stay in every case. An emptied account row stays only when something still points to it, such as an audit event or a match.
