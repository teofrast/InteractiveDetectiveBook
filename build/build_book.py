import json
import os
import re
import html

SRC_DIR = os.path.join(os.path.dirname(__file__), "..", "04_chapters", "v2_revised")
BLURB_FILE = os.path.join(os.path.dirname(__file__), "..", "01_title_and_blurb", "v3_cover_blurb.md")
OUT_FILE = os.path.join(os.path.dirname(__file__), "detective.html")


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
            m = re.match(r"^\s*-\s*\[([^\]]+)\]\(([^)]+)\.md\)\s*$", line)
            if m:
                choices.append({"text": m.group(1), "target": m.group(2)})
            continue
        body_lines.append(line)

    # Convert body_lines to simple HTML paragraphs / lists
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
        "title": "Осторожно: за углом — я!",
        "body": blurb_html,
        "choices": [
            {"text": "Всё равно открыть книгу (вопреки совету литературного негра)", "target": "N01"},
            {"text": "Послушаться и не читать — пойти попить чаю", "target": "TEA_BREAK"}
        ],
        "isEnding": False,
        "isCover": True
    }
    nodes["TEA_BREAK"] = {
        "id": "TEA_BREAK",
        "title": "Мудрое решение",
        "body": "<p>Вы закрываете книгу, ставите чайник и смотрите на голубей за окном. Где-то в Порто-Ветро инспектор Бруно Ковачич в одиночестве пытается не наступить на козу, а вымышленный литературный негр впервые за месяц одобрительно кивает.</p><p>Но если чай уже остыл и любопытство всё-таки победило — первая глава всё ещё на месте.</p>",
        "choices": [
            {"text": "Ладно, чай допит — открыть первую главу", "target": "N01"},
            {"text": "Вернуться к обложке", "target": "COVER"}
        ],
        "isEnding": False
    }

    nodes_json = json.dumps(nodes, ensure_ascii=False)

    template = f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Осторожно: за углом — я! | Интерактивная книга-игра</title>
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="manifest" href="site.webmanifest">
<meta name="description" content="Интерактивный абсурдистский детектив про инспектора Бруно Ковачича в Порто-Ветро.">
<meta property="og:type" content="book">
<meta property="og:title" content="Осторожно: за углом — я!">
<meta property="og:description" content="Интерактивный детектив-комедия абсурда. 37 узлов, улики и 6 неожиданных финалов.">
<meta property="og:image" content="cover.jpg">
<style>
  :root {{
    --bg: #f6f1e7;
    --card: #fffdf8;
    --ink: #23201c;
    --muted: #6e6559;
    --accent: #b84a27;
    --accent-hover: #93371a;
    --border: #e3d9c6;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    padding: 24px 16px 64px;
    background: var(--bg);
    color: var(--ink);
    font-family: Georgia, "Times New Roman", serif;
    line-height: 1.68;
  }}
  .wrap {{
    max-width: 740px;
    margin: 0 auto;
  }}
  header {{
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    padding-bottom: 14px;
    margin-bottom: 22px;
    border-bottom: 1px solid var(--border);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: 13px;
    color: var(--muted);
  }}
  .brand {{
    font-weight: 700;
    color: var(--ink);
    font-size: 15px;
    letter-spacing: 0.02em;
  }}
  .stats {{
    display: flex;
    gap: 14px;
    align-items: center;
    flex-wrap: wrap;
  }}
  .pill {{
    background: var(--card);
    border: 1px solid var(--border);
    padding: 4px 10px;
    border-radius: 999px;
  }}
  .card {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 32px 34px;
    box-shadow: 0 8px 28px rgba(35, 32, 28, 0.06);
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
  ol {{ margin: 0 0 16px; padding-left: 24px; font-size: 17px; }}
  li {{ margin-bottom: 6px; }}
  .bonus-box {{
    margin: 20px 0 8px;
    padding: 14px 18px;
    background: #fdf5e6;
    border-left: 3px solid var(--accent);
    border-radius: 6px;
    font-size: 16px;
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
    background: #faf5eb;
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
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: 13px;
  }}
  .link-btn {{
    background: none;
    border: none;
    color: var(--muted);
    cursor: pointer;
    padding: 4px 0;
    text-decoration: underline;
  }}
  .link-btn:hover {{ color: var(--accent); }}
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
    object-position: center 22%;
  }}
  .cover-title {{
    position: absolute;
    top: 0; left: 0; right: 0;
    padding: 26px 28px 36px;
    background: linear-gradient(to bottom, rgba(35, 32, 28, 0.78), rgba(35, 32, 28, 0));
    color: #fffdf8;
  }}
  .cover-title h1 {{
    margin: 0;
    padding: 0;
    border: none;
    color: #fffdf8;
    font-size: 30px;
    text-shadow: 0 2px 10px rgba(0,0,0,0.45);
  }}
  .cover-subtitle {{
    margin-top: 6px;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: 13px;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    opacity: 0.9;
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
    <div class="brand">«Осторожно: за углом — я!»</div>
    <div class="stats">
      <span class="pill" id="steps-pill">Отвлечений: 0</span>
      <span class="pill" id="items-pill">Улики: 0</span>
      <span class="pill" id="endings-pill">Финалы: 0 / 6</span>
    </div>
  </header>

  <main class="card" id="scene"></main>

  <div class="toolbar">
    <a class="link-btn" href="index.html">← Библиотека</a>
    <button class="link-btn" id="back-btn" onclick="goBack()">← Шаг назад</button>
    <button class="link-btn" onclick="goCover()">Обложка и аннотация</button>
    <button class="link-btn" onclick="restart()">Начать расследование заново</button>
  </div>
</div>

<script>
const NODES = {nodes_json};

const ITEM_TRIGGERS = {{
  A02: {{ id: 'feather', label: 'Павлинье перо в масле' }},
  A07: {{ id: 'cheek', label: 'Опухшая от двери щека' }},
  B02: {{ id: 'badge', label: 'Жетон из герани' }},
  B07: {{ id: 'dolphin', label: 'Магнитик с дельфином' }},
  C06: {{ id: 'brine', label: 'Запах маринованных сардин' }},
  P01: {{ id: 'handcuffs', label: 'Наручники без ключа' }}
}};

let state = {{
  current: 'COVER',
  history: [],
  items: new Set(),
  steps: 0
}};

function loadEndings() {{
  try {{
    return new Set(JSON.parse(localStorage.getItem('porto_vetro_endings') || '[]'));
  }} catch {{ return new Set(); }}
}}

function saveEnding(eid) {{
  const s = loadEndings();
  s.add(eid);
  try {{ localStorage.setItem('porto_vetro_endings', JSON.stringify([...s])); }} catch {{}}
  return s;
}}

function getBonusHtml(nodeId) {{
  if (!nodeId.startsWith('E')) return '';
  const notes = [];
  if (state.items.has('handcuffs')) {{
    notes.push('На запястьях инспектора звенят <strong>наручники без ключа</strong> — наглядное доказательство того, что он действительно пытался сдаться.');
  }}
  if (state.items.has('dolphin')) {{
    notes.push('К пряжке ремня всё ещё намертво примагничен сувенирный <strong>дельфин в солнцезащитных очках</strong>.');
  }}
  if (state.items.has('feather')) {{
    notes.push('Из-за уха предательски выглядывает <strong>сине-зелёное перо павлина</strong> в оливковом масле.');
  }}
  if (state.items.has('brine')) {{
    notes.push('От плаща тянет таким густым <strong>сардиновым рассолом</strong>, что даже чайки на карнизе уважительно замолкают.');
  }}
  if (state.items.has('cheek') && nodeId === 'E04') {{
    notes.push('Левая щека, пострадавшая от двери химчистки «Снежинка Адриатики», придаёт ему особенно трагический вид.');
  }}
  if (!notes.length) return '';
  return `<div class="bonus-box"><strong>Детали вашего маршрута:</strong><br>${{notes.join('<br>')}}</div>`;
}}

function render() {{
  const node = NODES[state.current];
  if (ITEM_TRIGGERS[state.current]) {{
    state.items.add(ITEM_TRIGGERS[state.current].id);
  }}

  let endingsSet = loadEndings();
  let endingBadge = '';
  if (node.isEnding) {{
    endingsSet = saveEnding(node.id);
    endingBadge = `<div class="ending-badge">Открыт финал (${{endingsSet.size}} из 6) • Маршрут: ${{state.steps}} шагов</div>`;
  }}

  document.getElementById('steps-pill').textContent = `Отвлечений: ${{state.steps}}`;
  document.getElementById('items-pill').textContent = `Улики: ${{state.items.size}}`;
  document.getElementById('endings-pill').textContent = `Финалы: ${{endingsSet.size}} / 6`;
  document.getElementById('back-btn').style.visibility = state.history.length ? 'visible' : 'hidden';

  const choicesHtml = node.choices.map(c =>
    `<button class="choice-btn" onclick="choose('${{c.target}}')">${{c.text}}</button>`
  ).join('');

  const headerHtml = node.isCover ? `
    <div class="cover-wrap">
      <img src="cover.jpg" alt="Обложка книги: Осторожно: за углом — я!">
      <div class="cover-title">
        <div class="cover-subtitle">Интерактивная книга-игра</div>
        <h1>${{node.title}}</h1>
      </div>
    </div>
    <div class="blurb-label">Аннотация (написана без аванса и энтузиазма)</div>
  ` : `
    ${{endingBadge}}
    <h1>${{node.title}}</h1>
  `;

  document.getElementById('scene').innerHTML = `
    ${{headerHtml}}
    ${{node.body}}
    ${{getBonusHtml(node.id)}}
    <div class="choices">${{choicesHtml}}</div>
  `;
  window.scrollTo({{ top: 0, behavior: 'smooth' }});
}}

function choose(target) {{
  if (target === 'N01' && (NODES[state.current].isEnding || state.current === 'COVER' || state.current === 'TEA_BREAK')) {{
    restart();
    return;
  }}
  state.history.push({{
    current: state.current,
    items: new Set(state.items),
    steps: state.steps
  }});
  state.current = target;
  if (target !== 'COVER' && target !== 'TEA_BREAK') {{
    state.steps += 1;
  }}
  render();
}}

function goBack() {{
  if (!state.history.length) return;
  const prev = state.history.pop();
  state.current = prev.current;
  state.items = prev.items;
  state.steps = prev.steps;
  render();
}}

function goCover() {{
  state = {{ current: 'COVER', history: [], items: new Set(), steps: 0 }};
  render();
}}

function restart() {{
  state = {{ current: 'N01', history: [], items: new Set(), steps: 0 }};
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
