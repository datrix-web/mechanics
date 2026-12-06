# -*- coding: utf-8 -*-
"""Catalog pages: /cars/ index and one page per model."""
import html
from catalog import MAKES, ALL_MODELS

def esc(t): return html.escape(str(t), quote=False)

BODY_AR = {"sedan":"سيدان","hatch":"هاتشباك","suv":"SUV","pickup":"بيك أب","van":"فان","coupe":"كوبيه"}

def fmt(n):
    if n is None: return "—"
    if isinstance(n, float): return ("%.1f" % n).rstrip("0").rstrip(".")
    return f"{n:,}".replace(",", "٬")

def spec_rows(m):
    rows = [
        ("الطول", f"{fmt(m['L'])} مم"),
        ("العرض", f"{fmt(m['W'])} مم"),
        ("الارتفاع", f"{fmt(m['H'])} مم"),
        ("قاعدة العجلات", f"{fmt(m['wb'])} مم"),
        ("المسار (تقريبي)", f"{fmt(m['track'])} مم"),
        ("سعة المحرك", f"{fmt(m['cc'])} سم³"),
        ("القدرة", f"{fmt(m['hp'])} حصان عند {fmt(m['hpRpm'])} لفة"),
        ("العزم", f"{fmt(m['nm'])} نيوتن·متر عند {fmt(m['nmRpm'])} لفة"),
        ("ناقل الحركة", m["gear"]),
        ("الدفع", m["drive"]),
        ("الوزن", f"{fmt(m['weight'])} كجم"),
        ("التسارع 0–100", f"{fmt(m['acc'])} ثانية (رقم الشركة)"),
    ]
    return rows

def derived(m):
    pw = m["hp"] / (m["weight"] / 1000.0)
    sp = m["hp"] / (m["cc"] / 1000.0)
    tl = m["nm"] / (m["cc"] / 1000.0)
    return pw, sp, tl

def card(mk, m):
    return f"""<a class="row" href="../cars/{esc(m['slug'])}/">
<span class="n">{esc(mk['ar'])[:2]}</span>
<div><h4>{esc(mk['ar'])} {esc(m['ar'])}</h4>
<p>{esc(BODY_AR.get(m['body'], m['body']))} · {m['year']} · {esc(m['eng'])} · {fmt(m['hp'])} حصان · {esc(m['gear'])}</p></div>
<span class="tag ready">{fmt(m['acc'])}ث</span></a>"""

def index_page(head, nav, footer, root="../"):
    makes_html = "".join(
        f'<button class="chip mk" data-make="{esc(mk["slug"])}">{esc(mk["ar"])}</button>' for mk in MAKES)
    rows = "".join(card(mk, m) for mk, m in ALL_MODELS)
    body = f"""<main class="wrap lesson">
<div class="crumb"><a href="{root}index.html">الرئيسية</a> / <span>العربيات</span></div>
<h1>كتالوج العربيات</h1>
<p class="sub">{len(MAKES)} ماركة و{len(ALL_MODELS)} موديل بأرقامها المنشورة. اختار ماركة أو اكتب اسم العربية.</p>
<div class="tags"><span>الأبعاد الحقيقية</span><span>القدرة والعزم</span><span>ناقل الحركة والدفع</span></div>
<div class="carsbar">
  <input id="q" type="search" placeholder="اكتب ماركة أو موديل…" aria-label="بحث">
  <button class="chip on" data-make="all">الكل</button>
  {makes_html}
</div>
<div class="rows" id="carsrows">{rows}</div>
<p class="note-small" style="margin-top:18px">الأرقام دي مواصفات الموديل العالمي للسنة المذكورة من بيانات الشركة. فئات السوق المصري قد تختلف في التجهيز والسعر. المجسم ثلاثي الأبعاد مبني على جسم مرخّص CC BY 4.0 (أقرب شكل من مجموعة Realistic Cars)، والأبعاد والنسب متظبطة على مقاسات الموديل نفسه (طول وعرض وارتفاع وقاعدة عجلات ومسار وقطر عجل) — مش سكان مصنع مرخّص.</p>
</main>
<script>
(function(){{
  var q=document.getElementById('q'), rows=[].slice.call(document.querySelectorAll('#carsrows .row'));
  var chips=[].slice.call(document.querySelectorAll('.chip.mk'));
  var make='all';
  function apply(){{
    var t=(q.value||'').trim();
    rows.forEach(function(r){{
      var okMake = make==='all' || r.getAttribute('data-make')===make;
      var okText = !t || r.textContent.indexOf(t)>-1;
      r.style.display = (okMake && okText) ? '' : 'none';
    }});
  }}
  chips.forEach(function(c){{ c.onclick=function(){{ chips.forEach(function(x){{x.classList.remove('on')}}); c.classList.add('on'); make=c.getAttribute('data-make'); apply(); }}; }});
  q.addEventListener('input', apply);
  rows.forEach(function(r,i){{ r.setAttribute('data-make', (r.querySelector('h4').textContent.split(' ')[0])); }});
}})();
</script>"""
    return body

def model_page(mk, m, head, nav, footer, root="../"):
    rows = spec_rows(m)
    pw, sp, tl = derived(m)
    trs = "".join(f"<tr><th>{esc(k)}</th><td>{esc(v)}</td></tr>" for k, v in rows)
    body = f"""<main class="wrap lesson">
<div class="crumb"><a href="{root}index.html">الرئيسية</a> / <a href="{root}cars/">العربيات</a> / <span>{esc(mk['ar'])} {esc(m['ar'])}</span></div>
<h1>{esc(mk['ar'])} {esc(m['ar'])}</h1>
<p class="sub">{esc(BODY_AR.get(m['body'], m['body']))} · موديل {m['year']} · {esc(m['eng'])} · {fmt(m['hp'])} حصان · {esc(m['gear'])}</p>
<div class="tags"><span>{esc(m['drive'])}</span><span>{esc(m['fuel'])}</span><span>{fmt(m['weight'])} كجم</span></div>

<div class="cards" style="margin-top:26px;grid-template-columns:repeat(4,1fr)">
<div class="card"><h3>{fmt(m['hp'])}</h3><p>حصان عند {fmt(m['hpRpm'])} لفة</p></div>
<div class="card"><h3>{fmt(m['nm'])}</h3><p>نيوتن·متر عند {fmt(m['nmRpm'])} لفة</p></div>
<div class="card"><h3>{fmt(m['acc'])} ث</h3><p>تسارع 0–100 كم/س</p></div>
<div class="card"><h3>{fmt(m['cc'])}</h3><p>سم³ سعة المحرك</p></div>
</div>

<div class="prose">
<h2 id="specs">المواصفات</h2>
<table><tbody>{trs}</tbody></table>

<h2 id="derived">أرقام محسوبة من المواصفات</h2>
<ul>
<li><strong>قدرة لكل طن:</strong> {pw:.0f} حصان/طن — الرقم ده بيقولك العربية حاسة نفسها خفيفة ولا تقيلة أكتر من رقم القدرة لوحده.</li>
<li><strong>قدرة لكل لتر:</strong> {sp:.0f} حصان/لتر — مؤشر على درجة «شد» المحرك. فوق 90 حصان/لتر معناه محرك مضغوط أو تيربو.</li>
<li><strong>عزم لكل لتر:</strong> {tl:.0f} نيوتن·متر/لتر — فوق 100 معناه محرك بيضغط عالي أو تيربو.</li>
</ul>

<h2 id="sim">المحاكاة على أرقام الموديل ده</h2>
<p>المجسم ثلاثي الأبعاد بيستخدم جسم مرخّص CC BY 4.0 من مجموعة Realistic Cars، متظبط على أبعاد الموديل دي بالظبط: الطول والعرض والارتفاع وقاعدة العجلات والمسار وقطر العجل. الجسم المختار هو أقرب شكل من المجموعة المتاحة، فهو <strong>مش موديل مصنع مرخّص</strong> ولا نسخة مطابقة — الأبعاد حقيقية، وخط السقف والكبوت تقريب.</p>
<p><a class="btn pri" href="{root}sim/?model={esc(m['slug'])}">افتح العربية في المجسم 3D ←</a></p>

<h2 id="credit">المجسم ثلاثي الأبعاد</h2>
<p class="note-small">القشرة الخارجية مبنية على مجسم مرخّص CC BY 4.0: "Realistic Cars" by vinish.dev (https://vinish.dev/free-3d-models/)، وتم تغيير الأبعاد والنسب لتناسب أبعاد هذا الموديل. الأجزاء الميكانيكية الداخلية (محرك، فتيس، تبريد، عادم) نماذج هندسية مبنية برمجيًا للشرح، مش قطع مصنع.</p>

<h2 id="note">قبل ما تعتمد على الأرقام</h2>
<div class="callout warn"><b class="t">اقرأ ده</b>
الأرقام المنشورة هنا هي مواصفات الموديل العالمي لسنة الموديل المذكورة. السوق المصري بيختلف في الفئات والتجهيز وأحيانًا في المحرك نفسه، فاعتبر الرقم مرجع للمقارنة، وارجع لكتالوج الوكيل لو محتاج رقم دقيق لعربية معينة.
</div>
</div>
</main>"""
    return body
