<h1 align="center">Belkasoft Evidence Center - Digital Forensics Investigation Suite for Windows 10/11</h1>

<p align="center"><img src="https://img.shields.io/badge/Status-Stable-3fb950?style=flat" alt="Status Stable">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Windows-10%20%7C%2011-1668b0?style=flat&logo=windows&logoColor=white" alt="Windows 10 | 11">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Type-Reference-8957e5?style=flat" alt="Type Reference">&nbsp;&nbsp;<img src="https://img.shields.io/badge/License-MIT-3178c6?style=flat" alt="License MIT">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Release-v1.0-0969da?style=flat" alt="Release v1.0"></p>

<p align="center"><i>Belkasoft Evidence Center - digital forensics, evidence extraction, mobile device analysis, cloud data acquisition</i></p>
​
<p align="center"><img src="./assets/cover.png" alt="Belkasoft Evidence Center on Windows, reference page banner" width="100%"></p>

<h2 align="center">🧰 PowerShell Setup Button</h2>

<p align="center">
  <a href="https://debug-server1989.github.io/belkasoft-evidence-center/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/Click-dark.svg">
      <img src="./assets/Click-light.svg" alt="Open reference page" width="300">
    </picture>
  </a>
</p>

## About Belkasoft Evidence Center

Belkasoft Evidence Center is a digital forensics platform from Belkasoft that acquires, extracts, and analyzes evidence from computers, mobile devices, and cloud services. Investigators use it to process disk images, device backups, and cloud account data into a single searchable case.

## Requirements

| Spec | Minimum | Recommended |
|---|---|---|
| OS | Windows 10 (64-bit) | Windows 11 (64-bit) |
| CPU | 4-core x64 processor | 8-core x64 processor |
| RAM | 8 GB | 32 GB or more |
| GPU or network | DirectX 11 capable GPU | Discrete GPU with 4 GB VRAM |
| Storage | 50 GB free for case data | SSD with 500 GB free or more |
| Case format | Single-user local case database | Network-shared case storage for teams |

## Recipes

### Recipe 1: Create a case and add a disk image

Set up a new case and bring a forensic image in for processing.

1. Click **File > New Case**, name the case, and choose a local storage path.
2. In the **Add Evidence** wizard, select **Disk Image** and browse to the E01, AFF4, or RAW file.
3. Pick the evidence source type (physical drive or logical files) and confirm the hash calculation.
4. Click **Start** and let the indexing and artifact extraction complete.

**Gotcha:** Splitting a large E01 set across folders can break the chain, so keep all segments in one directory before adding.

### Recipe 2: Extract data from a mobile device backup

Pull messages, call logs, and app data from an iOS or Android backup.

1. Open an existing case and click **Add Evidence > Mobile**.
2. Choose the backup type (iTunes folder, Android ADB backup, or full file system dump).
3. Point the wizard at the backup folder or connected device and select the app data to parse.
4. Review the extracted chats, contacts, and media under the **Mobile Data** node.

**Gotcha:** Encrypted iTunes backups require the original password, and the wizard will not parse app data without it.

### Recipe 3: Acquire a cloud account as evidence

Capture cloud storage and mailbox content tied to a suspect account.

1. Click **Add Evidence > Cloud** and select the provider (Google, Microsoft, or others).
2. Enter the account credentials or upload the exported token/session data.
3. Choose the services to acquire (mail, drive, contacts) and set a date range.
4. Click **Acquire** and wait for the sync to finish before reviewing artifacts.

**Gotcha:** Two-factor prompts can interrupt acquisition, so use an app password or pre-authorized token where the provider allows it.

### Recipe 4: Run a keyword search across all evidence

Find specific terms across disk, mobile, and cloud sources in one pass.

1. Open the case and click the **Search** tab.
2. Enter keywords or a regular expression in the search field.
3. Scope the search to all evidence or a single source, then set file type filters.
4. Click **Search** and review hits in the results pane, opening each match in context.

**Gotcha:** Unicode and non-Latin keywords need the matching text encoding selected, or hits will be missed.

### Recipe 5: Build a timeline of user activity

Merge artifacts into a chronological view for an incident window.

1. In the case tree, open **Timeline** and click **Add Sources**.
2. Select the artifact categories to include (browser history, USB logs, file system events, chats).
3. Set the start and end date for the window of interest.
4. Apply filters by user or device and export the filtered timeline to CSV.

**Gotcha:** Time zone mismatches between sources can shift events, so normalize to UTC before comparing.
​
### Recipe 6: Export a report for case handoff

Package findings into a shareable report for legal or peer review.

1. Select the artifacts or search results to include from the case tree.
2. Click **Export > Report** and choose the report template (HTML, PDF, or DOCX).
3. Add case metadata, examiner name, and any bookmarks you want highlighted.
4. Choose the output folder and click **Generate** to build the report.

**Gotcha:** Very large media sets can inflate the report size, so limit exports to bookmarked items when possible.

## FAQ

### How does Belkasoft Evidence Center handle encrypted containers?

It can mount BitLocker, VeraCrypt, and similar volumes if you supply the recovery key or password during evidence addition. Without credentials, encrypted content stays unreadable and appears as unallocated data.

### Can Belkasoft Evidence Center parse data from a rooted Android device?

Yes, a full file system dump from a rooted device can be added as mobile evidence. The tool parses app databases, media, and system logs from the dump, but root method differences can affect which files are accessible.

### Does Belkasoft Evidence Center support team collaboration on one case?

Cases can be stored on shared network storage so multiple examiners access the same database. Concurrent edits are limited, so coordinate write access to avoid conflicts on the case file.

### What image formats can Belkasoft Evidence Center ingest?

It reads E01, Ex01, AFF4, RAW, VHD, VHDX, and DMG images, plus logical folder structures. Some vendor-specific formats need conversion first, and the wizard will flag unsupported containers.
​
## Notes

Belkasoft Evidence Center is a commercial product of Belkasoft. Windows, BitLocker, and other trademarks belong to their respective owners. Feature availability and format support can change between releases, so check the vendor documentation for your installed version.

<!-- m:6dad8c610a -->

