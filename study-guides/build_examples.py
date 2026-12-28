#!/usr/bin/env python3
"""Add draw-on-screen worked Examples to study-guide subject pages.

Standing rule (Brian, 2026-12-27): every redo batch of practice-problem
videos also adds Examples 1,2,3... to that subject's study guide page,
numbered to match the video numbers. Final frame + problem + answer +
video/playlist link per example.

Future batch workflow:
1. Build videos with a manifest.json (n/position, slug, title, answer,
   narration[0]=problem) and <slug>-final.jpg beside each mp4.
2. Add/extend the subject entry in SUBJECTS below (manifest paths,
   guide slug, playlist, known video URLs).
3. Run: python3 build_examples.py   (idempotent; replaces the marked
   Examples section, copies final frames into site/images/examples/)
4. Verify locally, then deploy site/ via the normal Netlify route
   (README-DEPLOY.md); check credits first, batch deploys.

Rules preserved: all free, no email/sign-up, no prices, teacher PIN
never printed ("contact Math For All for the teacher PIN"), Amazon
Rainforest nature theme only, no hidden keywords.
"""
import html, json, os, re, shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ROOT, "site")
HOME = os.path.expanduser("~")

TRIG_VIDEOS = {
    1: "https://youtu.be/FfS29v4tYKU", 2: "https://youtu.be/azfa8fZI8aw",
    3: "https://youtu.be/7CUSNid_32Y", 4: "https://youtu.be/wZFA3vCqA10",
    5: "https://youtu.be/-EAeYc68eMc", 6: "https://youtu.be/LlfOStA9plI",
    7: "https://youtu.be/-qsG2YPv54E", 8: "https://youtu.be/lf0aDMmnfgo",
    11: "https://youtu.be/PaA2bYXfHAk",
    # 9,10,12-30: fixed versions upload on resume; playlist link used
    # until individual URLs are recorded here.
}

SUBJECTS = [
    dict(key="trig", guide="pre-calculus-trig", label="Trigonometry",
         manifests=[f"{HOME}/workspace/your_files/trig-draw-on-screen/batch{i}/manifest.json" for i in (1, 2, 3)],
         playlist="https://www.youtube.com/playlist?list=PLUEPBi9fXDyk",
         playlist_name="Trig Practice Problems — Drawn Step by Step",
         videos=TRIG_VIDEOS),
    dict(key="statistics", guide="statistics", label="Statistics",
         manifests=[f"{HOME}/workspace/your_files/statistics-draw-on-screen/manifest.json"],
         playlist="https://www.youtube.com/playlist?list=PLKEvjHquXLl4",
         playlist_name="Statistics Shorts",
         videos={},
         problem_source=f"{HOME}/workspace/your_files/statistics-draw-on-screen/build_statistics.py"),
]

def stats_problems(path):
    """slug -> problem lines, parsed from builder V(...) calls."""
    src = open(path).read()
    out = {}
    for m in re.finditer(r'V\("([^"]+)","[^"]+",\d+,\[(.*?)\],\(', src, re.S):
        lines = re.findall(r'"([^"]*)"', m.group(2))
        out[m.group(1)] = " ".join(lines)
    return out

def load_examples(subj):
    probs = stats_problems(subj["problem_source"]) if subj.get("problem_source") else {}
    items = []
    for mp in subj["manifests"]:
        for e in json.load(open(mp)):
            n = e.get("n", e.get("position"))
            problem = (e.get("narration") or [probs.get(e["slug"], "")])[0]
            final = os.path.join(os.path.dirname(e["file"]), e["slug"] + "-final.jpg")
            assert os.path.exists(final), final
            items.append(dict(n=n, slug=e["slug"], title=e["title"],
                              answer=e["answer"], problem=problem, final=final,
                              video=subj["videos"].get(n)))
    items.sort(key=lambda x: x["n"])
    return items

def section_html(subj, items):
    cards = []
    for e in items:
        img = f"/images/examples/{subj['key']}/{e['slug']}-final.jpg"
        link = (f'<a href="{e["video"]}">Watch Example {e["n"]} drawn step by step</a>'
                if e["video"] else
                f'<a href="{subj["playlist"]}">Watch in the {html.escape(subj["playlist_name"])} playlist</a>')
        cards.append(
            f'<article class="example-card" id="example-{e["n"]}">'
            f'<h3>Example {e["n"]}: {html.escape(e["title"])}</h3>'
            f'<p class="example-problem">{html.escape(e["problem"])}</p>'
            f'<a href="{img}"><img src="{img}" loading="lazy" '
            f'alt="Example {e["n"]} {html.escape(e["title"])} — drawn step by step, final frame"></a>'
            f'<p class="example-answer"><b>Answer:</b> {html.escape(e["answer"])}</p>'
            f'<p>{link}</p></article>')
    return ('<!-- EXAMPLES:START (build_examples.py; do not hand-edit) -->'
            f'<section class="examples"><h2>{html.escape(subj["label"])} worked examples, drawn step by step</h2>'
            f'<p>Examples {items[0]["n"]}–{items[-1]["n"]} supplement this study guide: each problem is '
            'drawn to scale on graph paper in its practice video, and the final frame is shown here. '
            f'All free — watch the <a href="{subj["playlist"]}">{html.escape(subj["playlist_name"])} playlist</a>. '
            'New examples are added here as each practice batch is redone.</p>'
            '<div class="examples-grid">' + "".join(cards) + '</div></section>'
            '<!-- EXAMPLES:END -->')

CSS = """
/* worked examples (build_examples.py, Brian 2026-12-27) */
.examples-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:1.2rem}
.example-card{background:#fff;border:1px solid #dceadd;border-radius:18px;padding:1rem;box-shadow:0 6px 22px #0b3d2a14}
.example-card h3{margin:.1rem 0 .5rem;color:var(--deep)}
.example-card img{width:100%;height:auto;border:1px solid #cfe3d3;border-radius:10px;display:block}
.example-problem{color:#3c5546;margin:.2rem 0 .7rem}
.example-answer{margin:.7rem 0 .2rem}
@media(max-width:640px){.examples-grid{grid-template-columns:1fr}}
"""

def main():
    registry = {}
    for subj in SUBJECTS:
        items = load_examples(subj)
        dest = os.path.join(SITE, "images", "examples", subj["key"])
        os.makedirs(dest, exist_ok=True)
        for e in items:
            shutil.copyfile(e["final"], os.path.join(dest, e["slug"] + "-final.jpg"))
        page = os.path.join(SITE, "guides", subj["guide"], "index.html")
        src = open(page).read()
        sec = section_html(subj, items)
        if "<!-- EXAMPLES:START" in src:
            src = re.sub(r"<!-- EXAMPLES:START.*?<!-- EXAMPLES:END -->", sec, src, flags=re.S)
        else:
            anchor = '<div class="callout">'
            assert anchor in src, page
            src = src.replace(anchor, sec + anchor, 1)
        open(page, "w").write(src)
        registry[subj["key"]] = [dict(n=e["n"], slug=e["slug"], title=e["title"],
                                      answer=e["answer"], video=e["video"]) for e in items]
        print(subj["key"], len(items), "examples", items[0]["n"], "-", items[-1]["n"], "->", page)
    css = os.path.join(SITE, "assets", "style.css")
    s = open(css).read()
    if "worked examples (build_examples.py" not in s:
        open(css, "a").write(CSS)
    json.dump(registry, open(os.path.join(ROOT, "examples-registry.json"), "w"), indent=1)
    print("registry:", os.path.join(ROOT, "examples-registry.json"))

if __name__ == "__main__":
    main()
