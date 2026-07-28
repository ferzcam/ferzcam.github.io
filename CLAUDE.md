# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

Personal academic website for Fernando Zhapa-Camacho, built with Jekyll and hosted on GitHub Pages (`ferzcam.github.io`). Content (publications, talks, news, etc.) is stored as Markdown files in Jekyll collections and rendered by Liquid templates.

## Commands

Serve the site locally:

```
bundle exec jekyll serve
```

Regenerate the CV PDF (run from the `cv/` directory):

```
cd cv && ./get_cv.sh
```

`get_cv.sh` runs the Python scripts in `cv/scripts/` to generate `*_py.tex` files, compiles `cv.tex` with `xelatex`, and moves the output to `assets/cv.pdf` (the file served via the site's CV download link). It requires Python (with PyYAML) and a XeLaTeX installation.

## Architecture

### Content lives in Jekyll collections

Defined in `_config.yml`, each collection is a directory of Markdown files with YAML front matter:

- `_preprints/` — unpublished papers (rendered with a "Preprint" badge).
- `_selected_publications/` — featured papers; shown on both the home page (`index.html`) and `papers.html`.
- `_publications/` — additional papers; shown only under "Additional Publications" on `papers.html`.
- `_talks/`, `_upcoming_talks/` — talks, rendered by `talks.html`.
- `_news/` — home-page news feed (`collection: events`); supports an optional `eventurl` to make the headline a link.
- `_awards/`, `_outreach/`, `_teaching/`, `_service/` — CV-only data. These are *not* registered in `_config.yml` and no template reads them; they exist solely so the `cv/scripts/` generators have structured input.

When a preprint is published, move its file from `_preprints/` to `_selected_publications/` (or `_publications/`) and add `venue:` and `paperurl:` to the front matter. Publication entries support these front-matter keys: `title`, `authors`, `date` (`'Mon YYYY'`), `venue`, `venueurl`, `paperurl`, `arxiv`, `codeurl`, `pubicon`, `citation`.

**Every paper entry (preprint or publication) must include a BibTeX entry.** Add the entry as an extensionless file in `_includes/bibtex/` named to match the paper's slug, and set `citation: '<slug>'` in the front matter. This citation powers the per-entry "BibTeX" button (a collapsible box with a copy-to-clipboard control); keep BibTeX free of `{{`/`{%` since `{% include %}` runs it through Liquid.

Each entry also supports `tldr:` — a single plain-language sentence rendered under the author list, so a reader can grasp the paper without opening anything. Entries without it simply render no TL;DR.

The Markdown body of a paper file is its abstract. It is shown through an "Abstract" button that opens a modal (`_includes/abstract-button.html`), alongside the BibTeX button; an entry with an empty body renders no button. Both modals are driven by the same `[data-dialog]` handler in `_includes/footer.html`, where the copy control is optional.

The author string `Fernando Zhapa-Camacho` is bolded automatically by the templates (and CV scripts) — keep the name spelled exactly that way in `authors`.

### Pages and templates

`index.html` (home), `papers.html`, and `talks.html` are the top-level pages; navigation is driven by `header_pages` in `_config.yml` (plus the `cv_download` link, injected directly in `_includes/header.html`). Shared markup is in `_includes/` and the single layout in `_layouts/default.html`.

The publication-item markup lives in `_includes/pub-item.html` and is used by `index.html` (Selected Publications + Preprints) and `papers.html` (all three sections), so a layout change to a publication entry only needs making once. It renders the venue as the badge when `venue:` is set and "Preprint" otherwise, which is why the same include covers all three collections.

### Styling

The site uses the `minima` theme, overridden in two places: `_sass/minima.scss` redefines minima's SCSS variables (`$brand-color`, `$content-width`, breakpoints), and `_sass/main.scss` holds all custom classes (`.button.one`–`.eleven` hover effects, `.pub-item`, `.container`/`.container-spread` flex layouts, `.scrollable-container` news feed). Only buttons `one`, `two`, and `three` are actually used; the rest are unused experiments. Additional plain CSS and the academicons icon font are linked from `assets/css/` via `_includes/head.html`.

### The CV shares the website's data

The scripts in `cv/scripts/` (`publications.py`, `talks.py`, `honors.py`, `teaching.py`, `service.py`, `extracurricular.py`) read the same collection Markdown files (e.g. `../../_selected_publications`, `../../_publications`) and emit LaTeX into `cv/cv/*_py.tex`. As a result, updating a publication's front matter and rerunning `get_cv.sh` keeps the website and the CV PDF in sync. Hand-edited LaTeX (e.g. `cv/cv/education.tex`, header fields in `cv/cv.tex`) is not generated from collections and must be edited directly.

`service.py` builds the `Professional Service` section from two sources: `_service/` holds one file per program-committee invitation (`venue`, `role`, `year`, optional `track`), and entries sharing a venue/role/track are grouped onto one line so a venue that invites you back renders as `2026, 2025`. The flat referee-venue list under "Journal and Conference Reviewing" comes from `_data/reviewing.yml`, in file order.

## Notes

- `*.md~` files are editor backups; Jekyll ignores them. Do not treat them as content.
- The `_site/` directory is generated output — never edit it by hand.
