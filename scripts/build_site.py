#!/usr/bin/env python3
"""Render the static site into dist/. Stdlib only, deterministic.

Rules this build enforces by construction:
  * numbers on lesson pages come from content JSON (already verified by
    check_math.py) or are computed here from specs — never typed twice
  * no external assets: one CSS file, one JS bundle, an inline favicon
  * works from file:// after build; nothing fetches anything
"""
from __future__ import annotations

import html
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
LESSONS = CONTENT / "lessons"
WIDGETS_SRC = ROOT / "widgets" / "src"
CSS_SRC = ROOT / "site" / "qa.css"
DIST = ROOT / "dist"

# concat order for the JS bundle; missing files are skipped until they land
JS_BUNDLE = ["core.js", "dotgrid.js", "chain.js", "duel.js", "stretchbar.js", "barcutter.js", "barmodel.js", "scaleslider.js", "balancebeam.js", "mixturetank.js", "tankfill.js", "doublenumberline.js", "bankgrowth.js", "classifier.js", "site.js"]

REPO_URL = "https://github.com/TrilochanprasadBH/Q-Apti"
FAVICON = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' "
    "viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' "
    "fill='%230E7466'/%3E%3Ctext x='32' y='45' font-family='Georgia' "
    "font-size='38' fill='white' text-anchor='middle'%3EQ%3C/text%3E%3C/svg%3E"
)

SPINE = [
    {
        "layer": "0", "title": "Number sense",
        "idea": "Numbers are amounts on a line; the four operations are physical actions; estimation is a habit, not a step.",
        "costumes": "calculation tricks · number series · simplification",
        "v1": "lesson 00 · building",
    },
    {
        "layer": "1", "title": "Proportionality",
        "idea": "Fractions, ratios, percentages, scale factors — one idea. This is the thread v1 builds end to end.",
        "costumes": "percentages · profit & loss · interest · mixtures · time & work · speed",
        "v1": "lessons 01–11 · building",
    },
    {
        "layer": "2", "title": "Algebra as grammar",
        "idea": "Unknowns are pronouns; equations are balanced scales; functions are machines.",
        "costumes": "equations · quadratics · logs",
        "v1": "v2 · the map",
    },
    {
        "layer": "3", "title": "Shape from the rectangle",
        "idea": "A triangle is half a rectangle; a circle is the limit of polygons.",
        "costumes": "geometry · mensuration · coordinates",
        "v1": "v2 · the map",
    },
    {
        "layer": "4", "title": "Counting as slot-filling",
        "idea": "Enumerate systematically: slots with rules, trees you can watch grow.",
        "costumes": "P&C · probability · Venn",
        "v1": "v2 · the map",
    },
    {
        "layer": "5", "title": "Data as balance",
        "idea": "An average is a fulcrum; spread is the wobble around it.",
        "costumes": "averages · basic stats",
        "v1": "lesson 06 · building",
    },
]

BEATS_HOME = [
    ("Feel it.", "Touch the idea before any words arrive — drag, watch, and guess wrong first."),
    ("Name it.", "Terms arrive only after the experience has earned them, and every term is defined on first use."),
    ("Generalize.", "The derivation with its arithmetic visible. The formula comes last, and one tap reopens the picture that earned it."),
    ("Costumes.", "The same structure in four outfits, so the idea is visibly costume-independent."),
    ("The ladder.", "Concrete → new costume → reversed → stacked → exam-authentic."),
    ("Cold twin.", "A problem in a foreign domain, zero cues. This beat trains the skill the exam pays for."),
    ("Drill.", "Two minutes of fluency for exactly this lesson's muscle — plus one habit everywhere: estimate first."),
]

RUNG_LABELS = {
    "L1": ("r1", "L1 · concrete"),
    "L2": ("r2", "L2 · new costume"),
    "L3": ("r3", "L3 · reversed"),
    "L4": ("r4", "L4 · stacked"),
    "L5": ("r5", "L5 · exam"),
    "TWIN": ("rtwin", "cold twin"),
}


def esc(s) -> str:
    return html.escape(str(s), quote=True)


def md(s) -> str:
    """A tiny inline markup: **bold**, *em*, `code`. Nothing else."""
    s = esc(s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*\s][^*]*)\*(?!\*)", r"<em>\1</em>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    return s


def fmt_num(n: float) -> str:
    """Indian grouping: 2,420 and 1,05,000. No decimals on integers."""
    neg = "-" if n < 0 else ""
    if isinstance(n, float) and not n.is_integer():
        return neg + f"{abs(n):.2f}".rstrip("0").rstrip(".")
    digits = str(int(round(n)))
    if len(digits) <= 3:
        return neg + digits
    head, last = digits[:-3], digits[-3:]
    groups = []
    while len(head) > 2:
        groups.insert(0, head[-2:])
        head = head[:-2]
    if head:
        groups.insert(0, head)
    return neg + ",".join(groups) + "," + last


def json_for_html(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def net_chip(factors: list[float]) -> str:
    net = 1.0
    for f in factors:
        net *= f
    pct = (net - 1) * 100
    shown = f"{pct:+.2f}".rstrip("0").rstrip(".") + "%"
    cls = "pos" if pct > 0 else "neg"
    return f'<span class="chain-net {cls}">net {esc(shown.replace("-", "−"))}</span>'


def chain_html(verify: dict, labels: list[str], unit: str = "", suffix: str = "") -> str:
    """Server-computed factor chain: pills and chips straight from the spec."""
    base = float(verify["base"])
    factors = [float(f) for f in verify["factors"]]
    vals = [base]
    v = base
    for f in factors:
        v *= f
        vals.append(v)
    out = []
    for i, val in enumerate(vals):
        final = i == len(vals) - 1 and len(vals) > 1
        shown = f"{unit}{fmt_num(round(val, 2))}" if unit else fmt_num(round(val, 2))
        out.append(f'<span class="chain-pill{" final" if final else ""}">{esc(shown)}</span>')
        if i < len(factors):
            lab = labels[i] if i < len(labels) else ""
            fstr = "%.4g" % factors[i]
            sub = f"<small>{esc(lab)}</small>" if lab else ""
            out.append(f'<span class="chain-x"><b>×{esc(fstr)}</b>{sub}</span>')
    if suffix:
        out.append(f'<span class="chain-suffix">{esc(suffix)}</span>')
    out.append(net_chip(factors))
    return f'<div class="chain">{"".join(out)}</div>'


def shell(title: str, body: str, prefix: str, desc: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="icon" href="{FAVICON}">
<link rel="stylesheet" href="{prefix}assets/qa.css">
</head>
<body>
<nav class="topnav"><div class="nav-inner">
<a class="wordmark" href="{prefix}index.html">Q<span class="wd">·</span>Apti</a>
<div class="nav-links">
<a href="{prefix}index.html#arc">the arc</a>
<a href="{prefix}index.html#method">method</a>
<a href="{prefix}index.html#status">status</a>
</div>
</div></nav>
{body}
<footer class="site-foot">
<p>Q·Apti — offline, no accounts, no tracking. <a href="{REPO_URL}">Built in the open.</a></p>
<p class="foot-note">Every number on this site is machine-verified at build time. When this page disagrees with the repo, the repo wins.</p>
</footer>
<script src="{prefix}assets/qa.js"></script>
</body>
</html>"""


# ---------------------------------------------------------------- home page

def home_body(arc: dict, lesson_files: dict[int, dict], counts: dict) -> str:
    lessons = sorted(arc["lessons"], key=lambda l: l["number"])
    live = [l for l in lessons if l["number"] in lesson_files]

    if live:
        first = live[0]
        cta = (
            f'<a class="btn" href="lessons/{first["number"]:02d}-{first["slug"]}/">'
            f"Start — Lesson {first['number']:02d} · {esc(first['title'])} →</a>"
        )
    else:
        cta = '<p class="cta-soon">First lesson — 04 · Change is a scale factor — lands in the next commit.</p>'

    spine_cards = "".join(
        f"""<div class="spine-card{' current' if 'building' in l['v1'] else ''}">
<span class="spine-layer">{esc(l['layer'])}</span>
<h3>{esc(l['title'])}</h3>
<p>{md(l['idea'])}</p>
<p class="spine-costumes">{esc(l['costumes'])}</p>
<span class="chip{' chip-live' if 'building' in l['v1'] else ''}">{esc(l['v1'])}</span>
</div>"""
        for l in SPINE
    )

    arc_cards = []
    for l in lessons:
        if l["number"] in lesson_files:
            arc_cards.append(
                f"""<a class="arc-card" href="lessons/{l['number']:02d}-{l['slug']}/">
<span class="arc-no">{l['number']:02d}</span>
<h3>{esc(l['title'])}</h3>
<p>{md(l['idea'])}</p>
<span class="chip chip-live">live</span>
</a>"""
            )
        else:
            arc_cards.append(
                f"""<div class="arc-card">
<span class="arc-no">{l['number']:02d}</span>
<h3>{esc(l['title'])}</h3>
<p>{md(l['idea'])}</p>
<span class="chip">planned</span>
</div>"""
            )

    beats_html = "".join(
        f"<li><b>{esc(b)}</b> {md(t)}</li>" for b, t in BEATS_HOME
    )

    return f"""<header class="hero">
<p class="kicker">The Proportionality Arc · CAT quant from first principles</p>
<h1>CAT math is not 25 topics.<br>It is <em>six ideas</em> wearing costumes.</h1>
<p class="lede">Every lesson begins with something you touch — dots you drag, tanks you fill,
beams you balance. Formulas arrive last, and one tap always brings back the picture that
earned them. That rule runs the whole product: <strong>no formula without its derivation.</strong></p>
{cta}
<p class="hero-note">Lessons 00–03 land before the flagship in the final arc order; the flagship ships
first so the quality bar is public.</p>
</header>

<section class="section alt" id="spine"><div class="wrap">
<div class="section-head">
<p class="kicker">the map</p>
<h2>Six ideas. Twenty-five topics in costume.</h2>
<p>Every layer collapses a shelf of exam topics into one idea. v1 builds the
proportionality thread end to end; the rest is the map for v2.</p>
</div>
<div class="spine-grid">{spine_cards}</div>
</div></section>

<section class="section" id="arc"><div class="wrap">
<div class="section-head">
<p class="kicker">v1 — the arc</p>
<h2>The Proportionality Arc</h2>
<p>Twelve lessons, one thread: numbers → fractions → ratio → percent → scale
factors → profit &amp; loss → averages → mixtures → rates → speed → compound → capstone.</p>
</div>
<div class="arc-grid">{''.join(arc_cards)}</div>
</div></section>

<section class="section alt" id="method"><div class="wrap">
<div class="section-head">
<p class="kicker">the anatomy</p>
<h2>How every lesson works</h2>
</div>
<ol class="beats">{beats_html}</ol>
<p class="method-foot">And a wrong answer is never just "incorrect" — it is a <b>named
misconception</b>, and picking it reopens the exact moment that exposes it.</p>
</div></section>

<section class="section" id="status"><div class="wrap">
<div class="section-head">
<p class="kicker">honest status</p>
<h2>Numbers, not adjectives</h2>
</div>
<div class="status-box">
<div class="stat"><b>{counts['lessons_live']}</b><span>lessons live</span></div>
<div class="stat"><b>{counts['items_verified']}</b><span>machine-verified items</span></div>
<div class="stat"><b>{counts['drills']}</b><span>drill duels</span></div>
<div class="stat"><b>{counts['misconceptions']}</b><span>named misconceptions</span></div>
<div class="stat"><b>{counts['exam_items']}</b><span>real exam items</span></div>
</div>
<p class="status-note">Computed from <code>content/</code> at build time — never typed.
Run <code>python3 scripts/status.py</code> and check us. · <a href="exam/">the real set →</a></p>
</div></section>"""


# ------------------------------------------------------------ lesson page

def render_block(block: dict, anchors: dict[str, dict]) -> str:
    kind = block.get("kind")
    if kind == "prose":
        return f'<p class="prose">{md(block["text"])}</p>'
    if kind == "term":
        return (
            f'<div class="termcard"><b class="term-word">{esc(block["term"])}</b>'
            f'<span>{md(block["definition"])}</span></div>'
        )
    if kind == "widget":
        spec = block["spec"]
        caption = spec.get("caption", "")
        wid = esc(spec.get("id", ""))
        cap = f'<p class="widget-caption">{md(caption)}</p>' if caption else ""
        return (
            f'<div class="qa-widget" id="{wid}" data-qa-kind="{esc(spec["kind"])}">'
            f'<script type="application/json" class="qa-spec">{json_for_html(spec)}</script>'
            f'<noscript><p class="widget-fallback">This diagram is interactive. '
            f"{md(caption) if caption else 'The lesson text carries its point.'}</p></noscript>"
            "</div>"
            f"{cap}"
        )
    if kind == "guess":
        opts = "".join(
            f'<button type="button" class="gopt" '
            f'data-correct="{str(o.get("correct", False)).lower()}" '
            f'data-note="{esc(o.get("note", ""))}">{esc(o["label"])}</button>'
            for o in block["options"]
        )
        gate = block.get("gate", "")
        gate_attr = f' data-gate="{esc(gate)}"' if gate else ""
        return (
            f'<div class="guess" id="{esc(block.get("id", ""))}"{gate_attr}>'
            f'<p class="guess-q">{md(block["question"])}</p>'
            f'<div class="guess-opts">{opts}</div>'
            '<p class="guess-note" hidden></p></div>'
        )
    if kind == "formula":
        a = anchors.get(block["anchor"])
        if not a:
            return ""  # validate_content.py fails the build on this first
        return (
            '<div class="formula-wrap">'
            f'<button type="button" class="formula-chip" data-goto="{esc(a["goto"])}">'
            f'<span class="fx">{esc(a["formula"])}</span>'
            '<span class="why">see why ↗</span></button>'
            f'<p class="formula-plain">{md(a["plain"])}</p>'
            "</div>"
        )
    if kind == "callout":
        tone = block.get("tone", "amber")
        return f'<div class="callout tone-{esc(tone)}">{md(block["text"])}</div>'
    if kind == "machines":
        cards = "".join(
            f"""<div class="mus-card">
<span class="mus-name">{esc(c["id"])} · {esc(c.get("title", ""))}</span>
<p class="mus-idea">{md(c.get("idea", ""))}</p>
<div class="mus-twins">""" + "".join(
                f"""<div class="mus-twin"><span class="mus-side">A</span><p>{md(tw["a"])}</p></div>
<div class="mus-twin"><span class="mus-side">B</span><p>{md(tw["b"])}</p></div>"""
                for tw in c.get("twins", [])
            ) + f"""</div>
<span class="mus-from">{esc(c.get("from", ""))}</span>
</div>"""
            for c in block.get("cards", [])
        )
        return f'<div class="mus-grid">{cards}</div>'
    return ""


def example_card(ex: dict) -> str:
    cls, label = RUNG_LABELS[ex["rung"]]
    steps = "".join(f"<li>{md(s)}</li>" for s in ex["steps"])
    wts = ""
    for d in ex.get("distractors", []):
        shown = d.get("label", str(d.get("value", "")))
        wts += (
            f'<button type="button" class="wt" data-tag="{esc(d.get("misconception", ""))}" '
            f'data-note="{esc(d.get("note", ""))}">{esc(shown)}</button>'
        )
    wrongs = ""
    if wts:
        wrongs = (
            f'<div class="wrong-turns"><span class="wt-label">wrong turns — tap one</span>{wts}</div>'
            '<p class="wt-note" hidden></p>'
        )
    twin_cls = " twin-card" if ex["rung"] == "TWIN" else ""
    return f"""<article class="example{twin_cls}">
<div class="ex-head"><span class="rung {cls}">{label}</span></div>
<p class="ex-q">{md(ex["text"])}</p>
<div class="estimate"><b>Estimate first</b>{md(ex["estimate"])}</div>
<button type="button" class="reveal-btn" aria-expanded="false">Reveal the solve</button>
<div class="ex-body" hidden>
<ol class="steps">{steps}</ol>
<p class="answer-line">Answer<span class="answer-chip">{esc(ex["answer"]["display"])}</span></p>
{wrongs}
</div>
</article>"""


def costume_card(c: dict) -> str:
    # the chain shows the forward relation; for reversed costumes it may
    # differ from the item's own verify spec
    chain_spec = c.get("chain") or (
        c["verify"] if c["verify"].get("type") == "scale_chain" else None
    )
    chain = ""
    if chain_spec:
        chain = chain_html(chain_spec, c.get("chain_labels", []), c.get("unit", ""), c.get("suffix", ""))
    return f"""<div class="costume">
<span class="costume-label">{esc(c["label"])}</span>
<p>{md(c["text"])}</p>
{chain}
<p class="costume-wrong">{md(c["wrong_note"])}</p>
</div>"""


def beat_section(no: int, label: str, inner: str) -> str:
    return (
        f'<section class="beat"><span class="beat-no">{no}</span>'
        f'<div class="beat-content"><h2 class="beat-title">{esc(label)}</h2>{inner}</div></section>'
    )


def lesson_body(lesson: dict, arc: dict) -> str:
    meta = lesson["meta"]
    anchors = {a["id"]: a for a in lesson.get("anchors", [])}

    def blocks_html(beat: dict) -> str:
        return "".join(render_block(b, anchors) for b in beat.get("blocks", []))

    hero = f"""<header class="lesson-hero">
<p class="kicker">Lesson {meta['number']:02d} · The Proportionality Arc</p>
<h1>{esc(meta['title'])}</h1>
<p class="lesson-idea">{md(meta['idea'])}</p>"""
    if meta.get("prereq_note"):
        hero += f'<p class="prereq">{md(meta["prereq_note"])}</p>'
    hero += "</header>"

    costumes_html = ""
    for c in lesson["costumes"]:
        if isinstance(c, dict) and c.get("museum"):
            costumes_html = render_block({"kind": "machines", "cards": c["cards"]}, anchors)
            break
        costumes_html += costume_card(c)
    examples_html = "".join(example_card(e) for e in lesson["examples"])
    ladder_count = len(lesson["examples"])
    drill = lesson["drill"]
    library = json.loads((CONTENT / "misconceptions.json").read_text(encoding="utf-8"))
    fmt = drill["items"][0].get("format", "duel")
    if fmt == "classify":
        drill_spec = json_for_html(
            {
                "id": f"l{meta['number']:02d}-classifier",
                "title": drill.get("title", "The classifier"),
                "machines": [
                    {
                        "id": m["id"],
                        "name": m["title"],
                        "idea": m["idea"],
                    }
                    for m in lesson["machines"]
                ],
                "items": drill["items"],
            }
        )
        drill_widget = "classifier"
    else:
        tags = sorted({
            o.get("misconception")
            for it in drill["items"]
            for o in it.get("options", [])
            if o.get("misconception")
        })
        drill_spec = json_for_html(
            {
                "id": f"l{meta['number']:02d}-drill",
                "title": drill.get("title", "Two-minute drill"),
                "items": drill["items"],
                "mclabels": {t: library[t]["label"] for t in tags},
            }
        )
        drill_widget = "duel"
    drill_html = (
        f'<div class="qa-widget" data-qa-kind="{drill_widget}">'
        f'<script type="application/json" class="qa-spec">{drill_spec}</script>'
        '<noscript><p class="widget-fallback">These drills are interactive; run the build and open the page with JavaScript on.</p></noscript>'
        "</div>"
    )

    body = hero
    body += '<div class="lesson-beats">'
    body += beat_section(1, "Feel it first", blocks_html(lesson["experience"]))
    body += beat_section(2, "Name it", blocks_html(lesson["naming"]))
    body += beat_section(3, "Generalize", blocks_html(lesson["generalize"]))
    body += beat_section(
        4,
        "The same idea, four costumes",
        f'<p class="prose">Watch the factors, not the nouns. Same machine, different outfits.</p>'
        f'<div class="costumes-grid">{costumes_html}</div>',
    )
    body += beat_section(
        5,
        "The ladder — easy to exam",
        f'<p class="prose">{ladder_count} problems, easy to exam. Estimate before every '
        "solve: if the compute and the estimate disagree, one of them is lying — find out which.</p>"
        f"{examples_html}",
    )
    body += beat_section(
        6,
        "Cold twin — no cues, no costume",
        f'<p class="prose">A problem from a different world. If the structure transferred, '
        "you will see the factor anyway.</p>"
        + example_card(lesson["twin"]),
    )
    body += beat_section(
        7,
        drill.get("title", "Two-minute drill"),
        f'<p class="prose">{md(drill.get("intro", ""))}</p>' + drill_html,
    )
    body += "</div>"

    lessons = sorted(arc["lessons"], key=lambda l: l["number"])
    files = load_lesson_files()
    prev = next((l for l in lessons if l["number"] == meta["number"] - 1), None)
    nxt = next((l for l in lessons if l["number"] == meta["number"] + 1), None)

    def pager_side(l, arrow: str) -> str:
        if l is None:
            return f"<span>{arrow}</span>"
        text = f"{arrow} {l['number']:02d} · {l['title']}"
        if l["number"] in files:
            return f'<a href="../{l["number"]:02d}-{l["slug"]}/">{esc(text)}</a>'
        return f"<span>{esc(text)} · coming</span>"

    body += f'<div class="pager">{pager_side(prev, "←")}{pager_side(nxt, "→")}</div>'
    return body


# ------------------------------------------------------------------ exam page

def exam_card(item: dict) -> str:
    opts = "".join(f"<li>{esc(o)}</li>" for o in item.get("options", []))
    steps = "".join(f"<li>{md(s)}</li>" for s in item["steps"])
    wts = ""
    for d in item.get("distractors", []):
        wts += (
            f'<button type="button" class="wt" data-tag="{esc(d.get("misconception", ""))}" '
            f'data-note="{esc(d.get("note", ""))}">{esc(d["label"])}</button>'
        )
    wrongs = ""
    if wts:
        wrongs = (
            f'<div class="wrong-turns"><span class="wt-label">wrong turns — tap one</span>{wts}</div>'
            '<p class="wt-note" hidden></p>'
        )
    key = item["official_key"]
    key_text = (str(key.get("value", "")) + " " + str(key.get("note", ""))).lower()
    flagged = "wrong" in key_text
    key_cls = "exam-key-line flagged" if flagged else "exam-key-line"
    set_label = item.get("set") or item.get("slot") or ""
    chips = (
        f'<span class="chip">{esc(item["exam"])} {item["year"]} · {esc(set_label)} · Q{esc(str(item["question_no"]))}</span>'
        f'<span class="chip chip-live">{esc(item["machine"])}</span>'
        f'<span class="chip">lesson {item["lesson"]:02d}</span>'
    )
    src = item["source"]
    src_html = (
        '<div class="exam-src">Sources: '
        f'<a href="{esc(src.get("paper", ""))}">question paper</a> · '
        f'<a href="{esc(src.get("key", ""))}">answer key</a><br>'
        f"{esc(src.get('fetched', ''))}<br>"
        f"{esc(item['license_note'])}</div>"
    )
    return f"""<article class="example exam-card">
<div class="exam-meta">{chips}</div>
<p class="ex-q">{md(item["question"])}</p>
<ul class="ex-options">{opts}</ul>
<div class="estimate"><b>Estimate first</b>{md(item["estimate"])}</div>
<button type="button" class="reveal-btn" aria-expanded="false">Reveal the solve</button>
<div class="ex-body" hidden>
<ol class="steps">{steps}</ol>
<p class="answer-line">Answer<span class="answer-chip">{esc(item["answer"]["display"])}</span></p>
<p class="{key_cls}">Published key: {esc(key["value"])} — {md(key.get("note", ""))}</p>
{wrongs}
</div>
{src_html}
</article>"""


def exam_body(bank: dict) -> str:
    items = bank.get("items", [])
    computed = sum(1 for i in items if i.get("verify", {}).get("type") != "verdict")
    declared = len(items) - computed
    cards = "".join(exam_card(i) for i in items)
    return f"""<header class="lesson-hero">
<p class="kicker">Held out from the lessons · never shown inside one</p>
<h1>The real set</h1>
<p class="lesson-idea">{len(items)} real exam questions — solved the arc's way: machine named, estimate first, arithmetic visible.</p>
<p class="prereq">Every numeric answer was computed before any answer key was consulted. The published key is a cross-check, not a truth — one probable wrong official key is on record and flagged where it happened. {computed} items are machine-computed through <code>check_exam_bank.py</code>; {declared} are declared answers, twice-hand-verified and labelled as such. Full evidence chains live in <code>docs/exam-sources-research.md</code>.</p>
</header>
<div class="exam-list">
{cards}
</div>"""


# ------------------------------------------------------------------ main

def load_lesson_files() -> dict[int, dict]:
    out: dict[int, dict] = {}
    if not LESSONS.exists():
        return out
    for path in sorted(LESSONS.glob("*.json")):
        lesson = json.loads(path.read_text(encoding="utf-8"))
        out[lesson["meta"]["number"]] = lesson
    return out


def collect_counts(arc: dict, files: dict[int, dict]) -> dict:
    library = json.loads((CONTENT / "misconceptions.json").read_text(encoding="utf-8"))
    items = drills = 0
    for lesson in files.values():
        items += len(lesson.get("examples", []))          # + twin below
        items += 1 if lesson.get("twin", {}).get("answer") else 0
        items += len(lesson.get("costumes", []))
        drills += len(lesson.get("drill", {}).get("items", []))
        items += len(lesson.get("drill", {}).get("items", []))
    bank_path = CONTENT / "exam" / "bank.json"
    exam_items = 0
    if bank_path.exists():
        exam_items = len(json.loads(bank_path.read_text(encoding="utf-8")).get("items", []))
    return {
        "lessons_live": len(files),
        "items_verified": items,
        "drills": drills,
        "misconceptions": len(library),
        "exam_items": exam_items,
    }


def concat_js() -> str:
    parts = [
        "/* Q-Apti bundle — generated by scripts/build_site.py. "
        "Sources: widgets/src/*.js */\n"
    ]
    for name in JS_BUNDLE:
        path = WIDGETS_SRC / name
        if path.exists():
            parts.append(f"\n/* ---- {name} ---- */\n")
            parts.append(path.read_text(encoding="utf-8"))
            parts.append("\n")
    return "".join(parts)


def main() -> int:
    arc = json.loads((CONTENT / "arc.json").read_text(encoding="utf-8"))
    files = load_lesson_files()
    counts = collect_counts(arc, files)

    shutil.rmtree(DIST, ignore_errors=True)
    (DIST / "assets").mkdir(parents=True)
    shutil.copy(CSS_SRC, DIST / "assets" / "qa.css")
    (DIST / "assets" / "qa.js").write_text(concat_js(), encoding="utf-8")

    home = shell(
        "Q·Apti — CAT math is six ideas wearing costumes",
        home_body(arc, files, counts),
        "",
        "First-principles CAT quant. Interactive, offline-first, no formula without its derivation.",
    )
    (DIST / "index.html").write_text(home, encoding="utf-8")

    pages = 1
    bank_path = CONTENT / "exam" / "bank.json"
    if bank_path.exists():
        bank = json.loads(bank_path.read_text(encoding="utf-8"))
        exam_dir = DIST / "exam"
        exam_dir.mkdir(parents=True)
        exam_page = shell(
            "The real set — Q·Apti",
            exam_body(bank),
            "../",
            "Real exam questions, computed before their keys were read, with every source cited.",
        )
        (exam_dir / "index.html").write_text(exam_page, encoding="utf-8")
        pages += 1
    for number, lesson in files.items():
        meta = lesson["meta"]
        page_dir = DIST / "lessons" / f"{meta['number']:02d}-{meta['slug']}"
        page_dir.mkdir(parents=True)
        page = shell(
            f"{meta['title']} — Q·Apti",
            lesson_body(lesson, arc),
            "../../",
            meta["idea"],
        )
        (page_dir / "index.html").write_text(page, encoding="utf-8")
        pages += 1

    bundle_files = [n for n in JS_BUNDLE if (WIDGETS_SRC / n).exists()]
    print(f"build_site: {pages} pages, bundle {len(bundle_files)} files, "
          f"{counts['lessons_live']} lessons live, {counts['items_verified']} verified items")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
