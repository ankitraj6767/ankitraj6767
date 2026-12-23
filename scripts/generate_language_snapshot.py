"""Refresh public project activity and language bytes. Run from the repo root."""
import json
import os
import time
from collections import Counter
from html import escape
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

OWNER = "ankitraj6767"
PRIVATE_COUNT = 40  # Aggregate only, checked 2026-12-23. No private access required.
DISPLAY_NAMES = {
    "Eduverse": "Eduverse",
    "novamart": "NovaMart",
    "bitesbox": "Bites Box",
    "non-veg-junction": "NonVeg Junction",
    "ShopHub": "ShopHub",
    "ledgerpro": "LedgerPro",
    "nexora": "Nexora",
    "restaurant": "Savoria",
    "translator": "Real-time Translator",
    "weatherApplication": "ForecastX",
    "Sai-enterprise": "Sai Enterprises",
    "ankitraj_portfolio": "Engineering portfolio",
    "partofspeech": "Parts of Speech"
}
ASSETS = Path("assets")
DATA = ASSETS / "language-snapshot.json"


def get(path):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-dashboard"}
    if os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    for attempt in range(3):
        try:
            with urlopen(Request("https://api.github.com/" + path, headers=headers), timeout=25) as response:
                return json.load(response)
        except (HTTPError, URLError, TimeoutError) as exc:
            if attempt == 2 or getattr(exc, "code", 500) not in (429, 500, 502, 503, 504):
                raise
            time.sleep(2 ** (attempt + 1))


def collect():
    old = json.loads(DATA.read_text()).get("projects", {}) if DATA.exists() else {}
    result = {}
    public = set()
    for page in range(1, 101):
        repos = get(f"users/{OWNER}/repos?type=owner&per_page=100&page={page}")
        for repo in repos:
            key = repo["name"]
            if repo["private"] or repo["owner"]["login"] != OWNER:
                continue
            public.add(key)
            if key == OWNER or repo["fork"] or not repo["pushed_at"]:
                continue
            pushed = repo["pushed_at"]
            cached = old.get(key, {})
            # A second sample after a push allows GitHub's language indexing to settle.
            if cached.get("push") == pushed and cached.get("settled"):
                languages = cached["languages"]
            else:
                languages = get(f"repos/{OWNER}/{key}/languages")
            if any(type(v) is not int or v < 0 for v in languages.values()):
                raise ValueError(f"Missing language data for {key}")
            result[key] = dict(push=pushed, languages=languages, settled=cached.get("push") == pushed)
        if len(repos) < 100:
            break
    if not result:
        raise ValueError("No eligible public projects")
    return sorted(public, key=str.lower), dict(sorted(result.items(), key=lambda pair: pair[1]["push"], reverse=True))


def render(public, projects):
    totals = Counter()
    for item in projects.values():
        totals.update(item["languages"])
    top = totals.most_common(5)
    rest = sum(totals.values()) - sum(n for _, n in top)
    if rest:
        top.append(("Other", rest))
    colors = ["#71f0d0", "#7fb2ff", "#bbabff", "#ffb875", "#ff98b4", "#8296af"]
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="400" viewBox="0 0 900 400">',
             '<title>Repository totals, recent public pushes and public language shares</title>',
             '<rect width="900" height="400" rx="18" fill="#0c1c30"/>',
             '<g font-family="Arial,Helvetica,sans-serif" fill="#eef6ff">']

    def label(x, y, value, color="#eef6ff", size=22, anchor="start"):
        parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" font-size="{size}">{escape(str(value))}</text>')

    for i, (number, caption, color) in enumerate([
            (len(public) + PRIVATE_COUNT, "repositories", "#71f0d0"),
            (len(public), "public", "#88b6ff"),
            (PRIVATE_COUNT, "private", "#c2afff")]):
        x = 32 + i * 284
        label(x, 59, number, color, 44)
        label(x + 69, 56, caption, "#e4edff", 25)
    parts.append('<path d="M32 86H868" stroke="#304660"/><g transform="translate(0 92)">')
    label(32, 43, "Latest public pushes", "#71f0d0", 25)
    label(868, 43, "UTC", "#9eb6d4", 19, "end")
    for i, (key, item) in enumerate(list(projects.items())[:3]):
        x = 32 + i * 284
        name = DISPLAY_NAMES.get(key, key)
        label(x, 89, name if len(name) <= 20 else name[:18] + "…", size=20)
        label(x, 119, item["push"][:10], "#abc4e1", 20)
    x = 32
    for i, (name, count) in enumerate(top):
        share = count / sum(totals.values())
        width = share * 836
        color = colors[i]
        parts.append(f'<rect x="{x:.2f}" y="150" width="{width:.2f}" height="14" fill="{color}"/>')
        x += width
        col, y = 32 + (i % 3) * 284, 216 + (i // 3) * 51
        parts.append(f'<circle cx="{col+7}" cy="{y-7}" r="7" fill="{color}"/>')
        label(col+26, y, name, size=21)
        label(col+239, y, f"{share:.1%}", color, 21, "end")
    return "\n".join(parts + ["</g></g></svg>",""])


def update(public, projects):
    ASSETS.mkdir(exist_ok=True)
    svg = render(public, projects)
    (ASSETS / "language-snapshot.svg").write_text(svg, encoding="utf-8")
    DATA.write_text(json.dumps({"public": public, "private_count": PRIVATE_COUNT, "projects": projects}, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    update(*collect())
