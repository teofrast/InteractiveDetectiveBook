# Library of Branching Stories (Art Project)

**Languages:** **English** | [Русский](README.ru.md) | [Українська](README.uk.md)

> **Status:** All **6 books** across six classic genres are published (over 220 interactive nodes and 36 endings) in **English**, **Russian**, and **Ukrainian**. The project is packaged as a ready-to-deploy static website in [build/](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build).

## Concept
An interactive bookshelf diorama featuring one branching-narrative book per classic genre, illustrated in a unified house style, blending genuine genre craft with subtle deconstruction, per-book reader mechanics, and cross-book Easter eggs (*Porto-Vetro*, *Adriatic olive oil*, *cracked copper obol*, *red editorial pencil*, and more).

The site entry point is **[build/index.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/index.html)** (English by default, with first-visit browser language auto-detection redirecting to `ru/` or `uk/`).

---

## Book Catalog

| # | Genre | Title | Reader Mechanic | Builder | Page |
|---|-------|-------|-----------------|---------|------|
| 1 | Detective · Absurd | **Caution: I'm Around the Corner!** | Detours & Clues | [build_book.py](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/build_book.py) | [detective.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/detective.html) |
| 2 | Hellenistic Myth | **Shadow on the Sundial** | Fate Shifts & Signs | [build_myth.py](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/books/02_hellenistic_myth/build_myth.py) | [myth.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/myth.html) |
| 3 | Western | **The Man with the Empty Holster** | Town Heat & Items | [build_western.py](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/books/03_western/build_western.py) | [western.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/western.html) |
| 4 | Romantic Melodrama | **Handbook for Broken Hearts (Revised Edition)** | Sincerity & Notes | [build_romance.py](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/books/04_romance/build_romance.py) | [romance.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/romance.html) |
| 5 | Science Fiction | **42 Minutes Out of Phase** | Paradox & Artifacts | [build_scifi.py](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/books/05_scifi/build_scifi.py) | [scifi.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/scifi.html) |
| 6 | Fantasy | **The Spare Chosen One** | Common Sense & Gear | [build_fantasy.py](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/books/06_fantasy/build_fantasy.py) | [fantasy.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/fantasy.html) |

---

## Publishing Pipeline
Each volume went through a full editorial cycle:
1. **Title & Blurb** (`01_title_and_blurb/`)
2. **World, Mechanics & Plot Schema** (`02_schema/`)
3. **Markdown Chapters** (`v1_draft/`)
4. **Editorial Critique** (`v1_review.md`)
5. **Revisions** (`v2_revised/`, `v1_changelog.md`)
6. **Cover Art & Multilingual Translation** (`cover*.jpg`, `i18n/en/`, `i18n/uk/`)

---

## Website Structure (`build/`)
- [index.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/index.html) — English shelf (default) with browser language auto-detection and `0 / 36` endings tracker in `localStorage`
- `ru/index.html`, `uk/index.html` — Russian and Ukrainian shelves
- `*.html`, `ru/*.html`, `uk/*.html` — 18 standalone HTML book pages
- `cover*.jpg` — 6 generated covers
- [favicon.svg](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/favicon.svg), [site.webmanifest](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/site.webmanifest), [404.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/404.html), [robots.txt](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/robots.txt), [sitemap.xml](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/sitemap.xml)

## Local Preview & Rebuild (EN / RU / UK)
```powershell
# Local preview
python -m http.server 8000 --directory build

# Rebuild all shelves and 18 book pages (EN / RU / UK)
python i18n/build_shelf.py
python i18n/build_books.py
```
