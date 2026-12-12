#!/usr/bin/env python3
"""Aggiorna altstore/source.json (formato AltStore/SideStore) con una nuova IPA.

Uso: make_source.py --version 1.3.8 --build 84 --ipa path.ipa --url https://... --notes "..."
Le versioni precedenti restano nell'elenco, la nuova va in cima.
"""
import argparse, datetime, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = "https://raw.githubusercontent.com/alesx2io/TrackerPlayer/main"
SHOTS = ["ios-tracker", "ios-era", "ios-songs", "ios-player", "ios-search-filters", "ios-playlist-sheet"]

p = argparse.ArgumentParser()
p.add_argument("--version", required=True)
p.add_argument("--build", required=True)
p.add_argument("--ipa", required=True)
p.add_argument("--url", required=True)
p.add_argument("--notes", default="")
p.add_argument("--min-os", default="18.5")
a = p.parse_args()

path = os.path.join(HERE, "source.json")
old = json.load(open(path)) if os.path.exists(path) else {}
versions = [v for v in (old.get("apps") or [{}])[0].get("versions", []) if v.get("version") != a.version]
today = datetime.date.today().isoformat()
new = {
    "version": a.version,
    "buildVersion": a.build,
    "date": today,
    "localizedDescription": a.notes,
    "downloadURL": a.url,
    "size": os.path.getsize(a.ipa),
    "minOSVersion": a.min_os,
}
versions.insert(0, new)

app = {
    "name": "Ye Player",
    "bundleIdentifier": "app.yeplayer.ios",
    "developerName": "alesx2io",
    "subtitle": "Unofficial player for the Ye tracker",
    "localizedDescription": (
        "Ye Player is an unofficial, open-source music player for the community-run Ye tracker "
        "(yetracker.cc): every section and era, filters in every search, offline downloads, "
        "playlists, Apple Music style widgets and Liquid Glass.\n\n"
        "Unofficial fan project, not affiliated with Ye, his labels or yetracker.cc. No media is hosted here."
    ),
    "iconURL": f"{RAW}/altstore/ye-player-icon.png",
    "tintColor": "#B41592",
    "category": "entertainment",
    "screenshots": [f"{RAW}/docs/screenshots/{s}.jpg" for s in SHOTS],
    "versions": versions,
    # Campi del formato vecchio, per le versioni di SideStore/AltStore che li leggono ancora.
    "version": new["version"],
    "versionDate": today,
    "versionDescription": new["localizedDescription"],
    "downloadURL": new["downloadURL"],
    "size": new["size"],
    "appPermissions": {
        "entitlements": [
            "com.apple.security.application-groups",
        ],
        "privacy": {
            "NSSiriUsageDescription": "Play your music by voice with Siri.",
        },
    },
}
source = {
    "name": "Ye Player",
    "identifier": "io.github.alesx2io.trackerplayer",
    "subtitle": "Ye Player for iOS",
    "description": "Official source of Ye Player (Tracker Player) builds.",
    "iconURL": f"{RAW}/altstore/ye-player-icon.png",
    "website": "https://github.com/alesx2io/TrackerPlayer",
    "tintColor": "#B41592",
    "apps": [app],
    "news": [],
}
json.dump(source, open(path, "w"), indent=2, ensure_ascii=False)
open(path, "a").write("\n")
print("source.json:", a.version, "build", a.build, new["size"], "byte")
