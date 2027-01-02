# Plan: Match the privacy page to Privacy Policy version 32 (issue #49)

Risk tier: Low. Two sentences of prose change, on two pages. No code, schema, or behavior changes, and a wrong claim is cheap to fix.

Domain skills: none applicable. This is Markdown. The Django, django-ninja, allauth, Celery, FastAPI, React, React Native, Expo, Brevo, and frontend design skills do not apply.

This finishes the last open item of the issue. #64 and #65 did the rest. openpickleball/frontend#986 merged on 2027-01-02, and https://openpb.org/privacy/ now serves "Version 32, Effective February 6, 2027".

## Acceptance criteria

1. The opening of `docs/privacy.md` says that what the page says about the policy matches version 32, which takes effect on February 6, 2027.
2. The opening names no difference that version 32 no longer has.
3. Every other sentence on the site that says what the policy says is true of version 32.
4. No page in `docs/` names version 31.
5. The full gate passes. No emojis and no em dashes.

## Files that change

- `docs/privacy.md`, second paragraph: replace everything from "What it says about the policy matches version 31" to the end of the paragraph with "What it says about the policy matches version 32, which takes effect on February 6, 2027."
- `docs/glossary.md`, "Pilot Rating": "The backend's records and API and the Privacy Policy call it a demonstration rating" becomes "The backend's records and API call it a demonstration rating". The issue does not name this one. It has the same cause: version 32 says "pilot ratings" and never "demonstration".

## Order of work

1. Edit both pages.
2. Run the gate, then read both paragraphs in the built site.

## Risks

- Dropping a difference that still exists. Each one was checked against the live text, below.
- A merge publishes dev.openpb.org at once. The policy is already live, so nothing has to wait.

## Proof

No new test. A test that pins "version 32" would only repeat the sentence, and could not tell whether it is true. `tests/test_pilot_wording.py` already fails if the reset comes back. The proof is this comparison with the live policy, read on 2027-01-02:

| What the page said about version 31 | Version 32 | Result |
| --- | --- | --- |
| It still describes a reset before the pilot | "Earlier versions of this policy said that we would erase all accounts and matches once, before OPEN's pilot opens. We won't do that any more" | No longer a difference: remove |
| It covers only a home club | "You can join up to 10 clubs and name one as your home club" | No longer a difference: remove |
| Players aged 13 to 17 can show their home club | "before they turn 18 they can't show their clubs" | No longer a difference: remove |
| The next version describes club members, rankings, match lists, and pictures | It does, under "Your clubs" and "Club pictures" | True of version 32, and the page's Clubs section describes them: remove |

The other sentences on the page that cite the policy, and what version 32 says:

- It describes the rating card: yes, "Your rating card on partner websites".
- It says who can add a picture and who can see it: yes, "Profile pictures".
- It says that OPEN shares no player data with partners today: yes, "we share no player data with any today".
- It describes an app reading an age and a gender division, for players aged 13 to 17 too: yes, "Your age and gender division".
- It says that the partner API treats players aged 13 to 17 the same way as adults: yes, "apps will see the same things about them as about adults".

Searches: `grep -rn "version 31" docs` finds nothing after the change, and the live policy's text has no "demonstration".

A live drive is not needed: the strict build covers the change.
