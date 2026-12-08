# Библиотека ветвящихся историй (Арт-проект)

> **Статус:** Изданы все **6 книг** в шести классических жанрах (более 220 интерактивных узлов и 36 финалов). Проект оформлен как готовый статический сайт в папке [build/](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build).

## Концепция
Интерактивная библиотека в виде книжной полки-диорамы: по одной книге на каждый классический жанр, в едином оформлении «одного художника издательства», с частичной деконструкцией жанровых канонов, собственными игровыми механиками в каждом томе и сквозными пасхалками (Порто-Ветро, «адриатическое масло», медный обол, красный грифель и др.).

Главный вход сайта — **[build/index.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/index.html)**.

---

## Каталог книг

| № | Жанр | Название | Фишка в ридере | Сборка | Страница |
|---|------|----------|----------------|--------|----------|
| 1 | Детектив · Абсурд | **«Осторожно: за углом — я!»** | Отвлечения и улики | [build_book.py](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/build_book.py) | [detective.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/detective.html) |
| 2 | Эллинистический миф | **«Тень на солнечных часах»** | Сдвиги Рока и знаки | [build_myth.py](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/books/02_hellenistic_myth/build_myth.py) | [myth.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/myth.html) |
| 3 | Вестерн | **«Человек с пустой кобурой»** | Накал города и предметы | [build_western.py](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/books/03_western/build_western.py) | [western.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/western.html) |
| 4 | Любовная мелодрама | **«Справочник по разбитым сердцам (издание исправленное)»** | Откровенность и заметки | [build_romance.py](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/books/04_romance/build_romance.py) | [romance.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/romance.html) |
| 5 | Научная фантастика | **«Сдвиг по фазе на сорок две минуты»** | Парадокс и артефакты | [build_scifi.py](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/books/05_scifi/build_scifi.py) | [scifi.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/scifi.html) |
| 6 | Фэнтези | **«Запасной Избранный»** | Здравый смысл и снаряжение | [build_fantasy.py](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/books/06_fantasy/build_fantasy.py) | [fantasy.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/fantasy.html) |

---

## Издательский пайплайн
Каждая книга прошла полный цикл:
1. **Название и аннотация** (`01_title_and_blurb/`)
2. **Мир, механика и схема сюжета** (`02_schema/` или `02_world_and_characters/` + `03_plot_schema/` для первой книги)
3. **Наполнение глав в Markdown** (`v1_draft/`)
4. **Редактура и критика** (`v1_review.md`)
5. **Исправление и финальная редакция** (`v2_revised/`, `v1_changelog.md`)
6. **Генерация обложки и сборка в HTML** (`cover*.jpg`, `build/*.html`)

---

## Структура сайта (`build/`)
- [index.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/index.html) — главная полка-диорама с трекингом открытых финалов (`0 / 36`) в `localStorage`
- `detective.html`, `myth.html`, `western.html`, `romance.html`, `scifi.html`, `fantasy.html` — автономные HTML-книги
- `cover*.jpg` — 6 сгенерированных обложек
- [favicon.svg](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/favicon.svg), [site.webmanifest](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/site.webmanifest), [404.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/404.html), [robots.txt](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/robots.txt), [sitemap.xml](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/sitemap.xml)

## Локальный запуск и пересборка (EN / RU / UK)
Сайт мультиязычный: по умолчанию открывается английская версия (`build/index.html`) с автоопределением языка браузера для `ru` ([build/ru/](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/ru/index.html)) и `uk` ([build/uk/](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/uk/index.html)).

```powershell
# Локальный предпросмотр сайта
python -m http.server 8000 --directory build

# Пересборка полок и всех 18 страниц книг (EN / RU / UK)
python i18n/build_shelf.py
python i18n/build_books.py
```
