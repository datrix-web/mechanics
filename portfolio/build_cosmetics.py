#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds the cosmetics store demo: cosmetics/*.html

Run:  python3 portfolio/build_cosmetics.py
Static pages; the cart and the orders live in the browser.
"""
import os, html

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("OUT_DIR") or os.path.join(BASE, "cosmetics")
FONT = os.environ.get("FONT_PATH", "../../assets/fonts/cairo.css")
HOME = os.environ.get("HOME_LINK", "../../index.html")

C = {"ink": "#2a1a24", "ink2": "#6b5560", "mut": "#9c8791", "line": "#efdde3",
     "bg": "#fdf6f8", "card": "#ffffff", "acc": "#b3255f", "acc2": "#8f1c4b"}

SKIN = ["دهنية", "جافة", "مختلطة", "حساسة"]

PRODUCTS = [
    dict(slug="serum-vitc", name="سيروم فيتامين سي 15%", cat="عناية بالبشرة", kind="serum",
         price=420, old=480, size="30 مل", skin=["مختلطة", "دهنية"], rate=4.7, sold=356,
         concern="تفتيح",
         desc="سيروم مركّز بفيتامين سي ثابت 15% مع فيتامين هـ، بيوحّد لون البشرة ويقلل آثار الحبوب مع الاستخدام المنتظم.",
         specs=[("المادة الفعالة", "فيتامين سي 15% + فيتامين هـ"), ("الحجم", "30 مل"),
                ("الاستخدام", "صباحًا قبل المرطب"), ("نوع البشرة", "المختلطة والدهنية")]),
    dict(slug="serum-niacinamide", name="سيروم نياسيناميد 10%", cat="عناية بالبشرة", kind="serum",
         price=285, old=None, size="30 مل", skin=["دهنية", "مختلطة"], rate=4.5, sold=612,
         concern="مسام",
         desc="بيقلل إفراز الدهون ويضيّق المسام الواسعة، خفيف على البشرة وبيتمص بسرعة من غير لزوجة.",
         specs=[("المادة الفعالة", "نياسيناميد 10% + زنك"), ("الحجم", "30 مل"),
                ("الاستخدام", "مرة يوميًا"), ("نوع البشرة", "الدهنية والمختلطة")]),
    dict(slug="moisturizer-gel", name="مرطب جل خفيف", cat="عناية بالبشرة", kind="cream",
         price=340, old=390, size="50 مل", skin=["دهنية", "حساسة", "مختلطة"], rate=4.6, sold=488,
         concern="ترطيب",
         desc="جل مرطب بحمض الهيالورونيك والسيراميد، بيرطب من غير ما يسد المسام، ومناسب تحت المكياج.",
         specs=[("المادة الفعالة", "هيالورونيك + سيراميد"), ("الحجم", "50 مل"),
                ("الاستخدام", "صباحًا ومساءً"), ("نوع البشرة", "كل الأنواع")]),
    dict(slug="cleanser-foam", name="غسول رغوي للبشرة الدهنية", cat="عناية بالبشرة", kind="cleanser",
         price=195, old=None, size="150 مل", skin=["دهنية"], rate=4.3, sold=731,
         concern="تنظيف",
         desc="غسول بساليسيليك أسيد 2%، بينضف الدهون والعرق من غير ما يشّد البشرة، وبيساعد في تقليل الحبوب.",
         specs=[("المادة الفعالة", "ساليسيليك أسيد 2%"), ("الحجم", "150 مل"),
                ("الاستخدام", "مرتين يوميًا"), ("نوع البشرة", "الدهنية")]),
    dict(slug="sunscreen-50", name="واقي شمس SPF 50", cat="عناية بالبشرة", kind="tube",
         price=380, old=430, size="50 مل", skin=["كل الأنواع"], rate=4.8, sold=1042,
         concern="حماية",
         desc="واقي شمس خفيف بمعامل حماية 50، مفيش أثر أبيض على البشرة، ومناسب للاستخدام اليومي تحت الشمس.",
         specs=[("الحماية", "SPF 50 / PA++++"), ("الحجم", "50 مل"),
                ("الاستخدام", "كل 3 ساعات"), ("نوع البشرة", "كل الأنواع")]),
    dict(slug="mask-clay", name="ماسك طين أسبوعي", cat="عناية بالبشرة", kind="jar",
         price=165, old=210, size="100 جم", skin=["دهنية", "مختلطة"], rate=4.2, sold=298,
         concern="تنظيف",
         desc="ماسك طين كاولين بزيت شجرة الشاي، بيسحب الدهون الزايدة وبيهدي الحبوب، مرة أو مرتين في الأسبوع.",
         specs=[("المادة الفعالة", "طين كاولين + شجرة الشاي"), ("الحجم", "100 جم"),
                ("الاستخدام", "مرة أسبوعيًا"), ("نوع البشرة", "الدهنية والمختلطة")]),
    dict(slug="lipstick-matte", name="أحمر شفاه مطفي", cat="مكياج", kind="lipstick",
         price=240, old=None, size="3.5 جم", skin=["كل الأنواع"], rate=4.4, sold=520,
         concern="مكياج",
         desc="تركيبة مطفية خفيفة بتفضل ثابتة 8 ساعات، بدرجات مناسبة للبشرة المصرية، ومش بتنشف الشفايف.",
         specs=[("الدرجة", "روج طيني"), ("الحجم", "3.5 جم"), ("الثبات", "حتى 8 ساعات")]),
    dict(slug="mascara-wp", name="ماسكارا مقاومة للماء", cat="مكياج", kind="mascara",
         price=275, old=320, size="10 مل", skin=["كل الأنواع"], rate=4.5, sold=390,
         concern="مكياج",
         desc="فرشاة بتوصل لأصغر الرموش، بتطول وتكثّف من غير تكتل، ومقاومة للماء طول اليوم.",
         specs=[("النوع", "مقاومة للماء"), ("الحجم", "10 مل"), ("الأثر", "تطويل وتكثيف")]),
    dict(slug="shampoo-keratin", name="شامبو كيراتين", cat="شعر", kind="bottle",
         price=210, old=250, size="400 مل", skin=["كل الأنواع"], rate=4.1, sold=655,
         concern="شعر",
         desc="شامبو خالي من السلفات ببروتين الكيراتين، بينضف الشعر المصبوغ من غير ما يسحب لونه.",
         specs=[("المادة الفعالة", "كيراتين + بانثينول"), ("الحجم", "400 مل"),
                ("خالي من", "السلفات والبارابين")]),
    dict(slug="perfume-oud", name="برفان عود شرقي", cat="عطور", kind="bottle",
         price=850, old=990, size="50 مل", skin=["كل الأنواع"], rate=4.9, sold=142,
         concern="عطر",
         desc="مزيج من العود والعنبر والمسك، ثابت على مدار اليوم، ومناسب للمناسبات والسهرات.",
         specs=[("العائلة العطرية", "شرقي خشبي"), ("الحجم", "50 مل"), ("الثبات", "8 إلى 10 ساعات")]),
]

CATS = ["الكل", "عناية بالبشرة", "مكياج", "شعر", "عطور"]

ROUTINE = {
    "دهنية": ["cleanser-foam", "serum-niacinamide", "moisturizer-gel"],
    "جافة": ["moisturizer-gel", "serum-vitc", "sunscreen-50"],
    "مختلطة": ["serum-vitc", "moisturizer-gel", "sunscreen-50"],
    "حساسة": ["moisturizer-gel", "sunscreen-50", "serum-niacinamide"],
}

BUNDLES = [
    dict(slug="bundle-routine", name="روتين الصباح كامل", items=["serum-vitc", "moisturizer-gel", "sunscreen-50"],
         off=15, line="سيروم + مرطب + واقي شمس، الترتيب الصح لصباح كل يوم."),
    dict(slug="bundle-acne", name="باقة البشرة الدهنية", items=["cleanser-foam", "serum-niacinamide", "mask-clay"],
         off=20, line="غسول وسيروم وماسك، لروتين أسبوعي للبشرة الدهنية والحبوب."),
    dict(slug="bundle-glow", name="باقة الإشراق", items=["serum-vitc", "mask-clay", "lipstick-matte"],
         off=10, line="عناية ومكياج: سيروم وماسك وروج بدرجة طينية."),
]


def by_slug(s):
    return [p for p in PRODUCTS if p["slug"] == s][0]


def money(n):
    return f"{n:,} ج.م"


def art(kind, color="#b3255f"):
    body = {
        "serum": f'<rect x="128" y="96" width="64" height="176" rx="10" fill="#f6e3ea" stroke="#b3255f33"/>'
                 f'<rect x="146" y="60" width="28" height="40" rx="6" fill="#b3255f"/>'
                 f'<rect x="136" y="150" width="48" height="8" rx="4" fill="#b3255f44"/>',
        "cream": f'<rect x="112" y="128" width="96" height="128" rx="18" fill="#f6e3ea" stroke="#b3255f33"/>'
                 f'<rect x="126" y="108" width="68" height="24" rx="8" fill="#b3255f"/>',
        "cleanser": f'<rect x="126" y="90" width="68" height="182" rx="14" fill="#f6e3ea" stroke="#b3255f33"/>'
                    f'<rect x="150" y="60" width="20" height="34" rx="4" fill="#b3255f"/>',
        "tube": f'<path d="M124 96 h72 v150 a16 16 0 0 1 -16 16 h-40 a16 16 0 0 1 -16 -16 z" fill="#f6e3ea" stroke="#b3255f33"/>'
                f'<rect x="140" y="72" width="40" height="26" rx="6" fill="#b3255f"/>',
        "jar": f'<ellipse cx="160" cy="112" rx="56" ry="16" fill="#b3255f"/>'
               f'<rect x="104" y="112" width="112" height="96" rx="18" fill="#f6e3ea" stroke="#b3255f33"/>',
        "lipstick": f'<rect x="136" y="150" width="48" height="120" rx="8" fill="#b3255f"/>'
                    f'<path d="M140 150 v-40 a16 16 0 0 1 40 0 v40 z" fill="#e08aa6"/>',
        "mascara": f'<rect x="144" y="120" width="32" height="140" rx="8" fill="#2a1a24"/>'
                   f'<rect x="140" y="84" width="40" height="40" rx="6" fill="#b3255f"/>',
        "bottle": f'<rect x="130" y="104" width="60" height="164" rx="12" fill="#f6e3ea" stroke="#b3255f33"/>'
                  f'<rect x="148" y="70" width="24" height="38" rx="5" fill="#b3255f"/>'
                  f'<rect x="138" y="160" width="44" height="44" rx="6" fill="#b3255f22"/>',
    }.get(kind, "")
    return (f'<svg viewBox="0 0 320 320" role="img" aria-label="رسم المنتج">'
            f'<rect width="320" height="320" rx="18" fill="#f9edf1"/>{body}</svg>')


def photo(p, root=""):
    return (f'<img src="{root}img/{p["slug"]}.jpg" alt="{html.escape(p["name"])}" '
            f'loading="lazy" width="640" height="800" '
            f'style="display:block;width:100%;height:100%;aspect-ratio:4/5;object-fit:cover">')


CSS = """
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:%(bg)s;color:%(ink)s;font-family:Cairo,system-ui,sans-serif;font-size:15px;line-height:1.8}
a{color:inherit;text-decoration:none}
svg{max-width:100%%}
img{max-width:100%%}
.wrap{max-width:1120px;margin:0 auto;padding:0 16px}
header.top{position:sticky;top:0;z-index:20;background:rgba(253,246,248,.95);backdrop-filter:blur(10px);border-bottom:1px solid %(line)s}
.topin{display:flex;align-items:center;gap:14px;padding-block:12px}
.logo{font-weight:900;font-size:19px;letter-spacing:-.4px}
.logo span{color:%(acc)s}
.nav{display:flex;gap:16px;font-size:14px;color:%(ink2)s;margin-inline-start:auto}
.cartbtn{background:%(acc)s;color:#fff;border-radius:99px;padding:9px 16px;font-weight:700;font-size:13.5px}
.cartbtn b{background:#ffffff33;border-radius:99px;padding:1px 7px;margin-inline-start:6px;font-size:12px}
.hero{padding:26px 0 6px}
.hero h1{margin:0;font-size:clamp(24px,6.2vw,38px);line-height:1.32;font-weight:900;letter-spacing:-.5px}
.hero p{color:%(ink2)s;margin:10px 0 0;max-width:52ch}
.bar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:16px 0 8px}
.chip{border:1px solid %(line)s;background:#fff;border-radius:99px;padding:8px 14px;font-family:inherit;font-size:13.5px;color:%(ink2)s;cursor:pointer}
.chip.on{background:%(acc)s;color:#fff;border-color:%(acc)s}
select,input{font-family:inherit;font-size:13.5px;background:#fff;border:1px solid %(line)s;border-radius:10px;padding:9px 11px;color:%(ink)s;outline:none}
input[type=search]{flex:1;min-width:160px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(155px,1fr));gap:14px;margin:16px 0 34px}
.card{background:%(card)s;border:1px solid %(line)s;border-radius:16px;overflow:hidden;display:flex;flex-direction:column}
.card .art{position:relative;background:#f9edf1}
.tag{position:absolute;top:10px;inset-inline-start:10px;background:%(acc)s;color:#fff;font-size:11.5px;font-weight:700;padding:3px 9px;border-radius:99px}
.card .body{padding:10px 12px 14px}
.card h3{margin:0;font-size:14px;font-weight:700;line-height:1.5;min-height:42px}
.price{margin-top:6px;font-weight:900;font-size:16px}
.price s{color:%(mut)s;font-weight:400;font-size:12.5px;margin-inline-start:6px}
.rate{color:%(mut)s;font-size:12px}
.box{background:#fff;border:1px solid %(line)s;border-radius:16px;padding:16px}
.routine{border:1px solid %(line)s;background:linear-gradient(180deg,#fff,#fdf0f4);border-radius:18px;padding:16px;margin:14px 0 4px}
.routine h2{margin:0 0 4px;font-size:17px}
.routine p{margin:0;color:%(ink2)s;font-size:13.5px}
.rseg{display:flex;gap:6px;flex-wrap:wrap;margin:12px 0}
.rseg button{flex:1;min-width:78px;border:1px solid %(line)s;background:#fff;border-radius:10px;padding:9px;font-family:inherit;font-weight:700;font-size:13px;cursor:pointer}
.rseg button.on{background:%(acc)s;color:#fff;border-color:%(acc)s}
.rlist{margin-top:6px}
.ritem{display:flex;align-items:center;gap:10px;padding:8px 0;border-bottom:1px dashed %(line)s}
.ritem:last-child{border-bottom:0}
.ritem .n{flex:1;font-size:13.5px}
.ritem .p{font-weight:800;font-size:13.5px}
.rtot{display:flex;justify-content:space-between;font-weight:900;margin-top:10px;padding-top:10px;border-top:1px solid %(line)s}
.pdp{display:grid;grid-template-columns:1fr;gap:20px;margin:18px 0 34px}
@media(min-width:820px){.pdp{grid-template-columns:1fr 1fr;gap:34px}}
.pdp .art{background:#f9edf1;border-radius:20px;border:1px solid %(line)s;overflow:hidden}
.pdp .art img{display:block;width:100%%;aspect-ratio:4/5;object-fit:cover}
.pdp h1{margin:0 0 6px;font-size:clamp(20px,5vw,28px);line-height:1.32}
.lbl{font-size:12.5px;font-weight:700;color:%(mut)s;margin:16px 0 8px;display:block}
.sizes{display:flex;gap:8px;flex-wrap:wrap}
.sz{min-width:64px;padding:9px 12px;border:1px solid %(line)s;background:#fff;border-radius:10px;font-family:inherit;font-weight:700;cursor:pointer}
.sz.on{border-color:%(acc)s;background:%(acc)s;color:#fff}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;background:%(acc)s;color:#fff;border:0;border-radius:12px;padding:14px 22px;font-family:inherit;font-weight:800;font-size:15px;cursor:pointer;width:100%%}
.btn:hover{background:%(acc2)s}
.btn.ghost{background:#fff;color:%(ink)s;border:1px solid %(line)s}
.qty{display:inline-flex;align-items:center;border:1px solid %(line)s;border-radius:10px;overflow:hidden;background:#fff}
.qty button{width:40px;height:40px;border:0;background:none;font-size:18px;cursor:pointer;color:%(ink2)s}
.qty span{min-width:34px;text-align:center;font-weight:700}
table{width:100%%;border-collapse:collapse;font-size:14px}
th,td{padding:11px 8px;border-bottom:1px solid %(line)s;text-align:start}
th{color:%(mut)s;font-size:12.5px;font-weight:700}
.row{display:flex;justify-content:space-between;gap:12px;padding:7px 0}
.row.total{font-weight:900;font-size:17px;border-top:1px solid %(line)s;margin-top:8px;padding-top:12px}
.field{margin-bottom:12px}
.field label{display:block;font-size:12.5px;font-weight:700;color:%(mut)s;margin-bottom:5px}
.field input,.field select{width:100%%}
.note{font-size:12.5px;color:%(mut)s}
.empty{text-align:center;color:%(mut)s;padding:40px 0}
footer{margin-top:26px;border-top:1px solid %(line)s;padding:20px 0 32px;color:%(mut)s;font-size:12.5px}
footer .wrap{display:flex;gap:14px;flex-wrap:wrap;justify-content:space-between}
.lines{display:flex;flex-direction:column}
.line{padding:14px 0;border-bottom:1px solid %(line)s}
.line:last-child{border-bottom:0}
.lname{display:block;font-weight:700;font-size:15px}
.lmeta{color:%(mut)s;font-size:12.5px;margin-top:3px}
.lrow{display:flex;align-items:center;gap:10px;margin-top:10px;flex-wrap:wrap}
.lprice{margin-inline-start:auto;font-weight:900;font-size:15px}
.bundle{display:flex;flex-direction:column;gap:10px}
.brow{display:flex;align-items:center;gap:10px;font-size:13.5px}
.dot{width:6px;height:6px;border-radius:50%%;background:%(acc)s;flex:none}
@media(max-width:640px){.box{padding:14px}}
""" % C

JS = r"""
(function(){
  var KEY='cos.cart', ORD='cos.orders';
  function read(k,d){ try { return JSON.parse(localStorage.getItem(k)) || d; } catch(e){ return d; } }
  function write(k,v){ try { localStorage.setItem(k, JSON.stringify(v)); } catch(e){} }
  function money(n){ return n.toLocaleString('en-US') + ' ج.م'; }
  function count(){ return read(KEY,[]).reduce(function(a,i){ return a + i.qty; },0); }
  function badge(){ var n=count(), els=document.querySelectorAll('[data-cartcount]');
    for (var i=0;i<els.length;i++){ els[i].textContent=n; els[i].style.display=n?'inline-block':'none'; } }
  function add(slug,name,price,variant,qty){
    var c=read(KEY,[]), found=null;
    for (var i=0;i<c.length;i++) if (c[i].slug===slug && c[i].variant===variant) found=c[i];
    if (found) found.qty+=qty; else c.push({slug:slug,name:name,price:price,variant:variant,qty:qty});
    write(KEY,c); badge(); return count();
  }
  window.M = { read:read, write:write, money:money, add:add, badge:badge, KEY:KEY, ORD:ORD };
  document.addEventListener('DOMContentLoaded', function(){
    badge();
    document.addEventListener('click', function(ev){
      var b=ev.target.closest('[data-add]'); if(!b) return;
      ev.preventDefault();
      var v=(document.querySelector('.sz.on')||{}).textContent||'';
      var q=document.getElementById('qtyv');
      add(b.getAttribute('data-add'), b.getAttribute('data-name'), +b.getAttribute('data-price'), v.trim(), q?+q.textContent:1);
      b.textContent='اتضاف للسلة'; setTimeout(function(){ b.textContent='أضف للسلة'; }, 1600);
    });
  });
})();
"""


def page(title, desc, body, root=""):
    return f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="{C['bg']}">
<link rel="stylesheet" href="{FONT}">
<script src="{root}store.js"></script>
<style>{CSS}</style>
</head>
<body>
<header class="top"><div class="wrap topin">
  <a class="logo" href="{root}index.html">لمس<span>ة</span></a>
  <nav class="nav">
    <a href="{root}index.html">المتجر</a>
    <a href="{root}offers.html">العروض</a>
    <a href="{root}admin/index.html">لوحة التحكم</a>
  </nav>
  <a class="cartbtn" href="{root}cart.html">السلة <b data-cartcount style="display:none">0</b></a>
</div></header>
{body}
<footer><div class="wrap">
  <div>لمسة — عناية ومكياج. عرض تجريبي من ENG:Datrix، والدفع مش حقيقي. صور المنتجات من Pexels.</div>
  <div><a href="{HOME}">رجوع للموقع الرئيسي</a></div>
</div></footer>
</body></html>
"""


def card(p, root=""):
    tag = f'<span class="tag">وفّر {p["old"]-p["price"]} ج.م</span>' if p["old"] else ""
    old = f'<s>{p["old"]}</s>' if p["old"] else ""
    return f"""<a class="card" href="p/{p['slug']}.html" data-cat="{p['cat']}" data-price="{p['price']}"
   data-name="{html.escape(p['name'])}">
  <div class="art">{photo(p, root)}{tag}</div>
  <div class="body"><h3>{p['name']}</h3>
    <div class="rate">★ {p['rate']} · اتباع {p['sold']}</div>
    <div class="price">{p['price']:,} ج.م {old}</div>
  </div></a>"""


def build_index():
    chips = "".join(f'<button class="chip{" on" if c=="الكل" else ""}" data-cat="{c}">{c}</button>' for c in CATS)
    cards = "\n".join(card(p) for p in PRODUCTS)
    skin = "".join('<button data-skin="%s"%s>%s</button>' % (s, ' class="on"' if i == 0 else '', s) for i, s in enumerate(SKIN))
    rdata = {s: [dict(slug=x, name=by_slug(x)["name"], price=by_slug(x)["price"]) for x in items] for s, items in ROUTINE.items()}
    body = f"""<main class="wrap">
<section class="hero">
  <h1>روتين عناية مبني على نوع بشرتك، مش على الإعلانات</h1>
  <p>منتجات أصلية بأسعار مصرية، اختار نوع بشرتك وهنرتّبلك الروتين بالترتيب الصح مع سعر إجمالي واضح.</p>
</section>
<div class="routine">
  <h2>ابني روتينك في خطوتين</h2>
  <p>اختار نوع بشرتك، وهنجهزلك 3 منتجات بالترتيب وسعرهم الإجمالي.</p>
  <div class="rseg" id="rseg">{skin}</div>
  <div class="rlist" id="rlist"></div>
  <div class="rtot"><span>إجمالي الروتين</span><b id="rtot"></b></div>
  <button class="btn" id="radd" style="margin-top:12px">ضيف الروتين للسلة</button>
</div>
<div class="bar" id="cat">{chips}</div>
<div class="bar">
  <input type="search" id="q" placeholder="دوّر على منتج أو مشكلة">
  <select id="sort"><option value="new">الأحدث</option><option value="low">الأرخص</option><option value="high">الأغلى</option></select>
  <span class="note" id="found"></span>
</div>
<div class="grid" id="grid">{cards}</div>
</main>
<script>
(function(){{
  var R={rdata!r};
  var grid=document.getElementById('grid'), cards=[].slice.call(grid.children);
  var cat='الكل', q='', sort='new';
  function apply(){{
    var shown=0;
    cards.forEach(function(c){{
      var ok=(cat==='الكل'||c.dataset.cat===cat)&&(!q||c.dataset.name.indexOf(q)>-1);
      c.style.display=ok?'':'none'; if(ok) shown++;
    }});
    var vis=cards.filter(function(c){{return c.style.display!=='none';}});
    vis.sort(function(a,b){{ if(sort==='low') return a.dataset.price-b.dataset.price; if(sort==='high') return b.dataset.price-a.dataset.price; return 0; }});
    vis.forEach(function(c){{ grid.appendChild(c); }});
    document.getElementById('found').textContent=shown+' منتج';
  }}
  document.getElementById('cat').addEventListener('click', function(e){{
    var b=e.target.closest('.chip'); if(!b) return;
    [].forEach.call(this.children, function(x){{ x.classList.toggle('on', x===b); }});
    cat=b.dataset.cat; apply();
  }});
  document.getElementById('q').addEventListener('input', function(){{ q=this.value.trim(); apply(); }});
  document.getElementById('sort').addEventListener('change', function(){{ sort=this.value; apply(); }});
  apply();

  var cur='دهنية';
  function drawRoutine(){{
    var items=R[cur], tot=0;
    document.getElementById('rlist').innerHTML=items.map(function(i){{
      tot+=i.price;
      return '<div class="ritem"><span class="dot"></span><span class="n">'+i.name+'</span><span class="p">'+M.money(i.price)+'</span></div>';
    }}).join('');
    document.getElementById('rtot').textContent=M.money(tot);
  }}
  document.getElementById('rseg').addEventListener('click', function(e){{
    var b=e.target.closest('button'); if(!b) return;
    [].forEach.call(this.children, function(x){{ x.classList.toggle('on', x===b); }});
    cur=b.dataset.skin; drawRoutine();
  }});
  document.getElementById('radd').onclick=function(){{
    R[cur].forEach(function(i){{ M.add(i.slug, i.name, i.price, 'روتين '+cur, 1); }});
    this.textContent='الروتين اتضاف للسلة'; var b=this; setTimeout(function(){{ b.textContent='ضيف الروتين للسلة'; }}, 1600);
  }};
  drawRoutine();
}})();
</script>"""
    return page("لمسة — متجر عناية ومكياج", "سيرومات ومرطبات وواقي شمس ومكياج، وروتين مبني على نوع البشرة.", body)


def build_product(p):
    sizes = "".join(f'<button class="sz{" on" if i==0 else ""}">{s}</button>' for i, s in enumerate([p["size"], "حجم كبير"]))
    specs = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in p["specs"])
    rel = [x for x in PRODUCTS if x["cat"] == p["cat"] and x["slug"] != p["slug"]][:3]
    related = "\n".join(card(r, "../") for r in rel) if rel else ""
    old = f'<s>{p["old"]:,} ج.م</s>' if p["old"] else ""
    body = f"""<main class="wrap">
<div class="pdp">
  <div class="art">{photo(p, "../")}</div>
  <div>
    <h1>{p['name']}</h1>
    <div class="rate">★ {p['rate']} · اتباع {p['sold']} · {p['cat']}</div>
    <div class="price" style="font-size:25px">{p['price']:,} ج.م {old}</div>
    <p style="color:{C['ink2']}">{p['desc']}</p>
    <span class="lbl">الحجم</span>
    <div class="sizes">{sizes}</div>
    <span class="lbl">الكمية</span>
    <div class="qty"><button type="button" id="qm">−</button><span id="qtyv">1</span><button type="button" id="qp">+</button></div>
    <div style="margin:16px 0 8px">
      <button class="btn" data-add="{p['slug']}" data-name="{html.escape(p['name'])}" data-price="{p['price']}">أضف للسلة</button>
    </div>
    <a class="btn ghost" href="../cart.html">روح للسلة وكمّل</a>
    <div class="box" style="margin-top:14px"><table>{specs}</table></div>
    <div class="box" style="margin-top:12px">
      <div class="row"><span>مناسب لـ</span><b>{'، '.join(p['skin'])}</b></div>
      <div class="row"><span>الاستخدام</span><b>{p['concern']}</b></div>
      <div class="note" style="margin-top:6px">الشحن مجاني للطلبات فوق 500 ج.م، والاستبدال خلال 14 يوم لو العلبة مقفولة.</div>
    </div>
  </div>
</div>
<h2 style="font-size:19px;margin:6px 0 2px">منتجات تانية</h2>
<div class="grid">{related}</div>
</main>
<script>
(function(){{
  document.querySelectorAll('.sz').forEach(function(b){{ b.onclick=function(){{ document.querySelectorAll('.sz').forEach(function(x){{x.classList.remove('on');}}); b.classList.add('on'); }}; }});
  var v=document.getElementById('qtyv');
  document.getElementById('qp').onclick=function(){{ v.textContent=Math.min(5,+v.textContent+1); }};
  document.getElementById('qm').onclick=function(){{ v.textContent=Math.max(1,+v.textContent-1); }};
}})();
</script>"""
    return page(p["name"] + " — لمسة", p["desc"][:150], body, root="../")


def build_offers():
    rows = ""
    for b in BUNDLES:
        items = [by_slug(x) for x in b["items"]]
        full = sum(i["price"] for i in items)
        now = round(full * (100 - b["off"]) / 100 / 5) * 5
        rows += f"""<div class="box" style="margin-bottom:14px">
  <div class="row"><b style="font-size:17px">{b['name']}</b><span class="tag" style="position:static">خصم {b['off']}%</span></div>
  <div class="note">{b['line']}</div>
  <div class="bundle" style="margin-top:10px">
    {''.join(f'<div class="brow"><span class="dot"></span><span>{i["name"]}</span><b style="margin-inline-start:auto">{money(i["price"])}</b></div>' for i in items)}
  </div>
  <div class="rtot"><span>بدل {money(full)}</span><b>{money(now)}</b></div>
  <button class="btn" style="margin-top:10px" data-bundle="{b['slug']}">ضيف الباقة للسلة</button>
</div>"""
    data = {}
    for b in BUNDLES:
        full = sum(by_slug(x)["price"] for x in b["items"])
        unit = round(full * (100 - b["off"]) / 100 / 5) * 5 // len(b["items"])
        data[b["slug"]] = [dict(slug=by_slug(sl)["slug"], name=by_slug(sl)["name"], price=unit) for sl in b["items"]]
    body = f"""<main class="wrap">
<h1 style="font-size:24px;margin:22px 0 6px">العروض والباقات</h1>
<p class="note" style="margin-bottom:16px">باقات مجمّعة بخصم عن سعر المنتجات لوحدها، والسعر النهائي ظاهر قبل الإضافة.</p>
{rows}
</main>
<script>
(function(){{
  var B={data!r};
  document.querySelectorAll('[data-bundle]').forEach(function(btn){{
    btn.onclick=function(){{
      var list=B[btn.getAttribute('data-bundle')];
      list.forEach(function(i){{ M.add(i.slug, i.name, i.price, 'باقة', 1); }});
      btn.textContent='الباقة اتضافت للسلة'; var b=btn; setTimeout(function(){{ b.textContent='ضيف الباقة للسلة'; }}, 1600);
    }};
  }});
}})();
</script>"""
    return page("العروض — لمسة", "باقات عناية ومكياج بخصم.", body)


def build_cart():
    body = """<main class="wrap">
<h1 style="font-size:24px;margin:22px 0 12px">السلة</h1>
<div id="cartwrap"></div>
<div id="checkout" style="display:none;margin-top:18px" class="box">
  <h2 style="font-size:18px;margin:0 0 12px">بيانات التوصيل</h2>
  <div class="field"><label>الاسم</label><input id="f-name" placeholder="الاسم بالكامل"></div>
  <div class="field"><label>الموبايل</label><input id="f-phone" inputmode="tel" placeholder="01xxxxxxxxx"></div>
  <div class="field"><label>المحافظة</label><select id="f-city"><option>البحيرة</option><option>الإسكندرية</option><option>القاهرة</option><option>الجيزة</option></select></div>
  <div class="field"><label>العنوان</label><input id="f-addr" placeholder="الشارع والعلامة المميزة"></div>
  <div class="field"><label>طريقة الدفع</label><select id="f-pay"><option>كاش عند الاستلام</option><option>فودافون كاش</option><option>فيزا</option></select></div>
  <div class="note" id="err" style="color:#a5391b"></div>
  <button class="btn" id="pay" style="margin-top:10px">أكّد الطلب</button>
</div>
</main>
<script>
(function(){
  var wrap=document.getElementById('cartwrap');
  function totals(c){ var sub=c.reduce(function(a,i){return a+i.price*i.qty;},0); var ship=sub>=500||sub===0?0:45; return {sub:sub,ship:ship,total:sub+ship}; }
  function draw(){
    var c=M.read(M.KEY,[]);
    if(!c.length){ wrap.innerHTML='<div class="empty">السلة فاضية. <a href="index.html" style="color:#b3255f">اتفرج على المنتجات</a></div>'; document.getElementById('checkout').style.display='none'; return; }
    var t=totals(c);
    wrap.innerHTML='<div class="box"><div class="lines">'
      + c.map(function(i,x){ return '<div class="line"><a class="lname" href="p/'+i.slug+'.html">'+i.name+'</a>'
        + '<div class="lmeta">'+i.variant+'</div>'
        + '<div class="lrow"><div class="qty"><button type="button" data-m="'+x+'" aria-label="أقل">−</button><span>'+i.qty+'</span><button type="button" data-p="'+x+'" aria-label="أكتر">+</button></div>'
        + '<b class="lprice">'+M.money(i.price*i.qty)+'</b>'
        + '<button type="button" class="chip" data-x="'+x+'">شيل</button></div></div>'; }).join('')
      + '</div><div class="totals">'
      + '<div class="row"><span>الإجمالي قبل الشحن</span><b>'+M.money(t.sub)+'</b></div>'
      + '<div class="row"><span>الشحن</span><b>'+(t.ship?M.money(t.ship):'مجاني')+'</b></div>'
      + '<div class="row total"><span>الإجمالي</span><b>'+M.money(t.total)+'</b></div></div></div>';
    document.getElementById('checkout').style.display='block';
    wrap.querySelectorAll('[data-p]').forEach(function(b){ b.onclick=function(){ var c=M.read(M.KEY,[]); c[+b.dataset.p].qty++; M.write(M.KEY,c); draw(); M.badge(); }; });
    wrap.querySelectorAll('[data-m]').forEach(function(b){ b.onclick=function(){ var c=M.read(M.KEY,[]); var i=c[+b.dataset.m]; i.qty--; if(i.qty<1) c.splice(+b.dataset.m,1); M.write(M.KEY,c); draw(); M.badge(); }; });
    wrap.querySelectorAll('[data-x]').forEach(function(b){ b.onclick=function(){ var c=M.read(M.KEY,[]); c.splice(+b.dataset.x,1); M.write(M.KEY,c); draw(); M.badge(); }; });
  }
  document.getElementById('pay').onclick=function(){
    var c=M.read(M.KEY,[]); if(!c.length) return;
    var name=document.getElementById('f-name').value.trim(), phone=document.getElementById('f-phone').value.trim(), addr=document.getElementById('f-addr').value.trim();
    var city=document.getElementById('f-city').value, pay=document.getElementById('f-pay').value, err=document.getElementById('err');
    if(name.length<3){ err.textContent='اكتب الاسم بالكامل'; return; }
    if(!/^01[0-9]{9}$/.test(phone)){ err.textContent='رقم الموبايل لازم 11 رقم ويبدأ بـ01'; return; }
    if(addr.length<6){ err.textContent='اكتب العنوان بالتفصيل'; return; }
    err.textContent='';
    var t=totals(c), orders=M.read(M.ORD,[]);
    var o={id:'LS-'+(3000+orders.length+1), at:Date.now(), name:name, phone:phone, city:city, addr:addr, pay:pay, items:c, total:t.total};
    orders.unshift(o); M.write(M.ORD,orders); M.write(M.KEY,[]);
    location.href='done.html?id='+o.id;
  };
  draw(); M.badge();
})();
</script>"""
    return page("السلة — لمسة", "سلة المشتريات وإتمام الطلب.", body)


def build_done():
    body = """<main class="wrap">
<div class="box" style="max-width:620px;margin:40px auto;text-align:center">
  <div style="width:56px;height:56px;margin:0 auto;border-radius:50%;background:#fdeef4;display:flex;align-items:center;justify-content:center">
    <svg viewBox="0 0 24 24" width="30" height="30" aria-hidden="true"><path d="M4 12.5l5 5L20 6.5" fill="none" stroke="#b3255f" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>
  </div>
  <h1 style="font-size:24px;margin:10px 0 6px">طلبك اتسجل</h1>
  <p style="color:#6b5560">هنكلمك على الرقم اللي كتبته قبل ما نجهز الشحنة.</p>
  <div class="box" id="sum" style="text-align:start;margin-top:14px"></div>
  <a class="btn" href="index.html" style="margin-top:16px">كمّل تسوق</a>
</div>
</main>
<script>
(function(){
  var id=new URLSearchParams(location.search).get('id');
  var o=M.read(M.ORD,[]).filter(function(x){return x.id===id;})[0];
  if(!o){ document.getElementById('sum').textContent='مفيش طلب بالرقم ده.'; return; }
  document.getElementById('sum').innerHTML='<div class="row"><span>رقم الطلب</span><b>'+o.id+'</b></div>'
    + o.items.map(function(i){ return '<div class="row"><span>'+i.name+' × '+i.qty+'</span><b>'+M.money(i.price*i.qty)+'</b></div>'; }).join('')
    + '<div class="row total"><span>الإجمالي</span><b>'+M.money(o.total)+'</b></div>'
    + '<div class="note" style="margin-top:8px">'+o.pay+' · التوصيل: '+o.city+' — '+o.addr+'</div>';
})();
</script>"""
    return page("تم الطلب — لمسة", "تأكيد الطلب.", body)


def build_admin():
    rows = ""
    for p in PRODUCTS:
        rows += (f'<div class="line"><div class="lname">{p["name"]}</div>'
                 f'<div class="lmeta">{p["cat"]} · {p["size"]} · ★ {p["rate"]} · اتباع {p["sold"]}</div>'
                 f'<div class="lrow"><span class="note">السعر {money(p["price"])}</span></div></div>')
    body = f"""<main class="wrap">
<h1 style="font-size:24px;margin:22px 0 6px">لوحة التحكم</h1>
<p class="note">الطلبات بتتسجل في المتصفح ده.</p>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(150px,1fr));margin:18px 0 8px">
  <div class="box"><div class="note">الطلبات</div><div style="font-size:26px;font-weight:900" id="k-ord">0</div></div>
  <div class="box"><div class="note">الإيراد</div><div style="font-size:26px;font-weight:900" id="k-rev">0</div></div>
  <div class="box"><div class="note">المنتجات</div><div style="font-size:26px;font-weight:900">{len(PRODUCTS)}</div></div>
</div>
<h2 style="font-size:18px;margin:22px 0 8px">آخر الطلبات</h2>
<div class="box"><table><thead><tr><th>رقم الطلب</th><th>العميل</th><th>الدفع</th><th>الإجمالي</th></tr></thead><tbody id="ords"></tbody></table></div>
<h2 style="font-size:18px;margin:22px 0 8px">المنتجات</h2>
<div class="box"><div class="lines">{rows}</div></div>
</main>
<script>
(function(){{
  var o=M.read(M.ORD,[]);
  document.getElementById('k-ord').textContent=o.length;
  document.getElementById('k-rev').textContent=o.reduce(function(a,x){{return a+x.total;}},0).toLocaleString('en-US')+' ج.م';
  document.getElementById('ords').innerHTML=o.length?o.map(function(x){{
    return '<tr><td>'+x.id+'</td><td>'+x.name+'</td><td>'+x.pay+'</td><td>'+M.money(x.total)+'</td></tr>';
  }}).join(''):'<tr><td colspan="4" class="note">لسه مفيش طلبات.</td></tr>';
}})();
</script>"""
    return page("لوحة التحكم — لمسة", "طلبات ومنتجات.", body, root="../")


def main():
    os.makedirs(os.path.join(OUT, "p"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "admin"), exist_ok=True)
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(build_index())
    open(os.path.join(OUT, "offers.html"), "w", encoding="utf-8").write(build_offers())
    open(os.path.join(OUT, "cart.html"), "w", encoding="utf-8").write(build_cart())
    open(os.path.join(OUT, "done.html"), "w", encoding="utf-8").write(build_done())
    open(os.path.join(OUT, "admin", "index.html"), "w", encoding="utf-8").write(build_admin())
    open(os.path.join(OUT, "store.js"), "w", encoding="utf-8").write(JS)
    for p in PRODUCTS:
        open(os.path.join(OUT, "p", p["slug"] + ".html"), "w", encoding="utf-8").write(build_product(p))
    print("built", len(PRODUCTS) + 6, "pages")


if __name__ == "__main__":
    main()
