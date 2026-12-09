"""Render the public GitHub contribution calendar used in the profile README."""
from datetime import date, timedelta
from html import escape
from html.parser import HTMLParser
from pathlib import Path
import re

from microduck_walk import walk_svg
from urllib.request import Request, urlopen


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


def label(x, y, value, size=15, color="#584730", weight=400):
    return f'<text x="{x}" y="{y}" fill="{color}" font-family="DejaVu Sans,Arial,sans-serif" font-weight="{weight}" font-size="{size}">{escape(str(value))}</text>'


def render(days):
    start, end = days[0][0], days[-1][0]
    sunday = start - timedelta(days=(start.weekday()+1) % 7)
    counts = [count for _, _, count in days]
    active = sum(n > 0 for n in counts)
    palette = ["#f0e3c4", "#f8d97a", "#edb632", "#ca871d", "#955913"]
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 336" role="img"><title>GitHub contributions for xiaoyi24</title>',
             '<rect width="1000" height="336" rx="20" fill="#fffaec"/>',
             label(28,35,"Contribution log",22,"#392c1b",700),
             label(656,33,f"{start:%b %d, %Y} – {end:%b %d, %Y}",16)]
    for i,(name,value,color) in enumerate([("Contributions",sum(counts),"#905017"),("Active days",active,"#775c18"),("Best day",max(counts),"#86572c")]):
        x=28+i*318
        parts += [f'<rect x="{x}" y="54" width="306" height="67" rx="10" fill="#fff1cd"/>',
                  label(x+15,98,value,33,color,700), label(x+108,94,name,17)]
    last_month = None
    for day, level, count in days:
        week = (day-sunday).days//7
        dow = (day.weekday()+1)%7
        x,y = 54+week*17,162+dow*17
        if day.day <= 7 and dow == 0 and last_month != day.month:
            parts.append(label(x,151,day.strftime("%b"),13))
            last_month = day.month
        parts.append(f'<rect x="{x}" y="{y}" width="14" height="14" rx="3" fill="{palette[level]}"><title>{day}: {count} contributions</title></rect>')
    for row,name in [(1,"M"),(3,"W"),(5,"F")]:
        parts.append(label(28,174+row*17,name,13))
    parts += [label(28,312,"GitHub public profile calendar",14),label(792,312,"Less",12)]
    for i,color in enumerate(palette):
        parts.append(f'<rect x="{830+i*17}" y="300" width="14" height="14" rx="3" fill="{color}"/>')
    parts += [label(921,312,"More",12),"</svg>"]
    return "\n".join(parts) + "\n"


def calendar_days() -> list[tuple[date, int, int]]:
    req = Request("https://github.com/users/xiaoyi24/contributions",headers={"User-Agent":"xiaoyi24-profile-calendar","Accept-Language":"en-US"})
    with urlopen(req, timeout=30) as response:
        html = response.read().decode()
    parser = CalendarParser()
    parser.feed(html)
    days = sorted((day, level, parser.counts[key]) for key,(day,level) in parser.days.items())
    if len(days) < 360 or (days[-1][0]-days[0][0]).days+1 != len(days):
        raise ValueError("Incomplete GitHub contribution calendar")
    if any(level not in range(5) or (level==0)!=(count==0) for _,level,count in days):
        raise ValueError("GitHub calendar counts disagree with activity levels")
    return days


if __name__ == "__main__":
    days = calendar_days()
    path = Path(__file__).resolve().parents[1] / "assets" / "activity.svg"
    path.write_text(render(days),encoding="utf-8")
    path.with_name("profile-microduck.svg").write_text(walk_svg(days), encoding="utf-8")
    path.with_name("profile-microduck-still.svg").write_text(walk_svg(days, animated=False), encoding="utf-8")
