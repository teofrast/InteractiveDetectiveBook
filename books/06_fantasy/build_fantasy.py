import json
import os
import re
import html

ROOT = os.path.dirname(__file__)
SRC_DIR = os.path.join(ROOT, "03_chapters", "v2_revised")
BLURB_FILE = os.path.join(ROOT, "01_title_and_blurb", "v2_approved.md")
OUT_FILE = os.path.join(ROOT, "..", "..", "build", "fantasy.html")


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
                r"^\s*-\s*\[([^\]]+)\]\(([^)]+)\.md\)(?:\s*<!--\s*(req|sense):([a-z0-9_|]+)\s*-->)?\s*$",
                line,
            )
            if m:
                choice = {"text": m.group(1), "target": m.group(2)}
                if m.group(3) == "req":
                    choice["req"] = m.group(4).split("|")
                elif m.group(3) == "sense":
                    choice["sense"] = int(m.group(4))
                choices.append(choice)
            continue
        body_lines.append(line)

    html_parts = []
    for line in body_lines:
        s = line.strip()
        if not s:
            continue
        if s.startswith("- "):
            html_parts.append(f"<p class='bullet'>• {md_inline_to_html(s[2:])}</p>")
        else:
            html_parts.append(f"<p>{md_inline_to_html(s)}</p>")

    return {
        "id": node_id,
        "title": title,
        "body": "\n".join(html_parts),
        "choices": choices,
        "isEnding": node_id.startswith("E"),
    }


def load_blurb_html() -> str:
    with open(BLURB_FILE, encoding="utf-8") as f:
        lines = f.read().splitlines()
    paras = []
    for line in lines:
        s = line.strip()
        if s.startswith(">"):
            text = s[1:].strip()
            if text:
                paras.append(f"<p>{md_inline_to_html(text)}</p>")
    return "\n".join(paras)


def main():
    nodes = {}
    for fname in sorted(os.listdir(SRC_DIR)):
        if fname.endswith(".md"):
            nid = fname[:-3]
            nodes[nid] = parse_node(os.path.join(SRC_DIR, fname), nid)

    blurb_html = load_blurb_html()
    nodes["COVER"] = {
        "id": "COVER",
        "title": "Запасной Избранный",
        "body": blurb_html,
        "choices": [
            {"text": "Открыть переплётную мастерскую в дождливое утро", "target": "N01"}
        ],
        "isEnding": False,
        "isCover": True,
    }

    nodes_json = json.dumps(nodes, ensure_ascii=False)

    template = f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Запасной Избранный | Фэнтези</title>
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="manifest" href="site.webmanifest">
<meta name="description" content="Интерактивное фэнтези о столичном переплётчике, которого взяли в поход на подмену Избранному.">
<meta property="og:type" content="book">
<meta property="og:title" content="Запасной Избранный">
<meta property="og:description" content="Интерактивное фэнтези с деконструкцией квестов. 37 узлов и 6 финалов.">
<meta property="og:image" content="cover_fantasy.jpg">
<style>
  :root {{
    --bg: #17241d;
    --card: #f6efe0;
    --ink: #242119;
    --muted: #69604d;
    --accent: #3d6b4e;
    --accent-hover: #2d513b;
    --border: #d8ccb2;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    padding: 24px 16px 64px;
    background: radial-gradient(ellipse at top, #23382c 0%, var(--bg) 72%);
    color: var(--ink);
    font-family: Georgia, "Palatino Linotype", serif;
    line-height: 1.7;
    min-height: 100vh;
  }}
  .wrap {{ max-width: 740px; margin: 0 auto; }}
  header {{
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    padding-bottom: 14px;
    margin-bottom: 22px;
    border-bottom: 1px solid rgba(246, 239, 224, 0.2);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: 13px;
    color: #c5d4c8;
  }}
  .brand {{ font-weight: 700; color: #f6efe0; font-size: 15px; letter-spacing: 0.02em; }}
  .stats {{ display: flex; gap: 10px; align-items: center; flex-wrap: wrap; }}
  .pill {{
    background: rgba(246, 239, 224, 0.1);
    border: 1px solid rgba(246, 239, 224, 0.22);
    padding: 4px 10px;
    border-radius: 999px;
  }}
  .card {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 32px 34px;
    box-shadow: 0 16px 40px rgba(0, 0, 0, 0.42);
  }}
  h1 {{
    margin-top: 0;
    font-size: 25px;
    line-height: 1.3;
    color: var(--ink);
    border-bottom: 1px solid var(--border);
    padding-bottom: 12px;
  }}
  p {{ margin: 0 0 15px; font-size: 18px; }}
  p.bullet {{ padding-left: 14px; }}
  .bonus-box {{
    margin: 20px 0 8px;
    padding: 14px 18px;
    background: #eae2ce;
    border-left: 3px solid var(--accent);
    border-radius: 6px;
    font-size: 15.5px;
  }}
  .ending-badge {{
    display: inline-block;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: 12px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--accent);
    margin-bottom: 8px;
  }}
  .choices {{
    margin-top: 26px;
    padding-top: 18px;
    border-top: 1px solid var(--border);
    display: flex;
    flex-direction: column;
    gap: 10px;
  }}
  button.choice-btn {{
    text-align: left;
    background: #fcf8ee;
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 13px 16px;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: 15px;
    line-height: 1.45;
    color: var(--ink);
    cursor: pointer;
    transition: all 0.15s ease;
  }}
  button.choice-btn:hover {{
    background: var(--accent);
    border-color: var(--accent);
    color: #fff;
    transform: translateY(-1px);
  }}
  .toolbar {{
    margin-top: 18px;
    display: flex;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 10px;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: 13px;
  }}
  .link-btn {{
    background: none;
    border: none;
    color: #c5d4c8;
    cursor: pointer;
    padding: 4px 0;
    text-decoration: underline;
  }}
  .link-btn:hover {{ color: #fff; }}
  .cover-wrap {{
    position: relative;
    margin: -32px -34px 24px;
    border-radius: 12px 12px 0 0;
    overflow: hidden;
    border-bottom: 1px solid var(--border);
  }}
  .cover-wrap img {{
    display: block;
    width: 100%;
    max-height: 460px;
    object-fit: cover;
    object-position: center 25%;
  }}
  .cover-title {{
    position: absolute;
    top: 0; left: 0; right: 0;
    padding: 26px 28px 38px;
    background: linear-gradient(to bottom, rgba(23, 36, 29, 0.84), rgba(23, 36, 29, 0));
    color: #fcf8ee;
  }}
  .cover-title h1 {{
    margin: 0;
    padding: 0;
    border: none;
    color: #fcf8ee;
    font-size: 30px;
    text-shadow: 0 2px 10px rgba(0,0,0,0.5);
  }}
  .cover-subtitle {{
    margin-top: 6px;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: 12px;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #b7ddb8;
  }}
  .blurb-label {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: 12px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--accent);
    margin-bottom: 10px;
  }}
  @media (max-width: 600px) {{
    .card {{ padding: 22px 18px; }}
    .cover-wrap {{ margin: -22px -18px 20px; }}
    .cover-title h1 {{ font-size: 24px; }}
    p {{ font-size: 17px; }}
  }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div class="brand">«Запасной Избранный»</div>
    <div class="stats">
      <span class="pill" id="sense-pill">Здравый смысл: 0</span>
      <span class="pill" id="items-pill">Снаряжение: 1</span>
      <span class="pill" id="endings-pill">Финалы: 0 / 6</span>
    </div>
  </header>

  <main class="card" id="scene"></main>

  <div class="toolbar">
    <a class="link-btn" href="index.html">← Библиотека</a>
    <button class="link-btn" id="back-btn" onclick="goBack()">← Шаг назад</button>
    <button class="link-btn" onclick="goCover()">Обложка и аннотация</button>
    <button class="link-btn" onclick="restart()">Начать заново</button>
  </div>
</div>

<script>
const NODES = {nodes_json};

const ITEM_TRIGGERS = {{
  A02: ['fake_prophecy'],
  A03: ['dull_sword'],
  B02: ['red_chalk'],
  B04: ['dull_sword'],
  B06: ['tax_decree'],
  C02: ['tax_decree'],
  C03: ['olive_flask'],
  C06: ['red_chalk']
}};

let state = {{
  current: 'COVER',
  history: [],
  items: new Set(['notebook']),
  sense: 0,
  steps: 0
}};

function loadEndings() {{
  try {{
    return new Set(JSON.parse(localStorage.getItem('spare_chosen_endings') || '[]'));
  }} catch {{ return new Set(); }}
}}

function saveEnding(eid) {{
  const s = loadEndings();
  s.add(eid);
  try {{ localStorage.setItem('spare_chosen_endings', JSON.stringify([...s])); }} catch {{}}
  return s;
}}

function getRouteNotes(nodeId) {{
  if (!nodeId.startsWith('E')) return '';
  const notes = [];
  if (state.items.has('olive_flask')) {{
    notes.push('В суме поблёскивает <strong>фляга заморского масла</strong> из обоза с клеймом старого маяка.');
  }}
  if (state.items.has('red_chalk')) {{
    notes.push('В кармане остался <strong>красный грифель правки</strong> — редкий инструмент для упрямых клятв.');
  }}
  if (!notes.length && state.sense === 0) return '';
  return `<div class="bonus-box"><strong>Заметки переплётчика (Здравый смысл: ${{state.sense}}):</strong><br>${{notes.join('<br>') || 'Поход завершился куда мирнее, чем ожидал старый маг.'}}</div>`;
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
    endingBadge = `<div class="ending-badge">Открыт финал (${{endingsSet.size}} из 6) • Шагов: ${{state.steps}}</div>`;
  }}

  document.getElementById('sense-pill').textContent = `Здравый смысл: ${{state.sense}}`;
  document.getElementById('items-pill').textContent = `Снаряжение: ${{state.items.size}}`;
  document.getElementById('endings-pill').textContent = `Финалы: ${{endingsSet.size}} / 6`;
  document.getElementById('back-btn').style.visibility = state.history.length ? 'visible' : 'hidden';

  const visibleChoices = node.choices.filter(c => {{
    if (!c.req) return true;
    return c.req.some(r => r === 'high_sense' ? state.sense >= 2 : state.items.has(r));
  }});

  const choicesHtml = visibleChoices.map(c =>
    `<button class="choice-btn" onclick="choose('${{c.target}}', ${{c.sense || 0}})">${{c.text}}</button>`
  ).join('');

  const headerHtml = node.isCover ? `
    <div class="cover-wrap">
      <img src="cover_fantasy.jpg" alt="Обложка: Запасной Избранный">
      <div class="cover-title">
        <div class="cover-subtitle">Фэнтези • Интерактивная книга</div>
        <h1>${{node.title}}</h1>
      </div>
    </div>
    <div class="blurb-label">Аннотация</div>
  ` : `
    ${{endingBadge}}
    <h1>${{node.title}}</h1>
  `;

  document.getElementById('scene').innerHTML = `
    ${{headerHtml}}
    ${{node.body}}
    ${{getRouteNotes(node.id)}}
    <div class="choices">${{choicesHtml}}</div>
  `;
  window.scrollTo({{ top: 0, behavior: 'smooth' }});
}}

function choose(target, extraSense = 0) {{
  if (target === 'N01' && (NODES[state.current].isEnding || state.current === 'COVER')) {{
    restart();
    return;
  }}
  state.history.push({{
    current: state.current,
    items: new Set(state.items),
    sense: state.sense,
    steps: state.steps
  }});
  state.current = target;
  state.steps += 1;
  state.sense += extraSense;
  render();
}}

function goBack() {{
  if (!state.history.length) return;
  const prev = state.history.pop();
  state.current = prev.current;
  state.items = prev.items;
  state.sense = prev.sense;
  state.steps = prev.steps;
  render();
}}

function goCover() {{
  state = {{ current: 'COVER', history: [], items: new Set(['notebook']), sense: 0, steps: 0 }};
  render();
}}

function restart() {{
  state = {{ current: 'N01', history: [], items: new Set(['notebook']), sense: 0, steps: 0 }};
  render();
}}

render();
</script>
</body>
</html>
"""
    with open(OUT_FILE, "w", encoding="utf-8") as f:
        f.write(template)
    print(f"Built {OUT_FILE} with {len(nodes)} nodes.")


if __name__ == "__main__":
    main()
