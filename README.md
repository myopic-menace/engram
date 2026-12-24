# Engram

Offline Duolingo/Brilliant-style learning app for any skill (package `com.ev.engram`): one .zip per course, FSRS spaced repetition, streaks, productivity score, rewards and collection, daily quests, language courses with text-to-speech and hanzi writing, KaTeX maths and chemistry, a widget and reminders. Native WebView shell around an HTML/JS app.

**Latest release: 2.34.0 (versionCode 49).** Complete source.

Layout: `src/` Android shell; `assets/web/js/` the app (`logic.js`, `player.js`, `lang.js`, `rewards.js`, `goals.js` and more); `course-src/` built-in course sources; `test/`; `tools/` (`toolchain.sh` pinned toolchain, `preview.py` preview server, `frames/` draws every frame of a course's pictures for checking, `mathcourse/` the sources of the Mathematics course, `physicscourse/` the sources of the Physics course, `skillscourse/` the sources of the hands-on courses). KaTeX 0.19.1 (MIT) is vendored in `assets/sdk/katex/` (the .woff/.ttf fallbacks are stripped from `katex.min.css`, since only .woff2 ships); `build.sh` refuses to build without it. Course authoring: [`ENGRAM-COURSE-GUIDE.md`](ENGRAM-COURSE-GUIDE.md) and `docs/`.

## Build

`TC=/root/tc tools/toolchain.sh` (pinned downloads), restore the key to `/root/engram-keys/` (`engram.p12` and `pass.txt`, or point `ENGRAM_KEYS` at another folder), then `./build.sh` (version from `VERSION`/`CODE` at its top).

## Signing key

Not in this repository, on purpose. Every release must be signed with the same key to install over the previous one and keep data. The key and its password are kept in the Apps project files on claude.ai (knowledge/claude/: `engram-signing-key.md`). Build scripts read the password from a file or `KEY_PASS`; none is stored here.

## Building

Gradle-free, no Android SDK. Set up the toolchain described in [`docs/android-build-toolchain.md`](docs/android-build-toolchain.md) (dx, zipalign, android.jar, aapt2, apksig, all from GitHub/PyPI), restore the key, then run the build script as shown above. Conventions shared by all of Ev's apps (target device, versioning, look) are in [`docs/app-conventions.md`](docs/app-conventions.md); the look is Duskfall 2.1 (Ev's design standard, Dec 2026; the layer at the end of `assets/web/app.css`, Jost in `assets/sdk/fonts/` and `res/font/` under the SIL OFL). `tools/widget-shots/shots.sh` draws the home-screen widget and its picker preview to PNGs without a phone; redraw `res/drawable-nodpi/widget_preview.png` from it whenever the widget layout changes.

Target: Pixel 10 on GrapheneOS, sideloaded APK.

## Before a release

`test/before-release.sh [part ...]` looks at every screen, sheet, picture and widget at several sizes, compares every number on made-up lives with gaps, tries what happens around the app (a full phone, a damaged save, files, midnight) and what each setting does, and plays the flows. "Publish release" runs all of it (`.github/workflows/checks.yml`) beside the robot and publishes nothing unless everything passes. A new screen or setting belongs in these checks.

On a Linux laptop the same APK runs in Waydroid: see [`docs/engram-on-a-laptop.md`](docs/engram-on-a-laptop.md) (installing, windows, keys, files, and what to know when changing the app). `python3 test/e2e_laptop.py` checks it.

## Releasing (Obtainium)

Installs and updates come from this repo's GitHub Releases, which Obtainium watches (add the app in Obtainium with this repo's URL).

1. Bump `VERSION` and `CODE` near the top of `build.sh` (`CODE` must go up; it overrides the manifest).
2. Build and sign with the same key as every earlier release (see Signing key). A different key can't install over the old app.
3. Commit the APK as `releases/Engram-<version>.apk`, with optional notes in `releases/notes-<version>.md`, along with the source changes. Move the previous APK to `archive/` or delete it.
4. Push to `main`. `.github/workflows/release.yml` creates release `v<version>` with the APK attached, and Obtainium offers the update.

### Releasing from GitHub (no key on your computer)

GitHub can build and sign a release itself, so any assistant (Claude, ChatGPT/Codex) or a person can ship from the repository alone:

1. Bump `VERSION` and `CODE` near the top of `build.sh`, add `releases/notes-<version>.md`, and push to `main`.
2. Run **Actions > Build and sign release > Run workflow** on `main`. It sets up the toolchain (`tools/toolchain.sh`, pinned downloads), restores the key from the repository secrets `ENGRAM_KEYSTORE_B64` and `ENGRAM_KEYSTORE_PASSWORD`, runs `build.sh` (which refuses any key but the pinned one), commits `releases/Engram-<version>.apk` in place of the previous APK, and starts the publish workflow.
3. Tick **dry run** to only build and sign, with nothing committed or published.

The secrets hold the same saved key as above. If they are missing the workflow stops; never replace them with a new key.
