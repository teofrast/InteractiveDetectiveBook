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
                r"^\s*-\s*\[([^\]]+)\]\(([^)]+)\.md\)(?:\s*<!--\s*(req|heat|sinc|par|sense):([a-z0-9_|]+)\s*-->)?\s*$",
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

    nodes["COVER"] = {
        "id": "COVER",
        "title": bmeta["title"],
        "body": load_blurb_html(blurb_file),
        "choices": cover_choices,
        "isEnding": False,
        "isCover": True,
    }

    nodes_json = json.dumps(nodes, ensure_ascii=False)
    blurb_label = cfg.get("blurb_heading", {}).get(lang, u["blurb_label"])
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
