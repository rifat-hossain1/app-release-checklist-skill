# Known store issues

Problem, cause, fix that worked, where seen. Newest at the bottom of each table.

## iOS

| # | Problem | Cause | Fix | Seen |
|---|---|---|---|---|
| I1 | ITMS-90683: missing `NSLocationAlwaysAndWhenInUseUsageDescription` | A location plugin links the "always" API | Add the purpose string, new build | GulfCommute 2026-11-07 |
| I2 | ITMS-91064 "invalid tracking information", Invalid Binary right after submitting | App manifest had `NSPrivacyTracking = true` with no tracking domains; TN3181 says true needs a non-empty list (the email states the rule backwards). Removing only the empty array did not fix it | Remove both `NSPrivacyTracking` and `NSPrivacyTrackingDomains`; declare ad tracking per data type (Device ID) and in App Privacy | GulfCommute 2026-11-08 |
| I3 | `flutter build ipa` export fails: "No Accounts", "No profiles" | API key can't use Xcode cloud signing | Manual signing: App Store profile for the bundle ID on the Apple Distribution cert, export plist (`app-store-connect`, `manual`, destination `upload`), `xcodebuild -exportArchive` with `-authenticationKey*` flags | GulfCommute |
| I4 | Xcode Run button greyed out | Pod scheme or build-only destination selected, or `.xcodeproj` opened | Open `Runner.xcworkspace`, pick the app/flavor scheme and a specific simulator | GulfCommute |
| I5 | Xcode build: `'Flutter/Flutter.h' file not found` in a plugin pod | Xcode 27 module verifier | Podfile post_install: `ENABLE_MODULE_VERIFIER = 'NO'` for pod targets, `pod install`; run `flutter build ios --config-only` first | GulfCommute 2026-11-08 |
| I6 | IAP review screenshot shows no price in the simulator | No store in the simulator | `.storekit` file attached in the scheme (Run, Options), run from Xcode | GulfCommute |
| I7 | IAP "draft" and "ready" at once; can't submit it alone | First IAP must ship with an app version | Put version and IAP in one review submission | GulfCommute |
| I8 | Version "already present in another review submission" | Rejected submission still owns it | Resolve the rejected item and resubmit that submission, or cancel it first | GulfCommute |
| I9 | Screenshots refused | Alpha channel or wrong size | Flatten; use exact sizes (see checklist) | GulfCommute |
| I10 | API 403 `PLA_NOT_ACCEPTED` | New license agreement pending | Account Holder accepts it in App Store Connect | GulfCommute |
| I11 | Duplicate-app risk (4.3) | Similar older apps on the same account | Review notes explain the difference; distinct listing | GulfCommute |
| I12 | No Simulator window | Xcode 27.2 install lacks `Simulator.app` | Run from Xcode or test via TestFlight | 2026-11-08 |

## Android

| # | Problem | Cause | Fix | Seen |
|---|---|---|---|---|
| A1 | `inappproducts` API 403 "migrate to the new publishing API" | Old API closed | Use `monetization.onetimeproducts`, convert prices, activate the purchase option | GulfCommute |
| A2 | Only draft releases accepted | App never published | Upload as draft to internal testing, roll out in the console | GulfCommute |
| A3 | Screenshots refused | Ratio over 2:1 | Crop to 1080 x 2160 | GulfCommute |
| A4 | Feature graphic problems | Raw AI art (size, alpha, small text, false claims) | 1024 x 500 flat PNG, text overlaid, claims checked | GulfCommute |
| A5 | Release build crashed at launch | R8 removed a needed class | Run the release APK on a phone before every upload | GulfCommute 2026-11-02 |
| A6 | Caller name and notification in screenshots | Phone not silenced | Do Not Disturb on; check and delete shots with personal data | GulfCommute |
| A7 | Map blank in the live Play build | Play app-signing SHA-1 missing from the Maps key | Get the SHA-1 (Play Console App integrity, or `apksigner verify --print-certs` on the Play-signed APK) and add it to the Maps key without dropping other apps' entries; no new build needed | GulfCommute 2026-11-08 |
