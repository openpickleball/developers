# Security

Found a security problem? Email [security@openpb.org](mailto:security@openpb.org), or open the Security tab of the affected repository on GitHub and choose "Report a vulnerability". Please do not open a public issue.

The [security policy](https://github.com/openpickleball/.github/blob/main/SECURITY.md) covers what is in scope, how fast we aim to answer and fix, when a problem is made public, and how we treat good-faith research. The API also serves a [security.txt](https://api.openpb.org/.well-known/security.txt) file.

This page describes the code on each repository's `main`. The live service can be a release behind. Where something is planned or turned off, the page says so.

## Signing in

Players sign in with an email address and a password, and must verify the address first ([ADR 0014](https://github.com/openpickleball/backend/blob/main/docs/adr/0014-headless-account-authentication.md)). The backend stores only a salted hash of the password. It also ([ADR 0047](https://github.com/openpickleball/backend/blob/main/docs/adr/0047-account-security-limits-and-sessions.md)):

- refuses a password found in a known breach
- limits how often anyone can try to sign in, sign up, or reset a password
- ends a session after a set time, or sooner if it is not used
- emails the player when someone signs in from a new device

The breach check sends an outside service only the first five characters of the password's SHA-1 hash, never the password.

On `main`, in no release yet, a player can also sign up or sign in with Google ([ADR 0151](https://github.com/openpickleball/backend/blob/main/docs/adr/0151-social-login-shared-setup.md)). This is off by default in the code, and the production settings on `main` turn it on. A Google sign-in reaches only to the OPEN account that their Google account is already connected to. It never finds an account by a matching email address.

Players can add two-factor authentication with an authenticator app and recovery codes ([ADR 0043](https://github.com/openpickleball/backend/blob/main/docs/adr/0043-mfa-totp-and-recovery-codes.md)), or use a passkey ([ADR 0056](https://github.com/openpickleball/backend/blob/main/docs/adr/0056-passkeys.md)). Two-factor authentication is required for:

- staff and moderators
- owners of an approved partner application
- anyone who acts for a verified organizer
- anyone who acts as an admin of an organizer or a club

A change to who may act for an organizer or club also needs a recent two-factor step, and the other admins get an email about it ([ADR 0057](https://github.com/openpickleball/backend/blob/main/docs/adr/0057-organizer-and-club-admin-security.md)).

## Partner access

Partner applications use OAuth 2.0. An application gets a token with client credentials only after moderators approve it for production ([ADR 0010](https://github.com/openpickleball/backend/blob/main/docs/adr/0010-partner-application-model.md), [ADR 0064](https://github.com/openpickleball/backend/blob/main/docs/adr/0064-organizer-and-application-vetting.md)). Every partner operation checks the token, the application's approval, and the scopes ([ADR 0067](https://github.com/openpickleball/backend/blob/main/docs/adr/0067-partner-bearer-authentication.md)). Tokens are short-lived, carry only the scopes the application was approved for, and are stored hashed, as client secrets are ([ADR 0068](https://github.com/openpickleball/backend/blob/main/docs/adr/0068-client-credentials-scopes-and-token-lifetime.md)). A partner can rotate its own secret ([ADR 0113](https://github.com/openpickleball/backend/blob/main/docs/adr/0113-partner-client-secret-rotation.md)).

With Log in with OPEN, a player links their OPEN profile to an app. The app uses the authorization code flow with PKCE, and the player signs in to OPEN and agrees to what the app may read ([ADR 0115](https://github.com/openpickleball/backend/blob/main/docs/adr/0115-log-in-with-open.md)). The player can remove the app later, which ends its access ([ADR 0117](https://github.com/openpickleball/backend/blob/main/docs/adr/0117-player-removes-a-linked-app.md)).

## Staff access

The staff admin needs two-factor authentication to sign in, and a recent two-factor step before any change. Every change is recorded in the audit log ([ADR 0045](https://github.com/openpickleball/backend/blob/main/docs/adr/0045-harden-the-admin.md)). Staff see a player's encrypted details only by asking to reveal them, and each reveal is recorded too ([ADR 0046](https://github.com/openpickleball/backend/blob/main/docs/adr/0046-encrypt-personal-data-fields.md)).

## Encrypted fields

The database stores these encrypted, with keys kept outside it:

- first and last name, birth year and month, and gender division ([ADR 0046](https://github.com/openpickleball/backend/blob/main/docs/adr/0046-encrypt-personal-data-fields.md))
- the authenticator app secret and the seed for recovery codes ([ADR 0046](https://github.com/openpickleball/backend/blob/main/docs/adr/0046-encrypt-personal-data-fields.md))
- a player's data export, until it is downloaded or expires ([ADR 0051](https://github.com/openpickleball/backend/blob/main/docs/adr/0051-player-data-export.md))
- the address and keys that a browser gives for push notifications ([ADR 0075](https://github.com/openpickleball/backend/blob/main/docs/adr/0075-in-app-notifications-and-web-push.md))
- a partner's webhook address and signing secret ([ADR 0134](https://github.com/openpickleball/backend/blob/main/docs/adr/0134-webhook-endpoint-registration.md))

Some fields are not encrypted one by one. Login has to look up the email address. The display name, city, and region are details that other players may see. The copies of signup details or a new authenticator secret that a session holds for a while are not encrypted either.

Connections to the database and to the cache use TLS ([ADR 0087](https://github.com/openpickleball/backend/blob/main/docs/adr/0087-database-users-and-data-store-tls.md)).

## Audit log

The audit log records sensitive actions: changes to matches, ratings, roles, and two-factor methods, and staff access to personal data. Code can add a row, but not change or delete one, and a database trigger refuses changes as well ([ADR 0007](https://github.com/openpickleball/backend/blob/main/docs/adr/0007-append-only-audit-log.md)). When a personal field changes, the log names the field and never its value.

The trigger has a limit. Someone who controls the database as its owner or as a superuser could turn it off. The running app connects as neither, and its database user can only read and add audit rows ([ADR 0087](https://github.com/openpickleball/backend/blob/main/docs/adr/0087-database-users-and-data-store-tls.md)).

## Browser and network defenses

These protections cover the backend's own responses ([ADR 0040](https://github.com/openpickleball/backend/blob/main/docs/adr/0040-security-headers-and-cookies.md)):

- A Content Security Policy limits scripts, styles, and connections to the backend's own origin, and allows no inline script.
- No other site can put a backend page in a frame, except the rating card. On `main`, in no release yet, only the websites that the card's application registered may frame it ([ADR 0149](https://github.com/openpickleball/backend/blob/main/docs/adr/0149-rating-card-only-on-linked-apps.md)). In the latest release, any site may frame the older card ([ADR 0140](https://github.com/openpickleball/backend/blob/main/docs/adr/0140-public-rating-card.md)). Both cards show demonstration ratings, and have no form, script, or sign-in to misuse.
- Session cookies use the `__Host-` prefix, so the browser sends them only to the host that set them.

The web app is a separate static site with its own policy.

When the backend calls a web address that a partner or an organizer gave it, the request goes through one client. That client accepts only HTTPS and refuses private and internal addresses ([ADR 0065](https://github.com/openpickleball/backend/blob/main/docs/adr/0065-outbound-http-client.md)). There is one exception. In the partner sandbox, which runs on the partner's own computer, a webhook may reach that computer over plain HTTP ([ADR 0138](https://github.com/openpickleball/backend/blob/main/docs/adr/0138-webhook-test-events-in-the-sandbox.md)).

## Supply chain

The backend's checks are listed in its [contributing guide](https://github.com/openpickleball/backend/blob/main/CONTRIBUTING.md#supply-chain-checks):

- Packages install only from the lock file, which holds a hash for each one.
- Every GitHub Action is pinned to a full commit.
- pip-audit checks every locked package for known vulnerabilities, on each pull request and every week.
- gitleaks scans the whole git history for secrets.
- Dependabot proposes updates every week.
- The release workflow signs a GitHub attestation for the OpenAPI document it attaches to a release, so anyone can check where it was built ([ADR 0120](https://github.com/openpickleball/backend/blob/main/docs/adr/0120-github-attestations-for-release-assets.md)).

OpenSSF Scorecard also reviews the repository's security practices every week, in [its own workflow](https://github.com/openpickleball/backend/blob/main/.github/workflows/scorecard.yml).

## Security-sensitive areas

Some parts of OPEN decide whether a rating can be trusted. We treat a way around any of them as a security bug, so please report one privately.

| Area | What it defends against | Decision |
| --- | --- | --- |
| Score confirmation | A player reports a result that the other team never agreed to. | [ADR 0013](https://github.com/openpickleball/backend/blob/main/docs/adr/0013-match-confirmation-and-changes.md), [ADR 0034](https://github.com/openpickleball/backend/blob/main/docs/adr/0034-lowest-level-resolution.md) |
| Organizer verification | Someone poses as an organizer to send results that count. | [ADR 0021](https://github.com/openpickleball/backend/blob/main/docs/adr/0021-organizers-are-the-trusted-submitters.md), [ADR 0064](https://github.com/openpickleball/backend/blob/main/docs/adr/0064-organizer-and-application-vetting.md) |
| Duplicate detection | One match counts more than once, by mistake or on purpose. | [ADR 0011](https://github.com/openpickleball/backend/blob/main/docs/adr/0011-duplicate-match-detection.md) |
| Identity linking | Matches or ratings are tied to the wrong person. | [ADR 0083](https://github.com/openpickleball/backend/blob/main/docs/adr/0083-interim-platform-player-links.md), [ADR 0115](https://github.com/openpickleball/backend/blob/main/docs/adr/0115-log-in-with-open.md) |
| Changing another player's rating | Someone moves a rating in any way other than a match that counts. | [ADR 0012](https://github.com/openpickleball/backend/blob/main/docs/adr/0012-match-submission-permissions.md), [ADR 0028](https://github.com/openpickleball/backend/blob/main/docs/adr/0028-rating-replays-after-match-changes.md) |

The exact limits behind these defenses are left out of this page on purpose.

## Known gaps

The [threat model](https://github.com/openpickleball/.github/blob/main/docs/security/threat-model.md) lists what OPEN protects, the attacks we expect, the controls in place, and the gaps we know about. Parts of it were written before the pilot and are out of date.
