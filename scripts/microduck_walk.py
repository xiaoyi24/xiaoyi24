"""Draw a MicroDuck-inspired biped visiting days on the public contribution calendar."""
from datetime import date, timedelta
from math import hypot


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


def walk_svg(days: list[tuple[date, int, int]], *, animated: bool = True) -> str:
    start, end = days[0][0], days[-1][0]
    sunday = start - timedelta(days=(start.weekday() + 1) % 7)
    palette = ["#233b49", "#30566c", "#367f91", "#5daab2", "#a3e8dc"]
    cells, months, stops = [], [], []
    for day, level, count in days:
        x = 46 + ((day - sunday).days // 7) * 17
        y = 163 + ((day.weekday() + 1) % 7) * 17
        cells.append(f'<rect x="{x}" y="{y}" width="14" height="14" rx="3" fill="{palette[level]}"><title>{day}: {count} contributions</title></rect>')
        if day.day <= 7 and day.weekday() == 6 and x < 925:
            months.append(f'<text x="{x}" y="147" class="small">{day:%b}</text>')
        if count:
            stops.append((x + 7, y + 7))
    positions = stops or [(53, 170)]
    first_x, first_y = positions[0]
    keyframes = ""
    seconds = 0.0
    if animated and len(positions) > 1:
        # Stop on active dates in chronological order. Inactive cells are only crossed in transit.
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
            f"{100*t/seconds:.5f}%{{transform:translate({x}px,{y}px)}}" for t,x,y in frames
        ) + "}"
    move = f".walker{{animation:visit {seconds:.2f}s linear infinite}}" if keyframes else ""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="990" height="317" viewBox="0 0 990 317" role="img">
<title>MicroDuck visits {len(stops)} active days on Yi Xiao’s contribution calendar</title>
<desc>Each square is a day. The robot pauses on days with contributions in chronological order.</desc>
<style>
text{{font-family:Arial,sans-serif;fill:#edf7ee}}.small{{font:13px monospace;fill:#aec7cb}}
.walker{{transform:translate({first_x}px,{first_y}px)}}
{keyframes}
@keyframes step{{from{{transform:rotate(-13deg)}}to{{transform:rotate(13deg)}}}}
@media {"(prefers-reduced-motion:no-preference)" if animated else "not all"}{{{move}
.front-leg{{animation:step .32s ease-in-out infinite alternate}}
.back-leg{{animation:step .32s ease-in-out infinite alternate-reverse}}}}
</style>
<defs><g id="robot">{robot()}</g></defs>
<rect width="990" height="317" rx="18" fill="#152a36"/>
<rect x="23" y="16" width="82" height="88" rx="16" fill="#203e4c"/>
<svg x="25" y="17" width="80" height="86" viewBox="9 0 84 104"><use href="#robot"/></svg>
<text x="124" y="44" class="small" style="fill:#ffc485">MICRODUCK  /  GITHUB PLAYGROUND</text>
<text x="122" y="82" font-size="34" font-weight="bold">Contribution walk</text>
<text x="951" y="54" text-anchor="end" font-size="21" fill="#9fe2d6">{len(stops)} active days</text>
<text x="951" y="80" text-anchor="end" class="small">{start:%b %d, %Y} – {end:%b %d, %Y}</text>
{"".join(months)}{"".join(cells)}
<g class="walker"><ellipse rx="10" ry="4" fill="#0b1a24" opacity=".7"/>
<g transform="translate(-26,-52) scale(.52)"><use href="#robot"/></g></g>
<text x="46" y="299" class="small">One square per day · Brighter tiles mark more contributions</text>
</svg>
"""
