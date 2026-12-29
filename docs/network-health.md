---
description: "Where to see how OPEN is doing now: the status page, the rating status, and the network stats."
---

# Network health

Three public sources show how OPEN is doing right now: the status page, the rating status, and the network stats. None of them needs an account.

## Status page

[status.openpb.org](https://status.openpb.org) shows whether each public part of OPEN is up, degraded, or down: the API, rating updates, email, webhooks, the web app, the partner docs, and this site. It also shows response times, past uptime, incidents, and planned maintenance ([ADR 0112](https://github.com/openpickleball/backend/blob/main/docs/adr/0112-public-status-page-and-internal-monitoring.md)).

The page runs outside OPEN's hosting. [Operations](operations.md#status-page) says more about how it works.

## Rating status

The API reports on rating updates at [`/api/v1/status/ratings`](https://api.openpb.org/api/v1/status/ratings) ([ADR 0069](https://github.com/openpickleball/backend/blob/main/docs/adr/0069-public-rating-status.md), [ADR 0096](https://github.com/openpickleball/backend/blob/main/docs/adr/0096-engine-version-in-the-rating-status.md)). The answer says:

- whether updates are on time or delayed
- when ratings last changed, and how long the oldest waiting match or replay has waited
- which versions of the rating spec and the engine the backend uses
- the date and the config version of the last replay

A value is empty (`null`) when there is nothing to report, such as before the first replay.

Every rating behind this status is a pilot rating. No OPEN rating is live.

## Network stats

The API gives totals for all of OPEN at [`/api/v1/status/network`](https://api.openpb.org/api/v1/status/network) ([ADR 0143](https://github.com/openpickleball/backend/blob/main/docs/adr/0143-public-network-stats.md)). The answer is JSON, and it counts:

- matches that count toward ratings, and how many of them were played in the last 30 days
- players with a singles rating, and players with a doubles rating
- events and organizers active in the last 30 days
- approved partner applications

How to read the answer:

- **A hidden count.** When `count` is `null` and `below_threshold` is `true`, the number is fewer than 10. It can be zero. OPEN hides small counts so that no number points at one person.
- **A rounded count.** Every other count is rounded down to the nearest 10, so 19 is shown as 10.
- **The last replay.** Its date, config version, and config fingerprint say which rules it used to rebuild the ratings. All three are `null` before the first replay. See [Replay with provenance](match-to-rating.md#10-replay-with-provenance).
- **Pilot ratings.** `demonstration` is `true` while no OPEN rating is live.
