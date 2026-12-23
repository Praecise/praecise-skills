---
name: android-development
description: "Use when building, changing, testing or shipping an Android app with Kotlin, Java, Jetpack Compose or Gradle: a build.gradle, AndroidManifest.xml or .kt file is involved, or the person asks for an app for Android phones, tablets, foldables, watches, TVs or cars."
---

# Android

## Before writing

- Read the version catalogue (`gradle/libs.versions.toml`), the module's build file and the manifest for `minSdk`, `targetSdk`, Kotlin, the Android Gradle Plugin and Compose. They must agree with each other; do not raise one alone.
- Always use the project's wrapper, `./gradlew`. Follow the modules and patterns there. Do not turn XML screens into Compose as part of another task.
- Check an API against the version in the project. Guard what is newer than `minSdk`.

## Build it natively

- Compose with Material 3 for new screens, themed to the product: its default purple is a template. Take colours, type and shapes from the theme.
- Lay out by window size class, not by device: phone, tablet, foldable and split screen are the same code. Draw edge to edge and handle the insets, keyboard included.
- Support predictive back. Touch targets are at least 48 dp. Text is in `sp`, and words are in resources.
- Every image and custom control has a content description or is marked as decoration. Try TalkBack and the largest font.

## State and life cycle

- The screen shows state and sends events; a `ViewModel` holds the state as a `StateFlow`, collected with `collectAsStateWithLifecycle()`.
- The system can stop your process at any time. Keep small state in `SavedStateHandle` and real data in storage. Test it with "Don't keep activities" and by rotating.
- Coroutines run in a scope that ends with its owner. No `GlobalScope`. Slow work never runs on the main thread.
- Work that must finish belongs to WorkManager. A foreground service needs a declared type and a real reason.
- Compose: stable keys in lazy lists, no reading of fast-changing state high in the tree, measure before tuning.

## Data and safety

- Room or DataStore for data, with a tested migration for each schema change. Keys that must stay on the device go in the Android Keystore. Nothing secret belongs in the APK: anyone can open it.
- Ask for the fewest permissions, at the moment of need, and work without them. Prefer the photo picker and other system pickers to broad storage access.
- `exported` is false unless another app must reach it, and then check every input. Treat deep links and intents as untrusted. Keep cleartext traffic off.

## Build and test

```sh
./gradlew :app:assembleDebug :app:testDebugUnitTest :app:lintDebug
```

Unit tests for logic, Compose tests for a screen's behaviour, a few end-to-end on an emulator. Then install it, use it and look at it: `adb exec-out screencap -p > screen.png`, in light, dark and large text, and `adb logcat` for what it says.

## Shipping

Build an app bundle with R8 on, and **test that build**: shrinking breaks reflection and serialisation that debug never shows. Add a baseline profile for start-up. Google Play sets a minimum target level each year; check the current one. The signing key and the Play account are the person's: ask before using either, and never commit a keystore.
