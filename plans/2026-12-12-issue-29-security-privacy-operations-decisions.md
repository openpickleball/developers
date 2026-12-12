# Plan: Add security, privacy, operations, and decisions pages (issue #29)

Risk tier: Medium. Docs only, with no runtime behavior, but more than a few files change, and no test can prove that a claim is true or safe to publish.

Domain skills:

- humanizer: invoke, for the prose of the five pages.
- frontend-design, impeccable, dataviz: not applicable. No layout, style, or chart changes.
- django, django-ninja-api, django-allauth, django-celery: not applicable. They are for writing that code, and this change only describes it.
- brevo and other email skills, payments: not applicable.

## Acceptance criteria

1. Five pages exist and are in the nav: Security, Privacy and data, Operations, Decisions, Network health. Home lists each one.
2. No secret, internal hostname or IP, bucket or database name, cloud resource ID, real player, staff contact detail, or abuse defense threshold is on any new page. The only contact address is `security@openpb.org`.
3. Security covers sign-in (accounts, two-factor, passkeys, partner OAuth), encrypted fields, the audit log, security headers and the CSP, the supply chain checks, how to report a vulnerability, and each security-sensitive area (backend hard rule 8) with what it defends against.
4. Privacy and data covers what OPEN collects and why (ADR 0009), what it does not collect, the inventory, who sees what, retention, export, deletion, and what partners can see.
5. Operations covers how a change reaches production, rollback, the backup and restore policy, monitoring, incident response, and the status page.
6. Decisions has one line for each ADR on the backend's `main` (126 on 2026-12-12), each linked to its file.
7. Network health links the status page and the public rating status, and marks the network stats as planned (backend#580).
8. Every claim matches its source on `main`. Anything not built, not turned on, or not released says so.
9. The status notice stays, and no page says or implies that an OPEN rating is live.
10. Existing pages do not contradict the new ones: Home and Architecture say that OPEN is in a pilot with demonstration ratings, in place of "not open to players yet" and the status page's old "not yet launched" label.
11. The gate passes.

## Files that change

- `docs/security.md`, `docs/privacy.md`, `docs/operations.md`, `docs/decisions.md`, `docs/network-health.md`: new.
- `mkdocs.yml`: a nav section "Trust and operations", after "How a match becomes a rating", with the five pages in the order above.
- `docs/index.md`: five lines under Pages, and the pilot wording.
- `docs/architecture.md`: the pilot wording in Frontend and Status page. Link the new pages from the audit log, Hosting, and Status page text where it helps.
- `diagrams/`: the architecture diagram calls the status page "a preview". Remove that label, which the pilot made wrong.
- `tests/test_public_pages.py`: new. It carries the SPDX line.
- `CLAUDE.md`, `CONTRIBUTING.md`: Phase 8 only, if this change makes a line wrong or a future editor needs the publishing rule.

## Order of work

1. Write `tests/test_public_pages.py` and see it fail for the missing pages. Commit it with step 2, since this is a feature and not a defect.
2. Add the five pages and the nav section.
3. Change Home and Architecture.
4. Run the gate, check every external link, then do the live drive.

### `tests/test_public_pages.py`

Plain pytest functions over `docs/**/*.md`, `diagrams/**/*.svg`, and `overrides/**/*.html`. Each of those folders must yield files, and a test checks that subfolders are read. Rules, each also run on a planted bad string so it cannot pass by matching nothing:

- The five pages exist and are in `nav`.
- Every `openpb.org` host is one of `openpb.org`, `api`, `app`, `dev`, `partner`, or `status`.
- No IPv4 literal, no `postgres://`, `postgresql://`, `redis://`, `rediss://`, `valkey://`, or `valkeys://` string, and no `ondigitalocean` or `digitaloceanspaces` host.
- The only email address is `security@openpb.org`.
- Every OPEN Code is one of the four made-up codes the site already uses.
- In `docs/decisions.md`, each entry's number matches the number in its URL, entries are in ascending order within each group, and no number repeats.

Do not list real internal names in the test: that would publish them here.

### Every page

- Start with what the reader most needs. Plain, short sentences. Link the source, and summarize in one sentence.
- Use the Implemented and Planned meanings of `docs/match-to-rating.md`. Security, Privacy and data, and Operations say near the top that they describe `main`, and that the live service can be a release behind.
- Read each source on the backend's `origin/main` before writing. ADR bodies are amended by later ADRs, so read the "Amended by" lines first.

### `docs/security.md`

- Report a problem first: `security@openpb.org` or GitHub private reporting. Link the security policy (scope, response targets, disclosure, good-faith research) and `https://api.openpb.org/.well-known/security.txt`. Do not copy the targets.
- Signing in: email login, hashed passwords, a breached password check, rate limits, session limits, and new device alerts (ADR 0014, 0047). Two-factor with an authenticator app and recovery codes (ADR 0043), and passkeys (ADR 0056). Who must use it: staff, moderators, owners of an approved partner application, anyone acting for a verified Organizer, and Organizer and Club admins (ADR 0043, 0057).
- Partner access: OAuth 2.0 client credentials, hashed secrets, approval before production, scopes, short-lived tokens (ADR 0010, 0067, 0068), and secret rotation (ADR 0113). Log in with OPEN: authorization code with PKCE, player consent, and removal by the player (ADR 0115, 0117).
- Staff access: the admin needs two-factor and a recent step before a change, and is audited (ADR 0045). Do not mention its path or that the path is private.
- Encrypted fields: first and last name, birth year and month, gender division, the data export, push subscription endpoints and keys, and two-factor secrets (ADR 0046, 0051, 0075). Say what is not encrypted and why: the email, which login looks up, and the display name, city, and region, which other players may see. Connections to the data stores use TLS (ADR 0087).
- Audit log: append-only in the app and by a database trigger (ADR 0007). It names a changed personal field, never its value. State the limit the ADR states: a database owner or superuser could turn the trigger off.
- Browser defenses, for the backend's own responses only: the CSP limits scripts, styles, and connections to its own origin, with no inline script, no framing, and `__Host-` cookies (ADR 0040). The web app has its own policy. Outbound requests to partner and organizer URLs go through one client that refuses private addresses (ADR 0065).
- Supply chain: lock file installs, actions pinned to a commit, pip-audit, gitleaks over the whole history, Dependabot, OpenSSF Scorecard, and release files with GitHub attestations (ADR 0120, which replaced 0111). Link the backend's `CONTRIBUTING.md#supply-chain-checks`.
- Security-sensitive areas: a table of area, what it defends against, and the decision, for score confirmation, organizer verification, duplicate detection, identity linking, and changing another player's rating. Say that a bypass is treated as a security bug, and that exact limits are left out on purpose.
- Known gaps: link the threat model, which lists them.

### `docs/privacy.md`

- Say that the Privacy Policy at `https://openpb.org/privacy/` is what applies to players, and that this page explains the design.
- What OPEN collects: a table of data, why, and who can see it, for email, password hash, first and last name, display name, birth year and month, gender division, city and region, home club, matches, ratings, and sign-in sessions. Never a full birthdate. Profile pictures are behind a setting (ADR 0107). `main`'s production settings turn it on, and the Privacy Policy in effect says that pictures are not on yet. The page says both, and that the policy applies.
- What it does not collect (ADR 0009): payment data, street address or exact location, the day of birth, raw gender identity, phone number.
- Link the personal data inventory, and say that a backend test fails when a model or field is missing from it.
- Ages: 13 and older only. Players aged 13 to 17 start with tighter settings, some locked until 18.
- What partners see on `main` (ADR 0086): the OPEN Code, profile link, singles and doubles demonstration ratings and their history, and the platform's own player ID. A partner also reads the matches it sent (ADR 0085). Never the name, email, birth year or month, city, gender division, or picture. An unavailable player looks the same as an unknown code. The Privacy Policy in effect (Version 14) says that OPEN shares no player data with partners today, and will never share the identity or rating of a player aged 13 to 17. ADR 0123 treats them like adults on `main`, and requires a new policy with notice first (frontend#523, open). The page says that the policy is what applies, and marks this as not released.
- Retention: while the account exists, with no automatic deletion of inactive accounts. Give the shorter periods only from ADR 0009 and the inventory: runtime logs and error reports at most 30 days, email provider copies 30 days, backups within 30 days. Audit events stay.
- Export: from the app after a recent sign-in check, by an emailed link that lasts 24 hours (ADR 0051, `docs/data-export.md`).
- Deletion: what goes at once, and what stays (ADR 0048): the Player shown as "Deleted player", its OPEN Code, matches, ratings, and audit events.

### `docs/operations.md`

- How a change reaches production, as numbered steps: pull request and required checks; merge; CI builds and attests an image of that commit; a maintainer tags a release; the workflow verifies the image; a required reviewer approves; the deploy pins that exact image, runs migrations, and checks readiness (backend README "Releases and deploys"). Say that a merge deploys nothing, and that a rollback deploys an earlier release.
- Be exact about review: the project is in its founding phase, admins may push to `main`, and a repository with one maintainer has no required second review. Link GOVERNANCE.md.
- Backups, as policy only (ADR 0089): daily managed backups with point-in-time recovery, kept seven days. A restore goes to a new database, never over the live one. A drill on 2026-12-07 restored a copy and passed its checks (backend#67). A second, encrypted copy in a separate account is **planned**: it is designed but not running. After a restore, later account deletions are run again from the replaced database's audit log, which can be lost with that database (restore runbook). The drill did not test decrypting the encrypted fields, so the page names only what it checked.
- Monitoring: health checks on the API only, a worker heartbeat, error reports scrubbed of personal data, checks on scheduled jobs, and platform alert rules (ADR 0042, 0076, 0088, 0112). Say which events have a rule, and that a stopped job shows as a failed check. Do not say that a person is told or who receives an alert: ADR 0088 leaves delivery unconfirmed. No alert levels or timings.
- Incident response: contain, rotate, tell people, publish. Link the organization's plan and the backend's plan. Name no person.
- Status page: what it checks, that it runs outside OPEN's hosting, and where incidents are posted.

### `docs/decisions.md`

- What an ADR is, that the backend's index is the source, and the date this list was checked.
- All 126 records, grouped under short headings (Platform and API, Accounts and security, Players and privacy, Matches and the ledger, Ratings, Organizers and clubs, Partners, Email and notices, Operations). Each entry: `[ADR NNNN](url): one plain sentence.` There is no 0079 or 0122 on `main`.
- Say that 0111 was replaced by 0120. For a record whose decision a later one changed, such as 0070 (by 0119) and 0071 (settled by 0107), the line gives today's answer and names the later record.
- Do not show a status. Most files still say "Proposed" after merging, which would mislead.
- No limits, periods, or thresholds in any line.

### `docs/network-health.md`

- The status page: up, degraded, or down, for the API, rating updates, the web app, the partner docs, and this site.
- The public rating status at `https://api.openpb.org/api/v1/status/ratings` (ADR 0069, 0096): what it reports, in words. Ratings are demonstration ratings.
- Network stats: **Planned** (backend#580). Matches, rated players, active organizers, and partners, as rounded totals, with small counts hidden so no number points at one person. Show no figures, and do not link the operation, which answers 404 today.

## Risks

- Stale claims. ADR 0009's body still says that players aged 13 to 17 are left out of partner sharing, and that legal name is a field. ADR 0123 and ADR 0119 changed both. The threat model still says "legal name" and that the service is not open to players.
- `main` is ahead of the live service. The latest backend release is v0.1.2, and ADR 0123 is not in it, so live partner reads can still leave out players aged 13 to 17. The Privacy Policy also rules that sharing out until it changes. The page must say both.
- Publishing too much. The source docs hold exact limits, the admin path rule, and cluster, user, and bucket names. None is copied. The linked files are already public.
- Naming a gap. The second backup copy is not running. backend#67 says so in public, it gives an attacker nothing, and leaving it out would mislead a reader.
- Drift. The Decisions page goes stale when the backend adds a record. It links the backend's index and gives its check date.

Not done: the numbers already in `docs/match-to-rating.md` (hold and dispute periods, and how repeated self-reported matches count). They are in the live Privacy Policy or the engine's published model. No new diagram, no automated check against the backend, and no change to another repository.

## Proof

- Criteria 1, 2, and 6: `tests/test_public_pages.py`, and `scripts/check_docs.py` for the nav. For 6, compare the numbers in `docs/decisions.md` with `git ls-tree --name-only origin/main docs/adr/` in the backend: no difference.
- Criterion 2, thresholds: review. `grep -nE '[0-9]+ ?(days?|hours?|minutes?|per|times)'` on the new pages returns only the retention, backup, and export periods this plan allows.
- Criteria 3 to 5 and 7 to 10: review against the sources. `grep -rn 'not open to players\|not yet launched' docs` returns nothing.
- Criterion 11: `uv run pytest`, `uv run python scripts/check_docs.py`, `uv run zensical build --strict`, and `uvx ruff check . && uvx ruff format --check .` (ruff is not a project dependency, and CI does not run it).
- Links: every new external URL returns 200, anchors included where the page has them.
- Live drive: serve the site, open the five pages, Home, and Architecture in light and dark mode at desktop and phone width. Nav, tables, and links work, the status notice shows, and nothing loads from another host.

Measured on the default branch on 2026-12-12:

- The gate passes: 93 tests, check script clean, "No issues found".
- `grep` over `docs`, `diagrams`, and `overrides` for IPv4 literals, database URL schemes, and DigitalOcean hosts finds nothing. The `openpb.org` hosts are the bare domain, `api`, `app`, `partner`, and `status`. There is no email address, and the four made-up OPEN Codes are the only codes.
- The backend has 126 ADR files and 126 index lines. `/api/v1/status/network` is planned: backend#580 is open.
- backend#68, "Open production to pilot players", closed on 2026-12-10. The status page says "OPEN is in a pilot". The Privacy Policy took effect the same day.

## Decisions by the maintainer (2026-12-12)

- The plan is approved, and Operations says that the second backup copy is not running yet.
- Home and Architecture change to the pilot wording in this pull request.
- The numbers already in `docs/match-to-rating.md` stay.
