# Release checklist

Skip lines that don't apply to the app.

## Both platforms

- Tests and analysis pass.
- Check the live version and build number published on Google Play Console and App Store Connect first, then set `version: <name>+<build>` higher than both; never reuse a build number, even after a failed upload.
- SDK added, removed or updated: redo Play Data safety, Apple App Privacy and the iOS privacy manifest.
- Store policy compliance: obey all current Google Play Developer Program Policies (Data safety, Ads, User Data, Payments, Metadata/Impersonation, Target Audience) and Apple App Store Review Guidelines (Safety, Performance, Business/IAP, Design/4.3, Legal/Privacy/ATT).
- Splash screen: fast, clean native splash screen (Android 12+ SplashScreen API and iOS LaunchScreen, e.g. `flutter_native_splash`) with crisp branding, no white/black flash, and no artificial delay.
- Release build run on a real device before upload.
- Screenshots: current app, no ads, no dialogs, no personal notifications or calls, no debug banner, no alpha channel.
- Listing, screenshots and graphics claim nothing the app can't do; no "free", "best", "#1", prices or third-party trademarks.
- Release notes in every listing language.
- Review notes explain how to reach every feature, including the in-app purchase.

## AdMob

- `google_mobile_ads` 9.0.0 or newer (9.2.0 known good). Re-check Google's guides before trusting versions.
- Order at launch: UMP consent, then iOS ATT prompt, then the ads SDK. Ad-free (Pro) users get neither ads nor ATT.
- Google test units in debug, real units in release. Frequency caps in remote config.
- Android uses the Next-Gen SDK:
  - `--dart-define=USE_NEXT_GEN_SDK=true` on every Android run and build (README, IDE configs, CI, release scripts); release builds fail without it.
  - With mediation, exclude the `com.google.android.gms` ads modules.
  - Native ad factories import `io.flutter.plugins.googlemobileads.NativeAdFactory`; layouts use `com.google.android.libraries.ads.mobile.sdk.nativead.NativeAdView`.
- iOS stays on the current SDK.
- Full-screen ads only through the preloading API (`InterstitialAdPreloader`, `RewardedAdPreloader`, `AppOpenAdPreloader`), never a hand-made cache:
  - `start(preloadId:, preloadConfiguration: PreloadConfiguration(adUnitId:, bufferSize: 2), callback:)` once per ad unit, after `canRequestAds` and `MobileAds.instance.initialize()`.
  - `pollAd` only when showing, then `show()`.
  - `PreloadCallback` events for analytics only; no `start` or `pollAd` inside them.
  - Max 6 preloaded ads app-wide; `destroyAll` when ads stop (for example after a Pro purchase).
  - Banners and native ads load where they show.
- No interstitial at launch, in the first session or on a tab change.
- AdChoices and "report ad" on every format; `app-ads.txt` live on the developer site in both listings.

## Store links, rating prompt, ATT

- "Rate" and "More apps" links match the platform: Android opens Play (`https://play.google.com/store/apps/details?id=<package>`, `https://play.google.com/store/apps/dev?id=<developerId>`), iOS opens the App Store (`https://apps.apple.com/app/id<appStoreId>`, developer page). Hide "Rate" on iOS until there's an App Store ID. Never a Play link in an iOS build.
- iOS ATT and permission prompts (Apple guidelines): `NSUserTrackingUsageDescription` set; `requestTrackingAuthorization()` called after UMP and before the ads SDK; request runtime permissions (location, notifications, etc.) only in context with clear `Info.plist` purpose strings; app works cleanly if tracking or permissions are declined.
- Rating prompt (the Dhaka Bus Route pattern, which gets many 5-star ratings): count successful actions (search with results, fare check); on the 3rd, call `InAppReview.instance.requestReview()` once (`isAvailable()` first, errors ignored), store a flag so it never repeats. No custom pre-dialog. Never at launch, mid-task or right after an interstitial.

## Android

- Release AAB built with all required flags (Next-Gen flag above) and R8 shrinking/compression enabled (`isMinifyEnabled = true`, `isShrinkResources = true` in release build config).
- Release APK installed on a phone and `adb logcat` checked for `FATAL` (R8 shrinks only release builds).
- Upload to internal testing first; check the pre-launch report for crashes, ANRs or major issues before promoting; test the purchase with a license tester.
- Google Maps: upload-key SHA-1 and Play app-signing SHA-1 both on the Maps Android key.
- Target SDK meets Play's current requirement.
- Production release at 100% rollout from the start (once internal testing pre-launch report and real-device check pass).
- Screenshots at most 2:1 (crop 1080 x 2400 to 1080 x 2160); feature graphic exactly 1024 x 500, no alpha.

## iOS

- `Info.plist` purpose string for every permission a plugin links; for location include `NSLocationAlwaysAndWhenInUseUsageDescription`.
- `ITSAppUsesNonExemptEncryption` set; SKAdNetwork IDs match Google's current list.
- `scripts/check_privacy_manifest.py` passes on the release archive.
- Apple Distribution certificate valid (current one expires 2027-01-24).
- TestFlight build tested on a real iPhone: consent, ATT, ads, sandbox purchase and restore, permission prompts.
- App Privacy answers match the app and are published.
- Review contact details and notes filled in.
- A first in-app purchase is in the same review submission as the app version.
- Similar apps on the same account: review notes say what's different (guideline 4.3).
- Screenshots: iPhone 6.9" 1320 x 2868, iPad 13" 2064 x 2752, no alpha.
- After submitting, watch 5 minutes: a binary problem shows as Invalid Binary plus an ITMS email.
