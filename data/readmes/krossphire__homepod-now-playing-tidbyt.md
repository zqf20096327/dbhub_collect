# HomePod Now Playing for Tidbyt

Shows what's playing on your HomePod on a Tidbyt (or Tronbyt) 64x32 display: song title in white, artist in amber, and a small music note. Long titles wrap onto more lines and scroll **up** slowly, never sideways. When the music stops, the screen disappears from the rotation on its own.

![Short song](previews/short_song.png) ![Song with album](previews/medium_song_with_album.png)

![Long song scrolling up, frames left to right](previews/long_song_scrolls_up.png)

*Sample songs rendered with Pixlet v0.34.0.*

## How it works

A small Python program, `homepod_bridge.py`, runs on an always-on computer on the same network as your HomePod. It listens to the HomePod with [pyatv](https://pyatv.dev) (read-only: it never controls playback, volume, or pairing) and:

1. **Playing:** renders `now_playing.star` with Pixlet and pushes it to your Tidbyt as a background app slot named `nowplaying`. It pushes again only when the song changes.
2. **Not playing for 60 seconds** (paused, stopped, idle, HomePod unreachable): removes the `nowplaying` slot with `pixlet delete`, so the Tidbyt goes back to your other apps. A short pause doesn't make it flicker.
3. **Playing again:** pushes the current song back.

A watchdog exits the bridge if it hasn't heard from the HomePod for 5 minutes, and launchd (macOS) or systemd (Linux) restarts it.

## Requirements

- An always-on **Mac or Linux computer on the same local network** as the HomePod (and able to reach the internet for the Tidbyt API).
- **Python 3.9+** with `pyatv` and `pillow` (installed from `requirements.txt`, which pins the tested version ranges).
- **Pixlet** (tested with v0.34.0), with `pixlet` on your PATH or `PIXLET_BIN` set.
- A **Tidbyt** on stock firmware with its device ID and API key (Tidbyt app > device settings > Get API key), or a **Tronbyt** server that accepts Tidbyt-compatible pushes. Tronbyt push compatibility was not tested for this release.

## Setup

```bash
git clone https://github.com/krossphire/homepod-now-playing-tidbyt.git
cd homepod-now-playing-tidbyt
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
cp nowplaying.env.example nowplaying.env
chmod 600 nowplaying.env
```

1. **Find your HomePod's name:**
   ```bash
   .venv/bin/python homepod_bridge.py --scan
   ```
   On macOS, allow Local Network access if asked. Put the exact name in `HOMEPOD_NAME` in `nowplaying.env`. An exact match is preferred, so "Living Room" won't be confused with a stereo-pair partner called "Living Room (2)". For a stricter match, also copy the `id=` value from `--scan` into `HOMEPOD_ID` (see Security notes).
2. **Add your Tidbyt details:** `TIDBYT_DEVICE_ID` and `TIDBYT_API_TOKEN` in `nowplaying.env`.
3. **Pairing:** the bridge doesn't pair by default, and reading now-playing info usually doesn't need it. If the log shows authentication errors, pair once with pyatv's tool (`atvremote --scan`, then `atvremote --id <id> --protocol mrp pair`) and either set `PYATV_STORAGE_FILE` to pyatv's storage file or put the credentials string in `HOMEPOD_CREDENTIALS`. Pairing needs for specific HomePod models and pyatv versions weren't re-tested for this release.
4. **Try a dry run** (renders into `out/`, prints what it would push or delete, touches nothing on the Tidbyt):
   ```bash
   .venv/bin/python homepod_bridge.py --env-file nowplaying.env
   ```
5. **Go live:** add `--live`.
6. **Run it in the background:**
   - **macOS:** edit `launchd/com.example.homepod-nowplaying.plist`, replace every `YOUR_HOME` with your home folder, copy it to `~/Library/LaunchAgents/`, then run `launchctl load ~/Library/LaunchAgents/com.example.homepod-nowplaying.plist`.
   - **Linux:** see the comments in `systemd/homepod-nowplaying.service`.

## Configuration

All settings are environment variables or lines in the env file passed with `--env-file` (repeatable; real environment variables win).

| Setting | Default | Purpose |
|---|---|---|
| `HOMEPOD_NAME` | *(none)* | HomePod name to follow. |
| `HOMEPOD_ID` | *(none)* | Exact pyatv identifier, used instead of the name. Recommended. |
| `HOMEPOD_ADDRESS` | *(none)* | HomePod IP for networks where discovery by name fails. |
| `HOMEPOD_CREDENTIALS` | *(none)* | Optional pyatv credentials string. |
| `HOMEPOD_PROTOCOL` | `mrp` | Protocol the credentials belong to. |
| `PYATV_STORAGE_FILE` | *(none)* | Optional pyatv storage file with saved pairing credentials. |
| `TIDBYT_DEVICE_ID` | *(none)* | Your Tidbyt device ID. Never written to the log. |
| `TIDBYT_API_TOKEN` | *(none)* | Your Tidbyt API key. Never written to the log. |
| `NOWPLAYING_INSTALL_ID` | `nowplaying` | App slot name on the Tidbyt (letters and numbers only). |
| `PIXLET_BIN` | `pixlet` | Path to Pixlet. |
| `NOWPLAYING_APP` | `now_playing.star` next to the bridge | Applet path. |
| `NOWPLAYING_OUT_DIR` | `out/` next to the bridge | Where renders are written. |
| `NOWPLAYING_STATE_FILE` | `state/nowplaying.rotation` | Remembers whether the slot is shown or hidden. |
| `NOWPLAYING_GRACE` | 60 | Seconds of not-playing before hiding. |
| `NOWPLAYING_POLL` | 45 | Seconds between status checks. |
| `NOWPLAYING_STALE` | 120 | Seconds without a successful check before the status counts as stale (not playing). |
| `NOWPLAYING_WATCHDOG` | 300 | Seconds without a successful check before the bridge exits so it gets restarted. |
| `NOWPLAYING_CONNECT_TIMEOUT` | 20 | Seconds allowed for finding and connecting to the HomePod. |
| `NOWPLAYING_CALL_TIMEOUT` | 15 | Seconds allowed for a status check. |

Command-line options: `--scan`, `--live`, `--env-file`, `--grace`, `--poll`, `--debounce` (default 2.5 s a new song must stay stable), `--min-interval` (default 15 s between pushes), `--art` (fetch small album art; off by default because the bundled applet doesn't draw it), `-v`.

## Display details

- Text is word-wrapped across the full width. Very long single words are broken by character, never squashed.
- If everything fits, the screen is static. If not, it holds about 1.5 s at the top, scrolls up at about 10 px/s, and holds the end, finishing within the 15 s slot.
- Emoji and other characters the Tidbyt fonts can't draw become a single space.
- The applet accepts `artist`, `title`, `album`, `art_b64` and `art_url`. The bridge sends artist and title, so the album line only appears if you pass `album` yourself. With `--art` it also sends small album art, which this layout doesn't draw.
- With no artist or title, the applet shows a sample song, which is handy for previews.

## Troubleshooting

| Symptom | What to check |
|---|---|
| `--scan` finds nothing | Same network/VLAN as the HomePod? Local Network permission on macOS? Try `HOMEPOD_ADDRESS`. |
| Log says "HomePod not found" | Name typo, or several devices contain the name. Use the exact name or `HOMEPOD_ID` from `--scan`. |
| Log says "several devices contain ..." | Two HomePods share part of the name. Use the exact name or `HOMEPOD_ID`. |
| Nothing appears while music plays | Running with `--live`? Device ID and API key set? Check `pixlet` is found (`PIXLET_BIN`). |
| Old song stays up after stopping | Wait for the grace period (60 s). If the bridge lost the HomePod, stale detection hides it within about 2 minutes. |
| Bridge keeps restarting | Look for "watchdog" in the log: the HomePod couldn't be reached for 5 minutes. |
| Push or delete errors | Errors are logged with the device ID and API key redacted. Check the key in the Tidbyt app. |

## Limits

- One HomePod (or stereo pair) per bridge.
- Stock Tidbyt background slots update when pushed; song changes show within a few seconds plus the 2.5 s debounce.
- Album art is not drawn in this layout, by design: text gets the whole screen. The bridge doesn't fetch it unless you pass `--art`.
- Only Latin characters the Tidbyt fonts support are shown; others become spaces.
- Song titles and artists from the HomePod are cleaned before use: control characters are removed and each is capped at 200 characters.
- The bridge needs a computer that stays on.

## Security notes

- **Keep secrets private.** `nowplaying.env` holds your Tidbyt API key, and a pyatv storage file (`PYATV_STORAGE_FILE`) holds pairing credentials. Run `chmod 600` on both. The bridge logs a warning if either file can be read or written by other users, and the launchd and systemd examples set a restrictive umask (`63` / `0077`) so logs, renders and the state file are private to your user.
- **Logs.** The device ID, API key and HomePod credentials are redacted from the log, including tracebacks and pixlet timeouts. pixlet is started with a minimal environment that contains the API key it needs but no HomePod credentials.
- **HomePod discovery trusts your local network.** mDNS/Bonjour names aren't authenticated, so another device on the same network could advertise your HomePod's name and feed the bridge fake song titles, which would then show on your Tidbyt. It can't control the HomePod or read your Tidbyt key this way. To make this harder, set `HOMEPOD_ID` (from `--scan`), which matches by identifier instead of name; `HOMEPOD_ADDRESS` limits discovery to one IP. The bridge logs a reminder when it matches by name only.

## Development

```bash
.venv/bin/python -m unittest discover -s tests -v
pixlet check .
pixlet lint -r .
pixlet format --dry-run now_playing.star
pixlet render now_playing.star artist="Phoenix" title="Lisztomania" --gif -m 10 -o preview.gif
```

## License

Apache License 2.0. See [LICENSE](LICENSE).

Copyright 2026 Andrew Holmes.

Not affiliated with Apple or Tidbyt.
