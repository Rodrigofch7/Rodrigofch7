"""Build the GitHub stats card for the profile README (light and dark SVG).

Runs daily in .github/workflows/stats.yml. Standard library only.
Data comes from the GitHub REST API (public repositories only):
  - commits authored in the last 12 months (commit search)
  - number of public repositories with code
  - language mix by file size, counting only source files: virtual environments,
    vendored libraries, generated-output folders, minified files and large generated
    files are skipped, because committed environments otherwise swamp the numbers.
    Notebooks count only the text of their code cells, not saved outputs.
"""
import base64
import datetime as dt
import json
import os
import re
import urllib.request
from pathlib import Path

USER = os.environ.get("GH_USER", "Rodrigofch7")
TOKEN = os.environ.get("GITHUB_TOKEN")
OUT = Path(__file__).resolve().parents[2] / "assets"
SKIP_REPOS = {USER}  # the profile repo holds no code

LANG = {"py": "Python", "r": "R", "sql": "SQL", "ipynb": "Jupyter", "js": "JavaScript",
        "ts": "TypeScript", "html": "HTML", "css": "CSS", "tex": "TeX", "sh": "Shell",
        "do": "Stata", "jl": "Julia"}
VENDORED = re.compile(r"(^|/)(\.?venv[^/]*|env|site-packages|node_modules|__pycache__|dist|build|vendor"
                      r"|outputs?|visuali[sz]ations|figures)(/|$)", re.I)  # environments and generated output
MAX_FILE = 300_000  # larger "source" files are generated data, bundles or notebook outputs

# Viridis steps, ordered for contrast on each background; text carries the names.
THEMES = {
    "light": dict(bg="#ffffff", border="#d0d7de", ink="#1f2328", ink2="#59636e",
                  bars=["#3b528b", "#21918c", "#5ec962", "#440154", "#fde725", "#8c96a0"]),
    "dark": dict(bg="#0d1117", border="#30363d", ink="#e6edf3", ink2="#9198a1",
                 bars=["#5ec962", "#21918c", "#fde725", "#3b528b", "#a5dbff", "#6e7681"]),
}


def api(path):
    req = urllib.request.Request("https://api.github.com" + path, headers={
        "Accept": "application/vnd.github+json", "User-Agent": f"{USER}-stats-card"})
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def notebook_code_size(repo, sha):
    """Bytes of code-cell source in a notebook (saved outputs are not code)."""
    try:
        blob = api(f"/repos/{USER}/{repo}/git/blobs/{sha}")
        nb = json.loads(base64.b64decode(blob["content"]))
    except (ValueError, KeyError):
        return 0
    return sum(len("".join(c.get("source", ""))) for c in nb.get("cells", []) if c.get("cell_type") == "code")


def collect():
    since = (dt.date.today() - dt.timedelta(days=365)).isoformat()
    commits = api(f"/search/commits?q=author:{USER}+author-date:%3E{since}&per_page=1")["total_count"]
    repos = [r for r in api(f"/users/{USER}/repos?per_page=100&type=owner")
             if not r["fork"] and not r["private"] and r["name"] not in SKIP_REPOS]
    sizes, with_code = {}, 0
    for r in repos:
        tree = api(f"/repos/{USER}/{r['name']}/git/trees/{r['default_branch']}?recursive=1").get("tree", [])
        found = False
        for e in tree:
            path, size = e["path"], e.get("size", 0)
            name = path.rsplit("/", 1)[-1].lower()
            if e["type"] != "blob" or VENDORED.search(path) or name.endswith(".min.js") or size > MAX_FILE:
                continue
            lang = LANG.get(name.rsplit(".", 1)[-1]) if "." in name else None
            if lang == "Jupyter":
                size = notebook_code_size(r["name"], e["sha"])
            if lang and size:
                sizes[lang] = sizes.get(lang, 0) + size
                found = True
        with_code += found
    return commits, with_code, sizes


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(theme, commits, n_repos, sizes):
    t = THEMES[theme]
    total = sum(sizes.values()) or 1
    top = sorted(sizes.items(), key=lambda kv: -kv[1])
    langs = top[:5]
    rest = sum(v for _, v in top[5:])
    if rest:
        langs.append(("Other", rest))
    W, H, x0, barw = 460, 172, 24, 412
    font = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
    desc = (f"{commits:,} commits in the last 12 months across {n_repos} public repositories. Languages: "
            + ", ".join(f"{k} {v / total:.0%}" for k, v in langs) + ".")
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">',
           f'<title id="t">GitHub activity for {USER}</title><desc id="d">{esc(desc)}</desc>',
           f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="8" fill="{t["bg"]}" stroke="{t["border"]}"/>',
           f'<g font-family="{font}">',
           f'<text x="{x0}" y="50" font-size="30" font-weight="600" fill="{t["ink"]}">{commits:,}</text>',
           f'<text x="{x0}" y="72" font-size="13" fill="{t["ink2"]}">commits in the last 12 months, across {n_repos} public repositories</text>',
           f'<text x="{x0}" y="104" font-size="12" font-weight="600" fill="{t["ink"]}">Languages</text>']
    x = x0
    for i, (k, v) in enumerate(langs):
        w = barw * v / total
        out.append(f'<rect x="{x:.1f}" y="112" width="{max(w - 2, 1):.1f}" height="8" rx="2" fill="{t["bars"][i]}"/>')
        x += w
    for i, (k, v) in enumerate(langs):
        cx, cy = x0 + (i % 3) * 140, 140 + (i // 3) * 18
        out.append(f'<rect x="{cx}" y="{cy - 9}" width="10" height="10" rx="2" fill="{t["bars"][i]}"/>')
        out.append(f'<text x="{cx + 16}" y="{cy}" font-size="12" fill="{t["ink"]}">{esc(k)} '
                   f'<tspan fill="{t["ink2"]}">{v / total:.0%}</tspan></text>')
    out.append("</g></svg>")
    return "\n".join(out) + "\n"


def main():
    commits, n_repos, sizes = collect()
    OUT.mkdir(exist_ok=True)
    for theme in THEMES:
        (OUT / f"github-stats-{theme}.svg").write_text(svg(theme, commits, n_repos, sizes), encoding="utf-8")
    print(commits, n_repos, {k: round(v / sum(sizes.values()), 3) for k, v in sizes.items()})


if __name__ == "__main__":
    main()
