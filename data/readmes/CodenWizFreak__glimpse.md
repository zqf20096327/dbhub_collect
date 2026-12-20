<div align="center">

<br>

<img src="usr/share/icons/hicolor/scalable/apps/glimpse.svg" alt="Glimpse" width="180" height="180" />


<h1>Glimpse</h1>

<p><strong>Local-first semantic search for your files, screenshots and PDFs on the Linux desktop.</strong></p>

<p>Find a file by what is <em>inside</em> it: the text in a screenshot, a sentence in a PDF, or what a photo <em>shows</em>.<br>
Everything runs on your CPU. No cloud, no accounts, no telemetry.</p>

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Release](https://img.shields.io/badge/release-v1.0.0-2EA44F?style=flat-square)](https://github.com/CodenWizFreak/glimpse/releases/latest)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![GTK4](https://img.shields.io/badge/GTK-4.10%2B-4A86CF?logo=gnome&logoColor=white)](https://gtk.org/)
[![Libadwaita](https://img.shields.io/badge/Libadwaita-1.4%2B-3584E4?logo=gnome&logoColor=white)](https://gnome.pages.gitlab.gnome.org/libadwaita/)
[![ONNX Runtime](https://img.shields.io/badge/ONNX%20Runtime-CPU%20only-2EA44F?logo=onnx&logoColor=white)](https://onnxruntime.ai/)
[![Privacy](https://img.shields.io/badge/privacy-100%25%20local-2EA44F?style=flat-square)](#privacy--storage)
[![Platform](https://img.shields.io/badge/Platform-Linux-FCC624?logo=linux&logoColor=black)](#supported-distributions)
[![No GPU needed](https://img.shields.io/badge/GPU-not%20required-F2B01E?style=flat-square)](#why-glimpse)

<br>

</div>

## Content

- [Overview](#overview)
- [Why Glimpse](#why-glimpse)
- [Features](#features)
- [Supported Distributions](#supported-distributions)
- [Installation](#installation)
  - [Debian, Ubuntu & Derivatives (.deb)](#debian-ubuntu--derivatives-deb)
  - [Fedora](#fedora)
  - [openSUSE](#opensuse)
  - [Arch Linux & Derivatives](#arch-linux--derivatives)
  - [Run from the source tree (no install)](#run-from-the-source-tree-no-install)
- [First Run](#first-run)
- [Using Glimpse](#using-glimpse)
  - [Searching](#searching)
  - [Search operators](#search-operators)
  - [Keyboard shortcuts](#keyboard-shortcuts)
  - [Getting good visual results](#getting-good-visual-results)
  - [Binding a global shortcut](#binding-a-global-shortcut)
- [Settings](#settings)
- [Command Line](#command-line)
- [Advanced](#advanced)
- [How It Works](#how-it-works)
- [Privacy & Storage](#privacy--storage)
- [Troubleshooting](#troubleshooting)
- [Uninstalling](#uninstalling)
- [Development](#development)
- [Acknowledgements](#acknowledgements)
- [License](#license)

## Overview

**Glimpse** is a Spotlight-style search window for the Linux desktop, built with **GTK4**, **Libadwaita** and **Python**. Press a shortcut, type what you remember, press <kbd>Enter</kbd>, and Glimpse finds the file: a screenshot of an error message, the PDF with a particular paragraph, the photo of a dark terminal window, a receipt on a wooden table.

A low-priority background indexer (a `systemd --user` service) watches the folders you choose, reads text out of images with OCR, extracts text from documents, and computes a compact visual "meaning" vector for every image with a small CLIP-style model. Search combines all of these signals, entirely on your machine.

## Why Glimpse

Most Linux file search is either **filename search** or **text-only indexing**. Neither can answer "that screenshot with the red build error", and neither can find a photo by what is in it.

| | Filename search | Text indexers (Tracker, Recoll, ...) | **Glimpse** |
| :--- | :---: | :---: | :---: |
| Finds files by name | Yes | Yes | **Yes** |
| Finds text inside documents / PDFs | No | Yes | **Yes** |
| Reads text inside screenshots and photos (OCR) | No | Usually not | **Yes** |
| Finds images by what they *show* ("dark terminal window") | No | No | **Yes** |
| Whitespace-tolerant OCR matching (`exit code 37` finds `exitcode37`) | No | No | **Yes** |
| Runs fully offline, no account, no telemetry | Yes | Yes | **Yes** |
| Needs a GPU or PyTorch | n/a | n/a | **No** (CPU + ONNX Runtime) |

What sets it apart in practice:

- **One box, three kinds of search.** Exact text (SQLite FTS5 with BM25), whitespace-insensitive OCR matching, and visual similarity are fused with Reciprocal Rank Fusion, with the balance chosen from what you typed.
- **Honest relevance, no filler.** Visual matches are only kept when they clearly stand out from the rest of your photos for that query. A query that matches nothing shows nothing, instead of the "least bad" results.
- **Gentle on your laptop.** The indexer runs at `nice 19` with idle I/O priority, caps its own threads, pauses on low battery or high load, and never re-processes files that have not changed. Renamed or moved files are recognised by a content hash and are not re-analysed.
- **Light by design.** No Electron, no PyTorch, no vector-database server. Python, GTK4, ONNX Runtime and SQLite.
- **Your data stays yours.** Index, thumbnails and models live in your home directory. Nothing is ever uploaded.

## Features

- **Hybrid search (text + OCR + visual)**
  - Full-text search over filenames, OCR text and document text with BM25 ranking and prefix matching.
  - **OCR with glued-word repair**: OCR engines often drop spaces. Glimpse stores a whitespace-free copy of the text so `exit code 37` still finds `Buildfailed:exitcode37`.
  - **Visual search** with Apple's MobileCLIP (S0 or S2): describe an image in words (`receipt on a wooden table`, `sunset over water`, `blue circuit diagram`).
  - Query intent is detected automatically: quotes, numbers, error codes and extensions favour exact text; descriptive phrases favour visual meaning.
- **Smart results**
  - First 16 results appear instantly; **Show more** (or <kbd>Down</kbd> past the last row) appends the next 16 of the *same* ranking, with no re-ranking.
  - Relevance tiers (strong / possible / weak) judged against *your* collection, shown as a score pill on every result (`Exact`, `OCR`, `Visual 0.27`).
  - A new search cancels the previous one inside the engine, so fast typing never builds a backlog.
- **Understands photo queries**
  - Negation: `beach without people`, `empty road`, `no cars` (a soft penalty, never a hard filter).
  - Counts: `three people`, `a couple`, `two dogs` (uses an optional detector when installed; numbers are never searched as text).
  - Colours, poses and relations are parsed (`red car`, `person standing`, `dog near a car`).
  - Text queries such as `no such file` stay ordinary text searches.
- **Many file types**
  - Images (PNG, JPEG, WebP, ...), screenshots, **PDFs** (text layer, plus OCR of scanned pages), plain text and source code, Markdown, CSV, JSON, logs, and **DOCX / PPTX / EPUB**.
- **Photo details, no extra models**
  - Brightness, blur hint, near-duplicate hash and EXIF capture date/camera are stored at index time. `after:` / `before:` use the EXIF date when there is one. Optional "fold near-duplicate bursts" (nothing is ever deleted).
- **Spotlight-style UI**
  - Split view: results on the left, a live preview inspector on the right with extracted text and highlighted query terms.
  - Filter chips (All, Images, Screenshots, PDFs, Docs, Code/Text), pulsing status dot for indexing state, a playful loading animation while a search runs.
  - **Dark (default), Light, or Match system** theme.
  - Copy an image or file to the clipboard, copy extracted text, open the file or its folder, exclude a folder or remove a file from the index with a right-click.
- **Background daemon**
  - `systemd --user` service with inotify watching, debounced events (half-written downloads are ignored), content-hash move detection, battery/load throttling, and a bounded memory footprint.
- **Privacy & control**
  - Only the folders you choose are indexed. Built-in ignores (`node_modules`, `.git`, `.venv`, `__pycache__`, `.cache`, `*.tmp`, `*.part`, ...) plus per-folder `.glimpseignore` files.
  - One-click **Purge Index & Thumbnails**, and `glimpse --reset-data`.
- **Developer-friendly**
  - Headless search with JSON output, built-in diagnostics (`--doctor`), a self-test suite (`--selftest`, `--selftest-ui`), a retrieval-quality evaluation harness (`--eval`) and a synthetic benchmark (`--bench`).

## Supported Distributions

Glimpse needs **Python >= 3.10**, **GTK >= 4.10** and **Libadwaita >= 1.4**. Any distribution that ships those can run it.

| Distribution family | Releases (GTK 4.10+ / Libadwaita 1.4+) | Install method |
| :--- | :--- | :--- |
| **Ubuntu** (and official flavours) | 24.04 LTS and newer | `.deb` |
| **Debian** | 13 "Trixie", Testing, Sid | `.deb` |
| **Linux Mint / LMDE** | Mint 22+ / LMDE 7+ | `.deb` |
| **Pop!_OS, elementary OS, Zorin OS, KDE neon** | releases based on Ubuntu 24.04+ | `.deb` |
| **Fedora** | 39 and newer | `install.sh` |
| **openSUSE** | Tumbleweed | `install.sh` |
| **Arch Linux** and derivatives (Manjaro, EndeavourOS, ...) | rolling | `install.sh` |

> **Tested on:** Ubuntu 24.04 (GNOME, Python 3.12). Other rows follow from the library versions those releases ship; they have not all been tested individually. If something does not work on your distribution, please open an issue with the output of `glimpse --doctor`.
>
> **Too old:** Debian 12 and older, Ubuntu 22.04 and older, Linux Mint 21 and older, Fedora 38 and older ship older GTK/Libadwaita than Glimpse needs.
>
> **Desktops:** works on GNOME, KDE Plasma, XFCE and others. Wayland does not allow applications to register global hotkeys, so you bind `glimpse --toggle` to a key once in your desktop settings (see [Binding a global shortcut](#binding-a-global-shortcut)).

## Installation

Glimpse downloads two kinds of things once:

1. **Python extras** (ONNX Runtime, tokenizers, PyMuPDF, RapidOCR, ...) are installed into a private folder, `<install dir>/glimpse/vendor`. They never touch your system Python. This needs network access during installation (~270 MB, mostly OpenCV and NumPy).
2. **Visual-search models** are downloaded by `glimpse --install-models` (MobileCLIP-S0 ~85 MB, S2 ~210 MB) from Hugging Face at a pinned commit and verified by SHA-256. Without models, text, OCR and filename search still work.

### Debian, Ubuntu & Derivatives (`.deb`)

1. Download `glimpse_1.0.0_all.deb` from the [Releases page](https://github.com/CodenWizFreak/glimpse/releases).
2. Install it with `apt`, which also pulls the required system packages:

```bash
sudo apt install ./glimpse_1.0.0_all.deb
```

3. Download the visual-search model (as your normal user, not root) and start Glimpse:

```bash
glimpse --install-models
glimpse
```

The indexer service is enabled for every user and starts at your next login. To start it right now:

```bash
systemctl --user enable --now glimpse-daemon
```

> If the install ran without network access, the Python extras were skipped. Re-run `sudo apt reinstall glimpse` once you are online.

### Fedora

1. Install the system dependencies:

```bash
sudo dnf install git python3 python3-pip python3-gobject gtk4 libadwaita python3-numpy python3-pillow
```

2. Get the source and install (system-wide into `/usr/local`, or add `--user` for a per-user install without root):

```bash
git clone https://github.com/CodenWizFreak/glimpse.git
cd glimpse
sudo ./install.sh              # or: ./install.sh --user
```

3. Download the model and start Glimpse:

```bash
glimpse --install-models
glimpse
systemctl --user daemon-reload && systemctl --user enable --now glimpse-daemon
```

### openSUSE

1. Install the system dependencies:

```bash
sudo zypper install git python3 python3-pip python3-gobject python3-gobject-Gdk \
    typelib-1_0-Gtk-4_0 typelib-1_0-Adw-1 python3-numpy python3-Pillow
```

2. Get the source and install:

```bash
git clone https://github.com/CodenWizFreak/glimpse.git
cd glimpse
sudo ./install.sh              # or: ./install.sh --user
```

3. Download the model and start Glimpse:

```bash
glimpse --install-models
glimpse
systemctl --user daemon-reload && systemctl --user enable --now glimpse-daemon
```

### Arch Linux & Derivatives

1. Install the system dependencies:

```bash
sudo pacman -S git python python-pip python-gobject gtk4 libadwaita python-numpy python-pillow
```

2. Get the source and install:

```bash
git clone https://github.com/CodenWizFreak/glimpse.git
cd glimpse
sudo ./install.sh              # or: ./install.sh --user
```

3. Download the model and start Glimpse:

```bash
glimpse --install-models
glimpse
systemctl --user daemon-reload && systemctl --user enable --now glimpse-daemon
```

> `install.sh` checks your GTK / Libadwaita / Python versions before installing and tells you what is missing. Useful options: `--user` (install into `~/.local`, no root), `--prefix DIR`, `--no-pip` (skip the Python extras and install them yourself), `--no-check`.

### Run from the source tree (no install)

On any distribution with the system packages above:

```bash
git clone https://github.com/CodenWizFreak/glimpse.git
cd glimpse
pip install --user onnxruntime numpy Pillow tokenizers pymupdf rapidocr-onnxruntime watchdog
./usr/bin/glimpse --selftest
./usr/bin/glimpse --install-models
./usr/bin/glimpse
```

To build the `.deb` yourself on Debian/Ubuntu: `sudo apt install dpkg-dev && ./build_deb.sh`.

## First Run

1. **Pick folders.** The first launch shows a short setup card. Defaults are `~/Pictures`, `~/Documents` and `~/Downloads`. Only folders you add are ever indexed. Change them any time in **Settings**.
2. **Download the model** (if you did not run `glimpse --install-models`). The card shows a progress bar and verifies the SHA-256 before anything is used.
3. **Let it index.** The pulsing dot next to the search bar shows indexing activity. You can search immediately; results improve as indexing proceeds. Indexing is incremental: a file whose size and modification time are unchanged is skipped, so restarting or re-scanning never starts from zero.

Indexing a large library (tens of thousands of images) takes a while on a laptop CPU by design, because it runs at the lowest priority. You can pause it any time with `glimpse --pause` (and `glimpse --resume`).

## Using Glimpse

### Searching

Type your query and press <kbd>Enter</kbd>. (Typing alone never searches, so the window stays calm while you think; while a search runs the window pauses with a small animation.)

| You want | Try |
| :--- | :--- |
| A screenshot of an error | `permission denied`, `exit code 37` |
| A specific sentence in a PDF | `"lease termination clause"` |
| An image by description | `dark terminal window`, `receipt on a wooden table`, `sunset over water` |
| Photos with several people | `three people standing in front of a house` |
| Without something | `beach without people`, `empty road` |
| Only PDFs from this month | `invoice type:pdf after:30d` |
| Newest files in a folder | `in:Downloads type:image` (operators only: newest first) |

Photo results show a score pill (for example `Visual 0.27`). If weak matches clutter the list, raise **Settings > Visual search > Match strictness**.

### Search operators

| Operator | Meaning | Example |
| :--- | :--- | :--- |
| `type:` / `kind:` | `image` (also `photo`), `screenshot`, `pdf`, `doc` (`docs` includes PDFs), `text`, `code` (comma separated) | `type:pdf,image` |
| `ext:` | file extensions | `ext:py,rs` |
| `path:` | path contains | `path:invoices`, `path:"tax 2026"` |
| `in:` | folder name | `in:Downloads` |
| `after:` / `before:` | a date (`2026-01-01`) or a relative window (`7d`, `2w`, `6m`) | `after:2026-01-01 before:2026-06-01` |
| `"..."` | exact phrase | `"exit code 37"` |

### Keyboard shortcuts

| Keys | Action |
| :--- | :--- |
| <kbd>Enter</kbd> (in the search box) | Run the search |
| <kbd>Down</kbd> / <kbd>Up</kbd> | Move from the search box into the results; <kbd>Down</kbd> past the last row loads more |
| <kbd>Enter</kbd> (after arrowing into the list) | Open the selected file |
| <kbd>Ctrl</kbd>+<kbd>C</kbd> | Copy the image or file |
| <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>C</kbd> | Copy the extracted text |
| <kbd>Ctrl</kbd>+<kbd>O</kbd> | Open the containing folder |
| <kbd>Ctrl</kbd>+<kbd>K</kbd> or <kbd>/</kbd> | Focus the search box |
| <kbd>Esc</kbd> | Hide the window |

Right-click a result to **exclude its folder** or **remove it from the index** (the file itself is never touched).

### Getting good visual results

Visual search embeds images and your words into the same space and ranks by similarity. It is good at **things, scenes and looks** ("sunset over water", "two people at a wedding"). It cannot know **who** anyone is: "my parents" or "Rahul" look like any other adults to the model. What helps:

- **Put names in file or folder names** (`diwali_mom_dad.jpg`): filename matches are exact and rank first.
- **Describe what is visible**, not who it is: "older couple standing with a young man in front of a house".
- **Choose the model that fits your machine:**

| Model (Settings > Visual search) | ImageNet zero-shot | Download | Notes |
| :--- | :---: | :---: | :--- |
| MobileCLIP-S0 (default) | 67.8 % | ~85 MB | fastest indexing |
| MobileCLIP-S2 | 74.4 % | ~210 MB | more accurate, slower to index (roughly 2-3x) |

Accuracy figures come from Apple's model cards. Switching model or **Image framing** re-processes your images in the background at low priority; text, OCR and filename search keep working meanwhile, and Settings always asks first.

### Binding a global shortcut

Wayland does not let applications grab global hotkeys, so bind the command yourself once:

- **GNOME:** Settings > Keyboard > View and Customize Shortcuts > Custom Shortcuts > add `glimpse --toggle` (for example <kbd>Super</kbd>+<kbd>Space</kbd>).
- **KDE Plasma:** System Settings > Shortcuts > Add Command > `glimpse --toggle`.
- **XFCE:** Settings > Keyboard > Application Shortcuts > add `glimpse --toggle`.

The first toggle starts the window (about a second); later ones are instant. Settings contains a copyable version of this command.

## Settings

Open it with the gear icon.

| Section | What you can do |
| :--- | :--- |
| **Status** | Indexer state and why it may be waiting (battery, load), Start / "Index anyway". |
| **Global shortcut** | A copyable `glimpse --toggle` command and where to bind it. |
| **Folders** | Add or remove watched folders; manage excluded folders. |
| **Indexing** | Pause / resume indexing. |
| **Visual search** | Model (S0 / S2), image framing (centre crop / whole image / letterbox), smarter short queries, match strictness. |
| **Behaviour** | Hide the window after opening a file. |
| **Appearance** | Theme: Dark, Match system, Light. |
| **Storage and models** | Index size, thumbnails, installed models, **Purge Index & Thumbnails**. |

## Command Line

| Command | Description |
| :--- | :--- |
| `glimpse` | Open the search window |
| `glimpse --toggle` | Show or hide the window (bind this to a key) |
| `glimpse --query "<text>" [--json] [--limit N]` | Headless search from the terminal |
| `glimpse --index <path>` | Index a file or folder now |
| `glimpse --status` | Index counts, database size, daemon state |
| `glimpse --pause` / `--resume [--force]` | Pause or resume indexing (`--force` ignores battery/load) |
| `glimpse --daemon` | Run the background indexer in the foreground |
| `glimpse --install-models [--model s0\|s2]` | Download and verify the models |
| `glimpse --verify-models` | Re-hash installed models against their pins |
| `glimpse --use-model s0\|s2` | Switch model (re-embeds images in the background) |
| `glimpse --reocr` | Re-read text in already indexed images (optional, CPU heavy, low priority) |
| `glimpse --profile [lightweight\|balanced\|advanced]` | Show or apply a resource profile |
| `glimpse --doctor` | Read-only diagnosis of installation, models, indexer, limits and logs |
| `glimpse --selftest` | Headless self-test suite |
| `glimpse --selftest-ui` | GTK UI tests (needs a display, e.g. `xvfb-run -a glimpse --selftest-ui`) |
| `glimpse --eval DIR --cases FILE` | Measure retrieval quality on your own photos |
| `glimpse --bench` | Synthetic search-latency benchmark |
| `glimpse --reset-data [--everything] [--yes]` | Delete the index (and with `--everything`, settings, models and logs) |
| `glimpse --version` | Print the version |

`man glimpse` has the full reference.

## Advanced

Everything here is optional and off unless you turn it on.

### Resource profiles

`glimpse --profile balanced` applies a bundle of existing settings (background threads derived from your CPU count, regional crops, detector, pose, near-duplicate folding). Profiles never change the model or framing, so switching one never re-embeds your photos. Restart the daemon for thread limits to take effect.

### Optional people / object detector and pose estimation

Glimpse can use a YOLO-style ONNX detector to count people and objects (`three people`) and a pose model for `standing` / `sitting` / `lying`. They are **not bundled and not downloaded**, because the popular YOLOv8/11 weights are, to our knowledge, AGPL-3.0: check the licence of any model you use.

- Detector: `~/.local/share/glimpse/models/detector/detector.onnx` (or set `detector_model`; `"detector": "off"` disables).
- Pose: `~/.local/share/glimpse/models/pose/pose.onnx` (`"pose": "off"` disables).
- A missing or failed detection is recorded as *unknown*, never as "no people". Photos without detector data are never penalised.
- Only the decoding logic has been tested, with synthetic model output. It has not been run against a real detector model.

### Regional crops for wide photos

`"regions": true` in the config adds 2-4 extra vectors for very wide or tall photos, so a person at the edge of a panorama is found. It is off by default because no benefit has been measured yet: compare with `glimpse --eval DIR --cases cases.json --fits letterbox,letterbox+regions` and enable it only if it wins on your photos.

### Measure instead of guessing

```bash
glimpse --install-models --model s2
glimpse --eval ~/Pictures/sample --cases cases.json --models s0,s2 --fits crop,squash,letterbox --show
```

`cases.json` maps a query to path fragments of the files that should be found, for example `{"beach sunset": ["goa_"], "parents": ["diwali_mom_dad"]}`. The harness reports hit@k, Recall@10/50/100/200, Precision@10/50, MRR, the engine's own candidate-pool size and speed per image, for every model x framing combination, on a sample folder, without touching your index.

### Benchmark

`glimpse --bench` measures the search engine with synthetic vectors (it does not measure the models). On a 16-thread laptop (Ryzen-class, Python 3.12), search over 10,000 images took a median of about 13 ms and over 50,000 images about 73 ms, with follow-up pages in well under a millisecond; a cold start imported in about 114 ms. These are engine-only numbers: **text/image embedding, OCR and detector speed depend on your CPU and are not covered**, and indexing a large photo library with real models takes considerably longer.

## How It Works

```text
 folders --> watcher (inotify) --> indexer (background, nice 19)
                                      |-- OCR (RapidOCR / PP-OCR ONNX)       --> ocr_text + whitespace-free copy
                                      |-- PDF / text / DOCX / PPTX / EPUB    --> doc_text
                                      |-- MobileCLIP vision encoder          --> 512-d float16 vector per image
                                      '-- metadata (EXIF, blur, hash ...)
                                             |
                          SQLite (WAL): files + FTS5 + trigram index
                                             |
 query --> intent parser --> FTS5 (BM25) + trigram OCR + visual cosine --> RRF fusion --> relevance tiers --> pages
```

- **Embeddings:** MobileCLIP-S0/S2 (ONNX, CPU) -> 512-dimensional L2-normalised vectors stored as `float16`.
- **Ranking:** Reciprocal Rank Fusion with intent-based weights; visual similarity is calibrated against the median/MAD of your filtered collection so "relevant" means "stands out in *your* photos".
- **Index:** a single SQLite database in WAL mode. The UI reads while the daemon writes; every write goes through one serialised path.
- **Safety:** decompression-bomb limits, strict per-file error handling (a bad file is marked `skipped` and never retried forever), no following of directory symlinks, no crossing filesystem boundaries, thumbnails capped at 256 px.

## Privacy & Storage

- **Everything is local.** No accounts, no telemetry, no cloud.
- **Network use is limited to two things you trigger:** installing the Python extras (package installation, via pip) and `glimpse --install-models` (Hugging Face, pinned commit, SHA-256 verified). Searching and indexing never use the network.
- **Where your data lives:**

| What | Where |
| :--- | :--- |
| Index database | `~/.local/share/glimpse/glimpse.db` |
| Models | `~/.local/share/glimpse/models/` |
| Log | `~/.local/share/glimpse/glimpse.log` (rotated at 5 MB) |
| Settings | `~/.config/glimpse/config.json` |
| Thumbnails | `~/.cache/glimpse/thumbs/` |

Your files are only ever read. Glimpse never modifies, moves or deletes them.

## Troubleshooting

| Symptom | Fix |
| :--- | :--- |
| Anything odd | `glimpse --doctor` explains most problems (indexer down, models missing, inotify limit, OCR missing). Include its output in bug reports. |
| `glimpse` says GTK bindings are unavailable | Install the system packages for your distribution (see [Installation](#installation)). |
| No results for images by description | Models not installed: `glimpse --install-models`, then `glimpse --status`. |
| Visual search says "embedder unavailable" | Run `glimpse --doctor`; the line `daemon error [models]` shows why. Then `systemctl --user restart glimpse-daemon`. |
| Indexing seems stuck | Below 20 % battery (unplugged) or at high load it pauses by design. `glimpse --status` shows why; `glimpse --resume --force` overrides. |
| Shortcut does nothing the first time | The first `glimpse --toggle` has to start the app (about a second); later ones are instant. |
| Behaviour did not change after an upgrade | A running program keeps its old code. Run `pkill -f '^/usr/bin/python3 /usr/bin/glimpse'`, then `systemctl --user restart glimpse-daemon`. |
| Old screenshots have glued words in their text | New images are fixed automatically; for already indexed ones run `glimpse --reocr`. |
| Light theme looks wrong | Glimpse follows the variant of your GTK theme; make sure the matching light variant is installed, or use the Dark theme. |
| Logs | `~/.local/share/glimpse/glimpse.log`, `journalctl --user -u glimpse-daemon` |

## Uninstalling

Optional first step: delete your index, settings, models and logs (this cannot be undone):

```bash
glimpse --reset-data --everything --yes
```

Then remove the program:

```bash
# Debian / Ubuntu and derivatives
sudo apt remove glimpse        # or: sudo apt purge glimpse

# Fedora, openSUSE, Arch (installed with install.sh) - run from the source directory
sudo ./uninstall.sh            # add --user if you installed with --user, --prefix DIR for a custom prefix
```

Removing the package never deletes your personal data in `~/.local/share/glimpse`, `~/.config/glimpse` and `~/.cache/glimpse`. If you skipped the first step, delete those three folders manually to remove everything.

## Development

```bash
glimpse --selftest                      # headless: database, FTS5, ranking, daemon, IPC, indexer, installer
xvfb-run -a glimpse --selftest-ui       # GTK UI tests (need a display)
./build_deb.sh                          # builds glimpse_<version>_all.deb
```

Source layout (`usr/lib/glimpse/`):

| Package | Contents |
| :--- | :--- |
| `core/` | constants, config, SQLite schema/migrations, model download + verification, resource profiles |
| `search/` | engine (FTS5 + trigram + visual, RRF, relevance tiers), embedder (MobileCLIP), query intent parser |
| `indexing/` | scanner/indexer, inotify watcher, thumbnails |
| `processing/` | OCR, PDF/text/Office parsers, image metadata, optional detector and pose |
| `daemon/` | background service, Unix-socket IPC server and client |
| `ui/` | GTK4/Libadwaita app, backend bridge, views (search, settings, onboarding), stylesheet |
| `diagnostics/` | `--doctor`, `--eval`, `--bench` |
| `tests/` | the suites behind `--selftest` and `--selftest-ui` |

Contributions are welcome: please run `glimpse --selftest` before opening a pull request.

## Acknowledgements

- [MobileCLIP](https://github.com/apple/ml-mobileclip) by Apple (models are downloaded by you and covered by Apple's ML Research Model License; Glimpse does not bundle them).
- [RapidOCR](https://github.com/RapidAI/RapidOCR) and PaddleOCR (PP-OCR) models.
- [ONNX Runtime](https://onnxruntime.ai/), [Hugging Face tokenizers](https://github.com/huggingface/tokenizers), [PyMuPDF](https://pymupdf.readthedocs.io/), [Pillow](https://python-pillow.org/), [NumPy](https://numpy.org/), [SQLite](https://sqlite.org/) with FTS5, [GTK4](https://gtk.org/) and [Libadwaita](https://gnome.pages.gitlab.gnome.org/libadwaita/).

## License

[MIT](LICENSE) © 2026 CodenWizFreak

<div align="center">

<br>

**If Glimpse saves you time, consider giving the repository a star.**

</div>
