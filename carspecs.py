# -*- coding: utf-8 -*-
"""Catalogue pages built from the official US EPA fuel-economy dataset.

Every figure here comes from https://www.fueleconomy.gov/feg/epadata/vehicles.csv.zip
(the dataset the EPA publishes for its own ratings). Nothing is filled in from memory:
a model the dataset does not cover simply is not on this page, and exterior dimensions
are shown only for the models whose maker-published figures the site already carries.
"""
import html
import json
from collections import Counter
from pathlib import Path

BASE = Path(__file__).parent
SRC = BASE / "data" / "epa-matched.json"

FUEL_AR = {
    "Regular Gasoline": "بنزين عادي",
    "Premium Gasoline": "بنزين 95",
    "Midgrade Gasoline": "بنزين 92",
    "Diesel": "ديزل",
    "Electricity": "كهرباء",
    "Premium or Regular Gasoline": "بنزين عادي أو 95",
    "Natural Gas": "غاز طبيعي",
    "E85": "إيثانول E85",
}
DRIVE_AR = {
    "Front-Wheel Drive": "أمامي",
    "Rear-Wheel Drive": "خلفي",
    "All-Wheel Drive": "رباعي دائم",
    "4-Wheel or All-Wheel Drive": "رباعي",
    "4-Wheel Drive": "رباعي",
    "Part-time 4-Wheel Drive": "رباعي جزئي",
    "2-Wheel Drive": "ثنائي",
}
CLASS_AR = {
    "Two Seaters": "مقعدين",
    "Minicompact Cars": "ميني كومباكت",
    "Subcompact Cars": "سوب كومباكت",
    "Compact Cars": "كومباكت",
    "Midsize Cars": "متوسطة",
    "Large Cars": "كبيرة",
    "Small Station Wagons": "ستيشن صغيرة",
    "Midsize Station Wagons": "ستيشن متوسطة",
    "Small SUVs": "SUV صغيرة",
    "Standard SUVs": "SUV قياسية",
    "Small Pickup Trucks": "بيك أب صغير",
    "Standard Pickup Trucks": "بيك أب قياسي",
    "Vans": "فان",
    "Minivans": "ميني فان",
    "Cargo Vans": "فان تحميل",
    "Passenger Vans": "فان ركاب",
    "Special Purpose Vehicles": "غرض خاص",
}


def esc(t):
    return html.escape(str(t), quote=False)


def _mpg_to_l100(v):
    """EPA rates in miles per US gallon; L/100 km is what the reader actually feels."""
    if not v:
        return None
    return 235.215 / v


def _rng(vals):
    vals = [v for v in vals if v]
    if not vals:
        return None
    lo, hi = min(vals), max(vals)
    return lo if lo == hi else (lo, hi)


def pinned_index():
    """Models whose maker-published dimensions the site already carries, keyed by make + first word."""
    try:
        from catalog import ALL_MODELS
    except Exception:
        return {}
    out = {}
    for mk, m in ALL_MODELS:
        key = (mk.get("en", "").lower(), m["en"].split()[0].lower())
        out.setdefault(key, (mk, m))
    return out


def load():
    if not SRC.exists():
        return {}
    return json.loads(SRC.read_text(encoding="utf-8"))


def summarise(rows):
    """One row per model: what the EPA says across every year it lists for that name."""
    displ = sorted({round(r["displ"], 1) for r in rows if r.get("displ")})
    cyl = sorted({r["cyl"] for r in rows if r.get("cyl")})
    trany = [t for t, _ in Counter(r["trany"] for r in rows if r.get("trany")).most_common(4)]
    drive = [d for d, _ in Counter(r["drive"] for r in rows if r.get("drive")).most_common(3)]
    fuel = [f for f, _ in Counter(r["fuel"] for r in rows if r.get("fuel")).most_common(3)]
    vc = Counter(r["vc"] for r in rows if r.get("vc")).most_common(1)
    years = sorted({r["y0"] for r in rows if r.get("y0")} | {r["y1"] for r in rows if r.get("y1")})
    city = _rng([x for r in rows for x in (r.get("city") or [])])
    hwy = _rng([x for r in rows for x in (r.get("hwy") or [])])
    comb = _rng([x for r in rows for x in (r.get("comb") or [])])
    return {
        "displ": displ, "cyl": cyl, "trany": trany, "drive": drive, "fuel": fuel,
        "vc": vc[0][0] if vc else "", "y0": years[0] if years else None,
        "y1": years[-1] if years else None,
        "city": city, "hwy": hwy, "comb": comb,
    }


def build_data():
    raw = load()
    out = []
    for make, models in raw.items():
        for model, rows in models.items():
            if not rows:
                continue
            s = summarise(rows)
            s["make"] = make
            s["model"] = model
            out.append(s)
    out.sort(key=lambda r: (r["make"].lower(), r["model"].lower()))
    return out


def _fmt_rng(v, unit, conv=None):
    if v is None:
        return "—"
    if isinstance(v, (list, tuple)):
        a, b = v
        return f"{conv(a) if conv else a}–{conv(b) if conv else b} {unit}"
    return f"{conv(v) if conv else v} {unit}"


def _l100(v):
    x = _mpg_to_l100(v)
    return None if x is None else round(x, 1)


TRAN_AR = (("Automatic", "أوتوماتيك"), ("Manual", "مانيوال"), ("Variable Speed", "CVT"))


def _trany_ar(t):
    for a, b in TRAN_AR:
        if t.startswith(a):
            return b + ((" " + t.split("(", 1)[1].rstrip(")")) if "(" in t else "")
    if "AV-S" in t:
        return "CVT " + t.split("(", 1)[1].rstrip(")") if "(" in t else "CVT"
    return t


def _dims(r, pinned):
    hit = pinned.get((r["make"].lower(), r["model"].split()[0].lower()))
    if not hit:
        return '<dd class="na">غير متاحة — مفيش رقم منشور للموديل ده عندنا</dd>'
    mk, m = hit
    return (f'<dd>{m["L"]} × {m["W"]} × {m["H"]} مم <span class="dim">(موديل {m["year"]})</span> '
            f'· <a href="../{esc(m["slug"])}/">صفحة الموديل</a></dd>')


def row_html(r, pinned=None):
    eng = []
    if r["displ"]:
        eng.append(" / ".join(f"{d:.1f}L" for d in r["displ"]))
    if r["cyl"]:
        eng.append(" / ".join(f"{c} سلندر" for c in r["cyl"]))
    _tr = []
    for t in r["trany"]:
        a = _trany_ar(t)
        if a not in _tr:
            _tr.append(a)
    trany = " · ".join(esc(a) for a in _tr) or "—"
    drive = " · ".join(esc(DRIVE_AR.get(d, d)) for d in r["drive"]) or "—"
    fuel = " · ".join(esc(FUEL_AR.get(f, f)) for f in r["fuel"]) or "—"
    cls = esc(CLASS_AR.get(r["vc"], r["vc"])) or "—"
    years = f'{r["y0"]}' if r["y0"] == r["y1"] else f'{r["y0"]}–{r["y1"]}'
    comb = _fmt_rng(r["comb"], "ميل/جالون", None)
    comb_l = _fmt_rng(r["comb"], "لتر/100كم", _l100)
    return f"""<div class="sp" data-make="{esc(r['make'].lower())}" data-text="{esc((r['make'] + ' ' + r['model']).lower())}">
<div class="sph"><b>{esc(r['make'])} {esc(r['model'])}</b><span class="yr">{esc(years)}</span></div>
<dl>
<dt>المحرك</dt><dd>{esc(' · '.join(eng)) or '—'}</dd>
<dt>ناقل الحركة</dt><dd>{trany}</dd>
<dt>الدفع</dt><dd>{drive}</dd>
<dt>الوقود</dt><dd>{fuel}</dd>
<dt>الفئة</dt><dd>{cls}</dd>
<dt>استهلاك EPA مدمج</dt><dd>{comb} <span class="dim">({comb_l})</span></dd>
<dt>الأبعاد الخارجية</dt>{_dims(r, pinned or {})}
</dl>
</div>"""


STYLE = """<style>
.specbar{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:14px 0 18px}
.specbar input{flex:1;min-width:220px;background:rgba(10,16,24,.9);border:1px solid var(--line2);color:var(--ink);border-radius:10px;padding:11px 14px;font-family:inherit;font-size:14px;outline:none}
.specbar input:focus{border-color:rgba(90,190,220,.55);box-shadow:0 0 0 3px rgba(90,190,220,.12)}
.specbar select{background:rgba(10,16,24,.9);border:1px solid var(--line2);color:var(--ink);border-radius:10px;padding:10px 12px;font-family:inherit;font-size:14px;max-width:240px}
.sp{border:1px solid var(--line);border-radius:14px;padding:14px 16px;margin-bottom:10px;background:rgba(8,13,20,.55)}
.sph{display:flex;justify-content:space-between;align-items:baseline;gap:10px;margin-bottom:8px}
.sph b{color:var(--ink);font-size:15px}
.sph .yr{font-size:12px;color:var(--mut)}
.sp dl{display:grid;grid-template-columns:max-content 1fr;gap:5px 14px;margin:0;font-size:13.5px}
.sp dt{color:var(--mut)}
.sp dd{margin:0;color:var(--ink2)}
.sp dd.na{color:var(--mut2)}
.sp .dim{color:var(--mut);font-size:12px}
.spc{font-size:13px;color:var(--mut);margin:0 0 10px}
</style>"""


def page(head, nav, footer, root="../"):
    data = build_data()
    makes = sorted({r["make"] for r in data}, key=str.lower)
    pinned = pinned_index()
    rows = "".join(row_html(r, pinned) for r in data)
    opts = "".join(f'<option value="{esc(m.lower())}">{esc(m)}</option>' for m in makes)
    body = f"""{STYLE}<main class="wrap lesson">
<div class="crumb"><a href="{root}index.html">الرئيسية</a> / <a href="{root}cars/">العربيات</a> / <span>مواصفات EPA</span></div>
<h1>مواصفات المحرك والفتيس والاستهلاك</h1>
<p class="sub">{len(data)} موديل من {len(makes)} ماركة، كل رقم فيهم من قاعدة بيانات وكالة الطاقة الأمريكية EPA الرسمية. الموديلات اللي القاعدة مش مغطياها مش موجودة هنا بدل ما نحط أرقام من دماغنا.</p>
<div class="tags"><span>المحرك والسلندر</span><span>ناقل الحركة</span><span>الدفع</span><span>فئة السيارة</span><span>استهلاك EPA</span></div>

<div class="callout warn" style="margin-top:22px"><b class="t">اقرأ ده قبل الأرقام</b>
الأرقام دي لسوق أمريكا (موديلات EPA)، لأنها القاعدة الرسمية الوحيدة اللي بتغطي الموديلات دي كلها بأرقام منشورة. الفئات المصرية بتختلف في المحرك والتجهيز، فخد الرقم كمرجع للمقارنة. الاستهلاك معروض بالميل لكل جالون زي ما EPA بتنشره، وبين قوسين محوّل لتر لكل 100 كم (235.215 ÷ الرقم). الأبعاد الخارجية مش على الصفحة دي: بنحطها بس للموديلات اللي عندنا رقم منشور ليها، والباقي مكتوب «غير متاحة» عن قصد — رقم غلط أسوأ من خانة فاضية.
</div>

<div class="specbar">
  <input id="q" type="search" placeholder="اكتب ماركة أو موديل…" aria-label="بحث">
  <select id="mk" aria-label="الماركة"><option value="all">كل الماركات</option>{opts}</select>
</div>
<p class="spc" id="cnt"></p>
<div id="rows">{rows}</div>
<p class="note-small" style="margin-top:18px">المصدر: EPA fueleconomy.gov، ملف vehicles.csv الرسمي (https://www.fueleconomy.gov/feg/epadata/vehicles.csv.zip). الأرقام مجمّعة لكل اسم موديل: أقل وأعلى قيمة عبر السنين اللي القاعدة بتذكرها.</p>
</main>
<script>
(function(){{
  var rows=[].slice.call(document.querySelectorAll('#rows .sp'));
  var q=document.getElementById('q'), mk=document.getElementById('mk'), cnt=document.getElementById('cnt');
  function apply(){{
    var t=(q.value||'').trim().toLowerCase(), m=mk.value, n=0;
    rows.forEach(function(r){{
      var ok=(m==='all'||r.dataset.make===m)&&(!t||r.dataset.text.indexOf(t)>-1);
      r.style.display=ok?'':'none'; if(ok)n++;
    }});
    cnt.textContent=n+' موديل معروض';
  }}
  q.addEventListener('input',apply); mk.addEventListener('change',apply); apply();
}})();
</script>"""
    title = "مواصفات EPA — المحرك والفتيس والاستهلاك"
    desc = f"{len(data)} موديل بمواصفات المحرك وناقل الحركة والدفع وفئة السيارة واستهلاك EPA، من قاعدة بيانات وكالة الطاقة الأمريكية الرسمية."
    return head(title, desc, root, "cars", "") + nav("cars", root) + body + footer(root)
