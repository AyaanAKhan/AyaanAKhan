"""Generates every SVG asset for the AyaanAKhan profile README.

Run: python3 build.py   (writes into ./assets)
"""
import math
import os
from xml.sax.saxutils import escape

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(os.path.join(OUT, "cards"), exist_ok=True)
os.makedirs(os.path.join(OUT, "links"), exist_ok=True)

# ---------- palette ----------
BG = "#0A0E14"
PANEL = "#0E131A"
BORDER = "#1D2633"
TEXT = "#E6EDF3"
MUTED = "#8B949E"
DIM = "#3A4452"
EMBER = "#FF6B35"
TEAL = "#4FD1C5"
VIOLET = "#A78BFA"
GREEN = "#3FB950"

MONO = "'JetBrains Mono','SFMono-Regular','Cascadia Code',Consolas,'Liberation Mono',Menlo,monospace"
SANS = "'Inter','Segoe UI',-apple-system,BlinkMacSystemFont,'Helvetica Neue',Helvetica,Arial,sans-serif"
MONO_W = 0.60  # approx advance width of a mono glyph, as a fraction of font size


def t(s):
    return escape(s)


def write(name, svg):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(svg.strip() + "\n")


def dot_grid(pid, step=24, color=DIM, opacity=0.35):
    return f"""
  <pattern id="{pid}" width="{step}" height="{step}" patternUnits="userSpaceOnUse">
    <circle cx="1.5" cy="1.5" r="1.1" fill="{color}" opacity="{opacity}"/>
  </pattern>"""


# =====================================================================
# HEADER: name on the left, a "blast radius" of his stack on the right
# =====================================================================
def header():
    W, H = 1200, 420
    cx, cy, R = 905, 212, 178
    wave = 3.6  # seconds for one wave to reach R
    gap = wave / 2  # two waves in flight

    nodes = [
        # label, radius, angle(deg), color
        ("C++", 70, -35, EMBER),
        ("FastAPI", 100, 195, TEAL),
        ("Redis", 118, 120, EMBER),
        ("PostgreSQL", 150, 30, TEAL),
        ("TypeScript", 140, -110, VIOLET),
        ("ESP32", 108, 62, VIOLET),
        ("Docker", 165, 150, TEAL),
        ("React", 165, -70, EMBER),
        ("AWS", 168, -150, VIOLET),
        ("Python", 62, 112, TEAL),
    ]

    parts = []
    # faint dependency edges between neighbours, then from the core
    pts = []
    for label, r, a, col in nodes:
        x = cx + r * math.cos(math.radians(a))
        y = cy + r * math.sin(math.radians(a))
        pts.append((label, r, x, y, col))

    edges = [(0, 4), (0, 9), (9, 5), (5, 3), (1, 6), (2, 5), (8, 1), (7, 4), (3, 0), (2, 6)]
    for i, j in edges:
        _, _, x1, y1, _ = pts[i]
        _, _, x2, y2, _ = pts[j]
        parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{DIM}" stroke-width="1" opacity=".55"/>')
    for label, r, x, y, col in pts:
        parts.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="1" opacity=".18"/>')

    node_svg = []
    for idx, (label, r, x, y, col) in enumerate(pts):
        delay = (r / R) * wave % gap
        lx = x + (12 if x >= cx else -12)
        anchor = "start" if x >= cx else "end"
        node_svg.append(f"""
    <g class="node" style="animation-delay:{delay:.2f}s">
      <circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{col}" opacity=".16"/>
      <circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{col}"/>
      <text x="{lx:.1f}" y="{y + 4:.1f}" text-anchor="{anchor}" class="lbl">{t(label)}</text>
    </g>""")

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Ayaan Khan. Backend, ML infrastructure and systems engineer. Computer Engineering at NJIT, class of 2027.">
<defs>{dot_grid("g", 26)}
  <radialGradient id="glow" cx="{cx}" cy="{cy}" r="260" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="{EMBER}" stop-opacity=".22"/>
    <stop offset=".55" stop-color="{EMBER}" stop-opacity=".04"/>
    <stop offset="1" stop-color="{EMBER}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="fadeL" x1="0" x2="1">
    <stop offset="0" stop-color="{BG}" stop-opacity="1"/>
    <stop offset=".55" stop-color="{BG}" stop-opacity=".85"/>
    <stop offset="1" stop-color="{BG}" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="nameGrad" x1="0" x2="1">
    <stop offset="0" stop-color="{TEXT}"/>
    <stop offset="1" stop-color="#C9D1D9"/>
  </linearGradient>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="18"/></clipPath>
  <style>
    .lbl {{ font: 500 12px {MONO}; fill: {MUTED}; letter-spacing: .3px; }}
    .wave {{ transform-box: fill-box; transform-origin: center; animation: wave {wave}s linear infinite; }}
    .w2 {{ animation-delay: {gap}s; }}
    @keyframes wave {{
      0%   {{ transform: scale(.03); opacity: .9; }}
      75%  {{ opacity: .35; }}
      100% {{ transform: scale(1); opacity: 0; }}
    }}
    .node {{ transform-box: fill-box; transform-origin: center; animation: hit {gap}s ease-out infinite; opacity: .55; }}
    @keyframes hit {{
      0%   {{ opacity: 1; }}
      35%  {{ opacity: .55; }}
      100% {{ opacity: .55; }}
    }}
    .core {{ transform-box: fill-box; transform-origin: center; animation: core {gap}s ease-in-out infinite; }}
    @keyframes core {{ 0%,100% {{ transform: scale(1); }} 12% {{ transform: scale(1.35); }} }}
    .spin {{ transform-origin: {cx}px {cy}px; animation: spin 60s linear infinite; }}
    @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
    .caret {{ animation: blink 1.05s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    .live {{ transform-box: fill-box; transform-origin: center; animation: live 2s ease-out infinite; }}
    @keyframes live {{ 0% {{ transform: scale(1); opacity: .7; }} 100% {{ transform: scale(3.2); opacity: 0; }} }}
    .rise {{ opacity: 0; animation: rise .8s cubic-bezier(.2,.7,.2,1) forwards; }}
    @keyframes rise {{ from {{ opacity: 0; transform: translateY(10px); }} to {{ opacity: 1; transform: none; }} }}
  </style>
</defs>

<g clip-path="url(#frame)">
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <rect width="{W}" height="{H}" fill="url(#g)"/>
  <rect width="{W}" height="{H}" fill="url(#glow)"/>

  <!-- blast radius -->
  <g class="spin">
    <circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{BORDER}" stroke-width="1" stroke-dasharray="2 7"/>
    <circle cx="{cx}" cy="{cy}" r="{R * .62:.0f}" fill="none" stroke="{BORDER}" stroke-width="1" stroke-dasharray="2 7"/>
  </g>
  <circle cx="{cx}" cy="{cy}" r="{R * .3:.0f}" fill="none" stroke="{BORDER}" stroke-width="1"/>
  {''.join(parts)}
  <circle class="wave" cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{EMBER}" stroke-width="1.6" vector-effect="non-scaling-stroke"/>
  <circle class="wave w2" cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{EMBER}" stroke-width="1.6" vector-effect="non-scaling-stroke"/>
  {''.join(node_svg)}
  <circle cx="{cx}" cy="{cy}" r="16" fill="{EMBER}" opacity=".18"/>
  <circle class="core" cx="{cx}" cy="{cy}" r="7" fill="{EMBER}"/>

  <!-- left fade so the text always reads -->
  <rect width="700" height="{H}" fill="url(#fadeL)"/>

  <!-- identity -->
  <g class="rise">
    <text x="64" y="104" style="font: 500 15px {MONO}; fill: {MUTED};"><tspan fill="{EMBER}">~/ayaan</tspan> $ whoami<tspan class="caret" fill="{TEXT}"> &#9608;</tspan></text>
  </g>
  <g class="rise" style="animation-delay:.12s">
    <text x="60" y="186" style="font: 800 76px {SANS}; letter-spacing: -2.5px;" fill="url(#nameGrad)">Ayaan Khan</text>
  </g>
  <g class="rise" style="animation-delay:.24s">
    <text x="64" y="232" style="font: 500 22px {SANS}; fill: {TEXT};">I build systems that show their work.</text>
    <text x="64" y="266" style="font: 400 16px {SANS}; fill: {MUTED};">Backend, ML infrastructure, data and C++ systems.</text>
  </g>

  <g class="rise" style="animation-delay:.36s">
    <rect x="64" y="304" width="254" height="38" rx="19" fill="{PANEL}" stroke="{BORDER}"/>
    <circle class="live" cx="86" cy="323" r="5" fill="{GREEN}"/>
    <circle cx="86" cy="323" r="5" fill="{GREEN}"/>
    <text x="102" y="328" style="font: 500 13px {MONO}; fill: {TEXT};">open to 2027 new-grad SWE</text>

    <rect x="330" y="304" width="206" height="38" rx="19" fill="{PANEL}" stroke="{BORDER}"/>
    <text x="352" y="328" style="font: 500 13px {MONO}; fill: {MUTED};"><tspan fill="{TEAL}">NJIT</tspan> CompE <tspan fill="{DIM}">/</tspan> NY + NJ</text>
  </g>

  <text x="{W - 28}" y="{H - 22}" text-anchor="end" style="font: 400 11px {MONO}; fill: {DIM};">blast_radius(ayaan) &#8594; everything it touches</text>
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="{BORDER}"/>
</svg>
"""
    write("header.svg", svg)


# =====================================================================
# SECTION TITLES
# =====================================================================
def section(num, title, note=""):
    W, H = 1200, 64
    tw = len(title) * 22 * 0.62 + len(num) * 14 * MONO_W
    line_x = 64 + 44 + len(title) * 13.2 + 24
    note_svg = ""
    if note:
        note_svg = f'<text x="{W}" y="40" text-anchor="end" style="font: 400 13px {MONO}; fill: {DIM};">{t(note)}</text>'
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{t(title)}">
  <text x="0" y="40" style="font: 600 14px {MONO}; fill: {EMBER};">{t(num)}</text>
  <text x="40" y="40" style="font: 700 24px {SANS}; fill: #8B949E; letter-spacing: -.3px;">{t(title)}</text>
  <line x1="{line_x:.0f}" y1="33" x2="{W - (len(note) * 13 * MONO_W + 20 if note else 0):.0f}" y2="33" stroke="#8B949E" stroke-opacity=".28" stroke-width="1" stroke-dasharray="3 6"/>
  {note_svg}
</svg>
"""
    return svg


# =====================================================================
# NOW: a terminal that types itself out
# =====================================================================
def now_panel():
    W = 1200
    rows = [
        ("building", "BlastRadius: which files in a pull request deserve review first, and why"),
        ("shipped", "SNIFF: a 3.4 KB on-device model that tells a gas leak from a hot shower"),
        ("studying", "B.S. Computer Engineering at NJIT, graduating May 2027"),
        ("worked at", "iQ4 (backend)  /  Hexaware (data science)  /  NJIT ML research"),
        ("looking for", "2027 new-grad SWE: backend, ML infra, data, systems. NY/NJ"),
    ]
    top = 64
    lh = 34
    H = top + 18 + lh * (len(rows) + 1) + 28
    lines = []
    y = top + 22
    lines.append(f'<g class="ln" style="animation-delay:.2s"><text x="36" y="{y}" class="m"><tspan fill="{GREEN}">ayaan@njit</tspan><tspan fill="{MUTED}">:</tspan><tspan fill="{TEAL}">~</tspan><tspan fill="{MUTED}">$ </tspan><tspan fill="{TEXT}">cat now.txt</tspan></text></g>')
    for i, (k, v) in enumerate(rows):
        y += lh
        d = 0.65 + i * 0.32
        lines.append(f'<g class="ln" style="animation-delay:{d:.2f}s"><text x="36" y="{y}" class="m"><tspan fill="{EMBER}">{t(k.ljust(12))}</tspan><tspan fill="{TEXT}" xml:space="preserve">{t(v)}</tspan></text></g>')
    y += lh
    d = 0.65 + len(rows) * 0.32
    lines.append(f'<g class="ln" style="animation-delay:{d:.2f}s"><text x="36" y="{y}" class="m"><tspan fill="{GREEN}">ayaan@njit</tspan><tspan fill="{MUTED}">:</tspan><tspan fill="{TEAL}">~</tspan><tspan fill="{MUTED}">$ </tspan><tspan class="caret" fill="{TEXT}">&#9608;</tspan></text></g>')

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Now: building BlastRadius, shipped SNIFF, studying Computer Engineering at NJIT until May 2027, looking for 2027 new-grad software engineering roles in NY/NJ.">
<defs>
  <style>
    .m {{ font: 400 16px {MONO}; white-space: pre; }}
    .ln {{ opacity: 0; animation: in .35s ease-out forwards; }}
    @keyframes in {{ from {{ opacity: 0; transform: translateX(-6px); }} to {{ opacity: 1; transform: none; }} }}
    .caret {{ animation: blink 1.05s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
  </style>
  <clipPath id="f"><rect width="{W}" height="{H}" rx="16"/></clipPath>
</defs>
<g clip-path="url(#f)">
  <rect width="{W}" height="{H}" fill="{PANEL}"/>
  <rect width="{W}" height="{top - 20}" fill="#0B1017"/>
  <line x1="0" y1="{top - 20}" x2="{W}" y2="{top - 20}" stroke="{BORDER}"/>
  <circle cx="30" cy="22" r="6" fill="#FF5F57"/>
  <circle cx="52" cy="22" r="6" fill="#FEBC2E"/>
  <circle cx="74" cy="22" r="6" fill="#28C840"/>
  <text x="{W / 2}" y="27" text-anchor="middle" style="font: 500 13px {MONO}; fill: {MUTED};">now.txt  <tspan fill="{DIM}">/  updated Dec 2026</tspan></text>
  {''.join(lines)}
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="16" fill="none" stroke="{BORDER}"/>
</svg>
"""
    write("now.svg", svg)


# =====================================================================
# PROJECT CARDS
# =====================================================================
def chip_row(tags, x, y, size=12):
    out = []
    cw = size * MONO_W
    for tag in tags:
        w = len(tag) * cw + 22
        out.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="28" rx="14" fill="#121923" stroke="{BORDER}"/>'
                   f'<text x="{x + 11:.1f}" y="{y + 18.5}" style="font: 500 {size}px {MONO}; fill: {MUTED};">{t(tag)}</text>')
        x += w + 8
    return "".join(out)


def glyph(kind, accent):
    """64x64 mark drawn at the card's top-left, each one says what the project does."""
    if kind == "rings":
        return f"""
      <circle cx="32" cy="32" r="28" fill="none" stroke="{accent}" stroke-opacity=".25"/>
      <circle cx="32" cy="32" r="18" fill="none" stroke="{accent}" stroke-opacity=".45"/>
      <circle class="pulse" cx="32" cy="32" r="28" fill="none" stroke="{accent}" stroke-width="1.5" vector-effect="non-scaling-stroke"/>
      <circle cx="32" cy="32" r="6" fill="{accent}"/>
      <circle cx="52" cy="18" r="3" fill="{accent}" opacity=".8"/><circle cx="12" cy="44" r="3" fill="{accent}" opacity=".8"/><circle cx="46" cy="50" r="3" fill="{accent}" opacity=".8"/>"""
    if kind == "wave":
        return f"""
      <rect x="2" y="2" width="60" height="60" rx="14" fill="none" stroke="{accent}" stroke-opacity=".3"/>
      <clipPath id="gc"><rect x="2" y="2" width="60" height="60" rx="14"/></clipPath>
      <g clip-path="url(#gc)">
        <path class="scroll" d="M-60 36 q7.5-14 15 0 t15 0 t15 0 t15 0 t15 0 t15 0 t15 0 t15 0 t15 0 t15 0" fill="none" stroke="{accent}" stroke-width="2.2" stroke-linecap="round"/>
      </g>
      <circle cx="50" cy="16" r="4" fill="#FF5F57"/>"""
    if kind == "cursor":
        return f"""
      <path d="M8 52 C 18 20, 30 48, 38 26 S 52 30, 54 12" fill="none" stroke="{accent}" stroke-width="2" stroke-dasharray="3 4" opacity=".7"/>
      <circle cx="8" cy="52" r="3" fill="{accent}" opacity=".6"/>
      <path class="hover" d="M46 6 l0 18 l5 -4 l4 8 l3 -1.5 l-4 -8 l6 0 z" fill="{TEXT}" stroke="{BG}" stroke-width="1"/>"""
    if kind == "book":
        bars = []
        for i, (w, side) in enumerate([(30, "a"), (22, "a"), (40, "a"), (36, "b"), (18, "b"), (26, "b")]):
            yy = 6 + i * 9.5
            col = "#F85149" if side == "a" else GREEN
            bars.append(f'<rect class="tick" style="animation-delay:{i * .35:.2f}s" x="{62 - w if side == "a" else 2}" y="{yy:.1f}" width="{w}" height="6" rx="2" fill="{col}" opacity=".85"/>')
        return "".join(bars) + f'<line x1="2" y1="34" x2="62" y2="34" stroke="{accent}" stroke-width="1" opacity=".5"/>'
    if kind == "doc":
        return f"""
      <rect x="10" y="4" width="44" height="56" rx="6" fill="none" stroke="{accent}" stroke-opacity=".6"/>
      <rect x="18" y="14" width="26" height="3" rx="1.5" fill="{accent}"/>
      <rect x="18" y="24" width="20" height="3" rx="1.5" fill="{MUTED}" opacity=".6"/>
      <rect x="18" y="32" width="24" height="3" rx="1.5" fill="{MUTED}" opacity=".6"/>
      <rect x="18" y="40" width="16" height="3" rx="1.5" fill="{MUTED}" opacity=".6"/>
      <circle cx="48" cy="50" r="10" fill="{PANEL}" stroke="{GREEN}" stroke-width="2"/>
      <path d="M43.5 50 l3 3 l6 -6" fill="none" stroke="{GREEN}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>"""
    if kind == "threads":
        lanes = []
        for i in range(4):
            yy = 10 + i * 14
            lanes.append(f'<line x1="4" y1="{yy}" x2="60" y2="{yy}" stroke="{DIM}" stroke-width="2" stroke-linecap="round"/>'
                         f'<rect class="job" style="animation-delay:{i * .55:.2f}s" x="4" y="{yy - 4}" width="16" height="8" rx="3" fill="{accent}"/>')
        return "".join(lanes)
    return ""


def card(slug, title, lines, tags, metric, kind, accent):
    W, H = 600, 272
    desc = "".join(
        f'<text x="32" y="{140 + i * 26}" style="font: 400 17px {SANS}; fill: #9DA7B3;">{t(l)}</text>' for i, l in enumerate(lines)
    )
    mw = len(metric) * 12 * MONO_W + 24
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{t(title)}: {t(' '.join(lines))}">
<defs>
  <linearGradient id="edge" x1="0" x2="1">
    <stop offset="0" stop-color="{accent}" stop-opacity=".9"/>
    <stop offset="1" stop-color="{accent}" stop-opacity="0"/>
  </linearGradient>
  <radialGradient id="wash" cx="1" cy="0" r="1">
    <stop offset="0" stop-color="{accent}" stop-opacity=".12"/>
    <stop offset=".6" stop-color="{accent}" stop-opacity="0"/>
  </radialGradient>
  <clipPath id="f"><rect width="{W}" height="{H}" rx="16"/></clipPath>
  <style>
    .pulse {{ transform-box: fill-box; transform-origin: center; animation: p 2.4s ease-out infinite; }}
    @keyframes p {{ 0% {{ transform: scale(.2); opacity: 1; }} 100% {{ transform: scale(1.15); opacity: 0; }} }}
    .scroll {{ animation: s 2.2s linear infinite; }}
    @keyframes s {{ to {{ transform: translateX(30px); }} }}
    .hover {{ animation: h 3.2s ease-in-out infinite; }}
    @keyframes h {{ 0%,100% {{ transform: translate(0,0); }} 30% {{ transform: translate(-6px,8px); }} 55% {{ transform: translate(2px,3px); }} 70% {{ transform: translate(-3px,10px); }} }}
    .tick {{ transform-box: fill-box; animation: k 2.1s ease-in-out infinite; }}
    @keyframes k {{ 0%,100% {{ opacity: .85; }} 50% {{ opacity: .35; }} }}
    .job {{ animation: j 2.2s cubic-bezier(.5,0,.3,1) infinite; }}
    @keyframes j {{ 0% {{ transform: translateX(0); opacity: 0; }} 10% {{ opacity: 1; }} 85% {{ opacity: 1; }} 100% {{ transform: translateX(40px); opacity: 0; }} }}
  </style>
</defs>
<g clip-path="url(#f)">
  <rect width="{W}" height="{H}" fill="{PANEL}"/>
  <rect width="{W}" height="{H}" fill="url(#wash)"/>
  <rect width="{W}" height="3" fill="url(#edge)"/>
  <g transform="translate(32 30)">{glyph(kind, accent)}</g>
  <text x="114" y="62" style="font: 700 28px {SANS}; fill: {TEXT}; letter-spacing: -.5px;">{t(title)}</text>
  <text x="114" y="88" style="font: 500 12.5px {MONO}; fill: {accent};">{t(slug)}</text>
  <rect x="{W - 32 - mw:.1f}" y="{H - 52}" width="{mw:.1f}" height="28" rx="14" fill="{accent}" fill-opacity=".1" stroke="{accent}" stroke-opacity=".35"/>
  <text x="{W - 32 - mw / 2:.1f}" y="{H - 33.5}" text-anchor="middle" style="font: 600 12px {MONO}; fill: {accent};">{t(metric)}</text>
  {desc}
  {chip_row(tags, 32, H - 52, 13)}
  <text x="{W - 32}" y="62" text-anchor="end" style="font: 500 20px {SANS}; fill: {DIM};">&#8599;</text>
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="16" fill="none" stroke="{BORDER}"/>
</svg>
"""
    write(f"cards/{slug}.svg", svg)


def cards():
    card("blastradius", "BlastRadius",
         ["Turns a pull request into an explainable review order.",
          "Parses the diff, follows reverse imports, finds exposed",
          "routes and tests, and names uncertainty out loud."],
         ["TypeScript", "Next.js", "static analysis"], "held-out eval", "rings", EMBER)
    card("SNIFF", "SNIFF",
         ["A gas leak detector that knows a propane leak from",
          "a hot shower. Reads gas, temperature and humidity,",
          "then decides on an ESP32 in under a second."],
         ["ESP32", "TFLite Micro", "Python"], "234 params / 3.4 KB", "wave", TEAL)
    card("lie-detector", "Deception as Delay",
         ["A conflict detector built on hesitation. Learns a",
          "per-user baseline from timing and cursor motion.",
          "No text, no camera, no biometrics."],
         ["TypeScript", "Next.js", "ML"], "behavioral signals only", "cursor", VIOLET)
    card("distributed-lob-simulator", "Order Book Simulator",
         ["A C++17 limit order book and matching engine,",
          "built around an event-driven design with Kafka",
          "streaming and Redis snapshots on the roadmap."],
         ["C++17", "CMake", "Kafka", "Redis"], "low-latency systems", "book", EMBER)
    card("matchwright", "Matchwright",
         ["Resume tailoring that refuses to invent experience.",
          "Match scoring, bullet rewrites, LaTeX-aware output",
          "and cover letters, with keys kept server side."],
         ["React", "Vite", "OpenAI API"], "no made-up claims", "doc", TEAL)
    card("concurrent-job-scheduler", "Job Scheduler",
         ["A multithreaded C++17 scheduler: worker pool,",
          "priority queue, condition variables and a clean",
          "graceful shutdown path."],
         ["C++17", "threads", "CMake"], "concurrency", "threads", VIOLET)


# =====================================================================
# STACK
# =====================================================================
def stack():
    W = 1200
    groups = [
        ("languages", [("C++", "#00599C"), ("Python", "#3776AB"), ("TypeScript", "#3178C6"), ("JavaScript", "#F7DF1E"), ("SQL", "#E38C00"), ("C", "#A8B9CC")]),
        ("backend", [("FastAPI", "#009688"), ("Node.js", "#5FA04E"), ("Express", "#8B949E"), ("REST", "#8B949E"), ("Kafka", "#D0D0D0")]),
        ("frontend", [("React", "#61DAFB"), ("Next.js", "#E6EDF3"), ("Tailwind", "#38BDF8"), ("Vite", "#BD34FE")]),
        ("data + ml", [("PostgreSQL", "#4169E1"), ("Redis", "#FF4438"), ("Pandas", "#E70488"), ("NumPy", "#4DABCF"), ("scikit-learn", "#F7931E"), ("TFLite Micro", "#FF6F00")]),
        ("infra", [("Docker", "#2496ED"), ("AWS", "#FF9900"), ("GitHub Actions", "#2088FF"), ("Linux", "#FCC624"), ("CMake", "#064F8C"), ("ESP32", "#E7352C")]),
    ]
    rh = 54
    H = 40 + rh * len(groups) + 24
    rows = []
    for i, (label, items) in enumerate(groups):
        y = 40 + i * rh
        rows.append(f'<text x="36" y="{y + 22}" style="font: 600 13px {MONO}; fill: {MUTED};"><tspan fill="{EMBER}">/</tspan> {t(label)}</text>')
        x = 190
        for name, col in items:
            w = len(name) * 14 * MONO_W + 44
            d = 0.05 * (i * 6 + items.index((name, col)))
            rows.append('<g>'
                        f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="34" rx="9" fill="#121923" stroke="{BORDER}"/>'
                        f'<circle cx="{x + 18:.1f}" cy="{y + 17}" r="5" fill="{col}"/>'
                        f'<text x="{x + 31:.1f}" y="{y + 22}" style="font: 500 14px {MONO}; fill: {TEXT};">{t(name)}</text></g>')
            x += w + 10
        if i < len(groups) - 1:
            rows.append(f'<line x1="36" y1="{y + rh - 10}" x2="{W - 36}" y2="{y + rh - 10}" stroke="{BORDER}" stroke-dasharray="2 6"/>')
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Stack: C++, Python, TypeScript, JavaScript, SQL, C, FastAPI, Node.js, Express, Kafka, React, Next.js, Tailwind, Vite, PostgreSQL, Redis, Pandas, NumPy, scikit-learn, TFLite Micro, Docker, AWS, GitHub Actions, Linux, CMake, ESP32.">
<defs>
  <style>
    .pop {{ opacity: 0; animation: pop .4s ease-out forwards; }}
    @keyframes pop {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
  </style>
  <clipPath id="f"><rect width="{W}" height="{H}" rx="16"/></clipPath>
</defs>
<g clip-path="url(#f)">
  <rect width="{W}" height="{H}" fill="{PANEL}"/>
  {''.join(rows)}
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="16" fill="none" stroke="{BORDER}"/>
</svg>
"""
    write("stack.svg", svg)


# =====================================================================
# LINK PILLS + FOOTER
# =====================================================================
def pill(name, label, accent, icon):
    W = int(len(label) * 14 * MONO_W + 78)
    H = 44
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{t(label)}">
  <rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="22" fill="{PANEL}" stroke="{BORDER}"/>
  <g transform="translate(18 12)" fill="none" stroke="{accent}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{icon}</g>
  <text x="46" y="27.5" style="font: 500 14px {MONO}; fill: {TEXT};">{t(label)}</text>
  <text x="{W - 20}" y="27.5" text-anchor="end" style="font: 500 14px {SANS}; fill: {DIM};">&#8599;</text>
</svg>
"""
    write(f"links/{name}.svg", svg)


def links():
    pill("linkedin", "linkedin", "#4FA3E0",
         '<rect x="1" y="1" width="18" height="18" rx="4"/><path d="M6 9v6M6 6v.01M10 15v-6M10 11.5c0-1.5 1-2.5 2.5-2.5S15 10 15 11.5V15"/>')
    pill("email", "email", EMBER,
         '<rect x="1" y="3" width="18" height="14" rx="3"/><path d="M2 5l8 6 8-6"/>')
    pill("demo", "blastradius demo", TEAL,
         '<circle cx="10" cy="10" r="8.5"/><circle cx="10" cy="10" r="4"/><circle cx="10" cy="10" r=".8" fill="currentColor"/>')


def footer():
    W, H = 1200, 90
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Thanks for reading.">
<defs>
  <linearGradient id="l" x1="0" x2="1">
    <stop offset="0" stop-color="{EMBER}" stop-opacity="0"/>
    <stop offset=".5" stop-color="{EMBER}" stop-opacity=".7"/>
    <stop offset="1" stop-color="{EMBER}" stop-opacity="0"/>
  </linearGradient>
  <style>
    .sweep {{ animation: sw 4s ease-in-out infinite; }}
    @keyframes sw {{ 0% {{ transform: translateX(-700px); }} 100% {{ transform: translateX(700px); }} }}
  </style>
</defs>
  <line x1="0" y1="30" x2="{W}" y2="30" stroke="#8B949E" stroke-opacity=".2"/>
  <rect class="sweep" x="350" y="29" width="500" height="2" fill="url(#l)"/>
  <text x="{W / 2}" y="68" text-anchor="middle" style="font: 400 13px {MONO}; fill: #8B949E;">thanks for scrolling <tspan fill="{EMBER}">/</tspan> Newark, NJ <tspan fill="{EMBER}">/</tspan> signal over noise</text>
</svg>
"""
    write("footer.svg", svg)


if __name__ == "__main__":
    header()
    now_panel()
    cards()
    stack()
    links()
    footer()
    for num, title, note, slug in [
        ("01", "now", "", "now"),
        ("02", "featured work", "click a card to open the repo", "work"),
        ("03", "stack", "", "stack"),
        ("04", "commit history, eaten", "", "activity"),
    ]:
        write(f"section-{slug}.svg", section(num, title, note))
    print("assets written to", OUT)
