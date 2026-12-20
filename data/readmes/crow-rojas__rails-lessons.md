<p align="center">
  <img src="assets/banner.png" alt="Rails Lessons: what the Rails community learned on stage, graded by evidence" width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-c0392b" alt="MIT license"></a>
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/Agent%20Skills-compatible-7e1410" alt="Agent Skills compatible"></a>
  <a href="#claude-code"><img src="https://img.shields.io/badge/Claude%20Code-plugin-d97757" alt="Claude Code plugin"></a>
  <img src="https://img.shields.io/badge/talks-284-ffc861" alt="284 talks">
  <img src="https://img.shields.io/badge/lessons-159-f6b9a6" alt="159 lessons">
</p>

**Rails Lessons** is an agent skill that brings what Rails practitioners have reported at RailsConf (2019 to 2025) and Rails World (2023 to 2026) into your coding agent's context: 159 lessons distilled from 284 talks, each one graded by the strength of its evidence, scoped to when it applies and when it doesn't, and linked to the talks it comes from.

It isn't a style guide. Style guides tell you what to do; this tells you what teams actually ran into in production, how well supported each claim is, and where experienced people disagree, so your agent (or you) can make the call for your own team, traffic and Rails version.

## Contents

- [Why](#why)
- [What a lesson looks like](#what-a-lesson-looks-like)
- [Install](#install)
- [Use](#use)
- [What's inside](#whats-inside)
- [How it was built](#how-it-was-built)
- [Limits](#limits)
- [Contributing](#contributing)
- [Credits](#credits)
- [License](#license)

## Why

Coding agents are confident about Rails, and their confidence is flat: a pattern from one blog post and a practice backed by years of production incidents at GitHub or Shopify come out with the same certainty. Conference talks are where teams report what really happened, but nobody can watch 284 of them.

This skill gives an agent three things it usually lacks:

1. **Evidence, not just advice.** Every lesson is marked Strong, Moderate or Weak, and says whether it rests on production numbers, a production story, a demo or opinion.
2. **Scope.** Every lesson says when it applies and when it doesn't. A practice that saved a 1,000-engineer monolith can be pure overhead for a team of three.
3. **Sources.** Every lesson links to its talks on [RubyEvents](https://www.rubyevents.org), so a person can check the claim in a few minutes.

## What a lesson looks like

An abridged lesson from `references/jobs-ai-api.md`:

> ### J2. Never let a side effect escape a database transaction: enqueue after commit
>
> **Do:** enqueue jobs, send email and call HTTP only after the transaction commits. Use an outbox table when losing a job after commit is unacceptable.
>
> **Evidence: Strong.** Five talks. At GitHub a job enqueued before commit kept retrying against a row that never existed, and rolled-back transactions left doomed retries that delayed emails.
>
> **Version notes:** Rails 8.1 removed the app-level config setting; it's now a class attribute that defaults to false. Set it on `ActiveJob::Base`, not only on `ApplicationJob`, or `deliver_later` still escapes.
>
> **Talks:** [The Very Hungry Transaction](https://www.rubyevents.org/talks/daniel-colson-railsconf-2024), Daniel Colson, RailsConf 2024, and two more.

## Install

The skill follows the open [Agent Skills](https://agentskills.io) format: a folder with a `SKILL.md` and reference files the agent opens only when the topic comes up, so it costs almost nothing until it's needed.

### Claude Code

Add this repository as a plugin marketplace, then install the plugin:

```text
/plugin marketplace add crow-rojas/rails-lessons
/plugin install rails-lessons@rails-lessons
```

Get updates with `/plugin marketplace update rails-lessons`, or turn on auto-update for it under **Marketplaces** in `/plugin`.

### Codex, Cursor, GitHub Copilot, OpenCode and other agents

With the [`skills`](https://github.com/vercel-labs/skills) CLI, which installs Agent Skills for most coding agents:

```sh
npx skills add crow-rojas/rails-lessons
```

Add `-g` to install it for every project, or `-a <agent>` to pick the agent.

### By hand

Copy or symlink `skills/rails-lessons` into your agent's skills folder:

```sh
git clone https://github.com/crow-rojas/rails-lessons
ln -s "$PWD/rails-lessons/skills/rails-lessons" ~/.claude/skills/rails-lessons   # Claude Code, all projects
```

For one project, commit the folder under `.claude/skills/` (Claude Code) or `.agents/skills/` (Codex and others). An agent that doesn't load skills can be pointed at `skills/rails-lessons/SKILL.md` directly.

## Use

The agent loads the skill on its own when a task matches: designing or reviewing models, migrations, jobs, caching, deploys, security, tests or upgrades. You can also ask for it by name:

```text
Review this migration with rails-lessons. Is it safe to run on a large table?
We're thinking of splitting billing into its own service. What does rails-lessons say?
Use rails-lessons to find the riskiest part of this background job.
Which talks back "fixtures over factories", and how strong is that evidence?
```

A good answer names the lesson id, its strength and a talk, says which "not when" applies to your app, and flags where your project's own conventions differ instead of overriding them. `SKILL.md` asks the agent to do exactly that.

## What's inside

```text
skills/rails-lessons/
├── SKILL.md            how to use the lessons, the evidence scale, the strongest lessons, contested questions
└── references/         one file per theme, each lesson with an id
```

| Theme | File | Lessons | Covers |
|---|---|---:|---|
| Architecture | [`architecture.md`](skills/rails-lessons/references/architecture.md) | 24 | Monolith vs services, incremental replacement, callbacks, operations, modularity, abstractions |
| Data and PostgreSQL | [`data-postgres.md`](skills/rails-lessons/references/data-postgres.md) | 21 | Constraints, backfills, safe migrations, locking, query plans, connections, multi-tenancy |
| Performance and caching | [`performance-caching.md`](skills/rails-lessons/references/performance-caching.md) | 21 | N+1, SQL over Ruby, profiling, caching layers, memory, Puma, capacity |
| Jobs, AI features and APIs | [`jobs-ai-api.md`](skills/rails-lessons/references/jobs-ai-api.md) | 23 | Idempotency, enqueue after commit, queues, Solid Queue, webhooks, LLM features |
| Deploy and operations | [`deploy-ops.md`](skills/rails-lessons/references/deploy-ops.md) | 16 | Business alerts, small deploys, rollouts, flags, logs, incidents, Kamal, hosting |
| Security | [`security.md`](skills/rails-lessons/references/security.md) | 13 | Patching, hostile uploads, encryption, supply chain, authorization, MFA, tokens |
| Testing and team | [`testing-team.md`](skills/rails-lessons/references/testing-team.md) | 14 | Suite speed, CI, fixtures vs factories, flakiness, mechanical checks, coding agents |
| Frontend | [`frontend.md`](skills/rails-lessons/references/frontend.md) | 11 | No-build vs Vite, Hotwire vs Inertia, PWAs, i18n, accessibility |
| Direction and upgrades | [`upgrades.md`](skills/rails-lessons/references/upgrades.md) | 16 | Upgrade cadence, framework defaults, deprecations, dual boot, Solid gems, YJIT |

### Evidence scale

| Grade | Meaning |
|---|---|
| **Strong** | Several independent talks agree, and at least one reports measured production figures or a concrete production incident. |
| **Moderate** | Production stories without numbers, numbers from a single company, or several talks agreeing on opinion. |
| **Weak** | One talk, a demo, or opinion. |

Even Strong means consistent practitioner experience, mostly self-reported by the speaker's company, never a controlled comparison.

## How it was built

1. **Inventory.** 508 talks with video from RailsConf 2019 to 2025 and Rails World 2023 to 2026, listed from the [RubyEvents](https://www.rubyevents.org) catalogue.
2. **Selection.** 285 talks about building, running or maintaining Rails apps were kept. Talks about careers, community or unrelated topics were set aside.
3. **Transcription.** The talks were transcribed locally with [faster-whisper](https://github.com/SYSTRAN/faster-whisper) (Whisper large-v3-turbo), using published captions where the audio failed. One talk couldn't be downloaded, which leaves 284.
4. **Notes per talk.** Each talk became structured notes: what it claims, with what evidence, and when it applies. That produced 1,458 individual lessons.
5. **Synthesis.** The lessons were grouped into nine themes, merged where talks agree, ordered by evidence and checked for contradictions. Advice that later Rails versions changed is marked.
6. **Cross-check.** Each theme was set against four open agent-skill repos for Rails (see [Credits](#credits)), recording where they agree, disagree or stay silent. Several version claims were checked against the Rails source.
7. **Field test.** The lessons were audited against a production Rails 8.1 app before release, which corrected at least one version note.

Steps 4 to 6 were done with AI models and reviewed by a person. Everything here is written in our own words: no transcript text is included, and no quote runs longer than a few words.

## Limits

- **Summaries can be wrong about a detail.** When a lesson drives a real decision, watch the talk; that's what the links are for.
- **Conference talks lean toward large companies and success stories.** Each lesson's "not when" tries to correct for that, but the sample is what it is.
- **Versions move.** Notes marked **(ours, verify)** are facts no talk stated. Check version-specific advice against your `Gemfile.lock` and the official guides.
- **Coverage ends with Rails World 2026 and RailsConf 2025.** Newer talks aren't in yet.

## Contributing

Corrections are the most valuable contribution: a lesson that misreads its talk, a broken link, a version note that's out of date. Suggestions of talks to add are welcome too. See [CONTRIBUTING.md](CONTRIBUTING.md); everyone taking part follows the [Code of Conduct](CODE_OF_CONDUCT.md).

## Credits

- **The speakers.** Every lesson comes from a talk at RailsConf or Rails World, and each talk is its speaker's work. This project only summarizes and links to them.
- **[RubyEvents](https://www.rubyevents.org)** ([rubyevents/rubyevents](https://github.com/rubyevents/rubyevents)), for the catalogue of talks and the pages every lesson links to.
- **Open agent-skill repos** compared against the talks. Their rules are rephrased, never copied, and credited by repo:
  - [thoughtbot/rails-audit-thoughtbot](https://github.com/thoughtbot/rails-audit-thoughtbot) (MIT)
  - [igmarin/rails-agent-skills](https://github.com/igmarin/rails-agent-skills) (MIT)
  - `dhh-rails-style` from [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin) (MIT; since removed from the plugin's main branch)
  - [waxiangzi/37signals-skills](https://github.com/waxiangzi/37signals-skills), which has no license: its ideas are cited and described, and nothing from it is reproduced.
- **[Whisper](https://github.com/openai/whisper)** and **[faster-whisper](https://github.com/SYSTRAN/faster-whisper)**, for the transcription.

This project isn't affiliated with or endorsed by the Rails Foundation, Ruby Central, the conferences, 37signals, or any company named in the lessons. Rails is a trademark of David Heinemeier Hansson.

## License

[MIT](LICENSE) for the text in this repository. The talks themselves aren't included and remain their authors'. If you cite this work, GitHub's **Cite this repository** button uses [CITATION.cff](CITATION.cff).
