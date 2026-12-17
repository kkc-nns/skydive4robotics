"""Refresh the bilingual tables, the figure and the offline explorer."""
import argparse
import datetime
import json
import re
from collections import Counter
from html import escape

from audit import DATA, ROOT, check, read, require

KINDS = {
    "trials": ("Recomputed records", "已复算记录"),
    "report": ("Reported runs", "作者报告的运行"),
    "interface": ("Simulation interfaces", "仿真接口"),
    "hardware": ("Hardware interfaces", "真机接口"),
    "context": ("Related work", "相关工作"),
}
CLOCKS = {
    "paused": ("Paused", "动作间暂停"), "continuous": ("Running", "持续推进"),
    "unknown": ("Unclear", "未确认"), "variable": ("Varies", "多种设置"),
    "replay": ("Replay", "回放"), "execution": ("Execution only", "仅执行"),
    "hardware": ("Hardware", "硬件"),
}
START, END = "<!-- catalog:start -->", "<!-- catalog:end -->"


def validate(rows):
    seen = set()
    for row in rows:
        repo = row["repo"]
        require(re.fullmatch(r"[\w.-]+/[\w.-]+", repo) and repo.lower() not in seen,
                f"Duplicate or invalid repository {repo}")
        seen.add(repo.lower())
        require(row["kind"] in KINDS and row["clock"] in CLOCKS, f"Bad category for {repo}")
        require(re.fullmatch("[a-f0-9]{40}", row["revision"]), f"Unpinned revision for {repo}")
        datetime.date.fromisoformat(row["checked"])
        for key in ("name", "platform", "control", "en", "zh"):
            require(row[key].strip() and not re.search(r"[\n\r|<>]", row[key]), f"Invalid {repo} {key}")
        for key in ("file", "timing"):
            if key in row:
                require(re.fullmatch(r"[\w./-]+(#[\w-]+)?", row[key])
                        and ".." not in row[key], f"Bad file link in {repo}")
    require(set(KINDS) == {row["kind"] for row in rows}, "Empty category")


def catalog(rows, lang):
    i = int(lang == "zh")
    lines = []
    for kind, title in KINDS.items():
        group = [r for r in rows if r["kind"] == kind]
        lines.extend([f'<a id="{kind}"></a>', "", f"### {title[i]} · {len(group)}", "",
                      ("| Project · source | Platform | Input · clock | What to check |",
                       "| 项目与出处 | 平台 | 操作与时钟 | 怎么解读 |")[i],
                      "|---|---|---|---|"])
        for r in group:
            base = "https://github.com/" + r["repo"]
            pinned = base + "/blob/" + r["revision"] + "/"
            url = base + ("/tree/Skydive" if r["name"] == "PyRUA-Skydive" else "")
            ref = f"[{r['name']}]({url})<br>[\u0060{r['revision'][:7]}\u0060]({pinned}{r['file']})"
            clock = CLOCKS[r["clock"]][i]
            if "timing" in r:
                clock = f"[{clock}]({pinned}{r['timing']})"
            lines.append(f"| {ref} | {r['platform']} | {r['control']}<br>{clock} | {r[lang]} |")
        lines.append("")
    return "\n".join(lines)


def update_readme(path, rows, lang):
    text = path.read_text(encoding="utf-8")
    require(text.count(START) == text.count(END) == 1, f"Missing table markers in {path}")
    intro, rest = text.split(START)
    suffix = rest.split(END)[1]
    return intro + START + "\n\n" + catalog(rows, lang) + "\n" + END + suffix


def chart(data):
    """A compact dot plot for GitHub, where the interactive lab cannot run."""
    rows = [r for r in data["lifts"] if r["mode"] == "JSON"]
    x = lambda value: 565 + (value - 85) * 24
    miss = next(r for r in rows if r["object"] == "scissors")
    parts = [f"""<svg xmlns="http://www.w3.org/2000/svg" width="1170" height="348" viewBox="0 0 1170 348" role="img" aria-labelledby="title desc">
<title id="title">RoboParty · six Skydive JSON trials</title>
<desc id="desc">The scissors missed the 100 mm target by {100 - miss['mm']:.3f} mm. Only the race car and alarm clock passed.</desc>
<rect width="1170" height="348" rx="15" fill="#f8f6ee"/>
<g font-family="Arial,Helvetica,sans-serif" fill="#142e40">
<rect width="6" height="24" x="38" y="37" rx="3" fill="#e66b2d"/>
<text x="56" y="56" font-size="17" letter-spacing="2" font-weight="bold">ROBODOJO   /   PICKUP</text>
<text x="36" y="145" font-size="66" font-family="Georgia,serif" font-weight="bold">{miss['mm']:.3f}<tspan font-size="31"> mm</tspan></text>
<text x="40" y="190" font-size="24">The scissors fell short</text>
<text x="40" y="224" font-size="24">by <tspan font-weight="bold" fill="#ad460e">{100 - miss['mm']:.3f} mm</tspan>.</text>
<path d="M40 263H346" stroke="#c7cec6"/>
<text x="40" y="303" font-size="18" fill="#516371">RoboParty  /  Skydive JSON</text>
<path d="M379 37V311" stroke="#c7cec6"/>
<rect x="{x(100)}" y="72" width="120" height="232" fill="#dceee5"/>
<text x="412" y="48" font-size="17" letter-spacing="1.6" font-weight="bold">FINAL LIFT   /   MM</text>
<text x="{x(100)}" y="48" font-size="17" text-anchor="middle" font-weight="bold" fill="#006e65">100 mm target</text>
<text x="1134" y="48" text-anchor="end" font-size="20" font-weight="bold" fill="#006e65">{sum(r['pass'] for r in rows)}/6 passed</text>"""]
    for t in (85, 90, 95, 100, 105):
        parts.append(f'<path d="M{x(t)} 72V305" stroke="#cad4cd"/>')
        parts.append(f'<text x="{x(t)}" y="328" text-anchor="middle" font-size="15" fill="#516371">{t}</text>')
    parts.append(f'<path d="M{x(100)} 70V306" stroke="#006e65" stroke-width="2" stroke-dasharray="5 4"/>')
    for j, row in enumerate(rows):
        y, pos = 91 + j * 39, x(row["mm"])
        parts.append(f'<text x="412" y="{y+6}" font-size="19">{escape(row["object"].capitalize())}</text>')
        parts.append(f'<path d="M565 {y}H1045" stroke="#cad4cd"/>')
        if row["pass"]:
            shape, color = f'<circle cx="{pos}" cy="{y}" r="8" fill="#006e65"', "#006e65"
        else:
            shape, color = f'<path d="M{pos} {y-10}l10 10-10 10-10-10Z" fill="#eb712c"', "#9a3d0e"
        parts.append(shape + ' stroke="#fff" stroke-width="2"/>')
        parts.append(f'<text x="1134" y="{y+6}" text-anchor="end" font-size="18" font-weight="bold" '
                     f'fill="{color}">{row["mm"]:.3f}</text>')
    return "\n".join(parts + ["</g></svg>\n"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail instead of writing stale files")
    args = parser.parse_args()
    rows = read(DATA / "projects.json")
    validate(rows)
    data = read(DATA / "trials.json")
    check(data)
    pinned = {f"https://github.com/{r['repo']}/blob/{r['revision']}" for r in rows if r['kind'] == 'trials'}
    require(pinned == {"/".join(u.split("/")[:7]) for u in data["sources"].values()},
            "Catalog and trial revisions differ")
    template = (ROOT / "tools/lab.html").read_text(encoding="utf-8")
    require(template.count("__LAB_DATA__") == 1, "Missing data slot")
    payload = json.dumps(dict(data, projects=rows), ensure_ascii=False, separators=(",", ":"))
    html = template.replace("__LAB_DATA__", payload.replace("<", r"\u003c"))
    outputs = {"lab.html": html, "assets/lifts.svg": chart(data)}
    for name, lang in [("README.md", "en"), ("README.zh-CN.md", "zh")]:
        outputs[name] = update_readme(ROOT / name, rows, lang)
    for name, text in outputs.items():
        path = ROOT / name
        if args.check:
            require(path.is_file() and path.read_text(encoding="utf-8") == text,
                    f"{name} is stale. Run python3 tools/build.py")
        else:
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_text(text, encoding="utf-8")
    print(f"{len(rows)} projects", dict(Counter(r["kind"] for r in rows)))


if __name__ == "__main__":
    main()
