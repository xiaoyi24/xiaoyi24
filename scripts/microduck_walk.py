"""Draw a MicroDuck-inspired biped visiting days on the public contribution calendar."""
from datetime import date, timedelta
from math import hypot

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"

WALK_THEMES = {
    "dark": {
        "bg": "#0d1117",
        "panel": "#161b22",
        "border": "#263042",
        "eyebrow": "#38bdf8",
        "title": "#f0f6fc",
        "stat": "#34d399",
        "muted": "#94a3b8",
        "shadow": "#020617",
        "palette": ["#161b22", "#0c4a6e", "#0284c7", "#38bdf8", "#34d399"],
        "cell_stroke": "#212938",
    },
    "light": {
        "bg": "#ffffff",
        "panel": "#f1f5f9",
        "border": "#cbd5e1",
        "eyebrow": "#0284c7",
        "title": "#0f172a",
        "stat": "#059669",
        "muted": "#475569",
        "shadow": "#94a3b8",
        "palette": ["#e2e8f0", "#bae6fd", "#38bdf8", "#0284c7", "#059669"],
        "cell_stroke": "#cbd5e1",
    },
}


def robot(stride: float = 0) -> str:
    """Original side-view illustration, in a 100 by 104 coordinate system."""
    def leg(x: int, y: int, angle: float, shell: str, foot: str, side: str) -> str:
        return f"""
        <g transform="translate({x} {y})"><g transform="rotate({angle})"><g class="{side}">
          <path d="M0 0 L-6 14 1 29" fill="none" stroke="#182a36" stroke-width="9"/>
          <path d="M0 0 L-6 14 1 29" fill="none" stroke="#83999b" stroke-width="3"/>
          <path d="M-5 -4 Q3 -7 6 0 L0 14 Q-3 20 -9 15 L-12 10Z" fill="{shell}" stroke="#234655" stroke-width="1.6"/>
          <circle cx="-5" cy="13" r="4" fill="#263640"/><circle cx="-5" cy="13" r="1.5" fill="#bac7bf"/>
          <path d="M-4 26 L6 25 11 29 18 30 20 34 0 35 -6 32Z" fill="{foot}" stroke="#673f2a" stroke-width="1.2"/>
          <path d="M-3 32 L18 32" stroke="#f8ae48" stroke-width="2"/>
        </g></g></g>""".strip()
    return f"""
    {leg(41, 62, -stride, "#5595a6", "#da6a26", "back-leg")}
    <path d="M25 48 Q30 40 48 40 L54 42 55 48 61 50 61 62 Q52 70 28 65 L23 60 Z" fill="#253941"/>
    <path d="M21 48 Q24 39 39 39 L49 40 53 44 51 49 46 51 42 60 26 60 Q18 58 21 48Z" fill="#85cfd9" stroke="#285465" stroke-width="1.8"/>
    <path d="M24 46 Q29 41 40 42 L46 43" stroke="#d2f0ee" fill="none" stroke-width="2.5"/>
    <path d="M48 46 L58 45 63 51 61 59 54 62 49 58Z" fill="#507e8e"/>
    <circle cx="52" cy="55" r="3" fill="#15252d"/>
    {leg(49, 65, stride, "#8dd5df", "#ff8c32", "front-leg")}
    <path d="M49 42 L47 34 56 28 53 21" stroke="#1e2d35" fill="none" stroke-width="9"/>
    <path d="M50 41 L49 35 57 29 54 20" stroke="#80919a" fill="none" stroke-width="2"/>
    <circle cx="48" cy="35" r="3.1" fill="#afc5c8" stroke="#182832" stroke-width="1.7"/>
    <path d="M29 20 Q30 7 43 5 Q59 1 72 8 L78 16 76 25 65 29 34 26Z" fill="#89d5df" stroke="#2a4a59" stroke-width="1.8"/>
    <path d="M34 15 Q40 4 57 7" fill="none" stroke="#d9f6f3" stroke-width="2.7"/>
    <path d="M28 22 L65 25 79 19 83 22 80 27 65 32 32 28Z" fill="#fd813a" stroke="#9c4f2a" stroke-width="1.4"/>
    <path d="M34 25 L65 28 79 23" stroke="#ffb75d" fill="none" stroke-width="1.5"/>
    <path d="M62 11 Q69 6 75 12 L77 20 69 23 60 22Z" fill="#edaa39"/>
    <ellipse cx="69" cy="16" rx="4.6" ry="5.1" fill="#162a31"/>
    <circle cx="70" cy="14.5" r="1.4" fill="#b2ebed"/>
    <path d="M40 15 L44 18 47 15 50 17" fill="none" stroke="#528d9e" stroke-width="1.5"/>
    """.strip()


def walk_svg(days: list[tuple[date, int, int]], *, animated: bool = True, theme: str = "light") -> str:
    c = WALK_THEMES[theme]
    start, end = days[0][0], days[-1][0]
    sunday = start - timedelta(days=(start.weekday() + 1) % 7)
    palette = c["palette"]
    cells, months, stops = [], [], []
    for day, level, count in days:
        x = 46 + ((day - sunday).days // 7) * 17
        y = 163 + ((day.weekday() + 1) % 7) * 17
        stroke = f' stroke="{c["cell_stroke"]}" stroke-width="0.6"' if level == 0 else ""
        cells.append(f'<rect x="{x}" y="{y}" width="14" height="14" rx="3" fill="{palette[level]}"{stroke}><title>{day}: {count} contributions</title></rect>')
        if day.day <= 7 and day.weekday() == 6 and x < 925:
            months.append(f'<text x="{x}" y="147" class="small">{day:%b}</text>')
        if count:
            stops.append((x + 7, y + 7))
    positions = stops or [(53, 170)]
    first_x, first_y = positions[0]
    keyframes = ""
    seconds = 0.0
    if animated and len(positions) > 1:
        frames = [(0.0, first_x, first_y)]
        for x, y in positions:
            _, last_x, last_y = frames[-1]
            distance = hypot(x - last_x, y - last_y)
            if distance:
                seconds += distance / 82
                frames.append((seconds, x, y))
            seconds += 0.44
            frames.append((seconds, x, y))
        keyframes = "@keyframes visit{" + "".join(
            f"{100*t/seconds:.5f}%{{transform:translate({x}px,{y}px)}}" for t, x, y in frames
        ) + "}"
    move = f".walker{{animation:visit {seconds:.2f}s linear infinite}}" if keyframes else ""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="990" height="317" viewBox="0 0 990 317" role="img">
<title>MicroDuck visits {len(stops)} active days on Yi Xiao’s contribution calendar</title>
<desc>Each square is a day. The robot pauses on days with contributions in chronological order.</desc>
<style>
text{{font-family:{SANS};fill:{c['title']}}}
.small{{font:12.5px {MONO};fill:{c['muted']}}}
.eyebrow{{font:700 11.5px {MONO};fill:{c['eyebrow']}}}
.stat{{font:700 20px {SANS};fill:{c['stat']}}}
.walker{{transform:translate({first_x}px,{first_y}px)}}
{keyframes}
@keyframes step{{from{{transform:rotate(-13deg)}}to{{transform:rotate(13deg)}}}}
@media {"(prefers-reduced-motion:no-preference)" if animated else "not all"}{{{move}
.front-leg{{animation:step .32s ease-in-out infinite alternate}}
.back-leg{{animation:step .32s ease-in-out infinite alternate-reverse}}}}
</style>
<defs><g id="robot">{robot()}</g></defs>
<rect x="0.5" y="0.5" width="989" height="316" rx="16" fill="{c['bg']}" stroke="{c['border']}" stroke-width="1"/>
<rect x="24" y="18" width="84" height="88" rx="14" fill="{c['panel']}" stroke="{c['border']}" stroke-width="1"/>
<svg x="26" y="19" width="80" height="86" viewBox="9 0 84 104"><use href="#robot"/></svg>
<text x="126" y="42" class="eyebrow">MICRODUCK  ·  LIVE CONTRIBUTION WALK</text>
<text x="126" y="80" font-size="31" font-weight="800">Contribution Telemetry Walk</text>
<text x="954" y="52" text-anchor="end" class="stat">{len(stops)} active days</text>
<text x="954" y="78" text-anchor="end" class="small">{start:%b %d, %Y} – {end:%b %d, %Y}</text>
{"".join(months)}{"".join(cells)}
<g class="walker"><ellipse rx="10" ry="4" fill="{c['shadow']}" opacity=".55"/>
<g transform="translate(-26,-52) scale(.52)"><use href="#robot"/></g></g>
<text x="46" y="299" class="small">One square per day · Brighter cyan/emerald tiles mark higher contribution days</text>
</svg>
"""
