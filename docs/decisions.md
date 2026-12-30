---
description: Every architecture decision behind OPEN's backend, in one sentence each, with a link to the full record.
---

# Decisions

**In short:** This page lists the choices behind OPEN's backend, the part that keeps matches and serves pilot ratings. Each has one sentence and a link to the reasons. It is for looking things up, not for reading from top to bottom: go to the heading that fits your question.

An architecture decision record (ADR) says what was decided, why, and what else was considered. The backend keeps one for each choice that is hard to reverse or that affects more than one part of the system.

Each line below gives today's answer in one sentence. Where a later record changed an earlier one, the line names the later record. The linked file has the reasons, and its "Amended by" lines show what changed since. A record is a decision, so part of it may not be built or released yet.

This list matched the backend's `main` on December 30, 2026. The backend's [own index](https://github.com/openpickleball/backend/blob/main/docs/adr/README.md) is the source, and it can be newer. Number 0122 is not in use.

Many records still have the status "Proposed" although the choice is made and the code is written, [ADR 0001](https://github.com/openpickleball/backend/blob/main/docs/adr/0001-django.md) included. So "Proposed" in a record does not mean that it is not built. Where nothing in a record is built yet, its line below says so.

## Platform and API

- [ADR 0001](https://github.com/openpickleball/backend/blob/main/docs/adr/0001-django.md): The backend is a Django project that runs the rating engine in the same process.
- [ADR 0004](https://github.com/openpickleball/backend/blob/main/docs/adr/0004-settings-from-the-environment.md): Settings come from the environment, and the app refuses to start when a required one is missing or malformed.
- [ADR 0005](https://github.com/openpickleball/backend/blob/main/docs/adr/0005-api-versioning-and-error-format.md): There is one API at `/api/v1/`, with an OpenAPI document and one error format.
- [ADR 0006](https://github.com/openpickleball/backend/blob/main/docs/adr/0006-celery-queues-and-broker.md): Background work runs on separate queues for ratings, email, webhooks, and everything else.
- [ADR 0008](https://github.com/openpickleball/backend/blob/main/docs/adr/0008-public-identifiers.md): The API names each player, club, event, organizer, and match by an OPEN Code, and never shows a database row id.
- [ADR 0030](https://github.com/openpickleball/backend/blob/main/docs/adr/0030-api-throttling.md): The API limits how many requests one account, partner application, or client IP address can make.
- [ADR 0038](https://github.com/openpickleball/backend/blob/main/docs/adr/0038-postgres-connection-pool.md): The app reaches Postgres through a connection pool, and migrations connect directly.
- [ADR 0061](https://github.com/openpickleball/backend/blob/main/docs/adr/0061-pwa-and-subdomain-layout.md): The first app is an installable web app, and each OPEN site has its own `openpb.org` subdomain.
- [ADR 0063](https://github.com/openpickleball/backend/blob/main/docs/adr/0063-api-hosts-routes-and-admin.md): The backend answers on one host for partners and one for the web app, with fixed routes on each.
- [ADR 0093](https://github.com/openpickleball/backend/blob/main/docs/adr/0093-broker-sync-pool-retry.md): A dropped cache or broker connection is retried once, except the one a worker waits on for tasks.
- [ADR 0102](https://github.com/openpickleball/backend/blob/main/docs/adr/0102-stable-409-codes-and-the-verification-request-form.md): Every conflict error has a stable code, and an organizer's admins can read their open verification request.
- [ADR 0129](https://github.com/openpickleball/backend/blob/main/docs/adr/0129-api-reference-page.md): The API reference page leads with the partner operations, and in production it can try only read requests.
- [ADR 0174](https://github.com/openpickleball/backend/blob/main/docs/adr/0174-finished-features-have-no-switch.md): The settings that held back seven finished features are gone, and what a feature must wait for, such as a policy, is now a step of the release.

## Accounts and security

- [ADR 0003](https://github.com/openpickleball/backend/blob/main/docs/adr/0003-email-identity-for-accounts.md): An account is identified by its email address, with no username.
- [ADR 0007](https://github.com/openpickleball/backend/blob/main/docs/adr/0007-append-only-audit-log.md): The audit log is append-only, and the database refuses to change or delete its rows.
- [ADR 0014](https://github.com/openpickleball/backend/blob/main/docs/adr/0014-headless-account-authentication.md): Accounts sign in by email through a headless API once the address is verified, and ADR 0151 adds sign-in with an outside account such as Google.
- [ADR 0033](https://github.com/openpickleball/backend/blob/main/docs/adr/0033-audit-access-changes-from-the-admin.md): When staff or the app changes who may act for an organizer or club, the audit log records the change and, in most cases, who made it.
- [ADR 0040](https://github.com/openpickleball/backend/blob/main/docs/adr/0040-security-headers-and-cookies.md): Backend responses carry a strict Content Security Policy, session cookies stay on one host, and ADR 0149 lets only the sites an application registered frame its cards of pilot ratings.
- [ADR 0043](https://github.com/openpickleball/backend/blob/main/docs/adr/0043-mfa-totp-and-recovery-codes.md): Players can add two-factor authentication with an authenticator app and recovery codes, and some roles must.
- [ADR 0045](https://github.com/openpickleball/backend/blob/main/docs/adr/0045-harden-the-admin.md): The staff admin needs two-factor authentication, which ADR 0158 lets a passkey provide once a setting allows it, and every change in it is audited.
- [ADR 0046](https://github.com/openpickleball/backend/blob/main/docs/adr/0046-encrypt-personal-data-fields.md): Personal details and two-factor secrets are encrypted in the database, and each staff look at a player's details is audited.
- [ADR 0047](https://github.com/openpickleball/backend/blob/main/docs/adr/0047-account-security-limits-and-sessions.md): Login attempts are limited, breached passwords are refused, sessions end, and a sign-in from a new device sends an email.
- [ADR 0056](https://github.com/openpickleball/backend/blob/main/docs/adr/0056-passkeys.md): Players can sign in with a passkey, which also counts as two-factor authentication.
- [ADR 0065](https://github.com/openpickleball/backend/blob/main/docs/adr/0065-outbound-http-client.md): Every request to a web address that a partner or organizer gives goes through one client that refuses private addresses, and ADR 0138 allows the partner's own machine in the sandbox.
- [ADR 0081](https://github.com/openpickleball/backend/blob/main/docs/adr/0081-tell-the-old-address-when-the-login-email-changes.md): When a login email changes, OPEN tells the old address.
- [ADR 0084](https://github.com/openpickleball/backend/blob/main/docs/adr/0084-reauthentication-before-changing-the-login-email.md): Changing the login email needs a recent check that it is really the player, and ADR 0105 makes that check two-factor for an account that has it.
- [ADR 0105](https://github.com/openpickleball/backend/blob/main/docs/adr/0105-two-factor-reauthentication-before-adding-a-login-email.md): An account with two-factor authentication must use it again before it changes its login email or its two-factor methods.
- [ADR 0151](https://github.com/openpickleball/backend/blob/main/docs/adr/0151-social-login-shared-setup.md): A player can sign up or sign in with an outside account such as Google, which reaches only the OPEN account it is connected to and never one with a matching email address, and each provider is off by default.
- [ADR 0158](https://github.com/openpickleball/backend/blob/main/docs/adr/0158-passkeys-in-the-admin.md): Staff can use a passkey as the two-factor step for the admin once a setting allows it, and it is off by default.

## Players and privacy

- [ADR 0002](https://github.com/openpickleball/backend/blob/main/docs/adr/0002-player-identity.md): Each player profile is created by its own account, so there are no unclaimed profiles.
- [ADR 0009](https://github.com/openpickleball/backend/blob/main/docs/adr/0009-personal-data.md): OPEN collects personal data only for a stated need, and lists every field with its purpose, its audience, and how long it is kept.
- [ADR 0017](https://github.com/openpickleball/backend/blob/main/docs/adr/0017-signup-age-screen.md): Players must be 13 or older, and signup refuses anyone younger.
- [ADR 0018](https://github.com/openpickleball/backend/blob/main/docs/adr/0018-player-search-by-display-name.md): Signed-in players can search for others by display name or by region and city, and a player can leave search, which also takes them off the member lists and rankings of clubs under ADRs 0173 and 0175.
- [ADR 0019](https://github.com/openpickleball/backend/blob/main/docs/adr/0019-gender-division-required-at-signup.md): Every new player gives a gender division, men's or women's, which the men's, women's, and mixed doubles stats use.
- [ADR 0020](https://github.com/openpickleball/backend/blob/main/docs/adr/0020-signup-age-check.md): The app checks a person's age before it asks for a name or a place.
- [ADR 0022](https://github.com/openpickleball/backend/blob/main/docs/adr/0022-name-and-place-at-signup.md): Signup asks for a first and last name, and a city and region are optional.
- [ADR 0023](https://github.com/openpickleball/backend/blob/main/docs/adr/0023-birth-and-division-set-once.md): A player cannot change their birth year and month or gender division after the profile is created.
- [ADR 0026](https://github.com/openpickleball/backend/blob/main/docs/adr/0026-legal-agreements-at-signup.md): Signup records which versions of the Terms of Service and Privacy Policy a person accepted.
- [ADR 0039](https://github.com/openpickleball/backend/blob/main/docs/adr/0039-signup-password-check.md): The app can check a password against the rules before the rest of signup.
- [ADR 0048](https://github.com/openpickleball/backend/blob/main/docs/adr/0048-account-deletion.md): Deleting an account removes its personal data and keeps the match ledger, with the player shown as deleted.
- [ADR 0051](https://github.com/openpickleball/backend/blob/main/docs/adr/0051-player-data-export.md): A player can download a copy of their data through an emailed link that works once.
- [ADR 0059](https://github.com/openpickleball/backend/blob/main/docs/adr/0059-moderator-removal-of-an-under-13-player.md): A moderator can remove the personal data of a player found to be under 13.
- [ADR 0062](https://github.com/openpickleball/backend/blob/main/docs/adr/0062-display-name-from-signup-names.md): The display name is built from the signup names, and an adult can choose between two forms of it.
- [ADR 0070](https://github.com/openpickleball/backend/blob/main/docs/adr/0070-derive-the-legal-name.md): This record derived a legal name from the first and last name, and ADR 0119 removed it.
- [ADR 0071](https://github.com/openpickleball/backend/blob/main/docs/adr/0071-player-profile-pictures.md): This record set out the options for profile pictures, and ADR 0107 settled them.
- [ADR 0080](https://github.com/openpickleball/backend/blob/main/docs/adr/0080-profile-age-group-and-gender-division.md): A profile can show an age and a gender division, each behind its own privacy setting, and ADR 0132 replaced the age bands with the age in years and one age group.
- [ADR 0082](https://github.com/openpickleball/backend/blob/main/docs/adr/0082-holding-an-account-until-it-accepts-new-agreement-versions.md): An account must accept new versions of the legal agreements to go on, but it can always export its data or leave.
- [ADR 0094](https://github.com/openpickleball/backend/blob/main/docs/adr/0094-keep-signup-details-until-the-player-exists.md): Signup details are kept until the player profile is made, and are deleted after a set time if it never is.
- [ADR 0097](https://github.com/openpickleball/backend/blob/main/docs/adr/0097-match-and-rating-history-visible-to-signed-in-players.md): Signed-in players can see the confirmed matches, rating history, and current singles and doubles ratings of every active player, but a club's match list under ADR 0176 leaves some matches out.
- [ADR 0098](https://github.com/openpickleball/backend/blob/main/docs/adr/0098-preview-own-profile-as-signed-in-players-see-it.md): A player can preview their own profile as other signed-in players see it.
- [ADR 0107](https://github.com/openpickleball/backend/blob/main/docs/adr/0107-profile-pictures-behind-a-setting.md): Adults can add a profile picture, ADR 0172 gives clubs one too, and since ADR 0174 no on/off setting holds pictures back.
- [ADR 0119](https://github.com/openpickleball/backend/blob/main/docs/adr/0119-no-derived-legal-name.md): OPEN stores a first and last name, and no separate legal name.
- [ADR 0132](https://github.com/openpickleball/backend/blob/main/docs/adr/0132-a-players-age-and-what-partners-see.md): A profile shows an adult's age in years and one age group, `50+`, and an app reads a player's age and gender division only if that player allows it.
- [ADR 0139](https://github.com/openpickleball/backend/blob/main/docs/adr/0139-deleted-and-inactive-player-labels.md): A player who deleted their account shows as "Deleted player", and one whose account staff turned off shows as "Inactive player".
- [ADR 0150](https://github.com/openpickleball/backend/blob/main/docs/adr/0150-no-external-ratings.md): OPEN takes no rating, reliability, or player ID from another rating system.
- [ADR 0153](https://github.com/openpickleball/backend/blob/main/docs/adr/0153-rules-for-community-stats.md): Charts about players count only adults who appear in rankings with a settled rating, a chart by age, gender division, or state also counts only those who show that detail, charts about matches count every match that counts, all of them hide small numbers and need sign-in, and ADRs 0164 and 0168 add to these rules.

## Matches and the ledger

- [ADR 0011](https://github.com/openpickleball/backend/blob/main/docs/adr/0011-duplicate-match-detection.md): Every submission is checked for duplicates, so that one match does not count twice, and ADR 0148 lets one sender say that two matches of the same teams on one day are two.
- [ADR 0012](https://github.com/openpickleball/backend/blob/main/docs/adr/0012-match-submission-permissions.md): Players submit matches they played in, and anyone else needs authority from a verified organizer or the approval in ADR 0128.
- [ADR 0013](https://github.com/openpickleball/backend/blob/main/docs/adr/0013-match-confirmation-and-changes.md): A match a player reports is confirmed by a player on each team, or by the same match that an organizer's member adds on its own, and a correction is a new record. Since ADR 0148, an application's match no longer confirms one.
- [ADR 0015](https://github.com/openpickleball/backend/blob/main/docs/adr/0015-first-party-match-endpoints.md): Players submit, read, confirm, and dispute their own matches through the app's API.
- [ADR 0029](https://github.com/openpickleball/backend/blob/main/docs/adr/0029-moderator-review-in-the-admin.md): Moderators work in the staff admin, since ADR 0034 they no longer settle single matches, and ADRs 0171 and 0172 let them act on clubs and their pictures.
- [ADR 0032](https://github.com/openpickleball/backend/blob/main/docs/adr/0032-submission-batches-and-bulk-void.md): Matches sent together are stored as a batch, a moderator can void a batch or a submitter's matches in bulk, and ADR 0154 lets an organizer void the matches of its own results file.
- [ADR 0034](https://github.com/openpickleball/backend/blob/main/docs/adr/0034-lowest-level-resolution.md): Players or the event's organizer settle disputes and possible duplicates, time ends the rest without counting a contested result, and ADR 0128 lets an app past its trial end a dispute on a match it sent without an organizer.
- [ADR 0035](https://github.com/openpickleball/backend/blob/main/docs/adr/0035-stored-match-type-and-event-changes.md): Each match stores its own match type, so a later change to its event does not alter it.
- [ADR 0036](https://github.com/openpickleball/backend/blob/main/docs/adr/0036-csv-results-files.md): A CSV results file records every valid row and reports the rest.
- [ADR 0049](https://github.com/openpickleball/backend/blob/main/docs/adr/0049-flag-unusual-submissions.md): Unusual submissions from trusted submitters get a flag that holds nothing, and moderators see only counts of them when they review an organizer.
- [ADR 0052](https://github.com/openpickleball/backend/blob/main/docs/adr/0052-plausibility-checks-event-dates-and-player-daily-matches.md): A match must be dated within its event, implausible activity is flagged, and ADR 0133 also refuses a match that is too old.
- [ADR 0053](https://github.com/openpickleball/backend/blob/main/docs/adr/0053-match-shows-event-organizer-and-club.md): A match shows its event and club, and shows its organizer only by OPEN Code, except in a club's match list under ADR 0176, which names the event only.
- [ADR 0072](https://github.com/openpickleball/backend/blob/main/docs/adr/0072-my-matches-state-filter.md): Players can filter their own matches by state, and since ADR 0100 each match has exactly one.
- [ADR 0100](https://github.com/openpickleball/backend/blob/main/docs/adr/0100-my-matches-filter-on-viewer-state.md): Each of a player's matches is listed under one state, seen from that player's side.
- [ADR 0125](https://github.com/openpickleball/backend/blob/main/docs/adr/0125-bulk-void-in-the-background.md): A bulk void by a moderator, or by an organizer under ADR 0154, runs in the background and continues where it stopped.
- [ADR 0126](https://github.com/openpickleball/backend/blob/main/docs/adr/0126-organizer-match-management.md): Members of a verified organizer can add, correct, and void matches in their events, ADR 0154 lets them void a whole results file at once, and the players are told.
- [ADR 0130](https://github.com/openpickleball/backend/blob/main/docs/adr/0130-organizer-members-change-matches-they-played-in.md): A member of a verified organizer can add, correct, and void matches they played in, unless a dispute on the match is open or was settled.
- [ADR 0131](https://github.com/openpickleball/backend/blob/main/docs/adr/0131-players-dispute-an-organizers-void.md): A player can dispute an organizer's void, and only a new match can bring the result back.
- [ADR 0133](https://github.com/openpickleball/backend/blob/main/docs/adr/0133-matches-older-than-30-days-are-refused.md): A match played more than 30 days before OPEN receives it is refused, whoever sends it.
- [ADR 0148](https://github.com/openpickleball/backend/blob/main/docs/adr/0148-repeat-matches-on-one-day.md): Two matches of the same teams on one day can both count when one sender says they are two, and a player's unconfirmed report usually no longer stops a trusted match.
- [ADR 0154](https://github.com/openpickleball/backend/blob/main/docs/adr/0154-organizers-void-a-results-upload.md): A member of an organizer can void the matches of one results file in one action, each under its own checks, and a player can dispute a void that did not settle an earlier dispute.
- [ADR 0155](https://github.com/openpickleball/backend/blob/main/docs/adr/0155-previewing-a-results-file.md): An organizer can check a results file and see what an upload would report at that moment, with nothing recorded.

## Ratings

- [ADR 0024](https://github.com/openpickleball/backend/blob/main/docs/adr/0024-engine-match-type-confirmers-and-rating-format.md): The backend tells the engine who confirmed each match, and stores the match's rating format with it.
- [ADR 0025](https://github.com/openpickleball/backend/blob/main/docs/adr/0025-rating-state-history-and-replay-provenance.md): Each rating, each change to it, and each replay is stored with the versions that produced it.
- [ADR 0027](https://github.com/openpickleball/backend/blob/main/docs/adr/0027-live-rating-updates-and-engine-snapshot.md): A confirmed match updates ratings without waiting for a replay, from a saved copy of the engine's state.
- [ADR 0028](https://github.com/openpickleball/backend/blob/main/docs/adr/0028-rating-replays-after-match-changes.md): A change to a counted match asks for a full replay, which rebuilds every rating from the ledger.
- [ADR 0031](https://github.com/openpickleball/backend/blob/main/docs/adr/0031-rating-lookup-and-history.md): Looking up ratings and rating history needs sign-in, ADR 0097 retired the setting that hid current ratings, and ADR 0149 lets an app that a player linked show their card of pilot ratings to visitors with no OPEN sign-in.
- [ADR 0058](https://github.com/openpickleball/backend/blob/main/docs/adr/0058-full-recompute-command.md): One command rebuilds every rating from the ledger, with a dry run that changes nothing.
- [ADR 0060](https://github.com/openpickleball/backend/blob/main/docs/adr/0060-scheduled-replays-for-reliability-decay.md): A scheduled replay lets reliability fall for players who stop playing.
- [ADR 0069](https://github.com/openpickleball/backend/blob/main/docs/adr/0069-public-rating-status.md): A public operation says whether rating updates are on time.
- [ADR 0073](https://github.com/openpickleball/backend/blob/main/docs/adr/0073-player-stats-and-the-match-behind-each-rating-change.md): Players can see their match stats, and a rating change can name the match behind it.
- [ADR 0074](https://github.com/openpickleball/backend/blob/main/docs/adr/0074-player-rankings.md): Signed-in players can see rankings by rating format and area, ADR 0103 limits them to singles and doubles, and ADR 0175 adds a ranking of each club's members.
- [ADR 0077](https://github.com/openpickleball/backend/blob/main/docs/adr/0077-leaving-rankings.md): Players can leave every ranking, club rankings under ADR 0175 included, or only the area rankings, and ADR 0103 retired the gender division rankings.
- [ADR 0078](https://github.com/openpickleball/backend/blob/main/docs/adr/0078-partner-records-and-head-to-head.md): Players can see their record with each doubles partner and against another player.
- [ADR 0079](https://github.com/openpickleball/backend/blob/main/docs/adr/0079-peak-ratings.md): Players and partners can see a player's highest pilot rating from the last 12 months and a lifetime high, both only from replays.
- [ADR 0095](https://github.com/openpickleball/backend/blob/main/docs/adr/0095-install-the-engine-from-pypi.md): The backend installs one exact engine version from PyPI.
- [ADR 0096](https://github.com/openpickleball/backend/blob/main/docs/adr/0096-engine-version-in-the-rating-status.md): The public rating status names the engine version in use.
- [ADR 0099](https://github.com/openpickleball/backend/blob/main/docs/adr/0099-self-reported-matches-count-toward-reliability-at-launch.md): This record let self-reported matches count toward reliability without a limit for a time, and ADR 0161 ended that.
- [ADR 0101](https://github.com/openpickleball/backend/blob/main/docs/adr/0101-rating-change-on-my-matches.md): A player's match list shows how each match changed their own rating, and ADR 0166 takes that change from the newest calculation.
- [ADR 0103](https://github.com/openpickleball/backend/blob/main/docs/adr/0103-singles-and-doubles-are-the-only-official-ratings.md): Only singles and overall doubles can become official OPEN ratings, and the other doubles formats are stats.
- [ADR 0106](https://github.com/openpickleball/backend/blob/main/docs/adr/0106-rating-change-on-a-single-match.md): A single match shows the signed-in player how it changed their own rating, and ADR 0166 adds the reason in words.
- [ADR 0108](https://github.com/openpickleball/backend/blob/main/docs/adr/0108-rating-lookup-cache.md): Rating lookups are cached, and the cache is cleared when a rating changes.
- [ADR 0109](https://github.com/openpickleball/backend/blob/main/docs/adr/0109-rating-percentiles.md): A singles or doubles rating can show its percentile among the players in rankings.
- [ADR 0110](https://github.com/openpickleball/backend/blob/main/docs/adr/0110-reliability-levels.md): Every rating carries one of three reliability levels, read from the engine's own values.
- [ADR 0140](https://github.com/openpickleball/backend/blob/main/docs/adr/0140-public-rating-card.md): This record let an adult turn on a public card of their pilot ratings that any website could frame, and ADR 0149 replaced it with a card for linked apps.
- [ADR 0141](https://github.com/openpickleball/backend/blob/main/docs/adr/0141-rating-card-script.md): A website can add the card of pilot ratings with one script and one tag, OPEN still hosts the card, and since ADR 0149 the tag takes a signed address in place of an OPEN Code.
- [ADR 0146](https://github.com/openpickleball/backend/blob/main/docs/adr/0146-match-prediction.md): A player can ask for the chance of winning a match they would play in, from pilot ratings they can already see, and since ADR 0174 no server setting holds it back.
- [ADR 0149](https://github.com/openpickleball/backend/blob/main/docs/adr/0149-rating-card-only-on-linked-apps.md): Browsers show the card of pilot ratings only on the registered sites of an app that the player linked and lets read ratings, players aged 13 to 17 included, and since ADR 0174 no server setting holds the card back.
- [ADR 0156](https://github.com/openpickleball/backend/blob/main/docs/adr/0156-rating-change-on-a-players-match-list.md): A player's match list shows every signed-in player how most matches changed that player's pilot rating, which can let others work out the gender divisions in a doubles match.
- [ADR 0160](https://github.com/openpickleball/backend/blob/main/docs/adr/0160-simulating-how-a-score-moves-a-rating.md): A player can ask how a score would change their own pilot rating, and since ADR 0174 no server setting holds it back.
- [ADR 0161](https://github.com/openpickleball/backend/blob/main/docs/adr/0161-adopt-engine-1-1-0.md): The backend moves to engine 1.1.0, which keeps reliability below 60 until a player has enough verified matches, and since ADR 0170 the backend pins 1.2.0, which keeps that rule.
- [ADR 0162](https://github.com/openpickleball/backend/blob/main/docs/adr/0162-store-what-the-engine-reports-for-each-match.md): The backend stores what the engine reports for each match, and a player can compare their own results with what the engine expected.
- [ADR 0163](https://github.com/openpickleball/backend/blob/main/docs/adr/0163-reliability-path-with-every-rating.md): A current pilot rating outside rankings can say what would raise its reliability, in the engine's own estimates.
- [ADR 0164](https://github.com/openpickleball/backend/blob/main/docs/adr/0164-live-prediction-results.md): Signed-in players can see how often the engine's predictions came true in OPEN's own matches, and how often the less likely team won, once there are enough matches.
- [ADR 0166](https://github.com/openpickleball/backend/blob/main/docs/adr/0166-explain-a-rating-change-from-the-newest-calculation.md): A match page explains in words, where it can, why the match changed the player's own pilot rating, from the newest calculation.
- [ADR 0167](https://github.com/openpickleball/backend/blob/main/docs/adr/0167-no-provisional-label-for-readers.md): The card of pilot ratings and the rating change email show the reliability level, and only the API and webhooks mark a rating that still waits for a replay, in the `provisional` field.
- [ADR 0168](https://github.com/openpickleball/backend/blob/main/docs/adr/0168-where-a-player-stands-in-their-group.md): A player can see, for themselves only, whether their pilot rating is in the top quarter, in the top half, or around or below the middle of their age group or gender division, from charts that are already published.
- [ADR 0170](https://github.com/openpickleball/backend/blob/main/docs/adr/0170-shown-ratings-never-below-2.md): No player sees a rating below 2.0: OPEN keeps the engine's real rating and sends a shown one, which differs only below 2.5.
- [ADR 0178](https://github.com/openpickleball/backend/blob/main/docs/adr/0178-load-parameter-set-v2.md): The backend loads parameter set `v2`, which changes the units and not the accuracy, and it never compares a `v1` rating with a `v2` one.

## Organizers and clubs

- [ADR 0021](https://github.com/openpickleball/backend/blob/main/docs/adr/0021-organizers-are-the-trusted-submitters.md): An organizer's results are trusted once a moderator verifies it and it finishes the trial in ADR 0064, and ADR 0128 adds approved apps as a second trusted submitter.
- [ADR 0037](https://github.com/openpickleball/backend/blob/main/docs/adr/0037-organizer-reports.md): Players can report a verified organizer to moderators by picking a fixed reason.
- [ADR 0050](https://github.com/openpickleball/backend/blob/main/docs/adr/0050-own-organizer-memberships.md): A signed-in player can list the organizers they act for.
- [ADR 0054](https://github.com/openpickleball/backend/blob/main/docs/adr/0054-organizer-self-service.md): Players can create an organizer, invite members, ask for verification, and close an organizer that is not in use, without staff help.
- [ADR 0055](https://github.com/openpickleball/backend/blob/main/docs/adr/0055-club-self-service.md): Players can create a club, invite admins, and choose which organizers may name it, and ADRs 0171, 0172, and 0173 add reports, a picture, and members.
- [ADR 0057](https://github.com/openpickleball/backend/blob/main/docs/adr/0057-organizer-and-club-admin-security.md): Changes to who may act for an organizer or club need a recent two-factor step, and the other admins are told.
- [ADR 0064](https://github.com/openpickleball/backend/blob/main/docs/adr/0064-organizer-and-application-vetting.md): Moderators vet every organizer and partner application, and a newly verified organizer starts with a trial.
- [ADR 0118](https://github.com/openpickleball/backend/blob/main/docs/adr/0118-organizer-application-grants-self-service.md): An admin of a verified organizer decides which approved applications may act for it.
- [ADR 0124](https://github.com/openpickleball/backend/blob/main/docs/adr/0124-public-organizer-listing.md): An organizer is listed publicly only after one of its adult admins turns the listing on.
- [ADR 0147](https://github.com/openpickleball/backend/blob/main/docs/adr/0147-club-events-list.md): Signed-in players can see the events that verified organizers run at a club with its consent, without the name or OPEN Code of the organizer, and ADR 0177 uses the same rule for the club's match list.
- [ADR 0171](https://github.com/openpickleball/backend/blob/main/docs/adr/0171-players-report-clubs-and-moderators-act-on-them.md): Players can report a club, and a moderator can rename it, take its page down, or put the page back.
- [ADR 0172](https://github.com/openpickleball/backend/blob/main/docs/adr/0172-a-club-has-a-picture.md): A club's admins can give it one picture, which signed-in players can see and report, and a moderator can remove.
- [ADR 0173](https://github.com/openpickleball/backend/blob/main/docs/adr/0173-players-join-clubs.md): Players can join clubs, and a club lists only the members who show their clubs and appear in player search.
- [ADR 0175](https://github.com/openpickleball/backend/blob/main/docs/adr/0175-a-club-ranks-its-members.md): A club ranks its members in singles and in doubles, and leaves out anyone who hides their clubs or has left rankings or player search.
- [ADR 0176](https://github.com/openpickleball/backend/blob/main/docs/adr/0176-a-club-lists-its-matches.md): A club lists the confirmed matches that name it, only when every player in them shows their clubs and is known to be 18 or older, and ADR 0177 adds matches from its events under the same rule.
- [ADR 0177](https://github.com/openpickleball/backend/blob/main/docs/adr/0177-a-clubs-match-list-has-its-events-matches.md): A club's match list also has the matches that name no club but belong to an event the club's page shows, under the same rule for the players as ADR 0176.

## Partners

- [ADR 0010](https://github.com/openpickleball/backend/blob/main/docs/adr/0010-partner-application-model.md): A partner application starts unapproved, and its secret is stored only as a hash.
- [ADR 0067](https://github.com/openpickleball/backend/blob/main/docs/adr/0067-partner-bearer-authentication.md): Partner operations accept only a valid token from an approved application with the right scopes.
- [ADR 0068](https://github.com/openpickleball/backend/blob/main/docs/adr/0068-client-credentials-scopes-and-token-lifetime.md): Partner applications get short-lived tokens, limited to the scopes they were approved for.
- [ADR 0083](https://github.com/openpickleball/backend/blob/main/docs/adr/0083-interim-platform-player-links.md): Organizers confirm which player a platform's own player ID means, and a player's own link under ADR 0115 comes first.
- [ADR 0085](https://github.com/openpickleball/backend/blob/main/docs/adr/0085-partner-match-submission-and-reads.md): An approved application submits matches and reads back the ones it sent.
- [ADR 0086](https://github.com/openpickleball/backend/blob/main/docs/adr/0086-partner-rating-reads.md): Partners read singles and doubles ratings, and an unavailable player looks the same as an unknown code.
- [ADR 0090](https://github.com/openpickleball/backend/blob/main/docs/adr/0090-partner-match-correction-and-void.md): A partner can correct or void only matches its own application sent.
- [ADR 0091](https://github.com/openpickleball/backend/blob/main/docs/adr/0091-partner-bulk-match-submission.md): Partners can send many matches in one request, and each passes or fails on its own.
- [ADR 0092](https://github.com/openpickleball/backend/blob/main/docs/adr/0092-partner-bulk-check.md): Partners can check a bulk request without recording anything.
- [ADR 0113](https://github.com/openpickleball/backend/blob/main/docs/adr/0113-partner-client-secret-rotation.md): Partners rotate their own client secret, and the old one keeps working for a short overlap.
- [ADR 0114](https://github.com/openpickleball/backend/blob/main/docs/adr/0114-where-the-partner-sandbox-runs.md): The partner sandbox runs on the partner's own computer with made-up data, and a hosted one is planned.
- [ADR 0115](https://github.com/openpickleball/backend/blob/main/docs/adr/0115-log-in-with-open.md): A player can link their OPEN profile to an approved app by signing in to OPEN and agreeing to what the app may read.
- [ADR 0116](https://github.com/openpickleball/backend/blob/main/docs/adr/0116-remembered-link-consent.md): OPEN remembers what a player allowed an app to read, and asks again when the app wants more.
- [ADR 0117](https://github.com/openpickleball/backend/blob/main/docs/adr/0117-player-removes-a-linked-app.md): A player can see the apps they linked and remove any of them.
- [ADR 0121](https://github.com/openpickleball/backend/blob/main/docs/adr/0121-partner-api-versioning-and-deprecation.md): From the first partner in production, a breaking change to the partner API needs notice, and every change goes in a changelog.
- [ADR 0123](https://github.com/openpickleball/backend/blob/main/docs/adr/0123-players-aged-13-to-17-in-partner-sharing.md): Partners see players aged 13 to 17 like adults, and those players keep their stricter privacy settings inside OPEN.
- [ADR 0128](https://github.com/openpickleball/backend/blob/main/docs/adr/0128-approved-apps-submit-matches-directly.md): An app that two moderators approve for it can send matches without an organizer, and its matches wait for the players or a moderator during a trial.
- [ADR 0142](https://github.com/openpickleball/backend/blob/main/docs/adr/0142-generated-partner-clients.md): OPEN publishes Python and TypeScript [clients](https://github.com/openpickleball/clients) for partners, generated from the signed API document of each backend release.
- [ADR 0159](https://github.com/openpickleball/backend/blob/main/docs/adr/0159-mcp-server-access-home-and-license.md): This is a proposal for a read-only server that lets a player's AI assistant read OPEN as that player, and nothing in it is built yet.

## Webhooks

- [ADR 0134](https://github.com/openpickleball/backend/blob/main/docs/adr/0134-webhook-endpoint-registration.md): Partners register the addresses where they want to hear about changes, and OPEN checks each address and encrypts it and its signing secret.
- [ADR 0135](https://github.com/openpickleball/backend/blob/main/docs/adr/0135-webhook-events-outbox.md): Each event is stored together with the change it reports, and never says more than the application could read through the API, and under ADR 0178 a rating event leaves out the old rating when it comes from another parameter set.
- [ADR 0136](https://github.com/openpickleball/backend/blob/main/docs/adr/0136-signed-webhook-delivery.md): OPEN signs every event, and tries again for a limited time when the partner's server does not answer.
- [ADR 0137](https://github.com/openpickleball/backend/blob/main/docs/adr/0137-failing-webhook-endpoints-are-turned-off.md): OPEN turns off an endpoint that keeps failing and emails the application's owner, and the partner can turn it on again.
- [ADR 0138](https://github.com/openpickleball/backend/blob/main/docs/adr/0138-webhook-test-events-in-the-sandbox.md): Partners can send themselves test events with made-up data, only in the sandbox.

## Email and notices

- [ADR 0016](https://github.com/openpickleball/backend/blob/main/docs/adr/0016-email-outbox.md): Every email is stored first and sent by a background worker, which retries a failed send.
- [ADR 0041](https://github.com/openpickleball/backend/blob/main/docs/adr/0041-recorded-match-notices.md): Players are told when a trusted submitter records a match they played in, so they can dispute it.
- [ADR 0044](https://github.com/openpickleball/backend/blob/main/docs/adr/0044-email-branding.md): Emails carry one hosted logo image, the same for every reader, and no tracking pixel.
- [ADR 0075](https://github.com/openpickleball/backend/blob/main/docs/adr/0075-in-app-notifications-and-web-push.md): Match notices also appear in the app, and players can turn on push notifications.
- [ADR 0104](https://github.com/openpickleball/backend/blob/main/docs/adr/0104-email-logo-kept-out-of-logs-and-optional-backend-url.md): OPEN's own logs record nothing about who loads the logo in an email.
- [ADR 0127](https://github.com/openpickleball/backend/blob/main/docs/adr/0127-notice-digest-and-daily-email-budget.md): Match notices are grouped into a digest, and all email counts against a daily budget.
- [ADR 0145](https://github.com/openpickleball/backend/blob/main/docs/adr/0145-rating-change-emails.md): A player can get at most one email a day about changes to their pilot ratings, ADR 0167 took a label out of it, since ADR 0174 no server setting holds it back, and under ADR 0178 it leaves out the old rating when that comes from another parameter set.

## Operations

- [ADR 0042](https://github.com/openpickleball/backend/blob/main/docs/adr/0042-health-probes-from-the-platform.md): The hosting platform can reach the two health checks directly, and every other request keeps the normal rules.
- [ADR 0066](https://github.com/openpickleball/backend/blob/main/docs/adr/0066-staff-operations-page.md): Staff have a read-only page that shows whether background work is running, and ADR 0165 adds charts and history to it.
- [ADR 0076](https://github.com/openpickleball/backend/blob/main/docs/adr/0076-structured-logs-and-worker-heartbeat.md): Logs are structured and scrubbed of emails, tokens, and IP addresses, a heartbeat shows that the workers run, and ADR 0169 adds a check of each scheduled job.
- [ADR 0087](https://github.com/openpickleball/backend/blob/main/docs/adr/0087-database-users-and-data-store-tls.md): The app connects to its database with limited rights, and connections to the data stores use TLS.
- [ADR 0088](https://github.com/openpickleball/backend/blob/main/docs/adr/0088-readiness-query-bound-and-app-platform-alerts.md): The readiness check cannot wait forever on a slow database query, and alert rules on the hosting platform watch for failed deploys, restarts, and high load.
- [ADR 0089](https://github.com/openpickleball/backend/blob/main/docs/adr/0089-off-platform-backups-pull-model.md): A second, encrypted backup is designed to run from an account that production cannot reach, and it is not running yet.
- [ADR 0111](https://github.com/openpickleball/backend/blob/main/docs/adr/0111-slsa-provenance-for-release-assets.md): This record chose a separate generator to sign release files, and ADR 0120 replaced it.
- [ADR 0112](https://github.com/openpickleball/backend/blob/main/docs/adr/0112-public-status-page-and-internal-monitoring.md): The public status page shows how each public service is doing, and detailed monitoring is for maintainers only.
- [ADR 0120](https://github.com/openpickleball/backend/blob/main/docs/adr/0120-github-attestations-for-release-assets.md): Release files carry a signed GitHub attestation, so anyone can check where they were built.
- [ADR 0143](https://github.com/openpickleball/backend/blob/main/docs/adr/0143-public-network-stats.md): Anyone can read rounded totals for the whole network, and a count under 10 is hidden.
- [ADR 0144](https://github.com/openpickleball/backend/blob/main/docs/adr/0144-de-identified-engine-dataset.md): Approved volunteers may tune the engine on copies of the counted matches with names and OPEN Codes removed, and must delete each copy within 90 days.
- [ADR 0152](https://github.com/openpickleball/backend/blob/main/docs/adr/0152-pilot-reset-recreates-the-database.md): This record planned to erase everything recorded before the pilot, but that reset was cancelled on December 28, 2026, so accounts and matches stay ([backend#711](https://github.com/openpickleball/backend/issues/711#issuecomment-8168372685)).
- [ADR 0157](https://github.com/openpickleball/backend/blob/main/docs/adr/0157-evaluation-export.md): The maintainer may keep private files of counted matches, with OPEN Codes and real dates, to check how well ratings predict results, and no export may run yet.
- [ADR 0165](https://github.com/openpickleball/backend/blob/main/docs/adr/0165-what-the-operations-dashboard-measures-keeps-and-shows.md): A staff dashboard measures services with totals only and nothing about a person, and its overview, its stored history, and its page on background tasks are built, while most other charts are planned.
- [ADR 0169](https://github.com/openpickleball/backend/blob/main/docs/adr/0169-open-reports-its-own-late-scheduled-jobs.md): OPEN checks its own scheduled jobs and reports one that is late or keeps failing, and only the workers' heartbeat checks in with an outside monitor.
