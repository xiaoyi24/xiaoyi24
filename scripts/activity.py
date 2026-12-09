"""Render the public GitHub contribution calendar used in the profile README."""
from datetime import date, timedelta
from html import escape
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.request import Request, urlopen

from microduck_walk import walk_svg

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"

CALENDAR_THEMES = {
    "dark": {
        "bg": "#0d1117",
        "panel": "#161b22",
        "border": "#263042",
        "title": "#f0f6fc",
        "muted": "#94a3b8",
        "kpis": ("#38bdf8", "#818cf8", "#34d399"),
        "palette": ["#161b22", "#0c4a6e", "#0284c7", "#38bdf8", "#34d399"],
        "cell_stroke": "#212938",
    },
    "light": {
        "bg": "#ffffff",
        "panel": "#f8fafc",
        "border": "#cbd5e1",
        "title": "#0f172a",
        "muted": "#475569",
        "kpis": ("#0284c7", "#4f46e5", "#059669"),
        "palette": ["#e2e8f0", "#bae6fd", "#38bdf8", "#0284c7", "#059669"],
        "cell_stroke": "#cbd5e1",
    },
}


class CalendarParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}
        self.counts = {}
        self.tooltip = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "td" and "data-date" in attrs:
            self.days[attrs["id"]] = (date.fromisoformat(attrs["data-date"]), int(attrs["data-level"]))
        if tag == "tool-tip":
            self.tooltip = attrs.get("for")

    def handle_data(self, data):
        if self.tooltip:
            match = re.match(r"(No|[\d,]+) contributions? on ", data.strip())
            if match:
                n = match[1]
                self.counts[self.tooltip] = 0 if n == "No" else int(n.replace(",", ""))

    def handle_endtag(self, tag):
        if tag == "tool-tip":
            self.tooltip = None


def label(x, y, value, size=15, color="#475569", weight=400, family=FONT_SANS, anchor="start"):
    return (
        f'<text x="{x}" y="{y}" fill="{color}" font-family="{family}" '
        f'font-weight="{weight}" font-size="{size}" text-anchor="{anchor}">{escape(str(value))}</text>'
    )


def render(days, theme="light"):
    c = CALENDAR_THEMES[theme]
    start, end = days[0][0], days[-1][0]
    sunday = start - timedelta(days=(start.weekday() + 1) % 7)
    counts = [count for _, _, count in days]
    active = sum(n > 0 for n in counts)
    palette = c["palette"]
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 336" role="img"><title>GitHub contributions for xiaoyi24</title>',
        f'<rect x="0.5" y="0.5" width="999" height="335" rx="16" fill="{c["bg"]}" stroke="{c["border"]}" stroke-width="1"/>',
        label(28, 36, "Public Contribution Telemetry", 21, c["title"], 700),
        label(972, 34, f"{start:%b %d, %Y} – {end:%b %d, %Y}", 14, c["muted"], 500, FONT_MONO, "end"),
    ]
    kpis = [
        ("Contributions", sum(counts), c["kpis"][0]),
        ("Active days", active, c["kpis"][1]),
        ("Best day", max(counts), c["kpis"][2]),
    ]
    for i, (name, value, color) in enumerate(kpis):
        x = 28 + i * 318
        parts += [
            f'<rect x="{x}" y="54" width="306" height="68" rx="10" fill="{c["panel"]}" stroke="{c["border"]}" stroke-width="1"/>',
            f'<rect x="{x + 14}" y="64" width="32" height="3" rx="1.5" fill="{color}"/>',
            label(x + 16, 102, value, 32, color, 800),
            label(x + 114, 98, name, 16, c["muted"], 600),
        ]
    last_month = None
    for day, level, count in days:
        week = (day - sunday).days // 7
        dow = (day.weekday() + 1) % 7
        x, y = 54 + week * 17, 162 + dow * 17
        if day.day <= 7 and dow == 0 and last_month != day.month:
            parts.append(label(x, 151, day.strftime("%b"), 12, c["muted"], 600))
            last_month = day.month
        stroke = f' stroke="{c["cell_stroke"]}" stroke-width="0.6"' if level == 0 else ""
        parts.append(
            f'<rect x="{x}" y="{y}" width="14" height="14" rx="3" fill="{palette[level]}"{stroke}>'
            f"<title>{day}: {count} contributions</title></rect>"
        )
    for row, name in [(1, "M"), (3, "W"), (5, "F")]:
        parts.append(label(28, 174 + row * 17, name, 12, c["muted"], 600))
    parts += [
        label(28, 312, "GitHub public profile calendar · refreshed weekly", 13, c["muted"], 500),
        label(792, 312, "Less", 12, c["muted"], 500),
    ]
    for i, color in enumerate(palette):
        stroke = f' stroke="{c["cell_stroke"]}" stroke-width="0.6"' if i == 0 else ""
        parts.append(f'<rect x="{830 + i * 17}" y="300" width="14" height="14" rx="3" fill="{color}"{stroke}/>')
    parts += [label(921, 312, "More", 12, c["muted"], 500), "</svg>"]
    return "\n".join(parts) + "\n"


def calendar_days() -> list[tuple[date, int, int]]:
    req = Request(
        "https://github.com/users/xiaoyi24/contributions",
        headers={"User-Agent": "xiaoyi24-profile-calendar", "Accept-Language": "en-US"},
    )
    with urlopen(req, timeout=30) as response:
        html = response.read().decode()
    parser = CalendarParser()
    parser.feed(html)
    days = sorted((day, level, parser.counts[key]) for key, (day, level) in parser.days.items())
    if len(days) < 360 or (days[-1][0] - days[0][0]).days + 1 != len(days):
        raise ValueError("Incomplete GitHub contribution calendar")
    if any(level not in range(5) or (level == 0) != (count == 0) for _, level, count in days):
        raise ValueError("GitHub calendar counts disagree with activity levels")
    return days


if __name__ == "__main__":
    days = calendar_days()
    assets_dir = Path(__file__).resolve().parents[1] / "assets"
    assets_dir.joinpath("activity.svg").write_text(render(days, theme="light"), encoding="utf-8")
    assets_dir.joinpath("activity-light.svg").write_text(render(days, theme="light"), encoding="utf-8")
    assets_dir.joinpath("activity-dark.svg").write_text(render(days, theme="dark"), encoding="utf-8")
    assets_dir.joinpath("profile-microduck.svg").write_text(walk_svg(days, theme="light"), encoding="utf-8")
    assets_dir.joinpath("profile-microduck-light.svg").write_text(walk_svg(days, theme="light"), encoding="utf-8")
    assets_dir.joinpath("profile-microduck-dark.svg").write_text(walk_svg(days, theme="dark"), encoding="utf-8")
    assets_dir.joinpath("profile-microduck-still.svg").write_text(walk_svg(days, animated=False, theme="light"), encoding="utf-8")
    assets_dir.joinpath("profile-microduck-still-light.svg").write_text(walk_svg(days, animated=False, theme="light"), encoding="utf-8")
    assets_dir.joinpath("profile-microduck-still-dark.svg").write_text(walk_svg(days, animated=False, theme="dark"), encoding="utf-8")
