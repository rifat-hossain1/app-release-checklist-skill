---
name: app-release-checklist
description: The owner's pre-submission checklist and known-rejection log for all their mobile apps (Flutter, Google Play, App Store). Use it before any store upload, submission or release, whenever a store email or rejection arrives (ITMS-xxxxx, Invalid Binary, Play policy or pre-launch issues), and when a release problem gets solved and should be recorded. Also use it for "is this app ready to submit?", "release checklist", "pre-submission check", or questions about AdMob Next-Gen/preloading, ATT or UMP consent order, rating prompts, store links, iOS privacy manifests, signing or store screenshots in these apps.
---

# App release checklist

- `references/checklist.md`: what every release must satisfy.
- `references/issues.md`: past store problems and the fix that worked.
- `references/apps.md`: per-app IDs and typical store form answers.
- `scripts/check_privacy_manifest.py`: iOS privacy manifest tracking check.

## Check a release

1. Find the app in `references/apps.md` (ask to add a row if it's missing).
2. Go through `references/checklist.md`. Verify each line in the code or build output yourself
   (grep, read config, run commands) instead of asking the owner; ask only for console-only facts.
3. For iOS, run `python3 scripts/check_privacy_manifest.py <path to .xcarchive or .app>` on the
   release archive. Apple rejects violations as Invalid Binary only after submission.
4. Report one table: item, status (pass / fail / n.a. / needs owner), evidence (file:line or
   output), fix. Put rejection risks first.

## A store email or rejection arrives

Look it up in `references/issues.md` first; the fix may already be known. Apple's wording can
mislead (ITMS-91064 states its rule backwards), so check the cited technote before changing code.

## After a fix is proven

Tell the owner, then add a row to `references/issues.md` (problem, cause, fix, app and date) and a
line to `references/checklist.md` that would have caught it. Keep entries app-general and short.

## Rules

- Never write keys, passwords or key contents into these files.
- Uploads, submissions, listing or price changes, rollouts and cloud key changes need the owner's
  OK each time; the checklist doesn't authorise them.
- Plain text, no em or en dashes.
