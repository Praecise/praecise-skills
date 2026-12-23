---
name: mobile-development
description: "Use when building one app for both iPhone and Android with React Native, Expo, Flutter or Kotlin Multiplatform, or when choosing between a cross-platform and a native app."
---

# One app for iPhone and Android

For work inside a native project, use the `ios-development` or `android-development` skill.

## Choosing

Recommend one, with the reason. Expo with React Native suits a team that writes React and an app made of screens, lists and forms. Flutter suits a strongly custom look drawn the same everywhere. Kotlin Multiplatform shares logic beneath native screens. Fully native suits an app whose value is the platform: widgets, watch, camera, audio, 3D, or the best feel. An existing codebase outweighs all of these.

## Before writing

Read the version of the framework, whether native folders are kept or generated, and the navigation and state libraries in use. In Expo, install with `npx expo install` so that versions match, and use a config plugin instead of editing generated native files. Check a library supports the installed architecture and both systems before adding it.

## Make it feel at home on both

- Each system has its own back gesture, navigation, dates, pickers, sheets and typography. Follow them; one design forced on both feels foreign on each.
- Respect safe areas, the keyboard, font scaling, dark mode, reduced motion and right to left.
- Give everything a role and a label, and try VoiceOver and TalkBack.

## Smooth

Keep animation and gestures off the JavaScript thread. Use a virtualised list with stable keys, and images at the size shown. Measure a **release** build on a modest Android phone: debug builds and new iPhones hide problems.

## Offline and safe

Assume the network goes away mid-action: show what is saved, queue what is not, and say which. Tokens go in the Keychain and Keystore through a secure storage library, never plain storage. Everything in the bundle is public. Check links that open the app as untrusted input. An over-the-air update must match the native build it lands on, and must stay within the stores' rules.

## Finish

Run on both systems, every time: a change tested on one is half tested. Take a screenshot of each and look at them. Test the release build before saying it is ready, and say what still needs a real device: push, purchases, camera, background work.
