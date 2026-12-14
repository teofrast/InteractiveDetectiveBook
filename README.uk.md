# Бібліотека розгалужених історій (Арт-проєкт)

**Мови:** [English](README.md) | [Русский](README.ru.md) | **Українська**

> **Статус:** Усі **14 книжок** у чотирнадцяти класичних жанрах видано (понад 518 інтерактивних вузлів і 84 фінали) **англійською**, **російською** та **українською** мовами. Проєкт зібрано у готовий статичний сайт у [build/](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build).

## Концепція
Інтерактивна книжкова полиця-діорама: по одній розгалуженій книжці на кожен класичний жанр, проілюстрованій в єдиному стилі видавництва, зі стилізацією під класиків жанру, м'якою деконструкцією, індивідуальною механікою та наскрізними пасхалками (*Порто-Ветро*, *адріатична оливкова олія*, *надтріснутий мідний обол*, *червоний редакторський олівець* тощо).

Точка входу — **[build/index.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/index.html)** (типово англійська, з автовизначенням мови браузера під час першого візиту та переспрямуванням на `ru/` або `uk/`).

---

## Каталог книжок

| № | Жанр | Назва | Механіка | Сторінка |
|---|------|-------|----------|----------|
| 1 | Детектив · Абсурд | **Обережно, я за рогом!** | Відволікання та докази | [detective.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/uk/detective.html) |
| 2 | Елліністичний міф | **Тінь на сонячному годиннику** | Зсуви Фатуму та знаки | [myth.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/uk/myth.html) |
| 3 | Вестерн | **Людина з порожньою кобурою** | Напруга міста та предмети | [western.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/uk/western.html) |
| 4 | Любовна мелодрама | **Довідник розбитих сердець (вид. випр.)** | Щирість і записки | [romance.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/uk/romance.html) |
| 5 | Наукова фантастика | **Сорок дві хвилини не в фазі** | Парадокс і артефакти | [scifi.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/uk/scifi.html) |
| 6 | Фентезі | **Запасний Обраний** | Здоровий глузд і спорядження | [fantasy.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/uk/fantasy.html) |
| 7 | Готичний горор | **Справа про незданий ключ (Кімната IV)** | Тривога / Регістр і докази | [gothic.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/uk/gothic.html) |
| 8 | Шпигунський трилер | **Ліцензія на відрядні** | Прикриття та чеки | [spy.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/uk/spy.html) |
| 9 | Кіберпанк | **Термін дії ностальгії вичерпано** | Цифровий слід і предмети | [cyberpunk.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/uk/cyberpunk.html) |
| 10 | Морські пригоди | **Дванадцять вузлів до розплати** | Тиск пари та прилади | [adventure.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/uk/adventure.html) |
| 11 | Плащ і шпага | **Подвійний уклін при шпазі** | Придворний скандал і знаки | [historical.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/uk/historical.html) |
| 12 | Постапокаліпсис | **Фрагмент №2 з Апокрифа Розпродажів** | Єресь здогадки та реліквії | [postapoc.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/uk/postapoc.html) |
| 13 | Психологічний трилер | **Нічого не трапилося до десерту** | Розбіжності та докази | [psychthriller.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/uk/psychthriller.html) |
| 14 | Магічний реалізм | **Книжка, в якій вчасно звернули** | Пам'ять чорнила та символи | [magicrealism.html](file:///c:/Users/Vladimir/Documents/InteractiveDetectiveBook/build/uk/magicrealism.html) |

---

## Локальний перегляд і перезбірка (EN / RU / UK)
```powershell
# Локальний сервер
python -m http.server 8000 --directory build

# Перезбірка всіх полиць і 42 сторінок книжок
python i18n/build_shelf.py
python i18n/build_books.py
```
