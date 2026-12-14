import json
import os

ROOT = os.path.dirname(os.path.dirname(__file__))
I18N_FILE = os.path.join(ROOT, "i18n", "ui.json")
BUILD_DIR = os.path.join(ROOT, "build")

BOOK_ORDER = [
    "detective", "scifi", "myth", "romance", "western", "fantasy",
    "gothic", "spy", "cyberpunk", "adventure", "historical",
    "postapoc", "psychthriller", "magicrealism",
]

BROADSHEET_LOCALES = {
    "en": {
        "topbar_brand": "Porto-Vetro Press · Complete 14-Volume Edition",
        "featured_badge": "Featured Finale · Vol. {num} · {genre}",
        "open_vol": "Open Volume {num} →",
        "catalog_title": "Complete Catalog (Vol. 01 — 14)",
        "catalog_hint": "Click any cover to read",
        "vol_prefix": "VOL.",
        "endings_short": "Endings: {n} / 6",
        "read_short": "Read →",
    },
    "ru": {
        "topbar_brand": "Издательство «Порто-Ветро» · Полное собрание из 14 томов",
        "featured_badge": "Финал серии · Том {num} · {genre}",
        "open_vol": "Открыть том {num} →",
        "catalog_title": "Полный каталог (Тома 01 — 14)",
        "catalog_hint": "Нажмите на любую книгу, чтобы читать",
        "vol_prefix": "ТОМ",
        "endings_short": "Финалы: {n} / 6",
        "read_short": "Читать →",
    },
    "uk": {
        "topbar_brand": "Видавництво «Порто-Ветро» · Повне зібрання з 14 томів",
        "featured_badge": "Фінал серії · Том {num} · {genre}",
        "open_vol": "Відкрити том {num} →",
        "catalog_title": "Повний каталог (Томи 01 — 14)",
        "catalog_hint": "Натисніть на будь-яку книжку, щоб читати",
        "vol_prefix": "ТОМ",
        "endings_short": "Фінали: {n} / 6",
        "read_short": "Читати →",
    },
}


def build_lang_links(lang: str) -> str:
    if lang == "en":
        targets = {"en": "index.html", "ru": "ru/index.html", "uk": "uk/index.html"}
    elif lang == "ru":
        targets = {"en": "../index.html", "ru": "index.html", "uk": "../uk/index.html"}
    else:
        targets = {"en": "../index.html", "ru": "../ru/index.html", "uk": "index.html"}

    parts = []
    for code in ["en", "ru", "uk"]:
        cls = "lang-pill active" if code == lang else "lang-pill"
        parts.append(
            f'<a class="{cls}" href="{targets[code]}" onclick="setLang(\'{code}\')">{code.upper()}</a>'
        )
    return "".join(parts)


def render_shelf(data: dict, lang: str) -> str:
    u = data["ui"][lang]
    loc = BROADSHEET_LOCALES[lang]
    asset_prefix = "" if lang == "en" else "../"

    books_list = []
    for idx, bid in enumerate(BOOK_ORDER, 1):
        bmeta = data["books"][bid]
        bl = bmeta[lang]
        books_list.append({
            "num": f"{idx:02d}",
            "id": bid,
            "genre": bl["genre"],
            "shortGenre": bl["shortGenre"],
            "title": bl["title"],
            "status": bl["status"],
            "url": bmeta["url"],
            "coverImg": asset_prefix + bmeta["cover"],
            "blurb": bl["blurb"],
            "deskNote": bl["desk_note"],
            "endingsKey": bmeta["endings_key"],
        })

    books_json = json.dumps(books_list, ensure_ascii=False)
    ui_json = json.dumps({**u, **loc}, ensure_ascii=False)

    auto_detect_script = ""
    if lang == "en":
        auto_detect_script = """
<script>
(function() {
  try {
    if (localStorage.getItem('library_lang')) return;
    var langs = navigator.languages || [navigator.language || ''];
    for (var i = 0; i < langs.length; i++) {
      var l = (langs[i] || '').toLowerCase();
      if (l.startsWith('uk')) { location.replace('uk/index.html'); return; }
      if (l.startsWith('ru')) { location.replace('ru/index.html'); return; }
      if (l.startsWith('en')) { return; }
    }
  } catch (e) {}
})();
</script>"""

    lang_links = build_lang_links(lang)

    return f"""<!DOCTYPE html>
<html lang="{u['html_lang']}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{u['site_title']}</title>
<link rel="icon" href="{asset_prefix}favicon.svg" type="image/svg+xml">
<link rel="manifest" href="{asset_prefix}site.webmanifest">
<meta name="theme-color" content="#f6f1e7">
<meta name="description" content="{u['og_desc']}">
<meta property="og:type" content="website">
<meta property="og:title" content="{u['og_title']}">
<meta property="og:description" content="{u['og_desc']}">
<meta property="og:image" content="{asset_prefix}cover.jpg">{auto_detect_script}
<style>
  :root {{
    --paper: #f6f1e7;
    --ink: #1a1815;
    --muted: #6c6358;
    --accent: #b84a27;
    --rule: #d5cbb8;
    --card: #fffdf8;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    background: var(--paper);
    color: var(--ink);
    font-family: Georgia, "Times New Roman", serif;
    line-height: 1.55;
  }}
  .topbar {{
    border-bottom: 1px solid var(--ink);
    padding: 10px 24px;
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    background: var(--card);
  }}
  .lang-switcher {{
    display: inline-flex;
    gap: 6px;
    align-items: center;
  }}
  .lang-pill {{
    display: inline-block;
    padding: 4px 10px;
    border: 1px solid var(--rule);
    color: var(--ink);
    text-decoration: none;
    font-size: 11px;
    font-weight: 700;
    transition: background 0.15s ease, border-color 0.15s ease, color 0.15s ease;
  }}
  .lang-pill:hover {{
    border-color: var(--ink);
  }}
  .lang-pill.active {{
    background: var(--ink);
    border-color: var(--ink);
    color: #fff;
  }}
  .wrap {{
    max-width: 1200px;
    margin: 0 auto;
    padding: 32px 24px 64px;
  }}
  .masthead {{
    border-bottom: 3px double var(--ink);
    padding-bottom: 24px;
    margin-bottom: 32px;
    display: grid;
    grid-template-columns: 1fr auto;
    gap: 20px;
    align-items: end;
  }}
  .kicker {{
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 0.14em;
    color: var(--accent);
    margin-bottom: 8px;
  }}
  h1 {{
    margin: 0;
    font-size: clamp(30px, 5vw, 54px);
    line-height: 1.06;
    letter-spacing: -0.02em;
    font-weight: 700;
  }}
  .sub {{
    margin: 12px 0 0;
    max-width: 660px;
    color: var(--muted);
    font-size: 17px;
  }}
  .stats-box {{
    text-align: right;
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 12px;
    border: 1px solid var(--ink);
    padding: 12px 16px;
    background: var(--card);
    white-space: nowrap;
  }}
  .stats-box div + div {{
    margin-top: 4px;
    color: var(--accent);
    font-weight: 700;
  }}
  .hero {{
    display: grid;
    grid-template-columns: 270px 1fr;
    gap: 32px;
    padding: 28px;
    background: var(--card);
    border: 1px solid var(--ink);
    margin-bottom: 40px;
    align-items: center;
  }}
  .hero img {{
    width: 100%;
    aspect-ratio: 3 / 4;
    object-fit: cover;
    display: block;
    border: 1px solid var(--rule);
  }}
  .hero-badge {{
    display: inline-block;
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: #fff;
    background: var(--accent);
    padding: 4px 10px;
    margin-bottom: 12px;
  }}
  .hero h2 {{
    margin: 0 0 10px;
    font-size: clamp(24px, 3vw, 34px);
    line-height: 1.15;
  }}
  .hero p {{
    margin: 0 0 14px;
    color: #3c362f;
    font-size: 16px;
  }}
  .hero-note {{
    font-size: 13.5px !important;
    color: var(--muted) !important;
    font-style: italic;
    margin-bottom: 20px !important;
  }}
  .btn {{
    display: inline-block;
    padding: 12px 22px;
    background: var(--ink);
    color: #fff;
    text-decoration: none;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: 13px;
    font-weight: 600;
    letter-spacing: 0.04em;
    transition: background 0.18s ease;
  }}
  .btn:hover {{
    background: var(--accent);
  }}
  .section-head {{
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: baseline;
    gap: 8px;
    border-bottom: 1px solid var(--ink);
    padding-bottom: 8px;
    margin-bottom: 24px;
  }}
  .section-head h3 {{
    margin: 0;
    font-size: 18px;
    text-transform: uppercase;
    letter-spacing: 0.08em;
  }}
  .section-hint {{
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 12px;
    color: var(--muted);
  }}
  .grid {{
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(255px, 1fr));
    gap: 24px;
  }}
  .card {{
    background: var(--card);
    border: 1px solid var(--rule);
    display: flex;
    flex-direction: column;
    transition: transform 0.2s ease, border-color 0.2s ease;
    text-decoration: none;
    color: inherit;
  }}
  .card:hover {{
    transform: translateY(-4px);
    border-color: var(--ink);
  }}
  .card-img-wrap {{
    position: relative;
    overflow: hidden;
    border-bottom: 1px solid var(--rule);
    background: #23201c;
  }}
  .card img {{
    width: 100%;
    aspect-ratio: 3 / 4;
    object-fit: cover;
    display: block;
  }}
  .card-num {{
    position: absolute;
    top: 10px;
    left: 10px;
    background: rgba(26, 24, 21, 0.88);
    color: #fff;
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 11px;
    padding: 3px 8px;
  }}
  .card-body {{
    padding: 16px;
    display: flex;
    flex-direction: column;
    flex: 1;
  }}
  .card-genre {{
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--accent);
    margin-bottom: 6px;
  }}
  .card-title {{
    margin: 0 0 8px;
    font-size: 19px;
    line-height: 1.25;
  }}
  .card-blurb {{
    margin: 0 0 14px;
    font-size: 14px;
    color: var(--muted);
    flex: 1;
  }}
  .card-foot {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-top: 10px;
    border-top: 1px solid var(--rule);
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 11px;
    color: var(--muted);
  }}
  .site-footer {{
    margin-top: 48px;
    padding-top: 18px;
    border-top: 1px solid var(--ink);
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: 13px;
    color: var(--muted);
  }}
  .reset-btn {{
    background: transparent;
    border: 1px solid var(--rule);
    color: var(--ink);
    padding: 6px 12px;
    font-family: inherit;
    font-size: 12px;
    cursor: pointer;
  }}
  .reset-btn:hover {{
    border-color: var(--accent);
    color: var(--accent);
  }}
  @media (max-width: 760px) {{
    .topbar {{
      padding: 10px 16px;
    }}
    .wrap {{
      padding: 22px 16px 48px;
    }}
    .masthead {{
      grid-template-columns: 1fr;
      gap: 14px;
      padding-bottom: 18px;
      margin-bottom: 24px;
    }}
    .sub {{
      font-size: 15px;
    }}
    .stats-box {{
      text-align: left;
      white-space: normal;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      gap: 8px 16px;
    }}
    .stats-box div + div {{
      margin-top: 0;
    }}
    .hero {{
      grid-template-columns: 1fr;
      gap: 18px;
      padding: 18px;
      margin-bottom: 28px;
    }}
    .hero img {{
      max-width: 220px;
      margin: 0 auto;
    }}
    .hero .btn {{
      display: block;
      text-align: center;
    }}
  }}
  @media (max-width: 540px) {{
    .grid {{
      grid-template-columns: 1fr;
      gap: 14px;
    }}
    .card {{
      display: grid;
      grid-template-columns: 112px 1fr;
    }}
    .card:hover {{
      transform: none;
    }}
    .card-img-wrap {{
      border-bottom: none;
      border-right: 1px solid var(--rule);
    }}
    .card img {{
      height: 100%;
      aspect-ratio: 3 / 4;
    }}
    .card-num {{
      top: 6px;
      left: 6px;
      font-size: 10px;
      padding: 2px 6px;
    }}
    .card-body {{
      padding: 12px 14px;
    }}
    .card-title {{
      font-size: 17px;
      margin-bottom: 6px;
    }}
    .card-blurb {{
      font-size: 13px;
      margin-bottom: 10px;
      display: -webkit-box;
      -webkit-line-clamp: 3;
      -webkit-box-orient: vertical;
      overflow: hidden;
    }}
  }}
</style>
</head>
<body>
  <div class="topbar">
    <span>{loc['topbar_brand']}</span>
    <div class="lang-switcher">{lang_links}</div>
  </div>
  <div class="wrap">
    <header class="masthead">
      <div>
        <div class="kicker">{u['eyebrow']}</div>
        <h1>{u['h1']}</h1>
        <p class="sub">{u['subtitle']}</p>
      </div>
      <div class="stats-box">
        <div>{u['books_count']}</div>
        <div id="total-progress">{u['endings_total'].replace('{n}', '0')}</div>
      </div>
    </header>

    <section class="hero" id="hero"></section>

    <div class="section-head">
      <h3>{loc['catalog_title']}</h3>
      <span class="section-hint">{loc['catalog_hint']}</span>
    </div>
    <section class="grid" id="grid"></section>

    <footer class="site-footer">
      <span>{u['footer_note']}</span>
      <button class="reset-btn" onclick="resetAllProgress()">{u['reset_btn']}</button>
    </footer>
  </div>
<script>
const BOOKS = {books_json};
const UI = {ui_json};

function setLang(code) {{
  try {{ localStorage.setItem('library_lang', code); }} catch {{}}
}}

function getBookEndingsCount(key) {{
  try {{
    const raw = localStorage.getItem(key);
    const arr = raw ? JSON.parse(raw) : [];
    return Array.isArray(arr) ? arr.length : 0;
  }} catch {{ return 0; }}
}}

function renderPage() {{
  const totalEndings = BOOKS.reduce((sum, b) => sum + getBookEndingsCount(b.endingsKey), 0);
  document.getElementById('total-progress').textContent = UI.endings_total.replace('{{n}}', totalEndings);

  const featured = BOOKS[BOOKS.length - 1];
  const badge = UI.featured_badge.replace('{{num}}', featured.num).replace('{{genre}}', featured.genre);
  const openBtn = UI.open_vol.replace('{{num}}', featured.num);
  document.getElementById('hero').innerHTML = `
    <img src="${{featured.coverImg}}" alt="${{featured.title}}">
    <div>
      <span class="hero-badge">${{badge}}</span>
      <h2>${{featured.title}}</h2>
      <p>${{featured.blurb}}</p>
      <p class="hero-note">${{featured.deskNote}}</p>
      <a class="btn" href="${{featured.url}}">${{openBtn}}</a>
    </div>
  `;

  document.getElementById('grid').innerHTML = BOOKS.map(b => {{
    const cnt = getBookEndingsCount(b.endingsKey);
    return `
      <a class="card" href="${{b.url}}">
        <div class="card-img-wrap">
          <img src="${{b.coverImg}}" alt="${{b.title}}" loading="lazy">
          <span class="card-num">${{UI.vol_prefix}} ${{b.num}}</span>
        </div>
        <div class="card-body">
          <div class="card-genre">${{b.genre}}</div>
          <h4 class="card-title">${{b.title}}</h4>
          <p class="card-blurb">${{b.blurb}}</p>
          <div class="card-foot">
            <span>${{UI.endings_short.replace('{{n}}', cnt)}}</span>
            <span>${{UI.read_short}}</span>
          </div>
        </div>
      </a>
    `;
  }}).join('');
}}

function resetAllProgress() {{
  if (!confirm(UI.reset_confirm)) return;
  BOOKS.forEach(b => {{ try {{ localStorage.removeItem(b.endingsKey); }} catch {{}} }});
  renderPage();
}}

renderPage();
</script>
</body>
</html>
"""


def main():
    with open(I18N_FILE, encoding="utf-8") as f:
        data = json.load(f)

    for lang in ["en", "ru", "uk"]:
        out_dir = BUILD_DIR if lang == "en" else os.path.join(BUILD_DIR, lang)
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "index.html")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(render_shelf(data, lang))
        print(f"Built shelf: {out_path} ({lang})")


if __name__ == "__main__":
    main()
