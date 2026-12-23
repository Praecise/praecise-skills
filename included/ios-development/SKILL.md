---
name: ios-development
description: "Use when building, changing, testing or shipping an app for iPhone, iPad, Mac, Apple Watch, Apple TV or Vision Pro with Swift, SwiftUI, UIKit or Xcode: an .xcodeproj, Package.swift or .swift file is involved, or the person asks for an Apple app."
---

# Apple platforms

## Before writing

- Find the project, scheme, deployment target and Swift language mode first: `xcodebuild -list` and the project settings. They decide which APIs exist and how strict concurrency is.
- Follow what is there. Do not move UIKit to SwiftUI, or change the architecture, as part of another task.
- Check an API against the SDK that is installed. Guard anything newer than the deployment target with `if #available`, and give the older system something that works.

## Build it natively

- Start from system components: navigation stacks and split views, lists, sheets, menus, toolbars. They bring the platform's look, Dynamic Type, VoiceOver, keyboard and right-to-left with them. Build your own only where the design truly differs.
- Follow the Human Interface Guidelines for where things go. An iPad or Mac app is not a stretched phone.
- Use text styles, not point sizes; semantic colours, not fixed ones; SF Symbols for icons. Targets are at least 44 points.
- Every image and custom control has an accessibility label. Try the largest text size and VoiceOver.

## State and concurrency

- One owner for each piece of state. Views are values: keep work out of `body`, and use `@Observable` models where the target allows.
- UI on the main actor. Tie async work to the view with `.task` so that it is cancelled when the view goes. Treat a concurrency warning as a data race to fix, not to silence with `@unchecked Sendable`.
- Name capture lists in long-lived closures.

## Data, privacy and money

- Tokens go in the Keychain, never `UserDefaults`. Keys that must not leave the device go in the Secure Enclave. Nothing secret belongs in the app bundle: anyone can open it.
- Ask for a permission at the moment it is needed, with a purpose string that says why. The app still works when the answer is no.
- Keep `PrivacyInfo.xcprivacy` and the App Store privacy answers true to what the code does, SDKs included.
- Digital goods normally go through StoreKit. Check the current App Review Guidelines before choosing another way; they differ by country.

## Build and test

Build one scheme for one named simulator and show only the errors:

```sh
xcodebuild -scheme <S> -destination 'platform=iOS Simulator,name=<an installed device>' build 2>&1 | grep -E 'error:|BUILD'
```

List devices with `xcrun simctl list devices available`. Test logic with Swift Testing or XCTest, and the one or two paths that matter with UI tests. Then run the app, take a screenshot (`xcrun simctl io booted screenshot`) and look at it in light, dark and large text.

## Shipping

Signing, certificates, uploads and notarization act for the person's company: ask first, and never handle their password. Raise the build number for each upload. TestFlight before release. A simulator does not show real speed, camera, push or in-app purchase; say what still needs a device.
