# Nikita Obraztsov — academic website

Bilingual Hugo website: https://nikitaobraztsov.com/.

## Working on either Mac

1. In GitHub Desktop, Fetch origin and Pull origin before editing. Do not copy an old checkout over the current repository.
2. Open the repository root as the Obsidian vault. Disable Wikilinks and automatic link updates (Hugo URLs differ from filesystem paths).
3. In Terminal, from the repository root, run:

   ```bash
   hugo server -D --port 1313 --disableFastRender
   ```

   Preview English at http://localhost:1313/ and Russian at http://localhost:1313/ru/. Stop with Ctrl+C.
4. Check the production build and internal links: `python3 scripts/check_links.py`.
5. Review the diff, commit and push in GitHub Desktop. [GitHub Actions](https://github.com/nikobraztsov/nikobraztsov.github.io/actions) builds with Hugo Extended 0.162.1 and validates internal links before deployment.

## Content

| English | Russian |
|---|---|
| `content/news/` | `content-ru/news/` |
| `content/media/` | `content-ru/smi/` |
| `content/texts/` | `content-ru/texts/` |
| `content/about/index.md` | `content-ru/about/index.md` |
| `content/research/index.md` | `content-ru/research/index.md` |
| `content/publications/index.md` | `content-ru/publications/index.md` |
| `content/talks/index.md` | `content-ru/talks/index.md` |

New Markdown filenames end in `-en.md` or `-ru.md`; use a shared `slug` and `translationKey` for paired posts. Example:

```yaml
---
title: "Example"
date: 2026-11-26
slug: "example"
translationKey: "example"
description: "Short description."
tags: ["research"]
draft: false
---
```

Use first person in personal writing, neutral bibliographic entries for publications and event records. Preserve existing URLs; do not rename old pages without checking aliases and links. Place PDFs/images in `static/` and link to `/docs/file.pdf`, `/images/file.jpg`, or `/cv.pdf` (never `/static/`). Update `static/cv.pdf` and `static/cv-ru.pdf` under their existing filenames. Do not commit generated `public/` or local workspace files. Back up files before destructive edits.

## Analytics and formula rendering

- `data/analytics14.json` controls GoatCounter and optional Search Console HTML verification. Analytics is disabled initially. To activate it, create a GoatCounter account, enter its account name, and set `enabled` to `true`. Keep individual pageview storage disabled and the dashboard private. Review the applicable privacy rules before activation. Analytics scripts appear only in production output, and counting is restricted to the public site hostname.
- To render formulas on a new page, add `math: true` to that page's front matter. The rest of the site does not load KaTeX.
- The original portrait remains in `static/picture.jpeg`; the homepage uses the resized copy in `static/images/profile-528.jpg`. Update both when changing the portrait.
- For a production-quality check, run `hugo --environment production --destination /tmp/site-quality-build`, followed by `python3 scripts/check_site_quality.py --site-dir /tmp/site-quality-build` (add `--analytics` when enabled).

## Credits and license

Based on [Pascal Michaillat's academic Hugo template](https://github.com/pmichaillat/hugo-website) and [PaperMod](https://github.com/adityatelange/hugo-PaperMod). See the [original template documentation](https://pascalmichaillat.org/b/) and [MIT license](LICENSE.md). Author content and third-party media may have separate rights.
