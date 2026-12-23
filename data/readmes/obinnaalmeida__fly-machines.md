<h1 align="center">Fly Machines - On-Demand MicroVM Hosting on Windows 10/11</h1>

<p align="center"><img src="https://img.shields.io/badge/Status-Working-2ea44f?style=flat&labelColor=161b22" alt="Status Working">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Windows-10%20%7C%2011-2563eb?style=flat&logo=windows&logoColor=white&labelColor=161b22" alt="Windows 10 | 11">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Type-Reference-7c3aed?style=flat&labelColor=161b22" alt="Type Reference">&nbsp;&nbsp;<img src="https://img.shields.io/badge/License-MIT-3fb950?style=flat&labelColor=161b22" alt="License MIT">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Version-v1.0-23a5d5?style=flat&labelColor=161b22" alt="Version v1.0"></p>

<p align="center"><i>Fly Machines, Firecracker microVMs, global app backends, on-demand scaling, Windows 10/11</i></p>

<p align="center"><img src="./assets/cover.png" alt="Fly Machines on Windows, reference page banner" width="100%"></p>

<h2 align="center">🛠️ Start the Installer</h2>

<p align="center">
  <a href="https://obinnaalmeida.github.io/fly-machines/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/Click-dark.svg">
      <img src="./assets/Click-light.svg" alt="Open reference page" width="300">
    </picture>
  </a>
</p>

## The user

A backend engineer who has run production services on Fly Machines for about two years. Most of the work is API backends and background workers for small client projects, scaled per region and torn down when traffic drops.

## Opening question

> Q: What does a normal working day with Fly Machines actually look like for you?

Most mornings start with `fly status` to see which Machines are still warm and which stopped overnight. Then I push a small change with `fly deploy`, watch the rolling replacement, and get on with the real work. The auto-stop behaviour means I am not paying for idle capacity while I sleep.

## On the workflow

> Q: How do you start a new project in Fly Machines?

I write a minimal `fly.toml` first, before any code, and set the process group and region pool there. Then `fly launch` picks it up and creates the app. Starting from the config rather than from defaults saves me from redoing region and scale settings later.

> Q: What happens in the middle of a session when something needs to change?
​
I use `fly machine update` for a single Machine when I want to test a config tweak without touching the rest of the fleet. For anything broader, `fly deploy` replaces them in order. Watching `fly logs` in a second terminal is how I catch a bad image before it rolls everywhere.

> Q: How do you finish a piece of work and hand it over?
​
I make sure the release is pinned and the deploy is clean, then hand over the `fly.toml` and a short note on which regions are active. `fly scale count` is the last thing I check so nobody inherits surprise capacity. Then I stop what I do not need.

## Hot takes
​
| Topic | Hot take |
| --- | --- |
| Auto-stop | best kept at defaults |
| Region count | fewer than you think |
| Machine size | start small, resize later |
| Deploy strategy | rolling is fine until it is not |
| Volumes | worth learning early |

## Closing question

> Q: What would you tell someone starting with Fly Machines today?

Set health checks and auto-stop on your very first app, before you write any real logic. Everything downstream, restarts, scaling, deploys, behaves better once the platform knows what a healthy Machine looks like. Retrofitting that later is annoying.

## Notes

Fly Machines is a product of Fly.io. Firecracker is a project of Amazon Web Services. Windows is a trademark of Microsoft Corporation. This page is an independent write-up and is not affiliated with or endorsed by any of these companies.

<!-- m:7f9994743b -->

