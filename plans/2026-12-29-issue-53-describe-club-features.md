# Plan: Describe club members, rankings, matches, pictures, and reports (issue #53)

Risk tier: Medium. No application code, so it starts at Low. It is raised once: it touches four pages, and no test can check whether the prose is true. A wrong privacy or security claim is cheap to fix but misleads players and partners.

Domain skills: none apply. This is Markdown only. The Django, django-ninja, allauth, Celery, FastAPI, React, React Native, Expo, Brevo, and frontend design skills do not apply.

Approved by the maintainer on 2026-12-29, with the Privacy page kept on policy version 31. After the approval, backend#905 merged (pull request #910, ADR 0177), so the match list below is described with it, as the approval asked.

## Acceptance criteria

1. Privacy says which clubs a player is in, and names the setting that shows or hides them. It says that players under 18 cannot show their clubs.
2. Privacy says that a club's match list holds only confirmed matches where every player shows their clubs and is known to be 18 or older.
3. Privacy, deletion: memberships, club reports, and club picture reports go too. The club and its picture stay.
4. Security says that OPEN does not verify clubs, and how a club is reported, renamed, taken down, and put back.
5. Architecture lists these features in what the API serves, and says that the partner API has none of them.
6. The glossary has Club Membership, Club Report, Club Picture, and Taken Down Club, in line with the backend's `CONTEXT.md`.
7. The features are written as released, as the maintainer decided. No request limit or other limit is published.
8. Everything is true of backend `main` (b1736512), which has backend#905: a club's match list also holds the matches of the events its page shows.
9. The Privacy page still tells the truth about the published policy, version 31, which covers only a home club and lets players aged 13 to 17 show it. The page names both differences from version 31: the reset and the clubs.
10. The gate passes. No emojis, no em dashes.

## Files that change

Change only what is named here. In every link below, `ADR/` stands for `https://github.com/openpickleball/backend/blob/main/docs/adr/`. Write the full address on the page.

### docs/privacy.md

- Opening paragraph: "One thing differs: version 31 still describes" becomes "It differs in two ways. Version 31 still describes". Add at the end: "It also covers only a home club, and says that players aged 13 to 17 can show it. The version after it describes club members, club rankings, club match lists, and club pictures, and says that players that age cannot show their clubs."
- Table under "What OPEN collects": the "Home club (optional)" row becomes:

  ```markdown
  | Clubs the player joins, and a home club (optional) | Showing where a player plays | The player, and signed-in players if the player's setting allows it. See [Clubs](#clubs). |
  ```
- "Ages": "For example, they cannot appear in player search or show their city." becomes "For example, they cannot appear in player search, show their city, or show their clubs."
- New section after "Ages" and before "What partners see":

  ```markdown
  ## Clubs

  A player can join clubs and name one of them as their home club. Joining is the player's own word: nobody approves it, and it gives no right over a match ([ADR 0173](ADR/0173-players-join-clubs.md)). A profile shows only the home club.

  One setting, `club_visibility`, decides whether other signed-in players see a player's clubs. Players under 18 cannot show theirs. The setting covers the home club on the profile and what a club lists:

  | What a club lists | Who or what is in it |
  | --- | --- |
  | Members, and how many there are | Members who show their clubs and appear in player search |
  | A ranking of its members ([ADR 0175](ADR/0175-a-club-ranks-its-members.md)) | Those members who also appear in rankings and have an established rating |
  | Matches ([ADR 0176](ADR/0176-a-club-lists-its-matches.md)) | Confirmed matches that name the club, and confirmed matches that name no club but belong to an event the club's page shows ([ADR 0177](ADR/0177-a-clubs-match-list-has-its-events-matches.md)). Only those where every player shows their clubs and is known to be 18 or older, and that are not on hold as a possible repeat |

  Every signed-in player gets the same lists, the club's admins included. While a moderator has the club's page down, only its admins can open them. A player whose account is not active is in none of them. Nothing says that somebody was left out, but someone who compares the lists with profiles, or checks them often, can sometimes work out what a player changed. When a match is missing from a club's list, that often points to one player. The list does not say why. For example, the player may hide their clubs, be under 18, or have an inactive account. Or the match may be on hold, which says nothing about any player's settings or age.

  The match list does not depend on membership. A player can be in it without having joined the club, and one player who hides their clubs takes the whole match off it. Hiding clubs does not hide where a player has played: every signed-in player can still see the match in the match history of each active player in it, with the club or the event it names.

  A club's admins can give it a picture, which every signed-in player who can open the club can see ([ADR 0172](ADR/0172-a-club-has-a-picture.md)). It should be a logo or a photo of the place. OPEN cannot check that it shows no people, so it treats the picture as personal data.

  A player can report a club or its picture. OPEN stores who reported it and one reason from a fixed list. The club's admins are never told about a report or who made it. [Security](security.md#clubs-are-not-verified) says what moderators can do.
  ```
- "What partners see": "It never returns a name, email address, birth year or month, city, or picture." becomes "It never returns a name, email address, birth year or month, city, picture, or which clubs a player has joined. A club's member list, ranking, match list, and picture are not in the partner API either."
- "Deleting an account", the paragraph on what goes at once: after "organizer and club roles," add "club memberships, the reports the player made, such as of a club or a club's picture,". Add a sentence at the end: "A club stays, and so does its picture, even when the player who added the picture leaves."

### docs/security.md

New section after "Staff access" and before "Encrypted fields":

```markdown
## Clubs are not verified

Anyone with a verified email address can create a club, with any name ([ADR 0055](ADR/0055-club-self-service.md)). OPEN does not verify clubs. A club cannot submit matches: it only decides which organizers and partner applications may name it.

A signed-in player can report a club, for example one that pretends to be another club ([ADR 0171](ADR/0171-players-report-clubs-and-moderators-act-on-them.md)). A report changes nothing by itself. A moderator who is not an admin of that club reviews it, and can do three things. The audit log records each one with its reason:

- **Rename the club.** Its admins cannot change the name after that.
- **Take its page down.** Other players then get the same answer as for a club that does not exist. Its permissions to organizers and applications stop counting, no new event or match can name it, and an event that already names it takes no new results. Recorded matches keep the club's name, and no rating changes.
- **Put the page back.** Nothing stored was removed, so its members, permissions, and picture count again.

The club's admins get an email about a rename or a take down. It does not say that anyone reported the club.

A club's picture is reported separately. A moderator can remove the picture, and can block the club from adding another ([ADR 0172](ADR/0172-a-club-has-a-picture.md)).
```

### docs/architecture.md

In "What the API on the backend's `main` serves", after the "Club tools" line, add:

```markdown
- A club's members ([ADR 0173](ADR/0173-players-join-clubs.md)), ranking ([ADR 0175](ADR/0175-a-club-ranks-its-members.md)), matches ([ADR 0176](ADR/0176-a-club-lists-its-matches.md), [ADR 0177](ADR/0177-a-clubs-match-list-has-its-events-matches.md)), and picture ([ADR 0172](ADR/0172-a-club-has-a-picture.md)), and reports of a club ([ADR 0171](ADR/0171-players-report-clubs-and-moderators-act-on-them.md)) or its picture. These are for signed-in players. The partner API has none of them.
```

### docs/glossary.md

After "Club":

```markdown
- **Club Membership**: a Player's own word that they belong to a Club. Nobody approves it, and it gives no right over a match.
- **Club Report**: a Player's report of a Club to OPEN's moderators, with one reason from a fixed list. It changes nothing by itself.
- **Club Picture**: a logo or a photo of the place that a Club's admins choose. It belongs to the Club, and no Partner gets it.
- **Taken Down Club**: a Club whose page a moderator took down, until a moderator puts it back. To everyone but its own admins it looks like a Club that does not exist. Recorded matches keep naming it.
```

"Club" gains a second sentence: "OPEN never verifies one."

## Order of work

1. Rebase on `main`, since #50, #55, and others edit the same pages.
2. Edit the four pages, one commit.
3. Run the gate, then open the built Privacy, Security, Architecture, and Glossary pages and follow the new links.

## Risks

- **A club claim that is wrong.** Each one is checked against the sources below.
- **Order of release.** The text is written as released, but v0.3.0 does not have the features. Merging to `main` deploys the site at once, so the pull request must not merge until deploy on push is off for the site or the backend release after v0.3.0 is live. The pull request says so.
- **The policy.** openpickleball/frontend#986 publishes version 32 with the release. This plan does not move the page to version 32, because that means checking every other claim on it against a policy that is not published.

## Not done here

- `decisions.md`: issue #51 adds the records.
- No list of the report reasons, no count of clubs a player may join, and no request limits.
- No new test. A test that the pages hold these sentences would only repeat them, and could not say whether they are true. The existing tests cover private data, links, and the pilot wording.

## Proof

Criteria 1 to 6 and 8, read in the backend at b1736512:

| Claim | Source |
| --- | --- |
| #884 to #888 and #905 are on `main` | Merged as #899, #898, #903, #904, #897, and #910. ADR 0174 removed the switches for members and pictures |
| Who is in the member list and ranking | `apps/players/memberships.py` (`visible_members`), ADR 0173, ADR 0175 |
| Which matches are listed | `apps/matches/club_matches.py` (`club_matches`), `apps/events/club_events.py`, ADR 0176, ADR 0177 |
| The lock before 18, partners get none of it | Personal data inventory: `home_club`, `ClubMembership`, `PlayerPrivacy`, the club picture rows |
| Reports, and what moderators do | `apps/clubs/club_moderation.py`, `apps/clubs/notices.py`, `apps/clubs/visibility.py`, ADR 0171, ADR 0172 |
| What deletion removes | `apps/accounts/deletion.py` |

Criterion 9: https://openpb.org/privacy/ served version 31 on 2026-12-29, and it names only a home club. It says that players aged 13 to 17 "can show their stats and home club". Version 32 is in the open frontend#986, and says that before they turn 18 they cannot show their clubs.

Criterion 10 is the gate: `uv run pytest`, `uv run python scripts/check_docs.py`, `uv run zensical build --strict`. All three passed on `main` (a6451ed) in the worktree before any change, with 254 tests.
