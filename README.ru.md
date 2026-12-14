# Библиотека ветвящихся историй (Арт-проект)

**Языки:** [English](README.md) | **Русский** | [Українська](README.uk.md)

> **Статус:** Все **14 книг** в четырнадцати классических жанрах изданы (более 518 интерактивных узлов и 84 концовки) на **английском**, **русском** и **украинском** языках. Проект собран в готовый статический сайт в [build/](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build).

## Концепция
Интерактивная книжная полка-диорама: по одной ветвящейся книге на каждый классический жанр, проиллюстрированной в едином стиле издательства, со стилизацией под классиков жанра, мягкой деконструкцией, индивидуальной механикой и сквозными пасхалками (*Порто-Ветро*, *адриатическое оливковое масло*, *надтреснутый медный обол*, *красный редакторский карандаш* и др.).

Точка входа — **[build/index.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/index.html)** (по умолчанию английский, с автоопределением языка браузера при первом визите и перенаправлением на `ru/` или `uk/`).

---

## Каталог книг

| № | Жанр | Название | Механика | Страница |
|---|------|----------|----------|----------|
| 1 | Детектив · Абсурд | **Осторожно, я за углом!** | Отвлечения и улики | [detective.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/ru/detective.html) |
| 2 | Эллинистический миф | **Тень на солнечных часах** | Сдвиги Рока и знаки | [myth.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/ru/myth.html) |
| 3 | Вестерн | **Человек с пустой кобурой** | Накал города и предметы | [western.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/ru/western.html) |
| 4 | Любовная мелодрама | **Справочник разбитых сердец (изд. испр.)** | Искренность и записки | [romance.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/ru/romance.html) |
| 5 | Научная фантастика | **Сорок две минуты не в фазе** | Парадокс и артефакты | [scifi.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/ru/scifi.html) |
| 6 | Фэнтези | **Запасной Избранный** | Здравый смысл и снаряжение | [fantasy.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/ru/fantasy.html) |
| 7 | Готический хоррор | **Дело о невыписанном ключе (Комната IV)** | Тревога / Регистр и улики | [gothic.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/ru/gothic.html) |
| 8 | Шпионский триллер | **Лицензия на командировочные** | Легенда и чеки | [spy.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/ru/spy.html) |
| 9 | Киберпанк | **Срок действия ностальгии истёк** | Цифровой след и предметы | [cyberpunk.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/ru/cyberpunk.html) |
| 10 | Морские приключения | **Двенадцать узлов до расплаты** | Давление пара и приборы | [adventure.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/ru/adventure.html) |
| 11 | Плащ и шпага | **Двойной поклон при шпаге** | Придворный скандал и улики | [historical.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/ru/historical.html) |
| 12 | Постапокалипсис | **Фрагмент №2 из Апокрифа Распродаж** | Ересь догадки и реликвии | [postapoc.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/ru/postapoc.html) |
| 13 | Психологический триллер | **Ничего не случилось к десерту** | Нестыковки и улики | [psychthriller.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/ru/psychthriller.html) |
| 14 | Магический реализм | **Книга, в которой вовремя свернули** | Память чернил и символы | [magicrealism.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/ru/magicrealism.html) |

---

## Локальный просмотр и пересборка (EN / RU / UK)
```powershell
# Локальный сервер
python -m http.server 8000 --directory build

# Пересборка всех полок и 42 страниц книг
python i18n/build_shelf.py
python i18n/build_books.py
```
