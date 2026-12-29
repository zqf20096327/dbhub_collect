<p align="center">
  <img src="assets/velo-logo-256.png" width="88" alt="Velo">
</p>

<h1 align="center">Velo</h1>

<p align="center">
  <strong>WhatsApp on your desktop, drawn with Rust and GPUI.</strong><br>
  A native window, a local search index and no embedded browser.<br>
  Free and open source for Windows, Linux and Apple Silicon Macs.
</p>

<p align="center">
  <a href="https://github.com/Ruchin-Audichya/velo/releases/latest"><img alt="Latest stable release" src="https://img.shields.io/github/v/release/Ruchin-Audichya/velo?color=149664"></a>
  <a href="https://github.com/Ruchin-Audichya/velo/actions/workflows/ci.yml"><img alt="Main branch checks" src="https://github.com/Ruchin-Audichya/velo/actions/workflows/ci.yml/badge.svg?branch=main"></a>
  <a href="https://github.com/Ruchin-Audichya/velo/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/Ruchin-Audichya/velo?color=e3a531"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-149664"></a>
</p>

<p align="center">
  <a href="https://ruchin-audichya.github.io/velo/"><b>Download Velo</b></a> ·
  <a href="#install">Install</a> · <a href="#whats-new-in-18">What’s new</a> ·
  <a href="#performance">Benchmarks</a> · <a href="#build-from-source">Build</a> ·
  <a href="#support-velo">Support Velo</a> · <a href="#community">Contribute</a> · <a href="https://discord.gg/BaYD2g4WCP">Discord</a>
</p>

![Velo 1.8 in dark mode with a group conversation, mentions and reactions](assets/readme/velo-18-group.png)

**Velo is an unofficial linked device.** WhatsApp and Meta do not endorse it. Using a third-party client can put your account at risk. [Read about privacy and limitations](#privacy-and-limitations).

## What’s new in 1.8

| | Try it |
| --- | --- |
| <img src="assets/readme/chat.svg" width="26" alt=""> | **Catch up in a group.** Click a quote to highlight the original. Look for the @ marker on unread mentions and replies. Check Message info to see who read your message. |
| <img src="assets/readme/attach.svg" width="26" alt=""> | **Forward a selection.** Choose messages in the header, pick up to five chats and add a note. Review the counts before you send. |
| <img src="assets/readme/mic.svg" width="26" alt=""> | **Dictate a draft.** Speech becomes editable text on your computer. The first use downloads a model of about 560 MB. [How voice typing works](docs/voice-typing.md) |
| <img src="assets/readme/photo.svg" width="26" alt=""> | **Browse an album.** Open a photo and step through the rest. Paste, crop, rotate or caption your own image before choosing Standard or HD. |
| <img src="assets/readme/sticker.svg" width="26" alt=""> | **Find a sticker again.** Look under Recent or star one in a chat to add it to Favourites. Browse Status with the arrow keys and follow the position counter. |
| <img src="assets/readme/theme.svg" width="26" alt=""> | **Make it comfortable.** Pick a doodle wallpaper, adjust text size or turn motion off. The chat list fills a narrow window. |

<details>
<summary><b>See the sticker picker and the What’s New card</b></summary>

![Sticker picker showing Recent and Favourites](assets/readme/velo-18-stickers.png)

![Velo 1.8.0 release highlights in light mode](assets/readme/velo-18-news.png)

</details>

The screenshots show the Windows GPUI app using fictional conversations. Reopen the card in **Settings → Advanced → What’s new in Velo**.

[Release notes](https://github.com/Ruchin-Audichya/velo/releases/tag/v1.8.0) · [Full changelog](CHANGELOG.md) · [Platform capabilities](docs/capabilities.md)

## Install

Choose your **1.8.0** package and compare its SHA-256 with the [published checksums](https://github.com/Ruchin-Audichya/velo/releases/download/v1.8.0/SHA256SUMS.txt).

| Platform | Stable downloads |
| --- | --- |
| Windows 10 and 11 · x64 | [Setup](https://github.com/Ruchin-Audichya/velo/releases/download/v1.8.0/Velo-Setup-1.8.0-x64.exe) · [Portable ZIP](https://github.com/Ruchin-Audichya/velo/releases/download/v1.8.0/Velo-1.8.0-x64-portable.zip) |
| Linux · x86-64 | [Ubuntu / Debian](https://github.com/Ruchin-Audichya/velo/releases/download/v1.8.0/velo_1.8.0_amd64.deb) · [Fedora](https://github.com/Ruchin-Audichya/velo/releases/download/v1.8.0/velo-1.8.0-1.x86_64.rpm) · [Arch](https://github.com/Ruchin-Audichya/velo/releases/download/v1.8.0/velo-1.8.0-1-x86_64.pkg.tar.zst) · [Portable tarball](https://github.com/Ruchin-Audichya/velo/releases/download/v1.8.0/velo-1.8.0-linux-x86_64.tar.gz) |
| macOS 12+ · Apple Silicon | [Disk image](https://github.com/Ruchin-Audichya/velo/releases/download/v1.8.0/Velo-1.8.0-macos-arm64.dmg) · [App ZIP](https://github.com/Ruchin-Audichya/velo/releases/download/v1.8.0/Velo-1.8.0-macos-arm64.zip) |

**First launch.** Install or extract the package and open Velo. On your phone, open WhatsApp → Linked devices → Link a device. Scan the QR code on your own computer and allow time for history to sync.

**Upgrading.** Supported Windows and Linux installations check GitHub for updates. Select **Update** or check manually in Settings → Advanced. On Mac, replace Velo.app in Applications. For portable builds, quit Velo from the tray and replace the whole package together. The window and background service must match.

Windows downloads are unsigned. Mac builds are signed ad hoc and lack notarization. Follow your device’s software policy. [Troubleshooting and permissions](docs/desktop-support.md)

<details>
<summary>Linux commands, package managers and removal</summary>

```bash
# Ubuntu 22.04 / 24.04 or Debian 12, from the download directory
sudo apt install ./velo_1.8.0_amd64.deb

# Fedora
sudo dnf install ./velo-1.8.0-1.x86_64.rpm

# Arch Linux
sudo pacman -U ./velo-1.8.0-1-x86_64.pkg.tar.zst
```

For the tarball, extract the archive and run `./velo` from its directory. Run `./install-desktop.sh` to add a desktop entry.

The [Scoop bucket](https://github.com/Ruchin-Audichya/scoop-velo) and [Homebrew tap](https://github.com/Ruchin-Audichya/homebrew-velo) can lag GitHub releases. Check the manifest version before installing. [WinGet validation](https://github.com/microsoft/winget-pkgs/pull/483644) is pending.

To uninstall, use Windows Settings → Apps, move Velo.app to the Trash, or remove the Linux package with your distribution’s package manager. Unlink the computer on your phone separately.

</details>

## Everyday shortcuts

| Action | Shortcut |
| --- | --- |
| Find a chat or message | Ctrl+K |
| Open the command palette | Ctrl+Shift+P |
| Start a chat | Ctrl+N |
| Move between chats | Alt+↑ / Alt+↓ |
| Toggle the sidebar | Ctrl+B |
| Reply to a message | Double-click beside it |

You can also schedule messages while the service is running, create multi-answer polls, record voice notes, control automatic downloads and browse shared media. The interface supports English, हिन्दी and Português. [Add a translation](docs/localization.md).

## Performance

| Windows measurement | Before | After |
| --- | ---: | ---: |
| Additional private memory for 10,000 failed link previews | 1,588 KiB | 108 KiB |
| Group chat window, synthetic data | 96.60 MiB | 96.51 MiB |
| Photo sheet window, synthetic data | 96.82 MiB | 96.82 MiB |

The failed-preview cache now retains at most 256 failures. Window memory barely changed in the paired tests. These are separate development comparisons. The window figures exclude the daemon, linked account and active calls. CPU timings varied too much to claim a speedup. The Windows installer grew from 55.6 MB to 59.6 MB since 1.7.2.

[Read the workloads, revisions, all eight download sizes and limitations](docs/benchmarks.md).

## Privacy and limitations

- **Review before sending.** Check the selected chats before forwarding. Send only to people who expect your messages and respect requests to stop.
- **Protect your device.** The background service stores your linked session and chat history on this computer. Review linked devices on your phone and unlink computers you no longer use.
- **Choose how previews work.** When you type a link, Velo may contact that site to generate a preview. Turn this off in Settings → Privacy. For received links, larger preview pictures come from WhatsApp’s media servers.
- **Voice typing runs locally.** The first use requires a model download. Update checks also contact GitHub.

### Known limitations

- One linked account per profile. Community announcement replies can appear in the main timeline ([#37](https://github.com/Ruchin-Audichya/velo/issues/37)).
- Linked-device history can be incomplete, including older poll votes. Check your phone before assuming a message has been lost.
- Calls are in beta. Camera quality and audio routing depend on OS permissions, devices and the negotiated connection.
- Recent stickers and GIFs depend on media loaded in this window. Velo does not import your phone’s sticker library.

## How it works

**velo** draws the interface with [GPUI](https://github.com/zed-industries/zed). **velod** owns the linked session, handles WhatsApp traffic through [whatsapp-rust](https://github.com/oxidezap/whatsapp-rust) and indexes local history using SQLite FTS5. Closing the window can leave the daemon running for notifications and calls. **velo-cli** uses the same local protocol.

[Architecture](docs/architecture.md) · [CLI and MCP](docs/cli.md) · [Plugin ABI](docs/plugin-abi.md) · [Web client](docs/web.md)

## Build from source

Read the [platform prerequisites](docs/building.md) first. Native builds use Rust 1.100.0.

```sh
git clone https://github.com/Ruchin-Audichya/velo.git
cd velo
git switch --detach v1.8.0
cargo build --release --locked --bin velo --bin velod --bin velo-cli
```

Run `target/release/velo` or `target\release\velo.exe` with the daemon beside it. To contribute, start a branch from the latest `main`. See [CONTRIBUTING.md](CONTRIBUTING.md) for formatting, tests and review.

## Community

**What takes too many clicks in your daily chats?** [Tell us in Discussions](https://github.com/Ruchin-Audichya/velo/discussions) or [report a bug](https://github.com/Ruchin-Audichya/velo/issues/new/choose) with your version, platform and steps using fictional data. Keep QR codes, phone numbers and real messages private. For security issues, follow [SECURITY.md](SECURITY.md).

If Velo is useful to you, [star the repository](https://github.com/Ruchin-Audichya/velo) or help with a keyboard shortcut, a translation or a reproducible test. We’re working toward **1,000 stars**.

![Stars still active at the December 27 snapshot, grouped by the UTC date they were added](assets/readme/stars.svg)

The chart groups current [GitHub stargazers](https://github.com/Ruchin-Audichya/velo/stargazers) by the date they starred Velo. It excludes withdrawn stars. The badge at the top shows the current total.

### Contributors

Thanks to [@wachi35676](https://github.com/wachi35676) for the group chat details, poll results, archive behaviour and bubble layout. [Yug Dabgar](https://github.com/yugdabgar21) brought multi-chat forwarding and update progress to 1.8. [Rupesh](https://github.com/ok-rupesh) made double-click replies and media controls part of everyday chat.

<details>
<summary>More contributions and project history</summary>

![Thanks for building Velo with us](assets/readme/contributors.svg)

<table>
  <tr>
    <td><a href="https://github.com/yugdabgar21"><img src="https://avatars.githubusercontent.com/u/170228956?v=4&amp;s=112" width="56" height="56" alt="GitHub profile photo of Yug Dabgar"></a></td>
    <td><strong><a href="https://github.com/yugdabgar21">Yug Dabgar</a></strong> contributed clearer message ticks in every theme, group mentions with @all, invite links, Escape-key conversation navigation and window size, position, and maximized-state persistence. <a href="https://github.com/Ruchin-Audichya/velo/pull/10">PR #10</a> · <a href="https://github.com/Ruchin-Audichya/velo/pull/11">PR #11</a> · <a href="https://github.com/Ruchin-Audichya/velo/pull/22">PR #22</a> · <a href="https://github.com/Ruchin-Audichya/velo/pull/29">PR #29</a> · <a href="https://github.com/Ruchin-Audichya/velo/pull/35">PR #35</a></td>
  </tr>
  <tr>
    <td><a href="https://github.com/onecboyina"><img src="https://avatars.githubusercontent.com/u/93427316?v=4&amp;s=112" width="56" height="56" alt="GitHub profile photo of @onecboyina"></a></td>
    <td><strong><a href="https://github.com/onecboyina">@onecboyina</a></strong> reported Ubuntu notification and tray issues and suggested message pinning and tray shortcuts.</td>
  </tr>
  <tr>
    <td><a href="https://github.com/ok-rupesh"><img src="https://avatars.githubusercontent.com/u/121383558?v=4&amp;s=112" width="56" height="56" alt="GitHub profile photo of Rupesh (@ok-rupesh)"></a></td>
    <td><strong><a href="https://github.com/ok-rupesh">Rupesh (@ok-rupesh)</a></strong> contributed Arch Linux <code>.pkg.tar.zst</code> packaging, <code>PKGBUILD</code>, in-app <code>pacman</code> updates, and CI verification. <a href="https://github.com/Ruchin-Audichya/velo/pull/23">PR #23</a></td>
  </tr>
  <tr>
    <td><a href="https://github.com/Zureor"><img src="https://github.com/Zureor.png?size=112" width="56" height="56" alt="GitHub profile photo of @Zureor"></a></td>
    <td><strong><a href="https://github.com/Zureor">@Zureor</a></strong> contributed system light and dark matching, with a theme for each. <a href="https://github.com/Ruchin-Audichya/velo/pull/30">PR #30</a></td>
  </tr>
  <tr>
    <td><a href="https://github.com/SVz"><img src="https://github.com/SVz.png?size=112" width="56" height="56" alt="GitHub profile photo of @SVz"></a></td>
    <td><strong><a href="https://github.com/SVz">@SVz</a></strong> found and fixed the macOS menu-bar clicks. <a href="https://github.com/Ruchin-Audichya/velo/issues/27">Issue #27</a></td>
  </tr>
</table>

<a href="https://github.com/Ruchin-Audichya/velo/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=Ruchin-Audichya/velo" alt="Everyone who has contributed to Velo">
</a>

</details>

## Support Velo

If Velo helps you stay in touch, you can sponsor the work behind it. Sponsorships help fund time spent fixing sync issues, improving accessibility and testing updates on Windows, macOS and Linux. **Velo stays free and open source for everyone.**

To discuss a one-time or ongoing sponsorship, [message Ruchin on X](https://x.com/itsRuchin) with “Support Velo”. Please keep payment details out of public issues and comments.

## Credits

Velo grew from **[oxidezap/client](https://github.com/oxidezap/client)** by João Lucas de Oliveira Lopes and contributors, and stands on **[whatsapp-rust](https://github.com/oxidezap/whatsapp-rust)**, **[GPUI](https://github.com/zed-industries/zed)** and **[gpui-kit](https://github.com/longbridge/gpui-kit)**. Velo adds the redesign, the logo, the features above, the installers. Velo uses the [MIT license](LICENSE). Dependencies have their own [third-party notices](THIRD-PARTY-NOTICES.txt).

---

<p align="center">
  <img src="assets/velo-logo-256.png" width="40" alt=""><br>
  Made with Rust, caffeine and mild frustration by <a href="https://github.com/Ruchin-Audichya">Ruchin Audichya</a> and <a href="https://github.com/Ruchin-Audichya/velo/graphs/contributors">contributors</a>.<br>
  MIT License · Not affiliated with WhatsApp or Meta.
</p>
