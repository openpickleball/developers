# Plan: Make the match-to-rating page readable, first PR (issue #57)

Risk tier: Medium. No application code, so it starts at Low. It is raised once: it restructures an existing public page across several files, and no test can check whether the prose is true or whether a rule was lost in the move. A mistake is cheap to fix but misleads players, organizers, and partners.

Domain skills: `humanizer`, invoke on the new prose only, never on moved text. Every other skill is not applicable: this is Markdown, one line of `mkdocs.yml`, and a pytest file, with no Django, API, authentication, payment, email, React, or design work.

Status: approved by the maintainer on 2026-12-29, as relayed by the session that coordinates this run.

## Scope

The first of two pull requests, with `Refs #57`. It adds the plain summary, splits the page, and explains the terms. The worked example is the second pull request, after openpickleball/backend#881. This one keeps describing `v1`, which backend `main` loads with engine 1.1.0. openpickleball/developers#54 covers `v2`.

## Acceptance criteria

1. `docs/match-to-rating.md` opens with a summary an organizer can follow. It has no code names, API paths, or statistical terms.
2. A second page, `docs/match-rules.md`, holds the exact rules: how a match is sent, who may send it, validation, duplicates and their exceptions, trial limits, confirmation and disputes, and backend signals. It is in `nav` directly after "How a match becomes a rating".
3. No rule is lost. Every sentence of the old page is on one of the two pages, word for word, except the edits this plan lists.
4. Every section of the old page keeps its heading and its anchor on `match-to-rating.md`, so links from this site and from elsewhere still land on the right topic. A test holds this.
5. Every step keeps its "Implemented", "Planned", or "Deferred" label. The new page has labels too.
6. Each of these is explained where it is first used, or before: trial, config, parameter set and `v1`, side-out, held-out, calibration, seed, replay, fingerprint, pre-registered, and net rating. Both pages link the glossary near the top.
7. Known limitations is linked from the summary and is a top-level section.
8. The pilot wording follows `CONTRIBUTING.md`: confirmed matches carry over and ratings can change, said together, with a link to the pilot notice and no dates.
9. The two paragraphs that openpickleball/developers#50 edits, at lines 133 (predictions and simulations) and 153 (rating card), stay on the same page and match `origin/main` byte for byte. openpickleball/developers#66 merged those edits during this work, so the text to match is the one on `main`, not the one at a6451ed.
10. No worked example, no `v2`, and no exact limit of an abuse defense that the site does not already publish. The number of matches or days that ends a trial stays out.
11. The full gate passes.

## Approach

Keep all 17 old headings below the page title on `match-to-rating.md`. Sections 1 to 6 become short, and each ends with a link to its exact rules. The rest of the page stays, with explanations added. This keeps old links working with no redirect, no script, and no hidden anchor.

Moved text is copied word for word, so that a script can prove nothing was lost.

Not chosen:

- Moving whole sections and leaving empty anchors behind. An old link would land on nothing useful.
- Moving the engine sections (7 to 11) to the second page. The issue lists only the match rules and backend signals, and #50, #54, and #61 edit those sections.
- Rewriting the exact rules in simpler words. That risks changing a rule. The summaries do that job.

## Files that change

Line numbers are from `docs/match-to-rating.md` at a6451ed.

### mkdocs.yml

After `How a match becomes a rating: match-to-rating.md`, add `- Exact match rules: match-rules.md`.

### docs/match-to-rating.md

**Top (lines 1 to 13).** After the title, add this section, then the existing lines 3 to 13 unchanged under a new heading, `## The steps`. Line 9 ("The short version") stays there.

```markdown
## In short

1. **Someone sends in a result.** A player, an organizer, or an app sends the teams, the date, and the score of each game.
2. **OPEN checks it.** The sender must be allowed to send it, the score must be possible, and OPEN must not already have the match.
3. **The match is confirmed.** A result from a verified organizer's event is usually confirmed at once. A new organizer's results first go through a trial, when the players confirm them. A result that a player sends needs a player on each team to confirm it.
4. **A wrong score can be disputed.** The match stops counting until the dispute is settled.
5. **The rating moves.** OPEN compares the share of the points each team won with the share it expected from the players' ratings. A team that does better than expected goes up, even if it loses. A team that does worse goes down, even if it wins. A new player's rating moves faster than a settled one, and a tournament match counts more than one that players report themselves.
6. **OPEN works every rating out again.** On a schedule, and when a counted match changes, it rebuilds all ratings from the full record of matches. So a rating can change when the player has not played.

These are pilot ratings, not official OPEN ratings. They can change, and confirmed matches recorded in the pilot carry over and count toward official ratings. The [pilot notice](https://github.com/openpickleball/.github/blob/main/PILOT.md) says more.

The method has limits, and you can challenge it: see [Known limitations](#known-limitations). The [exact match rules](match-rules.md) cover unusual matches, and the [glossary](glossary.md) explains the terms.
```

**1. Submission (15 to 35).** Keep the heading and line 17. Then:

> A player sends a match they played in. An organizer enters one match, or uploads a file of results for an event. An approved partner application sends one match, or many at once. Every path gets the same checks, and players are named by OPEN Code. See [How a match is sent](match-rules.md#how-a-match-is-sent).

**2. Permission check (37 to 47).** Keep the heading and line 39. Then:

> OPEN checks the sender before anything else. A match in an event needs authority for that event. An application needs a separate approval to send matches with no event. Any other match with no event can be sent only by a player in it. A role at a club gives no right to submit. See [Who may send a match](match-rules.md#who-may-send-a-match).

**3. Validation (49 to 55).** Keep the heading and line 51. Then:

> The score must be possible under the match's own format, the teams must fit it, and the date must make sense. A match played more than 30 days before OPEN receives it is refused, except that a correction may keep the old date. See [Validation rules](match-rules.md#validation-rules).

**4. Duplicate detection (57 to 80).** Keep the heading and line 59. Then:

> OPEN compares each new match with the ones it already has.
>
> - **An exact copy** has the same teams, date, and scores. It is usually refused.
> - **A near copy** has the same teams and date but other scores. It is usually saved and put on hold, and so is the match it resembles. Neither counts until the hold ends.
>
> Two teams can really play twice in one day. When one sender sent both matches, it can say so, and then both can count. Moderators do not settle duplicates. See [Duplicates](match-rules.md#duplicates) for how a hold ends, and for the exceptions.

**5. Confirmation and dispute (82 to 102).** Keep the heading. The label becomes `**Implemented** in the backend.` The two API paths on line 84 move. Then:

> A match has one of four statuses:
>
> - **Pending**: it waits for its players to confirm it. It does not count yet.
> - **Confirmed**: the score is agreed, or it came from a trusted sender. It can count.
> - **Disputed**: a player says the score is wrong. It does not count until the dispute is settled.
> - **Voided**: it was wrong or a repeat, or nobody confirmed it or settled its dispute in time. It does not count, but OPEN keeps it.
>
> A match from a verified organizer's event is confirmed when it is recorded, and so is a match from an application approved to send its own. A new organizer, and a newly approved application, first go through a **trial**: a first period when these matches wait until a player on each team confirms them, or a moderator releases them. A match that a player sends waits for a player on each team. The sender counts as one of them.
>
> The players settle a dispute on a match they reported. The organizer usually settles one on an event match. Moderators do not settle disputes. See [Confirmation](match-rules.md#confirmation) and [Disputes](match-rules.md#disputes) for the exceptions, the trial limits, and the time limits.

**6. The append-only ledger (104 to 112).** Keep the heading, line 106, and line 108 up to and including the ADR 0007 sentence. The rest of line 108, and lines 110 and 112, move. Add: "Backend developers can read about the [signals and webhooks](match-rules.md#backend-signals-and-webhooks) that follow a status change."

**7. Engine adapter (114 to 118).** Before line 118, add:

> The engine reads its settings from a **config**. In code, `Config()` is the engine's default settings. A **parameter set** is a published group of settings with a name, such as `v1`, and the engine loads one by that name.

Line 118 is unchanged.

**8. How the engine moves a rating (120 to 133).**

- After the label, before line 124, add: "Three terms help here. In **side-out** scoring, only the serving team can score. **Held-out** matches are kept back while the settings are chosen, so they test the settings on play that had no part in the choice. **Calibration** adjusts a setting to fit real results. For win chances, it means that of the matches where a team is given a 70% chance, it should win about 70%."
- Line 128: after "Each player moves by their own K", add ", which sets how far one match can move them, and". The sentence then reads "Each player moves by their own K, which sets how far one match can move them, and which grows with their RD, so a new or returning player moves faster than a settled one."
- Before line 133, add: "A **replay** works out every rating again from the start. It begins from each player's **seed**, their rating before any match."
- Lines 124 to 127, 129, 131, and 133 are unchanged.

**9. Live updates (135 to 139).** Unchanged.

**10. Replay with provenance (141 to 147).** Before line 145, add: "A config or parameter **fingerprint** is a short code worked out from the settings. Two replays with the same fingerprint used the same settings." Lines 145 and 147 are unchanged.

**11. Serving ratings, Starting ratings, Reliability (149 to 171).** Unchanged.

**Evaluation (173 to 177).** Before line 177, add: "A test is **pre-registered** when its plan is published and locked before the results exist, so nobody can fit the plan to the results." Line 177 is unchanged, which leaves room for openpickleball/developers#61.

**Closed groups (179 to 185).** Unchanged.

**Guarding against gamed ratings (187 to 210).** Line 203 becomes: "Implemented: every replay reports the **net rating** of each rating format, which is all the rating its matches added, less all they removed. So rating created by repeated matches between the same accounts shows up." In line 191, the link to Confirmation and dispute goes to `match-rules.md#confirmation`, with the link text "Confirmation". In line 210, the link to Duplicate detection stays.

**Known limitations (212 to 219).** `###` becomes `##`, which keeps the anchor. In line 218, the link goes to `match-rules.md#confirmation`, with the link text "Confirmation". The rest is unchanged.

### docs/match-rules.md (new)

Title: `# Exact match rules`. Opening:

```markdown
This page holds the exact rules for sending, checking, confirming, and disputing a match, with the unusual cases. For the short version, read [How a match becomes a rating](match-to-rating.md) first. The [glossary](glossary.md) explains the terms.

**Implemented** in the backend: every rule on this page. The code is on `main`. It may not be released yet, so the live API can lag `main`.

These words have a set meaning here:

- **Trial**: a first period for a new Organizer, or for an application newly approved to send matches with no Event. The matches the Organizer's Events receive, or that the application sends with no Event, wait until a player on each team confirms them or a moderator releases them. An Organizer that is verified again, or an application that is approved again, starts a new trial.
- **Vouch**: to say that two matches that look alike are two real matches.
- **Fingerprint**: here, a short code worked out from a match's teams, date, and scores, used to find repeats.
- **Side-out**: scoring in which only the serving team can score. In rally scoring, either team can.
- **Replay**: working out every rating again from the start.
```

Then the moved text, word for word, under these headings:

| New section | Old lines |
| --- | --- |
| `## How a match is sent` | 19 to 35 |
| `## Who may send a match` | 41 to 47 |
| `## Validation rules` | 53 and 55 |
| `## Duplicates` | 61 and 63, then 80 |
| `### How a hold ends` | 65 to 69 |
| `### Repeat matches on one day` | 71 to 78 |
| `## Confirmation` | The two player operations from line 84, then 86 to 90 |
| `## Disputes` | 92 to 98, and 102 |
| `### Disputing a void` | 100 |
| `## Backend signals and webhooks` | Line 108 from "Some changes send a signal", then 110 and 112 |

Edits to the moved text, and no others:

- Line 61, last sentence: "The rules from ADR 0148 below" becomes "[Repeat matches on one day](#repeat-matches-on-one-day)", with the verb to match.
- Links to `#5-confirmation-and-dispute` (lines 63 and 67) become `#confirmation`, with the link text "Confirmation".
- Line 84 becomes: "A player confirms or disputes a match with `POST /api/v1/matches/{code}/confirm` and `/dispute`."
- Line 95: "one of the trial limits below" still points at the two bullets after it, so it stays.
- Before the signals: "A signal is a message that one part of the backend sends to another when something happens."

### docs/glossary.md

Under "Matches and results", add **Trial**, in the words above. Under "Ratings", add **Parameter Set** and **Net Rating**. Keep them to one line each. Check each against the backend's `CONTEXT.md` and the engine's `docs/`.

### docs/index.md

In "Pages", after the match-to-rating entry, add: "- [Exact match rules](match-rules.md): who may send a match, how it is checked and confirmed, and the unusual cases."

### tests/test_match_pages.py (new)

- Each of the 17 old anchors is a heading `id` on the rendered `match-to-rating.md`. Render it with `Renderer` from `scripts/check_docs.py`. So the tests can import it, `pyproject.toml` puts `scripts` on pytest's `pythonpath`.
- Each of the 11 numbered sections has a bold "Implemented", "Planned", or "Deferred" label, and `match-rules.md` has one before its first section.
- "In short" is the first section. It links `#known-limitations`, `match-rules.md`, `glossary.md`, and the pilot notice, and has no inline code.

## Order of work

1. Write the tests, see them fail for the right reason, and commit them.
2. Create `match-rules.md` from the moved text, and add it to `nav`.
3. Shorten sections 1 to 6, then add the summary and the explanations.
4. Update the glossary and Home.
5. Run the sentence check below, then the gate.

## Risks

- **A lost or changed rule.** This is the riskiest part, and it is why the text moves word for word. The sentence check and a reviewer's section-by-section comparison cover it.
- **A summary that is wrong for an unusual match.** Each uses "usually" where there are exceptions, and links the exact rules. Check each against backend `main`: ADR 0011, 0012, 0013, 0034, 0064, 0128, 0133, and 0148.
- **Two places to update.** A rule change can now need both pages. The summaries hold few numbers for this reason: only the 30-day limit appears on both.
- **Conflicts with work in progress.** #50 edited lines 133 and 153. Its pull request, #66, merged during this work, and the rebase kept `main`'s version of both. #54 edits lines 118, 129, 131, 161, 191, 198, and 219, and #61 edits line 177. All stay on `match-to-rating.md`, and only line 191's link changes. #55 edits Home, where this adds one line.
- **An older link to a section now lands on the summary.** The link to the exact rules is in that section.

## Proof

| Criterion | Proof |
| --- | --- |
| 1, 4, 5, 7 | `tests/test_match_pages.py`, and a reviewer reads the summary |
| 2 | `scripts/check_docs.py` and the strict build |
| 3 | A one-off script, not committed: split the old page into sentences, and list every one that is on neither new page. The list must hold only the edits above |
| 6 | A reviewer finds the first use of each term |
| 8, 10 | `tests/test_pilot_wording.py`, `tests/test_public_pages.py`, and review |
| 9 | `grep -Fxc` finds each of the two paragraphs, as they are on `origin/main`, once in the new page |
| 11 | `uv run pytest`, `uv run python scripts/check_docs.py`, `uv run zensical build --strict` |

Live drive: serve the built site. Open both pages at 320 and 1280 pixels wide, in light and dark. Follow every old anchor on `/match-to-rating/`, and the link from Network health to `#10-replay-with-provenance`. Nothing on the page scrolls sideways except the diagram, code, and tables, and nothing loads from another host.

Measured on the default branch (a6451ed):

- `uv run pytest`: 254 passed. `scripts/check_docs.py`: exit 0. Strict build: no issues.
- `grep -oE '<h[1-3] id="[^"]+"' site/match-to-rating/index.html`: the title and 17 sections: `1-submission`, `2-permission-check`, `3-validation`, `4-duplicate-detection`, `5-confirmation-and-dispute`, `6-the-append-only-ledger-and-corrections`, `7-engine-adapter`, `8-how-the-engine-moves-a-rating`, `9-live-updates`, `10-replay-with-provenance`, `11-serving-ratings`, `starting-ratings`, `reliability-and-established-ratings`, `evaluation`, `closed-groups`, `guarding-against-gamed-ratings`, and `known-limitations`.
- A search of fresh clones of the partner-docs, clients, evaluation, status, rating-spec, engine, backend, frontend, and .github repositories for `match-to-rating` found no link to this page. On this site, only `docs/network-health.md` links one of its sections.
