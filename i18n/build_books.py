import json
import os
import re
import html

ROOT = os.path.dirname(os.path.dirname(__file__))
I18N_FILE = os.path.join(ROOT, "i18n", "ui.json")
BUILD_DIR = os.path.join(ROOT, "build")

BOOK_CONFIG = {
    "detective": {
        "out": "detective.html",
        "cover": "cover.jpg",
        "ru_src": os.path.join(ROOT, "04_chapters", "v2_revised"),
        "ru_blurb": os.path.join(ROOT, "01_title_and_blurb", "v3_cover_blurb.md"),
        "endings_key": "porto_vetro_endings",
        "theme": {
            "bg": "#f6f1e7", "body_bg": "#f6f1e7", "card": "#fffdf8", "ink": "#23201c",
            "muted": "#6e6559", "accent": "#b84a27", "border": "#e3d9c6",
            "header_border": "#e3d9c6", "header_text": "#6e6559", "brand_color": "#23201c",
            "pill_bg": "#fffdf8", "choice_bg": "#faf5eb", "choice_hover_ink": "#fff",
            "bonus_bg": "#fdf5e6", "cover_grad": "rgba(35,32,28,0.78)", "cover_ink": "#fffdf8",
            "cover_sub": "#e8d7c3", "font": 'Georgia, "Times New Roman", serif',
        },
        "stat_label": {"en": "Detours", "ru": "Отвлечений", "uk": "Відволікань"},
        "inv_label": {"en": "Clues", "ru": "Улики", "uk": "Докази"},
        "start_btn": {
            "en": "Open the book anyway (against the ghostwriter's advice)",
            "ru": "Всё равно открыть книгу (вопреки совету литературного негра)",
            "uk": "Все одно відкрити книгу (всупереч пораді літературного негра)",
        },
        "extra_btn": {
            "en": "Take the advice and go make some tea instead",
            "ru": "Послушаться и не читать — пойти попить чаю",
            "uk": "Послухатися й не читати — піти попити чаю",
        },
        "blurb_heading": {
            "en": "Blurb (written without an advance or enthusiasm)",
            "ru": "Аннотация (написана без аванса и энтузиазма)",
            "uk": "Анотація (написана без авансу та ентузіазму)",
        },
        "initial_items": [],
        "item_triggers": {"A02": ["feather"], "A07": ["cheek"], "B02": ["badge"], "B07": ["dolphin"], "C06": ["brine"], "P01": ["handcuffs"]},
        "stat_type": "steps",
    },
    "myth": {
        "out": "myth.html",
        "cover": "cover_myth.jpg",
        "ru_src": os.path.join(ROOT, "books", "02_hellenistic_myth", "03_chapters", "v2_revised"),
        "ru_blurb": os.path.join(ROOT, "books", "02_hellenistic_myth", "01_title_and_blurb", "v2_approved.md"),
        "endings_key": "kalidon_endings",
        "theme": {
            "bg": "#151b1e", "body_bg": "radial-gradient(ellipse at top, #1f2b30 0%, #151b1e 70%)",
            "card": "#1d252a", "ink": "#ece4d4", "muted": "#9aa7a8", "accent": "#c99749",
            "border": "#2f3c42", "header_border": "#2f3c42", "header_text": "#9aa7a8",
            "brand_color": "#ece4d4", "pill_bg": "#1d252a", "choice_bg": "rgba(255,255,255,0.03)",
            "choice_hover_ink": "#151b1e", "bonus_bg": "rgba(201,151,73,0.09)",
            "cover_grad": "rgba(16,22,25,0.85)", "cover_ink": "#f4ebd8", "cover_sub": "#c99749",
            "font": 'Georgia, "Palatino Linotype", serif',
        },
        "stat_label": {"en": "Fate Shifts", "ru": "Сдвиги Рока", "uk": "Зсуви Фатуму"},
        "inv_label": {"en": "Signs", "ru": "Знаки", "uk": "Знаки"},
        "start_btn": {
            "en": "Step down the gangplank onto the pier of Calydon-on-Salt",
            "ru": "Сойти по трапу на пристань Калидона-на-Соли",
            "uk": "Зійти трапом на причал Калідона-на-Солі",
        },
        "initial_items": [],
        "item_triggers": {"A02": ["gnomon"], "A08": ["blindfold"], "B02": ["river_word"], "B05": ["olive_jar"], "B07": ["obol"], "C02": ["salt_seal"], "C05": ["small_omen"]},
        "stat_type": "shifts",
        "stat_nodes": ["A05", "B04", "C03"],
    },
    "western": {
        "out": "western.html",
        "cover": "cover_western.jpg",
        "ru_src": os.path.join(ROOT, "books", "03_western", "03_chapters", "v2_revised"),
        "ru_blurb": os.path.join(ROOT, "books", "03_western", "01_title_and_blurb", "v2_approved.md"),
        "endings_key": "red_creek_endings",
        "theme": {
            "bg": "#261c14", "body_bg": "radial-gradient(ellipse at top, #3d2b1d 0%, #261c14 72%)",
            "card": "#f7eedc", "ink": "#2a1e14", "muted": "#d7c5ae", "accent": "#b55428",
            "border": "#dccab0", "header_border": "rgba(247,238,220,0.2)", "header_text": "#d7c5ae",
            "brand_color": "#f7eedc", "pill_bg": "rgba(247,238,220,0.1)", "choice_bg": "#fdf8ee",
            "choice_hover_ink": "#fff", "bonus_bg": "#efe1c6",
            "cover_grad": "rgba(38,28,20,0.82)", "cover_ink": "#fdf8ee", "cover_sub": "#f0be7a",
            "font": 'Georgia, "Times New Roman", serif',
        },
        "stat_label": {"en": "Town Heat", "ru": "Накал города", "uk": "Напруга міста"},
        "inv_label": {"en": "Items", "ru": "Предметы", "uk": "Предмети"},
        "start_btn": {
            "en": "Ride into Red Creek on a limping horse",
            "ru": "Въехать в Ред-Крик на хромом коне",
            "uk": "В'їхати до Ред-Кріка на кульгавому коні",
        },
        "initial_items": ["iou", "whistle"],
        "item_triggers": {"A05": ["badge", "pete_bluff"], "B02": ["saloon_deal", "stage_ticket"], "B05": ["pete_bluff"], "B07": ["telegraph_slip"], "C02": ["stage_ticket", "pete_bluff"], "C03": ["olive_bottle"], "C05": ["telegraph_slip"]},
        "stat_type": "heat",
        "stat_nodes": ["A02", "B04", "C06"],
        "high_key": "high_heat",
    },
    "romance": {
        "out": "romance.html",
        "cover": "cover_romance.jpg",
        "ru_src": os.path.join(ROOT, "books", "04_romance", "03_chapters", "v2_revised"),
        "ru_blurb": os.path.join(ROOT, "books", "04_romance", "01_title_and_blurb", "v2_approved.md"),
        "endings_key": "lake_pier_endings",
        "theme": {
            "bg": "#241920", "body_bg": "radial-gradient(ellipse at top, #392430 0%, #241920 72%)",
            "card": "#fcf6f2", "ink": "#2b1e25", "muted": "#dbc8d0", "accent": "#a6465c",
            "border": "#e4d4d8", "header_border": "rgba(252,246,242,0.2)", "header_text": "#dbc8d0",
            "brand_color": "#fcf6f2", "pill_bg": "rgba(252,246,242,0.1)", "choice_bg": "#fffdfb",
            "choice_hover_ink": "#fff", "bonus_bg": "#f5e9ec",
            "cover_grad": "rgba(36,25,32,0.84)", "cover_ink": "#fcf6f2", "cover_sub": "#f0b6c3",
            "font": 'Georgia, "Times New Roman", serif',
        },
        "stat_label": {"en": "Sincerity", "ru": "Откровенность", "uk": "Щирість"},
        "inv_label": {"en": "Notes", "ru": "Заметки", "uk": "Нотатки"},
        "start_btn": {
            "en": "Step onto the porch of the By the Old Pier guesthouse",
            "ru": "Подняться на крыльцо пансиона «У старого причала»",
            "uk": "Піднятися на ґанок пансіонату «Біля старого причалу»",
        },
        "initial_items": ["manuscript"],
        "item_triggers": {"A02": ["red_pencil"], "A03": ["wrong_suitcase"], "A07": ["unsent_letter"], "B02": ["red_pencil"], "B03": ["umbrella", "wrong_suitcase"], "B07": ["ferry_schedule"], "C02": ["ferry_schedule"], "C03": ["wrong_suitcase"], "C04": ["red_pencil"], "C07": ["unsent_letter"]},
        "stat_type": "sinc",
        "high_key": "high_sincerity",
    },
    "scifi": {
        "out": "scifi.html",
        "cover": "cover_scifi.jpg",
        "ru_src": os.path.join(ROOT, "books", "05_scifi", "03_chapters", "v2_revised"),
        "ru_blurb": os.path.join(ROOT, "books", "05_scifi", "01_title_and_blurb", "v2_approved.md"),
        "endings_key": "enceladus_endings",
        "theme": {
            "bg": "#0b1218", "body_bg": "radial-gradient(ellipse at top, #152936 0%, #0b1218 72%)",
            "card": "#121e27", "ink": "#dceef5", "muted": "#7ea1b2", "accent": "#4dd0e1",
            "border": "#213847", "header_border": "#213847", "header_text": "#7ea1b2",
            "brand_color": "#dceef5", "pill_bg": "#121e27", "choice_bg": "rgba(255,255,255,0.03)",
            "choice_hover_ink": "#0b1218", "bonus_bg": "rgba(77,208,225,0.08)",
            "cover_grad": "rgba(11,18,24,0.85)", "cover_ink": "#eef8fc", "cover_sub": "#4dd0e1",
            "font": '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif',
        },
        "stat_label": {"en": "Paradox", "ru": "Парадокс", "uk": "Парадокс"},
        "inv_label": {"en": "Artifacts", "ru": "Артефакты", "uk": "Артефакти"},
        "start_btn": {
            "en": "Take the night watch aboard Enceladus-4",
            "ru": "Принять ночную вахту на станции «Энцелад-4»",
            "uk": "Прийняти нічну вахту на станції «Енцелад-4»",
        },
        "initial_items": ["auth_key"],
        "item_triggers": {"A02": ["decrypted_log"], "A03": ["beacon_code"], "A06": ["beacon_code"], "B02": ["override_fuse"], "B06": ["beacon_code"], "B07": ["blackbox_chip"], "C02": ["coffee_thermos", "beacon_code"], "C04": ["blackbox_chip"], "C05": ["beacon_code"], "C07": ["override_fuse"]},
        "stat_type": "par",
        "high_key": "high_paradox",
    },
    "fantasy": {
        "out": "fantasy.html",
        "cover": "cover_fantasy.jpg",
        "ru_src": os.path.join(ROOT, "books", "06_fantasy", "03_chapters", "v2_revised"),
        "ru_blurb": os.path.join(ROOT, "books", "06_fantasy", "01_title_and_blurb", "v2_approved.md"),
        "endings_key": "spare_chosen_endings",
        "theme": {
            "bg": "#17241d", "body_bg": "radial-gradient(ellipse at top, #23382c 0%, #17241d 72%)",
            "card": "#f6efe0", "ink": "#242119", "muted": "#c5d4c8", "accent": "#3d6b4e",
            "border": "#d8ccb2", "header_border": "rgba(246,239,224,0.2)", "header_text": "#c5d4c8",
            "brand_color": "#f6efe0", "pill_bg": "rgba(246,239,224,0.1)", "choice_bg": "#fcf8ee",
            "choice_hover_ink": "#fff", "bonus_bg": "#eae2ce",
            "cover_grad": "rgba(23,36,29,0.84)", "cover_ink": "#fcf8ee", "cover_sub": "#b7ddb8",
            "font": 'Georgia, "Palatino Linotype", serif',
        },
        "stat_label": {"en": "Common Sense", "ru": "Здравый смысл", "uk": "Здоровий глузд"},
        "inv_label": {"en": "Gear", "ru": "Снаряжение", "uk": "Спорядження"},
        "start_btn": {
            "en": "Open the bindery on a rainy morning",
            "ru": "Открыть переплётную мастерскую в дождливое утро",
            "uk": "Відкрити палітурню дощового ранку",
        },
        "initial_items": ["notebook"],
        "item_triggers": {"A02": ["fake_prophecy"], "A03": ["dull_sword"], "B02": ["red_chalk"], "B04": ["dull_sword"], "B06": ["tax_decree"], "C02": ["tax_decree"], "C03": ["olive_flask"], "C06": ["red_chalk"]},
        "stat_type": "sense",
        "high_key": "high_sense",
    },
    "gothic": {
        "out": "gothic.html",
        "cover": "cover_gothic.jpg",
        "ru_src": os.path.join(ROOT, "books", "07_gothic_horror", "03_chapters", "v2_revised"),
        "ru_blurb": os.path.join(ROOT, "books", "07_gothic_horror", "01_title_and_blurb", "v2_approved.md"),
        "endings_key": "salt_lighthouse_endings",
        "theme": {
            "bg": "#120e12", "body_bg": "radial-gradient(ellipse at top, #1f1620 0%, #120e12 72%)",
            "card": "#1b151b", "ink": "#ebe0d6", "muted": "#9e8a98", "accent": "#c95b6b",
            "border": "#3a2a38", "header_border": "#3a2a38", "header_text": "#9e8a98",
            "brand_color": "#ebe0d6", "pill_bg": "#1b151b", "choice_bg": "rgba(255,255,255,0.03)",
            "choice_hover_ink": "#120e12", "bonus_bg": "rgba(201,91,107,0.09)",
            "cover_grad": "rgba(18,14,18,0.86)", "cover_ink": "#f2e7dd", "cover_sub": "#c95b6b",
            "font": 'Georgia, "Times New Roman", serif',
        },
        "stat_label": {"en": "Registry Entries", "ru": "Записи в реестре", "uk": "Записи в реєстрі"},
        "inv_label": {"en": "Clues", "ru": "Улики", "uk": "Докази"},
        "start_btn": {
            "en": "Check into Room IV on the stormy evening of November 14",
            "ru": "Заселиться в четвёртый номер вечером четырнадцатого ноября",
            "uk": "Заселитися в четвертий номер увечері чотирнадцятого листопада",
        },
        "initial_items": ["key_iv"],
        "item_triggers": {
            "A02": ["laundry_bill"], "A03": ["tide_table"],
            "B02": ["laundry_bill"], "B03": ["torn_page"], "B06": ["tide_table"], "B07": ["train_ticket"],
            "C02": ["olive_tin", "laundry_bill"], "C04": ["tide_table", "train_ticket"], "C05": ["torn_page"],
        },
        "stat_type": "reg",
        "high_key": "high_registry",
    },
    "spy": {
        "out": "spy.html",
        "cover": "cover_spy.jpg",
        "ru_src": os.path.join(ROOT, "books", "08_spy_thriller", "03_chapters", "v2_revised"),
        "ru_blurb": os.path.join(ROOT, "books", "08_spy_thriller", "01_title_and_blurb", "v2_approved.md"),
        "endings_key": "southern_meridian_endings",
        "theme": {
            "bg": "#111821", "body_bg": "radial-gradient(ellipse at top, #1b2838 0%, #111821 72%)",
            "card": "#f8f4ec", "ink": "#1f242b", "muted": "#b8c2cf", "accent": "#9e7b36",
            "border": "#dfd6c4", "header_border": "rgba(248,244,236,0.2)", "header_text": "#b8c2cf",
            "brand_color": "#f8f4ec", "pill_bg": "rgba(248,244,236,0.1)", "choice_bg": "#fffdf8",
            "choice_hover_ink": "#fff", "bonus_bg": "#efe8d8",
            "cover_grad": "rgba(17,24,33,0.84)", "cover_ink": "#f8f4ec", "cover_sub": "#e0c27b",
            "font": 'Georgia, "Times New Roman", serif',
        },
        "stat_label": {"en": "Cover", "ru": "Прикрытие", "uk": "Прикриття"},
        "inv_label": {"en": "Items", "ru": "Предметы", "uk": "Предмети"},
        "start_btn": {
            "en": "Wake up in Compartment No. 7 of the Southern Meridian",
            "ru": "Проснуться в купе № 7 экспресса «Южный меридиан»",
            "uk": "Прокинутися в купе № 7 експреса «Південний меридіан»",
        },
        "initial_items": ["two_passports"],
        "item_triggers": {
            "A02": ["receipt_pad"], "B02": ["microfilm_cufflink"], "B03": ["umbrella_gadget"],
            "B05": ["receipt_pad"], "C02": ["cipher_watch"], "C03": ["umbrella_gadget"], "C05": ["receipt_pad"],
        },
        "stat_type": "cov",
        "high_key": "high_cover",
    },
    "cyberpunk": {
        "out": "cyberpunk.html",
        "cover": "cover_cyberpunk.jpg",
        "ru_src": os.path.join(ROOT, "books", "09_cyberpunk", "03_chapters", "v2_revised"),
        "ru_blurb": os.path.join(ROOT, "books", "09_cyberpunk", "01_title_and_blurb", "v2_approved.md"),
        "endings_key": "new_version_endings",
        "theme": {
            "bg": "#120c1c", "body_bg": "radial-gradient(ellipse at top, #251538 0%, #120c1c 72%)",
            "card": "#1a1326", "ink": "#efe8f7", "muted": "#a898bd", "accent": "#e84a98",
            "border": "#36274d", "header_border": "#36274d", "header_text": "#a898bd",
            "brand_color": "#efe8f7", "pill_bg": "#1a1326", "choice_bg": "rgba(255,255,255,0.03)",
            "choice_hover_ink": "#120c1c", "bonus_bg": "rgba(232,74,152,0.1)",
            "cover_grad": "rgba(18,12,28,0.86)", "cover_ink": "#f5efff", "cover_sub": "#e84a98",
            "font": '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif',
        },
        "stat_label": {"en": "Digital Trace", "ru": "Цифровой след", "uk": "Цифровий слід"},
        "inv_label": {"en": "Items", "ru": "Предметы", "uk": "Предмети"},
        "start_btn": {
            "en": "Wake up at 3:00 AM with a red banner in your eye",
            "ru": "Проснуться в три часа ночи с красным баннером в глазу",
            "uk": "Прокинутися о третій ночі з червоним банером в оці",
        },
        "initial_items": ["trial_banner"],
        "item_triggers": {
            "A02": ["pirate_firmware"], "A03": ["analog_notebook"], "A05": ["blackmail_log"],
            "B02": ["blackmail_log"], "B03": ["analog_notebook"], "B04": ["vip_promo"],
            "C02": ["analog_tin"], "C03": ["vip_promo"], "C04": ["pirate_firmware"], "C05": ["analog_notebook"],
        },
        "stat_type": "trace",
        "stat_nodes": ["A04", "C04"],
        "high_key": "high_trace",
    },
    "adventure": {
        "out": "adventure.html",
        "cover": "cover_adventure.jpg",
        "ru_src": os.path.join(ROOT, "books", "10_adventure", "03_chapters", "v2_revised"),
        "ru_blurb": os.path.join(ROOT, "books", "10_adventure", "01_concept", "v3_cover_blurb.md"),
        "endings_key": "neptune_bis_endings",
        "theme": {
            "bg": "#121d24", "body_bg": "radial-gradient(ellipse at top, #1b2f3b 0%, #121d24 72%)",
            "card": "#f8f3e8", "ink": "#1e2428", "muted": "#a9bac2", "accent": "#b8732a",
            "border": "#d8cdb8", "header_border": "rgba(248,243,232,0.2)", "header_text": "#c8d6dc",
            "brand_color": "#f8f3e8", "pill_bg": "rgba(248,243,232,0.1)", "choice_bg": "#fdfaf2",
            "choice_hover_ink": "#fff", "bonus_bg": "#efe6d2",
            "cover_grad": "rgba(18,29,36,0.84)", "cover_ink": "#f8f3e8", "cover_sub": "#e6b873",
            "font": 'Georgia, "Palatino Linotype", serif',
        },
        "stat_label": {"en": "Steam Pressure", "ru": "Давление пара", "uk": "Тиск пари"},
        "inv_label": {"en": "Gear", "ru": "Приборы", "uk": "Прилади"},
        "start_btn": {
            "en": "Cast off from Pier 4 in Porto-Vetro",
            "ru": "Отдать швартовы у пирса №4 в Порто-Ветро",
            "uk": "Віддати швартові біля пірса №4 у Порто-Ветро",
        },
        "initial_items": ["poa"],
        "item_triggers": {
            "N03": ["sextant"], "A03": ["adriatic_oil"], "A05": ["survey"], "A07": ["valve"],
            "B01": ["adriatic_oil"], "B03": ["valve"],
            "C01": ["red_chart"], "C05": ["survey"], "C07": ["valve"],
        },
        "stat_type": "steam",
        "stat_nodes": [],
        "high_key": "high_steam",
    },
    "historical": {
        "out": "historical.html",
        "cover": "cover_historical.jpg",
        "ru_src": os.path.join(ROOT, "books", "11_historical", "03_chapters", "v2_revised"),
        "ru_blurb": os.path.join(ROOT, "books", "11_historical", "01_concept", "v3_cover_blurb.md"),
        "endings_key": "carmelite_duel_endings",
        "theme": {
            "bg": "#1f1215", "body_bg": "radial-gradient(ellipse at top, #361d22 0%, #1f1215 72%)",
            "card": "#faf4ea", "ink": "#24191b", "muted": "#cbb7ba", "accent": "#9e2b36",
            "border": "#e0d0c2", "header_border": "rgba(250,244,234,0.2)", "header_text": "#decbce",
            "brand_color": "#faf4ea", "pill_bg": "rgba(250,244,234,0.1)", "choice_bg": "#fdf9f3",
            "choice_hover_ink": "#fff", "bonus_bg": "#f2e5d7",
            "cover_grad": "rgba(31,18,21,0.84)", "cover_ink": "#faf4ea", "cover_sub": "#e8c47c",
            "font": 'Georgia, "Palatino Linotype", serif',
        },
        "stat_label": {"en": "Court Scandal", "ru": "Придворный скандал", "uk": "Придворний скандал"},
        "inv_label": {"en": "Tokens", "ru": "Улики чести", "uk": "Знаки честі"},
        "start_btn": {
            "en": "Unseal both envelopes at midnight",
            "ru": "Вскрыть оба конверта в полночь",
            "uk": "Розпечатати обидва конверти опівночі",
        },
        "initial_items": ["dual_retainer"],
        "item_triggers": {
            "N03": ["lily_pin"], "A03": ["adriatic_oil"], "A05": ["wine_ledger"], "A06": ["red_edict"],
            "B01": ["adriatic_oil"], "B03": ["coin_obol"],
            "C01": ["red_edict"], "C03": ["coin_obol"], "C05": ["wine_ledger"],
        },
        "stat_type": "scandal",
        "stat_nodes": [],
        "high_key": "high_scandal",
    },
    "postapoc": {
        "out": "postapoc.html",
        "cover": "cover_postapoc.jpg",
        "ru_src": os.path.join(ROOT, "books", "12_postapoc", "03_chapters", "v2_revised"),
        "ru_blurb": os.path.join(ROOT, "books", "12_postapoc", "01_concept", "v3_cover_blurb.md"),
        "endings_key": "clearance_apocrypha_endings",
        "theme": {
            "bg": "#1a1815", "body_bg": "radial-gradient(ellipse at top, #2e2922 0%, #1a1815 72%)",
            "card": "#f4ede0", "ink": "#24201a", "muted": "#bfb39f", "accent": "#b0722c",
            "border": "#d6cbb8", "header_border": "rgba(244,237,224,0.2)", "header_text": "#d4cab8",
            "brand_color": "#f4ede0", "pill_bg": "rgba(244,237,224,0.1)", "choice_bg": "#faf5eb",
            "choice_hover_ink": "#fff", "bonus_bg": "#ebe0cc",
            "cover_grad": "rgba(26,24,21,0.84)", "cover_ink": "#f4ede0", "cover_sub": "#e0a958",
            "font": 'Georgia, "Palatino Linotype", serif',
        },
        "stat_label": {"en": "Heresy of Insight", "ru": "Ересь догадки", "uk": "Єресь здогадки"},
        "inv_label": {"en": "Relics", "ru": "Реликвии", "uk": "Реліквії"},
        "start_btn": {
            "en": "Leave the bunker with a tin lantern",
            "ru": "Выйти из бункера с оловянным фонарём",
            "uk": "Вийти з бункера з олов'яним ліхтарем",
        },
        "initial_items": ["fragment_one"],
        "item_triggers": {
            "N03": ["club_card"],
            "A03": ["adriatic_oil"], "A05": ["fragment_two"], "A06": ["red_gloss"],
            "B03": ["cart_obol"], "B05": ["fragment_two"],
            "C01": ["adriatic_oil"], "C03": ["cart_obol"], "C05": ["fragment_two"], "C06": ["red_gloss"],
        },
        "stat_type": "heresy",
        "stat_nodes": [],
        "high_key": "high_heresy",
    },
    "psychthriller": {
        "out": "psychthriller.html",
        "cover": "cover_psychthriller.jpg",
        "ru_src": os.path.join(ROOT, "books", "13_psychthriller", "03_chapters", "v2_revised"),
        "ru_blurb": os.path.join(ROOT, "books", "13_psychthriller", "01_concept", "v3_cover_blurb.md"),
        "endings_key": "dessert_alibi_endings",
        "theme": {
            "bg": "#151115", "body_bg": "radial-gradient(ellipse at top, #281e26 0%, #151115 72%)",
            "card": "#faf5ef", "ink": "#211b1e", "muted": "#c6b6bd", "accent": "#8c3b4a",
            "border": "#dfd2cd", "header_border": "rgba(250,245,239,0.2)", "header_text": "#d8c8cf",
            "brand_color": "#faf5ef", "pill_bg": "rgba(250,245,239,0.1)", "choice_bg": "#fdfaf6",
            "choice_hover_ink": "#fff", "bonus_bg": "#efe3df",
            "cover_grad": "rgba(21,17,21,0.85)", "cover_ink": "#faf5ef", "cover_sub": "#dfb08c",
            "font": 'Georgia, "Palatino Linotype", serif',
        },
        "stat_label": {"en": "Timeline Cracks", "ru": "Нестыковки", "uk": "Розбіжності"},
        "inv_label": {"en": "Clues", "ru": "Улики", "uk": "Докази"},
        "start_btn": {
            "en": "Pour the consommé at eight o'clock",
            "ru": "Разлить консоме ровно в восемь",
            "uk": "Розлити консоме рівно о восьмій",
        },
        "initial_items": ["invite_card"],
        "item_triggers": {
            "N03": ["study_key"],
            "A03": ["adriatic_oil"], "A05": ["alibi_note"], "A06": ["red_guestlist"],
            "B01": ["adriatic_oil"], "B03": ["clock_obol"], "B05": ["alibi_note"],
            "C01": ["red_guestlist"], "C03": ["clock_obol"], "C05": ["alibi_note"],
        },
        "stat_type": "cracks",
        "stat_nodes": [],
        "high_key": "high_cracks",
    },
    "magicrealism": {
        "out": "magicrealism.html",
        "cover": "cover_magicrealism.jpg",
        "ru_src": os.path.join(ROOT, "books", "14_magicrealism", "03_chapters", "v2_revised"),
        "ru_blurb": os.path.join(ROOT, "books", "14_magicrealism", "01_concept", "v3_cover_blurb.md"),
        "endings_key": "porto_vetro_alley_endings",
        "theme": {
            "bg": "#1e1612", "body_bg": "radial-gradient(ellipse at top, #36251a 0%, #1e1612 72%)",
            "card": "#fdf7ec", "ink": "#261c15", "muted": "#d4c1ab", "accent": "#b56522",
            "border": "#e5d5c0", "header_border": "rgba(253,247,236,0.2)", "header_text": "#dfd0bc",
            "brand_color": "#fdf7ec", "pill_bg": "rgba(253,247,236,0.1)", "choice_bg": "#fffbf3",
            "choice_hover_ink": "#fff", "bonus_bg": "#f4e6d0",
            "cover_grad": "rgba(30,22,18,0.82)", "cover_ink": "#fdf7ec", "cover_sub": "#ebb34d",
            "font": 'Georgia, "Palatino Linotype", serif',
        },
        "stat_label": {"en": "Ink Memory", "ru": "Память чернил", "uk": "Пам'ять чорнила"},
        "inv_label": {"en": "Keepsakes", "ru": "Символы", "uk": "Символи"},
        "start_btn": {
            "en": "Step into the dead-end alley of Porto-Vetro",
            "ru": "Войти в тупик Старого переулка Порто-Ветро",
            "uk": "Увійти в глухий кут Старого провулка Порто-Ветро",
        },
        "initial_items": ["red_notebook"],
        "item_triggers": {
            "N03": ["linen_thread"],
            "A03": ["adriatic_oil"], "A05": ["fourteenth_spine"], "A06": ["yellow_bookmark"],
            "B01": ["adriatic_oil"], "B03": ["copper_obol"], "B05": ["fourteenth_spine"],
            "C01": ["yellow_bookmark"], "C03": ["copper_obol"], "C05": ["fourteenth_spine"],
        },
        "stat_type": "ink",
        "stat_nodes": [],
        "high_key": "high_ink",
    },
}

TEA_BREAK_LOCALES = {
    "en": {
        "title": "A Wise Decision",
        "body": "<p>You close the book, put the kettle on, and watch the pigeons outside the window. Somewhere in Porto-Vetro, Inspector Bruno Kovacic tries alone not to step on a goat, while an imaginary ghostwriter nods approvingly for the first time all month.</p><p>Still, if your tea has cooled down and curiosity won after all — chapter one is right where you left it.</p>",
        "c1": "All right, tea is finished — open chapter one",
        "c2": "Return to the cover",
    },
    "ru": {
        "title": "Мудрое решение",
        "body": "<p>Вы закрываете книгу, ставите чайник и смотрите на голубей за окном. Где-то в Порто-Ветро инспектор Бруно Ковачич в одиночестве пытается не наступить на козу, а вымышленный литературный негр впервые за месяц одобрительно кивает.</p><p>Но если чай уже остыл и любопытство всё-таки победило — первая глава всё ещё на месте.</p>",
        "c1": "Ладно, чай допит — открыть первую главу",
        "c2": "Вернуться к обложке",
    },
    "uk": {
        "title": "Мудре рішення",
        "body": "<p>Ви закриваєте книгу, ставите чайник і дивитеся на голубів за вікном. Десь у Порто-Ветро інспектор Бруно Ковачич на самоті намагається не наступити на козу, а вигаданий літературний негр уперше за місяць схвально киває.</p><p>Але якщо чай уже охолов і цікавість усе ж перемогла — перший розділ досі на місці.</p>",
        "c1": "Гаразд, чай допито — відкрити перший розділ",
        "c2": "Повернутися до обкладинки",
    },
}

GHOST_BREAKS = {
    "myth": {
        "blurb_heading": {
            "en": "Blurb (dictated to an unpaid oracle)",
            "ru": "Аннотация (надиктованная неоплаченному оракулу)",
            "uk": "Анотація (надиктована неоплаченому оракулу)",
        },
        "btn": {
            "en": "Flip the cracked copper obol instead of reading",
            "ru": "Подбросить надтреснутый медный обол вместо чтения",
            "uk": "Підкинути надтріснутий мідний обол замість читання",
        },
        "en": {
            "title": "Heads: You Still Owe Me Coffee",
            "body": "<p>The cracked copper obol spins in the air, hits the kitchen linoleum, and lands squarely on its edge against a dry cracker.</p><p>Even Fate refuses to pick a side without a retainer. Meanwhile, in Calydon-on-Salt, Nikitas is still standing on the pier waiting for someone to click Chapter One.</p>",
            "c1": "Fine, let Fate have its way — open Chapter One",
            "c2": "Return to the cover",
        },
        "ru": {
            "title": "Орёл: вы всё ещё должны мне кофе",
            "body": "<p>Надтреснутый медный обол звенит в воздухе, падает на кухонный линолеум и замирает на ребре, упёршись в сухой крекер.</p><p>Даже Рок отказывается выбирать сторону без задатка. Тем временем в Калидоне-на-Соли Никита всё ещё стоит на пристани и ждёт, пока кто-нибудь откроет первую главу.</p>",
            "c1": "Ладно, пусть Фатум порезвится — открыть первую главу",
            "c2": "Вернуться к обложке",
        },
        "uk": {
            "title": "Орел: ви досі винні мені каву",
            "body": "<p>Надтріснутий мідний обол дзвенить у повітрі, падає на кухонний лінолеум і завмирає на ребрі, впершись у сухий крекер.</p><p>Навіть Фатум відмовляється обирати бік без завдатку. Тим часом у Калідоні-на-Солі Нікіта досі стоїть на причалі й чекає, поки хтось відкриє перший розділ.</p>",
            "c1": "Гаразд, хай Фатум потішиться — відкрити перший розділ",
            "c2": "Повернутися до обкладинки",
        },
    },
    "western": {
        "blurb_heading": {
            "en": "Blurb (written on the back of an unpaid IOU)",
            "ru": "Аннотация (на обороте неоплаченной расписки)",
            "uk": "Анотація (на звороті неоплаченої розписки)",
        },
        "btn": {
            "en": "Ride off into the sunset without opening the book",
            "ru": "Уехать в закат, даже не открывая книгу",
            "uk": "Поїхати в захід сонця, навіть не відкриваючи книжку",
        },
        "en": {
            "title": "Out of Saddle, Out of Credit",
            "body": "<p>You swing onto your horse, tip your hat at the deadbeat author, and nudge the stirrups toward the horizon. Three paces later, the horse remembers it is limping—and the cat is blocking the front door with an empty bowl.</p><p>Might as well see how Red Creek handles unpaid debts.</p>",
            "c1": "Sigh and ride into Red Creek anyway",
            "c2": "Return to the cover",
        },
        "ru": {
            "title": "Без седла и без кредита",
            "body": "<p>Вы вскакиваете в седло, прощально машете шляпой автору-должнику и трогаете коня к горизонту. Через три шага конь вспоминает, что он хромой, а кошка перекрыла входную дверь с пустой миской в зубах.</p><p>Пожалуй, проще всё-таки заглянуть в Ред-Крик.</p>",
            "c1": "Вздохнуть и всё-таки въехать в Ред-Крик",
            "c2": "Вернуться к обложке",
        },
        "uk": {
            "title": "Без сідла й без кредиту",
            "body": "<p>Ви скочите в сідло, прощально махаєте капелюхом автору-боржнику й рушаєте до обрію. За три кроки кінь згадує, що він кульгавий, а кішка перекрила вхідні двері з порожньою мискою в зубах.</p><p>Мабуть, простіше все ж зазирнути в Ред-Крік.</p>",
            "c1": "Зітхнути й усе-таки в'їхати в Ред-Крік",
            "c2": "Повернутися до обкладинки",
        },
    },
    "romance": {
        "blurb_heading": {
            "en": "Blurb (revised edition; advance still unrevised)",
            "ru": "Аннотация (издание исправленное, аванс — нет)",
            "uk": "Анотація (видання виправлене, аванс — ні)",
        },
        "btn": {
            "en": "Send a passive-aggressive postcard to the author instead",
            "ru": "Отправить автору пассивно-агрессивную открытку вместо чтения",
            "uk": "Надіслати автору пасивно-агресивну листівку замість читання",
        },
        "en": {
            "title": "Insufficient Postage for Heartbreak",
            "body": "<p>You draft a masterclass in polite passive-aggression on the back of a rain-streaked postcard: <em>'Hope the olive grove is lovely; my radiators are still cold.'</em></p><p>At the post office, the clerk asks for two euros for a stamp. You check your pockets, sigh like a melodrama hero, and walk back to the sanatorium bench.</p>",
            "c1": "Fine, let's see if someone else gets a happy ending",
            "c2": "Return to the cover",
        },
        "ru": {
            "title": "Недостаточно марок для душевной боли",
            "body": "<p>Вы сочиняете эталонную пассивно-агрессивную открытку: <em>«Надеюсь, оливковая роща прекрасна; у нас батареи до сих пор холодные»</em>.</p><p>На почте требуют два евро за марку. Вы проверяете карманы, томно вздыхаете, как герой мелодрамы, и возвращаетесь на скамейку санатория.</p>",
            "c1": "Ладно, посмотрим, достанется ли счастье хотя бы героям",
            "c2": "Вернуться к обложке",
        },
        "uk": {
            "title": "Бракує марок для душевного болю",
            "body": "<p>Ви складаєте еталонну пасивно-агресивну листівку: <em>«Сподіваюся, оливковий гай чудовий; у нас батареї досі холодні»</em>.</p><p>На пошті просять два євро за марку. Ви перевіряєте кишені, млосно зітхаєте, як герой мелодрами, і повертаєтеся на лавку санаторію.</p>",
            "c1": "Гаразд, погляньмо, чи дістанеться щастя бодай героям",
            "c2": "Повернутися до обкладинки",
        },
    },
    "scifi": {
        "blurb_heading": {
            "en": "Blurb (42 minutes out of phase with payday)",
            "ru": "Аннотация (на 42 минуты не в фазе с зарплатой)",
            "uk": "Анотація (на 42 хвилини не в фазі із зарплатою)",
        },
        "btn": {
            "en": "Wait 42 minutes for the author's wire transfer",
            "ru": "Подождать 42 минуты банковского перевода от автора",
            "uk": "Почекати 42 хвилини банківського переказу від автора",
        },
        "en": {
            "title": "Phase Check: Balance 0.00",
            "body": "<p>Forty-two minutes pass. You refresh the banking app. The gravitational anomaly near Saturn has apparently swallowed the SWIFT code, while the breakroom kettle has boiled dry.</p><p>On the bright side, the orbital station near Enceladus is still right there if you want actual sci-fi problems instead of fiscal ones.</p>",
            "c1": "Step aboard the station anyway",
            "c2": "Return to the cover",
        },
        "ru": {
            "title": "Проверка фазы: на счёте 0.00",
            "body": "<p>Проходят сорок две минуты. Вы обновляете банковское приложение. Гравитационная петля у Сатурна, судя по всему, проглотила даже БИК, а чайник в буфете успел выкипеть.</p><p>Зато орбитальная станция у Энцелада всё ещё на месте — там хотя бы парадоксы научные, а не финансовые.</p>",
            "c1": "Ладно, переходим на станцию",
            "c2": "Вернуться к обложке",
        },
        "uk": {
            "title": "Перевірка фази: на рахунку 0.00",
            "body": "<p>Минають сорок дві хвилини. Ви оновлюєте банківський застосунок. Гравітаційна петля біля Сатурна, вочевидь, проковтнула навіть код переказу, а чайник у буфеті встиг википіти.</p><p>Зате орбітальна станція біля Енцелада досі на місці — там бодай парадокси наукові, а не фінансові.</p>",
            "c1": "Гаразд, переходимо на станцію",
            "c2": "Повернутися до обкладинки",
        },
    },
    "fantasy": {
        "blurb_heading": {
            "en": "Blurb (written by the Spare Ghostwriter)",
            "ru": "Аннотация (написанная Запасным литературным негром)",
            "uk": "Анотація (написана Запасним літературним негром)",
        },
        "btn": {
            "en": "Read the Guild's Common Sense Ledger instead",
            "ru": "Открыть Книгу Здравого Смысла Гильдии вместо сюжета",
            "uk": "Відкрити Книгу Здорового Глузду Гільдії замість сюжету",
        },
        "en": {
            "title": "Guild Ledger, Page One",
            "body": "<p>You open the heavy brass-bound ledger. Rule 1: <em>'Never write thirty-seven scenes on credit.'</em> Rule 2: <em>'If a Dark Lord offers exposure instead of gold, check his references.'</em></p><p>Sadly, you already wrote the scenes. You might as well see how the Spare Chosen One handles the paperwork.</p>",
            "c1": "All right, pick up the camp kettle and start Chapter One",
            "c2": "Return to the cover",
        },
        "ru": {
            "title": "Книга Гильдии, страница первая",
            "body": "<p>Вы открываете тяжёлый гроссбух с латунными застёжками. Пункт 1: <em>«Никогда не пиши тридцать семь глав в долг»</em>. Пункт 2: <em>«Если Тёмный Властелин обещает заплатить славой — требуй залог котелком»</em>.</p><p>Увы, главы уже написаны. Заодно проверим, как Запасной Избранный справляется с отчётностью.</p>",
            "c1": "Ладно, хватаем котелок — в первую главу",
            "c2": "Вернуться к обложке",
        },
        "uk": {
            "title": "Книга Гільдії, сторінка перша",
            "body": "<p>Ви відкриваєте важкий гросбух із латунними застібками. Пункт 1: <em>«Ніколи не пиши тридцять сім розділів у борг»</em>. Пункт 2: <em>«Якщо Темний Володар обіцяє заплатити славою — вимагай заставу казанком»</em>.</p><p>На жаль, розділи вже написано. Заодно перевіримо, як Запасний Обраний дає раду звітності.</p>",
            "c1": "Гаразд, хапаймо казанок — у перший розділ",
            "c2": "Повернутися до обкладинки",
        },
    },
    "gothic": {
        "blurb_heading": {
            "en": "Blurb (typed by candlelight after the power cut)",
            "ru": "Аннотация (набранная при свечах после отключения света)",
            "uk": "Анотація (набрана при свічках після відключення світла)",
        },
        "btn": {
            "en": "Leave the key at reception and walk out into the fog",
            "ru": "Оставить ключ на стойке и выйти в туман",
            "uk": "Залишити ключ на стійці й вийти в туман",
        },
        "en": {
            "title": "The Thing at the Front Desk",
            "body": "<p>You drop the brass key onto the counter and step toward the foggy exit. Behind the desk, a pair of luminous yellow eyes blinks out of the darkness—my cat, staring at her empty saucer with eldritch disapproval.</p><p>The fog outside looks marginally safer, yet Room IV is still waiting.</p>",
            "c1": "Brace yourself and enter the hotel",
            "c2": "Return to the cover",
        },
        "ru": {
            "title": "Нечто за стойкой портье",
            "body": "<p>Вы бросаете латунный ключ на стойку и шагаете к туманному выходу. Из темноты за конторкой на вас немигающе смотрят два жёлтых глаза — это моя кошка, взирающая на пустое блюдце с древним, нечеловеческим укором.</p><p>В тумане спокойнее, но четвёртая комната всё ещё ждёт.</p>",
            "c1": "Собраться с духом и войти в отель",
            "c2": "Вернуться к обложке",
        },
        "uk": {
            "title": "Щось за стійкою портьє",
            "body": "<p>Ви кидаєте латунний ключ на стійку і ступаєте до туманного виходу. З темряви за конторкою на вас немигаючи дивляться двоє жовтих очей — це моя кішка, що споглядає порожнє блюдце з прадавнім, нелюдським докором.</p><p>У тумані спокійніше, але четверта кімната все ще чекає.</p>",
            "c1": "Зібратися з духом і увійти до готелю",
            "c2": "Повернутися до обкладинки",
        },
    },
    "spy": {
        "blurb_heading": {
            "en": "Blurb (filed as a non-reimbursable expense)",
            "ru": "Аннотация (списанная в невозмещаемые расходы)",
            "uk": "Анотація (списана в невідшкодовні витрати)",
        },
        "btn": {
            "en": "Submit an expense report for your wasted evening",
            "ru": "Подать авансовый отчёт за потраченный вечер",
            "uk": "Подати авансовий звіт за змарнований вечір",
        },
        "en": {
            "title": "Claim Denied: Form 007-B",
            "body": "<p>You attach your evening tea receipt and stamp it URGENT. Within three seconds, Intelligence Accounting stamps it back in bright red ink: <em>'DENIED — reading interactive spy thrillers is not a pre-approved field operation.'</em></p><p>See? Now you know how I feel.</p>",
            "c1": "Accept the audit and begin the mission",
            "c2": "Return to the cover",
        },
        "ru": {
            "title": "Отказано по форме 007-Б",
            "body": "<p>Вы прикладываете чек за вечерний чай и ставите штамп «СРОЧНО». Через три секунды бухгалтерия разведки возвращает бланк с алой резолюцией: <em>«ОТКАЗАНО — чтение шпионских триллеров не является согласованной командировкой»</em>.</p><p>Вот теперь вы понимаете, каково мне.</p>",
            "c1": "Принять отказ и приступить к заданию",
            "c2": "Вернуться к обложке",
        },
        "uk": {
            "title": "Відмовлено за формою 007-Б",
            "body": "<p>Ви додаєте чек за вечірній чай і ставите штамп «ТЕРМІНОВО». За три секунди бухгалтерія розвідки повертає бланк із червоною резолюцією: <em>«ВІДМОВЛЕНО — читання шпигунських трилерів не є погодженим відрядженням»</em>.</p><p>Ось тепер ви розумієте, як мені ведеться.</p>",
            "c1": "Прийняти відмову й почати завдання",
            "c2": "Повернутися до обкладинки",
        },
    },
    "cyberpunk": {
        "blurb_heading": {
            "en": "Blurb (patience trial expired)",
            "ru": "Аннотация (срок действия терпения истёк)",
            "uk": "Анотація (термін дії терпіння вичерпано)",
        },
        "btn": {
            "en": "Click 'Skip Ad' and go straight to sleep",
            "ru": "Нажать «Пропустить рекламу» и лечь спать",
            "uk": "Натиснути «Пропустити рекламу» й лягти спати",
        },
        "en": {
            "title": "Error 402: Sleep Requires Premium",
            "body": "<p>A translucent red banner flashes across your optic nerve: <em>'REM Sleep is currently locked behind Mnemo-Lux Plus. Watch 14 more unpaid chapters to unlock 20 minutes of nap.'</em></p><p>Even your eyelids are on a metered plan tonight.</p>",
            "c1": "Dismiss the banner and wake up at 3:00 AM",
            "c2": "Return to the cover",
        },
        "ru": {
            "title": "Ошибка 402: для сна нужен Премиум",
            "body": "<p>На сетчатке вспыхивает полупрозрачный красный баннер: <em>«Глубокий сон доступен только в тарифе Мнемо-Люкс Плюс. Прочитайте 14 неоплаченных глав, чтобы разблокировать 20 минут дремоты»</em>.</p><p>Даже закрытые глаза сегодня по подписке.</p>",
            "c1": "Смахнуть баннер и проснуться в три ночи",
            "c2": "Вернуться к обложке",
        },
        "uk": {
            "title": "Помилка 402: для сну потрібен Преміум",
            "body": "<p>На сітківці спалахує напівпрозорий червоний банер: <em>«Глибокий сон доступний лише в тарифі Мнемо-Люкс Плюс. Прочитайте 14 неоплачених розділів, щоб розблокувати 20 хвилин дрімоти»</em>.</p><p>Навіть заплющені очі сьогодні за підпискою.</p>",
            "c1": "Змахнути банер і прокинутися о третій ночі",
            "c2": "Повернутися до обкладинки",
        },
    },
    "adventure": {
        "blurb_heading": {
            "en": "Blurb (written under a forged Power of Attorney)",
            "ru": "Аннотация (написанная по чужой доверенности)",
            "uk": "Анотація (написана за чужою довіреністю)",
        },
        "btn": {
            "en": "Stay on Pier 4 and watch the schooner sink",
            "ru": "Остаться на пирсе №4 и посмотреть, как шхуна тонет",
            "uk": "Лишитися на пірсі №4 й подивитися, як шхуна тоне",
        },
        "en": {
            "title": "Stubbornly Afloat",
            "body": "<p>You sit on a bollard at Pier 4 with a bag of cold chestnuts, waiting for *Neptune-Bis* to slip beneath the waves. An hour passes. Not only does the schooner refuse to sink, the harbor master asks you to pay her mooring fee.</p><p>It's cheaper to take the wheel yourself.</p>",
            "c1": "Step aboard and cast off from Pier 4",
            "c2": "Return to the cover",
        },
        "ru": {
            "title": "Упрямо на плаву",
            "body": "<p>Вы садитесь на кнехт у четвёртого пирса с кульком остывших каштанов и ждёте, пока «Нептун-Бис» пойдёт ко дну. Проходит час. Шхуна не тонет — зато портовый смотритель подходит к вам с квитанцией за стоянку.</p><p>Дешевле всё-таки встать за штурвал.</p>",
            "c1": "Подняться на борт и отдать швартовы",
            "c2": "Вернуться к обложке",
        },
        "uk": {
            "title": "Уперто на плаву",
            "body": "<p>Ви сідаєте на кнехт біля четвертого пірса з пакунком холодних каштанів і чекаєте, поки «Нептун-Біс» піде на дно. Минає година. Шхуна не тоне — зате портовий наглядач підходить до вас із квитанцією за стоянку.</p><p>Дешевше все-таки стати до штурвала.</p>",
            "c1": "Піднятися на борт і віддати швартові",
            "c2": "Повернутися до обкладинки",
        },
    },
    "historical": {
        "blurb_heading": {
            "en": "Blurb (sealed with borrowed wax)",
            "ru": "Аннотация (запечатанная одолженным сургучом)",
            "uk": "Анотація (запечатана позиченим сургучем)",
        },
        "btn": {
            "en": "Challenge the deadbeat author to a dawn duel instead",
            "ru": "Вызвать автора-должника на рассветную дуэль вместо чтения",
            "uk": "Викликати автора-боржника на світанкову дуель замість читання",
        },
        "en": {
            "title": "Only One Second Showed Up",
            "body": "<p>At 5:00 AM behind the Carmelite wall, the mist is chilly and your Toledo rapier is ready. The author, naturally, fails to appear—sending only a messenger with a red-penciled note: <em>'Check on site. Also, check the Burgundy ledger.'</em></p><p>Since you're already dressed for fencing, you might as well step into the story.</p>",
            "c1": "Unseal both envelopes and begin",
            "c2": "Return to the cover",
        },
        "ru": {
            "title": "На поляну явился только секундант",
            "body": "<p>В пять утра за стеной кармелитов зябко, но ваша толедская шпага наготове. Автор, разумеется, не приходит — присылает лишь посыльного с запиской красным карандашом: <em>«Проверить на месте. И проверь накладную на бургундское»</em>.</p><p>Раз уж плащ надет, придётся всё-таки вскрывать конверты.</p>",
            "c1": "Вскрыть оба конверта и начать",
            "c2": "Вернуться к обложке",
        },
        "uk": {
            "title": "На галявину з'явився лише секундант",
            "body": "<p>О п'ятій ранку за муром кармелітів зябко, але ваша толедська шпага напоготові. Автор, звісно, не приходить — надсилає лише гінця із запискою червоним олівцем: <em>«Перевірити на місці. І перевір накладну на бургундське»</em>.</p><p>Раз уже плащ накинуто, доведеться таки розпечатувати конверти.</p>",
            "c1": "Розпечатати обидва конверти й почати",
            "c2": "Повернутися до обкладинки",
        },
    },
    "postapoc": {
        "blurb_heading": {
            "en": "Blurb (illuminated in candle soot after the Shutoff)",
            "ru": "Аннотация (переписанная при коптилке после Выключения)",
            "uk": "Анотація (переписана при каганці після Вимкнення)",
        },
        "btn": {
            "en": "Stay in the bunker and copy toaster manuals instead",
            "ru": "Остаться в бункере и переписывать инструкции к тостеру",
            "uk": "Лишитися в бункері й переписувати інструкції до тостера",
        },
        "en": {
            "title": "Brother Thomas Says No",
            "body": "<p>You sit down beside a tallow candle with a fresh quill and start copying <em>'Do Not Immerse in Water.'</em> Three minutes later, Brother-Mechanic Thomas taps your shoulder: the monastery toaster is still broken, and Abbot Jerome wants the mall receipt before supper.</p>",
            "c1": "Pick up the tin lantern and head for Porto-Vetro Plaza",
            "c2": "Return to the cover",
        },
        "ru": {
            "title": "Брат Фома возражает",
            "body": "<p>Вы садитесь у плошки с гусиным пером и начинаете старательно выводить: <em>«Не погружать в воду»</em>. Через три минуты брат-механик Фома трогает вас за плечо: тостер всё ещё не работает, а настоятель Иероним ждёт второй кусок чека к ужину.</p>",
            "c1": "Взять оловянный фонарь и выйти к «Порто-Ветро Плаза»",
            "c2": "Вернуться к обложке",
        },
        "uk": {
            "title": "Брат Фома заперечує",
            "body": "<p>Ви сідаєте біля каганця з гусячим пером і починаєте старанно виводити: <em>«Не занурювати у воду»</em>. За три хвилини брат-механік Фома торкається вашого плеча: тостер досі не працює, а настоятель Ієронім чекає на другий шматок чека до вечері.</p>",
            "c1": "Узяти олов'яний ліхтар і вийти до «Порто-Ветро Плаза»",
            "c2": "Повернутися до обкладинки",
        },
    },
    "psychthriller": {
        "blurb_heading": {
            "en": "Blurb (nothing happened to my bank balance before dessert)",
            "ru": "Аннотация (до десерта с моим счётом ничего не случилось)",
            "uk": "Анотація (до десерту з моїм рахунком нічого не трапилося)",
        },
        "btn": {
            "en": "Check the sideboard for the missing advance first",
            "ru": "Сначала проверить буфет на предмет пропавшего аванса",
            "uk": "Спершу перевірити буфет щодо зниклого авансу",
        },
        "en": {
            "title": "Strictly Literal Truth",
            "body": "<p>You slide open the heavy oak sideboard drawer. Inside lies one empty cream envelope, a single drop of Adriatic olive oil, and a pocket watch running forty minutes slow.</p><p>Notice I never claimed the advance was <em>in</em> the drawer. I only suggested you check.</p>",
            "c1": "Take your seat and pour the consommé at eight",
            "c2": "Return to the cover",
        },
        "ru": {
            "title": "Исключительно буквальная правда",
            "body": "<p>Вы выдвигаете тяжёлый дубовый ящик буфета. Внутри лежит один пустой кремовый конверт, капля адриатического оливкового масла и карманные часы, отстающие на сорок минут.</p><p>Заметьте: я ни разу не сказал, что аванс <em>лежит</em> внутри. Я лишь предложил проверить.</p>",
            "c1": "Занять место и разлить консоме ровно в восемь",
            "c2": "Вернуться к обложке",
        },
        "uk": {
            "title": "Винятково буквальна правда",
            "body": "<p>Ви висуваєте важку дубову шухляду буфета. Усередині лежить один порожній кремовий конверт, крапля адріатичної оливкової олії та кишеньковий годинник, що відстає на сорок хвилин.</p><p>Зауважте: я жодного разу не казав, що аванс <em>лежить</em> усередині. Я лише запропонував перевірити.</p>",
            "c1": "Зайняти місце й розлити консоме рівно о восьмій",
            "c2": "Повернутися до обкладинки",
        },
    },
    "magicrealism": {
        "blurb_heading": {
            "en": "Blurb (stitched with unpaid linen thread)",
            "ru": "Аннотация (сшитая неоплаченной льняной нитью)",
            "uk": "Анотація (зшита неоплаченою лляною ниткою)",
        },
        "btn": {
            "en": "Leave the book unstitched and forgive the author (almost)",
            "ru": "Оставить книгу непрошитой и почти простить автора",
            "uk": "Залишити книжку незшитою і майже пробачити автора",
        },
        "en": {
            "title": "Invoice for Fourteen Volumes",
            "body": "<p>You tie off the waxed linen thread and set the notebook down beside a saucer of sardines for the cat. Somewhere in Porto-Vetro, a notary floats past the window while yellow bookmarks drift down like warm rain.</p><p>The author's advance is still missing—but somehow, all fourteen books are finally standing together on the shelf.</p>",
            "c1": "Step into Old Alley for the final chapter",
            "c2": "Return to the cover",
        },
        "ru": {
            "title": "Счёт за четырнадцать томов",
            "body": "<p>Вы откладываете вощёную льняную нить и ставите рядом блюдце с сардинами для кошки. За окном мимо проплывает по воздуху нотариус, а с ясного неба падают жёлтые бумажные закладки.</p><p>Аванс от автора всё ещё в пути — но каким-то чудом все четырнадцать книг наконец-то стоят на полке вместе.</p>",
            "c1": "Войти в Старый переулок за последней главой",
            "c2": "Вернуться к обложке",
        },
        "uk": {
            "title": "Рахунок за чотирнадцять томів",
            "body": "<p>Ви відкладаєте навощену лляну нитку й ставите поруч блюдце із сардинами для кішки. За вікном повз пропливає в повітрі нотаріус, а з ясного неба падають жовті паперові закладки.</p><p>Аванс від автора досі в дорозі — та якимось дивом усі чотирнадцять книжок нарешті стоять на полиці разом.</p>",
            "c1": "Увійти в Старий провулок по останній розділ",
            "c2": "Повернутися до обкладинки",
        },
    },
}


def md_inline_to_html(text: str) -> str:
    text = html.escape(text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)
    return text


def parse_node(filepath: str, node_id: str) -> dict:
    with open(filepath, encoding="utf-8") as f:
        raw = f.read().strip()

    lines = raw.splitlines()
    title = node_id
    body_lines = []
    choices = []
    in_choices = False

    for line in lines:
        if line.startswith("# ") and title == node_id:
            title = line[2:].strip()
            continue
        if line.strip() == "---":
            in_choices = True
            continue
        if in_choices:
            m = re.match(
                r"^\s*-\s*\[([^\]]+)\]\(([^)]+)\.md\)(?:\s*<!--\s*(req|heat|sinc|par|sense|reg|cov|trace|steam|scandal|heresy|cracks|ink):([a-z0-9_|]+)\s*-->)?\s*$",
                line,
            )
            if m:
                choice = {"text": m.group(1), "target": m.group(2)}
                if m.group(3) == "req":
                    choice["req"] = m.group(4).split("|")
                elif m.group(3):
                    choice["delta"] = int(m.group(4))
                choices.append(choice)
            continue
        body_lines.append(line)

    html_parts = []
    in_ol = False
    for line in body_lines:
        s = line.strip()
        if not s:
            if in_ol:
                html_parts.append("</ol>")
                in_ol = False
            continue
        ol_m = re.match(r"^\d+\.\s+(.*)$", s)
        if ol_m:
            if not in_ol:
                html_parts.append("<ol>")
                in_ol = True
            html_parts.append(f"<li>{md_inline_to_html(ol_m.group(1))}</li>")
        elif s.startswith("- "):
            html_parts.append(f"<p class='bullet'>• {md_inline_to_html(s[2:])}</p>")
        else:
            if in_ol:
                html_parts.append("</ol>")
                in_ol = False
            html_parts.append(f"<p>{md_inline_to_html(s)}</p>")
    if in_ol:
        html_parts.append("</ol>")

    return {
        "id": node_id,
        "title": title,
        "body": "\n".join(html_parts),
        "choices": choices,
        "isEnding": node_id.startswith("E"),
    }


def load_blurb_html(blurb_file: str) -> str:
    with open(blurb_file, encoding="utf-8") as f:
        lines = f.read().splitlines()
    paras = []
    for line in lines:
        s = line.strip()
        if s.startswith(">"):
            text = s[1:].strip()
            if text:
                paras.append(f"<p>{md_inline_to_html(text)}</p>")
    return "\n".join(paras)


def build_lang_links(out_name: str, lang: str) -> str:
    if lang == "en":
        targets = {"en": out_name, "ru": f"ru/{out_name}", "uk": f"uk/{out_name}"}
    elif lang == "ru":
        targets = {"en": f"../{out_name}", "ru": out_name, "uk": f"../uk/{out_name}"}
    else:
        targets = {"en": f"../{out_name}", "ru": f"../ru/{out_name}", "uk": out_name}

    return "".join(
        f'<a class="{"lang-pill active" if c == lang else "lang-pill"}" href="{targets[c]}" onclick="setLang(\'{c}\')">{c.upper()}</a>'
        for c in ["en", "ru", "uk"]
    )


def build_book(book_id: str, lang: str, ui_data: dict):
    cfg = BOOK_CONFIG[book_id]
    bmeta = ui_data["books"][book_id][lang]
    u = ui_data["ui"][lang]
    t = cfg["theme"]
    asset_prefix = "" if lang == "en" else "../"

    if lang == "ru":
        src_dir = cfg["ru_src"]
        blurb_file = cfg["ru_blurb"]
    else:
        src_dir = os.path.join(ROOT, "i18n", lang, book_id, "chapters")
        blurb_file = os.path.join(ROOT, "i18n", lang, book_id, "blurb.md")

    nodes = {}
    for fname in sorted(os.listdir(src_dir)):
        if fname.endswith(".md"):
            nid = fname[:-3]
            nodes[nid] = parse_node(os.path.join(src_dir, fname), nid)

    cover_choices = [{"text": cfg["start_btn"][lang], "target": "N01"}]
    if book_id == "detective":
        cover_choices.append({"text": cfg["extra_btn"][lang], "target": "TEA_BREAK"})
        tb = TEA_BREAK_LOCALES[lang]
        nodes["TEA_BREAK"] = {
            "id": "TEA_BREAK",
            "title": tb["title"],
            "body": tb["body"],
            "choices": [
                {"text": tb["c1"], "target": "N01"},
                {"text": tb["c2"], "target": "COVER"},
            ],
            "isEnding": False,
        }
    elif book_id in GHOST_BREAKS:
        gb = GHOST_BREAKS[book_id]
        cover_choices.append({"text": gb["btn"][lang], "target": "GHOST_BREAK"})
        gl = gb[lang]
        nodes["GHOST_BREAK"] = {
            "id": "GHOST_BREAK",
            "title": gl["title"],
            "body": gl["body"],
            "choices": [
                {"text": gl["c1"], "target": "N01"},
                {"text": gl["c2"], "target": "COVER"},
            ],
            "isEnding": False,
        }

    nodes["COVER"] = {
        "id": "COVER",
        "title": bmeta["title"],
        "body": load_blurb_html(blurb_file),
        "choices": cover_choices,
        "isEnding": False,
        "isCover": True,
    }

    nodes_json = json.dumps(nodes, ensure_ascii=False)
    blurb_label = (
        GHOST_BREAKS[book_id]["blurb_heading"][lang]
        if book_id in GHOST_BREAKS
        else cfg.get("blurb_heading", {}).get(lang, u["blurb_label"])
    )
    lang_links = build_lang_links(cfg["out"], lang)

    stat_nodes_json = json.dumps(cfg.get("stat_nodes", []))
    init_items_json = json.dumps(cfg["initial_items"])
    triggers_json = json.dumps(cfg["item_triggers"])
    high_key = cfg.get("high_key", "")

    html_out = f"""<!DOCTYPE html>
<html lang="{u['html_lang']}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{bmeta['title']} | {bmeta['genre']}</title>
<link rel="icon" href="{asset_prefix}favicon.svg" type="image/svg+xml">
<link rel="manifest" href="{asset_prefix}site.webmanifest">
<meta name="description" content="{html.escape(bmeta['blurb'])}">
<meta property="og:type" content="book">
<meta property="og:title" content="{html.escape(bmeta['title'])}">
<meta property="og:description" content="{html.escape(bmeta['blurb'])}">
<meta property="og:image" content="{asset_prefix}{cfg['cover']}">
<style>
  :root {{
    --bg: {t['bg']};
    --card: {t['card']};
    --ink: {t['ink']};
    --muted: {t['muted']};
    --accent: {t['accent']};
    --border: {t['border']};
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    padding: 24px 16px 64px;
    background: {t['body_bg']};
    color: var(--ink);
    font-family: {t['font']};
    line-height: 1.7;
    min-height: 100vh;
  }}
  .wrap {{ max-width: 740px; margin: 0 auto; }}
  header {{
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center;
    gap: 12px; padding-bottom: 14px; margin-bottom: 22px;
    border-bottom: 1px solid {t['header_border']};
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: 13px; color: {t['header_text']};
  }}
  .brand {{ font-weight: 700; color: {t['brand_color']}; font-size: 15px; letter-spacing: 0.02em; }}
  .stats {{ display: flex; gap: 8px; align-items: center; flex-wrap: wrap; }}
  .pill {{
    background: {t['pill_bg']}; border: 1px solid {t['header_border']};
    padding: 4px 10px; border-radius: 999px;
  }}
  .lang-switch {{
    display: inline-flex; gap: 3px; padding: 2px; border-radius: 999px;
    border: 1px solid {t['header_border']}; font-size: 11px;
  }}
  .lang-pill {{ padding: 2px 8px; border-radius: 999px; color: inherit; text-decoration: none; font-weight: 600; opacity: 0.75; }}
  .lang-pill:hover {{ opacity: 1; }}
  .lang-pill.active {{ background: var(--accent); color: {t['choice_hover_ink']}; opacity: 1; }}
  .card {{
    background: var(--card); border: 1px solid var(--border); border-radius: 12px;
    padding: 32px 34px; box-shadow: 0 14px 36px rgba(0, 0, 0, 0.22);
  }}
  h1 {{
    margin-top: 0; font-size: 25px; line-height: 1.3; color: var(--ink);
    border-bottom: 1px solid var(--border); padding-bottom: 12px;
  }}
  p {{ margin: 0 0 15px; font-size: 18px; }}
  p.bullet {{ padding-left: 14px; }}
  ol {{ margin: 0 0 16px; padding-left: 24px; font-size: 17px; }}
  li {{ margin-bottom: 6px; }}
  .ending-badge {{
    display: inline-block; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em;
    color: var(--accent); margin-bottom: 8px;
  }}
  .choices {{
    margin-top: 26px; padding-top: 18px; border-top: 1px solid var(--border);
    display: flex; flex-direction: column; gap: 10px;
  }}
  button.choice-btn {{
    text-align: left; background: {t['choice_bg']}; border: 1px solid var(--border);
    border-radius: 8px; padding: 13px 16px;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: 15px; line-height: 1.45; color: var(--ink); cursor: pointer;
    transition: all 0.15s ease;
  }}
  button.choice-btn:hover {{
    background: var(--accent); border-color: var(--accent); color: {t['choice_hover_ink']};
    transform: translateY(-1px);
  }}
  .toolbar {{
    margin-top: 18px; display: flex; justify-content: space-between; flex-wrap: wrap; gap: 10px;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: 13px; color: {t['header_text']};
  }}
  .link-btn {{ background: none; border: none; color: inherit; cursor: pointer; padding: 4px 0; text-decoration: underline; }}
  .link-btn:hover {{ color: var(--accent); }}
  .cover-wrap {{
    position: relative; margin: -32px -34px 24px; border-radius: 12px 12px 0 0;
    overflow: hidden; border-bottom: 1px solid var(--border);
  }}
  .cover-wrap img {{ display: block; width: 100%; max-height: 460px; object-fit: cover; object-position: center 25%; }}
  .cover-title {{
    position: absolute; top: 0; left: 0; right: 0; padding: 26px 28px 38px;
    background: linear-gradient(to bottom, {t['cover_grad']}, transparent); color: {t['cover_ink']};
  }}
  .cover-title h1 {{ margin: 0; padding: 0; border: none; color: {t['cover_ink']}; font-size: 28px; text-shadow: 0 2px 10px rgba(0,0,0,0.5); }}
  .cover-subtitle {{
    margin-top: 6px; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: 12px; letter-spacing: 0.08em; text-transform: uppercase; color: {t['cover_sub']};
  }}
  .blurb-label {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em;
    color: var(--accent); margin-bottom: 10px;
  }}
  @media (max-width: 600px) {{
    .card {{ padding: 22px 18px; }}
    .cover-wrap {{ margin: -22px -18px 20px; }}
    .cover-title h1 {{ font-size: 22px; }}
    p {{ font-size: 17px; }}
  }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div class="brand">{bmeta['title']}</div>
    <div class="stats">
      <span class="pill" id="stat-pill"></span>
      <span class="pill" id="items-pill"></span>
      <span class="pill" id="endings-pill"></span>
      <nav class="lang-switch" aria-label="Language">{lang_links}</nav>
    </div>
  </header>

  <main class="card" id="scene"></main>

  <div class="toolbar">
    <a class="link-btn" href="index.html">{u['back_to_library']}</a>
    <button class="link-btn" id="back-btn" onclick="goBack()">{u['step_back']}</button>
    <button class="link-btn" onclick="goCover()">{u['cover_blurb']}</button>
    <button class="link-btn" onclick="restart()">{u['restart']}</button>
  </div>
</div>

<script>
const NODES = {nodes_json};
const ITEM_TRIGGERS = {triggers_json};
const STAT_NODES = new Set({stat_nodes_json});
const INIT_ITEMS = {init_items_json};
const ENDINGS_KEY = {json.dumps(cfg['endings_key'])};
const STAT_TYPE = {json.dumps(cfg['stat_type'])};
const HIGH_KEY = {json.dumps(high_key)};
const STAT_LABEL = {json.dumps(cfg['stat_label'][lang], ensure_ascii=False)};
const INV_LABEL = {json.dumps(cfg['inv_label'][lang], ensure_ascii=False)};
const ENDING_BADGE_TPL = {json.dumps(u['ending_badge'], ensure_ascii=False)};
const ENDINGS_PILL_TPL = {json.dumps(u['endings_pill'], ensure_ascii=False)};
const GENRE_LABEL = {json.dumps(bmeta['genre'], ensure_ascii=False)};
const BLURB_LABEL = {json.dumps(blurb_label, ensure_ascii=False)};
const COVER_SRC = {json.dumps(asset_prefix + cfg['cover'])};

let state = {{
  current: 'COVER',
  history: [],
  items: new Set(INIT_ITEMS),
  stat: 0,
  steps: 0
}};

function setLang(code) {{
  try {{ localStorage.setItem('library_lang', code); }} catch {{}}
}}

function loadEndings() {{
  try {{
    return new Set(JSON.parse(localStorage.getItem(ENDINGS_KEY) || '[]'));
  }} catch {{ return new Set(); }}
}}

function saveEnding(eid) {{
  const s = loadEndings();
  s.add(eid);
  try {{ localStorage.setItem(ENDINGS_KEY, JSON.stringify([...s])); }} catch {{}}
  return s;
}}

function render() {{
  const node = NODES[state.current];
  if (ITEM_TRIGGERS[state.current]) {{
    ITEM_TRIGGERS[state.current].forEach(it => state.items.add(it));
  }}

  let endingsSet = loadEndings();
  let endingBadge = '';
  if (node.isEnding) {{
    endingsSet = saveEnding(node.id);
    const msg = ENDING_BADGE_TPL.replace('{{found}}', endingsSet.size).replace('{{steps}}', state.steps);
    endingBadge = `<div class="ending-badge">${{msg}}</div>`;
  }}

  const statVal = STAT_TYPE === 'steps' ? state.steps : state.stat;
  document.getElementById('stat-pill').textContent = `${{STAT_LABEL}}: ${{statVal}}`;
  document.getElementById('items-pill').textContent = `${{INV_LABEL}}: ${{state.items.size}}`;
  document.getElementById('endings-pill').textContent = ENDINGS_PILL_TPL.replace('{{found}}', endingsSet.size);
  document.getElementById('back-btn').style.visibility = state.history.length ? 'visible' : 'hidden';

  const visibleChoices = node.choices.filter(c => {{
    if (!c.req) return true;
    return c.req.some(r => (HIGH_KEY && r === HIGH_KEY) ? state.stat >= 2 : state.items.has(r));
  }});

  const choicesHtml = visibleChoices.map(c =>
    `<button class="choice-btn" onclick="choose('${{c.target}}', ${{c.delta || 0}})">${{c.text}}</button>`
  ).join('');

  const headerHtml = node.isCover ? `
    <div class="cover-wrap">
      <img src="${{COVER_SRC}}" alt="${{node.title}}">
      <div class="cover-title">
        <div class="cover-subtitle">${{GENRE_LABEL}}</div>
        <h1>${{node.title}}</h1>
      </div>
    </div>
    <div class="blurb-label">${{BLURB_LABEL}}</div>
  ` : `
    ${{endingBadge}}
    <h1>${{node.title}}</h1>
  `;

  document.getElementById('scene').innerHTML = `
    ${{headerHtml}}
    ${{node.body}}
    <div class="choices">${{choicesHtml}}</div>
  `;
  window.scrollTo({{ top: 0, behavior: 'smooth' }});
}}

function choose(target, extraDelta = 0) {{
  if (target === 'N01' && (NODES[state.current].isEnding || state.current === 'COVER' || state.current === 'TEA_BREAK')) {{
    restart();
    return;
  }}
  state.history.push({{
    current: state.current,
    items: new Set(state.items),
    stat: state.stat,
    steps: state.steps
  }});
  state.current = target;
  if (target !== 'COVER' && target !== 'TEA_BREAK') {{
    state.steps += 1;
  }}
  state.stat += extraDelta;
  if (STAT_NODES.has(target)) {{
    state.stat += 1;
  }}
  render();
}}

function goBack() {{
  if (!state.history.length) return;
  const prev = state.history.pop();
  state.current = prev.current;
  state.items = prev.items;
  state.stat = prev.stat;
  state.steps = prev.steps;
  render();
}}

function goCover() {{
  state = {{ current: 'COVER', history: [], items: new Set(INIT_ITEMS), stat: 0, steps: 0 }};
  render();
}}

function restart() {{
  state = {{ current: 'N01', history: [], items: new Set(INIT_ITEMS), stat: 0, steps: 0 }};
  render();
}}

render();
</script>
</body>
</html>
"""
    out_dir = BUILD_DIR if lang == "en" else os.path.join(BUILD_DIR, lang)
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, cfg["out"])
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_out)
    print(f"Built {out_path} ({lang}, {len(nodes)} nodes)")


def main():
    with open(I18N_FILE, encoding="utf-8") as f:
        ui_data = json.load(f)

    for lang in ["en", "ru", "uk"]:
        for book_id in BOOK_CONFIG:
            build_book(book_id, lang, ui_data)


if __name__ == "__main__":
    main()
