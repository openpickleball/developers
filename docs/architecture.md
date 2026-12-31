---
description: "The parts of OPEN, what each one does, and how they connect: the web app, the backend, the engine, the rating spec, and the status page."
---

# Architecture

OPEN is several parts, each with one job. Players and organizers use the web app. Behind it, the backend checks every match, keeps the record, and gives out pilot ratings. The engine does the rating math, and the rating spec will define that math in words. Other platforms, such as apps, leagues, clubs, and tournaments, can connect to the backend too, once OPEN approves them. A separate status page shows whether OPEN's main public services are up.

## How the pieces fit together

<figure class="open-diagram" tabindex="0" aria-label="Architecture diagram">
--8<-- "architecture.svg"
</figure>

## Frontend

Repository: [openpickleball/frontend](https://github.com/openpickleball/frontend).

- `site/` is the static public site, live at [openpb.org](https://openpb.org), with a home page, the Terms of Service, the Privacy Policy, and a [list of organizers](https://openpb.org/organizers), which reads the API. DigitalOcean App Platform serves it from OPEN's [sites app](https://github.com/openpickleball/backend/blob/main/README.md#sites-app), which holds only static sites and is separate from the backend's app.
- `app/` is the full web app, a SvelteKit single-page app built as an installable PWA. It is live at [app.openpb.org](https://app.openpb.org), as a static site in the backend's App Platform app. OPEN's pilot has not opened yet, and every rating the app shows is a pilot rating, not an OPEN rating. The app talks to the backend's API at `/api/v1/` and to the account endpoints at `/_allauth/`, and generates its API types from their OpenAPI documents.

## Backend

Repository: [openpickleball/backend](https://github.com/openpickleball/backend).

The backend is where OPEN's records live. It takes in matches, checks them, runs the engine to update ratings, and serves the results as pilot ratings, which are not OPEN ratings. It is a Django project. The details, with the decision behind each:

- **One API** at `/api/v1/`, with an OpenAPI document and one error format ([ADR 0005](https://github.com/openpickleball/backend/blob/main/docs/adr/0005-api-versioning-and-error-format.md)). Records are named by OPEN Codes, never row ids ([ADR 0008](https://github.com/openpickleball/backend/blob/main/docs/adr/0008-public-identifiers.md)).
- **Accounts** use headless sign-up, login, email verification, and password reset at `/_allauth/` ([ADR 0014](https://github.com/openpickleball/backend/blob/main/docs/adr/0014-headless-account-authentication.md)). Players must be 13 or older ([ADR 0017](https://github.com/openpickleball/backend/blob/main/docs/adr/0017-signup-age-screen.md)).
- **Partners** get OAuth2 clients. They get tokens at `/oauth/` ([ADR 0010](https://github.com/openpickleball/backend/blob/main/docs/adr/0010-partner-application-model.md)). Under `/api/v1/partner/`, an approved application submits and reads matches ([ADR 0085](https://github.com/openpickleball/backend/blob/main/docs/adr/0085-partner-match-submission-and-reads.md)) and reads pilot ratings ([ADR 0086](https://github.com/openpickleball/backend/blob/main/docs/adr/0086-partner-rating-reads.md)). It can also register webhook endpoints to hear about rating and match changes ([ADR 0134](https://github.com/openpickleball/backend/blob/main/docs/adr/0134-webhook-endpoint-registration.md)). The integration docs are at [partner.openpb.org](https://partner.openpb.org).
- **The admin** is Django's admin site, the back office for moderators.
- **The match ledger** is append-only, and the confirmation workflow decides which matches can count. See [How a match becomes a rating](match-to-rating.md).
- **The audit log** records every sensitive action, and the database refuses to change or delete its rows ([ADR 0007](https://github.com/openpickleball/backend/blob/main/docs/adr/0007-append-only-audit-log.md)). See [Security](security.md#audit-log).
- **Storage and email** come from three main services: Postgres holds the ledger and all other records, Valkey is the cache and the Celery broker, and Resend is the email provider. See [Tech stack](stack.md).
- **Background work** runs in Celery, where workers do the tasks and beat starts the scheduled ones. There are four queues: `default`, `ratings`, `email`, and `webhooks` ([ADR 0006](https://github.com/openpickleball/backend/blob/main/docs/adr/0006-celery-queues-and-broker.md)). Email goes through an outbox and the `email` queue ([ADR 0016](https://github.com/openpickleball/backend/blob/main/docs/adr/0016-email-outbox.md)).
- **Hosting** is on DigitalOcean App Platform, deployed from a release tag. See the backend README's [Releases and deploys](https://github.com/openpickleball/backend/blob/main/README.md#releases-and-deploys), and [Operations](operations.md) for the short version.

What the API on the backend's `main` serves:

- Health checks and a public rating status, which says whether rating updates are on time.
- Public network stats ([ADR 0143](https://github.com/openpickleball/backend/blob/main/docs/adr/0143-public-network-stats.md)).
- The signed-in account, and a player's profile, matches, and confirmations.
- A player's disputes, of a score or of an organizer's void.
- Pilot ratings, rating history, stats, and rankings.
- Peak pilot ratings ([ADR 0079](https://github.com/openpickleball/backend/blob/main/docs/adr/0079-peak-ratings.md)).
- A player's own insights, such as streaks, milestones, and recaps.
- Organizer tools, including events, match entry, and CSV results upload.
- Club tools, including the grants that let an organizer or a partner application name the club.
- A club's members ([ADR 0173](https://github.com/openpickleball/backend/blob/main/docs/adr/0173-players-join-clubs.md)), ranking ([ADR 0175](https://github.com/openpickleball/backend/blob/main/docs/adr/0175-a-club-ranks-its-members.md)), matches ([ADR 0176](https://github.com/openpickleball/backend/blob/main/docs/adr/0176-a-club-lists-its-matches.md), [ADR 0177](https://github.com/openpickleball/backend/blob/main/docs/adr/0177-a-clubs-match-list-has-its-events-matches.md)), and picture ([ADR 0172](https://github.com/openpickleball/backend/blob/main/docs/adr/0172-a-club-has-a-picture.md)), and reports of a club ([ADR 0171](https://github.com/openpickleball/backend/blob/main/docs/adr/0171-players-report-clubs-and-moderators-act-on-them.md)) or its picture. These are for signed-in players. The partner API has none of them.
- Partner match, rating, and webhook operations.

The backend also serves a rating card of pilot ratings at `/embed/v2/cards/{token}`, outside `/api/v1/` ([ADR 0149](https://github.com/openpickleball/backend/blob/main/docs/adr/0149-rating-card-only-on-linked-apps.md)). An application's server asks OPEN for a signed address. The card shows a player's ratings only while that player has linked the application and lets it read ratings, and browsers show it only on the websites the application registered. Players aged 13 to 17 are included.

The first version of the card, at `/embed/v1/players/{code}/card` ([ADR 0140](https://github.com/openpickleball/backend/blob/main/docs/adr/0140-public-rating-card.md)), shows no rating to anyone.

The live API can be a release behind `main`. Its [OpenAPI document](https://api.openpb.org/api/v1/openapi.json) lists what it serves now.

The backend's [webhooks guide](https://github.com/openpickleball/backend/blob/main/docs/partners/webhooks.md) explains how to register an endpoint and check an event's signature.

## Engine

Repository: [openpickleball/engine](https://github.com/openpickleball/engine).

The reference rating engine, a Python package (`openpickleball-engine`, imported as `open_engine`) with no runtime dependencies. It records matches live and rebuilds ratings with a deterministic replay of the ledger. The backend imports it in-process, so live updates and replays run the same code ([ADR 0001](https://github.com/openpickleball/backend/blob/main/docs/adr/0001-django.md)). The backend pins one exact version from PyPI ([ADR 0095](https://github.com/openpickleball/backend/blob/main/docs/adr/0095-install-the-engine-from-pypi.md)) and loads the engine's published parameter set `v2` ([ADR 0178](https://github.com/openpickleball/backend/blob/main/docs/adr/0178-load-parameter-set-v2.md)). It pins 1.2.0, the first version with `v2`. The engine is the reference implementation of the OPEN rating method, and its outputs are not OPEN ratings.

## Rating spec

Repository: [openpickleball/rating-spec](https://github.com/openpickleball/rating-spec).

The official definition of how an OPEN rating is calculated: the inputs, the math, the parameters, and how reliability is reported. Changes go through a public proposal (an RFC), and only the governing board changes the official version. Each published version records the engine version, the parameter set version, and the parameter fingerprint that implement it, so a published rating can be reproduced from the ledger. No version is published yet. A draft proposal for the first one, [RFC 0012](https://github.com/openpickleball/rating-spec/blob/main/rfcs/0012-spec-1-0-0.md), waits for the governing board, which is not seated.

## Status page

The status page is at [status.openpb.org](https://status.openpb.org). It is built with Upptime from [openpickleball/status](https://github.com/openpickleball/status) and runs on GitHub, outside OPEN's own hosting, so it stays up when the backend is down. It checks the API, rating updates, email, webhooks, the web app, the partner docs, and this site ([ADR 0112](https://github.com/openpickleball/backend/blob/main/docs/adr/0112-public-status-page-and-internal-monitoring.md)). It says that the pilot has not opened yet. See [Network health](network-health.md) for what else is public.

## This site

[openpickleball/developers](https://github.com/openpickleball/developers) is a static site built with Zensical. DigitalOcean App Platform serves it from the same [sites app](https://github.com/openpickleball/backend/blob/main/README.md#sites-app) as openpb.org. It calls no OPEN service and loads nothing from another host, so it does not depend on the backend.
