"""Build profile graphics using only the public calendar and public repository metadata."""
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from html import escape
import json
import math
import os
import time
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from activity import calendar_days, label

USER = "xiaoyi24"
OUT = Path(__file__).resolve().parents[1] / "assets"
OCHRE, AMBER, BRONZE, CORAL, TEAL = "#966317", "#b15e10", "#89522c", "#b34f4a", "#427475"
PALETTE = (AMBER, OCHRE, BRONZE, CORAL, TEAL, "#968939")
MUTED = "#68553b"
PANEL = "#fff1cd"


def api(path: str, **params: str | int):
    headers = {"User-Agent": "xiaoyi24-profile", "Accept": "application/vnd.github+json"}
    # 仓库令牌只用于仓库数据，跨仓库的公开 Issue 和 PR 通过匿名搜索获取。
    if path != "search/issues" and (token := os.getenv("GITHUB_TOKEN")):
        headers["Authorization"] = f"Bearer {token}"
    req = Request(f"https://api.github.com/{path}?{urlencode(params)}", headers=headers)
    with urlopen(req, timeout=30) as response:
        return json.load(response)


def owned_repos() -> list[dict]:
    result = []
    page = 1
    while True:
        batch = api(f"users/{USER}/repos", type="owner", per_page=100, page=page)
        result.extend(repo for repo in batch if not repo["private"])
        if len(batch) < 100:
            return result
        page += 1


def search(path: str, query: str, page: int = 1, size: int = 100) -> dict:
    for attempt in range(3):
        data = api("search/" + path, q=query, per_page=size, page=page)
        if not data["incomplete_results"]:
            return data
        if attempt < 2:
            time.sleep(2 ** attempt)
    raise ValueError(f"Incomplete public search: {query}")


def public_commits(start: date, end: date) -> list[dict]:
    query = f"author:{USER} is:public author-date:{start}..{end}"
    first = search("commits", query)
    total = first["total_count"]
    if total > 1000:
        if start == end:
            raise ValueError("Daily results exceed the GitHub search limit")
        mid = start + (end - start) // 2
        return public_commits(start, mid) + public_commits(mid + timedelta(days=1), end)
    result = list(first["items"])
    for page in range(2, math.ceil(total / 100) + 1):
        result.extend(search("commits", query, page)["items"])
    if len(result) != total or any(item["repository"]["private"] for item in result):
        raise ValueError("Invalid public commit results")
    return result


def rect(x, y, w, h, color, r=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{color}"/>'


def save(name: str, width: int, height: int, title: str, shapes: list[str]):
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img"><title>{escape(title)}</title>',
           rect(0, 0, width, height, "#fffaec", 18), *shapes, "</svg>"]
    (OUT / f"{name}.svg").write_text("\n".join(svg) + "\n", encoding="utf-8")


def streaks(counts: list[int]) -> tuple[int, int]:
    run = longest = 0
    for count in counts:
        run = run + 1 if count else 0
        longest = max(longest, run)
    return run, longest


def overview(repos, counts, commit_count, end, issue_count, pr_count, joined):
    current, longest = streaks(counts)
    fields = [("Public repos", len(repos)), ("Stars received", sum(r["stargazers_count"] for r in repos)),
              ("Public PRs opened", pr_count), ("Public issues opened", issue_count)]
    shapes = [label(26, 41, "GitHub at a glance", 26, "#392c1b", 700),
              label(26, 70, f"@{USER}   /   Joined {joined:%b %Y}", 15, MUTED)]
    for i,(name,value) in enumerate(fields):
        y = 112 + 36*i
        shapes.extend([rect(29,y-12,8,8,PALETTE[i],2),label(48,y,name,17),label(295,y,value,20,PALETTE[i],700)])
    shapes += [rect(385,18,585,206,PANEL,14), label(407,50,"Contribution streaks",21,"#392c1b",700),
               label(407,76,f"365 days through {end:%b %d, %Y}",15,MUTED)]
    for i,(name,value,color) in enumerate([("Current streak",current,OCHRE),("Longest streak",longest,BRONZE),("Indexed commits",commit_count,AMBER)]):
        x=410+183*i
        shapes.extend([label(x,146,value,44,color,700),label(x,179,name,16),label(x,201,"days" if i<2 else "public, unique SHAs",13,MUTED)])
    save("profile-stats",990,244,"GitHub overview and contribution streaks",shapes)


def timeline(name, title, subtitle, values, captions, color):
    w,h=990,218
    x0,x1,y0,base=60,952,84,170
    maximum=max(1,max(values))
    pts=[(x0+i*(x1-x0)/(len(values)-1),base-(base-y0)*n/maximum) for i,n in enumerate(values)]
    coords=" ".join(f"{x:.2f},{y:.2f}" for x,y in pts)
    shapes=[label(24,34,title,23,"#392c1b",700),label(24,59,subtitle,15,MUTED)]
    for val in sorted({0,maximum//2,maximum}):
        y=base-(base-y0)*val/maximum
        shapes.extend([rect(x0,y,x1-x0,1,"#deceae"),label(22,y+4,val,13,MUTED)])
    shapes += [f'<polygon points="{x0},{base} {coords} {x1},{base}" fill="{color}" opacity=".18"/>',
               f'<polyline points="{coords}" fill="none" stroke="{color}" stroke-width="3" stroke-linejoin="round"/>']
    if name == "profile-month":
        # Keep the measured series visible; a moving highlight follows its actual points.
        shapes.extend([
            '<style>@keyframes trace{0%{stroke-dashoffset:12}85%,100%{stroke-dashoffset:-100}}'
            '.trace{display:none}@media(prefers-reduced-motion:no-preference){'
            '.trace{display:inline;animation:trace 9s linear infinite}}</style>',
            f'<polyline class="trace" points="{coords}" pathLength="100" fill="none" '
            'stroke="#7e4317" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="9 120"/>',
        ])
    for i,((x,y),n) in enumerate(zip(pts,values)):
        shapes.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3" fill="{color}"><title>{escape(captions[i])}: {n}</title></circle>')
        if len(values)<=13 or i in (0,5,10,15,20,25,30):
            shapes.append(label(x-15,195,captions[i],13,MUTED))
    save(name,w,h,title,shapes)


def donut(shapes, x, title, counter, unit, colors):
    shapes.extend([rect(x,12,310,244,PANEL,14),label(x+16,43,title,19,"#392c1b",700)])
    pairs=counter.most_common()
    if len(pairs)>5:
        pairs=pairs[:4]+[("Other",sum(n for _,n in pairs[4:]))]
    total=sum(n for _,n in pairs)
    cx,cy,r=x+83,137,49
    length=2*math.pi*r
    shapes.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#e3cd99" stroke-width="14"/>')
    pos=0
    for i,(lang,num) in enumerate(pairs):
        color = colors.get(lang, MUTED)
        arc=num*length/total
        shapes.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{color}" stroke-width="14" stroke-dasharray="{arc:.4f} {length-arc:.4f}" stroke-dashoffset="{-pos:.4f}" transform="rotate(-90 {cx} {cy})"><title>{escape(lang)}: {num}</title></circle>')
        y=94+24*i
        shapes.extend([rect(x+150,y-9,8,8,color,2),label(x+164,y,f"{lang} · {num}",14)])
        pos+=arc
    shapes.append(f'<text x="{cx}" y="{cy+8}" text-anchor="middle" fill="#392c1b" font-family="sans-serif" font-size="26" font-weight="bold">{total}</text>')
    shapes.append(label(x+16,231,unit,13,MUTED))


def languages(repo_langs, commit_langs, hours):
    shapes=[]
    colors = {name: PALETTE[i % len(PALETTE)] for i, name in enumerate(sorted(repo_langs.keys() | commit_langs.keys()))}
    donut(shapes,10,"Languages by repo",repo_langs,"Owned public repos · primary language", colors)
    donut(shapes,330,"Languages by commit",commit_langs,"Indexed commits · repo primary language", colors)
    shapes.extend([rect(650,12,330,244,PANEL,14),label(666,43,"Commit hours",19,"#392c1b",700),
                   label(666,67,"UTC+8 · author timestamps",14,MUTED)])
    peak=max(1,max(hours))
    for i,n in enumerate(hours):
        x=673+i*12
        height=102*n/peak
        shapes.append(f'<rect x="{x}" y="{184-height}" width="9" height="{height}" rx="2" fill="{OCHRE}"><title>{i:02}:00 · {n} commits</title></rect>')
        if i in (0,6,12,18,23):
            shapes.append(label(x-2,204,str(i).zfill(2),12,MUTED))
    shapes.extend([rect(673,184,286,1,"#b69462"),label(666,231,f"{sum(hours)} indexed commits · peak count: {max(hours)}",13,MUTED)])
    save("profile-languages",990,268,"Repository languages, commit languages and commit hours",shapes)


def main():
    days=calendar_days()[-365:]
    start,end=days[0][0],days[-1][0]
    repos=owned_repos()
    metadata={r["full_name"]:r for r in repos}
    hours=[0]*24
    commit_langs=Counter()
    commits=public_commits(start,end)
    # Prefer the upstream entry when GitHub indexes the same SHA in several repos.
    unique={}
    for item in sorted(commits,key=lambda item:(item["repository"]["fork"], item["repository"]["full_name"])):
        unique.setdefault(item["sha"],item)
    for item in unique.values():
        name=item["repository"]["full_name"]
        if name not in metadata:
            metadata[name]=api("repos/"+name)
        commit_langs[metadata[name]["language"] or "Unclassified"]+=1
        stamp=datetime.fromisoformat(item["commit"]["author"]["date"].replace("Z","+00:00"))
        hours[stamp.astimezone(timezone(timedelta(hours=8))).hour]+=1
    profile=api("users/"+USER)
    issue_count,pr_count=[search("issues",f"author:{USER} is:public is:{kind}",size=1)["total_count"] for kind in ("issue","pr")]
    overview(repos,[n for _,_,n in days],len(unique),end,issue_count,pr_count,date.fromisoformat(profile["created_at"][:10]))
    languages(Counter(r["language"] or "Unclassified" for r in repos),commit_langs,hours)
    months=Counter()
    for day,_,n in days:
        months[day.replace(day=1)]+=n
    timeline("profile-year","Contributions by month",f"Public profile calendar · {start:%b %d, %Y} – {end:%b %d, %Y} · edge months may be partial",
             list(months.values()),[d.strftime("%b %y") for d in months],OCHRE)
    recent=days[-31:]
    timeline("profile-month","The last 31 days",f"{sum(n for _,_,n in recent)} contributions · {recent[0][0]:%b %d} – {end:%b %d, %Y}",
             [n for _,_,n in recent],[d.strftime("%m/%d") for d,_,_ in recent],AMBER)


if __name__=="__main__":
    main()
