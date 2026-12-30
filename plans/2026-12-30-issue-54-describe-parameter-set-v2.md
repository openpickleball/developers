# Plan: Describe parameter set v2, where players start at 3.0 (issue #54)

Risk tier: Medium. Documentation only, so it starts at Low. It is raised once: it changes public statements about ratings on six pages, and no test can check whether the prose is true.

Status: approved by the maintainer on 2026-12-30. The pull request is merged after the backend release that loads `v2` and its recompute.

Domain skills: `humanizer`, invoke on the new prose only. Every other skill is not applicable: this is Markdown and one pytest file, with no Django, API, authentication, payment, email, React, or design work.

## Sources, read on `main` on 2026-12-30

- Backend: `config/settings.py` (`OPEN_ENGINE_PARAMETER_SET = "v2"`), `pyproject.toml` (engine 1.2.0), `docs/engine.md`, `CONTEXT.md` (Rating, Shown Rating), ADR 0170, ADR 0178.
- Engine: `PARAMETERS.md`, `docs/model.md` ("What a rating means", "The shown rating"), `README.md` ("Known limitations"), and the two files in `src/open_engine/params/`. Match type weights, the repeat rule, and the connectivity cap are the same in `v1` and `v2`.
- Production still runs engine 1.1.0 and has never stored a rating (`/api/v1/status/ratings` on 2026-12-30). openpickleball/backend#881 stays open until the release is deployed and the recompute has run. The page's "Implemented" label already says that code on `main` may not be released yet.

## Acceptance criteria

1. The site says the backend pins engine 1.2.0 and loads `v2`. No page says that it loads `v1` or runs 1.1.0.
2. The site says a new player starts at 3.0 in singles and doubles.
3. The site says a one-point gap between teams means a side-out game of about 11-4, and that this holds for shown ratings only from 2.5 up.
4. The site says the engine's own range under `v2` is 0.0 to 8.0, and that OPEN never sends a `v2` rating below 2.0 (the shown rating).
5. The site says `v2` is a change of units and not more accurate, and that `v1` and `v2` ratings are not comparable.
6. What the site says about `v1` as the fitted set stays: its data, its lack of a measurable gain, and its faster moves, with the engine's own limit on applying that to `v2`.
7. The Decisions page lists ADR 0178, no longer says that nothing in ADR 0170 is built, and `check_decisions.py` passes against the backend's `main`.
8. No old anchor changes, no worked example is added (issue #57), and the full gate passes.

## Files that change

### docs/match-to-rating.md

- Section 7, line 115: "with a name, such as `v2`".
- Section 7, line 117, the second sentence: "It pins 1.2.0 and loads the engine's published parameter set `v2`, so the pilot ratings come from `v2`, not from the `Config()` defaults ([ADR 0178](https://github.com/openpickleball/backend/blob/main/docs/adr/0178-load-parameter-set-v2.md))."
- Section 8, Weight, line 130: "The `v2` parameter set below uses the same weights."
- Section 8, line 132, replace the paragraph with these two:

  > The engine also ships published parameter sets, which a caller loads on purpose, for example with `Config.published("v2")`. The backend uses `v2`. Under it, a one-point gap between two teams means that the stronger team should win about 73% of the points, a side-out game of about 11-4. `v2` is `v1` in other units, not a more accurate set: its scale and K are 2.28 times as large, a new player starts at 3.0 instead of 3.5, and the lowest rating is 0.0 instead of 2.0. Its predictions are the same as `v1`'s, except for rounding and at the ends of the scale. So the same number means different things under the two sets: never compare a `v1` rating with a `v2` rating.
  >
  > `v1` is the first set fitted on match data. It declares a scale of 1.0 in place of the default 2.9, fits the side-out win calibration, and scales K by the fitted side-out scale (1.0 / 1.112). On held-out matches it showed no measurable gain over the defaults, so `Config()` is unchanged. The evaluation's simulations also found that `v1` moves ratings faster than the defaults, so losing on purpose and colluding accounts move ratings further under it. `v2` was not simulated, but it is `v1` in other units, so this applies to the pilot ratings too, as long as no rating reaches an end of the scale. See [PARAMETERS.md](https://github.com/openpickleball/engine/blob/main/PARAMETERS.md).

- Section 11, a new paragraph after the first one:

  > OPEN never sends a rating below 2.0. Under `v2` the engine's own rating can go down to 0.0, and OPEN stores that real rating. It sends a **shown rating** instead: the same number from 2.5 up, and below 2.5 a compressed one that stays at 2.0 or above. So a gap below 2.5 looks smaller than it is, and "one point means about 11-4" holds only from 2.5 up. A change is the difference between the two shown ratings. Replays, predictions, and the order of rankings use the real rating ([ADR 0170](https://github.com/openpickleball/backend/blob/main/docs/adr/0170-shown-ratings-never-below-2.md)).

- Starting ratings, line 172: "Every player starts at 3.0 in singles and doubles, the default rating of parameter set `v2`, with a high RD, so their first matches move it most. The start is a convention, not a measured average." The rest stays.
- Reliability, line 182: "Since version 1.1.0, the engine also keeps ..." and "The backend has this cap ([ADR 0161])", with 1.0.0 still named as the version before it. The rest stays.
- Guards, line 209: "Under the defaults, `v1`, and `v2`, each earlier ..." and "Since engine 1.1.0, all doubles formats share one count."
- Guards, line 216: "beyond the ends of its scale, 0.0 and 8.0 under `v2`."
- Known limitations, line 237: "is off in `Config()`, `v1`, and `v2`".

### Other pages

- `docs/index.md:61`: load `v2` with `Config.published("v2")`. "`v2` is `v1`, the first set fitted on match data, in other units. Neither is shown to predict better than the `Config()` defaults, which remain placeholders."
- `docs/architecture.md:64`: loads `v2` ([ADR 0178]) and pins 1.2.0, the first version with `v2`. Drop the ADR 0161 link here, which is about 1.1.0.
- `docs/glossary.md`:
  - Rating: "a number for one Player in one Rating Format. OPEN shows it on a scale from 2.0 to 8.0, and a new Player starts at 3.0."
  - New entry after it, Shown Rating: "the number OPEN sends for a Rating, never below 2.0. From 2.5 up it is the Rating itself. Below 2.5 it is compressed, and players keep their order."
  - Seed: "It is 3.0 in singles and doubles, the default of the Parameter Set OPEN uses: OPEN takes no rating from another system."
  - Parameter Set: "such as `v2`, the one OPEN uses. Its values never change under that name. Ratings from sets in different units, such as `v1` and `v2`, are not comparable."
- `docs/decisions.md`:
  - The date the list matched `main`: December 30, 2026.
  - ADR 0161: add ", and since ADR 0170 the backend pins 1.2.0, which keeps that rule".
  - ADR 0170: "No player sees a rating below 2.0: OPEN keeps the engine's real rating and sends a shown one, which differs only below 2.5."
  - ADR 0178, after ADR 0170: "The backend loads parameter set `v2`, which changes the units and not the accuracy, and it never compares a `v1` rating with a `v2` one."
  - ADRs 0135 and 0145, which 0178 amends: name it, saying that the old rating is left out when it comes from another parameter set.
- `docs/stack.md`: no change. It already says 1.2.0.
- `tests/test_parameter_set.py`: new, with an SPDX line.

## Order of work

1. Write the tests and see them fail. 2. Edit `match-to-rating.md`. 3. Edit the other pages. 4. Run the gate and the live drive.

## Risks

- Riskiest: the wording about accuracy and about `v1`'s simulations. The engine's documents limit both claims, and the text above follows them.
- The site goes live on merge, while production still runs `v1`. Production has no ratings, so no shown number is wrong. The maintainer decides when to merge.
- Not done: the worked example (#57), the table of point shares (linked instead), and a note about the release date, which would go stale.

## Proof

`tests/test_parameter_set.py` covers criteria 1 to 5 with a few assertions per page: the needed statement is present, and the old one is absent. `test_match_pages.py` covers the anchors, `check_decisions.py` criterion 7. Criterion 6 is for the reviewers.

The old statements the tests forbid, measured with `grep -nF` on `origin/main` at 9d6d757: "parameter set `v1`, so the pilot ratings" (match-to-rating 117), "default rating, 3.5" (172), "The backend runs 1.1.0" (182), "2.0 to 8.0 range" (216), "It pins 1.1.0" (architecture 64), `Config.published("v1")` (index 61, match-to-rating 132), "nothing in it is built yet" on the ADR 0170 line (decisions 144). Each is present there, so each test fails before the change.

Baseline at 9d6d757: 500 tests pass, `check_docs.py` passes, and `check_decisions.py` reports only that ADR 0178 is missing.

Live drive: serve the site and read each changed section in a browser, at desktop and phone width.
