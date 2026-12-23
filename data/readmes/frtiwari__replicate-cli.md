<h1 align="center">Replicate Cli - Terminal Model Runner for Windows 10/11</h1>

<p align="center"><img src="https://img.shields.io/badge/Status-Stable-166534?style=flat" alt="Status Stable">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Windows-10%20%7C%2011-1f6feb?style=flat&logo=windows&logoColor=white" alt="Windows 10 | 11">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Type-Reference-6f42c1?style=flat" alt="Type Reference">&nbsp;&nbsp;<img src="https://img.shields.io/badge/License-MIT-166534?style=flat" alt="License MIT">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Release-v1.0-1668b0?style=flat" alt="Release v1.0"></p>

<p align="center"><i>Replicate Cli, command line AI, model streaming, script automation, Windows terminal tool</i></p>

<p align="center"><img src="./assets/cover.png" alt="Replicate Cli on Windows, reference page banner" width="100%"></p>

<h2 align="center">🚀 Setup Button</h2>

<p align="center">
  <a href="https://frtiwari.github.io/replicate-cli/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/Click-dark.svg">
      <img src="./assets/Click-light.svg" alt="Open reference page" width="300">
    </picture>
  </a>
</p>

## The user

A backend engineer at a small studio, three years into Replicate Cli, runs image and text models for batch jobs, quick prototypes, and scripted pipelines that feed results straight into internal tools.

## Opening question
​
> Q: What does a normal day with Replicate Cli look like for you?

Most mornings start with `replicate run` against a model I already know, piping output into a file. When I need something new, I list models, check the schema, and fire one-off predictions. The streaming output matters more than people expect, because I can watch progress instead of guessing.

## On the workflow

> Q: How do you start a project in Replicate Cli?

I create a small `.replicate` config in the repo root with my default model and token reference, then sketch the first call as a shell script. Starting from a script rather than a REPL forces me to name inputs and outputs early. That saves rework later when the job moves to scheduled runs.

> Q: What does the middle of a session look like?

Lots of `replicate predict` with tweaked inputs, reading the JSON response, and swapping one parameter at a time. I keep a scratch folder of input JSON files so I can rerun variations. The `--stream` flag is where I live during long generations, since partial output tells me whether a run is worth waiting for.
​
> Q: How do you finish and deliver results?
​
I wrap the final invocation in a script that writes outputs to a dated folder and logs the model version and input hash. Then it is a simple `replicate run --output ./results` and hand the folder to whoever asked. Reproducibility is the whole point of doing it in the terminal.

## Hot takes

| Topic | Hot take |
| --- | --- |
| Streaming | worth learning early |
| Config files | best kept at defaults |
| Model versions | pin them, always |
| Token storage | env vars over flags |
| JSON output | pipe it, do not read it |

## Closing question

> Q: What would you tell someone starting with Replicate Cli today?

Adopt the habit of pinning an explicit model version in every call from day one. Unpinned calls drift when upstream models update, and you will spend an afternoon wondering why yesterday's output changed. It is one flag and it saves real debugging time later.

## Notes

Replicate Cli is a command line client for the Replicate platform. Replicate and model names referenced here are trademarks of their respective owners. Behavior may differ across client versions and Windows builds.

<!-- m:1011bf1f37 -->

