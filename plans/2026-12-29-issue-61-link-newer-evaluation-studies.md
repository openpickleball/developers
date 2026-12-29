# Plan: Link the evaluation's newer studies from the match-to-rating page (issue #61)

Risk tier: Low. A few sentences on one page. The build shows the whole effect.

Domain skills: none apply. There is no framework, API, data, or authentication code here, and no layout change.

## Acceptance criteria

1. The Evaluation section of `docs/match-to-rating.md` links the self-reported matches study, with one sentence on what it asks.
2. It links the reliability study, with one sentence on what it asks.
3. It links the initial evaluation's writeup.
4. It says that both studies use made-up leagues, not real matches, and prove nothing about real play.
5. It copies no number or result from the studies.
6. The section's other statements stay, and its status line stays true: an initial evaluation is published, and the evaluation on matches submitted through OPEN is planned.
7. The tests, the check script, and the strict build pass.

## Files that change

- `docs/match-to-rating.md`, section "Evaluation" only.

## Order of work

1. In the long paragraph, directly after "holds the methodology and results of an initial evaluation on one club's play.", add: "The [writeup](https://github.com/openpickleball/evaluation/blob/main/writeup.md) gives its method, results, and limitations."
2. After that paragraph, before "## Closed groups", add:

   ```markdown
   The repository also has newer studies. These two use made-up leagues, not real matches, so they prove nothing about real play:

   - **[Self-reported matches](https://github.com/openpickleball/evaluation/blob/main/reports/self-reported-2026-12/self-reported.md)** asks whether the engine would predict better with another weight for a self-reported match, or another limit on repeated matches between the same teams.
   - **[Reliability](https://github.com/openpickleball/evaluation/blob/main/reports/reliability-2026-12/reliability.md)** asks whether a higher [reliability](#reliability-and-established-ratings) means a more accurate rating, and whether another input would make it tell more.
   ```

## Risks

- A link can go stale if the evaluation repository moves a report. The site already links that repository's files on `main`.
- A reader could take a simulated study as proof. The sentence before the list rules that out.

## Not done here

- The studies of `win_weight` and bridge weights, and of the team weight. The issue names two, and "These two" does not claim that there are no others.
- Parameter set `v2` and the worked example (#54, #57).

## Proof

There is no new test: the change is prose, and a test that repeats its words would prove nothing. The strict build covers the anchor, and `scripts/check_docs.py` covers the links inside the site. The three outside links are checked by hand with `curl`, and the rendered section is read in the built page and in `llms-full.txt`.
