# Plan: Link the network stats on the Network health page (issue #37)

Risk tier: Low. Wording on two pages, no behavior change. The strict build and the check script cover the structure, and the claims are checked against the released API schema below.

Domain skills: none applicable. This is Markdown. The Django, django-ninja, allauth, Celery, FastAPI, React, React Native, Expo, Brevo, and frontend design skills do not apply: no application code, layout, or style changes.

Sources, all read on 2026-12-27: backend tag `v0.3.0` (the latest release, 2026-12-27; `main` is 0 commits ahead of it), its `openapi/openapi.json` and `docs/adr/0143-public-network-stats.md`, and the live answer of the operation.

## Acceptance criteria

1. `https://api.openpb.org/api/v1/status/network` answers 200 in production without signing in.
2. The Network stats section of `docs/network-health.md` links to that URL and no longer says that the stats are in no release yet.
3. The section says how to read a hidden count: `count` is `null` and `below_threshold` is `true`, which means "fewer than 10", zero included.
4. The section says how to read a rounded count: rounded down to the nearest 10, with an example.
5. The section says that the last replay's date, config version, and config fingerprint identify the rules that replay used, and that they are `null` before the first replay.
6. No page says that the network stats are in no release yet.
7. The section keeps the statement that the ratings are pilot ratings, and nothing implies that a rating is live or validated.
8. No emojis, no em dashes, nothing loaded from another host. The full gate passes.

## Files that change

- `docs/network-health.md`, Network stats section only. Replace the opening paragraph and the closing paragraph. Keep the list of totals. Target text:

  > The API gives totals for all of OPEN at [`/api/v1/status/network`](https://api.openpb.org/api/v1/status/network) ([ADR 0143](https://github.com/openpickleball/backend/blob/main/docs/adr/0143-public-network-stats.md)). The answer is JSON, and it counts:
  >
  > (the existing four list items, unchanged)
  >
  > How to read the answer:
  >
  > - **A hidden count.** When `count` is `null` and `below_threshold` is `true`, the number is fewer than 10. It can be zero. OPEN hides small counts so that no number points at one person.
  > - **A rounded count.** Every other count is rounded down to the nearest 10, so 19 is shown as 10.
  > - **The last replay.** Its date, config version, and config fingerprint say which rules it used to rebuild the ratings. All three are `null` before the first replay. See [Replay with provenance](match-to-rating.md#10-replay-with-provenance).
  > - **Pilot ratings.** `demonstration` is `true` while no OPEN rating is live.

- `docs/architecture.md`, the sentence that starts "The linked-app rating card, peak ratings, network stats": remove "network stats" from the list and change nothing else.

## Order of work

1. Edit both pages.
2. Run the gate, then check the built page.
3. Commit.

## Risks

- A wrong reading rule would mislead a reader. Each rule above comes from the released schema's field descriptions.
- The site is static and loads nothing from another host (hard rule 6), and the API sends no CORS header for it. So this is a plain link, never a script or a build-time read.

## Not done here

Release v0.3.0 also makes the other "on `main`, in no release yet" markers out of date (the rating card, peak ratings, a player's insights, repeat matches, Google sign-in, and more), on several pages. Each needs its own check against the release, so they belong in a separate drift issue. The sentence in `docs/architecture.md` keeps its other three items for that reason.

## Proof

No new test. The change is prose, and a test that pins its wording would prove nothing about its truth. A test that calls the API would make CI depend on a live service.

- Criterion 1: `curl -sS -o /dev/null -w '%{http_code}' https://api.openpb.org/api/v1/status/network`. Measured on 2026-12-27: 200, no sign-in, all seven counts `null` with `below_threshold` `true`, all three replay fields `null`, `demonstration` `true`.
- Criteria 2 to 5 and 7: the built page `site/network-health/index.html` holds the link and the four reading rules.
- Criterion 6: `grep -rniE 'network stats|status/network' docs | grep -i 'no release yet'` prints nothing. Measured on `main`: it prints the lines in `docs/network-health.md` and `docs/architecture.md`.
- Criterion 8: `uv run pytest`, `uv run python scripts/check_docs.py`, `uv run zensical build --strict`.
