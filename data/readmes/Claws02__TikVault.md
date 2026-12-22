# TikVault — Saved TikTok Organizer

A zero-build, client-side web app you can host for free on **GitHub Pages** to turn saved TikTok links into a searchable, digestible library with TL;DR takeaways, actionable checklists, status tracking, and category digests.

## Deploy to GitHub Pages (Zero Build)

1. Create a new repository on GitHub (e.g. `tikvault`).
2. Upload all files from this folder directly to the repository root (`index.html`, `styles.css`, `app.js`, `manifest.json`, `.nojekyll`, `README.md`).
3. Go to **Settings → Pages**.
4. Under **Build and deployment**, select **Deploy from a branch**, choose `main` and `/ (root)`, then click **Save**.
5. Your app will be live at `https://<your-username>.github.io/<repo-name>/`.

`.nojekyll` is already included so GitHub Pages serves the files directly without Jekyll processing.

## Send a TikTok Link From Your iPhone / iPad

Open **Send From Phone** inside the deployed app to copy your live URL template, then create a 2-step iOS Shortcut:

1. Open the **Shortcuts** app → tap **+** → enable **Show in Share Sheet** (accepts URLs and Text).
2. Add **URL Encode** (on *Shortcut Input*), then add **Open URLs** with:
   `https://<your-username>.github.io/<repo-name>/?url=[URL Encoded Text]`

Now when you tap **Share** on any TikTok video, pick your shortcut and TikVault opens with the link ready, automatically attempting to pull the title, creator, thumbnail, and hashtags via TikTok's public oEmbed endpoint.

## Import Your Existing Saved TikToks

TikVault supports both its own `.json` backups and official **TikTok Data Export** JSON files (containing `Favorite Videos` / `FavoriteVideoList`). Click **Import / Export** inside the app to merge them in — your data stays 100% locally in your browser (`localStorage`).

## Export a Portable Digest

Use **Import / Export → Export .md Digest** to download a clean Markdown file grouped by category with links, TL;DR takeaways, and `- [ ]` checkboxes ready for Obsidian, Notion, or GitHub.
