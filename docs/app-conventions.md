# App conventions

Rules that apply to every app in this project.

## Target and delivery
- Device: Pixel 10 running the latest GrapheneOS.
- Deliver a directly downloadable signed APK. No GitHub or other accounts for him to set up.
- Every release is signed with the same key so it installs over the previous one and keeps data. Never ship the keystore in a source zip.
- Send source code as a zip only when he asks.
- Test as far as possible without a device (decompiled-bytecode checks, JVM tests, Playwright). Say plainly when something could not be run on a phone.

## Look and feel
- Look: Duskfall 2.0 (Dec 2026, replaces every earlier look, 1.1 included): one dark palette, Dusk Fade backdrop, soft raised cards with 22 px corners, an Outline Glass tab bar, Jost, uppercase tracked headings, the mint-periwinkle-lilac gradient only for main actions, key numbers, active markers and data, Glide motion.
- Duskfall 2.1 (Dec 22 2026, Ev's picks from the One look lab) sits on top of 2.0: one card everywhere (frost fill, 1 px line of white at 13%, raised shadow, 22 px corners, 20 px inside; blur only over Today's art), the tab bar is that same card, pill buttons, mint 12.5 px titles, light white numbers, lists as rows in one card with thin lines. The notebook is a reading page and keeps its 2.0 look. The widget draws no background when the launcher sets the widget option `duskfall_glass` (Prism draws the shared glass card), otherwise a solid #0E1424 card. Widget words are bitmaps drawn in WidgetProvider (words, streakRow) with the text as contentDescription: a launcher inflates widget layouts with a restricted context that refuses res/font, so a TextView there never shows Jost. tools/widget-shots draws with a restricted context for the same reason. The layer is "Duskfall 2.1 (2.15)" at the end of `assets/web/app.css`.
- Exceptions are named per app (Nona uses Aurora Alloy).
- Bundled fonts are fine (Ev, Dec 15 2026); Jost ships with the app. Keep the app footprint small.
- No auto-generated matching wallpapers or time-of-day color shifts (Prism).

## Working style
- Give suggestions as a numbered list so he can reply with numbers.
- He often approves several ideas per round.
- Keep replies short. After a build: version, how it installs, what changed.
- He reports bugs briefly ("it crashed", "not lined up"); diagnose the root cause without a clarifying round.

## Versioning
- Semantic-ish: major for redesigns or big feature sets, minor for features, patch for fixes.
- A release should install over the previous one and keep progress and data.
