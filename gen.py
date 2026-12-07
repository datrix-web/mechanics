# -*- coding: utf-8 -*-
"""ENG:Datrix static site generator."""
import os, re, json, html, shutil
from pathlib import Path

BASE = Path(__file__).parent
SITE = "ENG:Datrix"
SITE_URL = "https://datrix-web.github.io/mechanics"

# ── Credit block ─────────────────────────────────────────────────────────────
# Credit line + WhatsApp button at the end of every lesson.
# DATRIX_WHATSAPP is the link form (E.164, digits only, no plus).
# DATRIX_PHONE is the local form shown to readers.
DATRIX_WHATSAPP = "201091870978"
DATRIX_PHONE = "01091870978"
DATRIX_WA_TEXT = "السلام عليكم، شفت موقع ENG:Datrix وعايز أعرف أكتر عن موقع أو نظام لورشة صيانة."

from content import SECTIONS, LESSONS as _BASE_LESSONS, SITE_DESC, HOME
from section_intro import SECTION_INTRO, FOOT
from curriculum_lessons import NEW_LESSONS
LESSONS = _BASE_LESSONS + [l for l in NEW_LESSONS if l['slug'] not in {x['slug'] for x in _BASE_LESSONS}]
import cars as carmod

SEC_BY_ID = {s["id"]: s for s in SECTIONS}

ICONS = {
 "engine": '<path d="M4 12h3l2-4h6l2 4h3v5h-3l-2 4H9l-2-4H4z"/><path d="M9 12V9M15 12V9"/>',
 "bolt": '<path d="M13 3 6 14h5l-1 7 7-11h-5z"/>',
 "cpu": '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
 "gauge": '<path d="M12 20a8 8 0 1 1 8-8"/><path d="M12 12l4-4"/><circle cx="12" cy="12" r="1.6"/>',
 "wrench": '<path d="M15 3a5 5 0 0 0-4.6 7L3 17.4V21h3.6l7.4-7.4A5 5 0 1 0 15 3z"/>',
 "scan": '<path d="M4 8V5a1 1 0 0 1 1-1h3M20 8V5a1 1 0 0 0-1-1h-3M4 16v3a1 1 0 0 0 1 1h3M20 16v3a1 1 0 0 1-1 1h-3"/><path d="M4 12h16"/>',
 "cube": '<path d="M12 3 4 7.5v9L12 21l8-4.5v-9z"/><path d="M4 7.5 12 12l8-4.5M12 12v9"/>',
}

def esc(t): return html.escape(t, quote=False)

def head(title, desc, root, active=None, extra=""):
    return f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#04070d">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<link rel="icon" href="{root}assets/logo-mark.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;600;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}assets/style.css?v=7">
{extra}
</head>
<body>
<div class="bgfx" aria-hidden="true"><div class="orb o1"></div><div class="orb o2"></div><div class="orb o3"></div><div class="mesh"></div><div class="scan"></div></div>
"""

def nav(active, root):
    items = [("", "الرئيسية", "home"), ("path/", "ابدأ من الصفر", "path"), ("challenge/", "تحدي الأعطال", "challenge"), ("cars/", "العربيات", "cars"), ("engines/", "المواتير", "engines")] + [("sim-faults/", "محاكي الأعطال", "sim-faults")] + [(f'{s["id"]}/', s["short"], s["id"]) for s in SECTIONS]
    out = []
    for href, label, key in items:
        cls = ' class="on"' if key == active else ""
        out.append(f'<a href="{root}{href}"{cls}>{esc(label)}</a>')
    return f"""<header class="hdr"><div class="wrap hdr-in">
<a class="brand" href="{root}index.html"><img src="{root}assets/logo-mark.png" alt="ENG:Datrix"><span class="word">ENG<span class="colon">:</span>Datrix</span></a>
<button class="burger" aria-label="القائمة" onclick="document.querySelector('.nav').classList.toggle('open')">☰</button>
<nav class="nav">{''.join(out)}</nav>
</div></header>"""

def footer(root):
    links = "".join(f'<a href="{root}{s["id"]}/">{esc(s["short"])}</a>' for s in SECTIONS)
    return f"""<footer><div class="wrap foot">
<a class="brand" href="{root}index.html"><img src="{root}assets/logo-mark.png" alt=""><span>ENG<span class="colon">:</span>Datrix</span></a>
<nav>{links}</nav>
<div>© 2026 ENG:Datrix</div>
<div class="note-small" style="flex-basis:100%;margin-top:6px">مجسمات السيارات: ستة أجسام مرخّصة CC0 1.0 من tevy.dev، واحد لكل عائلة (سيدان، هاتشباك، SUV، بيك أب، كوبيه، فان). كل موديل بياخد جسم عيلته ومتحجّم على طوله وعرضه وارتفاعه وقاعدة عجلاته الحقيقية، فهو مش سكان مصنع ولا نسخة مطابقة للموديل.</div>
</div>
<div class="wrap note-small">المحتوى تعليمي مبني على مبادئ الهندسة الميكانيكية والكهربائية. أرقام الضبط النهائية دايمًا من كتالوج العربية نفسها.</div>
</footer>
<script src="{root}assets/app.js?v=5" defer></script>
<script src="{root}assets/motion.js" defer></script>
</body></html>"""

def render_blocks(blocks):
    out = []
    for b in blocks:
        k = b[0]
        if k == "h2":
            out.append(f'<h2 id="{b[2]}">{esc(b[1])}</h2>')
        elif k == "h3":
            out.append(f'<h3>{esc(b[1])}</h3>')
        elif k == "p":
            out.append(f"<p>{b[1]}</p>")
        elif k == "ul":
            out.append("<ul>" + "".join(f"<li>{x}</li>" for x in b[1]) + "</ul>")
        elif k == "ol":
            out.append("<ol>" + "".join(f"<li>{x}</li>" for x in b[1]) + "</ol>")
        elif k in ("note", "warn", "key"):
            title = {"note": "ملاحظة", "warn": "خد بالك", "key": "الخلاصة"}[k]
            body = b[2] if len(b) > 2 else b[1]
            head_ = b[1] if len(b) > 2 else title
            out.append(f'<div class="callout {k if k!="note" else ""}"><b class="t">{esc(head_)}</b>{body}</div>')
        elif k == "table":
            rows = b[1]
            h = "".join(f"<th>{c}</th>" for c in rows[0])
            body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows[1:])
            out.append(f"<table><thead><tr>{h}</tr></thead><tbody>{body}</tbody></table>")
        elif k == "eng3d":
            cap = f"<figcaption>{esc(b[2])}</figcaption>" if len(b) > 2 and b[2] else ""
            out.append('<figure class="asm3d eng3d" data-engine="i4" style="height:560px;padding:0;overflow:hidden"></figure>'
                       + (f'<p class="figcap">{esc(b[2])}</p>' if cap else ''))
        elif k == "asm3d":
            cap = f"<figcaption>{esc(b[2])}</figcaption>" if len(b) > 2 and b[2] else ""
            out.append(f'<figure class="asm3d" data-spec="{b[1]}">{cap}</figure>')
        elif k == "svg":
            from diagrams import DIAGRAMS
            svg = DIAGRAMS[b[1]]
            cap = f"<figcaption>{esc(b[2])}</figcaption>" if len(b) > 2 and b[2] else ""
            out.append(f"<figure>{svg}{cap}</figure>")
        elif k == "formula":
            out.append(f'<div class="formula">{b[1]}</div>')
        elif k == "html":
            out.append(b[1])
        else:
            raise ValueError("unknown block " + k)
    return "\n".join(out)

def toc_of(blocks):
    return [(b[1], b[2]) for b in blocks if b[0] == "h2"]

def _audio_count():
    return sum(1 for l in LESSONS if (BASE / "audio" / (l["slug"] + ".mp3")).exists())


def video_html_for(les, root="../", only_yt=False):
    from videos import VIDEOS, OURS, mmss
    o = None if only_yt else OURS.get(les["slug"])
    if o:
        return f"""<div class="vidbox ourvid">
<div class="vidwrap"><video controls preload="metadata" playsinline poster="{root}{o['poster']}">
<source src="{root}{o['file']}" type="video/mp4">
متصفحك مش بيدعم تشغيل الفيديو.</video></div>
<div class="vidmeta"><b>فيديو من صنعنا: {esc(o['title'])}</b><span>{esc(o['credit'])}</span></div>
</div>"""
    v = VIDEOS.get(les["slug"])
    if not v:
        return ""
    chs = v.get("chapters") or []
    first = chs[0][0] if chs else 0
    src = f"https://www.youtube-nocookie.com/embed/{v['id']}?rel=0&modestbranding=1&start={int(first)}"
    if chs:
        jumps = "".join(
            f'<button class="jump" data-t="{int(t)}"><b>{mmss(t)}</b><span>{esc(lab)}</span><i>{esc(note)}</i></button>'
            for t, lab, note in v["chapters"])
    else:
        jumps = f'<div class="vidwatch"><b>شوف إيه في الفيديو</b><span>{esc(v.get("watch",""))}</span></div>'
    return f"""<div class="vidbox" data-vid="{v['id']}">
<div class="vidwrap"><iframe src="{src}" title="{esc(v['title'])}" loading="lazy"
 allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
 referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>
<div class="vidmeta"><b>فيديو حقيقي: {esc(v['title'])}</b><span>قناة {esc(v['channel'])} على يوتيوب · {esc(v.get('why',''))}</span></div>
<div class="jumps">{jumps}</div>
</div>"""


# the part each lesson should open in the 3D viewer, so the lesson lands on its own component
PART_FOR_LESSON = {
 # only parts that actually exist in the licensed family bodies: body, hood, trunk, doors, glass,
 # interior, steering, underbody, brakes and the four wheels. Engine and gearbox are not modelled
 # (no licence), so engine-bay lessons open the hood that comes off to reach the bay.
 "engine-parts":"hood", "engine-cycle":"hood", "ignition":"hood", "turbo":"hood",
 "cooling":"hood", "overheating":"hood", "fuel-injection":"hood", "battery-charging":"hood",
 "no-start":"hood", "oil-leaks":"underbody", "transmission":"underbody",
 "transmission-faults":"underbody", "brakes":"brakes", "suspension-steering":"wheel_fl",
 "suspension-noise":"wheel_fl", "body-electrics":"doors", "smart-charging":"interior",
 "ecu":"interior", "sensors":"interior", "can-obd":"interior", "dtc-reading":"interior",
 "check-engine":"interior", "live-data":"interior", "scanners":"interior",
 "scanners-guide":"interior", "remap":"interior", "coding-adaptation":"interior",
 "dealer-tools":"interior", "ac-not-cooling":"interior"
}

def credit_html():
    """Quiet credit line + WhatsApp button at the end of each lesson.

    Renders nothing when DATRIX_WHATSAPP is empty, so a placeholder can never
    reach the live site.
    """
    num = re.sub(r"[^0-9]", "", DATRIX_WHATSAPP)
    if not num:
        return ""
    import urllib.parse
    wa = f"https://wa.me/{num}?text=" + urllib.parse.quote(DATRIX_WA_TEXT)
    return (
        '<div class="credit">'
        '<p>الموقع من شغل <b>ENG:Datrix</b> — مواقع وأنظمة لورش الصيانة'
        f' · <span class="credit-num" dir="ltr">{esc(DATRIX_PHONE)}</span></p>'
        f'<a class="credit-wa" href="{wa}" target="_blank" rel="noopener">'
        '<svg viewBox="0 0 24 24" width="14" height="14" fill="currentColor" aria-hidden="true">'
        '<path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18a8 8 0 0 1-4.1-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8 8 0 1 1 12 20z"/>'
        '</svg>كلمنا على واتساب</a></div>'
    )


def render_lesson(les, idx):
    root = "../"
    sec = SEC_BY_ID[les["section"]]
    audio_html = ""   # no standalone audio players: every lesson carries an explanation video
    tags = f'<span>{esc(les.get("level","متوسط"))}</span><span>{les.get("minutes",7)} دقيقة قراءة</span>'
    if les.get("hot"): tags += '<span class="hot">أهم درس في القسم</span>'
    toc = "".join(f'<a href="#{i}">{esc(t)}</a>' for t, i in toc_of(les["blocks"]))
    prev_l = LESSONS[idx-1] if idx > 0 else None
    next_l = LESSONS[idx+1] if idx < len(LESSONS)-1 else None
    pager = '<div class="pager">'
    if prev_l:
        pager += f'<a href="../{prev_l["slug"]}/"><span>الدرس السابق</span><b>{esc(prev_l["title"])}</b></a>'
    else:
        pager += "<span></span>"
    if next_l:
        pager += f'<a class="next" href="../{next_l["slug"]}/"><span>الدرس التالي</span><b>{esc(next_l["title"])}</b></a>'
    pager += "</div>"
    credit = credit_html()
    video_html = video_html_for(les, root)
    _pp = PART_FOR_LESSON.get(les["slug"])
    sim_part = ("?part=" + _pp) if _pp else ""
    sim_label = "افتح المحاكاة على القطعة دي" if _pp else "افتح المحاكاة"
    from videos import VIDEOS as _V, OURS as _O
    if les["slug"] in _O and les["slug"] in _V:
        video_html += ('<div class="extra-vid"><div class="kicker">مادة إضافية</div>'
                       '<h3>فيديو من قناة أجنبية على نفس الموضوع</h3>'
                       + video_html_for(les, root, only_yt=True) + '</div>')
    body = f"""<main class="wrap lesson">
<div class="crumb"><a href="{root}index.html">الرئيسية</a> / <a href="../{sec["id"]}/">{esc(sec["title"])}</a> / <span>{esc(les["title"])}</span></div>
<div class="lesson-grid">
<article>
<h1>{esc(les["title"])}</h1>
<p class="sub">{esc(les["sub"])}</p>
<div class="tags">{tags}</div>
{audio_html}
{video_html}
<div class="prose">{render_blocks(les["blocks"])}</div>
{pager}
{credit}
</article>
<aside class="side">
<div class="toc"><b>في الدرس</b>{toc}</div>
<div class="box2"><b>جرّبها بنفسك</b>المحاكاة التفاعلية بتوريك نفس اللي بتقراه بيتحرك قدامك: <a href="../sim/{sim_part}" style="color:var(--acc3)">{sim_label} ←</a></div>
</aside>
</div></main>"""
    asm_js = ""
    has_asm = any(b[0] == "asm3d" for b in les["blocks"])
    has_eng = any(b[0] == "eng3d" for b in les["blocks"])
    if has_asm or has_eng:
        asm_js = '<script type="importmap">{"imports":{"three":"../assets/vendor/three.module.min.js"}}</script>'
        if has_asm:
            asm_js += '<script type="module" src="../assets/assembly3d.js?v=3"></script>'
        if has_eng:
            asm_js += '<script type="module" src="../assets/engine3d.js?v=20"></script>'
    return head(f'{les["title"]} — {SITE}', les["sub"], root, sec["id"]) + nav(sec["id"], root) + body + asm_js + footer(root)

def render_section(sec):
    root = "../"
    ls = [l for l in LESSONS if l["section"] == sec["id"]]
    rows = []
    for i, l in enumerate(ls, 1):
        rows.append(f'<a class="row" href="../{l["slug"]}/"><span class="n">{i:02d}</span><div><h4>{esc(l["title"])}</h4><p>{esc(l["sub"])}</p></div><span class="tag ready">{l.get("level","متوسط")}</span></a>')
    it = SECTION_INTRO.get(sec["id"], {})
    intro_html = "".join(f'<p>{esc(x)}</p>' for x in it.get("intro", []))
    start_html = ""
    st = it.get("start")
    if st:
        lt = next((l["title"] for l in ls if l["slug"] == st["slug"]), "")
        if lt:
            start_html = (f'<div class="callout key"><b class="t">ابدأ من هنا</b>'
                          f'<a href="../{st["slug"]}/"><strong>{esc(lt)}</strong></a> — {esc(st["why"])}</div>')
    learn_html = ""
    if it.get("learn"):
        learn_html = ('<h2>اللي هتعرفه في القسم</h2><ul>' +
                      "".join(f'<li>{esc(x)}</li>' for x in it["learn"]) + '</ul>')
    foot = f'<p class="note-small">{esc(FOOT)}</p>' if it else ""
    body = f"""<main class="wrap lesson">
<div class="crumb"><a href="{root}index.html">الرئيسية</a> / <span>{esc(sec["title"])}</span></div>
<h1>{esc(sec["title"])}</h1>
<p class="sub">{esc(sec["desc"])}</p>
<div class="tags"><span>{len(ls)} درس جاهز</span></div>
<div class="prose">{intro_html}{start_html}{learn_html}{foot}
<h2>كل دروس القسم</h2><div class="rows" style="margin-top:18px">{''.join(rows)}</div></div>
</main>"""
    return head(f'{sec["title"]} — {SITE}', sec["desc"], root, sec["id"]) + nav(sec["id"], root) + body + footer(root)

def render_home():
    root = ""
    cards = []
    for s2 in SECTIONS:
        n = len([l for l in LESSONS if l["section"] == s2["id"]])
        live = n > 0 or s2["id"] == "sim"
        if s2["id"] == "sim":
            meta = "1 محاكاة جاهزة"
        elif n > 0:
            meta = str(n) + " درس"
        else:
            meta = "قريبًا"
        tag = "" if live else '<span class="tag soon">قريبًا</span>'
        href = s2["id"] + "/" if live else "mechanics/"
        cls = "card" if live else "card off"
        go = "افتح القسم ←" if live else "شوف الدروس الجاهزة ←"
        cards.append('<a class="' + cls + '" href="' + href + '"><div class="ico"><svg viewBox="0 0 24 24">' + ICONS[s2["icon"]] + '</svg></div>'
          '<h3>' + esc(s2["title"]) + ' ' + tag + '</h3><p>' + esc(s2["desc"]) + '</p>'
          '<div class="meta"><span>' + meta + '</span><span class="dot"></span><span>' + esc(s2.get("meta2","")) + '</span></div>'
          '<div class="go">' + go + '</div></a>')
    latest = "".join(
        f'<a class="row" href="{l["slug"]}/"><span class="n">{i:02d}</span><div><h4>{esc(l["title"])}</h4><p>{esc(l["sub"])}</p></div><span class="tag ready">{esc(SEC_BY_ID[l["section"]]["short"])}</span></a>'
        for i, l in enumerate(LESSONS[:8], 1))
    body = f"""<main>
<section class="hero"><div class="wrap">
<span class="eyebrow"><i></i>منصة عربية · ميكانيكا وكهرباء وكنترول وتيوننج</span>
<h1 class="big">{HOME["h1"]}</h1>
<p class="lede">{HOME["lede"]}</p>
<div class="hero-actions"><a class="btn pri" href="path/">ابدأ من الصفر للاحتراف ←</a><a class="btn gho" href="sim/">شوف العربية 3D وهي بتتفك</a></div>
<div class="stats">
<div class="stat"><b>{len(LESSONS)}</b><span>درس مكتوب · وفيديو شرح لكل درس</span></div>
<div class="stat"><b>3D</b><span>مجسم تفاعلي بيتفك قطعة قطعة</span></div>
<div class="stat"><b>1</b><span>محاكاة جاهزة الآن</span></div>
<div class="stat"><b>∞</b><span>مفتوح للكل، من غير تسجيل</span></div>
</div>
</div></section>
<section><div class="wrap">
<div class="sec-head"><div><div class="kicker">الأقسام</div><h2>ابدأ من اللي محتاجه</h2><p>كل قسم مبني على أساس هندسي، وبيمشي معاك من أول المبدأ لحد الفحص العملي.</p></div></div>
<div class="cards">{''.join(cards)}</div>
</div></section>
<section><div class="wrap">
<div class="sec-head"><div><div class="kicker">أحدث الدروس</div><h2>ادخل على طول</h2></div><a class="btn gho" href="mechanics/">كل الدروس ←</a></div>
<div class="rows">{latest}</div>
</div></section>
<section><div class="wrap">
<div class="sec-head"><div><div class="kicker">المحاكاة</div><h2>العربية قدامك، بتتفك قطعة قطعة</h2><p>اختار نوع العربية، دوّر حوالين المجسم، واضغط على أي قطعة تشوف اسمها ووظيفتها وشرحها.</p></div></div>
<div class="cards">
<a class="card" href="sim/"><div class="ico"><svg viewBox="0 0 24 24">{ICONS["cube"]}</svg></div><h3>مجسم 3D بيتفك</h3><p>سيدان، هاتشباك، SUV، بيك أب، ديزل، أوتوماتيك، هجين. كل قطعة بتتعزل لوحدها وتتعرف عليها.</p><div class="go">افتح المجسم ←</div></a>
<a class="card" href="engine-cycle/"><div class="ico"><svg viewBox="0 0 24 24">{ICONS["engine"]}</svg></div><h3>دورة الشوط الرباعي</h3><p>الاشواط الأربعة بالرسم: السحب والضغط والاشتعال والعادم، وليه كل شوط بيعمل إيه.</p><div class="go">افتح الدرس ←</div></a>
<a class="card" href="brakes/"><div class="ico"><svg viewBox="0 0 24 24">{ICONS["gauge"]}</svg></div><h3>الفرامل بالحساب</h3><p>من الدواسة للعجلة: القوة والضغط والمسافة، وإيه اللي بيخلي الفرامل تضعف.</p><div class="go">افتح الدرس ←</div></a>
</div>
</div></section>
</main>"""
    return head(f'{SITE} — كل حاجة في العربية، مشروحة', SITE_DESC, root, "home") + nav("home", root) + body + footer(root)

def main():
    # lessons
    for i, les in enumerate(LESSONS):
        d = BASE / les["slug"]
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(render_lesson(les, i), encoding="utf-8")
    # sections
    for s in SECTIONS:
        if s["id"] == "sim":
            continue
        d = BASE / s["id"]
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(render_section(s), encoding="utf-8")
    (BASE / "index.html").write_text(render_home(), encoding="utf-8")
    # the zero-to-professional path
    import pathpage as _pp
    _pd = BASE / "path"; _pd.mkdir(exist_ok=True)
    (_pd / "index.html").write_text(_pp.page(head, nav, footer, "../", LESSONS), encoding="utf-8")
    # the fault challenge
    import challenge as _ch
    _cd = BASE / "challenge"; _cd.mkdir(exist_ok=True)
    (_cd / "index.html").write_text(_ch.page(head, nav, footer, "../"), encoding="utf-8")
    # catalog
    import json as _json
    from catalog import ALL_MODELS as _AM
    _rows = []
    for _mk, _m in _AM:
        _rows.append({"slug": _m["slug"], "make": _mk["ar"], "name": _m["ar"], "en": _m["en"],
                      "year": _m["year"], "body": _m["body"], "mesh": _m["mesh"], "L": _m["L"], "W": _m["W"], "H": _m["H"],
                      "wb": _m["wb"], "track": _m["track"], "wr": _m["wheelR"],
                      "hp": _m["hp"], "nm": _m["nm"], "cc": _m["cc"], "gear": _m["gear"],
                      "weight": _m["weight"], "acc": _m["acc"], "drive": _m["drive"], "eng": _m["eng"],
                      "sil": _m.get("sil"), "cabT": _m.get("cabT")})
    _js = "export const MODELS = " + _json.dumps(_rows, ensure_ascii=False) + ";\n"
    (BASE / "assets" / "models.js").write_text(_js, encoding="utf-8")
    # cache-bust the catalog import by content, so a changed catalog never serves stale
    import hashlib as _hl, re as _re
    _v = _hl.md5(_js.encode("utf-8")).hexdigest()[:8]
    _sx = BASE / "sim" / "index.html"
    _html = _sx.read_text(encoding="utf-8")
    _html2 = _re.sub(r"models\.js\?v=[A-Za-z0-9]+", "models.js?v=" + _v, _html)
    if _html2 != _html:
        _sx.write_text(_html2, encoding="utf-8")
    import shutil as _sh
    if (BASE / "cars").exists():
        _sh.rmtree(BASE / "cars")
    (BASE / "cars").mkdir(exist_ok=True)
    _all = BASE / "pages" / "cars-all.html"
    if _all.exists():
        (BASE / "cars" / "all").mkdir(parents=True, exist_ok=True)
        _sh.copyfile(_all, BASE / "cars" / "all" / "index.html")
    (BASE / "cars" / "index.html").write_text(
        head(f'كتالوج العربيات — {SITE}', 'ماركات وموديلات بأرقامها المنشورة، ومجسم 3D لكل موديل.', "../", "cars")
        + nav("cars", "../") + carmod.index_page(head, nav, footer) + footer("../"), encoding="utf-8")
    # engine family catalogue on the real Wikimedia cutaways
    import engines as _en
    _ed = BASE / "engines"; _ed.mkdir(exist_ok=True)
    (_ed / "index.html").write_text(
        head(f'كتالوج عائلات المواتير — {SITE}',
             'صور مقطعية حقيقية مرخصة لكل عائلة موتور، بمقاساتها وترتيب إشعالها وأعطالها وأكوادها.',
             "../", "engines") + nav("engines", "../") + _en.index_page("../") + footer("../"), encoding="utf-8")
    for _f in _en.FAMILIES:
        _d = _ed / _f["slug"]; _d.mkdir(exist_ok=True)
        (_d / "index.html").write_text(
            head(f'{_f["name"]} — {SITE}', _f["what"], "../../", "engines")
            + nav("engines", "../../") + _en.family_page(_f, "../../") + footer("../../"), encoding="utf-8")
    # catalogue pages from the official EPA dataset
    import carspecs as _cs
    _sp = BASE / "cars" / "specs"
    _sp.mkdir(parents=True, exist_ok=True)
    (_sp / "index.html").write_text(_cs.page(head, nav, footer, "../../"), encoding="utf-8")
    for mk, m in carmod.ALL_MODELS:
        d = BASE / "cars" / m["slug"]
        d.mkdir(exist_ok=True)
        title = f"{mk['ar']} {m['ar']} — {SITE}"
        (d / "index.html").write_text(
            head(title, f"مواصفات {mk['ar']} {m['ar']} {m['year']} وأرقامها، ومجسم 3D بأبعادها.", "../../", "cars")
            + nav("cars", "../../") + carmod.model_page(mk, m, head, nav, footer, "../../") + footer("../../"), encoding="utf-8")
    # sitemap
    urls = ([f"{SITE_URL}/"] + [f"{SITE_URL}/{l['slug']}/" for l in LESSONS]
            + [f"{SITE_URL}/{s['id']}/" for s in SECTIONS]
            + [f"{SITE_URL}/cars/", f"{SITE_URL}/cars/all/", f"{SITE_URL}/cars/specs/"] + [f"{SITE_URL}/cars/{m['slug']}/" for _mk, m in carmod.ALL_MODELS]
            + [f"{SITE_URL}/engines/"] + [f"{SITE_URL}/engines/{f['slug']}/" for f in _en.FAMILIES]
            + [f"{SITE_URL}/sim/", f"{SITE_URL}/path/", f"{SITE_URL}/challenge/"])
    seen = set(); urls = [u for u in urls if not (u in seen or seen.add(u))]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    (BASE / "sitemap.xml").write_text(sm, encoding="utf-8")
    print(f"OK pages={len(LESSONS)+len(SECTIONS)+1}")

if __name__ == "__main__":
    main()
