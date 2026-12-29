# Oma apps

Small, fast desktop apps for [Omarchy](https://omarchy.org). They're built with
Qt 6 and C++, follow the Omarchy theme, accent, fonts and language (English,
German) live, sit see-through over your wallpaper like the terminal, and
install as normal Arch packages, so they show up in the app launcher
(`Super` + `Space`).

![Omasql, OmaTask and OmaTokens over an Omarchy wallpaper](docs/oma-apps.png)

| | App | What it does |
| --- | --- | --- |
| <img src="https://raw.githubusercontent.com/FabianJ-L/omasql/main/pkgbuild/omasql.svg" width="40"> | **[Omasql](https://github.com/FabianJ-L/omasql)** | A keyboard-first SQLite client: SQL editor with completion, schema browser, row inspector, CSV/JSON export, and "Fix with AI" for failed statements (Claude, Codex, …). |
| <img src="https://raw.githubusercontent.com/FabianJ-L/omatask/master/pkgbuild/omatask.svg" width="40"> | **[OmaTask](https://github.com/FabianJ-L/omatask)** | A task manager: processes grouped by app, CPU, memory, GPU, disk and network graphs, sensors and battery, startup apps, and systemd services. |
| <img src="https://raw.githubusercontent.com/FabianJ-L/omatokens/master/pkgbuild/omatokens.svg" width="40"> | **[OmaTokens](https://github.com/FabianJ-L/omatokens)** | How many tokens your AI coding agents used (Claude Code, Codex, Gemini CLI, Qwen Code, OpenCode), by day, week and month, plus your Claude plan limits. Formerly *Token Tally*. |
| <img src="https://raw.githubusercontent.com/FabianJ-L/omamark/main/pkgbuild/omamark.svg" width="40"> | **[Omamark](https://github.com/FabianJ-L/omamark)** | A benchmark: what your PC is good at, from CPU, SSD and compiling to graphics, AI training and local language models, and how it compares with your other PCs. |

## Install

All of them, in a terminal:

```sh
curl -fsSL https://raw.githubusercontent.com/FabianJ-L/oma/main/install.sh | bash
```

Only some of them: name them at the end.

```sh
curl -fsSL https://raw.githubusercontent.com/FabianJ-L/oma/main/install.sh | bash -s omasql omatask
```

It installs the build tools, builds each app from its latest commit, and
installs them with one `sudo` prompt. Every app's own README also shows how
to install just that app.

## Update

```sh
oma-update
```

Every Oma app comes with `oma-update`, so the command is there as soon as
one Oma app is installed. You don't have to install it on its own. It checks
GitHub for new commits, builds only the apps that changed, and installs them
all with one `sudo` prompt.

| Command | Does |
| --- | --- |
| `oma-update` | Update every Oma app that is installed |
| `oma-update omasql omatask` | Update only these |
| `oma-update --list` | Show each app, its version, and whether an update is waiting |
| `oma-update --force` | Rebuild even when nothing changed |
| `oma-update --no-pull` | For your own checkouts in `~/Work`: build them as they are |
| `oma-update --help` | All of the above |

After an update, restart the apps that are open.

**How it works.** Each app package puts its copy of `oma-update` in
`/usr/share/oma-apps/<app>/`, with a `source` file that says which repository
and commit it was built from. When an app is installed, upgraded or removed,
a pacman hook points `/usr/local/bin/oma-update` at the newest copy, so the
command stays as long as any Oma app is installed. When an app is renamed
(Token Tally → OmaTokens), `oma-update` installs the new package and removes
the old one.

**Working on the apps yourself?** If a git checkout of an app is in `~/Work`
(or in `$OMA_APPS_DIR`), `oma-update` pulls and builds that instead of the
GitHub version, so your own commits get installed.

## Uninstall

```sh
sudo pacman -R omasql omatask omatokens omamark
```

When the last Oma app is removed, `oma-update` goes with it.

## Requirements

Omarchy or another Arch Linux with Wayland. The install script pulls in what
the apps need (`qt6-base`, `qt6-declarative`, `qt6-wayland`, and per app
`sqlite`, `polkit`, `fio`, `glmark2`, …).

## License

Each app is MIT licensed; see its repository.
