---
description: What OPEN is, where to start as a contributor, reviewer, platform, or organizer, and the current status of the pilot and its ratings.
---

# OPEN for developers

OPEN, the Open Pickleball Evaluation Network, is a free, open-source, community-governed pickleball rating network. This site explains how it works for developers, researchers, and anyone who wants to contribute: how the pieces fit together, what they are built with, and how a match becomes a rating.

## Start here

Pick the path that fits you. The [glossary](glossary.md) explains the terms.

### Contribute

1. **Choose a repository.** [Contributing](contributing.md#choose-a-repository) says what each one is for, and [Architecture](architecture.md) shows how the parts fit together.
2. **Set it up.** Follow [Your first contribution](contributing.md#your-first-contribution), and the repository's own section on that page.
3. **Find an issue.** Look through the [good first issues](https://github.com/search?q=org%3Aopenpickleball+label%3A%22good+first+issue%22+is%3Aopen+is%3Aissue&type=issues), or ask in [Discussions](https://github.com/openpickleball/.github/discussions).

### Check the method

1. [How a match becomes a rating](match-to-rating.md) explains the method, step by step.
2. [Known limitations](match-to-rating.md#known-limitations) lists what the method does not catch.
3. The [evaluation](https://github.com/openpickleball/evaluation) shows how the engine was tested, and on what data.
4. The [rating spec](https://github.com/openpickleball/rating-spec) will define the official method. No official version exists yet.

### Review OPEN for a platform

1. [Security](security.md): how OPEN protects accounts, data, and ratings.
2. [Privacy and data](privacy.md): what OPEN collects, and who can see it.
3. [Operations](operations.md): how OPEN is run, backed up, and watched.
4. [partner.openpb.org](https://partner.openpb.org): how to connect a platform. Try the [sandbox](https://partner.openpb.org/guides/sandbox/) on your own computer with made-up data, read the [API reference](https://api.openpb.org/api/v1/docs), or use the Python and TypeScript [client libraries](https://github.com/openpickleball/clients).

OPEN does not ask to be your platform's only rating system.

### Take part as an organizer, a volunteer, or a board member

You do not need to write code.

1. **What OPEN is.** The [mission charter](https://github.com/openpickleball/.github/blob/main/CHARTER.md) is one short page: free, transparent, and run by its community.
2. **What the pilot means.** Read [The pilot](#the-pilot), just below.
3. **How to take part.** Organizers: see [how leagues and partners join](https://github.com/openpickleball/.github/blob/main/PILOT.md#how-leagues-and-partners-join). Volunteers: see the [ways to help](https://github.com/openpickleball/.github/blob/main/CONTRIBUTING.md#ways-to-help). The governing board is not seated yet, and the governance document says [how its members are chosen](https://github.com/openpickleball/.github/blob/main/GOVERNANCE.md#selecting-and-removing-members).

## The pilot

OPEN's pilot is a small first run, in which a few real leagues and partner platforms will send in real match results. It has not opened yet.

- **Confirmed matches carry over.** They count toward official ratings once those start, and so do confirmed matches recorded before the pilot opens. Pending, disputed, and voided matches do not count.
- **Pilot ratings can change.** They are unofficial, and they do not carry over. Official ratings will be calculated again from the whole record of matches.

The [pilot notice](https://github.com/openpickleball/.github/blob/main/PILOT.md) has the dates, how to join, and what happens to a player's data.

## Current status

!!! warning "No official OPEN rating is live"

    OPEN publishes no official ratings yet. The [rating engine](https://github.com/openpickleball/engine) is the reference implementation of the OPEN rating method. Its outputs are not OPEN ratings. An app that shows a pilot rating to a player shows three things: the rating, the label "Pilot rating", and its reliability. It never calls it an OPEN rating. Ratings are rebuilt by a full replay when the parameters are retuned. The engine was evaluated on one club's closed pool, and the [published evaluation](https://github.com/openpickleball/evaluation) describes it. Ratings from pools that share no players are not comparable, and the engine's parameters are retuned on a published schedule. No official version of the [rating spec](https://github.com/openpickleball/rating-spec) exists yet. A draft proposal for the first one, [RFC 0012](https://github.com/openpickleball/rating-spec/blob/main/rfcs/0012-spec-1-0-0.md), waits for the governing board, which is not seated.

What exists today:

- The **backend** stores accounts, players, clubs, organizers, events, and matches. It validates match submissions, detects duplicates, and runs the confirmation and dispute workflow. It calls the engine to update and replay ratings, and serves the results as pilot ratings, the ratings OPEN shows before any OPEN rating is live, to signed-in players and approved partner applications. They are not official OPEN ratings, and they can change, but the confirmed matches behind them carry over. Every rating is a pilot rating today, though OPEN's pilot has not opened yet.
- The **engine** computes and replays ratings as a Python package. Version 1.2.0 is [on PyPI](https://pypi.org/project/openpickleball-engine/): install it with `pip install openpickleball-engine`, and load the published parameter set `v2` with `Config.published("v2")`. `v2` is `v1`, the first set fitted on match data, in other units. Neither is shown to predict better than the `Config()` defaults, which remain placeholders. The engine's outputs are still not OPEN ratings.
- The **frontend** is two sites: the public site at [openpb.org](https://openpb.org), with a home page, the Terms of Service, the Privacy Policy, and a [list of organizers](https://openpb.org/organizers), and the web app at [app.openpb.org](https://app.openpb.org).

OPEN will use matches from the pilot to test and improve the engine. The [roadmap](https://github.com/openpickleball/.github/blob/main/ROADMAP.md) lists what must happen before ratings go live, including a seated governing board and published validation results.

## Players never pay

The [mission charter](https://github.com/openpickleball/.github/blob/main/CHARTER.md) rules out subscriptions, paid tiers, advertisements, and premium features, so no part of OPEN is for sale, including a rating reset or a stat. Under the [funding rules](https://github.com/openpickleball/.github/blob/main/GOVERNANCE.md#funds), every dollar in and out is published, and donors, grant makers, and sponsors get no say over ratings.

## Pages

- [Architecture](architecture.md): the repositories and services, and how they fit together.
- [Tech stack](stack.md): what each repository is built with, and why.
- [How a match becomes a rating](match-to-rating.md): each step from submission to rating, marked as implemented, planned, or deferred.
- [Exact match rules](match-rules.md): who may send a match, how it is checked and confirmed, and the unusual cases.
- [Security](security.md): how OPEN protects accounts, data, and ratings, and how to report a problem.
- [Privacy and data](privacy.md): what OPEN collects and why, who can see it, and how it is exported and deleted.
- [Operations](operations.md): how a change reaches production, backups, monitoring, and incidents.
- [Decisions](decisions.md): every decision record in the backend, one line each.
- [Network health](network-health.md): the status page, the public rating status, and the network stats.
- [Contributing](contributing.md): how to contribute to each repository.
- [Glossary](glossary.md): the domain terms, one line each.

This site links to each repository's decisions instead of copying them. Where this site and a repository disagree, the repository is right. Please [open an issue](https://github.com/openpickleball/developers/issues/new) so we can fix the site.
