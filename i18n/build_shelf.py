import json
import os

ROOT = os.path.dirname(os.path.dirname(__file__))
I18N_FILE = os.path.join(ROOT, "i18n", "ui.json")
BUILD_DIR = os.path.join(ROOT, "build")

BOOK_STYLES = {
    "detective": {
        "width": "68px", "height": "305px",
        "spineBg": "linear-gradient(135deg, #9d3e20 0%, #6e2712 100%)",
        "spineInk": "#fdf3e4", "ribbon": "#e0b354", "badge": "#8be098",
        "glow": "rgba(184, 74, 39, 0.30)", "accent": "#e08956",
        "artifactSvg": """<svg viewBox="0 0 44 52" width="44" height="52" fill="none">
      <circle cx="19" cy="20" r="11" stroke="#d6b26e" stroke-width="2.5" fill="rgba(214,178,110,0.14)"/>
      <line x1="27" y1="28" x2="38" y2="41" stroke="#b87b48" stroke-width="4" stroke-linecap="round"/>
      <rect x="6" y="38" width="18" height="10" rx="1.5" fill="#efe2c8" transform="rotate(-8 6 38)"/>
      <line x1="9" y1="42" x2="20" y2="41" stroke="#9d3e20" stroke-width="1.2"/>
    </svg>""",
    },
    "scifi": {
        "width": "58px", "height": "286px",
        "spineBg": "linear-gradient(135deg, #1b3a4b 0%, #0d1f29 100%)",
        "spineInk": "#cdeff7", "ribbon": "#4dd0e1", "badge": "#8be098",
        "glow": "rgba(77, 208, 225, 0.28)", "accent": "#4dd0e1",
        "artifactSvg": """<svg viewBox="0 0 44 52" width="44" height="52" fill="none">
      <polygon points="22,8 37,17 37,35 22,44 7,35 7,17" stroke="#4dd0e1" stroke-width="2" fill="rgba(77,208,225,0.12)"/>
      <polygon points="22,15 31,20 31,32 22,37 13,32 13,20" stroke="#9be7f2" stroke-width="1.2"/>
      <circle cx="22" cy="26" r="3" fill="#4dd0e1"/>
    </svg>""",
    },
    "myth": {
        "width": "66px", "height": "316px",
        "spineBg": "linear-gradient(135deg, #274046 0%, #142226 100%)",
        "spineInk": "#ece4d4", "ribbon": "#c99749", "badge": "#8be098",
        "glow": "rgba(201, 151, 73, 0.28)", "accent": "#c99749",
        "artifactSvg": """<svg viewBox="0 0 44 52" width="44" height="52" fill="none">
      <ellipse cx="22" cy="40" rx="14" ry="5" fill="#2c383d" stroke="#c99749" stroke-width="1.5"/>
      <polygon points="22,12 27,39 17,39" fill="#c99749"/>
      <circle cx="22" cy="12" r="5" fill="#151b1e" stroke="#c99749" stroke-width="1.5"/>
    </svg>""",
    },
    "romance": {
        "width": "60px", "height": "284px",
        "spineBg": "linear-gradient(135deg, #7d3246 0%, #3e1722 100%)",
        "spineInk": "#f7e6ea", "ribbon": "#e295a7", "badge": "#8be098",
        "glow": "rgba(226, 149, 167, 0.28)", "accent": "#e295a7",
        "artifactSvg": """<svg viewBox="0 0 44 52" width="44" height="52" fill="none">
      <rect x="8" y="20" width="28" height="20" rx="2" fill="#f3e6e8" stroke="#8a4b5d" stroke-width="1.5"/>
      <path d="M8 21L22 32L36 21" stroke="#8a4b5d" stroke-width="1.5"/>
      <circle cx="22" cy="31" r="4" fill="#b84a5e"/>
    </svg>""",
    },
    "western": {
        "width": "62px", "height": "292px",
        "spineBg": "linear-gradient(135deg, #7c4a26 0%, #3d2211 100%)",
        "spineInk": "#f3e3c9", "ribbon": "#d69852", "badge": "#8be098",
        "glow": "rgba(214, 152, 82, 0.28)", "accent": "#d69852",
        "artifactSvg": """<svg viewBox="0 0 44 52" width="44" height="52" fill="none">
      <polygon points="22,10 25,20 35,20 27,26 30,36 22,30 14,36 17,26 9,20 19,20" fill="#d6b26e" stroke="#7a582b" stroke-width="1.2"/>
    </svg>""",
    },
    "fantasy": {
        "width": "74px", "height": "296px",
        "spineBg": "linear-gradient(135deg, #2d513e 0%, #172d22 100%)",
        "spineInk": "#f4e8c1", "ribbon": "#d6b26e", "badge": "#8be098",
        "glow": "rgba(130, 178, 120, 0.28)", "accent": "#9bd18b",
        "artifactSvg": """<svg viewBox="0 0 44 52" width="44" height="52" fill="none">
      <circle cx="22" cy="28" r="14" stroke="#d6b26e" stroke-width="2.5" fill="rgba(214,178,110,0.12)"/>
      <polygon points="22,17 25,28 22,39 19,28" fill="#d6b26e"/>
      <circle cx="22" cy="11" r="3" stroke="#d6b26e" stroke-width="1.8"/>
    </svg>""",
    },
}

BOOK_ORDER = ["detective", "scifi", "myth", "romance", "western", "fantasy"]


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
    asset_prefix = "" if lang == "en" else "../"

    books_list = []
    for bid in BOOK_ORDER:
        bmeta = data["books"][bid]
        bl = bmeta[lang]
        st = BOOK_STYLES[bid]
        books_list.append({
            "id": bid,
            "genre": bl["genre"],
            "shortGenre": bl["shortGenre"],
            "title": bl["title"],
            "status": bl["status"],
            "url": bmeta["url"],
            "coverImg": asset_prefix + bmeta["cover"],
            "blurb": bl["blurb"],
            "deskNote": bl["desk_note"],
            **st,
        })

    books_json = json.dumps(books_list, ensure_ascii=False)
    endings_keys_json = json.dumps([data["books"][bid]["endings_key"] for bid in BOOK_ORDER])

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
    endings_total_tpl = u["endings_total"]

    return f"""<!DOCTYPE html>
<html lang="{u['html_lang']}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{u['site_title']}</title>
<link rel="icon" href="{asset_prefix}favicon.svg" type="image/svg+xml">
<link rel="manifest" href="{asset_prefix}site.webmanifest">
<meta name="theme-color" content="#181411">
<meta name="description" content="{u['og_desc']}">
<meta property="og:type" content="website">
<meta property="og:title" content="{u['og_title']}">
<meta property="og:description" content="{u['og_desc']}">
<meta property="og:image" content="{asset_prefix}cover.jpg">{auto_detect_script}
<style>
  :root {{
    --wall: #181411;
    --wall-top: #231d18;
    --shelf-top: #5c3f28;
    --shelf-front: #3b2617;
    --shelf-edge: #745034;
    --ink: #f3ece1;
    --muted: #b3a594;
    --gold: #d6b26e;
    --room-glow: rgba(214, 152, 82, 0.22);
    --room-accent: #d69852;
    --book-scale: 1;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    min-height: 100vh;
    background:
      radial-gradient(ellipse 75% 55% at 50% 18%, var(--room-glow), transparent 70%),
      linear-gradient(180deg, var(--wall-top) 0%, var(--wall) 65%, #100d0b 100%);
    color: var(--ink);
    font-family: Georgia, "Times New Roman", serif;
    transition: background 0.6s ease;
    overflow-x: hidden;
  }}
  .gallery-wrap {{ max-width: 1120px; margin: 0 auto; padding: 32px 24px 72px; }}
  .topbar {{
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end;
    gap: 16px; padding-bottom: 20px; border-bottom: 1px solid rgba(255, 240, 220, 0.1);
  }}
  .eyebrow {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: 11px; letter-spacing: 0.18em; text-transform: uppercase; color: var(--gold); margin-bottom: 6px;
  }}
  h1.site-title {{ margin: 0; font-size: clamp(26px, 3.6vw, 38px); font-weight: 400; letter-spacing: 0.01em; color: var(--ink); }}
  .site-sub {{ margin: 6px 0 0; color: var(--muted); font-size: 15px; max-width: 560px; line-height: 1.5; }}
  .topbar-right {{ display: flex; flex-direction: column; align-items: flex-end; gap: 10px; }}
  .lang-switch {{
    display: inline-flex; gap: 4px; padding: 3px; border-radius: 999px;
    background: rgba(255, 248, 238, 0.05); border: 1px solid rgba(255, 248, 238, 0.12);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; font-size: 11.5px;
  }}
  .lang-pill {{
    padding: 4px 10px; border-radius: 999px; color: var(--muted); text-decoration: none; font-weight: 600;
  }}
  .lang-pill:hover {{ color: var(--ink); }}
  .lang-pill.active {{ background: var(--gold); color: #16120f; }}
  .library-stats {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: 13px; color: var(--muted); display: flex; gap: 10px; flex-wrap: wrap;
  }}
  .stat-pill {{
    padding: 6px 12px; border-radius: 999px;
    background: rgba(255, 248, 238, 0.05); border: 1px solid rgba(255, 248, 238, 0.12);
  }}
  .diorama-stage {{ margin-top: 42px; position: relative; }}
  .shelf-scene {{ position: relative; padding: 36px 28px 0; }}
  .shelf-unit + .shelf-unit {{ margin-top: 48px; }}
  .books-row {{
    display: flex; align-items: flex-end; justify-content: center; gap: 22px;
    flex-wrap: nowrap; position: relative; z-index: 2; padding-bottom: 2px;
  }}
  .book-slot {{ display: flex; align-items: flex-end; gap: 10px; position: relative; }}
  .book-spine {{
    position: relative;
    width: calc(var(--w, 64px) * var(--book-scale));
    height: calc(var(--h, 290px) * var(--book-scale));
    border-radius: 4px 5px 3px 3px; cursor: pointer; border: none; padding: 18px 8px;
    color: var(--spine-ink, #f7efe2); background: var(--spine-bg, #7c3520);
    box-shadow: inset 4px 0 8px rgba(255, 255, 255, 0.14), inset -6px 0 12px rgba(0, 0, 0, 0.42), -6px 8px 18px rgba(0, 0, 0, 0.55);
    display: flex; flex-direction: column; align-items: center; justify-content: space-between;
    transition: transform 0.35s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.35s ease;
    transform-origin: bottom center;
  }}
  .book-spine::before, .book-spine::after {{
    content: ""; position: absolute; left: 4px; right: 4px; height: 3px;
    border-top: 1px solid rgba(255, 255, 255, 0.22); border-bottom: 1px solid rgba(0, 0, 0, 0.35); pointer-events: none;
  }}
  .book-spine::before {{ top: 26px; }}
  .book-spine::after {{ bottom: 26px; }}
  .book-spine:hover, .book-spine:focus-visible, .book-spine.is-active {{
    transform: translateY(-16px) scale(1.03);
    box-shadow: inset 4px 0 10px rgba(255, 255, 255, 0.22), inset -6px 0 14px rgba(0, 0, 0, 0.48), 0 20px 34px rgba(0, 0, 0, 0.68), 0 0 24px var(--spine-glow, rgba(214, 152, 82, 0.25));
    outline: none;
  }}
  .spine-genre {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: 9px; letter-spacing: 0.16em; text-transform: uppercase; opacity: 0.78;
    writing-mode: vertical-rl; transform: rotate(180deg);
  }}
  .spine-title {{
    writing-mode: vertical-rl; transform: rotate(180deg);
    font-size: 14px; font-weight: 700; letter-spacing: 0.04em; line-height: 1.25;
    text-align: center; max-height: 165px; overflow: hidden; text-shadow: 0 1px 2px rgba(0, 0, 0, 0.45);
  }}
  .spine-badge {{
    width: 10px; height: 10px; border-radius: 50%;
    background: var(--badge-color, #d6b26e); box-shadow: 0 0 8px var(--badge-color, transparent); flex-shrink: 0;
  }}
  .ribbon {{
    position: absolute; bottom: -22px; left: 50%; transform: translateX(-50%);
    width: 10px; height: 24px; background: var(--ribbon-color, #b84a27);
    clip-path: polygon(0 0, 100% 0, 100% 100%, 50% 76%, 0 100%);
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.45); pointer-events: none; transition: height 0.3s ease;
  }}
  .book-spine:hover .ribbon {{ height: 30px; }}
  .artifact {{
    width: 44px; height: 52px; display: flex; align-items: flex-end; justify-content: center;
    filter: drop-shadow(0 6px 8px rgba(0, 0, 0, 0.65)); transition: transform 0.35s ease; pointer-events: none;
  }}
  .book-slot:hover .artifact {{ transform: translateY(-4px) rotate(-3deg); }}
  .shelf-plank {{
    position: relative; height: 22px; margin: 0 -10px;
    background: linear-gradient(180deg, var(--shelf-edge) 0%, var(--shelf-top) 25%, var(--shelf-front) 100%);
    border-radius: 3px; box-shadow: 0 14px 30px rgba(0, 0, 0, 0.75), inset 0 2px 3px rgba(255, 225, 190, 0.18); z-index: 1;
  }}
  .focus-plaque {{
    margin: 34px auto 0; max-width: 820px; background: rgba(28, 23, 19, 0.85);
    border: 1px solid rgba(255, 240, 220, 0.12); border-radius: 14px; padding: 24px 28px;
    display: grid; grid-template-columns: 1fr auto; gap: 20px; align-items: center;
    backdrop-filter: blur(8px); box-shadow: 0 16px 40px rgba(0, 0, 0, 0.45);
  }}
  .plaque-meta {{
    display: flex; align-items: center; gap: 10px; flex-wrap: wrap; margin-bottom: 8px;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; font-size: 12px;
  }}
  .genre-tag {{ text-transform: uppercase; letter-spacing: 0.12em; font-weight: 700; color: var(--room-accent); }}
  .status-chip {{
    padding: 3px 9px; border-radius: 999px; font-size: 11px;
    border: 1px solid rgba(126, 203, 137, 0.45); color: #9be0a5; background: rgba(126, 203, 137, 0.08);
  }}
  .plaque-title {{ margin: 0 0 8px; font-size: 24px; font-weight: 400; color: var(--ink); }}
  .plaque-desc {{ margin: 0; color: var(--muted); font-size: 15.5px; line-height: 1.6; }}
  .plaque-actions {{ display: flex; flex-direction: column; gap: 10px; min-width: 200px; }}
  .btn-primary {{
    display: inline-flex; align-items: center; justify-content: center; gap: 8px;
    padding: 13px 20px; border-radius: 8px; border: 1px solid var(--room-accent);
    background: var(--room-accent); color: #16120f;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: 14px; font-weight: 700; text-decoration: none; cursor: pointer;
  }}
  .btn-primary:hover {{ filter: brightness(1.08); }}
  .btn-ghost {{
    display: inline-flex; align-items: center; justify-content: center;
    padding: 10px 16px; border-radius: 8px; border: 1px solid rgba(255, 240, 220, 0.18);
    background: transparent; color: var(--ink);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; font-size: 13px; cursor: pointer;
  }}
  .btn-ghost:hover {{ border-color: rgba(255, 240, 220, 0.4); background: rgba(255, 255, 255, 0.05); }}
  .modal-backdrop {{
    position: fixed; inset: 0; background: rgba(10, 8, 7, 0.78); backdrop-filter: blur(6px);
    display: none; align-items: center; justify-content: center; padding: 20px; z-index: 50;
  }}
  .modal-backdrop.open {{ display: flex; }}
  .desk-spread {{
    width: 100%; max-width: 780px; background: #221c17;
    border: 1px solid rgba(255, 240, 220, 0.15); border-radius: 16px;
    overflow: hidden; box-shadow: 0 28px 70px rgba(0, 0, 0, 0.75);
    display: grid; grid-template-columns: 260px 1fr;
  }}
  .spread-cover {{
    padding: 28px 24px; display: flex; flex-direction: column; justify-content: space-between;
    position: relative; min-height: 360px; background: var(--cover-bg, #6b2e1b); color: #fff8ee;
  }}
  .spread-cover img {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; opacity: 0.88; }}
  .spread-cover-overlay {{ position: relative; z-index: 2; text-shadow: 0 2px 10px rgba(0, 0, 0, 0.7); }}
  .spread-body {{ padding: 28px 30px; display: flex; flex-direction: column; justify-content: space-between; gap: 20px; }}
  .spread-body h2 {{ margin: 4px 0 12px; font-size: 26px; font-weight: 400; }}
  .spread-body p {{ margin: 0 0 12px; color: var(--muted); line-height: 1.65; font-size: 15.5px; }}
  .spread-footer {{
    display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap;
    padding-top: 14px; border-top: 1px solid rgba(255, 240, 220, 0.1);
  }}
  @media (max-width: 760px) {{
    :root {{ --book-scale: 0.74; }}
    .gallery-wrap {{ padding: 20px 14px 48px; }}
    .topbar-right {{ align-items: flex-start; }}
    .diorama-stage {{ margin-top: 24px; }}
    .shelf-scene {{ padding: 18px 10px 0; }}
    .shelf-unit + .shelf-unit {{ margin-top: 38px; }}
    .books-row {{ gap: 14px; }}
    .book-slot {{ gap: 6px; }}
    .book-spine {{ padding: 10px 4px; gap: 6px; }}
    .book-spine::before {{ top: 18px; }}
    .book-spine::after {{ bottom: 18px; }}
    .spine-genre {{ font-size: 7px; letter-spacing: 0.1em; }}
    .spine-title {{ font-size: 10.5px; line-height: 1.15; max-height: 110px; }}
    .spine-badge {{ width: 7px; height: 7px; }}
    .artifact {{ width: 30px; height: 36px; }}
    .artifact svg {{ width: 30px; height: 36px; }}
    .ribbon {{ width: 8px; height: 18px; bottom: -16px; }}
    .focus-plaque {{ grid-template-columns: 1fr; padding: 18px; margin-top: 28px; }}
    .plaque-actions {{ min-width: 0; width: 100%; }}
    .desk-spread {{ grid-template-columns: 1fr; max-height: 90vh; overflow-y: auto; }}
    .spread-cover {{ min-height: 180px; }}
    .spread-body {{ padding: 20px; }}
    .spread-footer {{ flex-direction: column; align-items: stretch; }}
  }}
</style>
</head>
<body>
<div class="gallery-wrap">
  <header class="topbar">
    <div>
      <div class="eyebrow">{u['eyebrow']}</div>
      <h1 class="site-title">{u['h1']}</h1>
      <p class="site-sub">{u['subtitle']}</p>
    </div>
    <div class="topbar-right">
      <nav class="lang-switch" aria-label="Language">{lang_links}</nav>
      <div class="library-stats">
        <span class="stat-pill">{u['books_count']}</span>
        <span class="stat-pill" id="total-progress"></span>
      </div>
    </div>
  </header>

  <section class="diorama-stage">
    <div class="shelf-scene" id="shelf-scene"></div>
    <div class="focus-plaque" id="focus-plaque">
      <div>
        <div class="plaque-meta">
          <span class="genre-tag" id="plaque-genre"></span>
          <span class="status-chip" id="plaque-status"></span>
        </div>
        <h2 class="plaque-title" id="plaque-title"></h2>
        <p class="plaque-desc" id="plaque-desc"></p>
      </div>
      <div class="plaque-actions" id="plaque-actions"></div>
    </div>
  </section>

  <footer style="margin-top:40px; padding-top:18px; border-top:1px solid rgba(255,240,220,0.08); display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:12px; font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif; font-size:12.5px; color:var(--muted);">
    <span>{u['footer_note']}</span>
    <button class="btn-ghost" style="padding:6px 12px; font-size:12px;" onclick="resetAllProgress()">{u['reset_btn']}</button>
  </footer>
</div>

<div class="modal-backdrop" id="desk-modal" role="dialog" aria-modal="true">
  <div class="desk-spread" id="desk-spread"></div>
</div>

<script>
const BOOKS = {books_json};
const ENDINGS_KEYS = {endings_keys_json};
const UI = {json.dumps(u, ensure_ascii=False)};

let activeBookId = BOOKS[0].id;
let lastShelfCols = null;

function setLang(code) {{
  try {{ localStorage.setItem('library_lang', code); }} catch {{}}
}}

function getBookEndingsCount(key) {{
  try {{
    const arr = JSON.parse(localStorage.getItem(key) || '[]');
    return Array.isArray(arr) ? arr.length : 0;
  }} catch {{ return 0; }}
}}

function renderBookSlot(b) {{
  return `
    <div class="book-slot" onmouseenter="focusBook('${{b.id}}')">
      <button
        class="book-spine ${{b.id === activeBookId ? 'is-active' : ''}}"
        style="--w:${{b.width}}; --h:${{b.height}}; --spine-bg:${{b.spineBg}}; --spine-ink:${{b.spineInk}}; --spine-glow:${{b.glow}}; --ribbon-color:${{b.ribbon}}; --badge-color:${{b.badge}};"
        onclick="openDeskModal('${{b.id}}')"
        aria-label="${{b.genre}}: ${{b.title}}"
      >
        <span class="spine-genre">${{b.shortGenre}}</span>
        <span class="spine-title">${{b.title}}</span>
        <span class="spine-badge" title="${{b.status}}"></span>
        <span class="ribbon"></span>
      </button>
      <div class="artifact" aria-hidden="true">${{b.artifactSvg}}</div>
    </div>
  `;
}}

function renderShelf() {{
  const perShelf = window.innerWidth < 920 ? 3 : 6;
  lastShelfCols = perShelf;
  const shelves = [];
  for (let i = 0; i < BOOKS.length; i += perShelf) {{
    shelves.push(BOOKS.slice(i, i + perShelf));
  }}
  document.getElementById('shelf-scene').innerHTML = shelves.map(group => `
    <div class="shelf-unit">
      <div class="books-row">${{group.map(renderBookSlot).join('')}}</div>
      <div class="shelf-plank"></div>
    </div>
  `).join('');

  const totalEndings = ENDINGS_KEYS.reduce((sum, k) => sum + getBookEndingsCount(k), 0);
  document.getElementById('total-progress').textContent = UI.endings_total.replace('{{n}}', totalEndings);
  focusBook(activeBookId);
}}

function focusBook(id) {{
  activeBookId = id;
  const book = BOOKS.find(b => b.id === id);
  if (!book) return;
  document.documentElement.style.setProperty('--room-glow', book.glow);
  document.documentElement.style.setProperty('--room-accent', book.accent);
  document.querySelectorAll('.book-spine').forEach((el, idx) => {{
    el.classList.toggle('is-active', BOOKS[idx].id === id);
  }});
  document.getElementById('plaque-genre').textContent = book.genre;
  document.getElementById('plaque-status').textContent = book.status;
  document.getElementById('plaque-title').textContent = book.title;
  document.getElementById('plaque-desc').textContent = book.blurb;
  document.getElementById('plaque-actions').innerHTML = `
    <a class="btn-primary" href="${{book.url}}">${{UI.open_book}}</a>
    <button class="btn-ghost" onclick="openDeskModal('${{book.id}}')">${{UI.inspect_desk}}</button>
  `;
}}

function openDeskModal(id) {{
  const book = BOOKS.find(b => b.id === id);
  if (!book) return;
  focusBook(id);
  document.getElementById('desk-spread').innerHTML = `
    <div class="spread-cover" style="--cover-bg:${{book.spineBg}}">
      <img src="${{book.coverImg}}" alt="${{book.title}}">
      <div class="spread-cover-overlay">
        <div class="eyebrow" style="color:#f3dfc1">${{book.genre}}</div>
      </div>
      <div class="spread-cover-overlay">
        <h3 style="margin:0; font-size:24px; line-height:1.25;">${{book.title}}</h3>
      </div>
    </div>
    <div class="spread-body">
      <div>
        <div class="plaque-meta"><span class="status-chip">${{book.status}}</span></div>
        <h2>${{book.title}}</h2>
        <p>${{book.blurb}}</p>
        <p style="font-size:13.5px; opacity:0.85;">${{book.deskNote}}</p>
      </div>
      <div class="spread-footer">
        <button class="btn-ghost" onclick="closeDeskModal()">${{UI.return_shelf}}</button>
        <a class="btn-primary" href="${{book.url}}">${{UI.go_to_book}}</a>
      </div>
    </div>
  `;
  document.getElementById('desk-modal').classList.add('open');
}}

function closeDeskModal() {{
  document.getElementById('desk-modal').classList.remove('open');
}}

function resetAllProgress() {{
  if (!confirm(UI.reset_confirm)) return;
  ENDINGS_KEYS.forEach(k => {{ try {{ localStorage.removeItem(k); }} catch {{}} }});
  renderShelf();
}}

document.getElementById('desk-modal').addEventListener('click', (e) => {{
  if (e.target.id === 'desk-modal') closeDeskModal();
}});
document.addEventListener('keydown', (e) => {{
  if (e.key === 'Escape') closeDeskModal();
}});
window.addEventListener('resize', () => {{
  const nextCols = window.innerWidth < 920 ? 3 : 6;
  if (nextCols !== lastShelfCols) renderShelf();
}});

renderShelf();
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
