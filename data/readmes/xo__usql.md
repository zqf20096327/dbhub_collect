<div align="center">
  <img src="https://raw.githubusercontent.com/xo/usql-logo/main/usql.png" height="120">
</div>

<div align="center">
  <a href="https://usql.app" title="Documentation">Documentation</a> |
  <a href="#installing" title="Installing">Installing</a> |
  <a href="#building" title="Building">Building</a> |
  <a href="#database-support" title="Database Support">Database Support</a> |
  <a href="#using" title="Using">Using</a> |
  <a href="#features-and-compatibility" title="Features and Compatibility">Features and Compatibility</a> |
  <a href="https://github.com/xo/usql/releases" title="Releases">Releases</a> |
  <a href="#contributing" title="Contributing">Contributing</a>
</div>

<br/>

`usql` is a universal command-line interface for PostgreSQL, MySQL, Oracle
Database, SQLite3, Microsoft SQL Server, [and many other databases][databases]
including NoSQL and non-relational databases!

`usql` works with [SQL and NoSQL databases][databases] from a command line
modelled on PostgreSQL's `psql`. `usql` supports most of the
core `psql` features, such as [variables][variables], [backticks][backticks],
[backslash commands][commands] and has additional features that `psql` does
not, such as [multiple database support][databases], [copying between databases][copying],
[context-based completion][completion],
and [terminal graphics][termgraphics].

Database administrators and developers that would prefer to work with a tool
like `psql` with non-PostgreSQL databases, will find `usql` intuitive,
easy-to-use, and a great replacement for the command-line clients/tools
for other databases.

The documentation of `usql`, with guides and a reference, is at
[usql.app][usql-app].

[![Unit Tests][usql-ci-status]][usql-ci]
[![Go Reference][goref-usql-status]][goref-usql]
[![Releases][release-status]][Releases]
[![Discord Discussion][discord-status]][discord]

[usql-ci]: https://github.com/xo/usql/actions/workflows/test.yml "Test CI"
[usql-ci-status]: https://github.com/xo/usql/actions/workflows/test.yml/badge.svg "Test CI"
[goref-usql]: https://pkg.go.dev/github.com/xo/usql "Go Reference"
[goref-usql-status]: https://pkg.go.dev/badge/github.com/xo/usql.svg "Go Reference"
[release-status]: https://img.shields.io/github/v/release/xo/usql?display_name=tag "Latest Release"
[discord]: https://discord.gg/WDWAgXwJqN "Discord Discussion"
[discord-status]: https://img.shields.io/discord/829150509658013727.svg?label=Discord&logo=Discord&colorB=7289da&style=flat-square "Discord Discussion"
[installing]: #installing "Installing"
[databases]: #database-support "Database Support"
[releases]: https://github.com/xo/usql/releases "Releases"
[usql-app]: https://usql.app "usql.app"

## Installing

`usql` can be installed [via Release][], [via apt][], [via dnf][], [via
Homebrew][], [via AUR][], [via Go][] or [via Docker][]:

[via Release]: #installing-via-release
[via apt]: #installing-via-apt-debian-and-ubuntu
[via dnf]: #installing-via-dnf-rhel-fedora-and-others
[via Homebrew]: #installing-via-homebrew-macos-and-linux
[via AUR]: #installing-via-aur-arch-linux
[via Go]: #installing-via-go
[via Docker]: #installing-via-docker

### Installing via Release

1. [Download a release for your platform][releases]
2. Extract the `usql` or `usql.exe` file from the `.tar.bz2` or `.zip` file
3. Move the extracted executable to somewhere on your `$PATH` (Linux/macOS) or
   `%PATH%` (Windows)

Each archive also holds three man pages. `usql.1` is the command line,
`usql-commands.1` is the meta commands and the variables, and `usqlrc.5` is
the configuration files. On Linux and macOS, copy `usql.1` and
`usql-commands.1` to `/usr/local/share/man/man1`, and `usqlrc.5` to
`/usr/local/share/man/man5`. Then `man usql`, `man usql-commands` and
`man usqlrc` show them.

The executables of v0.22.0 are not signed. From v0.23.0, the Windows
executable is to be signed by SignPath Foundation, and the macOS executables
are to be signed with a Developer ID and notarized by Apple. Free 

[...截断...]

code signing provided by [SignPath.io](https://about.signpath.io), certificate by
[SignPath Foundation](https://signpath.org). See the
[Code signing policy](https://usql.app/project/code-signing-policy/).

The Windows Package Manager (`winget`) does not have `usql` yet. When the
package `usql.usql` is published there, this command installs `usql`:

```powershell
# install usql, once the package is published
winget install usql.usql
```

### Installing via apt (Debian and Ubuntu)

Install `usql` from the apt repository at `apt.usql.app`, for amd64 and arm64.
The package holds the static binary of a release, so it depends on nothing,
and one package installs on every release of Debian and Ubuntu:

```sh
# add the signing key and the repository
$ sudo install -d -m 0755 /etc/apt/keyrings
$ sudo curl -fsSLo /etc/apt/keyrings/usql.gpg https://apt.usql.app/usql.gpg
$ echo 'deb [signed-by=/etc/apt/keyrings/usql.gpg] https://apt.usql.app stable main' \
    | sudo tee /etc/apt/sources.list.d/usql.list

# install usql
$ sudo apt update
$ sudo apt install usql
```

The fingerprint of the signing key is
`4C6300F4960A98D408109437FB6FCA29DBB4FBA2`. `gpg --show-keys
/etc/apt/keyrings/usql.gpg` shows the fingerprint of the key that you
installed. `apt upgrade` installs each new release.

### Installing via dnf (RHEL, Fedora and others)

Install `usql` from the RPM repository at `rpm.usql.app`, for x86_64 and
aarch64. It works with dnf and yum on RHEL, CentOS Stream, Rocky Linux,
AlmaLinux, Oracle Linux, Fedora and Amazon Linux, and with zypper on
openSUSE. The package holds the static binary of a release, so it depends on
nothing:

```sh
# add the repository
$ sudo curl -fsSLo /etc/yum.repos.d/usql.repo https://rpm.usql.app/usql.repo

# install usql
$ sudo dnf install usql
```

On openSUSE, add the repository with `sudo zypper addrepo
https://rpm.usql.app/usql.repo`, then run `sudo zypper install usql`.

dnf asks to import the signing key the first time. It is the key of the apt
repository, with the fingerprint `4C6300F4960A98D408109437FB6FCA29DBB4FBA2`.
`sudo dnf upgrade` installs each new release.

### Installing via Homebrew (macOS and Linux)

Install `usql` from the [`xo/xo` tap][xo-tap] in the usual way with the [`brew`
command][homebrew]:

```sh
# install usql
$ brew install xo/xo/usql
```

`usql` includes the driver for [ODBC databases][databases], and the formula
needs no option for it. To connect through ODBC, install an ODBC driver
manager, such as `unixodbc`, and the ODBC driver of your database.

### Installing via AUR (Arch Linux)

Install `usql` from the [Arch Linux AUR][aur-bin] in the usual way with the
[`yay` command][yay]:

```sh
# install usql
$ yay -S usql-bin
```

`usql-bin` installs the released binary. To build from source instead, use the
[`usql`][aur] package, which takes considerably longer because it compiles
every driver:

```sh
# build usql from source
$ yay -S usql
```

Alternately, build and [install using `makepkg`][arch-makepkg]:

```sh
$ git clone https://aur.archlinux.org/usql.git && cd usql
$ makepkg -si
```

### Installing via Go

Install `usql` in the usual Go fashion:

```sh
# install the latest usql version, with every driver except the opt-in drivers
$ go install github.com/xo/usql@latest
```

See [below for information](#building) on the build tags that leave drivers
out.

### Installing via Docker

An [official container image (`docker.io/usql/usql`)][docker-hub] is maintained
by the `usql` team, and can be used with Docker, Podman, or other container
runtime.

[docker-hub]: https://hub.docker.com/r/usql/usql

Install `usql` with Docker, Podman, or other container runtime:

```sh
# run interactive shell and mount the $PWD/data directory as a volume for use
# within the container
$ docker run --rm -it --volume $(pwd)/data:/data docker.io/usql/usql:latest sqlite3://data/test.db
Trying to pull docker.io/usql/usql:latest...
Getting image source signatures
Copying blob af48168d69d8 done   |
Copying blob e