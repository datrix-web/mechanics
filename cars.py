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
        ("المسار (تقريبي)", f"{fmt(m['track'])} مم" if m.get("track") else "مش منشور في المصدر"),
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
<p style="margin:14px 0 0"><a class="chip on" href="all/" style="display:inline-block;text-decoration:none">كل ماركة وكل موديل (407 ماركة · 4834 موديل) ←</a>
<a class="chip on" href="specs/" style="display:inline-block;text-decoration:none;margin-inline-start:8px">مواصفات المحرك والفتيس والاستهلاك من EPA ←</a></p>
<div class="carsbar">
  <input id="q" type="search" placeholder="اكتب ماركة أو موديل…" aria-label="بحث">
  <button class="chip on" data-make="all">الكل</button>
  {makes_html}
</div>
<div class="rows" id="carsrows">{rows}</div>
<div class="honest" style="margin-top:16px"><b>الشكل المعروض في المجسم</b>
الجسم جسم عائلة مرخّص CC0 1.0 من tevy.dev، متحجّم على أبعاد الموديل ده الحقيقية (طول وعرض وارتفاع وقاعدة عجلات ومسار). <strong>هو مش جسم المصنع ولا نسخة مطابقة لخطوط الموديل</strong>: خط السقف وزوايا القوايم وانحدار الكبوت شكل تقريبي. الأرقام والمواصفات حقيقية، والشكل هو التقريب.</div>
<p class="note-small" style="margin-top:18px">الأرقام دي مواصفات الموديل العالمي للسنة المذكورة من بيانات الشركة. فئات السوق المصري قد تختلف في التجهيز والسعر. المجسم ثلاثي الأبعاد مبني على جسم مرخّص CC0 1.0 من tevy.dev لعائلة الجسم، متحجّم على مقاسات الموديل نفسه (طول وعرض وارتفاع وقاعدة عجلات ومسار). مش سكان مصنع مرخّص ولا نسخة مطابقة للموديل.</p>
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

def family_peers(m, n=4):
    """other studied models in the same body family, closest in length, for a real comparison"""
    peers = [(mk2, m2) for mk2, m2 in ALL_MODELS if m2["body"] == m["body"] and m2["slug"] != m["slug"]]
    peers.sort(key=lambda t: abs(t[1]["L"] - m["L"]))
    return peers[:n]

def model_page(mk, m, head, nav, footer, root="../"):
    rows = spec_rows(m)
    pw, sp, tl = derived(m)
    trs = "".join(f"<tr><th>{esc(k)}</th><td>{esc(v)}</td></tr>" for k, v in rows)
    peers = family_peers(m)
    peer_rows = "".join(
        f'<tr><td><a href="{root}cars/{esc(pm["slug"])}/">{esc(pmk["ar"])} {esc(pm["ar"])}</a></td>'
        f'<td>{fmt(pm["L"])}</td><td>{fmt(pm["weight"])}</td><td>{fmt(pm["hp"])}</td><td>{fmt(pm["acc"])}</td></tr>'
        for pmk, pm in peers)
    body_ar = BODY_AR.get(m["body"], m["body"])
    body = f"""<main class="wrap lesson">
<div class="crumb"><a href="{root}index.html">الرئيسية</a> / <a href="{root}cars/">العربيات</a> / <span>{esc(mk['ar'])} {esc(m['ar'])}</span></div>
<h1>{esc(mk['ar'])} {esc(m['ar'])}</h1>
<p class="sub">{esc(BODY_AR.get(m['body'], m['body']))} · موديل {m['year']} · {esc(m['eng'])} · {fmt(m['hp'])} حصان · {esc(m['gear'])}</p>
<div class="tags"><span>{esc(m['drive'])}</span><span>{esc(m['fuel'])}</span><span>{fmt(m['weight'])} كجم</span></div>
<div class="callout" style="margin-top:18px"><b class="t">شكل المجسم: تقريبي</b>
الجسم المعروض في المجسم هو جسم عائلة مرخّص CC0 1.0 متحجّم على أبعاد {esc(mk['ar'])} {esc(m['ar'])} الحقيقية (طول وعرض وارتفاع وقاعدة عجلات ومسار). <strong>هو مش جسم المصنع ولا نسخة مطابقة لخطوط الموديل ده.</strong> الأرقام في الصفحة حقيقية، والشكل تقريب.</div>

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

<h2 id="family">نفس العيلة، أرقام مختلفة</h2>
<p>أقرب الموديلات لنفس عيلة الجسم ({body_ar}) مرتبة بالطول. الفرق بينهم في الأرقام هو اللي بيحدد إحساس العربية: أطول وأثقل معناها ثبات أعلى وتسارع أقل بنفس المحرك.</p>
<table><thead><tr><th>الموديل</th><th>الطول</th><th>الوزن</th><th>القدرة</th><th>0–100</th></tr></thead><tbody>{peer_rows}</tbody></table>
<p class="note-small">كل الأرقام دي من صفحات الموديلات الكاملة في الموقع، مش تقديرات.</p>

<h2 id="sim">المحاكاة على أرقام الموديل ده</h2>
<p>المجسم ثلاثي الأبعاد بيستخدم جسم عائلة مرخّص CC0 1.0 من tevy.dev، متحجّم على أبعاد الموديل دي: الطول والعرض والارتفاع وقاعدة العجلات والمسار. الجسم ده <strong>مش موديل مصنع مرخّص</strong> ولا نسخة مطابقة لخطوط الموديل، فهو شكل حقيقي لعربية من نفس العيلة بأبعاد الموديل الحقيقية.</p>
<p><a class="btn pri" href="{root}sim/?model={esc(m['slug'])}">افتح العربية في المجسم 3D ←</a></p>

<h2 id="credit">المجسم ثلاثي الأبعاد</h2>
<p class="note-small">القشرة الخارجية جسم مرخّص CC0 1.0 من tevy.dev (https://tevy.dev/models/)، واحد لكل عائلة جسم، ومتحجّم على أبعاد الموديل ده. التفكيك بيستخدم أجزاء القشرة المسمّاة نفسها: أبواب، كبوت، شنطة، زجاج، عجل، فرامل، صالون. القشرة نفسها مقفولة من تحت ومن جوه، فمفيش فيها شاسيه ولا محرك، وده اللي بنعمله بنفسنا: شاسيه وعادم وحوض محرك <strong>مجسّمين موديل</strong> على مقاسات العربية نفسها، مش سكان ولا قطع مصنع حقيقية. الرسم بيبان في وضع الرفع (الشاسيه والعادم) وفي فتح المحرك (الكبوت بيتشال والحوض بيبان).</p>

<h2 id="note">قبل ما تعتمد على الأرقام</h2>
<div class="callout warn"><b class="t">اقرأ ده</b>
الأرقام المنشورة هنا هي مواصفات الموديل العالمي لسنة الموديل المذكورة. السوق المصري بيختلف في الفئات والتجهيز وأحيانًا في المحرك نفسه، فاعتبر الرقم مرجع للمقارنة، وارجع لكتالوج الوكيل لو محتاج رقم دقيق لعربية معينة.
</div>
</div>
</main>"""
    return body
