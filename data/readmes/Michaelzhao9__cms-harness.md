<p align="center">
  <img src="docs/images/banner.svg" alt="CMS Harness: say what you need, the AI builds it as drafts, you publish." width="100%">
</p>

<h3 align="center">One program that is the back end and the back office of every web product you make.<br>The front end comes in as it is and the back end grows to fit it; pages are edited in place like in Figma; the back office changes when you say so.</h3>

<p align="center">
  One program of about 13 MB holds any number of <b>systems</b>: each its own data, its own back end, its own front ends and its own people.<br>
  No back end to write, no admin to build. Data in plain SQLite files. No Node, no Redis, no build step.
</p>

<p align="center">
  <a href="https://github.com/Michaelzhao9/cms-harness/releases"><img alt="Latest release" src="https://img.shields.io/github/v/release/Michaelzhao9/cms-harness?color=f5b700&labelColor=1d1d1f"></a>
  <a href="https://github.com/Michaelzhao9/cms-harness/actions/workflows/ci.yml"><img alt="Tests" src="https://img.shields.io/github/actions/workflow/status/Michaelzhao9/cms-harness/ci.yml?branch=main&label=tests&labelColor=1d1d1f"></a>
  <a href="https://github.com/Michaelzhao9/cms-harness/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/Michaelzhao9/cms-harness?style=flat&color=f5b700&labelColor=1d1d1f"></a>
  <a href="LICENSE"><img alt="License: AGPL-3.0" src="https://img.shields.io/badge/license-AGPL--3.0-1d1d1f"></a>
  <img alt="Rust 1.98+" src="https://img.shields.io/badge/rust-1.98%2B-1d1d1f">
  <img alt="MCP server built in" src="https://img.shields.io/badge/MCP-built%20in-f5b700?labelColor=1d1d1f">
  <a href="https://glama.ai/mcp/servers/Michaelzhao9/cms-harness"><img alt="CMS Harness MCP server on Glama" src="https://glama.ai/mcp/servers/Michaelzhao9/cms-harness/badges/score.svg"></a>
</p>

<p align="center">
  <a href="#-quick-start">Quick start</a> ·
  <a href="#-use-it-as-the-back-end">The back end</a> ·
  <a href="#-the-preview-is-a-canvas">The canvas</a> ·
  <a href="#-systems-and-surfaces">Systems and surfaces</a> ·
  <a href="#-a-back-office-that-bends">The back office</a> ·
  <a href="#-connect-your-agent">Connect your agent</a> ·
  <a href="#-reference">Reference</a> ·
  <a href="README.zh-CN.md">中文</a>
</p>

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="#-use-it-as-the-back-end"><img src="docs/images/clip-backend-en.webp" alt="A bakery's page comes in untouched; the same address changed to /api/breads is answered by the system's own back end; the croissant's price is changed in the back office's Breads table, and the page follows."></a>
      <h3>🧱 Use it as the back end</h3>
      A front end comes in as it is; the API, the tables and the admin pages grow by themselves. Not a line of back end to write.
    </td>
    <td width="50%" valign="top">
      <a href="#-the-preview-is-a-canvas"><img src="docs/images/clip-canvas-en.webp" alt="In the preview a heading is selected and restyled, resized and dragged, text is typed right on the page, the pen puts a picture where the click was, the width switches to phone and the page keeps its own phone layout, and one change is undone from the list of changes."></a>
      <h3>🎨 The preview is a canvas</h3>
      Edit the running page as you would in Figma; what you change is written back into the code.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="#-systems-and-surfaces"><img src="docs/images/clip-systems-en.webp" alt="The name beside the logo switches from the bakery to Shop staff: the whole sidebar changes, and the shop surface, the orders table, the staff and their roles are all its own; then back to the website."></a>
      <h3>🏠 Systems and surfaces</h3>
      One program holds every system, none sharing data; one surface for each kind of user.
    </td>
    <td width="50%" valign="top">
      <a href="#-a-back-office-that-bends"><img src="docs/images/clip-office-en.webp" alt="The Breads table has a pag

[...截断...]

e of its own: sorted by price, searched; a row edited by hand goes live at once; the change is listed below it and taken back with a click."></a>
      <h3>🎛️ A back office that bends</h3>
      Every table gets a page; what doesn't suit you changes when you say so, live only with your yes.
    </td>
  </tr>
</table>

<sub>Everything on screen is the real program running, and the content was built with its own tools.</sub>

A front end is only half of a web product. The other half is writing the API, setting up the database, doing sign-in and permissions, then building an admin for people to manage the data; and once it is handed over, every small change comes back to the developer. CMS Harness takes that whole half.

**Who it's for:** developers and studios who build systems for clients use it to build and hand them over, and after hand-over the client changes things by asking. Schools, small companies and organisations run it on their own server: the data stays with them, protection is built in.

## How it compares

| | Where it runs | What the AI changes | After hand-over, who changes it |
| --- | --- | --- | --- |
| Lovable, Base44 | The vendor's cloud (code can be exported; the editor and AI can't be self-hosted) | The whole app's code | Outside their editor, a developer editing code |
| NocoBase | Your server | Data and data models; screens are assembled in a no-code editor | The owner, in the editor |
| Directus, Strapi, WordPress | Your server | Content and data (AI assistant, MCP) | A developer, for the site and the admin themselves |
| PocketBase | Your server, one file | No AI; you write the front end | A developer |
| **CMS Harness** | **Your server, one file** | **Pages, back ends and their tables, data, and the admin screens themselves, for each system** | **The owner, by asking; nothing goes live without their yes** |

If all you need is internal forms and approval flows, NocoBase is more mature (plugins, workflows) and worth a look first.

## 🚀 Quick start

```sh
curl -O https://raw.githubusercontent.com/Michaelzhao9/cms-harness/main/docker-compose.yml
docker compose up -d
docker compose exec cms-harness cms-harness admin you@example.com   # prints the admin password once; the first admin is the top account
```

Sign in at `http://localhost:4200/admin`. The site is at `http://localhost:4200/`.

Then open **Settings → Chat model**, pick a service, paste a key and press **Detect**. Or pick **ChatGPT** and press **Continue with ChatGPT** to run the chat on your own ChatGPT plan, with no key. That's it: start talking.

<details>
<summary><b>No Docker? Download a binary or build from source</b></summary>

<br>

Download a binary for Linux (x86_64, arm64), macOS (Apple Silicon) or Windows from [Releases](https://github.com/Michaelzhao9/cms-harness/releases), or build it (Rust 1.98 or newer):

```sh
git clone https://github.com/Michaelzhao9/cms-harness.git
cd cms-harness
cargo build --release
./target/release/cms-harness admin you@example.com    # creates an admin and prints its password once
./target/release/cms-harness                          # serves on 127.0.0.1:4200
```

Sign in at `http://127.0.0.1:4200/admin`.
</details>

<details>
<summary><b>Putting it on a real domain</b></summary>

<br>

Set `HC_ORIGIN` to the public address exactly as the browser shows it (`https://example.com`); in `docker-compose.yml` that is the `HC_ORIGIN` line. Then either:

- **HTTPS by the program itself**: point the domain at the server and start it with `HC_TLS=auto`. It listens on 443 and 80 by itself and gets a certificate from Let's Encrypt the first time each of its names is visited, then renews it on its own. Only the environment's own names get one: the site, `www.` before it, the admin's own address, each surface's subdomain and the languages' domains. Port 80 answers Let's Encrypt and sends everything else to https. Ports below 1024 need the right to bind them (`setcap cap_net_bind_service=+ep` on Linux; Docker allows it)