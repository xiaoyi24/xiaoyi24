"""Generate adaptive dark/light animated SVG assets for the xiaoyi24 GitHub profile."""
from __future__ import annotations

from html import escape
from pathlib import Path

from microduck_walk import robot

OUT_DIR = Path(__file__).resolve().parents[1] / "assets"

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "bg2": "#131b29",
        "surface": "#161b22",
        "surface2": "#1c2432",
        "border": "#263042",
        "text": "#f0f6fc",
        "text2": "#94a3b8",
        "muted": "#64748b",
        "cyan": "#38bdf8",
        "cyan_soft": "#0c2d48",
        "indigo": "#818cf8",
        "indigo_soft": "#1e1b4b",
        "emerald": "#34d399",
        "emerald_soft": "#063b2b",
        "amber": "#fbbf24",
        "amber_soft": "#3b2506",
        "coral": "#f87171",
        "coral_soft": "#45121b",
        "grid_dot": "#263244",
        "track": "#212938",
        "tile_off": "#1e293b",
        "tile_mid": "#0284c7",
        "tile_hi": "#38bdf8",
        "tile_hot": "#34d399",
    },
    "light": {
        "bg": "#ffffff",
        "bg2": "#f8fafc",
        "surface": "#f8fafc",
        "surface2": "#eef2f6",
        "border": "#cbd5e1",
        "text": "#0f172a",
        "text2": "#475569",
        "muted": "#64748b",
        "cyan": "#0284c7",
        "cyan_soft": "#e0f2fe",
        "indigo": "#4f46e5",
        "indigo_soft": "#e0e7ff",
        "emerald": "#059669",
        "emerald_soft": "#d1fae5",
        "amber": "#d97706",
        "amber_soft": "#fef3c7",
        "coral": "#dc2626",
        "coral_soft": "#fee2e2",
        "grid_dot": "#dbe3ee",
        "track": "#e2e8f0",
        "tile_off": "#e2e8f0",
        "tile_mid": "#38bdf8",
        "tile_hi": "#0284c7",
        "tile_hot": "#059669",
    },
}


def txt(
    x: float,
    y: float,
    content: str,
    *,
    size: int = 14,
    fill: str,
    weight: int = 400,
    family: str = SANS,
    anchor: str = "start",
    cls: str = "",
) -> str:
    c_attr = f' class="{cls}"' if cls else ""
    return (
        f'<text x="{x}" y="{y}" fill="{fill}" font-family="{family}" '
        f'font-size="{size}" font-weight="{weight}" text-anchor="{anchor}"{c_attr}>'
        f"{escape(content)}</text>"
    )


def pill(
    x: float,
    y: float,
    w: float,
    h: float,
    label: str,
    *,
    bg: str,
    border: str,
    fg: str,
    size: int = 12,
    weight: int = 600,
    family: str = SANS,
    rx: float | None = None,
) -> str:
    radius = h / 2 if rx is None else rx
    ty = y + h * 0.65
    return "\n".join(
        [
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{bg}" stroke="{border}" stroke-width="1"/>',
            txt(x + w / 2, ty, label, size=size, fill=fg, weight=weight, family=family, anchor="middle"),
        ]
    )


def glowing_orb(path_id: str, color: str, dur: str, begin: str = "0s") -> str:
    return (
        f'<g>'
        f'<circle r="7.5" fill="{color}" opacity="0.32">'
        f'<animateMotion dur="{dur}" begin="{begin}" repeatCount="indefinite"><mpath href="#{path_id}"/></animateMotion>'
        f"</circle>"
        f'<circle r="4.2" fill="{color}">'
        f'<animateMotion dur="{dur}" begin="{begin}" repeatCount="indefinite"><mpath href="#{path_id}"/></animateMotion>'
        f"</circle>"
        f"</g>"
    )


def render_hero(theme: str) -> str:
    c = THEMES[theme]
    dots = []
    for gx in range(28, 940, 24):
        for gy in range(20, 250, 24):
            dots.append(f'<circle cx="{gx}" cy="{gy}" r="1.1" fill="{c["grid_dot"]}" opacity="0.7"/>')

    tiles = []
    tile_states = [
        [c["tile_off"], c["tile_mid"], c["tile_hi"], c["tile_off"]],
        [c["tile_mid"], c["tile_hot"], c["tile_hi"], c["tile_mid"]],
        [c["tile_hi"], c["tile_hi"], c["tile_hot"], c["tile_mid"]],
        [c["tile_off"], c["tile_mid"], c["tile_mid"], c["tile_hi"]],
    ]
    gx0, gy0 = 768, 76
    for r in range(4):
        for col in range(4):
            tx = gx0 + col * 32
            ty = gy0 + r * 32
            fill = tile_states[r][col]
            begin = (r + col) * 0.22
            tiles.append(
                f'<rect x="{tx}" y="{ty}" width="26" height="26" rx="5" fill="{fill}">'
                f'<animate attributeName="opacity" values="0.32;1;0.4" dur="2.4s" begin="{begin:.2f}s" repeatCount="indefinite"/>'
                f"</rect>"
            )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 264" role="img">
  <title>Yi Xiao — AI Systems, Agent Compilers &amp; GPU Kernel Generation</title>
  <style>
    @keyframes blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0.15; }} }}
    @keyframes flow {{ from {{ stroke-dashoffset: 24; }} to {{ stroke-dashoffset: 0; }} }}
    .cursor {{ animation: blink 1.1s infinite; }}
    .laser {{ stroke-dasharray: 6 6; animation: flow 1.1s linear infinite; }}
  </style>
  <defs>
    <linearGradient id="hero-bg-{theme}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{c['bg']}"/>
      <stop offset="100%" stop-color="{c['bg2']}"/>
    </linearGradient>
    <radialGradient id="hero-glow-{theme}" cx="0.82" cy="0.35" r="0.55">
      <stop offset="0%" stop-color="{c['cyan']}" stop-opacity="0.20"/>
      <stop offset="55%" stop-color="{c['indigo']}" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="{c['bg']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="accent-line-{theme}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{c['cyan']}"/>
      <stop offset="55%" stop-color="{c['indigo']}"/>
      <stop offset="100%" stop-color="{c['emerald']}"/>
    </linearGradient>
    <path id="hero-flow-{theme}" d="M662,96 L662,152 L662,208 L754,208 L754,140 L768,140" fill="none"/>
  </defs>

  <rect x="0.5" y="0.5" width="959" height="263" rx="16" fill="url(#hero-bg-{theme})" stroke="{c['border']}" stroke-width="1"/>
  <rect x="1" y="1" width="958" height="262" rx="15" fill="url(#hero-glow-{theme})"/>
  {"".join(dots)}

  <!-- Animated Top Accent Rail -->
  <rect x="36" y="1" width="200" height="3.5" rx="1.75" fill="url(#accent-line-{theme})">
    <animate attributeName="x" values="36;320;36" dur="4.8s" repeatCount="indefinite"/>
  </rect>

  <!-- Status Pill -->
  <rect x="36" y="24" width="388" height="26" rx="13" fill="{c['emerald_soft']}" stroke="{c['emerald']}" stroke-opacity="0.45" stroke-width="1"/>
  <circle cx="52" cy="37" r="4.5" fill="{c['emerald']}">
    <animate attributeName="opacity" values="1;0.3;1" dur="1.6s" repeatCount="indefinite"/>
  </circle>
  {txt(66, 41, "OPEN TO RESEARCH COLLABORATIONS & MLSYS INTERNSHIPS", size=11, fill=c["emerald"], weight=700, family=MONO)}

  <!-- Identity -->
  <text x="36" y="100" fill="{c['text']}" font-family="{SANS}" font-size="40" font-weight="800">Yi Xiao<tspan font-size="20" font-weight="500" fill="{c['muted']}">  ·  肖懿</tspan></text>
  {txt(36, 134, "AI Systems, Agent Compilers & GPU Kernel Generation", size=19, fill=c["cyan"], weight=700)}
  {txt(36, 164, "Sun Yat-sen University  ·  School of Computer Science  ·  arcSYSu Lab", size=14, fill=c["text2"], weight=500)}

  <!-- Focus Tags -->
  {pill(36, 192, 164, 30, "MLSys & GPU Kernels", bg=c["surface2"], border=c["border"], fg=c["text"], size=12, weight=600, rx=8)}
  {pill(212, 192, 198, 30, "Agent Compilers & Routing", bg=c["surface2"], border=c["border"], fg=c["text"], size=12, weight=600, rx=8)}
  {pill(422, 192, 114, 30, "Embodied AI", bg=c["surface2"], border=c["border"], fg=c["text"], size=12, weight=600, rx=8)}

  <!-- Right Systems Panel -->
  <rect x="572" y="24" width="352" height="216" rx="14" fill="{c['surface']}" stroke="{c['border']}" stroke-width="1"/>
  <circle cx="592" cy="44" r="4" fill="{c['cyan']}">
    <animate attributeName="opacity" values="1;0.3;1" dur="2.0s" repeatCount="indefinite"/>
  </circle>
  {txt(604, 48, "AGENTIC SYSTEMS PIPELINE", size=11, fill=c["text2"], weight=700, family=MONO)}
  {txt(896, 48, "v2026", size=11, fill=c["muted"], weight=600, family=MONO, anchor="end")}
  <rect x="900" y="38" width="7" height="12" rx="1" fill="{c['cyan']}" class="cursor"/>
  <line x1="588" y1="60" x2="908" y2="60" stroke="{c['border']}" stroke-width="1"/>

  <!-- Pipeline Stack -->
  <rect x="590" y="76" width="144" height="40" rx="8" fill="{c['surface2']}" stroke="{c['border']}" stroke-width="1"/>
  {txt(602, 94, "SKILL / Task Spec", size=11, fill=c["text"], weight=700, family=MONO)}
  {txt(602, 108, "Typed SkIR · Graph", size=10, fill=c["cyan"], weight=600, family=MONO)}

  <line x1="662" y1="116" x2="662" y2="128" stroke="{c['cyan']}" stroke-width="2" class="laser"/>
  <polygon points="658,126 666,126 662,132" fill="{c['cyan']}"/>

  <rect x="590" y="132" width="144" height="40" rx="8" fill="{c['surface2']}" stroke="{c['border']}" stroke-width="1"/>
  {txt(602, 150, "Static Optimizer", size=11, fill=c["text"], weight=700, family=MONO)}
  {txt(602, 164, "94.8% Sec · O(m+n)", size=10, fill=c["indigo"], weight=600, family=MONO)}

  <line x1="662" y1="172" x2="662" y2="184" stroke="{c['indigo']}" stroke-width="2" class="laser"/>
  <polygon points="658,182 666,182 662,188" fill="{c['indigo']}"/>

  <rect x="590" y="188" width="144" height="40" rx="8" fill="{c['emerald_soft']}" stroke="{c['emerald']}" stroke-opacity="0.55" stroke-width="1"/>
  {txt(602, 206, "Kernel Rewriter", size=11, fill=c["text"], weight=700, family=MONO)}
  {txt(602, 220, "Hardware-Verified", size=10, fill=c["emerald"], weight=700, family=MONO)}

  <!-- Animated Laser Flow + Haloed Data Orbs -->
  <path d="M734,208 L754,208 L754,140 L762,140" fill="none" stroke="{c['emerald']}" stroke-width="2" class="laser"/>
  <polygon points="760,136 760,144 766,140" fill="{c['emerald']}"/>

  {glowing_orb(f"hero-flow-{theme}", c["cyan"], "2.4s", "0s")}
  {glowing_orb(f"hero-flow-{theme}", c["emerald"], "2.4s", "1.2s")}

  <!-- 4x4 Tile Grid -->
  {"".join(tiles)}
  {txt(829, 221, "GPU Tile & Shared Mem", size=11, fill=c["text2"], weight=600, family=MONO, anchor="middle")}
</svg>
"""


def render_impact_strip(theme: str) -> str:
    c = THEMES[theme]
    cards = [
        ("+58%", "Claude Code Pass@1", "21.1% → 33.3% · SkCC (CAIS '26)", c["cyan"]),
        ("3 Papers", "Published & In Review", "1 ACM CAIS '26 · 2 Manuscripts", c["indigo"]),
        ("<10 ms", "Rust Skill Compiler", "94.8% Sec · 10–46% Token Cut", c["emerald"]),
        ("Top 15%", "SYSU CS · 88+ Avg", "CCEC 2nd · MCM HM · Silver", c["amber"]),
    ]
    blocks = []
    for idx, (metric, title, sub, accent) in enumerate(cards):
        x = idx * 244
        begin = idx * 0.45
        blocks.append(
            f"""
  <rect x="{x + 0.5}" y="0.5" width="227" height="115" rx="12" fill="{c['surface']}" stroke="{c['border']}" stroke-width="1"/>
  <rect x="{x + 16}" y="12" width="44" height="3.5" rx="1.75" fill="{accent}">
    <animate attributeName="width" values="32;82;32" dur="3.2s" begin="{begin:.2f}s" repeatCount="indefinite"/>
  </rect>
  <circle cx="{x + 208}" cy="18" r="3.2" fill="{accent}">
    <animate attributeName="opacity" values="1;0.25;1" dur="2.0s" begin="{begin:.2f}s" repeatCount="indefinite"/>
  </circle>
  {txt(x + 16, 54, metric, size=30, fill=c["text"], weight=800)}
  {txt(x + 16, 78, title, size=13, fill=accent, weight=700)}
  {txt(x + 16, 98, sub, size=10.5, fill=c["text2"], weight=500)}"""
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 116" role="img">
  <title>Research and academic impact metrics for Yi Xiao</title>
  {"".join(blocks)}
</svg>
"""


def render_card_skcc(theme: str) -> str:
    c = THEMES[theme]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 468 236" role="img">
  <title>SkCC — Portable and Secure Skill Compilation for LLM Agents</title>
  <style>
    @keyframes s1 {{ 0%,24%,100% {{ opacity: 0.7; }} 6%,18% {{ opacity: 1; }} }}
    @keyframes s2 {{ 0%,20%,48%,100% {{ opacity: 0.7; }} 28%,40% {{ opacity: 1; }} }}
    @keyframes s3 {{ 0%,44%,72%,100% {{ opacity: 0.7; }} 52%,64% {{ opacity: 1; }} }}
    @keyframes s4 {{ 0%,68%,100% {{ opacity: 0.7; }} 76%,92% {{ opacity: 1; }} }}
    @keyframes dash {{ from {{ stroke-dashoffset: 20; }} to {{ stroke-dashoffset: 0; }} }}
    .st1 {{ animation: s1 3.0s infinite; }}
    .st2 {{ animation: s2 3.0s infinite; }}
    .st3 {{ animation: s3 3.0s infinite; }}
    .st4 {{ animation: s4 3.0s infinite; }}
    .flow-line {{ stroke-dasharray: 5 5; animation: dash 1.0s linear infinite; }}
  </style>
  <defs>
    <path id="skcc-path-{theme}" d="M60,134 L151,134 L242,134 L373,134" fill="none"/>
  </defs>
  <rect x="0.5" y="0.5" width="467" height="235" rx="14" fill="{c['surface']}" stroke="{c['border']}" stroke-width="1"/>
  {pill(20, 18, 258, 24, "PUBLISHED · ACM CAIS 2026 · RUST + NPM", bg=c["cyan_soft"], border=c["cyan"], fg=c["cyan"], size=10, weight=700, family=MONO)}
  <circle cx="442" cy="30" r="4" fill="{c['cyan']}">
    <animate attributeName="opacity" values="1;0.25;1" dur="1.8s" repeatCount="indefinite"/>
  </circle>
  {txt(20, 70, "SkCC — Skill Compiler", size=22, fill=c["text"], weight=800)}
  {txt(20, 91, "Write Once, Run Anywhere for Cross-Framework LLM Agents", size=12.5, fill=c["text2"], weight=500)}

  <!-- Animated 4-Stage Pipeline -->
  <g class="st1">
    <rect x="20" y="110" width="80" height="48" rx="8" fill="{c['surface2']}" stroke="{c['border']}" stroke-width="1"/>
    {txt(60, 131, "SKILL.md", size=11, fill=c["text"], weight=700, family=MONO, anchor="middle")}
    {txt(60, 147, "Source", size=10, fill=c["muted"], weight=500, anchor="middle")}
  </g>
  <line x1="100" y1="134" x2="112" y2="134" stroke="{c['cyan']}" stroke-width="2" class="flow-line"/>
  <polygon points="110,130 110,138 116,134" fill="{c['cyan']}"/>

  <g class="st2">
    <rect x="116" y="110" width="70" height="48" rx="8" fill="{c['cyan_soft']}" stroke="{c['cyan']}" stroke-opacity="0.7" stroke-width="1"/>
    {txt(151, 131, "SkIR", size=11, fill=c["cyan"], weight=700, family=MONO, anchor="middle")}
    {txt(151, 147, "Typed IR", size=10, fill=c["text2"], weight=500, anchor="middle")}
  </g>
  <line x1="186" y1="134" x2="198" y2="134" stroke="{c['indigo']}" stroke-width="2" class="flow-line"/>
  <polygon points="196,130 196,138 202,134" fill="{c['indigo']}"/>

  <g class="st3">
    <rect x="202" y="110" width="80" height="48" rx="8" fill="{c['indigo_soft']}" stroke="{c['indigo']}" stroke-opacity="0.7" stroke-width="1"/>
    {txt(242, 131, "SecOpt", size=11, fill=c["indigo"], weight=700, family=MONO, anchor="middle")}
    {txt(242, 147, "94.8% Trig", size=10, fill=c["text2"], weight=500, anchor="middle")}
  </g>
  <line x1="282" y1="134" x2="294" y2="134" stroke="{c['emerald']}" stroke-width="2" class="flow-line"/>
  <polygon points="292,130 292,138 298,134" fill="{c['emerald']}"/>

  <g class="st4">
    <rect x="298" y="110" width="150" height="48" rx="8" fill="{c['emerald_soft']}" stroke="{c['emerald']}" stroke-opacity="0.7" stroke-width="1"/>
    {txt(373, 131, "4 Agent Targets", size=11, fill=c["emerald"], weight=700, family=MONO, anchor="middle")}
    {txt(373, 147, "Claude · Codex · Gem · Kimi", size=9.5, fill=c["text2"], weight=500, anchor="middle")}
  </g>

  <!-- Dual Haloed Compiler Orbs -->
  {glowing_orb(f"skcc-path-{theme}", c["cyan"], "3.0s", "0s")}
  {glowing_orb(f"skcc-path-{theme}", c["emerald"], "3.0s", "1.5s")}

  <!-- Metric Chips -->
  {pill(20, 178, 126, 32, "+58% Claude Code", bg=c["surface2"], border=c["border"], fg=c["text"], size=11, weight=700, rx=8)}
  {pill(156, 178, 108, 32, "+39% Kimi CLI", bg=c["surface2"], border=c["border"], fg=c["text"], size=11, weight=700, rx=8)}
  {pill(274, 178, 84, 32, "O(m+n)", bg=c["surface2"], border=c["border"], fg=c["cyan"], size=11, weight=700, family=MONO, rx=8)}
  {pill(368, 178, 80, 32, "Rust 1.85+", bg=c["surface2"], border=c["border"], fg=c["amber"], size=11, weight=700, rx=8)}
</svg>
"""


def render_card_kernel(theme: str) -> str:
    c = THEMES[theme]
    rows = [
        ("Compiler", 20, "1–3%", c["muted"], False),
        ("Scheduler", 48, "10–30%", c["indigo"], False),
        ("Kernel Rewrite", 134, "100–200%", c["cyan"], True),
        ("Program Gen", 206, "200%–∞", c["emerald"], True),
    ]
    bars = []
    for idx, (name, width, val, fill, active) in enumerate(rows):
        y = 114 + idx * 27
        pulse = ""
        if active:
            dur = f"{2.1 + idx * 0.2:.2f}s"
            pulse = (
                f'<rect x="132" y="{y}" width="38" height="14" rx="7" fill="#ffffff" opacity="0.38">'
                f'<animate attributeName="x" values="132;{132 + width - 38};132" dur="{dur}" repeatCount="indefinite"/>'
                f'<animate attributeName="opacity" values="0.15;0.55;0.15" dur="{dur}" repeatCount="indefinite"/>'
                f"</rect>"
                f'<circle cx="{132 + width - 5}" cy="{y + 7}" r="4.5" fill="{fill}">'
                f'<animate attributeName="r" values="3.5;6;3.5" dur="1.6s" repeatCount="indefinite"/>'
                f'<animate attributeName="opacity" values="0.95;0.35;0.95" dur="1.6s" repeatCount="indefinite"/>'
                f"</circle>"
            )
        bars.append(
            f"""
  {txt(20, y + 11, name, size=11.5, fill=c["text"], weight=700 if active else 500)}
  <rect x="132" y="{y}" width="210" height="14" rx="7" fill="{c['track']}"/>
  <rect x="132" y="{y}" width="{width}" height="14" rx="7" fill="{fill}"/>
  {pulse}
  {txt(354, y + 11, val, size=11.5, fill=fill, weight=700, family=MONO)}"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 468 236" role="img">
  <title>Agentic GPU Kernel Rewriting and Program Generation</title>
  <rect x="0.5" y="0.5" width="467" height="235" rx="14" fill="{c['surface']}" stroke="{c['border']}" stroke-width="1"/>
  {pill(20, 18, 266, 24, "CURRENT FRONTIER · MLSYS & KERNELS", bg=c["emerald_soft"], border=c["emerald"], fg=c["emerald"], size=10, weight=700, family=MONO)}
  <circle cx="442" cy="30" r="4" fill="{c['emerald']}">
    <animate attributeName="opacity" values="1;0.25;1" dur="1.8s" repeatCount="indefinite"/>
  </circle>
  {txt(20, 70, "Agentic Kernel & Program Gen", size=22, fill=c["text"], weight=800)}
  {txt(20, 91, "Target Speedup Regimes · Hardware-Verified (In Progress)", size=12, fill=c["text2"], weight=500)}
  {"".join(bars)}
</svg>
"""


def render_card_graphskill(theme: str) -> str:
    c = THEMES[theme]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 468 236" role="img">
  <title>GraphSkill &amp; CAPER — Topology Routing and GPU SLO Arbitration</title>
  <style>
    @keyframes gs-flow {{ from {{ stroke-dashoffset: 20; }} to {{ stroke-dashoffset: 0; }} }}
    .gs-laser {{ stroke-dasharray: 6 4; animation: gs-flow 1.0s linear infinite; }}
  </style>
  <defs>
    <path id="gs-route-{theme}" d="M54,138 L152,120 L254,120 L358,138" fill="none"/>
  </defs>
  <rect x="0.5" y="0.5" width="467" height="235" rx="14" fill="{c['surface']}" stroke="{c['border']}" stroke-width="1"/>
  {pill(20, 18, 262, 24, "2 MANUSCRIPTS · 2ND & 3RD AUTHOR", bg=c["indigo_soft"], border=c["indigo"], fg=c["indigo"], size=10, weight=700, family=MONO)}
  <circle cx="442" cy="30" r="4" fill="{c['indigo']}">
    <animate attributeName="opacity" values="1;0.25;1" dur="2.0s" repeatCount="indefinite"/>
  </circle>
  {txt(20, 70, "GraphSkill & CAPER", size=22, fill=c["text"], weight=800)}
  {txt(20, 91, "Topology Skill Routing & Cross-Layer GPU Arbitration", size=12.5, fill=c["text2"], weight=500)}

  <!-- Routing Graph Canvas -->
  <rect x="20" y="102" width="428" height="66" rx="10" fill="{c['surface2']}" stroke="{c['border']}" stroke-width="1"/>

  <!-- Active Routing Path Edges -->
  <line x1="54" y1="138" x2="152" y2="120" stroke="{c['cyan']}" stroke-width="2" class="gs-laser"/>
  <line x1="152" y1="120" x2="254" y2="120" stroke="{c['indigo']}" stroke-width="2" class="gs-laser"/>
  <line x1="254" y1="120" x2="358" y2="138" stroke="{c['emerald']}" stroke-width="2" class="gs-laser"/>

  <!-- Pruned Conflict Edge -->
  <line x1="152" y1="120" x2="254" y2="152" stroke="{c['coral']}" stroke-width="1.8" stroke-dasharray="4 3">
    <animate attributeName="opacity" values="0.95;0.15;0.95" dur="1.9s" repeatCount="indefinite"/>
  </line>

  <!-- Graph Nodes -->
  <rect x="28" y="124" width="54" height="28" rx="7" fill="{c['surface']}" stroke="{c['cyan']}" stroke-width="1.2"/>
  {txt(55, 142, "Query", size=10.5, fill=c["text"], weight=700, family=MONO, anchor="middle")}

  <rect x="122" y="108" width="60" height="24" rx="7" fill="{c['cyan_soft']}" stroke="{c['cyan']}" stroke-width="1.2"/>
  {txt(152, 124, "Seed", size=10.5, fill=c["cyan"], weight=700, family=MONO, anchor="middle")}

  <rect x="220" y="108" width="68" height="24" rx="7" fill="{c['indigo_soft']}" stroke="{c['indigo']}" stroke-width="1.2"/>
  {txt(254, 124, "1-Hop", size=10.5, fill=c["indigo"], weight=700, family=MONO, anchor="middle")}

  <rect x="218" y="140" width="72" height="22" rx="6" fill="{c['coral_soft']}" stroke="{c['coral']}" stroke-opacity="0.7" stroke-width="1">
    <animate attributeName="opacity" values="0.95;0.35;0.95" dur="1.9s" repeatCount="indefinite"/>
  </rect>
  {txt(254, 155, "Pruned", size=9.5, fill=c["coral"], weight=700, family=MONO, anchor="middle")}

  <rect x="318" y="122" width="118" height="32" rx="8" fill="{c['emerald_soft']}" stroke="{c['emerald']}" stroke-width="1.2"/>
  {txt(377, 137, "MWIS Ready", size=10.5, fill=c["emerald"], weight=700, family=MONO, anchor="middle")}
  {txt(377, 149, "Zero-Conflict", size=9, fill=c["text2"], weight=600, anchor="middle")}

  <!-- Haloed Routing Pulse -->
  {glowing_orb(f"gs-route-{theme}", c["cyan"], "2.4s", "0s")}

  <!-- Chips -->
  {pill(20, 178, 128, 32, "GraphSkill · 2nd", bg=c["surface2"], border=c["border"], fg=c["text"], size=11, weight=700, rx=8)}
  {pill(158, 178, 134, 32, "O(n log n) MWIS", bg=c["surface2"], border=c["border"], fg=c["indigo"], size=11, weight=700, family=MONO, rx=8)}
  {pill(302, 178, 146, 32, "CAPER GPU · 3rd", bg=c["surface2"], border=c["border"], fg=c["cyan"], size=11, weight=700, rx=8)}
</svg>
"""


def render_card_yatcc(theme: str) -> str:
    c = THEMES[theme]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 468 236" role="img">
  <title>YatCC-OL &amp; Embodied AI — CCEC 2026 Second Prize</title>
  <style>
    @keyframes step {{ from {{ transform: rotate(-13deg); }} to {{ transform: rotate(13deg); }} }}
    @keyframes bob {{ 0%,100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-3.5px); }} }}
    .front-leg {{ animation: step .32s ease-in-out infinite alternate; }}
    .back-leg {{ animation: step .32s ease-in-out infinite alternate-reverse; }}
    .duck-bob {{ animation: bob .64s ease-in-out infinite; }}
  </style>
  <defs>
    <g id="card-robot-{theme}">{robot()}</g>
  </defs>
  <rect x="0.5" y="0.5" width="467" height="235" rx="14" fill="{c['surface']}" stroke="{c['border']}" stroke-width="1"/>
  {pill(20, 18, 238, 24, "CCEC 2026 · NATIONAL 2ND PRIZE", bg=c["amber_soft"], border=c["amber"], fg=c["amber"], size=10, weight=700, family=MONO)}
  <circle cx="442" cy="30" r="4" fill="{c['amber']}">
    <animate attributeName="opacity" values="1;0.25;1" dur="1.8s" repeatCount="indefinite"/>
  </circle>
  {txt(20, 70, "YatCC-OL & Embodied AI", size=22, fill=c["text"], weight=800)}
  {txt(20, 91, "Core Designer & Builder @ arcSYSu Lab", size=12.5, fill=c["text2"], weight=500)}

  <!-- Focused YatCC Chips (Zero Duplication with Honors) -->
  {pill(20, 114, 134, 30, "YatCC-OL Lab", bg=c["surface2"], border=c["border"], fg=c["text"], size=11, weight=700, rx=8)}
  {pill(162, 114, 126, 30, "Embodied Sim", bg=c["surface2"], border=c["border"], fg=c["cyan"], size=11, weight=700, rx=8)}
  {pill(20, 154, 134, 30, "Bipedal Gait", bg=c["surface2"], border=c["border"], fg=c["emerald"], size=11, weight=700, rx=8)}
  {pill(162, 154, 126, 30, "Compiler Tools", bg=c["surface2"], border=c["border"], fg=c["amber"], size=11, weight=700, rx=8)}
  {txt(20, 208, "Interactive browser compiler & robotics workspace", size=11, fill=c["muted"], weight=500)}

  <!-- Right Live MicroDuck Sim Viewport -->
  <rect x="298" y="96" width="150" height="122" rx="12" fill="{c['surface2']}" stroke="{c['border']}" stroke-width="1"/>
  <circle cx="373" cy="154" r="14" fill="none" stroke="{c['cyan']}" stroke-width="1.3">
    <animate attributeName="r" values="14;48" dur="2.1s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.75;0" dur="2.1s" repeatCount="indefinite"/>
  </circle>
  <circle cx="373" cy="154" r="14" fill="none" stroke="{c['emerald']}" stroke-width="1.3">
    <animate attributeName="r" values="14;48" dur="2.1s" begin="1.05s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.75;0" dur="2.1s" begin="1.05s" repeatCount="indefinite"/>
  </circle>
  <ellipse cx="373" cy="197" rx="28" ry="5" fill="{c['border']}" opacity="0.85"/>
  <g class="duck-bob">
    <g transform="translate(332, 108) scale(0.84)">
      <use href="#card-robot-{theme}"/>
    </g>
  </g>
  {txt(373, 212, "SIMULATION LIVE", size=9.5, fill=c["cyan"], weight=700, family=MONO, anchor="middle")}
</svg>
"""


def render_showcase_terminal(theme: str) -> str:
    c = THEMES[theme]
    # Animated equalizer bars at bottom of terminal
    eq_bars = []
    for i in range(18):
        bx = 44 + i * 12
        bh_min = 4
        bh_max = 10 + ((i * 7) % 10)
        begin = i * 0.08
        col = c["cyan"] if i % 3 == 0 else (c["indigo"] if i % 3 == 1 else c["emerald"])
        eq_bars.append(
            f'<rect x="{bx}" y="{180}" width="6" height="8" rx="2" fill="{col}">'
            f'<animate attributeName="height" values="{bh_min};{bh_max};{bh_min}" dur="1.4s" begin="{begin:.2f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{188 - bh_min};{188 - bh_max};{188 - bh_min}" dur="1.4s" begin="{begin:.2f}s" repeatCount="indefinite"/>'
            f"</rect>"
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 214" role="img">
  <title>Live Systems Terminal and YatCC-Embodied Simulation Showcase</title>
  <style>
    @keyframes blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0.12; }} }}
    @keyframes step {{ from {{ transform: rotate(-14deg); }} to {{ transform: rotate(14deg); }} }}
    @keyframes bob {{ 0%,100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-4px); }} }}
    @keyframes gridmove {{ from {{ stroke-dashoffset: 0; }} to {{ stroke-dashoffset: -24; }} }}
    @keyframes p1 {{ 0%,100% {{ opacity: 0.55; }} 15%,35% {{ opacity: 1; }} }}
    @keyframes p2 {{ 0%,25%,100% {{ opacity: 0.55; }} 40%,60% {{ opacity: 1; }} }}
    @keyframes p3 {{ 0%,50%,100% {{ opacity: 0.55; }} 65%,85% {{ opacity: 1; }} }}
    .cursor {{ animation: blink 1.0s infinite; }}
    .front-leg {{ animation: step .30s ease-in-out infinite alternate; }}
    .back-leg {{ animation: step .30s ease-in-out infinite alternate-reverse; }}
    .duck-bob {{ animation: bob .60s ease-in-out infinite; }}
    .floor-grid {{ stroke-dasharray: 8 8; animation: gridmove 1.2s linear infinite; }}
    .t1 {{ animation: p1 4.5s infinite; }}
    .t2 {{ animation: p2 4.5s infinite; }}
    .t3 {{ animation: p3 4.5s infinite; }}
  </style>
  <defs>
    <g id="term-robot-{theme}">{robot()}</g>
  </defs>

  <rect x="0.5" y="0.5" width="959" height="213" rx="16" fill="{c['bg']}" stroke="{c['border']}" stroke-width="1"/>

  <!-- Left: Research Terminal -->
  <rect x="18" y="16" width="568" height="182" rx="12" fill="{c['surface']}" stroke="{c['border']}" stroke-width="1"/>
  <circle cx="38" cy="34" r="5" fill="#ef4444"/>
  <circle cx="54" cy="34" r="5" fill="#f59e0b"/>
  <circle cx="70" cy="34" r="5" fill="#10b981"/>
  {txt(92, 38, "xiaoyi24@arcsysu-lab  ~  research-runtime", size=11, fill=c["muted"], weight=600, family=MONO)}
  <line x1="18" y1="50" x2="586" y2="50" stroke="{c['border']}" stroke-width="1"/>

  <g class="t1">
    {txt(34, 72, "$ nsc build skill.md --all-targets", size=11.5, fill=c["cyan"], weight=700, family=MONO)}
    {txt(34, 90, "✓ SkIR lowered · SecOpt 94.8% blocked · <10 ms · Claude +58%", size=11, fill=c["emerald"], weight=600, family=MONO)}
  </g>
  <g class="t2">
    {txt(34, 114, "$ graphskill route --mwis --zero-conflict", size=11.5, fill=c["indigo"], weight=700, family=MONO)}
    {txt(34, 132, "✓ O(n log n) pruned · zero-conflict subgraph active", size=11, fill=c["text2"], weight=600, family=MONO)}
  </g>
  <g class="t3">
    {txt(34, 156, "$ kernel-agent evolve --hardware-verify", size=11.5, fill=c["amber"], weight=700, family=MONO)}
    <rect x="315" y="145" width="7.5" height="13" rx="1.5" fill="{c['cyan']}" class="cursor"/>
  </g>

  <!-- Live Telemetry Waveform -->
  {"".join(eq_bars)}
  {txt(272, 185, "LIVE WORKLOAD TELEMETRY · KERNEL + AGENT LOOP", size=10, fill=c["muted"], weight=600, family=MONO)}

  <!-- Right: YatCC-Embodied Live Motion Spotlight -->
  <rect x="602" y="16" width="340" height="182" rx="12" fill="{c['surface2']}" stroke="{c['border']}" stroke-width="1"/>
  {txt(622, 40, "YATCC-EMBODIED · LIVE SIMULATION", size=11, fill=c["cyan"], weight=700, family=MONO)}
  <circle cx="920" cy="36" r="4.5" fill="{c['emerald']}">
    <animate attributeName="opacity" values="1;0.25;1" dur="1.6s" repeatCount="indefinite"/>
  </circle>

  <!-- Sweeping Floor Grid Lines -->
  <line x1="622" y1="158" x2="922" y2="158" stroke="{c['border']}" stroke-width="1.5" class="floor-grid"/>
  <line x1="636" y1="168" x2="908" y2="168" stroke="{c['cyan']}" stroke-opacity="0.35" stroke-width="1.2" class="floor-grid"/>

  <!-- Radar Rings -->
  <circle cx="772" cy="106" r="18" fill="none" stroke="{c['cyan']}" stroke-width="1.4">
    <animate attributeName="r" values="18;62" dur="2.2s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.7;0" dur="2.2s" repeatCount="indefinite"/>
  </circle>
  <circle cx="772" cy="106" r="18" fill="none" stroke="{c['emerald']}" stroke-width="1.4">
    <animate attributeName="r" values="18;62" dur="2.2s" begin="1.1s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.7;0" dur="2.2s" begin="1.1s" repeatCount="indefinite"/>
  </circle>

  <ellipse cx="772" cy="156" rx="34" ry="6" fill="{c['border']}" opacity="0.85"/>
  <g class="duck-bob">
    <g transform="translate(722, 52) scale(1.0)">
      <use href="#term-robot-{theme}"/>
    </g>
  </g>
  {txt(772, 186, "Open Interactive MicroDuck Workspace →", size=11, fill=c["text2"], weight=600, anchor="middle")}
</svg>
"""


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    builders = {
        "hero": render_hero,
        "impact-strip": render_impact_strip,
        "card-skcc": render_card_skcc,
        "card-kernel": render_card_kernel,
        "card-graphskill": render_card_graphskill,
        "card-yatcc": render_card_yatcc,
        "showcase-terminal": render_showcase_terminal,
    }
    for name, fn in builders.items():
        for theme in ("dark", "light"):
            target = OUT_DIR / f"{name}-{theme}.svg"
            target.write_text(fn(theme), encoding="utf-8")
            print(f"wrote {target.relative_to(OUT_DIR.parent)}")


if __name__ == "__main__":
    main()
