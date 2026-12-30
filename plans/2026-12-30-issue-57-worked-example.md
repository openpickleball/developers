# Plan: Add a worked example to the match-to-rating page, second PR (issue #57)

Risk tier: Medium. A documentation change with one small script, so it starts at Low. It is raised once: it makes public statements about how a rating moves, and a test can check the numbers but not whether the prose around them is true.

Status: approved by the maintainer on 2026-12-30, with the engine as a development-only dependency.

Domain skills: `humanizer`, invoke on the new prose only. Every other skill is not applicable: this is Markdown, one script, and one pytest file, with no Django, API, authentication, payment, email, React, or design work.

## Scope

The second and last pull request for #57, with `Closes #57`. #68 did the summary, the second page, the terms, and Known limitations. Its plan is `2026-12-29-issue-57-match-to-rating-readable.md`. The worked example waited for `v2`. Engine 1.2.0 has it, backend `main` loads it (ADR 0178), and since #80 this page describes it. openpickleball/backend#881 is still open, because the release is not deployed: production reported engine 1.1.0 and no stored rating on 2026-12-30.

## Acceptance criteria

1. `docs/match-to-rating.md` has a section "A worked example", between "In short" and "The steps". It follows one doubles match between four made-up players with made-up OPEN Codes, from the score to each player's change.
2. Every number in it comes from the engine, not from hand calculation. The page names the engine version, 1.2.0, and the parameter set, `v2`.
3. A test runs the engine and fails when the page's numbers, engine version, or parameter set differ from what the engine gives.
4. A reader can repeat the example with one command, and the page links the script.
5. The section says that the players and matches are made up, and that the numbers show how pilot ratings move and are not OPEN ratings.
6. An organizer can follow it: no equation, no code name except the OPEN Codes and `v2`, and no term that is not explained there.
7. "In short" links the example. Every old anchor and step label stays, and no existing sentence changes.
8. The full gate passes.

## The example

The engine takes no hand-set rating for a player who is not new, and OPEN starts every player at 3.0. So the three regular players earn their ratings in 16 made-up league matches first, 12 each. Three more made-up players fill the other places. They have no OPEN Code and are not on the page.

- One round is these eight matches, played one a week from 2026-09-05, then all eight again. Ben is B, Cleo is C, Dev is D, and x, y, and z are the others. League, side-out to 11, best of 1, overall doubles.

  | Match | Score |
  | --- | --- |
  | B x against C y | 7-11 |
  | B C against D x | 11-6 |
  | C D against B y | 11-3 |
  | C z against D x | 11-9 |
  | B D against y z | 11-5 |
  | C x against B D | 11-9 |
  | D y against B z | 11-9 |
  | C y against x z | 11-8 |

- The example match: Ana and Ben lose 9-11 to Cleo and Dev on 2026-12-26. Tournament, side-out to 11, best of 1. Ana is new.

Engine 1.2.0 from PyPI with `Config.published("v2")` gives:

| Player | OPEN Code | Before | Engine's change | After |
| --- | --- | --- | --- | --- |
| Ana | `P-7K3M-QX9H` | 3.000 | +0.12719 | 3.127 |
| Ben | `P-4TNW-2R8N` | 2.846 | +0.06017 | 2.906 |
| Cleo | `P-2ZC8-VJ5M` | 3.730 | -0.06016 | 3.670 |
| Dev | `P-9HDQ-6MA2` | 3.371 | -0.06006 | 3.311 |

Ana and Ben's expected share is 0.34661, about 7 of the 20 points. Their actual share is 0.45, 9 of 20. This match was chosen because it shows three things that "In short" says: a team can lose and go up, a team can win and go down, and a new player moves faster. Every rating is above 2.5, so the shown rating is the real one. At two decimals, each change equals the rating after minus the rating before, which is how the backend works a change out (ADR 0170).

## Files that change

### scripts/worked_example.py (new)

An SPDX line and a docstring that says what it is for. It holds the matches above as data and works the example out with the engine. A frozen dataclass per player holds the name, the OPEN Code, and the ratings before and after, and another holds the players, the two teams' ratings, the expected and actual shares, the engine version, and the parameter set. Read the values from the engine's public API only: `RatingEngine.record`, `player_summary`, or `replay_with_updates`. No equation is copied from the engine. Run as a program, it prints the same figures as the page.

### pyproject.toml and uv.lock

Add `openpickleball-engine==1.2.0` to the `dev` group, then `uv lock`. It is pure Python with no dependencies of its own. The site build does not use it. Its license is AGPL-3.0-or-later, and nothing of it is copied or published here.

### docs/match-to-rating.md

In "In short", at the end of the last paragraph, add: "The [worked example](#a-worked-example) follows one match from the score to each player's change."

Then, before "The steps":

> ## A worked example
>
> Ana, Ben, Cleo, and Dev are made up, and so are their matches. Ana is new and starts at 3.0. The others have each played 12 matches. In a tournament, Ana and Ben lose one game to Cleo and Dev, 9-11.
>
> 1. **OPEN rates each team.** A team's rating is the average of its two players' ratings. Ana and Ben's is 2.92, and Cleo and Dev's is 3.55.
> 2. **It works out what to expect.** From that gap, it expects Ana and Ben to win about 35% of the points. That is about 7 of the 20 points played.
> 3. **It compares that with the score.** Ana and Ben won 9 of the 20 points, which is 45%.
> 4. **The ratings move.** Ana and Ben did better than expected, so they go up, even though they lost. Cleo and Dev won by less than expected, so they go down.
> 5. **Each player moves by their own amount.** Ana's rating moves about twice as far as the others', because OPEN knows less about a new player.
>
> | Player | OPEN Code | Rating before | Change | Rating after |
> | --- | --- | --- | --- | --- |
> | Ana | `P-7K3M-QX9H` | 3.00 | +0.13 | 3.13 |
> | Ben | `P-4TNW-2R8N` | 2.85 | +0.06 | 2.91 |
> | Cleo | `P-2ZC8-VJ5M` | 3.73 | -0.06 | 3.67 |
> | Dev | `P-9HDQ-6MA2` | 3.37 | -0.06 | 3.31 |
>
> These numbers come from OPEN's rating engine, version 1.2.0, with the parameter set `v2`, the published group of settings that OPEN uses. [One script](https://github.com/openpickleball/developers/blob/main/scripts/worked_example.py) holds every match and works the example out again. The engine works with unrounded ratings, so a figure you work out from the table can differ in the last digit. The numbers show how pilot ratings move. They are not OPEN ratings. [How the engine moves a rating](#8-how-the-engine-moves-a-rating) explains the method.

### tests/test_worked_example.py (new)

- The page's table has exactly the four rows that the script gives, at two decimals.
- In each row, the change is the rating after minus the rating before, and it equals the engine's own change at two decimals.
- The section has the team ratings, the expected share as a percentage and as points, and the actual points and share, all formatted from the script's result.
- The section names the installed engine's version and the parameter set, and says the numbers are not OPEN ratings.
- The example shows what the prose says: the losing team goes up, the winning team goes down, and Ana's change is about twice Ben's.
- The four codes are on the made-up list in `test_public_pages.py`.
- "In short" links `#a-worked-example`, and that section comes second.

### CLAUDE.md

One bullet under "What this repository is" for `scripts/worked_example.py`: the match-to-rating page's example comes from it, a test compares them, and a new engine version may need both updated.

## Order of work

1. Add the dependency and lock it. 2. Write the tests, see them fail, and commit them. 3. Write the script. 4. Edit the page. 5. Edit `CLAUDE.md`. 6. Run the gate and the live drive.

## Risks

- **Prose that is wrong in general, though right here.** This is the riskiest part. Step 5 gives a player's uncertainty as the reason, which is the engine's RD. Check each sentence against the engine's `docs/model.md`.
- **Dependabot will offer each new engine version.** The test then fails, because the page names 1.2.0. That is wanted: update the page only when the backend uses that version.
- **Production still runs 1.1.0.** The page already describes `v2`, and production holds no ratings, so the example contradicts no number that a player can see.
- **The script's link answers 404 until this is merged.**

Not chosen:

- Numbers worked out once and pasted in, with no dependency. Nothing would notice when they go stale.
- The code on the page. It would stand between an organizer and the rest of the page.
- Players with ratings imported from another system. OPEN takes none.
- Four new players. Nothing would show why a new player moves faster.

## Proof

| Criterion | Proof |
| --- | --- |
| 1, 2, 3, 5 | `tests/test_worked_example.py`. For 3, change one number on the page and see the test fail |
| 4 | `uv run python scripts/worked_example.py` |
| 6 | A reviewer reads the section |
| 7 | `tests/test_match_pages.py`, and a diff of the page with only added text |
| 8 | `uv run pytest`, `uv run python scripts/check_docs.py`, `uv run zensical build --strict` |

Live drive: serve the site and open the section at desktop and 375 pixels wide, in light and dark. The table does not make the page scroll sideways, and both new links to sections land.

Measured on the default branch (8e00ca5): 526 tests pass and `check_docs.py` exits 0. `grep -rn "worked example" docs` finds nothing, so the new tests fail before the change. The example's figures above came from a one-off script run with `uv run --no-project --with openpickleball-engine==1.2.0`.
