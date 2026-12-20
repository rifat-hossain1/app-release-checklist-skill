# App Release Checklist — Mobile Release Skill (Flutter, Google Play & App Store)

An agent skill (Claude Code / Gemini Antigravity / compatible agent tools) that runs a thorough pre-submission release checklist and known-rejection lookup for mobile apps shipping to **Google Play** and the **Apple App Store**.

It verifies build config, versioning, AdMob Next-Gen SDK & preloading rules, UMP/ATT consent ordering, rating prompts, store links, R8 shrinking, native splash screens, store policy compliance, and iOS privacy manifests (catching Apple `ITMS-91064` tracking violations before you submit).

## What it checks

| Area | Examples |
|---|---|
| Both platforms | Live Play Console & App Store Connect version check before bumping `<name>+<build>`, tests/analysis, store policy compliance (Google Play & App Store guidelines), fast native splash screen, real-device release testing, clean screenshots, localized release notes, review notes |
| AdMob & consent | `google_mobile_ads` version, UMP -> iOS ATT -> Ads SDK launch order, Android Next-Gen SDK (`USE_NEXT_GEN_SDK=true`), official full-screen preloader APIs (`InterstitialAdPreloader`, `RewardedAdPreloader`, `AppOpenAdPreloader`), frequency caps, `app-ads.txt` |
| Store links, ratings & ATT | Platform-matched Rate / More apps links (never Play links in iOS), iOS ATT + contextual runtime permission prompts (`NSUserTrackingUsageDescription`, location, notifications), 3-action in-app review prompt pattern |
| Android | Release AAB flags, R8 minification & resource shrinking (`isMinifyEnabled`, `isShrinkResources`), real-device `adb logcat` crash check, internal testing pre-launch report, Maps SHA-1s, target SDK, 100% production rollout, screenshot/feature graphic specs |
| iOS | `Info.plist` purpose strings, `ITSAppUsesNonExemptEncryption`, `SKAdNetwork` IDs, `scripts/check_privacy_manifest.py` on `.xcarchive`/`.app`/`.ipa`, distribution cert validity, TestFlight check, App Privacy answers, first IAP bundled with version, Guideline 4.3 notes, screenshot sizes |

## Included files

- `app-release-checklist/SKILL.md`: skill instructions and workflow
- `app-release-checklist/references/checklist.md`: complete pre-submission checklist
- `app-release-checklist/references/issues.md`: known Google Play & App Store rejection log (cause + proven fix)
- `app-release-checklist/references/apps.md`: example app registry and typical Play Data Safety / Apple App Privacy answers (customize for your own apps)
- `app-release-checklist/scripts/check_privacy_manifest.py`: standalone Python script checking every `PrivacyInfo.xcprivacy` inside an `.xcarchive`, `.app`, or `.ipa` against Apple TN3181 tracking rules (`ITMS-91064`)

## Install

```bash
git clone https://github.com/rifat-hossain1/app-release-checklist-skill.git
cp -r app-release-checklist-skill/app-release-checklist ~/.claude/skills/
# or for Gemini / shared agent skills:
cp -r app-release-checklist-skill/app-release-checklist ~/.agents/skills/
```

Then ask your agent before any store release:

> Run the app-release-checklist on this app before we submit to Google Play and the App Store.

> Apple sent ITMS-91064 Invalid Binary. Check the known issues log and inspect our archive.

### Run the iOS Privacy Manifest checker standalone

```bash
python3 app-release-checklist/scripts/check_privacy_manifest.py build/ios/archive/Runner.xcarchive
```

Requires only the Python 3 standard library. Exits `0` if clean, `1` on a TN3181 violation.

## Customizing for your apps

Edit `references/apps.md` to list your own Android package names, iOS bundle IDs, and release docs (never put API keys, passwords, or private tokens in these files). Update `references/issues.md` and `references/checklist.md` whenever you solve a new store rejection so you never hit it twice.
