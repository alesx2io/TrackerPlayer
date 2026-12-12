<div align="center">

# 🎧 Tracker Player

**Ye Player for Android and iOS** — an unofficial, open-source music player for the community-run Ye tracker ([yetracker.cc](https://yetracker.cc)).

[![Release](https://img.shields.io/github/v/release/alesx2io/TrackerPlayer?label=release&style=flat-square)](https://github.com/alesx2io/TrackerPlayer/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/alesx2io/TrackerPlayer/total?style=flat-square)](https://github.com/alesx2io/TrackerPlayer/releases)
[![License: GPL v3](https://img.shields.io/badge/license-GPLv3-blue?style=flat-square)](LICENSE)
![Android](https://img.shields.io/badge/Android-Jetpack%20Compose-3DDC84?style=flat-square&logo=android&logoColor=white)
![iOS](https://img.shields.io/badge/iOS-SwiftUI-000000?style=flat-square&logo=apple&logoColor=white)

[⬇️ Download](#-download) · [✨ Features](#-features) · [📸 Screenshots](#-screenshots) · [🛠️ Build](#%EF%B8%8F-build-from-source) · [⚖️ Disclaimer](#%EF%B8%8F-disclaimer)

<p>
  <img src="docs/screenshots/android-tracker.jpg" width="23%" alt="Android: Tracker">
  <img src="docs/screenshots/android-player.jpg" width="23%" alt="Android: player">
  <img src="docs/screenshots/ios-era.jpg" width="23%" alt="iOS: era">
  <img src="docs/screenshots/ios-player.jpg" width="23%" alt="iOS: player">
</p>
<sub>🤖 Android on the left · 🍎 iOS on the right</sub>

</div>

---

## ⬇️ Download

| Platform | File | Notes |
|---|---|---|
| 🤖 **Android** | `TrackerPlayer-android-<version>.apk` | Open it on your phone and allow the install |
| 🍎 **iOS** | `TrackerPlayer-ios-<version>.ipa` | App, widgets, Share extension, Siri |

### 📲 iOS: SideStore / AltStore source

Add the Ye Player source and get every iOS update right inside SideStore or AltStore:

```
https://raw.githubusercontent.com/alesx2io/TrackerPlayer/main/altstore/source.json
```

- **SideStore** › *Sources* › **+** › paste the link
- **AltStore** › *Browse* › *Sources* › **+** › paste the link
- or from Ye Player itself: *Settings › Updates › Add to SideStore / AltStore*

### 🔄 Updates

- 🤖 **Android** — *Settings › Updates*: **Automatic** (downloads and installs by itself), **Ask when I open the app**, or **Manual** with *Check for updates*. Everything happens inside the app.
- 🍎 **iOS** — *Settings › Updates*: *Check for updates*, and a toggle to be told about new versions when the app opens. The IPA opens straight from the app, or update from the SideStore/AltStore source.

👉 Everything is in **[Releases](https://github.com/alesx2io/TrackerPlayer/releases/latest)**, with SHA-256 checksums.

> [!TIP]
> **iOS**: the app is not on the App Store. Sign and install the `.ipa` with AltStore, SideStore, Sideloadly or your own certificate, and keep the **App Groups** entitlement — the widgets need it to receive data from the app.

---

## ✨ Features

### 🗂️ The whole tracker in your pocket
- 🔒 **Every section** — Unreleased, ⭐ Best Of, ⏱ Recent, 📀 Released, ✨ Special, 🏆 Grails and the rest — plus 🖼 Art, 📋 Tracklists, 💰 Groupbuys and 🎙 Samples
- 💿 **Eras as albums**, with the real cover art, notes, file and leak dates, quality and length of every version
- 🎞️ Videos and images linked in the tracker open right in the app
- 🔗 **Open or share the original file page** of any song

### 🔍 Find anything
- Search the whole library, or inside an era, a playlist, your liked songs or your downloads
- 🎛️ **Filters** you can combine: ⬇️ downloaded, sections, type (OG File, Full, Tagged, Partial, Snippet…) and quality (Lossless, CD Quality, HQ…)

### 🎶 Listen your way
- ⬇️ **Offline downloads** with multi-select and "delete all"
- ➕ **Add to playlist** from song rows, the player and your downloads
- 🎨 Player with **custom buttons**, progress bar styles, speed, sleep timer and lyrics
- 💬 **Discord status** — "Listening to Ye Player" with the official Discord sign-in, fully customizable

### 📱 Native on both platforms
| | 🤖 Android | 🍎 iOS |
|---|---|---|
| Built on | [PixelPlayer](https://github.com/PixelPlayerHQ/PixelPlayerOSS) | [Cosmos Music Player](https://github.com/clquwu/Cosmos-Music-Player) |
| Design | Material 3 Expressive, Material You colors | Liquid Glass with adjustable intensity |
| Extras | 120 Hz animations, edge-to-edge player | 🧩 Apple Music style widgets with working controls (artwork or full cover), CarPlay |

---

## 📸 Screenshots

### 🤖 Android

| **Tracker** | **Era** | **Versions** | **Player** |
|---|---|---|---|
| <img src="docs/screenshots/android-tracker.jpg" width="200" alt="Tracker"> | <img src="docs/screenshots/android-era.jpg" width="200" alt="Era"> | <img src="docs/screenshots/android-songs.jpg" width="200" alt="Versions"> | <img src="docs/screenshots/android-player.jpg" width="200" alt="Player"> |

| **Song notes & original file** | **Sections in Search** | **Search filters** |
|---|---|---|
| <img src="docs/screenshots/android-version-info.jpg" width="200" alt="Song notes & original file"> | <img src="docs/screenshots/android-sections.jpg" width="200" alt="Sections in Search"> | <img src="docs/screenshots/android-search-filters.jpg" width="200" alt="Search filters"> |

### 🍎 iOS

| **Tracker** | **Era** | **Versions** | **Player** |
|---|---|---|---|
| <img src="docs/screenshots/ios-tracker.jpg" width="200" alt="Tracker"> | <img src="docs/screenshots/ios-era.jpg" width="200" alt="Era"> | <img src="docs/screenshots/ios-songs.jpg" width="200" alt="Versions"> | <img src="docs/screenshots/ios-player.jpg" width="200" alt="Player"> |

| **Add to playlist** | **Search filters** |
|---|---|
| <img src="docs/screenshots/ios-playlist-sheet.jpg" width="200" alt="Add to playlist"> | <img src="docs/screenshots/ios-search-filters.jpg" width="200" alt="Search filters"> |

#### 🧩 Widgets

<img src="docs/screenshots/ios-widgets.jpg" width="640" alt="iOS widgets: medium and small">

---

## 🛠️ Build from source

```bash
git clone --recursive https://github.com/alesx2io/TrackerPlayer.git
```

| Folder | Project | How to build |
|---|---|---|
| [`android/`](https://github.com/alesx2io/TrackerPlayer-Android) | Gradle · JDK 17 · Android SDK 36 | `./gradlew :app:assembleDebug` — release builds read the signing key from a local `keystore.properties` that is not in the repo |
| [`ios/`](https://github.com/alesx2io/TrackerPlayer-iOS) | Xcode | Open `Cosmos Music Player.xcodeproj` and build the **Cosmos Music Player** scheme |

Both apps live in their own repositories, kept as real GitHub forks so the history and credits of the original projects stay intact. This repository ties them together and hosts the releases.

---

## ⚖️ Disclaimer

> [!IMPORTANT]
> This is an **unofficial fan project**. It is not affiliated with, endorsed or sponsored by Ye, his labels, or yetracker.cc. **No audio, artwork or lyrics are hosted in these repositories**: the apps only read what the tracker makes publicly available. All trademarks belong to their owners.

## 🙏 Credits

- 🤖 [**PixelPlayer**](https://github.com/PixelPlayerHQ/PixelPlayerOSS) by PixelPlayerHQ and contributors
- 🍎 [**Cosmos Music Player**](https://github.com/clquwu/Cosmos-Music-Player) by clquwu and contributors
- 📚 [**yetracker.cc**](https://yetracker.cc) and its community for the tracker data

## 📄 License

Tracker Player is released under the **[GNU General Public License v3.0](LICENSE)**, like the projects it is built on.
