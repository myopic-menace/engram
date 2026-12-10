# Engram

Offline Duolingo/Brilliant-style learning app for any skill (package `com.ev.engram`): one .zip per course, FSRS spaced repetition, streaks, productivity score, rewards and collection, daily quests, language courses with text-to-speech and hanzi writing, KaTeX maths and chemistry, a widget and reminders. Native WebView shell around an HTML/JS app.

**Latest release: 2.11.0 (versionCode 15).** Complete source.

Layout: `src/` Android shell; `assets/web/js/` the app (`logic.js`, `player.js`, `lang.js`, `rewards.js`, `goals.js` and more); `course-src/` built-in course sources; `test/`; `tools/` (`setup-toolchain.sh`, `preview.py` preview server). KaTeX is not included: `npm pack katex`, then copy `dist/katex.min.js`, `dist/contrib/mhchem.min.js` and `fonts/*.woff2` into `assets/sdk/katex/`. Course authoring: [`ENGRAM-COURSE-GUIDE.md`](ENGRAM-COURSE-GUIDE.md) and `docs/`.

## Build

`tools/setup-toolchain.sh`, restore the key to `/root/engram-keys/` (`engram.p12` and `pass.txt`), then `VERSION=2.11.0 CODE=15 ./build.sh`.

## Signing key

Not in this repository, on purpose. Every release must be signed with the same key to install over the previous one and keep data. The key and its password are kept in the Apps project files on claude.ai (knowledge/claude/: `engram-signing-key.md`). Build scripts read the password from a file or `KEY_PASS`; none is stored here.

## Building

Gradle-free, no Android SDK. Set up the toolchain described in [`docs/android-build-toolchain.md`](docs/android-build-toolchain.md) (dx, zipalign, android.jar, aapt2, apksig, all from GitHub/PyPI), restore the key, then run the build script as shown above. Conventions shared by all of Ev's apps (target device, versioning, look) are in [`docs/app-conventions.md`](docs/app-conventions.md); the default palette is in [`docs/noctilucent-zen-palette.md`](docs/noctilucent-zen-palette.md).

Target: Pixel 10 on GrapheneOS, sideloaded APK.

## Releasing (Obtainium)

Installs and updates come from this repo's GitHub Releases, which Obtainium watches (add the app in Obtainium with this repo's URL).

1. Bump the version in `AndroidManifest.xml` (`versionCode` must go up).
2. Build and sign with the same key as every earlier release (see Signing key). A different key can't install over the old app.
3. Commit the APK as `releases/Engram-<version>.apk`, with optional notes in `releases/notes-<version>.md`, along with the source changes. Move the previous APK to `archive/` or delete it.
4. Push to `main`. `.github/workflows/release.yml` creates release `v<version>` with the APK attached, and Obtainium offers the update.
