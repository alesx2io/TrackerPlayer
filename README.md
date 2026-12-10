# Tracker Player

**Ye Player** for Android and iOS: an unofficial music player for the community-run Ye tracker ([yetracker.cc](https://yetracker.cc)).

Browse every section and era of the tracker, stream songs, search with filters (downloaded, section, type, quality), download for offline listening, build playlists, and show what you are listening to on Discord. Both apps are forks of existing open-source players, kept as real GitHub forks so their history and credits stay intact.

| | Android | iOS |
|---|---|---|
| Source | [TrackerPlayer-Android](https://github.com/alesx2io/TrackerPlayer-Android) | [TrackerPlayer-iOS](https://github.com/alesx2io/TrackerPlayer-iOS) |
| Based on | [PixelPlayer](https://github.com/PixelPlayerHQ/PixelPlayerOSS) | [Cosmos Music Player](https://github.com/clquwu/Cosmos-Music-Player) |
| Download | `.apk` in [Releases](https://github.com/alesx2io/TrackerPlayer/releases) | `.ipa` in [Releases](https://github.com/alesx2io/TrackerPlayer/releases) |

## Install

**Android** — download the `.apk` from the latest release and open it (allow installing from your browser or file manager the first time).

**iOS** — the `.ipa` is not on the App Store: sign and install it with a sideloading tool (AltStore, SideStore, Sideloadly or your own certificate). Three builds are provided:

- `…-ios-….ipa` — full app with widgets, Share extension and Siri.
- `…-ios-…-widget.ipa` — app and widgets only (fewer app IDs, easier with a free account).
- `…-ios-…-lite.ipa` — app only.

When signing, keep the **App Groups** entitlement: the widgets need it to receive data from the app.

## Build from source

```bash
git clone --recursive https://github.com/alesx2io/TrackerPlayer.git
```

- `android/` — Gradle project (JDK 17, Android SDK 36): `./gradlew :app:assembleDebug`. Release builds read the signing key from a local `keystore.properties` that is not part of the repository.
- `ios/` — open `Cosmos Music Player.xcodeproj` in Xcode and build the *Cosmos Music Player* scheme.

## Disclaimer

This is an unofficial fan project. It is not affiliated with, endorsed or sponsored by Ye, his labels, or yetracker.cc. No audio, artwork or lyrics are hosted in these repositories: the apps only read what the tracker makes publicly available. All trademarks belong to their owners.

## Credits and license

- [PixelPlayer](https://github.com/PixelPlayerHQ/PixelPlayerOSS) by PixelPlayerHQ and contributors (GPLv3).
- [Cosmos Music Player](https://github.com/clquwu/Cosmos-Music-Player) by clquwu and contributors (GPLv3).
- [yetracker.cc](https://yetracker.cc) and its community for the tracker data.

Tracker Player is released under the **GNU General Public License v3.0**, like the projects it is built on. See [LICENSE](LICENSE).
