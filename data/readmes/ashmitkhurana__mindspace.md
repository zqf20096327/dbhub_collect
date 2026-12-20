<div align="center">

<img src="docs/images/fox.svg" width="132" alt="Pip the fox, a made-up mascot">

# Mindspace

**One memory for every AI you use. On your computer. Yours.**

[Quick start](#quick-start) · [How it works](#how-it-works) · [The parts](#the-parts) · [Privacy](#privacy) · [Commands](#handy-commands) · [FAQ](docs/faq.md)

</div>

[![Tests](https://github.com/ashmitkhurana/mindspace/actions/workflows/ci.yml/badge.svg)](https://github.com/ashmitkhurana/mindspace/actions/workflows/ci.yml)

**[Watch the 90-second film](https://youtu.be/rKcWTRXNe3Q)** · [Read the story](https://medium.com/@ashmit.khu/i-got-tired-of-repeating-myself-to-every-ai-so-i-gave-them-all-one-memory-279e3ab752da) · [See the case study](https://www.ashmitkhurana.com/work/mindspace)

![The Today page, with made-up data](docs/images/today.png)

You explain your project to one AI. You open another one, and you explain it again. Tomorrow, again.

Mindspace fixes that. It saves what you say to your AI tools as plain files on your own computer, learns lasting facts from your words, and hands the same memory to every AI you connect. You can read it, correct it, and delete it.

| | Without Mindspace | With Mindspace |
|---|---|---|
| **A new chat** | Starts from zero. | Starts knowing who you are and how you work. |
| **A second AI tool** | Knows nothing about the first one. | Shares the same memory. |
| **"What did we decide in March?"** | You scroll through old chats. | `mind search`, with the date and the source. |
| **You change your mind** | Old and new answers get mixed up. | The old fact is closed, the new one takes over, and the history stays. |
| **Where it all lives** | In someone else's app. | In a folder you own. |

It is for people who talk to AI a lot and are tired of repeating themselves: developers, founders, freelancers, anyone who runs several projects. **You do not need to write code.** Your own AI does the setup with you.

## Quick start

```
git clone https://github.com/ashmitkhurana/mindspace.git
cd mindspace
```

Open your AI tool in that folder (Claude Code, Codex, or any AI that can read files and run commands) and say:

> **set me up**

That is the whole install guide. Your AI reads [`AGENTS.md`](AGENTS.md), interviews you, and builds only what you picked.

```mermaid
flowchart TD
    A(["You say: set me up"]):::main --> B["A few short questions"]:::soft
    B --> C["It shows you the plan"]:::soft
    C -- "change something" --> B
    C -- "you say yes" --> E["It builds one part,<br/>then checks it"]:::soft
    E -- "next part" --> E
    E --> H(["Your memory is running"]):::main
    B -. "you use ChatGPT" .-> I["You ask ChatGPT<br/>for your history<br/>(up to 7 days)"]:::plain
    I -. "it arrived" .-> H
    classDef main fill:#C4531A,stroke:#8F3A0E,color:#FFFFFF
    classDef soft fill:#FFF0E4,stroke:#E9702A,color:#2A1A12
    classDef plain fill:#F2F2F4,stroke:#9A9AA5,color:#1C1C22
```

It never asks you to paste a secret into the chat. When one is needed, you type it at a hidden prompt. If you stop half way, say **set me up** again and it carries on from there.

**Use ChatGPT?** Ask for your export early and finish the setup without it. The steps are in [`docs/chatgpt.md`](docs/chatgpt.md).

## How it works

Everything inside the dashed line lives on your computer.

```mermaid
flowchart TD
    A1["Claude Code"]:::plain --> R
    A2["Codex"]:::plain --> R
    A3["ChatGPT export"]:::plain --> R
    A4["Telegram"]:::plain --> R
    subgraph YOU[" "]
        R[("Record<br/>your chats, word for word")]:::main
        R -- "learns from your words" --> M[("Memory<br/>facts, dated<br/>and sourced")]:::main
        R --> X[("Index<br/>search cache,<br/>safe to delete")]:::main
        M --> X
    end
    X --> B1["Every AI starts<br/>knowing you"]:::soft
    X --> B2["Search<br/>everything"]:::soft
    X --> B3["Dashboard<br/>and phone"]:::soft
    style YOU fill:none,stroke:#E9702A,stroke-dasharray:5 5
    classDef main fill:#C4531A,stroke:#8F3A0E,color:#FFFFFF
    classDef soft fill:#FFF0E4,stroke:#E9702A,color:#2A1A12
    classDef plain fill:#F2F2F4,stroke:#9A9AA5,color:#1C1C22
```

Five ideas carry the whole thing:

1. **Capture is code, not AI.** Saving, filing, cleaning and searching are ordinary programs. They cost nothing and do not depend on a model choosing to remember.
2. **Only your own words become facts about you.** What an AI said, or a web page, can be searched, but it never turns into "you prefer X".
3. **Facts change, history stays.** Every fact knows when it was true and where it came from. Ask with `mind why <fact id>`.
4. **The nightly tidy can be undone.** An AI gives an opinion, code decides, and `mind dream undo` takes a night back.
5. **Better is measured.** Mindspace builds questions from your own history and scores its answers (`mind eval`).

### Follow one conversation

This is the whole trip, from the moment you open a chat to the next one.

```mermaid
sequenceDiagram
    autonumber
    actor You
    participant AI as Your AI tool
    participant MS as Mindspace
    participant F as Your files
    rect rgba(196, 83, 26, 0.14)
        Note over You,F: The chat starts
        You->>AI: Open a new chat
        AI->>MS: Who is this person?
        MS-->>AI: A short profile, and facts for this project
    end
    rect rgba(140, 140, 150, 0.14)
        Note over You,F: You talk
        You->>AI: Ask something
        MS-->>AI: A few facts that fit the question
        AI->>MS: Looks up more if it needs to
        MS-->>AI: What you said before, with the date
        AI-->>You: An answer that knows you
    end
    rect rgba(196, 83, 26, 0.14)
        Note over You,F: Within about 5 minutes (code only, no AI)
        AI->>MS: The new lines of the chat
        MS->>F: Saves them word for word, secrets cut out
        MS->>F: Updates search
    end
    rect rgba(140, 140, 150, 0.14)
        Note over You,F: After the chat has been quiet for 30 minutes
        MS->>AI: What here is worth remembering?
        AI-->>MS: Suggests a few facts
        MS->>F: Keeps those backed by your own words
        MS->>F: Updates your profile
    end
    rect rgba(196, 83, 26, 0.14)
        Note over You,F: At night
        MS->>F: Merges repeats, closes what is out of date
    end
    Note over You,F: Your next chat, in any connected AI, starts from here
```

In short: **the chat itself is saved by plain code, and an AI is only asked what is worth remembering.** If you have no AI plan, everything up to the search still works.

### The life of one fact

```mermaid
flowchart TD
    A["You, in any chat:<br/>we moved to pnpm"]:::plain --> B["Saved word for word"]:::soft
    B --> C["Learned as a fact:<br/>uses pnpm"]:::main
    C -- "an older fact said npm" --> E["The old one is closed,<br/>with an end date"]:::soft
    C --> G["Your next chat, in any AI,<br/>already knows"]:::main
    G -- "that is wrong" --> I["You fix it or delete it"]:::soft
    classDef main fill:#C4531A,stroke:#8F3A0E,color:#FFFFFF
    classDef soft fill:#FFF0E4,stroke:#E9702A,color:#2A1A12
    classDef plain fill:#F2F2F4,stroke:#9A9AA5,color:#1C1C22
```

### A day with it

With every part on, this is what happens without you doing anything. A part you leave off does none of it.

```mermaid
flowchart LR
    subgraph D["While you work"]
        D1["Every 5 minutes<br/>saves new chats"]:::soft --> D2["Every 30 minutes<br/>learns new facts"]:::soft
    end
    subgraph N["While you sleep"]
        N1["3:30 AM<br/>tidies the memory"]:::main --> N2["4:00 AM<br/>scores itself"]:::main --> N3["4:30 AM<br/>encrypted backup"]:::main
    end
    D --> N --> M["In the morning<br/>a brief on your phone"]:::soft
    style D fill:none,stroke:#9A9AA5
    style N fill:none,stroke:#9A9AA5
    classDef main fill:#C4531A,stroke:#8F3A0E,color:#FFFFFF
    classDef soft fill:#FFF0E4,stroke:#E9702A,color:#2A1A12
    classDef plain fill:#F2F2F4,stroke:#9A9AA5,color:#1C1C22
```

More detail, still in plain words: [`docs/how-it-works.md`](docs/how-it-works.md).

## The parts

You pick the parts you want. Everything else stays off: no background job, command, page or button for it.

| Part | What you get | What you bring |
|---|---|---|
| Core memory | Saves your AI chats, searches them, learns facts, gives every AI the same memory. | Nothing. |
| Dreaming | Every night it tidies the memory, merges repeats, learns how you work, and scores itself. | An AI plan or a local model. |
| Dashboard | A private page with your day, your memory and every switch. Works on this computer with no sign-in. | Nothing. |
| Telegram assistant | Chat with your memory from your phone, a morning brief, approvals with one tap. | A free Telegram bot (two minutes with @BotFather). |
| Always-on server | Runs it all day on a server you own, in step with your computer, with encrypted backups. | A small Ubuntu server; a domain name if you want the dashboard on your phone. |
| Mail and calendar | Reads your inbox and calendar and tells you what needs you. It never sends mail. | An app password for your mail, and the private link of your calendar. |
| Work tools | Leads, projects, quotes, invoices, money, ideas and post drafts. | Nothing. |
| Coding extras | Sees your live coding sessions, repositories and pull requests, and counts hours per project. | The GitHub command line tool, signed in, for pull requests. |
| Your own mascot | A little character of your own on the dashboard. You describe it or add photos, and your AI draws it. | Needs the Dashboard. |

**Not sure? Start with** Core memory, Dreaming and the Dashboard. You can add or remove a part later with `mind modules add <part>` and `mind modules remove <part>`. Each part has a short guide in `docs/modules/`.

### What it looks like

<p>
  <img src="docs/images/leads.png" width="74%" alt="Leads in the light theme, with made-up data">
  <img src="docs/images/phone.png" width="23%" alt="The same dashboard on a phone">
</p>

Every name and number in these pictures is made up. So is Pip the fox. Yours can be anything: describe it or add photos during setup, your AI draws it, and the dashboard takes its colour.

## Handy commands

Your AI can run all of these for you. They work without it too.

| You want to | Run |
|---|---|
| Find something you said | `mind search <words>` |
| See what it knows about you | `mind facts` |
| Save a fact yourself | `mind remember "<fact>"` |
| See where a fact came from | `mind why <fact id>` |
| Make it forget | `mind forget <fact id>` |
| Give your memory to an AI that cannot connect | `mind pack --short --copy` |
| Open the dashboard | `mind bridge --open` |
| Check everything is healthy | `mind doctor` |
| Add or remove a part | `mind modules add <part>`, `mind modules remove <part>` |

`mind help` lists the rest.

## What it needs, and its limits

- A Mac or a Linux computer. Windows works only through WSL, and that is untested. On Linux, the path to your home folder must not contain a space.
- Node 24.15 or newer.
- Search by meaning needs a small model file on your disk: about 37 MB (small, English, the default), none (then search matches words only), or about 334 MB (large, many languages, wants plenty of memory). You choose during setup.
- Without an AI plan or a local model, these work: saving your chats, searching them, and facts you save by hand. These do not: learning facts from your chats, and dreaming. Those need a model to read text.
- Mindspace does not make your AI smarter. It gives it a memory, and it measures how well that memory answers (`mind eval`).

## Privacy

```mermaid
flowchart LR
    A["Your chats, facts,<br/>search and dashboard<br/>on your computer"]:::main
    A -- "only when a job needs<br/>a model to read text" --> P["The AI you chose<br/>(or a local one: nothing leaves)"]:::soft
    A -- "only if you turn it on" --> T["Your Telegram bot,<br/>your own server"]:::soft
    A -- "never" --x W["The makers of Mindspace"]:::plain
    classDef main fill:#C4531A,stroke:#8F3A0E,color:#FFFFFF
    classDef soft fill:#FFF0E4,stroke:#E9702A,color:#2A1A12
    classDef plain fill:#F2F2F4,stroke:#9A9AA5,color:#1C1C22
```

- Your memory is plain files in a folder on your computer (`~/mindspace-memory` by default). Nothing is uploaded to the project or to anyone else by Mindspace itself.
- Keys, tokens and labelled passwords are cut out of what is saved. This is pattern matching, so it is a safety net and not a promise: do not paste secrets into chats. The secrets Mindspace itself needs (a bot token, a mail password) live in the Keychain on a Mac, or in an owner-only folder on Linux, and are never printed.
- Saving, searching and the dashboard on your computer send nothing anywhere. Meaning search runs on a model file on your disk.
- Text goes to an AI provider only when a job needs a model to read it: learning facts from your finished chats, nightly dreaming, and any chat you start with the assistant. It goes to the AI you chose (your Claude plan, your Codex plan, or a model on your own machine). With a local model, nothing leaves your computer.
- Telegram, mail, calendar and the server are off unless you turn them on, and each talks only to the service it is named for. See [`docs/security.md`](docs/security.md) and [`docs/faq.md`](docs/faq.md).
- Found a security problem? Please report it privately: [`SECURITY.md`](SECURITY.md) says how.

## Licence, in plain words

Mindspace is source-available and free to use. The licence is MIT with the Commons Clause on top. You may use it, read it, change it, share it and build your own products on it. You may not sell Mindspace itself, or a service that is mostly Mindspace, for money without the author's permission. This is not an "open source" licence, so please do not call it one. The full text is in [`LICENSE`](LICENSE). If you send in a change, the terms are in [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Read more

- [`AGENTS.md`](AGENTS.md): what your AI reads. It also explains how the code is laid out.
- [`docs/how-it-works.md`](docs/how-it-works.md): the idea in five short points.
- [`docs/chatgpt.md`](docs/chatgpt.md): bringing in your ChatGPT history, now or later.
- [`docs/faq.md`](docs/faq.md): moving, deleting, updating, uninstalling.
- [`docs/security.md`](docs/security.md): what can go wrong and what stops it.
- [`docs/modules/`](docs/modules/): one guide per part.
- [`CONTRIBUTING.md`](CONTRIBUTING.md): how to report a bug or send a change.
- [`CHANGELOG.md`](CHANGELOG.md): what is new.
