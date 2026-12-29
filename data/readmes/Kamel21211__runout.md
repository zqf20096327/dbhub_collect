<div align="center">

# runout

### Your whole Spotify history, counted live. Free, open source, no paywall.

Minutes, plays, streaks, top artists, songs and albums, and every single play on a timeline.<br>
A small app for Windows, macOS and Linux that keeps your history on your own computer.

[**⬇ Download the latest version**](https://github.com/Kamel21211/runout/releases/latest) · [Website](https://kamel21211.github.io/runout/) · [Tutorial](docs/tutorial.md) · [♥ Donate](https://github.com/sponsors/Kamel21211)

![Runout showing a paused song above 183,500 lifetime minutes](docs/img/hero.png)

<sub>A real history in Runout. The screenshots further down use sample data.</sub>

</div>

## Why Runout

- **Free.** Every view is included. No premium tier, no ads, no subscription.
- **All time, not a highlight reel.** Import Spotify's data download and see every year on the account.
- **Live.** The song playing on this PC appears within a second and is counted as you hear it.
- **Phone too.** Plays from other devices sync through ListenBrainz, including ones made while the PC was off.
- **Yours.** History is a SQLite file on your PC. Runout has no server, no sign-up and no tracking.
- **Honest numbers.** Watched and imported plays use measured time. Estimated ones are marked `≈`.

## What you get

| Page | What is on it |
|---|---|
| **Now** | Current song with cover and position, lifetime minutes, songs, artists, albums, today, streaks, skips, biggest day |
| **Timeline** | Every play placed at the hour it happened: 2 weeks, 2 months or a year |
| **Most played** | Top artists, songs and albums for 7 days, 28 days, a year or all time |
| **Long run** | Minutes month by month, and a table by year |
| **Ledger** | Every play, searchable by song, artist or album |
| **Sources** | Spotify and CSV file import, ListenBrainz and Last.fm sync, start with Windows |

![Every play on a day by hour timeline](docs/img/timeline.png)
![Top artists sized by how much you played them](docs/img/top.png)
![Minutes month by month and by year](docs/img/years.png)
![Searchable list of every play](docs/img/ledger.png)

## Download

| System | File on the [latest release](https://github.com/Kamel21211/runout/releases/latest) |
|---|---|
| Windows 10 and 11, Intel or AMD | `Runout-windows-x64-setup.exe`, or `…-portable.zip` |
| Windows 11 on ARM | `Runout-windows-arm64-setup.exe`, or `…-portable.zip` |
| macOS, Apple silicon and Intel | `Runout-macos-universal.dmg` |
| Linux x64 | `Runout-linux-x64.AppImage`, `.deb` or `.rpm` |
| Linux ARM64 | `Runout-linux-arm64.AppImage`, `.deb` or `.rpm` |

The Windows version is the one used and checked by hand. The macOS and Linux versions are built and unit-tested automatically but have not yet been tried on real machines, so [reports](https://github.com/Kamel21211/runout/issues) are very welcome. There is no phone app; phone plays arrive through ListenBrainz or Last.fm.

## Quick start

1. Download the file for your system from the table above.
2. Install it. On Linux, `chmod +x` the AppImage and run it.
3. Play a song in Spotify.

Nothing is code-signed. Windows: **More info → Run anyway**. macOS: right-click the app and choose **Open**, or allow it under **System Settings → Privacy & Security**, and let it control Spotify when asked. Or [build it yourself](#build-from-source).

To bring in your past and your phone, follow the [tutorial](docs/tutorial.md).

## How it gets your history

| Source | Covers | Minutes | Setup |
|---|---|---|---|
| Windows media controls, Linux MPRIS or macOS AppleScript | Plays on this computer while Runout runs | Measured | None |
| Spotify data download | Everything up to the day Spotify made the files | Measured by Spotify | Request the files, up to 30 days' wait |
| [ListenBrainz](https://listenbrainz.org) | Plays from any device after you connect it | Estimated from song length | Free account and token |
| [Last.fm](https://www.last.fm) (optional) | Your whole scrobble history, from any device | Estimated from song length | **Last.fm Pro**, username and API key |
| CSV file (Last.fm export or your own) | Whatever the file holds | Estimated from song length | Columns for time, artist and track |

The same play reported by two sources is counted once.

## Questions

**Does it need Spotify Premium or a Spotify login?** Runout never asks for your Spotify login.

**Which players work live?** Windows and Linux: Spotify, spotifast, Rustify and ncspot, as far as they announce themselves to the system. macOS: the Spotify app. The browser web player is not picked up live. Live counting has been confirmed by hand on Windows, with the official app and third-party players; please [report](https://github.com/Kamel21211/runout/issues) how it behaves on macOS and Linux.

**How soon do phone plays show?** ListenBrainz receives them from Spotify, sometimes hours later.

**Is my history private?** On your PC, yes. ListenBrainz, if you connect it, publishes your listens on your public profile, and Last.fm shows scrobbles according to your settings there.

**Android or iPhone?** No phone app. Connect ListenBrainz or Last.fm to count phone plays.

## Build from source

Needs [Rust](https://rustup.rs). On Linux also install the [Tauri system libraries](https://tauri.app/start/prerequisites/).

```powershell
git clone https://github.com/Kamel21211/runout
cd runout/src-tauri
cargo test
cargo build --release
```

Built with Rust, [Tauri 2](https://tauri.app), SQLite and plain HTML, CSS and JavaScript. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Support

Runout is free. If it is useful to you, [sponsor it](https://github.com/sponsors/Kamel21211), star the repo, or tell a friend who likes their year-end stats.

## Licence

[MIT](LICENSE). Runout is an independent project, not affiliated with or endorsed by Spotify. Spotify is a trademark of Spotify AB.
