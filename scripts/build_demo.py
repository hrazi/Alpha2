#!/usr/bin/env python3
"""Build the public GitHub Pages demo from design/reference/.

Copies the three finalized reference pages into _site/ and injects a guided
tour panel so visitors can walk landing -> deal workspace -> IC memo.
"""
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "design" / "reference"
OUT = ROOT / "_site"
REPO = "https://github.com/hrazi/Alpha2"

PAGES = [
    {
        "src": "finalized-landing-page.html",
        "out": "index.html",
        "title": "Meet Ledgerline",
        "hint": "Citation-first IC memos for PE and VC. Every number links to its source. Hit <b>Next</b> to open a live deal.",
    },
    {
        "src": "finalized-deal-workspace.html",
        "out": "workspace.html",
        "title": "Ask the data room",
        "hint": "Answers cite the exact page or cell. Amber marks claims with no source yet. Try the Ask box, then scan the information gaps.",
    },
    {
        "src": "finalized-memo-editor.html",
        "out": "memo.html",
        "title": "Draft the IC memo",
        "hint": "Each numbered citation has its source in the margin. Amber claims are unverified. All text is editable and reflows live.",
    },
]

TOUR_CSS = """
<style id="demo-tour-css">
.dt{position:fixed;z-index:9999;right:24px;bottom:48px;width:360px;max-width:calc(100vw - 32px);box-sizing:border-box;
background:var(--dt-bg,#fff);color:var(--dt-ink,#0F172A);border:1px solid #E4E4E0;border-left:3px solid #0F5D4C;
border-radius:8px;padding:16px;font:14px/1.45 Inter,system-ui,sans-serif;box-shadow:0 1px 2px rgb(15 23 42/.06),0 8px 24px rgb(15 23 42/.08)}
.dt[hidden]{display:none}
.dt-k{font-size:11px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#8A6A3A;margin:0 0 4px}
.dt-t{font-size:16px;font-weight:600;margin:0 0 6px;line-height:1.3}
.dt-h{margin:0 0 12px;color:#334155}
.dt-r{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.dt-d{display:flex;gap:4px;margin-right:auto}
.dt-d i{width:18px;height:3px;border-radius:2px;background:#E4E4E0}.dt-d i.on{background:#0F5D4C}
.dt a.b{display:inline-flex;align-items:center;min-height:36px;padding:0 12px;border-radius:6px;font:600 13px Inter,system-ui,sans-serif;text-decoration:none;border:1px solid #E4E4E0;background:#fff;color:#0F172A}
.dt a.p{background:#0F5D4C;border-color:#0F5D4C;color:#fff}.dt a.p:hover{background:#0B4A3C}
.dt .x{position:absolute;top:6px;right:6px;width:32px;height:32px;border:0;background:none;color:#64748B;font-size:18px;cursor:pointer;border-radius:6px}
.dt :focus-visible,.dt-o:focus-visible{outline:2px solid #0F5D4C;outline-offset:2px}
.dt-f{margin:10px 0 0;font-size:12px;color:#6B7280}.dt-f a{color:#0F5D4C}
.dt-o{position:fixed;z-index:9999;right:24px;bottom:48px;min-height:36px;padding:0 14px;border-radius:999px;border:1px solid #0F5D4C;background:#0F5D4C;color:#fff;font:600 13px Inter,system-ui,sans-serif;cursor:pointer}
.dt-o[hidden]{display:none}
@media (prefers-color-scheme:dark){.dt{--dt-bg:#131C19;--dt-ink:#E8EEEC;border-color:#24312D;border-left-color:#3FAF8F}
.dt-h{color:#CFD8D5}.dt a.b{background:#131C19;color:#E8EEEC;border-color:#24312D}
.dt a.p{background:#3FAF8F;border-color:#3FAF8F;color:#07110E}.dt-f a{color:#3FAF8F}.dt-k{color:#DCC193}}
@media (max-width:600px){.dt{left:16px;right:16px;bottom:16px;width:auto;max-width:none}.dt-o{right:16px;bottom:16px}}
</style>
"""


def tour_html(i: int) -> str:
    p = PAGES[i]
    n = len(PAGES)
    dots = "".join(f'<i class="{"on" if j <= i else ""}"></i>' for j in range(n))
    back = f'<a class="b" href="{PAGES[i-1]["out"]}">Back</a>' if i > 0 else ""
    nxt = (
        f'<a class="b p" href="{PAGES[i+1]["out"]}">Next: {PAGES[i+1]["title"]} &rarr;</a>'
        if i < n - 1
        else f'<a class="b p" href="{REPO}">View on GitHub &rarr;</a>'
    )
    return f"""
<aside class="dt" id="demo-tour" role="complementary" aria-labelledby="dt-title">
  <button class="x" type="button" aria-label="Hide tour" data-dt-close>&times;</button>
  <p class="dt-k">Demo tour &middot; Step {i+1} of {n}</p>
  <h2 class="dt-t" id="dt-title">{p["title"]}</h2>
  <p class="dt-h">{p["hint"]}</p>
  <div class="dt-r"><span class="dt-d" aria-hidden="true">{dots}</span>{back}{nxt}</div>
  <p class="dt-f">Interactive prototype. Companies, figures and customers are illustrative. <a href="{REPO}">Source</a></p>
</aside>
<button class="dt-o" type="button" id="demo-tour-open" hidden>Show tour</button>
<script>
(function(){{var t=document.getElementById('demo-tour'),o=document.getElementById('demo-tour-open');
function set(h){{t.hidden=h;o.hidden=!h;try{{sessionStorage.setItem('ll-tour-hidden',h?'1':'')}}catch(e){{}}}}
try{{if(sessionStorage.getItem('ll-tour-hidden'))set(true)}}catch(e){{}}
t.querySelector('[data-dt-close]').addEventListener('click',function(){{set(true);o.focus()}});
o.addEventListener('click',function(){{set(false)}});
document.addEventListener('keydown',function(e){{if(e.key==='Escape'&&!t.hidden)set(true)}});}})();
</script>
"""


def main() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    for i, p in enumerate(PAGES):
        html = (SRC / p["src"]).read_text(encoding="utf-8")
        if p["out"] == "index.html":
            html = html.replace('href="#demo"', 'href="workspace.html"')
        html = html.replace("</head>", TOUR_CSS + "</head>", 1)
        html = html.replace("</body>", tour_html(i) + "</body>", 1)
        (OUT / p["out"]).write_text(html, encoding="utf-8")
    (OUT / ".nojekyll").write_text("")
    print(f"Built {len(PAGES)} pages into {OUT}")


if __name__ == "__main__":
    main()
