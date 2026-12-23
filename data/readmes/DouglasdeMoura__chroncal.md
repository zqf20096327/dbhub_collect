<p align="center">
  <img src="assets/chroncal-256.png" width="128" alt="chroncal icon">
</p>

# chroncal

[![CI](https://github.com/DouglasdeMoura/chroncal/actions/workflows/ci.yml/badge.svg)](https://github.com/DouglasdeMoura/chroncal/actions/workflows/ci.yml)
[![Release](https://github.com/DouglasdeMoura/chroncal/actions/workflows/release.yml/badge.svg)](https://github.com/DouglasdeMoura/chroncal/actions/workflows/release.yml)
[![Go Reference](https://pkg.go.dev/badge/github.com/douglasdemoura/chroncal.svg)](https://pkg.go.dev/github.com/douglasdemoura/chroncal)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

<p align="center">
  <a href="https://terminaltrove.com/chroncal/">
    <img src="assets/terminal-trove-tool-of-the-week.svg" alt="Terminal Trove Tool of the Week" height="48">
  </a>
</p>

chroncal is a terminal calendar. SQLite stores the data. The program supports full iCal import and export, and CalDAV sync. Launch the TUI for an interactive calendar. Use the CLI to script access to events, todos, journals, alarms, free/busy queries, and calendars.

chroncal keeps your calendar data local and portable. The data follows the calendar standards.

<p align="center">
  <img src="assets/chroncal-tui.gif" alt="chroncal TUI demo">
</p>

## Features

- **Interactive TUI** with month, week, day, and agenda views. Launch it on a given event with `chroncal --event`.
- **Omarchy menu bar** through [Chroncal Bar](https://github.com/DouglasdeMoura/chroncal-bar)
- **Full CLI** for scripts and automation
- **iCal import/export** with broad RFC 5545 coverage (VEVENT, VTODO, VJOURNAL, VALARM, VTIMEZONE)
- **CalDAV sync** with collection discovery, selective imports, access metadata, conflict resolution, sync health, and Google re-auth
- **Free/busy queries** from local data or remote CalDAV `VFREEBUSY` reports
- **Recurring events and todos** via RRULE, RDATE, and EXDATE
- **Recurring journals** via RRULE, RDATE, and EXDATE
- **Alarm notifications** with desktop alerts, sound, and email
- **Multiple calendars** with color codes
- **Full-text search** across events, todos, and journals
- **Attendees, attachments, comments, contacts, resources, and relations**
- **SQLite storage** with automatic migrations
- **Cross-platform** (Linux, macOS, Windows)
- **Two output formats**: text for humans, JSON for scripts and LLMs

## Installation

| Method | Platforms | Best for |
| --- | --- | --- |
| Install script | Linux, macOS, FreeBSD, OpenBSD | Prebuilt binary users who want one command |
| Homebrew | macOS, Linux | Managed installs and upgrades |
| Go install | Any platform with Go 1.27.3+ | Go users and contributors |
| mise | macOS, Linux | Users who already manage tools with mise |
| Nix | Linux, macOS | `nix run` and profile installs |
| Scoop | Windows | Managed Windows installs |
| AUR | Arch Linux | `yay`/`paru` users (binary or source package) |
| Build from source | Any platform with Go 1.27.3+ | Contributors and packagers |

### Install script (Linux / macOS / BSD)

You do not need a Go toolchain. The installer detects your OS and architecture. It downloads the latest release archive. It verifies the archive against `checksums.txt`. It installs `chroncal` to `/usr/local/bin` when possible. If `sudo` is not available, it uses `~/.local/bin`.

```bash
curl -fsSL https://raw.githubusercontent.com/DouglasdeMoura/chroncal/master/scripts/install.sh | sh
```

Pin an exact version:

```bash
curl -fsSL https://raw.githubusercontent.com/DouglasdeMoura/chroncal/master/scripts/install.sh | env VERSION=v0.2.3 sh
```

Install somewhere else:

```bash
curl -fsSL https://raw.githubusercontent.com/DouglasdeMoura/chroncal/master/scripts/install.sh | env INSTALL_DIR="$HOME/.local/bin" sh
```

Do not set `VERIFY_CHECKSUM=0` unless your environment cannot run checksum tools. Checksum verification is the recommended path.

### Homebrew (macOS / Linux)

```bash
brew tap douglasdemoura/tap && brew install chroncal
```

Upg

[...截断...]

rade:

```bash
brew update && brew upgrade chroncal
```

Uninstall:

```bash
brew uninstall chroncal
```

chroncal ships as a Homebrew cask (prebuilt binary). On Linux this needs Homebrew 4.5+ (April 2025). That version added cask support. GoReleaser pushes the cask to `DouglasdeMoura/homebrew-tap` on each release when the `HOMEBREW_TAP_TOKEN` repository secret is set. Installs from the old formula move to the cask on `brew upgrade`.

If Homebrew is not available for a new release, use the install script, mise, Nix, or `go install`.

### Go install

You need [Go](https://go.dev/) 1.25+.

```bash
go install github.com/douglasdemoura/chroncal/cmd/chroncal@latest
```

Pin an exact release:

```bash
go install github.com/douglasdemoura/chroncal/cmd/chroncal@v0.2.3
```

`go install` puts the binary in `$(go env GOPATH)/bin/chroncal`. Put that directory on your `PATH`.

### mise

Install the latest GitHub release globally:

```bash
mise use -g github:DouglasdeMoura/chroncal
```

Pin an exact release globally:

```bash
mise use -g github:DouglasdeMoura/chroncal@0.2.3
```

If a new release does not appear yet, clear the mise GitHub release cache first:

```bash
mise cache clear
mise ls-remote github:DouglasdeMoura/chroncal
```

### Nix

Run without an install:

```bash
nix run github:DouglasdeMoura/chroncal
```

Install to your profile:

```bash
nix profile install github:DouglasdeMoura/chroncal
```

Build the package from a clone:

```bash
nix build .#chroncal
```

The flake exposes `packages.default`, `packages.chroncal`, `apps.default`, `homeModules.chroncal`, `homeModules.default`, and a developer shell with Go, GoReleaser, govulncheck, and sqlc. The lint and format tools come from `go.mod` through `go tool`.

### home-manager

The flake also exposes a [home-manager](https://github.com/nix-community/home-manager) module. The module installs the program and writes `$XDG_CONFIG_HOME/chroncal/config.toml`.

Add the input to your `flake.nix`:

```nix
{
  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
    home-manager.url = "github:nix-community/home-manager";
    chroncal.url = "github:DouglasdeMoura/chroncal";
  };
}
```

Then import the module in your home-manager configuration:

```nix
{ inputs, ... }:
{
  imports = [ inputs.chroncal.homeModules.default ];

  programs.chroncal = {
    enable = true;
    settings = {
      product_id = "-//example//chroncal//EN";
      ui = {
        theme = "default";
        week_start = "monday";
      };
      soft_delete.purge_days = 30;
      sync.conflict_strategy = "prompt";
      calendars = [
        { name = "Fastmail"; path = "~/calendars/fastmail"; }
        { name = "Work"; color = "#0F766E"; }
      ];
    };
  };
}
```

The `calendars` list declares the local calendars. See [Declared calendars](#declared-calendars).

The module has three options:

| Option | Type | Description |
|--------|------|-------------|
| `programs.chroncal.enable` | boolean | Installs the package and writes the config file. |
| `programs.chroncal.package` | package or null | The package to install. The default is the package of this flake for the system of the host. Set it to `null` to install the program with another method. |
| `programs.chroncal.settings` | attribute set | The content of `config.toml`. See [Config keys](#config-keys) for each key. |

Do not put a secret in `settings`. The Nix store is readable for every user of the machine. Pass a secret through an environment variable, for example `CHRONCAL_SMTP_PASSWORD`.

On macOS the module writes the file to `~/Library/Application Support/chroncal/config.toml`, because the program reads that directory. With `xdg.enable = true` the module writes the file to `xdg.configHome` instead.

### Scoop (Windows)

Windows users can install with:

```powershell
scoop bucket add chroncal https://github.com/DouglasdeMoura/scoop-bucket
scoop install chroncal
```

Upgrade:

```powershell
scoop update chroncal
```

GoReleaser generates the manifes