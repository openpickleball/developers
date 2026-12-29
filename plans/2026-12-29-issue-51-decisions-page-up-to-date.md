# Plan: Bring the Decisions page up to date with the backend's records (issue #51)

Risk tier: Low. One page of text, no code. The gate checks the form of each line, and a command compares the numbers with the backend.

Domain skills: none apply. There is no framework, API, data, or authentication code here, and the layout does not change.

## Acceptance criteria

1. The page lists each record in `docs/adr/` on backend `main` exactly once, and no other number. On 2026-12-29 (backend b1736512) that adds 12: 0164 and 0167 to 0177. The issue lists 11, because 0177 came later.
2. Each new line is one true sentence in the section it belongs to, and links to the record's real file.
3. The line of an older record names the new record when that record makes its sentence wrong or clearly incomplete.
4. The opening text gives December 29, 2026, says that only number 0122 is not in use, and explains that "Proposed" does not mean unbuilt. The special case in the line for 0079 goes.
5. The line for 0165 says which parts of the dashboard are built.
6. The line for 0170 says that the record still waits for the maintainer's approval and that nothing in it is built.
7. The tests, the check script, and the strict build pass.

## Files that change

- `docs/decisions.md`

## Order of work

Check each sentence below against its record and the backend's code on `main` before using it. Correct it where the record says otherwise. Keep the form that `ADR_ENTRY` in `tests/test_public_pages.py` requires, in number order inside each section.

### Opening text

Leave the first two paragraphs alone: issue #55 adds a summary above them. In the third, change the date to December 29, 2026 and the last sentence to "Number 0122 is not in use." Add a paragraph after it:

> Many records still have the status "Proposed" although the choice is made and the code is written, [ADR 0001](https://github.com/openpickleball/backend/blob/main/docs/adr/0001-django.md) included. So "Proposed" in a record does not mean that it is not built. Where nothing in a record is built yet, its line below says so.

### New lines

| Record | Section | Sentence |
| --- | --- | --- |
| 0164 | Ratings | Signed-in players can see how often the engine's predictions came true in OPEN's own matches, and how often the less likely team won, once there are enough matches. |
| 0167 | Ratings | The card of pilot ratings and the rating change email show the reliability level, and only the API and webhooks mark a rating that still waits for a replay, in the `provisional` field. |
| 0168 | Ratings | A player can see, for themselves only, whether their pilot rating is in the top quarter, in the top half, or around or below the middle of their age group or gender division, from charts that are already published. |
| 0170 | Ratings | This is a proposal that no player sees a rating below 2.0 while OPEN keeps the engine's real one, its record still waits for the maintainer's approval, and nothing in it is built yet. |
| 0171 | Organizers and clubs | Players can report a club, and a moderator can rename it, take its page down, or put the page back. |
| 0172 | Organizers and clubs | A club's admins can give it one picture, which signed-in players can see and report, and a moderator can remove. |
| 0173 | Organizers and clubs | Players can join clubs, and a club lists only the members who show their clubs and appear in player search. |
| 0175 | Organizers and clubs | A club ranks its members in singles and in doubles, and leaves out anyone who hides their clubs or has left rankings or player search. |
| 0176 | Organizers and clubs | A club lists the confirmed matches that name it, only when every player in them shows their clubs and is known to be 18 or older, and ADR 0177 adds matches from its events under the same rule. |
| 0177 | Organizers and clubs | A club's match list also has the matches that name no club but belong to an event the club's page shows, under the same rule for the players as ADR 0176. |
| 0169 | Operations | OPEN checks its own scheduled jobs and reports one that is late or keeps failing, and only the workers' heartbeat checks in with an outside monitor. |
| 0174 | Platform and API | The settings that held back seven finished features are gone, and what a feature must wait for, such as a policy, is now a step of the release. |

### Older lines

Change only these. The end of each sentence is given, or the whole of it.

- 0018: "Signed-in players can search for others by display name or by region and city, and a player can leave search, which also takes them off the member lists and rankings of clubs under ADRs 0173 and 0175."
- 0029: "Moderators work in the staff admin, since ADR 0034 they no longer settle single matches, and ADRs 0171 and 0172 let them act on clubs and their pictures."
- 0053: add "except in a club's match list under ADR 0176, which names the event only".
- 0054: "Players can create an organizer, invite members, ask for verification, and close an organizer that is not in use, without staff help."
- 0055: add "and ADRs 0171, 0172, and 0173 add reports, a picture, and members".
- 0066: "Staff have a read-only page that shows whether background work is running, and ADR 0165 adds charts and history to it."
- 0074: add "and ADR 0175 adds a ranking of each club's members".
- 0076: add "and ADR 0169 adds a check of each scheduled job".
- 0077: "Players can leave every ranking, club rankings under ADR 0175 included, or only the area rankings, and ADR 0103 retired the gender division rankings."
- 0079: drop "and the record is still marked as proposed though its code is built".
- 0097: add that a club's match list under ADR 0176 leaves some matches out.
- 0107: "Adults can add a profile picture, ADR 0172 gives clubs one too, and since ADR 0174 no on/off setting holds pictures back."
- 0145: add "ADR 0167 took a label out of it, and since ADR 0174 no server setting holds it back".
- 0146, 0149, 0160: add "and since ADR 0174 no server setting holds it back", worded to fit.
- 0147: add "and ADR 0177 uses the same rule for the club's match list".
- 0153: add that ADRs 0164 and 0168 add to these rules.
- 0165: "A staff dashboard measures services with totals only and nothing about a person, and its overview, its stored history, and its page on background tasks are built, while most other charts are planned."

## Risks

- A sentence that says more than its record. The review checks each one against the record.
- `tests/test_pilot_wording.py` allows `provisional` only in backticks.
- Issue #55 edits the top of the same page. This plan leaves its lines alone.
- Another record can land on backend `main` before the merge. Compare again just before the push.

## Not done here

- No line changes for 0009, 0021, 0030, 0048, 0051, 0057, 0089, 0109, 0112, 0140, 0141, or 0143. The new records amend them in details that their sentences do not mention, so the sentences stay true.
- No script that compares the numbers. Issue #52 adds it.

## Proof

There is no new test in this repository: issue #52 adds the check for criterion 1. Until then this command covers it, run from this checkout with the backend checkout beside the main one:

```bash
diff <(grep -oP '^- \[ADR \d{4}\]\(\S+/docs/adr/\K[^)]+' docs/decisions.md | sort) <(git -C <backend> ls-tree --name-only origin/main docs/adr/ | grep -oP 'adr/\K\d{4}-.*' | sort)
```

Measured on `main` (96c644b) against backend b1736512: it lists 0164 and 0167 to 0177 as missing, and nothing else. After the change it must print nothing.

Criteria 2 to 6 are checked by reading each line against its record. Criterion 7 is the gate: `uv run pytest`, `uv run python scripts/check_docs.py`, `uv run zensical build --strict`. The gate covers how the page renders, so there is no live drive.
