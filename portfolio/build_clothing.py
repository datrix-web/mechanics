#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds the clothing store demo: portfolio/clothing/*.html

Run:  python3 portfolio/build_clothing.py
Everything is static; the cart, the orders and the stock live in the browser.
"""
import os, json, html

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("OUT_DIR") or os.path.join(BASE, "clothing")
FONT = os.environ.get("FONT_PATH", "../../assets/fonts/cairo.css")
HOME = os.environ.get("HOME_LINK", "../../index.html")

C = {
    "ink": "#1b1714", "ink2": "#4a423c", "mut": "#8b8078", "line": "#e6ded5",
    "bg": "#fbf8f4", "card": "#ffffff", "acc": "#b4552d", "acc2": "#8a3d1e",
}

PRODUCTS = [
    dict(slug="tee-oversize", name="تيشيرت قطن أوفرسايز", kind="tee", cat="تيشيرتات",
         price=349, old=429, color="أسود", colors=["أسود", "أبيض", "بيج", "زيتي"],
         sizes=["S", "M", "L", "XL", "XXL"], stock=24, rate=4.7, sold=186,
         desc="قطن مصري 100%، وزن 220 جرام، قصة واسعة مشدودة من الكتف. الغسيل مايغيرش المقاس.",
         specs=[("الخامة", "قطن مصري 100% — 220 جم/م²"), ("القصة", "أوفرسايز، كتف مسدل"),
                ("الغسيل", "غسيل بارد، ممنوع المبيض"), ("البللد", "مصنّع في المحلة الكبرى")]),
    dict(slug="tee-basic", name="تيشيرت بيزيك رجالي", kind="tee", cat="تيشيرتات",
         price=249, old=None, color="أبيض", colors=["أبيض", "أسود", "كحلي", "نبيتي"],
         sizes=["S", "M", "L", "XL"], stock=41, rate=4.5, sold=312,
         desc="تيشيرت يومي بقصة مستقيمة ورقبة دائرية مقواة. أساسي في الدولاب.",
         specs=[("الخامة", "قطن 95% + إيلاستين 5%"), ("القصة", "مستقيمة"),
                ("الرقبة", "دائرية مقواة"), ("البللد", "مصنّع في المحلة الكبرى")]),
    dict(slug="shirt-linen", name="قميص كتان صيفي", kind="shirt", cat="قمصان",
         price=599, old=699, color="بيج", colors=["بيج", "أبيض", "زيتي"],
         sizes=["M", "L", "XL", "XXL"], stock=13, rate=4.8, sold=94,
         desc="كتان طبيعي بيتنفس في الحر، بأزرار صدف وكمان أكمام قابل للطي.",
         specs=[("الخامة", "كتان 100%"), ("القصة", "ريجولار فيت"), ("الأزرار", "صدف طبيعي"),
                ("العناية", "غسيل لطيف على 30°")]),
    dict(slug="shirt-stripe", name="قميص مخطط كلاسيك", kind="shirt", cat="قمصان",
         price=549, old=None, color="كحلي", colors=["كحلي", "أبيض"],
         sizes=["S", "M", "L", "XL"], stock=18, rate=4.4, sold=61,
         desc="قميص مخطط للشغل والمناسبات، قماش قطني ناعم مكوي صعب يتجعد.",
         specs=[("الخامة", "قطن 100% — 120 جم/م²"), ("القصة", "سليم فيت"),
                ("الياقة", "إيطالي"), ("العناية", "غسيل على 40°")]),
    dict(slug="jeans-wide", name="بنطلون جينز واسع", kind="pants", cat="بناطيل",
         price=749, old=899, color="كحلي", colors=["كحلي", "أسود"],
         sizes=["30", "32", "34", "36", "38"], stock=9, rate=4.6, sold=128,
         desc="دنيم ثقيل 12 أونصة بقصة واسعة من الفخذ، وطول مناسب مع السنيكرز.",
         specs=[("الخامة", "قطن 99% + إيلاستين 1%"), ("الوزن", "12 أونصة"),
                ("القصة", "وايد ليج"), ("الطول", "104 سم — مقاس 32")]),
    dict(slug="pants-chino", name="بنطلون قماش رسمي", kind="pants", cat="بناطيل",
         price=689, old=None, color="بيج", colors=["بيج", "كحلي", "أسود"],
         sizes=["30", "32", "34", "36"], stock=15, rate=4.3, sold=57,
         desc="شينو قطني بقصة مستقيمة، ينفع شغل وخروج. جيوب أمامية مبطنة.",
         specs=[("الخامة", "قطن 98% + إيلاستين 2%"), ("القصة", "ستريت فيت"),
                ("الجيوب", "أمامية مبطنة + خلفية")]),
    dict(slug="jacket-denim", name="جاكيت دنيم خفيف", kind="jacket", cat="جاكيتات",
         price=1199, old=1399, color="كحلي", colors=["كحلي", "أسود"],
         sizes=["M", "L", "XL"], stock=6, rate=4.9, sold=38,
         desc="دنيم خفيف ينفع على التيشيرت في الربيع، بجيوب صدر وأزرار معدنية.",
         specs=[("الخامة", "دنيم 100% قطن"), ("البطانة", "غير مبطّن"),
                ("الأزرار", "معدن مطلي"), ("القصة", "ريجولار")]),
    dict(slug="hoodie-winter", name="هودي قطن شتوي", kind="hoodie", cat="جاكيتات",
         price=899, old=None, color="زيتي", colors=["زيتي", "أسود", "بيج"],
         sizes=["M", "L", "XL", "XXL"], stock=21, rate=4.7, sold=143,
         desc="هودي بقطن مبطن من جوه، كابوشة بطبقتين وجيب كنغر.",
         specs=[("الخامة", "قطن مبطن — 320 جم/م²"), ("الكابوشة", "طبقتين"),
                ("الجيب", "كنغر أمامي"), ("الغسيل", "غسيل بارد")]),
    dict(slug="dress-print", name="فستان صيفي مطبوع", kind="dress", cat="فساتين",
         price=799, old=949, color="بيج", colors=["بيج", "أبيض", "نبيتي"],
         sizes=["S", "M", "L", "XL"], stock=11, rate=4.8, sold=76,
         desc="فيسكوز خفيف بطبعة مبهجة وقصة واسعة، بطول تحت الركبة.",
         specs=[("الخامة", "فيسكوز 100%"), ("الطول", "110 سم"), ("القصة", "واسعة")]),
    dict(slug="blouse-satin", name="بلوزة ساتان", kind="blouse", cat="فساتين",
         price=499, old=None, color="أبيض", colors=["أبيض", "أسود", "نبيتي"],
         sizes=["S", "M", "L"], stock=17, rate=4.5, sold=89,
         desc="ساتان بلمعة هادية وأكمام منتفخة، تتلبس مع بنطلون أو جيبة.",
         specs=[("الخامة", "ساتان بوليستر"), ("الأكمام", "منتفخة"),
                ("الغسيل", "غسيل يدوي")]),
    dict(slug="tunic-linen", name="تونيك كتان", kind="blouse", cat="فساتين",
         price=559, old=629, color="زيتي", colors=["زيتي", "بيج"],
         sizes=["M", "L", "XL"], stock=8, rate=4.4, sold=34,
         desc="تونيك كتان طويل بفتحة جانبية، مريح في الحر ومحتشم.",
         specs=[("الخامة", "كتان 70% + قطن 30%"), ("الطول", "95 سم")]),
    dict(slug="set-sport", name="طقم رياضي قطعتين", kind="set", cat="ملابس رياضية",
         price=949, old=1099, color="أسود", colors=["أسود", "كحلي"],
         sizes=["M", "L", "XL", "XXL"], stock=12, rate=4.6, sold=52,
         desc="تيشيرت وشورت بقطن مبطن، حزام مطاط وخامة بتشفط العرق.",
         specs=[("الخامة", "قطن مبطن"), ("القطع", "تيشيرت + شورت"),
                ("الحزام", "مطاط مع رباط")]),
]

CATS = ["الكل", "تيشيرتات", "قمصان", "بناطيل", "جاكيتات", "فساتين", "ملابس رياضية"]
COLOR_HEX = {"أسود": "#1d1d1f", "أبيض": "#f2efe9", "بيج": "#d9c7ab", "كحلي": "#25324a",
             "زيتي": "#4a5340", "نبيتي": "#6d2233"}


def art(kind, color, w=320, h=320):
    """Our own line art for each garment, tinted with the chosen colour."""
    c = COLOR_HEX.get(color, "#c9c0b6")
    dark = "#00000022"
    body = {
        "tee": f'<path d="M112 74 L136 62 Q160 74 184 62 L208 74 L226 108 L204 120 L204 250 Q160 262 116 250 L116 120 L94 108 Z" fill="{c}" stroke="#00000033" stroke-width="2"/>',
        "shirt": f'<path d="M114 72 L138 62 L160 80 L182 62 L206 72 L224 106 L204 118 L204 252 Q160 262 116 252 L116 118 L96 106 Z" fill="{c}" stroke="#00000033" stroke-width="2"/>'
                 f'<path d="M160 80 L160 254" stroke="{dark}" stroke-width="2"/>'
                 f'<circle cx="160" cy="112" r="3" fill="#ffffff88"/><circle cx="160" cy="148" r="3" fill="#ffffff88"/><circle cx="160" cy="184" r="3" fill="#ffffff88"/>',
        "pants": f'<path d="M118 66 L202 66 L206 258 L170 258 L160 132 L150 258 L114 258 Z" fill="{c}" stroke="#00000033" stroke-width="2"/>'
                 f'<path d="M118 84 L202 84" stroke="{dark}" stroke-width="2"/>',
        "jacket": f'<path d="M112 74 L138 62 L160 84 L182 62 L208 74 L228 110 L206 122 L206 252 Q160 262 114 252 L114 122 L92 110 Z" fill="{c}" stroke="#00000033" stroke-width="2"/>'
                  f'<path d="M160 84 L160 252" stroke="{dark}" stroke-width="2"/>'
                  f'<rect x="140" y="130" width="40" height="34" rx="4" fill="none" stroke="{dark}" stroke-width="2"/>',
        "hoodie": f'<path d="M112 80 L138 66 Q160 88 182 66 L208 80 L226 116 L204 128 L204 250 Q160 260 116 250 L116 128 L94 116 Z" fill="{c}" stroke="#00000033" stroke-width="2"/>'
                  f'<path d="M138 66 Q160 100 182 66" fill="none" stroke="{dark}" stroke-width="3"/>'
                  f'<path d="M132 190 h56 v30 h-56 z" fill="none" stroke="{dark}" stroke-width="2"/>',
        "dress": f'<path d="M124 66 L138 58 Q160 74 182 58 L196 66 L188 104 L214 252 Q160 268 106 252 L132 104 Z" fill="{c}" stroke="#00000033" stroke-width="2"/>'
                 f'<path d="M138 58 Q160 76 182 58" fill="none" stroke="{dark}" stroke-width="2"/>',
        "blouse": f'<path d="M116 74 L140 62 Q160 78 180 62 L204 74 L222 112 L200 124 L200 244 Q160 254 120 244 L120 124 L98 112 Z" fill="{c}" stroke="#00000033" stroke-width="2"/>'
                  f'<path d="M140 62 Q160 82 180 62" fill="none" stroke="{dark}" stroke-width="2"/>',
        "set": f'<path d="M112 62 L136 52 Q160 66 184 52 L208 62 L222 96 L202 106 L202 168 Q160 176 118 168 L118 106 L98 96 Z" fill="{c}" stroke="#00000033" stroke-width="2"/>'
               f'<path d="M120 196 L200 196 L206 262 L152 262 L160 210 L168 262 L114 262 Z" fill="{c}" stroke="#00000033" stroke-width="2"/>',
    }.get(kind, "")
    return (f'<svg viewBox="0 0 320 320" width="{w}" height="{h}" role="img" aria-label="رسم القطعة">'
            f'<rect width="320" height="320" rx="18" fill="#f3ece3"/>{body}</svg>')


CSS = """
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:%(bg)s;color:%(ink)s;font-family:Cairo,system-ui,sans-serif;font-size:15px;line-height:1.75}
a{color:inherit;text-decoration:none}
img,svg{max-width:100%%}
.wrap{max-width:1180px;margin:0 auto;padding:0 16px}
header.top{position:sticky;top:0;z-index:20;background:rgba(251,248,244,.94);backdrop-filter:blur(10px);border-bottom:1px solid %(line)s}
.topin{display:flex;align-items:center;gap:14px;padding-block:12px}
.logo{font-weight:900;font-size:20px;letter-spacing:-.5px}
.logo span{color:%(acc)s}
.nav{display:flex;gap:16px;font-size:14px;color:%(ink2)s;margin-inline-start:auto}
.nav a:hover{color:%(acc)s}
.cartbtn{position:relative;background:%(ink)s;color:#fff;border:0;border-radius:99px;padding:9px 16px;font-family:inherit;font-weight:700;font-size:13.5px;cursor:pointer}
.cartbtn b{background:%(acc)s;border-radius:99px;padding:1px 7px;margin-inline-start:6px;font-size:12px}
.hero{padding:34px 0 12px}
.hero h1{margin:0;font-size:clamp(26px,7vw,44px);line-height:1.25;font-weight:900;letter-spacing:-.5px}
.hero p{color:%(ink2)s;margin:10px 0 0;font-size:15px;max-width:52ch}
.bar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:20px 0 8px}
.chip{border:1px solid %(line)s;background:#fff;border-radius:99px;padding:8px 14px;font-family:inherit;font-size:13.5px;color:%(ink2)s;cursor:pointer}
.chip.on{background:%(ink)s;color:#fff;border-color:%(ink)s}
select,input{font-family:inherit;font-size:13.5px;color:%(ink)s;background:#fff;border:1px solid %(line)s;border-radius:10px;padding:9px 11px;outline:none}
input[type=search]{flex:1;min-width:170px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(158px,1fr));gap:14px;margin:16px 0 40px}
.card{background:%(card)s;border:1px solid %(line)s;border-radius:16px;overflow:hidden;display:flex;flex-direction:column}
.card .art{position:relative;background:#f3ece3}
.card .art svg{display:block;width:100%%;height:auto}
.card .art img{display:block;width:100%%;aspect-ratio:4/5;object-fit:cover}
.tag{position:absolute;top:10px;inset-inline-start:10px;background:%(acc)s;color:#fff;font-size:11.5px;font-weight:700;padding:3px 9px;border-radius:99px}
.card .body{padding:10px 12px 14px}
.card h3{margin:0;font-size:14px;font-weight:700;line-height:1.5;min-height:42px}
.price{margin-top:6px;font-weight:900;font-size:16px}
.price s{color:%(mut)s;font-weight:400;font-size:12.5px;margin-inline-start:6px}
.rate{color:%(mut)s;font-size:12px}
.pdp{display:grid;grid-template-columns:1fr;gap:20px;margin:22px 0 40px}
@media(min-width:820px){.pdp{grid-template-columns:1.05fr .95fr;gap:36px}}
.pdp .art img{display:block;width:100%%;aspect-ratio:4/5;object-fit:cover}
.pdp .art{background:#f3ece3;border-radius:20px;border:1px solid %(line)s;overflow:hidden}
.pdp h1{margin:0 0 6px;font-size:clamp(22px,5vw,32px);line-height:1.3}
.lbl{font-size:12.5px;font-weight:700;color:%(mut)s;margin:16px 0 8px;display:block}
.sizes,.colors{display:flex;gap:8px;flex-wrap:wrap}
.sz{min-width:52px;padding:9px 12px;border:1px solid %(line)s;background:#fff;border-radius:10px;font-family:inherit;font-weight:700;cursor:pointer}
.sz.on{border-color:%(ink)s;background:%(ink)s;color:#fff}
.sw{width:38px;height:38px;border-radius:50%%;border:2px solid %(line)s;cursor:pointer}
.sw.on{border-color:%(ink)s;box-shadow:0 0 0 3px #fff inset}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;background:%(acc)s;color:#fff;border:0;border-radius:12px;padding:14px 22px;font-family:inherit;font-weight:800;font-size:15px;cursor:pointer;width:100%%}
.btn:hover{background:%(acc2)s}
.btn.ghost{background:#fff;color:%(ink)s;border:1px solid %(line)s}
.qty{display:inline-flex;align-items:center;border:1px solid %(line)s;border-radius:10px;overflow:hidden;background:#fff}
.qty button{width:40px;height:40px;border:0;background:none;font-size:18px;cursor:pointer;color:%(ink2)s}
.qty span{min-width:34px;text-align:center;font-weight:700}
table{width:100%%;border-collapse:collapse;font-size:14px}
th,td{padding:11px 8px;border-bottom:1px solid %(line)s;text-align:start}
th{color:%(mut)s;font-size:12.5px;font-weight:700}
.lines{display:flex;flex-direction:column}
.line{padding:14px 0;border-bottom:1px solid %(line)s}
.line:last-child{border-bottom:0}
.lname{display:block;font-weight:700;font-size:15px;line-height:1.5}
.lmeta{color:%(mut)s;font-size:12.5px;margin-top:3px}
.lrow{display:flex;align-items:center;gap:10px;margin-top:10px;flex-wrap:wrap}
.lprice{margin-inline-start:auto;font-weight:900;font-size:15px}
.totals{margin-top:14px}
.totals .row{max-width:100%%}
@media(max-width:640px){
  th,td{padding:9px 5px;font-size:12.5px}
  .box{padding:14px}
}
.box{background:#fff;border:1px solid %(line)s;border-radius:16px;padding:18px}
.row{display:flex;justify-content:space-between;gap:12px;padding:7px 0}
.row.total{font-weight:900;font-size:17px;border-top:1px solid %(line)s;margin-top:8px;padding-top:12px}
.field{margin-bottom:12px}
.field label{display:block;font-size:12.5px;font-weight:700;color:%(mut)s;margin-bottom:5px}
.field input,.field textarea,.field select{width:100%%}
.note{font-size:12.5px;color:%(mut)s}
.empty{text-align:center;color:%(mut)s;padding:40px 0}
footer{margin-top:30px;border-top:1px solid %(line)s;padding:22px 0 34px;color:%(mut)s;font-size:12.5px}
footer .wrap{display:flex;gap:14px;flex-wrap:wrap;justify-content:space-between}
.pill{display:inline-block;background:#eef7ef;color:#2f6b3a;border-radius:99px;padding:3px 10px;font-size:12px;font-weight:700}
.pill.low{background:#fdeeea;color:#a5391b}
""" % C

JS = r"""
(function(){
  var KEY='zawq.cart', ORD='zawq.orders', STK='zawq.stock';
  function read(k,d){ try { return JSON.parse(localStorage.getItem(k)) || d; } catch(e){ return d; } }
  function write(k,v){ try { localStorage.setItem(k, JSON.stringify(v)); } catch(e){} }
  function money(n){ return n.toLocaleString('en-US') + ' ج.م'; }
  function count(){ return read(KEY,[]).reduce(function(a,i){ return a + i.qty; },0); }
  function badge(){
    var n=count(), els=document.querySelectorAll('[data-cartcount]');
    for (var i=0;i<els.length;i++){ els[i].textContent = n; els[i].style.display = n ? 'inline-block' : 'none'; }
  }
  function add(slug,name,price,size,color,qty){
    var c=read(KEY,[]), found=null;
    for (var i=0;i<c.length;i++) if (c[i].slug===slug && c[i].size===size && c[i].color===color) found=c[i];
    if (found) found.qty += qty; else c.push({slug:slug,name:name,price:price,size:size,color:color,qty:qty});
    write(KEY,c); badge(); return count();
  }
  window.Z = { read:read, write:write, money:money, add:add, badge:badge, KEY:KEY, ORD:ORD, STK:STK };
  document.addEventListener('DOMContentLoaded', function(){
    badge();
    document.addEventListener('click', function(ev){
      var b=ev.target.closest('[data-add]');
      if(!b) return;
      ev.preventDefault();
      var size=(document.querySelector('.sz.on')||{}).textContent || 'مقاس واحد';
      var sw=document.querySelector('.sw.on');
      var color=sw ? sw.getAttribute('data-color') : '';
      var q=document.getElementById('qtyv');
      var n=add(b.getAttribute('data-add'), b.getAttribute('data-name'), +b.getAttribute('data-price'), size.trim(), color, q?+q.textContent:1);
      b.textContent='اتضاف للسلة (' + n + ')';
      setTimeout(function(){ b.textContent='أضف للسلة'; }, 1600);
    });
  });
})();
"""


def page(title, desc, body, root="", extra_head=""):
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
<style>{CSS}</style>{extra_head}
</head>
<body>
<header class="top"><div class="wrap topin">
  <a class="logo" href="{root}index.html">ذ<span>و</span>ق</a>
  <nav class="nav">
    <a href="{root}index.html">المتجر</a>
    <a href="{root}index.html#cat">الأقسام</a>
    <a href="{root}admin/index.html">لوحة التحكم</a>
  </nav>
  <a class="cartbtn" href="{root}cart.html">السلة <b data-cartcount style="display:none">0</b></a>
</div></header>
{body}
<footer><div class="wrap">
  <div>ذوق — متجر ملابس مصري. عرض تجريبي من ENG:Datrix، والدفع مش حقيقي. صور المنتجات من Pexels.</div>
  <div><a href="{HOME}">رجوع للموقع الرئيسي</a></div>
</div></footer>
</body></html>
"""



def photo(p, root=""):
    return (f'<img src="{root}img/{p["slug"]}.jpg" alt="{html.escape(p["name"])}" '
            f'loading="lazy" width="640" height="800" '
            f'style="display:block;width:100%;height:100%;aspect-ratio:4/5;object-fit:cover">')


def card(p, root=""):
    off = f'<span class="tag">وفّر {p["old"]-p["price"]} ج.م</span>' if p["old"] else ""
    old = f'<s>{p["old"]}</s>' if p["old"] else ""
    return f"""<a class="card" href="p/{p['slug']}.html" data-cat="{p['cat']}" data-price="{p['price']}"
   data-sizes="{','.join(p['sizes'])}" data-colors="{','.join(p['colors'])}"
   data-name="{html.escape(p['name'])}">
  <div class="art">{photo(p, root)}{off}</div>
  <div class="body">
    <h3>{p['name']}</h3>
    <div class="rate">★ {p['rate']} · اتباع {p['sold']}</div>
    <div class="price">{p['price']} ج.م {old}</div>
  </div>
</a>"""


def build_index():
    chips = "".join(f'<button class="chip{" on" if c=="الكل" else ""}" data-cat="{c}">{c}</button>' for c in CATS)
    cards = "\n".join(card(p) for p in PRODUCTS)
    body = f"""<main class="wrap">
<section class="hero">
  <h1>هدوم بحس مصري، ومقاسات بتظبط من أول مرة</h1>
  <p>قطن المحلة، كتان بيتنفس، وقصات مظبوطة على الجسم المصري. التوصيل لكل المحافظات، والاستبدال خلال 14 يوم.</p>
</section>
<div class="bar" id="cat">{chips}</div>
<div class="bar">
  <input type="search" id="q" placeholder="دوّر على قطعة أو لون">
  <select id="size"><option value="">كل المقاسات</option><option>S</option><option>M</option><option>L</option><option>XL</option><option>XXL</option><option>30</option><option>32</option><option>34</option><option>36</option><option>38</option></select>
  <select id="sort"><option value="new">الترتيب: الأحدث</option><option value="low">الأرخص الأول</option><option value="high">الأغلى الأول</option></select>
  <span class="note" id="found"></span>
</div>
<div class="grid" id="grid">{cards}</div>
</main>
<script>
(function(){{
  var grid=document.getElementById('grid'), cards=[].slice.call(grid.children);
  var cat='الكل', q='', size='', sort='new';
  function apply(){{
    var shown=0;
    cards.forEach(function(c){{
      var ok = (cat==='الكل' || c.dataset.cat===cat)
        && (!q || c.dataset.name.indexOf(q)>-1 || c.dataset.colors.indexOf(q)>-1)
        && (!size || c.dataset.sizes.split(',').indexOf(size)>-1);
      c.style.display = ok ? '' : 'none'; if(ok) shown++;
    }});
    var vis=cards.filter(function(c){{return c.style.display!=='none';}});
    vis.sort(function(a,b){{
      if(sort==='low') return a.dataset.price-b.dataset.price;
      if(sort==='high') return b.dataset.price-a.dataset.price;
      return 0;
    }});
    vis.forEach(function(c){{ grid.appendChild(c); }});
    document.getElementById('found').textContent = shown + ' قطعة';
  }}
  document.getElementById('cat').addEventListener('click', function(e){{
    var b=e.target.closest('.chip'); if(!b) return;
    [].forEach.call(this.children, function(x){{ x.classList.toggle('on', x===b); }});
    cat=b.dataset.cat; apply();
  }});
  document.getElementById('q').addEventListener('input', function(){{ q=this.value.trim(); apply(); }});
  document.getElementById('size').addEventListener('change', function(){{ size=this.value; apply(); }});
  document.getElementById('sort').addEventListener('change', function(){{ sort=this.value; apply(); }});
  apply();
}})();
</script>"""
    return page("ذوق — متجر ملابس", "تيشيرتات وقمصان وبناطيل وفساتين بقطن مصري، وتوصيل لكل المحافظات.", body)


def build_product(p):
    sizes = "".join(f'<button class="sz{" on" if i==0 else ""}" data-size="{s}">{s}</button>' for i, s in enumerate(p["sizes"]))
    colors = "".join(f'<button class="sw{" on" if i==0 else ""}" data-color="{c}" style="background:{COLOR_HEX.get(c,"#ccc")}" aria-label="{c}"></button>' for i, c in enumerate(p["colors"]))
    specs = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in p["specs"])
    rel = [x for x in PRODUCTS if x["cat"] == p["cat"] and x["slug"] != p["slug"]][:3]
    related = "\n".join(card(r, "../") for r in rel) if rel else ""
    old = f'<s>{p["old"]} ج.م</s>' if p["old"] else ""
    body = f"""<main class="wrap">
<div class="pdp">
  <div class="art">{photo(p, "../")}</div>
  <div>
    <h1>{p['name']}</h1>
    <div class="rate">★ {p['rate']} · اتباع {p['sold']} · متبقي {p['stock']} قطعة</div>
    <div class="price" style="font-size:26px">{p['price']} ج.م {old}</div>
    <p style="color:{C['ink2']}">{p['desc']}</p>
    <span class="lbl">المقاس</span>
    <div class="sizes">{sizes}</div>
    <span class="lbl">اللون</span>
    <div class="colors">{colors}</div>
    <span class="lbl">الكمية</span>
    <div class="qty"><button type="button" id="qm">−</button><span id="qtyv">1</span><button type="button" id="qp">+</button></div>
    <div style="margin:18px 0 8px">
      <button class="btn" data-add="{p['slug']}" data-name="{html.escape(p['name'])}" data-price="{p['price']}">أضف للسلة</button>
    </div>
    <a class="btn ghost" href="../cart.html">روح للسلة وكمّل</a>
    <p class="note">توصيل 48 ساعة داخل البحيرة، 3 أيام لباقي المحافظات. الدفع عند الاستلام متاح.</p>
    <div class="box" style="margin-top:18px"><table>{specs}</table></div>
  </div>
</div>
<h2 style="font-size:20px;margin:8px 0 4px">قطع تانية تعجبك</h2>
<div class="grid">{related}</div>
</main>
<script>
(function(){{
  document.querySelectorAll('.sz').forEach(function(b){{ b.onclick=function(){{ document.querySelectorAll('.sz').forEach(function(x){{x.classList.remove('on');}}); b.classList.add('on'); }}; }});
  document.querySelectorAll('.sw').forEach(function(b){{ b.onclick=function(){{ document.querySelectorAll('.sw').forEach(function(x){{x.classList.remove('on');}}); b.classList.add('on'); }}; }});
  var v=document.getElementById('qtyv');
  document.getElementById('qp').onclick=function(){{ v.textContent=Math.min(9,+v.textContent+1); }};
  document.getElementById('qm').onclick=function(){{ v.textContent=Math.max(1,+v.textContent-1); }};
}})();
</script>"""
    return page(p["name"] + " — ذوق", p["desc"][:150], body, root="../")


def build_cart():
    body = f"""<main class="wrap">
<h1 style="font-size:24px;margin:22px 0 12px">السلة</h1>
<div id="cartwrap"></div>
<div id="checkout" style="display:none;margin-top:18px" class="box">
  <h2 style="font-size:18px;margin:0 0 12px">بيانات التوصيل</h2>
  <div class="field"><label>الاسم</label><input id="f-name" placeholder="الاسم بالكامل"></div>
  <div class="field"><label>الموبايل</label><input id="f-phone" inputmode="tel" placeholder="01xxxxxxxxx"></div>
  <div class="field"><label>المحافظة</label><select id="f-city"><option>البحيرة</option><option>الإسكندرية</option><option>القاهرة</option><option>الجيزة</option><option>الدقهلية</option><option>الغربية</option></select></div>
  <div class="field"><label>العنوان</label><input id="f-addr" placeholder="الشارع والعلامة المميزة"></div>
  <div class="note" id="err" style="color:#a5391b"></div>
  <button class="btn" id="pay" style="margin-top:10px">أكّد الطلب — دفع عند الاستلام</button>
</div>
</main>
<script>
(function(){{
  var wrap=document.getElementById('cartwrap');
  function totals(c){{
    var sub=c.reduce(function(a,i){{return a+i.price*i.qty;}},0);
    var ship = sub>=1500||sub===0 ? 0 : 60;
    return {{sub:sub, ship:ship, total:sub+ship}};
  }}
  function draw(){{
    var c=Z.read(Z.KEY,[]);
    if(!c.length){{ wrap.innerHTML='<div class="empty">السلة فاضية. <a href="index.html" style="color:{C['acc']}">اتفرج على المتجر</a></div>'; document.getElementById('checkout').style.display='none'; return; }}
    var t=totals(c);
    wrap.innerHTML='<div class="box"><div class="lines">'
      + c.map(function(i,x){{ return '<div class="line">'
        + '<a class="lname" href="p/'+i.slug+'.html">'+i.name+'</a>'
        + '<div class="lmeta">المقاس '+i.size+(i.color?' · اللون '+i.color:'')+'</div>'
        + '<div class="lrow"><div class="qty"><button type="button" data-m="'+x+'" aria-label="أقل">−</button><span>'+i.qty+'</span><button type="button" data-p="'+x+'" aria-label="أكتر">+</button></div>'
        + '<b class="lprice">'+Z.money(i.price*i.qty)+'</b>'
        + '<button type="button" class="chip" data-x="'+x+'">شيل</button></div></div>'; }}).join('')
      + '</div><div class="totals">'
      + '<div class="row"><span>الإجمالي قبل الشحن</span><b>'+Z.money(t.sub)+'</b></div>'
      + '<div class="row"><span>الشحن</span><b>'+(t.ship?Z.money(t.ship):'مجاني')+'</b></div>'
      + '<div class="row total"><span>الإجمالي</span><b>'+Z.money(t.total)+'</b></div></div></div>';
    document.getElementById('checkout').style.display='block';
    wrap.querySelectorAll('[data-p]').forEach(function(b){{ b.onclick=function(){{ var c=Z.read(Z.KEY,[]); c[+b.dataset.p].qty++; Z.write(Z.KEY,c); draw(); Z.badge(); }}; }});
    wrap.querySelectorAll('[data-m]').forEach(function(b){{ b.onclick=function(){{ var c=Z.read(Z.KEY,[]); var i=c[+b.dataset.m]; i.qty--; if(i.qty<1) c.splice(+b.dataset.m,1); Z.write(Z.KEY,c); draw(); Z.badge(); }}; }});
    wrap.querySelectorAll('[data-x]').forEach(function(b){{ b.onclick=function(){{ var c=Z.read(Z.KEY,[]); c.splice(+b.dataset.x,1); Z.write(Z.KEY,c); draw(); Z.badge(); }}; }});
  }}
  document.getElementById('pay').onclick=function(){{
    var c=Z.read(Z.KEY,[]); if(!c.length) return;
    var name=document.getElementById('f-name').value.trim(), phone=document.getElementById('f-phone').value.trim(), addr=document.getElementById('f-addr').value.trim();
    var city=document.getElementById('f-city').value, err=document.getElementById('err');
    if(name.length<3){{ err.textContent='اكتب الاسم بالكامل'; return; }}
    if(!/^01[0-9]{{9}}$/.test(phone)){{ err.textContent='رقم الموبايل لازم 11 رقم ويبدأ بـ01'; return; }}
    if(addr.length<6){{ err.textContent='اكتب العنوان بالتفصيل'; return; }}
    err.textContent='';
    var t=totals(c), orders=Z.read(Z.ORD,[]);
    var o={{id:'ZW-'+(1000+orders.length+1), at:Date.now(), name:name, phone:phone, city:city, addr:addr, items:c, total:t.total, status:'جديد'}};
    orders.unshift(o); Z.write(Z.ORD,orders);
    var stk=Z.read(Z.STK,null) || {{}};
    c.forEach(function(i){{ stk[i.slug]=(stk[i.slug]===undefined? null : stk[i.slug]); }});
    Z.write(Z.KEY,[]); location.href='done.html?id='+o.id;
  }};
  draw(); Z.badge();
}})();
</script>"""
    return page("السلة — ذوق", "سلة المشتريات وإتمام الطلب.", body)


def build_done():
    body = """<main class="wrap">
<div class="box" style="max-width:620px;margin:40px auto;text-align:center">
  <div style="width:56px;height:56px;margin:0 auto;border-radius:50%;background:#eef7ef;display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" width="30" height="30" aria-hidden="true"><path d="M4 12.5l5 5L20 6.5" fill="none" stroke="#2f6b3a" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
  <h1 style="font-size:24px;margin:6px 0">طلبك اتسجل</h1>
  <p style="color:#4a423c">هنكلمك على الرقم اللي كتبته قبل ما نطلع الشحنة. الدفع عند الاستلام.</p>
  <div class="box" id="sum" style="text-align:start;margin-top:14px"></div>
  <a class="btn" href="index.html" style="margin-top:16px">كمّل تسوق</a>
</div>
</main>
<script>
(function(){
  var id=new URLSearchParams(location.search).get('id');
  var orders=Z.read(Z.ORD,[]), o=orders.filter(function(x){return x.id===id;})[0];
  if(!o){ document.getElementById('sum').textContent='مفيش طلب بالرقم ده.'; return; }
  document.getElementById('sum').innerHTML='<div class="row"><span>رقم الطلب</span><b>'+o.id+'</b></div>'
    + o.items.map(function(i){ return '<div class="row"><span>'+i.name+' · '+i.size+' · '+i.color+' × '+i.qty+'</span><b>'+Z.money(i.price*i.qty)+'</b></div>'; }).join('')
    + '<div class="row total"><span>الإجمالي</span><b>'+Z.money(o.total)+'</b></div>'
    + '<div class="note" style="margin-top:8px">التوصيل: '+o.city+' — '+o.addr+'</div>';
})();
</script>"""
    return page("تم الطلب — ذوق", "تأكيد الطلب.", body)


def build_admin():
    rows = "".join(f'<tr><td>{p["name"]}</td><td>{p["cat"]}</td><td data-stock="{p["slug"]}">{p["stock"]}</td><td><span class="pill{" low" if p["stock"]<10 else ""}">{"قارب يخلص" if p["stock"]<10 else "متاح"}</span></td></tr>' for p in PRODUCTS)
    body = f"""<main class="wrap">
<h1 style="font-size:24px;margin:22px 0 6px">لوحة التحكم</h1>
<p class="note">الطلبات بتتسجل في المتصفح ده، والصور والبيانات تجريبية.</p>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(150px,1fr));margin:18px 0 8px">
  <div class="box"><div class="note">الطلبات</div><div style="font-size:26px;font-weight:900" id="k-ord">0</div></div>
  <div class="box"><div class="note">الإيراد</div><div style="font-size:26px;font-weight:900" id="k-rev">0</div></div>
  <div class="box"><div class="note">قطع قاربت تخلص</div><div style="font-size:26px;font-weight:900" id="k-low">0</div></div>
</div>
<h2 style="font-size:18px;margin:22px 0 8px">آخر الطلبات</h2>
<div class="box"><table><thead><tr><th>رقم الطلب</th><th>العميل</th><th>المحافظة</th><th>القطع</th><th>الإجمالي</th></tr></thead><tbody id="ords"></tbody></table></div>
<h2 style="font-size:18px;margin:22px 0 8px">المخزون</h2>
<div class="box"><table><thead><tr><th>القطعة</th><th>القسم</th><th>المتبقي</th><th>الحالة</th></tr></thead><tbody>{rows}</tbody></table></div>
</main>
<script>
(function(){{
  var o=Z.read(Z.ORD,[]);
  document.getElementById('k-ord').textContent=o.length;
  document.getElementById('k-rev').textContent=o.reduce(function(a,x){{return a+x.total;}},0).toLocaleString('en-US')+' ج.م';
  document.getElementById('k-low').textContent=document.querySelectorAll('.pill.low').length;
  document.getElementById('ords').innerHTML = o.length ? o.map(function(x){{
    return '<tr><td>'+x.id+'</td><td>'+x.name+'</td><td>'+x.city+'</td><td>'+x.items.reduce(function(a,i){{return a+i.qty;}},0)+'</td><td>'+Z.money(x.total)+'</td></tr>';
  }}).join('') : '<tr><td colspan="5" class="note">لسه مفيش طلبات. اعمل طلب من المتجر وهيظهر هنا.</td></tr>';
}})();
</script>"""
    return page("لوحة التحكم — ذوق", "طلبات ومخزون المتجر.", body, root="../")


def main():
    os.makedirs(os.path.join(OUT, "p"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "admin"), exist_ok=True)
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(build_index())
    open(os.path.join(OUT, "cart.html"), "w", encoding="utf-8").write(build_cart())
    open(os.path.join(OUT, "done.html"), "w", encoding="utf-8").write(build_done())
    open(os.path.join(OUT, "admin", "index.html"), "w", encoding="utf-8").write(build_admin())
    open(os.path.join(OUT, "store.js"), "w", encoding="utf-8").write(JS)
    for p in PRODUCTS:
        open(os.path.join(OUT, "p", p["slug"] + ".html"), "w", encoding="utf-8").write(build_product(p))
    print("built", len(PRODUCTS) + 4, "pages")


if __name__ == "__main__":
    main()
