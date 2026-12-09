#!/usr/bin/env python3
"""Build the public GitHub Pages demo into _site/.

Sources:
  design/reference/finalized-*.html  the three finalized screens (tour steps)
  demo/app/*.html                    app page fragments, wrapped in the app chrome
  demo/site/*.html                   marketing page fragments, wrapped in the landing chrome

Fragment format: optional `<!-- key: value -->` meta lines at the top
(title, nav, crumb, actions, hint, label), then any <style>, one <main>, and
optional <script>. The chrome (head, tokens, sidebar/header, footer, Pretext)
is lifted from the finalized pages so every page matches the design system.
"""
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "design" / "reference"
APP = ROOT / "demo" / "app"
SITE = ROOT / "demo" / "site"
OUT = ROOT / "_site"
REPO = "https://github.com/hrazi/Ledgerline"

TOUR = [
    ("index.html", "Meet Ledgerline",
     "Citation-first IC memos for PE and VC. Every number links to its source. Hit <b>Next</b> to open a live deal."),
    ("workspace.html", "Ask the data room",
     "Answers cite the exact page or cell. Amber marks claims with no source yet. Try the Ask box, then scan the information gaps."),
    ("memo.html", "Draft the IC memo",
     "Each numbered citation has its source in the margin. Amber claims are unverified. All text is editable and reflows live."),
]

APP_HREFS = {
    "home": "home.html", "deals": "deals.html", "memos": "memos.html",
    "ask": "workspace.html", "gaps": "gaps.html", "audit": "audit.html",
    "kestrel": "workspace.html", "heron": "deal.html?d=heron",
    "osprey": "deal.html?d=osprey", "lark": "deal.html?d=lark",
}

MEMO_HREFS = [  # every href="#" in the memo editor, in document order
    "home.html", "deals.html", "workspace.html",
    "home.html", "deals.html", "memos.html", "workspace.html", "gaps.html", "audit.html",
    "workspace.html", "deal.html?d=heron", "deal.html?d=osprey", "deal.html?d=lark",
    "source.html?doc=CIM.pdf&amp;p=14", "memo-history.html",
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

TOUR_JS = """
<script>
(function(){var t=document.getElementById('demo-tour'),o=document.getElementById('demo-tour-open');
function set(h){t.hidden=h;o.hidden=!h;try{sessionStorage.setItem('ll-tour-hidden',h?'1':'')}catch(e){}}
try{if(sessionStorage.getItem('ll-tour-hidden'))set(true)}catch(e){}
var step=t.getAttribute('data-step');
try{if(step)sessionStorage.setItem('ll-tour-step',step);
var r=t.querySelector('[data-resume]');if(r){r.href=sessionStorage.getItem('ll-tour-step')||'index.html'}}catch(e){}
t.querySelector('[data-dt-close]').addEventListener('click',function(){set(true);o.focus()});
o.addEventListener('click',function(){set(false)});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!t.hidden)set(true)});})();
</script>
"""

FOOTNOTE = f'<p class="dt-f">Interactive prototype. Companies, figures and customers are illustrative. <a href="{REPO}">Source</a></p>'


def tour_panel(i: int) -> str:
    out, title, hint = TOUR[i]
    n = len(TOUR)
    dots = "".join(f'<i class="{"on" if j <= i else ""}"></i>' for j in range(n))
    back = f'<a class="b" href="{TOUR[i-1][0]}">Back</a>' if i else ""
    nxt = (f'<a class="b p" href="{TOUR[i+1][0]}">Next: {TOUR[i+1][1]} &rarr;</a>' if i < n - 1
           else '<a class="b p" href="home.html">Explore the app &rarr;</a>')
    return f"""
<aside class="dt" id="demo-tour" data-step="{out}" role="complementary" aria-labelledby="dt-title">
  <button class="x" type="button" aria-label="Hide tour" data-dt-close>&times;</button>
  <p class="dt-k">Demo tour &middot; Step {i+1} of {n}</p>
  <h2 class="dt-t" id="dt-title">{title}</h2>
  <p class="dt-h">{hint}</p>
  <div class="dt-r"><span class="dt-d" aria-hidden="true">{dots}</span>{back}{nxt}</div>
  {FOOTNOTE}
</aside>
<button class="dt-o" type="button" id="demo-tour-open" hidden>Show tour</button>
""" + TOUR_JS


def explore_panel(label: str, hint: str) -> str:
    return f"""
<aside class="dt" id="demo-tour" role="complementary" aria-labelledby="dt-title">
  <button class="x" type="button" aria-label="Hide demo panel" data-dt-close>&times;</button>
  <p class="dt-k">Demo &middot; Exploring</p>
  <h2 class="dt-t" id="dt-title">{label}</h2>
  <p class="dt-h">{hint}</p>
  <div class="dt-r"><a class="b" href="index.html">Start over</a><a class="b p" data-resume href="index.html">Resume tour &rarr;</a></div>
  {FOOTNOTE}
</aside>
<button class="dt-o" type="button" id="demo-tour-open" hidden>Show demo panel</button>
""" + TOUR_JS


def inject(html: str, panel: str) -> str:
    html = html.replace("</head>", TOUR_CSS + "</head>", 1)
    return html.replace("</body>", panel + "</body>", 1)


def parse_fragment(path: pathlib.Path):
    text = path.read_text(encoding="utf-8")
    meta = {}
    while True:
        m = re.match(r"\s*<!--\s*([a-z]+):\s*(.*?)\s*-->", text, re.S)
        if not m:
            break
        meta[m.group(1)] = m.group(2)
        text = text[m.end():]
    if "<main" not in text:
        sys.exit(f"{path}: fragment needs a <main> element")
    return meta, text.strip()


def set_title(html: str, title: str) -> str:
    return re.sub(r"<title>.*?</title>", f"<title>{title}</title>", html, count=1, flags=re.S)


def map_app_hrefs(html: str) -> str:
    for k, v in APP_HREFS.items():
        html = html.replace(f'href="#{k}"', f'href="{v}"')
    return html


def map_landing_hrefs(html: str) -> str:
    html = html.replace('href="#signin"', 'href="signin.html"')
    html = html.replace('href="#demo">Pricing<', 'href="pricing.html">Pricing<')
    html = re.sub(r'href="#security">(Security brief|Read the security brief)', r'href="security.html">\1', html)
    html = html.replace('href="#security">Subprocessors', 'href="security.html#subprocessors">Subprocessors')
    html = html.replace('href="#security">Data retention', 'href="security.html#retention">Data retention')
    html = html.replace('href="#demo"', 'href="request-demo.html"')
    html = re.sub(r'href="mailto:[^"]*"', 'href="request-demo.html"', html)
    return html


def build_workspace(src: str) -> str:
    html = map_app_hrefs(src)
    html = re.sub(r'<button class="btn primary" type="button">(<span class="long">Generate IC memo.*?)</button>',
                  r'<a class="btn primary" href="memo.html">\1</a>', html, count=1, flags=re.S)
    html = re.sub(r'<button([^>]*class="[^"]*reqbtn[^"]*"[^>]*)>(.*?)</button>',
                  lambda m: '<a' + m.group(1).replace(' type="button"', '') + ' href="gaps.html#request">' + m.group(2) + '</a>',
                  html, count=1, flags=re.S)
    return html


def build_memo(src: str) -> str:
    parts = src.split('href="#"')
    if len(parts) - 1 != len(MEMO_HREFS):
        sys.exit(f"memo editor: expected {len(MEMO_HREFS)} href=\"#\", found {len(parts) - 1}")
    out = parts[0]
    for href, rest in zip(MEMO_HREFS, parts[1:]):
        out += f'href="{href}"' + rest
    return out


APP_SHELL_CSS = """
<style id="demo-shell-css">
@media (min-width:1280px) and (min-height:760px){body.pg .main{height:auto;min-height:100vh}}
@media (min-width:821px){body.pg .side{position:sticky;top:0;height:100vh;align-self:flex-start}}
body.pg main.wrap{flex:1 0 auto}
</style>
"""

APP_SHELL_JS = """
<script>
(function(){var b=document.getElementById('menu-btn'),s=document.getElementById('scrim');if(!b)return;
function set(o){document.body.classList.toggle('nav-open',o);b.setAttribute('aria-expanded',String(o));if(o){var a=document.querySelector('#sidebar a');a&&a.focus()}}
b.addEventListener('click',function(){set(!document.body.classList.contains('nav-open'))});
s&&s.addEventListener('click',function(){set(false)});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&document.body.classList.contains('nav-open')){set(false);b.focus()}});})();
</script>
"""

DEFAULT_ACTIONS = ('<button class="btn ghost" type="button">Invite</button>'
                   '<a class="btn primary" href="memo.html"><span class="long">Open IC memo</span>'
                   '<span class="short" aria-hidden="true">Memo</span></a>')


def app_chrome(ws: str):
    head = ws[:ws.index("</head>")]
    body_start = ws.index("<body")
    top = ws[body_start:ws.index("<main")]
    scripts = re.findall(r"<script>.*?</script>", ws, re.S)
    pretext = next(s for s in scripts if "pretext" in s[:200])
    return head, top, pretext


def build_app_page(chrome, meta, frag):
    head, top, pretext = chrome
    nav = meta.get("nav", "")
    top = map_app_hrefs(top)
    top = top.replace('<body>', '<body class="pg">', 1)
    top = top.replace('href="#workspace"', 'href="#main"')
    top = top.replace(' aria-current="page"', '').replace(' aria-current="true"', '')
    if nav in APP_HREFS:
        href = APP_HREFS[nav]
        top = re.sub(rf'(<a class="(?:nav|deal)" href="{re.escape(href)}")', r'\1 aria-current="page"', top, count=1)
    crumb = meta.get("crumb", f'<li><span aria-current="page">{meta.get("label", "")}</span></li>')
    actions = meta.get("actions", DEFAULT_ACTIONS)
    top = re.sub(r'<nav class="crumb".*?</header>',
                 f'<nav class="crumb" aria-label="Breadcrumb"><ol>{crumb}</ol></nav>'
                 '<button class="cmd" type="button" aria-label="Ask or jump to anything" aria-keyshortcuts="Meta+K">'
                 '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke-width="2" aria-hidden="true">'
                 '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>'
                 '<span class="cmdtx">Ask or jump to anything…</span><kbd class="kbd">⌘K</kbd></button>'
                 f'{actions}\n  </header>\n', top, count=1, flags=re.S)
    if 'id="main"' not in frag:
        sys.exit("app fragment <main> needs id=\"main\"")
    html = (set_title(head, meta.get("title", "Ledgerline")) + APP_SHELL_CSS + "</head>\n"
            + top + "  " + frag + "\n</div>\n" + pretext + APP_SHELL_JS + "</body>\n</html>\n")
    return html


SITE_SHELL_JS = """
<script>
(function(){var b=document.querySelector('.menu-btn'),m=document.getElementById('mnav');if(!b||!m)return;
function set(o){b.setAttribute('aria-expanded',String(o));b.setAttribute('aria-label',o?'Close menu':'Open menu');m.hidden=!o}
b.addEventListener('click',function(){set(m.hidden)});
m.addEventListener('click',function(e){if(e.target.closest('a'))set(false)});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!m.hidden){set(false);b.focus()}});})();
</script>
"""


def site_chrome(landing: str):
    landing = map_landing_hrefs(landing)
    head = landing[:landing.index("</head>")]
    pre = landing[landing.index("<body"):landing.index("<header")]
    header = landing[landing.index("<header"):landing.index("</header>") + 9]
    footer = landing[landing.index("<footer"):landing.index("</footer>") + 9]
    scripts = re.findall(r"<script>.*?</script>", landing, re.S)
    pretext = next(s for s in scripts if "pretext" in s[:200])
    relink = lambda h: re.sub(r'href="#(?!main")([a-z-]+)"', r'href="index.html#\1"', h)
    return head, pre, relink(header), relink(footer), pretext


def build_site_page(chrome, meta, frag):
    head, pre, header, footer, pretext = chrome
    return (set_title(head, meta.get("title", "Ledgerline")) + "</head>\n" + pre + header + "\n"
            + frag + "\n" + footer + "\n" + pretext + SITE_SHELL_JS + "</body>\n</html>\n")


def main() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    landing = (SRC / "finalized-landing-page.html").read_text(encoding="utf-8")
    ws = (SRC / "finalized-deal-workspace.html").read_text(encoding="utf-8")
    memo = (SRC / "finalized-memo-editor.html").read_text(encoding="utf-8")

    pages = {
        "index.html": inject(map_landing_hrefs(landing).replace(
            'class="btn primary" href="request-demo.html">Request a demo</a>\n      <button',
            'class="btn primary" href="request-demo.html">Request a demo</a>\n      <button', 1), tour_panel(0)),
        "workspace.html": inject(build_workspace(ws), tour_panel(1)),
        "memo.html": inject(build_memo(memo), tour_panel(2)),
    }

    ac = app_chrome(ws)
    for f in sorted(APP.glob("*.html")):
        meta, frag = parse_fragment(f)
        html = build_app_page(ac, meta, frag)
        pages[f.name] = inject(html, explore_panel(meta.get("label", f.stem), meta.get("hint", "")))

    sc = site_chrome(landing)
    for f in sorted(SITE.glob("*.html")):
        meta, frag = parse_fragment(f)
        html = build_site_page(sc, meta, frag)
        pages[f.name] = inject(html, explore_panel(meta.get("label", f.stem), meta.get("hint", "")))

    for name, html in pages.items():
        (OUT / name).write_text(html, encoding="utf-8")
    (OUT / ".nojekyll").write_text("")

    missing = set()
    for name, html in pages.items():
        for href in re.findall(r'href="([^"#:?]+\.html)', html):
            if href not in pages:
                missing.add(f"{name} -> {href}")
    for m in sorted(missing):
        print("BROKEN LINK:", m)
    print(f"Built {len(pages)} pages into {OUT}")
    if missing and "--strict" in sys.argv:
        sys.exit(1)


if __name__ == "__main__":
    main()
