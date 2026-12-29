# askaric.github.io

Aric's personal blog, <https://askaric.github.io>, built with [Astro](https://astro.build) and deployed to GitHub Pages on every push to `main`.

## Write an article

```
npm run new tidb/ticdc/my-note "My note"
```

This creates `src/content/articles/tidb/ticdc/my-note.md`, published at `/tidb/ticdc/my-note/`. The first folder is the category: `tidb` or `posts`. Others can be added in `src/consts.ts`. Below an article, those in the same folder are suggested first.

```markdown
---
title: My note
description: One sentence. It opens the article, and search results and link previews show it.
pubDate: 2026-01-31
updatedDate: 2026-02-28 # optional
tags: [TiDB, TiCDC] # the topics beside the article
keywords: [resolved ts] # optional, extra search terms
draft: true # shown by `npm run dev` only, delete the line to publish
---
```

- In VS Code, paste a screenshot into the article: it is saved in `src/assets/articles/my-note/` and linked. Pictures are resized and compressed during the build. On their own line they all have the same width, 848 px, so use files at least that wide: smaller ones look blurred. `![alt](path "caption")` adds a caption. The repository is public: export phone photos without their location, and cover the names of customers in screenshots.
- The cover on the home page is the first picture or diagram in the article. Without one, it shows the opening words. The newest article of a category is large, and with more than 13, the older ones become lines of text.
- ` ```go title="pkg/broker.go" ` shows the file name above the code. Blocks longer than 32 lines start folded.
- ` ```mermaid ` code blocks become diagrams, and `$$` blocks become formulas.
- About and other standalone pages are in `src/content/pages/`. A list item that starts with a picture becomes a row: picture, a line of small print, text. See the certificates in `about.md`.

## Commands

Needs Node 22.23.4 or newer.

| Command           | What it does                                                        |
| :---------------- | :------------------------------------------------------------------ |
| `npm run dev`     | Local preview with live reload. Search only works after a build.    |
| `npm run build`   | Builds the site and its search index into `dist/`                   |
| `npm run preview` | Serves `dist/`                                                      |
| `npm run check`   | Type and frontmatter check                                          |
| `npm test`        | Checks links, old URLs and the sitemap in `dist/`. Run after build. |

## Other files

- `.env` holds the Google Tag Manager and GA4 IDs. Analytics only runs in production builds.
- The address of the site is in `astro.config.mjs`, `public/robots.txt` and `tests/build.test.mjs`. To use an own domain, change it there and set the domain in the Pages settings of the repository.
- `tests/old-urls.txt` lists the `/en/` and `/zh/` URLs of the earlier bilingual site, which must keep redirecting.
