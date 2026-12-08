# Библиотека ветвящихся историй (Арт-проект)

**Языки:** [English](README.md) | **Русский** | [Українська](README.uk.md)

> **Статус:** Изданы все **6 книг** в шести классических жанрах (более 220 интерактивных узлов и 36 финалов) на **английском**, **русском** и **украинском** языках. Проект оформлен как готовый статический сайт в папке [build/](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build).

## Концепция
Интерактивная библиотека в виде книжной полки-диорамы: по одной книге на каждый классический жанр, в едином оформлении «одного художника издательства», с частичной деконструкцией жанровых канонов, собственными игровыми механиками в каждом томе и сквозными пасхалками (*Порто-Ветро*, *«адриатическое масло»*, *медный обол*, *красный карандаш/грифель* и др.).

Главный вход сайта — **[build/index.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/index.html)** (английская версия по умолчанию с автоопределением языка браузера для `ru/` и `uk/`).

---

## Каталог книг

| № | Жанр | Название | Фишка в ридере | Сборка | Страница (RU) |
|---|------|----------|----------------|--------|---------------|
| 1 | Детектив · Абсурд | **«Осторожно: за углом — я!»** | Отвлечения и улики | [build_book.py](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/build_book.py) | [ru/detective.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/ru/detective.html) |
| 2 | Эллинистический миф | **«Тень на солнечных часах»** | Сдвиги Рока и знаки | [build_myth.py](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/books/02_hellenistic_myth/build_myth.py) | [ru/myth.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/ru/myth.html) |
| 3 | Вестерн | **«Человек с пустой кобурой»** | Накал города и предметы | [build_western.py](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/books/03_western/build_western.py) | [ru/western.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/ru/western.html) |
| 4 | Любовная мелодрама | **«Справочник по разбитым сердцам (издание исправленное)»** | Откровенность и заметки | [build_romance.py](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/books/04_romance/build_romance.py) | [ru/romance.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/ru/romance.html) |
| 5 | Научная фантастика | **«Сдвиг по фазе на сорок две минуты»** | Парадокс и артефакты | [build_scifi.py](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/books/05_scifi/build_scifi.py) | [ru/scifi.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/ru/scifi.html) |
| 6 | Фэнтези | **«Запасной Избранный»** | Здравый смысл и снаряжение | [build_fantasy.py](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/books/06_fantasy/build_fantasy.py) | [ru/fantasy.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/ru/fantasy.html) |

---

## Издательский пайплайн
Каждая книга прошла полный цикл:
1. **Название и аннотация** (`01_title_and_blurb/`)
2. **Мир, механика и схема сюжета** (`02_schema/`)
3. **Наполнение глав в Markdown** (`v1_draft/`)
4. **Редактура и критика** (`v1_review.md`)
5. **Исправление и финальная редакция** (`v2_revised/`, `v1_changelog.md`)
6. **Обложки и переводы** (`cover*.jpg`, `i18n/en/`, `i18n/uk/`)

---

## Локальный запуск и пересборка (EN / RU / UK)
```powershell
# Локальный предпросмотр сайта
python -m http.server 8000 --directory build

# Пересборка полок и всех 18 страниц книг (EN / RU / UK)
python i18n/build_shelf.py
python i18n/build_books.py
```
