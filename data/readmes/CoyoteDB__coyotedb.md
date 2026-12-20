# CoyoteDB

**PostgreSQL 18 that stays up.** Run it on 2 or 3 computers and they stay in
sync. If the main one dies, a copy takes over by itself, and no saved write
is lost. Your apps connect as they always do.

Website: https://coyotedb.com

> **Version 0.3.3.** Test it with your own app before you
> trust it with data you cannot lose, and keep backups (they are on by default).

<p align="center">
  <img src="docs/readme/how-it-works.svg" width="900"
       alt="Your app connects with one connection string to any of three computers: one main computer and two copies that follow it live. When the main computer stops, a copy takes over by itself; the app keeps the same connection string and no saved write is lost.">
</p>

## See it take over

<p align="center">
  <img src="docs/readme/takeover-demo.gif" width="900"
       alt="The control panel of node2 while node1, the main computer, is stopped hard: it says Switching over, then node3 is the main computer, then node1 comes back as a copy.">
</p>

Three computers in Docker on one Mac, running the real `coyotedb/coyote:0.3.3`
image. node1, the main computer, is stopped hard with `docker kill`. node2's
control panel shows the others waiting a moment to be sure node1 is gone,
then node3 taking over by itself. When node1 is started again, it comes back
as a copy. Real time, not sped up, with one cut before the restart.

## What it is

- One program, `coyote`. It runs real, unchanged PostgreSQL 18 for you.
- 1, 2, 3 or more computers. New computers join with a one-time invite code.
- Two computers need a small **witness** on a third for the copy to take
  over by itself. A witness holds no data; it only helps the others agree.
  With exactly two computers and no witness, if the main computer dies the
  database waits until it is back, with every saved write.
- Apps connect to port 5432 on any of the computers with any Postgres
  driver or tool; the connection is passed to the current main computer,
  over TLS.
- Traffic between the computers uses mutual TLS.
- Works over a LAN, Tailscale, or another private network.
- Linux, macOS and Windows; Linux is recommended for the computers that
  hold the database, and the Docker image gives you Linux on any computer.

## The control panel

Every computer has a control panel in the browser, on that computer only.
These pictures are from the same real 0.3.3 setup as above.

**Setup page.** Start a new database, or join one with an invite code.

<img src="docs/readme/setup.png" width="900" alt="The setup page: Let's set up this computer. Start a new database, or join with an invite code.">

**Your computers.** All good: node1 is the main computer, node2 and node3
follow it live.

<img src="docs/readme/computers.png" width="900" alt="The overview: All good. node1 is the main computer, node2 and node3 are copies following live.">

**Add a computer.** Pick a data computer or a witness and make a one-time
invite code.

<img src="docs/readme/add-computer.png" width="900" alt="Add a computer: choose a data computer or a witness, pick how long the invite code lasts, and make the code.">

**Connect your app.** The connection string names all three computers; any
of them reaches the main one. The password stays hidden until you press
Show password.

<img src="docs/readme/connect-app.png" width="900" alt="Connect your app: the connection string for your app, with the password left out until you press Show password.">

**After the main computer stopped.** node1 does not answer, node3 took over
by itself, and the data is still on 2 computers.

<img src="docs/readme/takeover.png" width="900" alt="After node1 stopped: node1 not responding, node3 is the main computer, node2 a copy following live. Your data is still on 2 computers.">

## Quick start with Docker

The image is on Docker Hub as `coyotedb/coyote`, for 64-bit Intel/AMD
(amd64) and ARM (arm64) hosts: Linux with Docker, or Docker Desktop on
Windows and macOS (Apple silicon and Intel). Tags: `0.3.3` (this release;
use the same version on every computer), `latest` (the newest release),
`edge` (the main branch, not a release).

**Easiest: the setup page.** Run this on each computer:

```bash
docker run -d --name coyote --restart unless-stopped \
  --stop-timeout 120 --shm-size 256m \
  -p 127.0.0.1:7480:7480 -p 7481:7481 -p 5432:5432 -v coyote-data:/data \
  coyotedb/coyote:0.3.3 setup
```

Then get the sign-in link and open it in a browser on that computer:

```bash
docker logs coyote                     # shows the link (works once, for 2 minutes)
docker exec coyote coyote dashboard    # a fresh link, any time
```

The page lets you start a new database, or join one with an invite code
from a computer already in it, and asks for this computer's address. The
control panel then stays at `http://127.0.0.1:7480` on that computer.

**Prefer the command line?** First computer (replace `192.168.1.10` with an
address of this computer that the others can reach):

```bash
docker run -d --name coyote --restart unless-stopped \
  --stop-timeout 120 --shm-size 256m \
  -p 7481:7481 -p 5432:5432 -v coyote-data:/data \
  coyotedb/coyote:0.3.3 up --name node1 --advertise 192.168.1.10:7481

docker exec coyote coyote invite     # one-time code for the next computer
```

Each other computer:

```bash
docker run -d --name coyote --restart unless-stopped \
  --stop-timeout 120 --shm-size 256m \
  -p 7481:7481 -p 5432:5432 -v coyote-data:/data \
  -e COYOTE_INVITE=coyote-XXXX... \
  coyotedb/coyote:0.3.3 join --name node2 --advertise 192.168.1.11:7481
```

Then:

```bash
docker exec coyote coyote status     # which computer is the main one, are the copies healthy?
docker exec coyote coyote conninfo   # the connection string for your app
docker cp coyote:/data/coyote/ca.crt .
```

**Try it on one computer first.** One paste starts three computers and a
witness, all on this one computer (on a Mac or Linux with Docker). This is
for trying it: it does not survive this computer dying.

```bash
curl -fsSL https://coyotedb.com/try/docker-compose.yml | docker compose -f - -p coyote-try up -d
docker exec coyote-try-node1-1 coyote status
docker stop coyote-try-node1-1                 # stop the main computer
docker exec coyote-try-node2-1 coyote status   # one of the others is the main computer now
```

The whole walk-through, and how to remove it again, is at
https://coyotedb.com/docs/docker/#try-it-on-one-computer. From a copy of
this repository you can also build the image yourself and start three
database containers and a witness:

```bash
docker compose -f docker/docker-compose.yml up -d --build
```

The full guide (witness, the control panel, updating, Tailscale, things to
know) is in [`docker/README.md`](docker/README.md).

## How it is tested

Every takeover test runs real PostgreSQL processes. We test kills and
switch-over on Windows, macOS and Linux, plus a fault-injection suite on
macOS and Linux (kill, freeze, cut-off) where a checker confirmed no
acknowledged write was lost and there were never two main computers at once.

In our tests, a new main computer was in place in 12 to 17 seconds, and
writes flowed again in roughly 14 to 17 seconds (default settings; on
Windows, on Linux, and across a Mac and a Linux computer). During that time
open connections are closed, so use a connection pool and retry a failed
query once.

What we break, the numbers, real power cuts and what is not tested yet:
https://coyotedb.com/testing/

## Limits

- **Two computers without a witness do not take over by themselves.** The
  database waits until the main computer is back. Add a witness, or use
  three computers.
- **One computer at a time.** With 3 computers, or 2 and a witness, one can
  fail. Each failure has to come after the previous takeover has finished.
- **If only one data computer is left,** saves pause for about 30 seconds,
  then carry on using that computer, with a clear warning, until the other
  one is back and caught up.
- **Same system type for data computers** by default: all Linux, all
  Windows, or all Mac with the same chip family. Mac and Linux can be mixed
  if you switch that on when a computer joins. A witness can run anything.
- **A few locations, not the whole world.** The computers must reach each
  other (a LAN, Tailscale or another VPN). It is not built for spreading one
  database across the world.
- **Copies are not backups.** A deleted table is deleted on every computer
  at once. Backups are on by default, in the same Docker volume as the data:
  send them to another disk or to cloud storage too.
- **Just the database.** No SQL editor, REST API, logins or file storage;
  use the tools you already use for those.
- **Today you get it as a Docker image**, or you build it from source.

## Build from source

Needs Go (the version in `go.mod`). No C compiler.

```bash
go build -o bin/coyote ./cmd/coyote
./bin/coyote --help
```

`coyote` downloads the pinned PostgreSQL build on first start and checks it
against a checksum in the source.

The web control panel is built separately with Node (`dashboard/README.md`)
and embedded into the program; without it, a plain `go build` still works
and the program serves a short page instead.

Tests:

```bash
make test     # unit tests, no Postgres needed
make itest    # integration tests with real Postgres processes
make chaos    # kill / freeze / cut-off tests with a write checker
make check    # gofmt + vet + unit tests
```

## Docs

- https://coyotedb.com/docs/: the guides, in plain words
- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md): how it works and the
  safety rules
- [`docs/MIGRATE.md`](docs/MIGRATE.md): moving an existing Postgres database in
- [`docs/MIXED_OS.md`](docs/MIXED_OS.md): mixing operating systems
- [`docker/README.md`](docker/README.md): running CoyoteDB in Docker
- [`CHANGELOG.md`](CHANGELOG.md): release notes
- [`SECURITY.md`](SECURITY.md): security updates and reporting a problem

## Licence

Apache License 2.0, see [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE).
PostgreSQL is under the PostgreSQL License.
