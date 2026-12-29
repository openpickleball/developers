---
description: How OPEN's backend and web app are released, backed up, and monitored, and what happens when something breaks.
---

# Operations

**In short:** Volunteers run OPEN. A new release of the backend goes live only after automated checks pass and a person approves the deploy. The database is backed up every day, and a restore from those backups has been tested. A second copy in a separate account is planned and not running yet. The public [status page](https://status.openpb.org) shows whether OPEN's main public services are up.

This page says how OPEN's backend and web app are run: how a change reaches production, how data is backed up, and what happens when something breaks. It describes the process on `main`. The live service can be a release behind.

## How a change reaches production

Merging a change deploys nothing. A maintainer has to tag a release, and someone has to approve the deploy:

1. A contributor opens a pull request. Tests, linting, type checks, the dependency audit, the secret scan, and the sign-off check must pass.
2. A maintainer merges it to `main`.
3. CI runs again on `main`. When it passes, a workflow builds a container image of that exact commit and signs an attestation for it.
4. A maintainer tags the commit as a release.
5. The deploy workflow checks that the commit is on `main`, and that the image was built from it by OPEN's own workflow.
6. A required reviewer approves the deploy.
7. The deploy pins that exact image, runs the database migrations, waits for the new version to go live, and checks that the API is ready.

If the migrations fail, the old version keeps running. To roll back, a maintainer deploys an earlier release through the same workflow. Migrations are not undone, so a release that older code cannot run with needs a new fix instead. The backend README's [Releases and deploys](https://github.com/openpickleball/backend/blob/main/README.md#releases-and-deploys) has the full process.

The web app has its own release tag and its own approval. A backend deploy also rebuilds the web app from the frontend's `main`.

### Who reviews

OPEN is in its founding phase, and these steps rely on very few people. Repository admins may push to `main` without a pull request. A repository with one maintainer has no required second review. [GOVERNANCE.md](https://github.com/openpickleball/.github/blob/main/GOVERNANCE.md#required-review-in-each-repository) says when a second review becomes required.

## Backups and restores

The policy is in [ADR 0089](https://github.com/openpickleball/backend/blob/main/docs/adr/0089-off-platform-backups-pull-model.md):

- **Managed backups: running.** The hosting provider backs up the database every day and keeps each backup for seven days. The database can be restored to any moment in that window.
- **Second copy: planned.** An encrypted copy in a separate account, which production cannot reach or delete, is designed and its code is written. It is not running yet. [backend#67](https://github.com/openpickleball/backend/issues/67) tracks it.

A restore always goes to a new database, never over the live one. In a drill on December 7, 2026, a maintainer restored a copy from the managed backups. It passed the checks on its tables, its migrations, and the audit log's protection.

A backup can hold an account that was deleted after it was made. If a restored database becomes the live one, the deletions made since then are run again, from the list in the audit log of the database it replaces. If that database is lost completely, the list may be lost with it.

## Monitoring

- Health checks tell the hosting platform whether the API is running and ready ([ADR 0042](https://github.com/openpickleball/backend/blob/main/docs/adr/0042-health-probes-from-the-platform.md)).
- Error reports go to an error tracker, with personal data scrubbed first. Logs are scrubbed too ([ADR 0076](https://github.com/openpickleball/backend/blob/main/docs/adr/0076-structured-logs-and-worker-heartbeat.md)).
- A regular heartbeat shows that the background workers still run ([ADR 0076](https://github.com/openpickleball/backend/blob/main/docs/adr/0076-structured-logs-and-worker-heartbeat.md)). It is the only job that checks in with the monitoring tool. OPEN watches its other scheduled jobs itself, and reports one that is late or keeps failing ([ADR 0169](https://github.com/openpickleball/backend/blob/main/docs/adr/0169-open-reports-its-own-late-scheduled-jobs.md)).
- Alert rules on the hosting platform cover a failed deploy, a restarted component, and a component that runs short of processor or memory ([ADR 0088](https://github.com/openpickleball/backend/blob/main/docs/adr/0088-readiness-query-bound-and-app-platform-alerts.md)).

The detailed view is for maintainers only. The public view is the status page ([ADR 0112](https://github.com/openpickleball/backend/blob/main/docs/adr/0112-public-status-page-and-internal-monitoring.md)).

## When something goes wrong

For a security incident, the order is:

1. Contain the harm, for example by ending sessions or suspending a partner application.
2. Replace every secret that may have leaked.
3. Tell the affected players and partners, without waiting for the fix.
4. Fix the cause.
5. Publish what happened once the fix is out.

Ratings changed by an incident are repaired by correcting or voiding the bad matches and replaying the ledger, never by editing a rating.

The organization's [incident response plan](https://github.com/openpickleball/.github/blob/main/docs/security/incident-response.md) covers every repository and service. The backend's [own plan](https://github.com/openpickleball/backend/blob/main/docs/security/incident-response.md) has the steps for the hosted service. To report a problem, see [Security](security.md).

## Status page

[status.openpb.org](https://status.openpb.org) checks the API, rating updates, email, webhooks, the web app, the partner docs, and this site. It runs on GitHub, outside OPEN's hosting, so it stays up when OPEN is down. Incidents and planned maintenance are posted in the [status repository](https://github.com/openpickleball/status/issues). See [Network health](network-health.md).
