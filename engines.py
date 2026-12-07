# -*- coding: utf-8 -*-
"""Engine family catalogue pages for ENG:Datrix.

Real photographs from Wikimedia Commons, licence and attribution on every page,
specs per family, the faults that family is known for, and the engine codes that
sit inside it. Hotspots are placed only where the component is visible in the
photograph and was checked by eye; families without verified hotspots say so.
"""
import html
from families import FAMILIES, CODES

def esc(t):
    return html.escape(str(t), quote=False)

# label, x%, y% — placed by eye on the published photograph
HOT = {
    "inline-4": [
        ("غطا الكامات والكامة", 47, 9),
        ("البستم", 30, 33),
        ("البيل", 30, 47),
        ("عمود الكرنك", 52, 56),
        ("الحدافة", 88, 45),
        ("ترس/سير التوقيت", 19, 76),
        ("حوض الزيت", 45, 85),
    ],
    "inline-6": [
        ("وش الأسطوانة", 35, 23),
        ("الكامات والصمامات", 58, 35),
        ("البستم", 40, 45),
        ("عمود الكرنك", 45, 72),
        ("حوض الزيت", 45, 87),
        ("ترس التوقيت", 84, 62),
    ],
    "v6": [
        ("الأسطوانة المقطوعة", 55, 30),
        ("رشاش الحقن المباشر", 77, 38),
        ("وش الأسطوانة", 30, 24),
        ("مسامير الوش", 60, 16),
        ("مجمع السحب", 12, 40),
        ("غطا الزيت", 70, 68),
    ],
    "v8": [
        ("سوست الصمامات", 34, 17),
        ("الرشاش", 48, 24),
        ("مسامير الوش", 37, 33),
        ("فتحات السحب", 44, 37),
        ("البستم", 50, 52),
        ("جدار الأسطوانة", 41, 62),
    ],
    "flat-four": [
        ("البستم", 30, 37),
        ("الأسطوانة وزعانف التبريد", 18, 20),
        ("وش الأسطوانة المقطوع", 40, 22),
        ("عمود الكرنك", 49, 43),
        ("غطا الزيت", 79, 40),
        ("حوض الزيت", 50, 92),
    ],
    "flat-six": [
        ("البستم", 37, 18),
        ("الأسطوانة المقطوعة", 28, 20),
        ("شمعة الإشعال", 55, 36),
        ("عمود الكامات", 78, 35),
        ("سلسلة التوقيت", 55, 63),
        ("ترس الكرنك", 48, 72),
        ("سوست الصمامات", 72, 10),
    ],
    "common-rail-diesel": [
        ("التربو", 52, 25),
        ("الرشاشات", 33, 30),
        ("وش الأسطوانة", 33, 38),
        ("البستم والأسطوانة", 35, 48),
        ("عمود الكرنك", 30, 70),
        ("فلتر الهوا", 75, 75),
    ],
    "hybrid-drive": [
        ("مسار الكهرباء", 25, 45),
        ("الموتور/المولد الكهربائي", 40, 44),
        ("مسار البنزين", 65, 64),
        ("شرح مراحل التشغيل", 55, 18),
    ],
    "ev-motor": [
        ("عمود الدوران", 88, 43),
        ("أطراف التوصيل", 40, 42),
        ("جسم الموتور", 60, 45),
        ("لوحة البيانات", 52, 37),
        ("شبكة التهوية", 32, 60),
        ("قواعد التثبيت", 24, 72),
    ],
}

CSS = """
<style>
.eng-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:16px;margin:24px 0}
.eng-card{background:#0b1219;border:1px solid #1d2836;border-radius:14px;overflow:hidden;text-decoration:none;color:inherit;display:block}
.eng-card img{width:100%;height:150px;object-fit:cover;display:block;background:#0a0f15}
.eng-card .t{padding:10px 12px}
.eng-card h3{margin:0 0 4px;font-size:16px}
.eng-card p{margin:0;font-size:12px;color:#8fa3b6}
.fig-photo{position:relative;border-radius:14px;overflow:hidden;border:1px solid #1d2836;background:#0a0f15}
.fig-photo img{width:100%;display:block}
.hot{position:absolute;transform:translate(-50%,-50%);width:22px;height:22px;border-radius:50%;
     background:rgba(255,194,61,.9);border:2px solid #0a0f15;cursor:pointer}
.hot span{position:absolute;top:24px;right:-10px;white-space:nowrap;background:#0b1219;border:1px solid #2a3947;
     color:#dbe4ee;font-size:12px;padding:3px 7px;border-radius:8px;display:none}
.hot:hover span,.hot.on span{display:block}
.lic{font-size:12px;color:#7f93a6;margin-top:8px;line-height:1.7}
.codes{width:100%;border-collapse:collapse;font-size:13px}
.codes th,.codes td{border-bottom:1px solid #1d2836;padding:8px 6px;text-align:right}
.codes th{color:#9fd6ff;font-weight:600}
</style>
"""

def index_page(root="../"):
    cards = []
    for f in FAMILIES:
        tag = ' <span class="tag soon">صورة بديلة</span>' if f.get("placeholder") else ""
        cards.append(
            f'<a class="eng-card" href="{f["slug"]}/"><img src="{root}assets/engines/{f["img"]}?v=2" alt="{esc(f["title"])}" loading="lazy">'
            f'<div class="t"><h3>{esc(f["name"])}{tag}</h3><p>{esc(f["lic"])}</p></div></a>')
    return f"""{CSS}
<main class="wrap lesson">
<div class="crumb"><a href="{root}index.html">الرئيسية</a> / <span>المواتير</span></div>
<h1>كتالوج عائلات المواتير</h1>
<p class="sub">كل عائلة بصورة مقطعية مرخصة من ويكيميديا كومنز، مع مقاساتها وترتيب إشعالها والأعطال المشهورة فيها، وبعدها أكواد المواتير اللي جوه العائلة بمواصفاتها.</p>
<div class="callout"><b class="t">قبل ما تبدأ</b>الصور هنا مرخصة من ويكيميديا كومنز: أغلبها صور فوتوغرافية حقيقية، وصورة الـ4 سلندر رسم 3D مرخص مش صورة فوتوغرافية. وكل صورة مكتوب تحتها ترخيصها واسم صاحبها. الأرقام (قطر/شوط/انضغاط) هي المدى الشائع للعائلة، مش رقم موتور عربيتك بالتحديد — ورقم موتورك بالتحديد هتلاقيه في كود الموتور جوه العائلة.</div>
<div class="eng-grid">{''.join(cards)}</div>
</main>"""

def family_page(f, root="../../"):
    hot = HOT.get(f["slug"], [])
    standin = ('<div class="callout warn"><b class="t">الصورة بديلة</b>الصورة اللي فوق مش صورة للعائلة دي؛ '
               'دي أقرب صورة مقطعية مرخصة موجودة، ولسه بدور على صورة حقيقية للعائلة. '
               'المقاسات والأكواد والأعطال تحت بتاعة العائلة نفسها.</div>') if f.get("placeholder") else ""
    if f["slug"] == "inline-4":
        realnote = ('<div class="callout"><b class="t">إيه الحقيقي وإيه تقريبي</b>الصورة رسم 3D مرخص لمقطع موتور 4 سلندر، '
                    'مش صورة فوتوغرافية، لكنها بتوضح الأجزاء الحقيقية في مكانها. المقاسات مدى شائع للعائلة. أكواد المواتير أرقام مصنع منشورة.</div>')
    elif f.get("placeholder"):
        realnote = ('<div class="callout"><b class="t">إيه الحقيقي وإيه تقريبي</b>الصورة بديلة ومش للعائلة دي، '
                    'والمقاسات مدى شائع للعائلة. أكواد المواتير أرقام مصنع منشورة.</div>')
    else:
        realnote = ('<div class="callout"><b class="t">إيه الحقيقي وإيه تقريبي</b>الصورة فوتوغرافية حقيقية لموتور بهذا الشكل، '
                    'لكنها مش بالضرورة نفس الكود اللي تحت. المقاسات مدى شائع للعائلة. أكواد المواتير أرقام مصنع منشورة.</div>')
    dots = "".join(
        f'<button class="hot" style="left:{x}%;top:{y}%" onclick="this.classList.toggle(\'on\')" aria-label="{esc(lbl)}"><span>{esc(lbl)}</span></button>'
        for lbl, x, y in hot)
    hotnote = ("" if hot else
               '<div class="callout warn"><b class="t">الهوت سبوت لسه</b>النقط التفاعلية على الصورة دي لسه متحطتش، لأنها بتتحط بالعين على الصورة نفسها. الصورة والمقاسات والأعطال كلها جاهزة.</div>')
    specs = "".join(f"<tr><th>{esc(k)}</th><td>{esc(v)}</td></tr>" for k, v in f["specs"])
    faults = "".join(f"<li>{esc(x)}</li>" for x in f["faults"])
    rows = CODES.get(f["slug"], [])
    code_rows = "".join(
        f"<tr><td><b>{esc(c)}</b></td><td>{esc(cc)}</td><td>{esc(mk)}</td><td>{esc(hp)}</td><td>{esc(nm)}</td><td>{esc(tm)}</td><td>{esc(inj)}</td><td>{esc(mod)}</td></tr>"
        for c, cc, mk, hp, nm, tm, inj, mod in rows)
    codes_html = (f"""<h2 id="codes">أكواد المواتير في العائلة دي</h2>
<p>المواصفات دي أرقام المصنع للكود نفسه. الموديلات المذكورة أمثلة مش حصر.</p>
<table class="codes"><thead><tr><th>الكود</th><th>السعة (لتر)</th><th>الماركة</th><th>القدرة</th><th>العزم</th><th>التوقيت</th><th>الحقن</th><th>موديلات</th></tr></thead><tbody>{code_rows}</tbody></table>"""
                 if code_rows else '<h2 id="codes">أكواد المواتير</h2><p>أكواد العائلة دي هتتضاف في التحديث الجاي.</p>')
    return f"""{CSS}
<main class="wrap lesson">
<div class="crumb"><a href="{root}index.html">الرئيسية</a> / <a href="{root}engines/">المواتير</a> / <span>{esc(f["name"])}</span></div>
<h1>{esc(f["name"])}</h1>
<p class="sub">{esc(f["what"])}</p>
{standin}
<figure class="fig-photo">
<img src="{root}assets/engines/{f["img"]}?v=2" alt="{esc(f["title"])}">
{dots}
<figcaption class="lic"><b>الصورة:</b> {esc(f.get("imgwhat",""))} — {esc(f["title"])} — الترخيص: {esc(f["lic"])} — المصدر: {esc(f["by"])} — <a href="{esc(f["src"])}" target="_blank" rel="noopener">صفحة الصورة على كومنز</a>. الصورة مرخصة بنفس شروط ترخيصها المذكور، والتعديل الوحيد هو القص وتغيير المقاس.</figcaption>
</figure>
{hotnote}
<h2 id="specs">مقاسات العائلة</h2>
<table><tbody>{specs}</tbody></table>
<h2 id="faults">أعطال مشهورة في العائلة</h2>
<ul>{faults}</ul>
{codes_html}
<h2 id="lessons">دروس ليها علاقة</h2>
<ul>
<li><a href="{root}engine-parts/">أجزاء المحرك: مين بيعمل إيه</a></li>
<li><a href="{root}engine-cycle/">دورة المحرك الأربعة أشواط</a></li>
<li><a href="{root}faults/">الأعطال: من الشكوى للتشخيص</a></li>
</ul>
{realnote}
</main>"""
