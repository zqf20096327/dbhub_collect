<p align="center">
  <img src="docs/images/cover.webp" width="760" alt="ehentai-crawler — Clone a panda yourself. A panda archivist sorts gallery cards beside a laptop and wooden file drawers.">
</p>

# ehentai-crawler

[![CI](https://github.com/NatLee/ehentai-crawler/actions/workflows/ci.yml/badge.svg)](https://github.com/NatLee/ehentai-crawler/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

A command-line crawler for people who want their own searchable copy of the E-Hentai or ExHentai gallery list. It walks the list into a SQLite database, then visits each gallery for its tags, favourite count and rating and, if you want, downloads its images.

It is made to run unattended for days. It paces itself, picks up where it stopped, and waits out the site's "slow down" pages instead of hammering through them.

> [!IMPORTANT]
> **Be a good guest.** The site is run by people who pay for its bandwidth. Read and follow its
> Terms of Service, keep the default pace (1–2 s between requests to the same host), and don't
> run several copies against it. Its [robots.txt](https://e-hentai.org/robots.txt) asks automated
> clients to stay out of `/s/`, the per-image pages that image downloading (`-p`, `-cu`) needs;
> list and tag crawling (`-c`, `-u`, `-to`) stay outside it. The site limits how many images you
> can load, and it bans IPs that load pages too fast. The content is for adults: check the
> site's rules and your local laws before you start.

## What it does

| Feature | What you get |
|---|---|
| **A database you can query** | Titles, categories, uploaders, tags, ratings and favourites in one SQLite file |
| **Images only if you want them** | `-to` collects tags and ratings, `-p` adds the images, `-cu` saves a single gallery |
| **Resume** | Finished galleries and saved images are skipped, so you can stop and start at any time |
| **Polite by default** | A pace limit per host, retries with growing waits, and it waits until an IP ban ends |
| **Plain HTTP or real Chrome** | No browser needed; the `browser` extra loads pages in Chrome through Selenium |
| **Two machines, one database** | `-ds` merges the database of another crawler into yours |
| **A fake site to practise on** | Try every option [offline](docs/development.md#try-it-offline), without touching the real site |

## Install

Python 3.10 or newer.

```sh
pip install "git+https://github.com/NatLee/ehentai-crawler"
```

## Quick start

1. **Pick the site.** ExHentai is the default, as it always was, and needs your login cookies.
   Copy `ipb_member_id` and `ipb_pass_hash` from your browser after logging in, and put them in
   the environment (or in `setting.ini`, which git ignores):

   ```sh
   export EHENTAI_IPB_MEMBER_ID=1234567
   export EHENTAI_IPB_PASS_HASH=0123456789abcdef0123456789abcdef
   ```

   For E-Hentai, no cookies are needed: add `--no-ex-mode` or set `EHENTAI_EX_MODE=false`.

2. **Build the list.** This reads the front page and follows the "Next" links until it reaches
   galleries it already has (all of them, the first time):

   ```sh
   ehentai-crawler -c
   ```

3. **Visit the galleries.** Tags, favourites and ratings only, or with images:

   ```sh
   ehentai-crawler -to
   ehentai-crawler -p
   ```

4. **Come back later.** Run `-c` again for new galleries, then `-to` or `-p`. Only galleries that
   are new, changed since the last visit, or missing images are visited again. Stopped halfway?
   Run the same command again: finished galleries and saved images are skipped.

Just one gallery? `ehentai-crawler -cu https://exhentai.org/g/<id>/<token>/` saves it to
`img/<id>/` without touching the database.

Then the long part: leave it running overnight. The panda has the [archive](docs/usage.md) covered.

## Documentation

| Document | What's in it |
|---|---|
| [Usage and output](docs/usage.md) | Installing with Chrome support, an example run, the image folders, the database tables, merging two databases |
| [Options and settings](docs/configuration.md) | Every command-line option, `setting.ini` key and environment variable, and the exit codes |
| [How it works](docs/how-it-works.md) | The pipeline, and what the crawler does when the site pushes back |
| [Development](docs/development.md) | The offline fake site, tests, code layout, upgrading from the 2019 version |

## License

[MIT](LICENSE)
