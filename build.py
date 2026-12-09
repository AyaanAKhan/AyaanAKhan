"""Generates every SVG asset for the AyaanAKhan profile README.

Run: python3 build.py   (writes into ./assets)

Design rules:
- one accent color (warm orange), everything else is neutral gray
- nothing smaller than ~20px in a 1200px-wide SVG (GitHub shrinks them to ~830px)
- the cat is the mascot
"""
import os
from xml.sax.saxutils import escape

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(os.path.join(OUT, "cards"), exist_ok=True)
os.makedirs(os.path.join(OUT, "links"), exist_ok=True)

# ---------- palette ----------
BG = "#0D1117"        # same as GitHub dark, so panels blend in
PANEL = "#121820"
PANEL2 = "#171E28"
BORDER = "#252E3A"
TEXT = "#ECF0F4"
MUTED = "#A3ADBA"
DIM = "#5C6776"
ACCENT = "#FFA657"    # the only color
ACCENT_D = "#D97B33"  # darker shade of the same orange, for stripes and depth
CREAM = "#FFE3C4"
LASER = "#FF5A5A"

MONO = "'JetBrains Mono','SFMono-Regular','Cascadia Code',Consolas,'Liberation Mono',Menlo,monospace"
SANS = "'Inter','Segoe UI',-apple-system,BlinkMacSystemFont,'Helvetica Neue',Helvetica,Arial,sans-serif"


def t(s):
    return escape(s)


def write(name, svg):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(svg.strip() + "\n")


# ---------- pixel art ----------
CAT_COLORS = {"X": ACCENT, "D": ACCENT_D, "W": CREAM, "e": "#1A1F26", "p": "#FF8FA3", "c": "#7A4518"}


def pixels(rows, px, x0=0, y0=0, colors=CAT_COLORS):
    """Turn an ASCII grid into merged horizontal rect runs."""
    out = []
    for r, row in enumerate(rows):
        c = 0
        while c < len(row):
            ch = row[c]
            if ch == ".":
                c += 1
                continue
            start = c
            while c < len(row) and row[c] == ch:
                c += 1
            out.append(f'<rect x="{x0 + start * px}" y="{y0 + r * px}" width="{(c - start) * px}" height="{px}" fill="{colors[ch]}"/>')
    return "".join(out)


# a tabby sitting and facing you
SIT_BODY = [
    "X........X",
    "XX......XX",
    "XXXDDDDXXX",
    "XXXXXXXXXX",
    "XXXXXXXXXX",
    "XXXXWWXXXX",
    ".XXWppWXX.",
    "..XXXXXX..",
    ".XXXXXXXX.",
    "XXXDXXDXXX",
    "XXXXWWXXXX",
    "XXXDWWDXXX",
    "XXXXWWXXXX",
    "XWWXXXXWWX",
]
SIT_EYES_OPEN = ["..........", "..........", "..........", "..e....e..", "..e....e.."]

# a tabby walking to the right, two leg frames
WALK_BODY = [
    "................X..X..",
    "................XXXX..",
    "XX.............XXXeXX.",
    ".X.............XXXXXXp",
    ".XXXXXXXXXXXXXXXXXXXX.",
    "..XXXXDXXXDXXXDXXXXX..",
    "...XXXXXXXXXXXXXXXXX..",
    "...XXXXXXXXXXXXXXXX...",
]
WALK_A = ["...X..X.......X..X....", "...X..X.......X..X...."]
WALK_B = ["....XX.........XX.....", "....XX.........XX....."]

# a loaf, asleep
LOAF = [
    ".X.X.........",
    ".XXX..XXXXX..",
    "XcXXXXXXXXXX.",
    "XXXXXXDXXDXXX",
    "XXXXXXXXXXXXX",
    ".XXXXXXXXXXXX",
]


# =====================================================================
# HEADER: name on the left, a cat sitting on a monitor on the right
# =====================================================================
def header():
    W, H = 1200, 440
    # monitor
    mx, my, mw, mh = 740, 150, 390, 230
    sx, sy, sw, sh = mx + 16, my + 16, mw - 32, mh - 32
    # cat on top of the monitor
    px = 10
    cat_w = 10 * px
    cx = mx + mw - cat_w - 50
    cy = my - 14 * px + 2

    # code lines on the screen, drawn twice so the scroll can loop
    lines = [
        (0, 90, ACCENT), (100, 140, DIM),
        (24, 60, MUTED), (94, 110, DIM),
        (24, 150, DIM),
        (48, 80, ACCENT), (138, 70, MUTED),
        (48, 120, DIM),
        (24, 40, MUTED),
        (0, 30, MUTED),
        (0, 110, ACCENT), (120, 90, DIM),
        (24, 170, DIM),
        (24, 70, MUTED), (104, 60, ACCENT),
        (48, 140, DIM),
        (0, 30, MUTED),
    ]
    # which entries in `lines` share a row
    layout = [[0, 1], [2, 3], [4], [5, 6], [7], [8], [9], [10, 11], [12], [13, 14], [15], [16]]
    lh = 24
    code = []
    for r, idxs in enumerate(layout):
        for i in idxs:
            x, w, col = lines[i]
            code.append(f'<rect x="{x}" y="{r * lh}" width="{w}" height="10" rx="5" fill="{col}" opacity="{0.95 if col == ACCENT else 0.75}"/>')
    block_h = len(layout) * lh
    code_svg = "".join(code)

    # tail hangs over the front of the screen
    tail_rows = ["XX", ".D", ".X", ".D", ".X", ".D", "XX"]
    tail_px = px
    tail_x = cx + 8 * px
    tail_y = cy + 12 * px
    tail = pixels(tail_rows, tail_px, tail_x, tail_y)

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Ayaan Khan. I build systems that show their work. A pixel cat sits on a monitor that scrolls code.">
<defs>
  <radialGradient id="glow" cx="{mx + mw / 2}" cy="{my + mh / 2}" r="360" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="{ACCENT}" stop-opacity=".13"/>
    <stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/>
  </radialGradient>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="20"/></clipPath>
  <clipPath id="screen"><rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="8"/></clipPath>
  <style>
    .scroll {{ animation: scroll 9s linear infinite; }}
    @keyframes scroll {{ from {{ transform: translateY(0); }} to {{ transform: translateY(-{block_h}px); }} }}
    .tail {{ transform-origin: {tail_x + px}px {tail_y}px; animation: swish 2.6s ease-in-out infinite; }}
    @keyframes swish {{ 0%,100% {{ transform: rotate(9deg); }} 50% {{ transform: rotate(-13deg); }} }}
    .eyes {{ transform-box: fill-box; transform-origin: center; animation: blink 4.5s infinite; }}
    @keyframes blink {{ 0%,92%,100% {{ transform: scaleY(1); }} 95% {{ transform: scaleY(.1); }} }}
    .ear {{ transform-origin: {cx + px}px {cy + 2 * px}px; animation: twitch 7s infinite; }}
    @keyframes twitch {{ 0%,80%,86%,100% {{ transform: rotate(0); }} 83% {{ transform: rotate(-14deg); }} }}
    .caret {{ animation: blink2 1.1s steps(1) infinite; }}
    @keyframes blink2 {{ 50% {{ opacity: 0; }} }}
    .rise {{ opacity: 0; animation: rise .9s cubic-bezier(.2,.7,.2,1) forwards; }}
    @keyframes rise {{ from {{ opacity: 0; transform: translateY(12px); }} to {{ opacity: 1; transform: none; }} }}
    .pulse {{ transform-box: fill-box; transform-origin: center; animation: pulse 2.2s ease-out infinite; }}
    @keyframes pulse {{ 0% {{ transform: scale(1); opacity: .6; }} 100% {{ transform: scale(2.8); opacity: 0; }} }}
  </style>
</defs>

<g clip-path="url(#frame)">
  <rect width="{W}" height="{H}" fill="{PANEL}"/>
  <rect width="{W}" height="{H}" fill="url(#glow)"/>

  <!-- monitor -->
  <rect x="{mx + mw / 2 - 22}" y="{my + mh}" width="44" height="30" fill="#2A3340"/>
  <rect x="{mx + mw / 2 - 90}" y="{my + mh + 28}" width="180" height="12" rx="6" fill="#2A3340"/>
  <rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="16" fill="#1E2630" stroke="#323C4A" stroke-width="2"/>
  <rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="8" fill="#0A0E13"/>
  <g clip-path="url(#screen)">
    <g transform="translate({sx + 26} {sy + 22})">
      <g class="scroll">{code_svg}<g transform="translate(0 {block_h})">{code_svg}</g></g>
    </g>
  </g>

  <!-- the cat -->
  <g class="tail">{tail}</g>
  <g>
    <g class="ear">{pixels(["X.", "XX"], px, cx, cy)}</g>
    {pixels([r if i > 1 else "." + r[1:] for i, r in enumerate(SIT_BODY)], px, cx, cy)}
    <g class="eyes">{pixels([r.replace("e", "e") for r in SIT_EYES_OPEN], px, cx, cy)}</g>
  </g>

  <!-- identity -->
  <g class="rise">
    <text x="72" y="112" style="font: 500 22px {MONO}; fill: {MUTED};"><tspan fill="{ACCENT}">~</tspan> $ whoami<tspan class="caret" fill="{TEXT}"> &#9608;</tspan></text>
  </g>
  <g class="rise" style="animation-delay:.12s">
    <text x="66" y="204" style="font: 800 92px {SANS}; letter-spacing: -3px; fill: {TEXT};">Ayaan Khan</text>
  </g>
  <g class="rise" style="animation-delay:.24s">
    <text x="72" y="258" style="font: 600 32px {SANS}; fill: {TEXT};">I build systems that <tspan fill="{ACCENT}">show their work.</tspan></text>
    <text x="72" y="300" style="font: 400 24px {SANS}; fill: {MUTED};">Backend, ML infra and C++ systems. Cat-approved.</text>
  </g>
  <g class="rise" style="animation-delay:.36s">
    <rect x="72" y="340" width="380" height="52" rx="26" fill="{PANEL2}" stroke="{BORDER}"/>
    <circle class="pulse" cx="102" cy="366" r="7" fill="{ACCENT}"/>
    <circle cx="102" cy="366" r="7" fill="{ACCENT}"/>
    <text x="122" y="373" style="font: 500 20px {SANS}; fill: {TEXT};">Open to 2027 new-grad SWE</text>
  </g>
</g>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="20" fill="none" stroke="{BORDER}" stroke-width="2"/>
</svg>
"""
    write("header.svg", svg)


# =====================================================================
# NOW: a terminal, with a cat asleep on the title bar
# =====================================================================
def now_panel():
    W = 1200
    blocks = [
        ("cat now.txt", [
            ("building", "BlastRadius, a smarter pull request review order"),
            ("shipped", "SNIFF, a 3.4 KB gas leak model on an ESP32"),
            ("studying", "Computer Engineering at NJIT, done May 2027"),
            ("open to", "2027 new-grad SWE roles in NY and NJ"),
        ]),
        ("cat cat.txt", [
            ("role", "head of QA"),
            ("method", "walks across the keyboard, finds edge cases"),
        ]),
    ]
    bar = 64
    lh = 42
    n = sum(1 + len(r) for _, r in blocks) + 1
    H = bar + 36 + lh * n + 10
    lines = []
    y = bar + 30
    d = 0.2
    for cmd, rows in blocks:
        y += lh
        lines.append(f'<g class="ln" style="animation-delay:{d:.2f}s"><text x="44" y="{y}" class="m"><tspan fill="{ACCENT}">~</tspan><tspan fill="{DIM}"> $ </tspan><tspan fill="{TEXT}">{t(cmd)}</tspan></text></g>')
        d += 0.35
        for k, v in rows:
            y += lh
            lines.append(f'<g class="ln" style="animation-delay:{d:.2f}s"><text x="44" y="{y}" class="m"><tspan fill="{MUTED}">{t(k.ljust(10))}</tspan><tspan fill="{TEXT}">{t(v)}</tspan></text></g>')
            d += 0.25
        d += 0.15
    y += lh
    lines.append(f'<g class="ln" style="animation-delay:{d:.2f}s"><text x="44" y="{y}" class="m"><tspan fill="{ACCENT}">~</tspan><tspan fill="{DIM}"> $ </tspan><tspan class="caret" fill="{TEXT}">&#9608;</tspan></text></g>')

    lpx = 6
    loaf_w = 13 * lpx
    lx = W - loaf_w - 60
    ly = 0 - 6 * lpx + bar - 2  # sits on the bottom edge of the title bar
    ly = bar - 6 * lpx
    zs = "".join(
        f'<text class="z" style="animation-delay:{i * 1.1:.1f}s" x="{lx - 18}" y="{bar - 8}">z</text>' for i in range(3)
    )

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Now: building BlastRadius, shipped SNIFF, studying Computer Engineering at NJIT until May 2027, open to 2027 new-grad SWE roles in NY and NJ. The cat is head of QA.">
<defs>
  <style>
    .m {{ font: 400 24px {MONO}; white-space: pre; }}
    .ln {{ opacity: 0; animation: in .4s ease-out forwards; }}
    @keyframes in {{ from {{ opacity: 0; transform: translateX(-8px); }} to {{ opacity: 1; transform: none; }} }}
    .caret {{ animation: blink 1.1s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    .z {{ font: 700 22px {SANS}; fill: {MUTED}; opacity: 0; animation: z 3.3s ease-out infinite; }}
    @keyframes z {{ 0% {{ opacity: 0; transform: translate(0,0); }} 20% {{ opacity: .9; }} 100% {{ opacity: 0; transform: translate(-22px,-26px); }} }}
    .breathe {{ transform-box: fill-box; transform-origin: bottom; animation: br 3.3s ease-in-out infinite; }}
    @keyframes br {{ 0%,100% {{ transform: scaleY(1); }} 50% {{ transform: scaleY(1.06); }} }}
  </style>
  <clipPath id="f"><rect width="{W}" height="{H}" rx="18"/></clipPath>
</defs>
<g clip-path="url(#f)">
  <rect width="{W}" height="{H}" fill="{PANEL}"/>
  <rect width="{W}" height="{bar}" fill="{PANEL2}"/>
  <line x1="0" y1="{bar}" x2="{W}" y2="{bar}" stroke="{BORDER}" stroke-width="2"/>
  <circle cx="36" cy="{bar / 2}" r="8" fill="#3A4452"/>
  <circle cx="62" cy="{bar / 2}" r="8" fill="#3A4452"/>
  <circle cx="88" cy="{bar / 2}" r="8" fill="#3A4452"/>
  <text x="{W / 2}" y="{bar / 2 + 7}" text-anchor="middle" style="font: 500 20px {MONO}; fill: {MUTED};">ayaan@njit</text>
  {''.join(lines)}
</g>
<g class="breathe">{pixels(LOAF, lpx, lx, ly)}</g>
{zs}
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="none" stroke="{BORDER}" stroke-width="2"/>
</svg>
"""
    write("now.svg", svg)


# =====================================================================
# PROJECT CARDS (two per row, so everything is drawn big)
# =====================================================================
def glyph(kind):
    a = ACCENT
    if kind == "rings":
        return f"""
      <circle cx="36" cy="36" r="32" fill="none" stroke="{a}" stroke-opacity=".25" stroke-width="2"/>
      <circle cx="36" cy="36" r="20" fill="none" stroke="{a}" stroke-opacity=".45" stroke-width="2"/>
      <circle class="pulse" cx="36" cy="36" r="32" fill="none" stroke="{a}" stroke-width="2" vector-effect="non-scaling-stroke"/>
      <circle cx="36" cy="36" r="8" fill="{a}"/>"""
    if kind == "wave":
        return f"""
      <clipPath id="gc"><rect x="2" y="2" width="68" height="68" rx="16"/></clipPath>
      <rect x="2" y="2" width="68" height="68" rx="16" fill="none" stroke="{a}" stroke-opacity=".35" stroke-width="2"/>
      <g clip-path="url(#gc)">
        <path class="scroll" d="M-68 40 q8.5-16 17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0 t17 0" fill="none" stroke="{a}" stroke-width="3" stroke-linecap="round"/>
      </g>"""
    if kind == "cursor":
        return f"""
      <path d="M8 62 C 20 22, 34 56, 44 30 S 60 34, 62 14" fill="none" stroke="{a}" stroke-width="2.5" stroke-dasharray="4 5" opacity=".7"/>
      <path class="hover" d="M50 4 l0 22 l6 -5 l5 10 l4 -2 l-5 -10 l7 0 z" fill="{TEXT}" stroke="{PANEL}" stroke-width="1.5"/>"""
    if kind == "book":
        bars = []
        for i, w in enumerate([34, 24, 44, 40, 20, 30]):
            yy = 6 + i * 11
            right = i < 3
            bars.append(f'<rect class="tick" style="animation-delay:{i * .35:.2f}s" x="{70 - w if right else 2}" y="{yy}" width="{w}" height="7" rx="3" fill="{a if right else MUTED}"/>')
        return "".join(bars)
    if kind == "doc":
        return f"""
      <rect x="10" y="4" width="50" height="64" rx="8" fill="none" stroke="{MUTED}" stroke-width="2"/>
      <rect x="20" y="16" width="30" height="5" rx="2.5" fill="{MUTED}"/>
      <rect x="20" y="28" width="22" height="5" rx="2.5" fill="{DIM}"/>
      <rect x="20" y="40" width="26" height="5" rx="2.5" fill="{DIM}"/>
      <circle cx="54" cy="56" r="13" fill="{PANEL}" stroke="{a}" stroke-width="3"/>
      <path class="check" d="M48 56 l4.5 4.5 l8 -8" fill="none" stroke="{a}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>"""
    if kind == "threads":
        lanes = []
        for i in range(4):
            yy = 10 + i * 17
            lanes.append(f'<line x1="4" y1="{yy}" x2="68" y2="{yy}" stroke="{DIM}" stroke-width="3" stroke-linecap="round"/>'
                         f'<rect class="job" style="animation-delay:{i * .55:.2f}s" x="4" y="{yy - 5}" width="18" height="10" rx="4" fill="{a}"/>')
        return "".join(lanes)
    return ""


def card(slug, title, lines, tech, kind):
    W, H = 600, 300
    desc = "".join(
        f'<text x="40" y="{168 + i * 34}" style="font: 400 24px {SANS}; fill: {MUTED};">{t(l)}</text>' for i, l in enumerate(lines)
    )
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{t(title)}: {t(' '.join(lines))}">
<defs>
  <clipPath id="f"><rect width="{W}" height="{H}" rx="20"/></clipPath>
  <style>
    .pulse {{ transform-box: fill-box; transform-origin: center; animation: p 2.4s ease-out infinite; }}
    @keyframes p {{ 0% {{ transform: scale(.25); opacity: 1; }} 100% {{ transform: scale(1.15); opacity: 0; }} }}
    .scroll {{ animation: s 2.2s linear infinite; }}
    @keyframes s {{ to {{ transform: translateX(34px); }} }}
    .hover {{ animation: h 3.2s ease-in-out infinite; }}
    @keyframes h {{ 0%,100% {{ transform: translate(0,0); }} 30% {{ transform: translate(-8px,10px); }} 55% {{ transform: translate(2px,4px); }} 70% {{ transform: translate(-4px,12px); }} }}
    .tick {{ animation: k 2.1s ease-in-out infinite; }}
    @keyframes k {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: .3; }} }}
    .job {{ animation: j 2.2s cubic-bezier(.5,0,.3,1) infinite; }}
    @keyframes j {{ 0% {{ transform: translateX(0); opacity: 0; }} 10% {{ opacity: 1; }} 85% {{ opacity: 1; }} 100% {{ transform: translateX(46px); opacity: 0; }} }}
    .check {{ stroke-dasharray: 20; animation: c 2.6s ease-out infinite; }}
    @keyframes c {{ 0% {{ stroke-dashoffset: 20; }} 30%,100% {{ stroke-dashoffset: 0; }} }}
  </style>
</defs>
<g clip-path="url(#f)">
  <rect width="{W}" height="{H}" fill="{PANEL}"/>
  <g transform="translate(40 36)">{glyph(kind)}</g>
  <text x="136" y="86" style="font: 700 38px {SANS}; fill: {TEXT}; letter-spacing: -.8px;">{t(title)}</text>
  {desc}
  <line x1="40" y1="{H - 66}" x2="{W - 40}" y2="{H - 66}" stroke="{BORDER}" stroke-width="2"/>
  <text x="40" y="{H - 28}" style="font: 500 20px {MONO}; fill: {ACCENT};">{t(tech)}</text>
  <text x="{W - 40}" y="{H - 27}" text-anchor="end" style="font: 600 22px {SANS}; fill: {DIM};">view &#8594;</text>
</g>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="20" fill="none" stroke="{BORDER}" stroke-width="2"/>
</svg>
"""
    write(f"cards/{slug}.svg", svg)


def cards():
    card("blastradius", "BlastRadius",
         ["Ranks which files in a pull request", "deserve review first, and says why."],
         "TypeScript / Next.js", "rings")
    card("SNIFF", "SNIFF",
         ["A gas detector that can tell a leak", "from a hot shower. 3.4 KB model."],
         "ESP32 / TFLite Micro", "wave")
    card("lie-detector", "Deception as Delay",
         ["Spots hesitation in how you click.", "No text, no camera, just timing."],
         "TypeScript / Next.js / ML", "cursor")
    card("distributed-lob-simulator", "Order Book Sim",
         ["A C++17 limit order book and", "matching engine, built for speed."],
         "C++17 / CMake", "book")
    card("matchwright", "Matchwright",
         ["Tailors a resume to a job post", "without inventing experience."],
         "React / Vite / OpenAI API", "doc")
    card("concurrent-job-scheduler", "Job Scheduler",
         ["Worker pool, priority queue and a", "clean shutdown, in modern C++."],
         "C++17 / threads", "threads")


# =====================================================================
# STACK: one color, big chips, a highlight that walks across them
# =====================================================================
def stack():
    W = 1200
    groups = [
        ("languages", ["C++", "Python", "TypeScript", "SQL", "C"]),
        ("backend", ["FastAPI", "Node.js", "PostgreSQL", "Redis"]),
        ("frontend", ["React", "Next.js", "Tailwind"]),
        ("data + ml", ["Pandas", "NumPy", "scikit-learn", "TFLite Micro"]),
        ("infra", ["Docker", "AWS", "GitHub Actions", "Linux"]),
    ]
    rh = 76
    top = 34
    H = top + rh * len(groups) + 14
    total = sum(len(g) for _, g in groups)
    step = 0.32
    cycle = total * step
    rows = []
    k = 0
    for i, (label, items) in enumerate(groups):
        y = top + i * rh
        rows.append(f'<text x="44" y="{y + 36}" style="font: 500 22px {MONO}; fill: {MUTED};">{t(label)}</text>')
        x = 250
        for name in items:
            w = len(name) * 22 * 0.6 + 44
            rows.append(
                f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="52" rx="14" fill="{PANEL2}" stroke="{BORDER}" stroke-width="2"/>'
                f'<rect class="hl" style="animation-delay:{k * step:.2f}s" x="{x:.1f}" y="{y}" width="{w:.1f}" height="52" rx="14" fill="none" stroke="{ACCENT}" stroke-width="2"/>'
                f'<text x="{x + 22:.1f}" y="{y + 34}" style="font: 500 22px {MONO}; fill: {TEXT};">{t(name)}</text>'
            )
            x += w + 14
            k += 1
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Stack: C++, Python, TypeScript, SQL, C, FastAPI, Node.js, PostgreSQL, Redis, React, Next.js, Tailwind, Pandas, NumPy, scikit-learn, TFLite Micro, Docker, AWS, GitHub Actions, Linux.">
<defs>
  <style>
    .hl {{ opacity: 0; animation: hl {cycle:.2f}s ease-in-out infinite; }}
    @keyframes hl {{ 0% {{ opacity: 0; }} {100 * step / cycle * 0.5:.2f}% {{ opacity: 1; }} {100 * step / cycle * 2.5:.2f}% {{ opacity: 0; }} 100% {{ opacity: 0; }} }}
  </style>
  <clipPath id="f"><rect width="{W}" height="{H}" rx="20"/></clipPath>
</defs>
<g clip-path="url(#f)">
  <rect width="{W}" height="{H}" fill="{PANEL}"/>
  {''.join(rows)}
</g>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="20" fill="none" stroke="{BORDER}" stroke-width="2"/>
</svg>
"""
    write("stack.svg", svg)


# =====================================================================
# LINK BUTTONS
# =====================================================================
def pill(name, label, icon):
    W = int(len(label) * 22 * 0.56 + 104)
    H = 60
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{t(label)}">
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="30" fill="{PANEL}" stroke="{BORDER}" stroke-width="2"/>
  <g transform="translate(24 18)" fill="none" stroke="{ACCENT}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{icon}</g>
  <text x="58" y="38" style="font: 600 22px {SANS}; fill: {TEXT};">{t(label)}</text>
  <text x="{W - 26}" y="38" text-anchor="end" style="font: 600 22px {SANS}; fill: {DIM};">&#8599;</text>
</svg>
"""
    write(f"links/{name}.svg", svg)


def links():
    pill("linkedin", "LinkedIn",
         '<rect x="1" y="1" width="22" height="22" rx="5"/><path d="M7 11v7M7 7v.01M11.5 18v-7M11.5 14c0-2 1.2-3 2.8-3S17 12 17 14v4"/>')
    pill("email", "Email",
         '<rect x="1" y="4" width="22" height="16" rx="4"/><path d="M2 6l10 7 10-7"/>')
    pill("demo", "BlastRadius demo",
         '<circle cx="12" cy="12" r="10.5"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1" fill="currentColor"/>')


# =====================================================================
# FOOTER: the cat chases a laser dot across the page
# =====================================================================
def footer():
    W, H = 1200, 200
    ground = 150
    px = 7
    cat_w = 22 * px
    cat_h = 10 * px
    dur = 11
    travel = W + 2 * cat_w + 200
    start = -cat_w - 140

    paws = []
    for i, x in enumerate(range(40, W - 20, 70)):
        delay = (x - start) / travel * dur - 0.1
        yy = ground + 14 + (6 if i % 2 else 0)
        paws.append(
            f'<g class="paw" style="animation-delay:{delay:.2f}s" transform="translate({x} {yy})" fill="{MUTED}">'
            f'<ellipse cx="0" cy="4" rx="5" ry="4"/><circle cx="-5" cy="-3" r="2"/><circle cx="0" cy="-5" r="2"/><circle cx="5" cy="-3" r="2"/></g>'
        )

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="A pixel cat chases a laser dot across the page. Thanks for stopping by.">
<defs>
  <style>
    .run {{ animation: run {dur}s linear infinite; }}
    @keyframes run {{ from {{ transform: translateX({start}px); }} to {{ transform: translateX({start + travel}px); }} }}
    .fa {{ animation: fa .36s steps(1) infinite; }}
    .fb {{ animation: fb .36s steps(1) infinite; }}
    @keyframes fa {{ 0% {{ opacity: 1; }} 50% {{ opacity: 0; }} }}
    @keyframes fb {{ 0% {{ opacity: 0; }} 50% {{ opacity: 1; }} }}
    .bob {{ animation: bob .36s ease-in-out infinite; }}
    @keyframes bob {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-3px); }} }}
    .laser {{ animation: zig 1.3s ease-in-out infinite; }}
    @keyframes zig {{ 0%,100% {{ transform: translate(0,0); }} 25% {{ transform: translate(30px,-26px); }} 50% {{ transform: translate(-10px,-8px); }} 75% {{ transform: translate(24px,6px); }} }}
    .paw {{ opacity: 0; animation: paw {dur}s linear infinite; }}
    @keyframes paw {{ 0% {{ opacity: .55; }} 30% {{ opacity: 0; }} 100% {{ opacity: 0; }} }}
  </style>
</defs>
  <text x="{W / 2}" y="54" text-anchor="middle" style="font: 500 24px {SANS}; fill: #8B949E;">thanks for stopping by</text>
  <line x1="0" y1="{ground + 1}" x2="{W}" y2="{ground + 1}" stroke="#8B949E" stroke-opacity=".25" stroke-width="2"/>
  {''.join(paws)}
  <g class="run">
    <g transform="translate({cat_w + 130} {ground - 40})">
      <g class="laser"><circle r="11" fill="{LASER}" opacity=".25"/><circle r="5" fill="{LASER}"/></g>
    </g>
    <g transform="translate(0 {ground - cat_h})">
      <g class="bob">
        {pixels(WALK_BODY, px)}
        <g class="fa">{pixels(WALK_A, px, 0, 8 * px)}</g>
        <g class="fb">{pixels(WALK_B, px, 0, 8 * px)}</g>
      </g>
    </g>
  </g>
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
    print("assets written to", OUT)
