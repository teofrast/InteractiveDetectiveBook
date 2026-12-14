# Library of Branching Stories (Art Project)

**Languages:** **English** | [Русский](README.ru.md) | [Українська](README.uk.md)

> **Status:** All **14 books** across fourteen classic genres are published (518+ interactive nodes and 84 endings) in **English**, **Russian**, and **Ukrainian**. The project is packaged as a ready-to-deploy static website in [build/](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build).

## Concept
An interactive bookshelf diorama featuring one branching-narrative book per classic genre, illustrated in a unified house style, blending classic author stylistics with subtle deconstruction, per-book reader mechanics, and cross-book Easter eggs (*Porto-Vetro*, *Adriatic olive oil*, *cracked copper obol*, *red editorial pencil*, and more).

The site entry point is **[build/index.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/index.html)** (English by default, with first-visit browser language auto-detection redirecting to `ru/` or `uk/`).

---

## Book Catalog

| # | Genre | Title | Reader Mechanic | Page |
|---|-------|-------|-----------------|------|
| 1 | Detective · Absurd | **Caution: I'm Around the Corner!** | Detours & Clues | [detective.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/detective.html) |
| 2 | Hellenistic Myth | **Shadow on the Sundial** | Fate Shifts & Signs | [myth.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/myth.html) |
| 3 | Western | **The Man with the Empty Holster** | Town Heat & Items | [western.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/western.html) |
| 4 | Romantic Melodrama | **Handbook for Broken Hearts (Revised Edition)** | Sincerity & Notes | [romance.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/romance.html) |
| 5 | Science Fiction | **42 Minutes Out of Phase** | Paradox & Artifacts | [scifi.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/scifi.html) |
| 6 | Fantasy | **The Spare Chosen One** | Common Sense & Gear | [fantasy.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/fantasy.html) |
| 7 | Gothic Horror | **The Case of the Unreturned Key (Room IV)** | Sanity / Register & Evidence | [gothic.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/gothic.html) |
| 8 | Spy Thriller | **License to Expense** | Cover Integrity & Receipts | [spy.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/spy.html) |
| 9 | Cyberpunk | **Your Nostalgia Trial Has Expired** | Digital Trace & Cyber-Items | [cyberpunk.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/cyberpunk.html) |
| 10 | Maritime Adventure | **Twelve Knots to Reckoning** | Steam Pressure & Gear | [adventure.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/adventure.html) |
| 11 | Cloak & Dagger | **A Double Bow at Swordpoint** | Court Scandal & Tokens | [historical.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/historical.html) |
| 12 | Post-Apocalypse | **Fragment II of the Clearance Apocrypha** | Heresy of Insight & Relics | [postapoc.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/postapoc.html) |
| 13 | Psychological Thriller | **Nothing Happened Before Dessert** | Timeline Cracks & Clues | [psychthriller.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/psychthriller.html) |
| 14 | Magical Realism | **The Book Where Someone Turned in Time** | Ink Memory & Keepsakes | [magicrealism.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/magicrealism.html) |

---

## Publishing Pipeline
Each volume went through a full editorial cycle:
1. **Title & Blurb** (`01_title_and_blurb/` or `01_concept/`)
2. **World, Mechanics & Plot Schema** (`02_schema/` or `02_structure/`)
3. **Markdown Chapters** (`v1_draft/`)
4. **Editorial Critique** (`v1_review.md`)
5. **Revisions** (`v2_revised/`, `v1_changelog.md`)
6. **Cover Art & Multilingual Translation** (`cover*.jpg`, `i18n/en/`, `i18n/uk/`)

---

## Website Structure (`build/`)
- [index.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/index.html) — English shelf (default) with browser language auto-detection and `0 / 84` endings tracker in `localStorage`
- `ru/index.html`, `uk/index.html` — Russian and Ukrainian shelves
- `*.html`, `ru/*.html`, `uk/*.html` — 42 standalone HTML book pages
- `cover*.jpg` — 14 generated covers
- [favicon.svg](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/favicon.svg), [site.webmanifest](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/site.webmanifest), [404.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/404.html), [robots.txt](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/robots.txt), [sitemap.xml](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/sitemap.xml)

## Local Preview & Rebuild (EN / RU / UK)
```powershell
# Local preview
python -m http.server 8000 --directory build

# Rebuild all shelves and 42 book pages (EN / RU / UK)
python i18n/build_shelf.py
python i18n/build_books.py
```
