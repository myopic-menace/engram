# Engram on a Linux laptop

Engram on a laptop is the same Android app, running in Waydroid. It has no processor-specific code, so one APK fits every laptop.

## Install

**DiscoveryOS**

1. Add Android in Ground Control, under Change your apps, if it isn't there yet.
2. Download `Engram-<version>.apk` from this repo's Releases and double-click it.
3. In Ground Control › Android, switch Engram on in your app list, and leave "Apps in their own windows" on.

**Any other Linux with Waydroid**

```
waydroid app install Engram-<version>.apk
waydroid prop set persist.waydroid.multi_windows true
waydroid session stop
```

Start Waydroid again and open Engram from the app menu.

**Updates:** install the newer APK the same way, over the old one. Progress stays. Don't uninstall first, because that deletes it.

## Decks, courses and backups

Android can't see the laptop's files until a folder is shared.

- **DiscoveryOS:** Ground Control › Android › Share a folder, for example Downloads. In Engram: Library › + › Import, then open Computer › Downloads in the file picker.
- **Elsewhere:** copy the file into `~/.local/share/waydroid/data/media/0/Download/` (this needs `sudo`).

To move progress from a phone: Settings › Export backup on the phone, then Settings › Restore backup on the laptop. Restoring replaces what is on the laptop. The two don't stay in step by themselves.

## Keys

Press `?` in Engram for this list.

| Key | What it does |
| --- | --- |
| Space or Enter | Main button, or flip the card |
| 1 to 9 | Pick an answer or a tile |
| Backspace | Take the last tile back |
| T, F | True, false |
| ← → | On a card: Not yet, Got it. In a lesson: back, and on from a page you read |
| Esc | Back |
| Ctrl 1 to 4 | Today, Library, Review, Stats |
| / | Search, on pages that have it |
| ↑ ↓ Page Up Page Down Home End | Scroll |
| Ctrl Enter | Save or go on while typing |
| Ctrl +, Ctrl −, Ctrl 0 | Lesson text size |
| F11 | Full screen (Waydroid's own) |

## For whoever changes the app

- **Never use `(hover)` or `(pointer)` media queries.** With a touchscreen, Android makes touch the main pointer. Without one, the WebView still says "no hover", because Waydroid's mouse is not an external device. `js/keys.js` puts `mouse` on `<html>` while a real mouse is in use, so style with `.mouse …`.
- **`:focus-visible` can't tell a clicked button from one reached with Tab** once a key is pressed. `keys.js` keeps track itself (`reached`).
- A window can stay open for days without being hidden, so `visibilitychange` never comes. `E.clock` brings the new day.
- Closing a window can end the app at once. `onPause` calls `Engram.leaving()`, which saves the state and the place in a lesson.
- The first window size and the smallest one are in the manifest's `<layout>`.
- Waydroid's default scale is 180 dpi, so a 1366 px wide screen is about 1214 px to the page.
- Windows 1160 px and wider keep pages in a centered 1120 px column. It is padding on `.view` (end of `app.css`), so the scrollbar and the picture on Today still reach the edges.
- Without a usable graphics chip Android draws with the processor, and `E.lite` drops the blur.
