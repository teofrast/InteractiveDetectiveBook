# Бібліотека розгалужених історій (Артпроєкт)

**Мови:** [English](README.md) | [Русский](README.ru.md) | **Українська**

> **Статус:** Видано всі **6 книг** у шести класичних жанрах (понад 220 інтерактивних вузлів і 36 фіналів) **англійською**, **російською** та **українською** мовами. Проєкт оформлено як готовий статичний сайт у теці [build/](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build).

## Концепція
Інтерактивна бібліотека у вигляді книжкової полиці-діорами: по одній книзі на кожен класичний жанр, у єдиному оформленні «одного художника видавництва», з частковою деконструкцією жанрових канонів, власними ігровими механіками в кожному томі та наскрізними пасхалками (*Порто-Ветро*, *«адріатична оливкова олія»*, *надтріснутий мідний обол*, *червоний редакторський олівець/грифель* тощо).

Головний вхід сайту — **[build/index.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/index.html)** (англійська версія за замовчуванням з автовизначенням мови браузера для `ru/` і `uk/`).

---

## Каталог книг

| № | Жанр | Назва | Фішка в рідері | Збірка | Сторінка (UK) |
|---|------|-------|----------------|--------|---------------|
| 1 | Детектив · Абсурд | **«Обережно: за рогом — я!»** | Відволікання та докази | [build_book.py](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/build_book.py) | [uk/detective.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/uk/detective.html) |
| 2 | Елліністичний міф | **«Тінь на сонячному годиннику»** | Зсуви Фатуму та знаки | [build_myth.py](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/books/02_hellenistic_myth/build_myth.py) | [uk/myth.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/uk/myth.html) |
| 3 | Вестерн | **«Чоловік із порожньою кобурою»** | Напруга міста та предмети | [build_western.py](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/books/03_western/build_western.py) | [uk/western.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/uk/western.html) |
| 4 | Любовна мелодрама | **«Довідник розбитих сердець (видання виправлене)»** | Щирість і нотатки | [build_romance.py](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/books/04_romance/build_romance.py) | [uk/romance.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/uk/romance.html) |
| 5 | Наукова фантастика | **«Зсув по фазі на сорок дві хвилини»** | Парадокс і артефакти | [build_scifi.py](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/books/05_scifi/build_scifi.py) | [uk/scifi.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/uk/scifi.html) |
| 6 | Фентезі | **«Запасний Обраний»** | Здоровий глузд і спорядження | [build_fantasy.py](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/books/06_fantasy/build_fantasy.py) | [uk/fantasy.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/uk/fantasy.html) |

---

## Видавничий пайплайн
Кожна книга пройшла повний цикл:
1. **Назва й анотація** (`01_title_and_blurb/`)
2. **Світ, механіка та схема сюжету** (`02_schema/`)
3. **Наповнення розділів у Markdown** (`v1_draft/`)
4. **Редактура й критика** (`v1_review.md`)
5. **Виправлення та фінальна редакція** (`v2_revised/`, `v1_changelog.md`)
6. **Обкладинки й переклади** (`cover*.jpg`, `i18n/en/`, `i18n/uk/`)

---

## Локальний запуск і перезбірка (EN / RU / UK)
```powershell
# Локальний передперегляд сайту
python -m http.server 8000 --directory build

# Перезбірка полиць і всіх 18 сторінок книг (EN / RU / UK)
python i18n/build_shelf.py
python i18n/build_books.py
```
