"""Render contest charts from public profiles. Keep each last good chart on outages."""
import json
from html import escape
from pathlib import Path

from profile_graphics import bar, panel
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ASSETS = Path("assets")


def fetch(url):
    req = Request(url, headers={"User-Agent": "AnkitRaj-GitHub-profile/1.0"})
    with urlopen(req, timeout=18) as response:
        return json.load(response)


def label(x, y, text, size=23, color="#f3f7ff", bold=False, align="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{align}" '
            f'font-weight="{700 if bold else 400}" fill="{color}">{escape(str(text))}</text>')


def card(title, content):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="600" height="366" viewBox="0 0 600 366">
<title>{escape(title)}</title>
{panel(600, 366)}
<g font-family="Arial, Helvetica, sans-serif">{content}</g></svg>
"""


def codeforces():
    root = "https://codeforces.com/api/"
    handle = "ankitraj803120"
    info = fetch(root + "user.info?handles=" + handle)["result"][0]
    ratings = [int(c["newRating"]) for c in fetch(root + "user.rating?handle=" + handle)["result"]]
    if info["handle"] != handle or len(ratings) < 2 or max(ratings) != info["maxRating"]:
        raise ValueError("Inconsistent rating history")
    mint = "#73efd0"
    s = label(32, 49, "Codeforces", 31, bold=True)
    s += label(568, 49, info["maxRank"].title(), 25, mint, True, "end")
    s += label(30, 126, f'{max(ratings):,}', 66, bold=True)
    s += label(211, 119, "peak rating", 25, "#b4c9df")
    low, high = min(ratings), max(ratings)
    for y in [159, 219, 279]:
        s += f'<path d="M34 {y}H566" stroke="#25425e" stroke-width="2"/>'
    points = [(34+532*i/(len(ratings)-1), 279-120*(r-low)/max(1,high-low))
              for i, r in enumerate(ratings)]
    line = "M" + " L".join(f"{x:.2f} {y:.2f}" for x,y in points)
    s += '<defs><linearGradient id="area" x2="0" y2="1"><stop stop-color="#45dfc1" stop-opacity=".4"/><stop offset="1" stop-color="#45dfc1" stop-opacity="0"/></linearGradient></defs>'
    s += f'<path d="{line} L566 289 H34 Z" fill="url(#area)"/>'
    s += f'<path d="{line}" transform="translate(0 7)" stroke="#061326" stroke-width="8" fill="none" stroke-linejoin="round"/>'
    s += f'<path d="{line}" stroke="{mint}" stroke-width="5" fill="none" stroke-linejoin="round"/>'
    s += f'<circle cx="566" cy="{points[-1][1]}" r="7" fill="{mint}"/>'
    s += label(32, 331, f"{len(ratings)} rated contests", 24, "#b4c9df")
    s += label(568, 331, f"Latest  {ratings[-1]:,}", 24, mint, True, "end")
    return card("Codeforces rating by contest", s)


def leetcode():
    q = 'query { userContestRanking(username:"smartwinner"){badge{name}} matchedUser(username:"smartwinner"){submitStatsGlobal{acSubmissionNum{difficulty count}}}}'
    data = fetch("https://leetcode.com/graphql?" + urlencode({"query": q}))["data"]
    badge = data["userContestRanking"]["badge"]["name"]
    rows = data["matchedUser"]["submitStatsGlobal"]["acSubmissionNum"]
    counts = {r["difficulty"]: int(r["count"]) for r in rows}
    total = counts["All"]
    if not total or sum(counts[k] for k in ("Easy","Medium","Hard")) != total:
        raise ValueError("Incomplete difficulty split")
    s = label(32, 49, "LeetCode", 31, bold=True)
    s += label(568, 49, badge, 25, "#ffca7b", True, "end")
    s += label(30, 126, f"{total:,}", 66, bold=True)
    s += label(211, 119, "problems solved", 25, "#b4c9df")
    for i, (name, color) in enumerate(zip(["Easy","Medium","Hard"],["#73efd0","#ffc574","#ff91a8"])):
        y = 183+i*64
        s += label(32,y+8,name,24,"#c7d9ed")
        s += f'<rect x="149" y="{y-11}" width="318" height="20" rx="10" fill="#223b56"/>'
        w = 318*counts[name]/max(counts[k] for k in ("Easy","Medium","Hard"))
        s += bar(149, y-11, w, 20, color, 10)
        s += label(568,y+9,counts[name],27,color,True,"end")
    return card("LeetCode problems solved by difficulty", s)


if __name__ == "__main__":
    for name, draw in [("codeforces",codeforces),("leetcode",leetcode)]:
        try:
            svg = draw()
        except Exception as exc:
            print(f"::warning::{name} unavailable ({type(exc).__name__}), retaining previous chart")
            continue
        (ASSETS / (name + ".svg")).write_text(svg, encoding="utf-8")
