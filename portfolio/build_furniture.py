#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds the furniture store demo: furniture/*.html

Run:  python3 portfolio/build_mobiles.py
Static pages; the cart, the orders and the branch stock live in the browser.
"""
import os, html

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("OUT_DIR") or os.path.join(BASE, "furniture")
FONT = os.environ.get("FONT_PATH", "../../assets/fonts/cairo.css")

C = {"ink": "#22201b", "ink2": "#5b5449", "mut": "#948b7d", "line": "#e6e0d5",
     "bg": "#faf7f1", "card": "#ffffff", "acc": "#8a6a3f", "acc2": "#6d5230"}

BRANCHES = ["دمنهور", "كفر الدوار", "الإسكندرية"]

PRODUCTS = [
    dict(slug="sofa-3", name="كنبة 3 مقاعد قماش", brand="داري", cat="صالون", kind="sofa",
         price=12500, old=14200, cond="جديد", color="#8a6a3f",
         variants=["قماش كتان", "قماش مخمل"], colors=["بيج", "رمادي", "أخضر"],
         rate=4.7, sold=186, stock={"دمنهور": 3, "كفر الدوار": 1, "الإسكندرية": 4},
         desc="كنبة 3 مقاعد بخشب زان وقماش كتان قابل للفك والغسيل، المقاس 220×90×85 سم.",
         specs=[("المقاس", "220 × 90 × 85 سم"), ("الخامة", "خشب زان + كتان"),
                ("الضمان", "3 سنين على الهيكل"), ("التركيب", "مجاني")]),
    dict(slug="sofa-corner", name="ركنة زاوية 5 مقاعد", brand="داري", cat="صالون", kind="sofa",
         price=18900, old=None, cond="جديد", color="#6d5230",
         variants=["يمين", "شمال"], colors=["رمادي", "بيج"],
         rate=4.6, sold=94, stock={"دمنهور": 2, "كفر الدوار": 1, "الإسكندرية": 2},
         desc="ركنة بمقاس 280×200 سم، إسفنج عالي الكثافة ومخدات ظهر قابلة للفك.",
         specs=[("المقاس", "280 × 200 × 85 سم"), ("الإسفنج", "كثافة 33"),
                ("الضمان", "3 سنين"), ("التركيب", "مجاني")]),
    dict(slug="table-dining", name="سفرة خشب 6 كراسي", brand="داري", cat="سفرة", kind="table",
         price=9800, old=11200, cond="جديد", color="#7c5a34",
         variants=["160 سم", "180 سم"], colors=["بنّي", "أسود"],
         rate=4.8, sold=212, stock={"دمنهور": 5, "كفر الدوار": 2, "الإسكندرية": 6},
         desc="سفرة خشب موسكي مع 6 كراسي منجّدة، سطح مقاوم للماء وسهل التنظيف.",
         specs=[("المقاس", "160 × 90 سم"), ("الخامة", "خشب موسكي"),
                ("الكراسي", "6 منجّدة"), ("الضمان", "سنتين")]),
    dict(slug="chair-accent", name="كرسي أكسنت منجّد", brand="داري", cat="صالون", kind="chair",
         price=1850, old=2200, cond="جديد", color="#a1793f",
         variants=["بدون مسند", "بمسند"], colors=["أصفر", "أخضر", "رمادي"],
         rate=4.4, sold=340, stock={"دمنهور": 12, "كفر الدوار": 8, "الإسكندرية": 15},
         desc="كرسي فردي بخشب طبيعي وقماش مخمل، مناسب للصالون أو ركن القراية.",
         specs=[("المقاس", "70 × 75 × 80 سم"), ("الخامة", "خشب + مخمل")]),
    dict(slug="bed-queen", name="سرير 160 سم بظهر منجّد", brand="داري", cat="غرفة نوم", kind="bed",
         price=14500, old=15900, cond="جديد", color="#5b5449",
         variants=["160 سم", "180 سم"], colors=["رمادي", "بيج"],
         rate=4.7, sold=128, stock={"دمنهور": 4, "كفر الدوار": 2, "الإسكندرية": 3},
         desc="سرير خشب زان بظهر منجّد وقاعدة خشبية بدون صوت، من غير مرتبة.",
         specs=[("المقاس", "160 × 200 سم"), ("الخامة", "خشب زان"),
                ("المرتبة", "مش شاملة"), ("الضمان", "5 سنين")]),
    dict(slug="wardrobe-3", name="دولاب 3 ضلفة", brand="داري", cat="غرفة نوم", kind="wardrobe",
         price=8900, old=9800, cond="جديد", color="#6d5230",
         variants=["180 سم", "200 سم"], colors=["أبيض", "بنّي"],
         rate=4.3, sold=176, stock={"دمنهور": 6, "كفر الدوار": 3, "الإسكندرية": 5},
         desc="دولاب 3 ضلفة بمراية وسلّة داخلية، مفصّلات هيدروليك بتقفل بالراحة.",
         specs=[("المقاس", "180 × 60 × 220 سم"), ("الخامة", "MDF مقاوم للرطوبة"),
                ("الضمان", "سنتين")]),
    dict(slug="desk-work", name="مكتب شغل خشب", brand="داري", cat="غرفة نوم", kind="table",
         price=3400, old=3900, cond="جديد", color="#7c5a34",
         variants=["120 سم", "140 سم"], colors=["بنّي", "أبيض"],
         rate=4.5, sold=288, stock={"دمنهور": 9, "كفر الدوار": 5, "الإسكندرية": 7},
         desc="مكتب بدرج جانبي وفتحة لتنظيم الكابلات، مناسب للشغل من البيت.",
         specs=[("المقاس", "120 × 60 × 75 سم"), ("الخامة", "خشب MDF + قشرة طبيعية")]),
    dict(slug="lamp-floor", name="أباجورة أرضية", brand="داري", cat="إضاءة", kind="lamp",
         price=950, old=1150, cond="جديد", color="#b08a4f",
         variants=["أبيض دافي", "أبيض بارد"], colors=["أسود", "ذهبي"],
         rate=4.2, sold=402, stock={"دمنهور": 20, "كفر الدوار": 14, "الإسكندرية": 18},
         desc="أباجورة أرضية بارتفاع 160 سم، مفتاح قدم وإضاءة قابلة للتغيير.",
         specs=[("الارتفاع", "160 سم"), ("الإضاءة", "LED 12 واط"), ("الضمان", "سنة")]),
]

CATS = ["الكل", "صالون", "سفرة", "غرفة نوم", "إضاءة"]


def art(kind, color):
    c = color or "#334155"
    body = {
        "phone": f'<rect x="112" y="34" width="96" height="252" rx="18" fill="{c}" stroke="#0f172a33" stroke-width="2"/>'
                 f'<rect x="122" y="48" width="76" height="212" rx="10" fill="#0b1220"/>'
                 f'<rect x="140" y="40" width="40" height="6" rx="3" fill="#00000055"/>'
                 f'<circle cx="160" cy="272" r="5" fill="#ffffff33"/>'
                 f'<rect x="126" y="150" width="20" height="20" rx="6" fill="{c}" stroke="#ffffff22"/>'
                 f'<circle cx="134" cy="160" r="4" fill="#ffffff44"/>'
                 f'<circle cx="212" cy="120" r="5" fill="#ffffff55"/>',
        "charger": f'<rect x="118" y="96" width="84" height="96" rx="16" fill="{c}" stroke="#0f172a33" stroke-width="2"/>'
                   f'<rect x="146" y="66" width="10" height="32" rx="3" fill="#9aa4b2"/>'
                   f'<rect x="164" y="66" width="10" height="32" rx="3" fill="#9aa4b2"/>'
                   f'<path d="M160 192 q0 44 -30 60" fill="none" stroke="#94a3b8" stroke-width="8" stroke-linecap="round"/>',
        "buds": f'<circle cx="128" cy="140" r="34" fill="{c}" stroke="#0f172a33" stroke-width="2"/>'
                f'<circle cx="192" cy="140" r="34" fill="{c}" stroke="#0f172a33" stroke-width="2"/>'
                f'<circle cx="128" cy="140" r="13" fill="#ffffff22"/><circle cx="192" cy="140" r="13" fill="#ffffff22"/>'
                f'<path d="M150 196 h20 v54 h-20 z" fill="{c}" opacity=".5"/>',
        "power": f'<rect x="106" y="76" width="108" height="168" rx="16" fill="{c}" stroke="#0f172a33" stroke-width="2"/>'
                 f'<rect x="122" y="120" width="76" height="10" rx="5" fill="#ffffff44"/>'
                 f'<rect x="122" y="146" width="52" height="10" rx="5" fill="#ffffff33"/>'
                 f'<rect x="138" y="200" width="14" height="10" rx="3" fill="#ffffff66"/><rect x="168" y="200" width="14" height="10" rx="3" fill="#ffffff66"/>',
        "case": f'<rect x="118" y="56" width="84" height="208" rx="26" fill="{c}" stroke="#0f172a33" stroke-width="2"/>'
                f'<rect x="132" y="86" width="56" height="56" rx="14" fill="#0b1220"/>'
                f'<circle cx="146" cy="102" r="8" fill="#ffffff33"/><circle cx="176" cy="102" r="8" fill="#ffffff33"/>'
                f'<circle cx="160" cy="128" r="8" fill="#ffffff22"/>',
    }.get(kind, "")
    return (f'<svg viewBox="0 0 320 320" role="img" aria-label="رسم الجهاز">'
            f'<rect width="320" height="320" rx="18" fill="#eef2f8"/>{body}</svg>')


CSS = """
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:%(bg)s;color:%(ink)s;font-family:Cairo,system-ui,sans-serif;font-size:15px;line-height:1.75}
a{color:inherit;text-decoration:none}
svg{max-width:100%%}
.wrap{max-width:1180px;margin:0 auto;padding:0 16px}
header.top{position:sticky;top:0;z-index:20;background:rgba(245,247,251,.95);backdrop-filter:blur(10px);border-bottom:1px solid %(line)s}
.topin{display:flex;align-items:center;gap:14px;padding-block:12px}
.logo{font-weight:900;font-size:19px;letter-spacing:-.4px}
.logo span{color:%(acc)s}
.nav{display:flex;gap:16px;font-size:14px;color:%(ink2)s;margin-inline-start:auto}
.cartbtn{background:%(acc)s;color:#fff;border-radius:99px;padding:9px 16px;font-weight:700;font-size:13.5px}
.cartbtn b{background:#ffffff33;border-radius:99px;padding:1px 7px;margin-inline-start:6px;font-size:12px}
.hero{padding:28px 0 8px}
.hero h1{margin:0;font-size:clamp(24px,6.4vw,40px);line-height:1.3;font-weight:900;letter-spacing:-.5px}
.hero p{color:%(ink2)s;margin:10px 0 0;max-width:52ch}
.bar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:18px 0 8px}
.chip{border:1px solid %(line)s;background:#fff;border-radius:99px;padding:8px 14px;font-family:inherit;font-size:13.5px;color:%(ink2)s;cursor:pointer}
.chip.on{background:%(acc)s;color:#fff;border-color:%(acc)s}
select,input{font-family:inherit;font-size:13.5px;background:#fff;border:1px solid %(line)s;border-radius:10px;padding:9px 11px;color:%(ink)s;outline:none}
input[type=search]{flex:1;min-width:170px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:14px;margin:16px 0 40px}
.card{background:%(card)s;border:1px solid %(line)s;border-radius:16px;overflow:hidden;display:flex;flex-direction:column}
.card .art{position:relative;background:#eef2f8}
.tag{position:absolute;top:10px;inset-inline-start:10px;background:%(acc)s;color:#fff;font-size:11.5px;font-weight:700;padding:3px 9px;border-radius:99px}
.tag.used{background:#b45309}
.card .body{padding:10px 12px 14px}
.card h3{margin:0;font-size:14px;font-weight:700;line-height:1.5;min-height:42px}
.price{margin-top:6px;font-weight:900;font-size:16px}
.price s{color:%(mut)s;font-weight:400;font-size:12.5px;margin-inline-start:6px}
.rate{color:%(mut)s;font-size:12px}
.pdp{display:grid;grid-template-columns:1fr;gap:20px;margin:20px 0 40px}
@media(min-width:820px){.pdp{grid-template-columns:1fr 1fr;gap:36px}}
.pdp .art img{display:block;width:100%%;aspect-ratio:4/5;object-fit:cover}
.pdp .art{background:#eef2f8;border-radius:20px;border:1px solid %(line)s;overflow:hidden}
.pdp h1{margin:0 0 6px;font-size:clamp(21px,5vw,30px);line-height:1.3}
.lbl{font-size:12.5px;font-weight:700;color:%(mut)s;margin:16px 0 8px;display:block}
.sizes,.colors{display:flex;gap:8px;flex-wrap:wrap}
.sz{min-width:56px;padding:9px 12px;border:1px solid %(line)s;background:#fff;border-radius:10px;font-family:inherit;font-weight:700;cursor:pointer}
.sz.on{border-color:%(acc)s;background:%(acc)s;color:#fff}
.sw{width:38px;height:38px;border-radius:50%%;border:2px solid %(line)s;cursor:pointer}
.sw.on{border-color:%(acc)s;box-shadow:0 0 0 3px #fff inset}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;background:%(acc)s;color:#fff;border:0;border-radius:12px;padding:14px 22px;font-family:inherit;font-weight:800;font-size:15px;cursor:pointer;width:100%%}
.btn:hover{background:%(acc2)s}
.btn.ghost{background:#fff;color:%(ink)s;border:1px solid %(line)s}
.qty{display:inline-flex;align-items:center;border:1px solid %(line)s;border-radius:10px;overflow:hidden;background:#fff}
.qty button{width:40px;height:40px;border:0;background:none;font-size:18px;cursor:pointer;color:%(ink2)s}
.qty span{min-width:34px;text-align:center;font-weight:700}
table{width:100%%;border-collapse:collapse;font-size:14px}
th,td{padding:11px 8px;border-bottom:1px solid %(line)s;text-align:start}
th{color:%(mut)s;font-size:12.5px;font-weight:700}
.box{background:#fff;border:1px solid %(line)s;border-radius:16px;padding:18px}
.row{display:flex;justify-content:space-between;gap:12px;padding:7px 0}
.row.total{font-weight:900;font-size:17px;border-top:1px solid %(line)s;margin-top:8px;padding-top:12px}
.field{margin-bottom:12px}
.field label{display:block;font-size:12.5px;font-weight:700;color:%(mut)s;margin-bottom:5px}
.field input,.field select{width:100%%}
.note{font-size:12.5px;color:%(mut)s}
.empty{text-align:center;color:%(mut)s;padding:40px 0}
footer{margin-top:30px;border-top:1px solid %(line)s;padding:22px 0 34px;color:%(mut)s;font-size:12.5px}
footer .wrap{display:flex;gap:14px;flex-wrap:wrap;justify-content:space-between}
.lines{display:flex;flex-direction:column}
.line{padding:14px 0;border-bottom:1px solid %(line)s}
.line:last-child{border-bottom:0}
.lname{display:block;font-weight:700;font-size:15px}
.lmeta{color:%(mut)s;font-size:12.5px;margin-top:3px}
.lrow{display:flex;align-items:center;gap:10px;margin-top:10px;flex-wrap:wrap}
.lprice{margin-inline-start:auto;font-weight:900;font-size:15px}
.totals{margin-top:14px}
.seg{display:flex;gap:6px;flex-wrap:wrap}
.seg button{flex:1;min-width:70px;border:1px solid %(line)s;background:#fff;border-radius:10px;padding:9px;font-family:inherit;font-weight:700;font-size:13px;cursor:pointer}
.seg button.on{background:%(acc)s;color:#fff;border-color:%(acc)s}
.pill{display:inline-block;background:#eef7ef;color:#2f6b3a;border-radius:99px;padding:3px 10px;font-size:12px;font-weight:700}
.pill.low{background:#fdeeea;color:#a5391b}
@media(max-width:640px){th,td{padding:9px 5px;font-size:12.5px}.box{padding:14px}}
""" % C

JS = r"""
(function(){
  var KEY='fur.cart', ORD='fur.orders';
  function read(k,d){ try { return JSON.parse(localStorage.getItem(k)) || d; } catch(e){ return d; } }
  function write(k,v){ try { localStorage.setItem(k, JSON.stringify(v)); } catch(e){} }
  function money(n){ return n.toLocaleString('en-US') + ' ج.م'; }
  function count(){ return read(KEY,[]).reduce(function(a,i){ return a + i.qty; },0); }
  function badge(){ var n=count(), els=document.querySelectorAll('[data-cartcount]');
    for (var i=0;i<els.length;i++){ els[i].textContent=n; els[i].style.display=n?'inline-block':'none'; } }
  function add(slug,name,price,variant,color,qty,branch){
    var c=read(KEY,[]), found=null;
    for (var i=0;i<c.length;i++) if (c[i].slug===slug && c[i].variant===variant && c[i].color===color) found=c[i];
    if (found) found.qty+=qty; else c.push({slug:slug,name:name,price:price,variant:variant,color:color,qty:qty,branch:branch});
    write(KEY,c); badge(); return count();
  }
  window.M = { read:read, write:write, money:money, add:add, badge:badge, KEY:KEY, ORD:ORD };
  document.addEventListener('DOMContentLoaded', function(){
    badge();
    document.addEventListener('click', function(ev){
      var b=ev.target.closest('[data-add]'); if(!b) return;
      ev.preventDefault();
      var v=(document.querySelector('.sz.on')||{}).textContent||'';
      var sw=document.querySelector('.sw.on'), color=sw?sw.getAttribute('data-color'):'';
      var q=document.getElementById('qtyv'), br=document.getElementById('branch');
      add(b.getAttribute('data-add'), b.getAttribute('data-name'), +b.getAttribute('data-price'), v.trim(), color, q?+q.textContent:1, br?br.value:'');
      b.textContent='اتضاف للسلة'; setTimeout(function(){ b.textContent='أضف للسلة'; }, 1600);
    });
  });
})();
"""


HOME = os.environ.get("HOME_LINK", "../../index.html")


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
  <a class="logo" href="{root}index.html">دار<span>ي</span></a>
  <nav class="nav">
    <a href="{root}index.html">المتجر</a>
    <a href="{root}admin/index.html">لوحة التحكم</a>
  </nav>
  <a class="cartbtn" href="{root}cart.html">السلة <b data-cartcount style="display:none">0</b></a>
</div></header>
{body}
<footer><div class="wrap">
  <div>داري — أثاث منزلي. عرض تجريبي من ENG:Datrix، والدفع مش حقيقي. صور المنتجات من Pexels. صور المنتجات من Pexels.</div>
  <div><a href="{HOME}">رجوع للموقع الرئيسي</a></div>
</div></footer>
</body></html>
"""



def photo(p, root=""):
    return (f'<img src="{root}img/{p["slug"]}.jpg" alt="{html.escape(p["name"])}" '
            f'loading="lazy" width="640" height="800" '
            f'style="display:block;width:100%;height:100%;aspect-ratio:4/5;object-fit:cover">')


def card(p, root=""):
    tag = f'<span class="tag{" used" if p["cond"]=="مستعمل" else ""}">{p["cond"]}</span>'
    old = f'<s>{p["old"]}</s>' if p["old"] else ""
    return f"""<a class="card" href="p/{p['slug']}.html" data-cat="{p['cat']}" data-price="{p['price']}"
   data-name="{html.escape(p['name'])}" data-brand="{p['brand']}">
  <div class="art">{photo(p, root)}{tag}</div>
  <div class="body"><h3>{p['name']}</h3>
    <div class="rate">★ {p['rate']} · اتباع {p['sold']}</div>
    <div class="price">{p['price']:,} ج.م {old}</div>
  </div></a>"""


def build_index():
    chips = "".join(f'<button class="chip{" on" if c=="الكل" else ""}" data-cat="{c}">{c}</button>' for c in CATS)
    brands = sorted({p["brand"] for p in PRODUCTS})
    bopts = "".join(f'<option value="{b}">{b}</option>' for b in brands)
    cards = "\n".join(card(p) for p in PRODUCTS)
    body = f"""<main class="wrap">
<section class="hero">
  <h1>أثاث بيقعد سنين، بمقاسات مظبوطة على بيتك</h1>
  <p>معارض في دمنهور وكفر الدوار والإسكندرية، تركيب مجاني، وضمان لحد 5 سنين على الهياكل الخشبية.</p>
</section>
<div class="bar" id="cat">{chips}</div>
<div class="bar">
  <input type="search" id="q" placeholder="دوّر على قطعة أو نوع">
  <select id="brand"><option value="">كل الأنواع</option>{bopts}</select>
  <select id="sort"><option value="new">الأحدث</option><option value="low">الأرخص</option><option value="high">الأغلى</option></select>
  <span class="note" id="found"></span>
</div>
<div class="grid" id="grid">{cards}</div>
</main>
<script>
(function(){{
  var grid=document.getElementById('grid'), cards=[].slice.call(grid.children);
  var cat='الكل', q='', brand='', sort='new';
  function apply(){{
    var shown=0;
    cards.forEach(function(c){{
      var ok=(cat==='الكل'||c.dataset.cat===cat)&&(!q||c.dataset.name.indexOf(q)>-1||c.dataset.brand.toLowerCase().indexOf(q.toLowerCase())>-1)&&(!brand||c.dataset.brand===brand);
      c.style.display=ok?'':'none'; if(ok) shown++;
    }});
    var vis=cards.filter(function(c){{return c.style.display!=='none';}});
    vis.sort(function(a,b){{ if(sort==='low') return a.dataset.price-b.dataset.price; if(sort==='high') return b.dataset.price-a.dataset.price; return 0; }});
    vis.forEach(function(c){{ grid.appendChild(c); }});
    document.getElementById('found').textContent=shown+' قطعة';
  }}
  document.getElementById('cat').addEventListener('click', function(e){{
    var b=e.target.closest('.chip'); if(!b) return;
    [].forEach.call(this.children, function(x){{ x.classList.toggle('on', x===b); }});
    cat=b.dataset.cat; apply();
  }});
  document.getElementById('q').addEventListener('input', function(){{ q=this.value.trim(); apply(); }});
  document.getElementById('brand').addEventListener('change', function(){{ brand=this.value; apply(); }});
  document.getElementById('sort').addEventListener('change', function(){{ sort=this.value; apply(); }});
  apply();
}})();
</script>"""
    return page("داري — أثاث منزلي", "أثاث منزلي بمقاسات وضمان، معارض دمنهور وكفر الدوار والإسكندرية.", body)


def build_product(p):
    variants = "".join(f'<button class="sz{" on" if i==0 else ""}">{v}</button>' for i, v in enumerate(p["variants"]))
    colors = "".join(f'<button class="sw{" on" if i==0 else ""}" data-color="{c}" aria-label="{c}" style="background:{ {"أسود":"#1e293b","أبيض":"#f1f5f9","أزرق":"#1d4ed8","أخضر":"#166534","بنفسجي":"#6d28d9","ذهبي":"#b45309","وردي":"#db2777"}.get(c,"#94a3b8") }"></button>' for i, c in enumerate(p["colors"]))
    specs = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in p["specs"])
    bopts = "".join(f'<option>{b}</option>' for b in BRANCHES)
    def _cell(br, n):
        span = '<span class="pill low">آخر قطع</span>' if n < 4 else '<span class="pill">متاح</span>'
        return f'<tr><td>{br}</td><td>{n}</td><td>{span}</td></tr>'
    stockrows = "".join(_cell(b, p["stock"].get(b, 0)) for b in BRANCHES)
    rel = [x for x in PRODUCTS if x["cat"] == p["cat"] and x["slug"] != p["slug"]][:3]
    related = "\n".join(card(r, "../") for r in rel) if rel else ""
    old = f'<s>{p["old"]:,} ج.م</s>' if p["old"] else ""
    m12 = round(p["price"] / 12 / 10) * 10
    body = f"""<main class="wrap">
<div class="pdp">
  <div class="art">{photo(p, "../")}</div>
  <div>
    <h1>{p['name']}</h1>
    <div class="rate">★ {p['rate']} · اتباع {p['sold']} · {p['brand']}</div>
    <div class="price" style="font-size:26px">{p['price']:,} ج.م {old}</div>
    <p style="color:{C['ink2']}">{p['desc']}</p>
    <span class="lbl">الخامة / المقاس</span>
    <div class="sizes">{variants}</div>
    <span class="lbl">اللون</span>
    <div class="colors">{colors}</div>
    <span class="lbl">المعرض</span>
    <select id="branch" style="width:100%">{bopts}</select>
    <span class="lbl">الكمية</span>
    <div class="qty"><button type="button" id="qm">−</button><span id="qtyv">1</span><button type="button" id="qp">+</button></div>
    <div style="margin:18px 0 8px">
      <button class="btn" data-add="{p['slug']}" data-name="{html.escape(p['name'])}" data-price="{p['price']}">أضف للسلة</button>
    </div>
    <a class="btn ghost" href="../cart.html">روح للسلة وكمّل</a>
    <div class="box" style="margin-top:16px">
      <h2 style="font-size:16px;margin:0 0 8px">التوصيل والتركيب</h2>
      <div class="row"><span>التوصيل داخل البحيرة</span><b>مجاني</b></div>
      <div class="row"><span>التوصيل لباقي المحافظات</span><b>350 ج.م</b></div>
      <div class="row"><span>مدة التوصيل</span><b>من 3 لـ 7 أيام</b></div>
      <div class="row"><span>التركيب</span><b>مجاني مع الفك والتركيب</b></div>
      <div class="note" style="margin-top:6px">لو المقاس مش مناسب، الاستبدال خلال 14 يوم بشرط إن القطعة متستخدمتش.</div>
    </div>
    <div class="box" style="margin-top:12px">
      <h2 style="font-size:16px;margin:0 0 8px">المخزون في الفروع</h2>
      <table>{stockrows}</table>
    </div>
    <div class="box" style="margin-top:12px"><table>{specs}</table></div>
  </div>
</div>
<h2 style="font-size:20px;margin:8px 0 4px">أجهزة تانية</h2>
<div class="grid">{related}</div>
</main>
<script>
(function(){{
  document.querySelectorAll('.sz').forEach(function(b){{ b.onclick=function(){{ document.querySelectorAll('.sz').forEach(function(x){{x.classList.remove('on');}}); b.classList.add('on'); }}; }});
  document.querySelectorAll('.sw').forEach(function(b){{ b.onclick=function(){{ document.querySelectorAll('.sw').forEach(function(x){{x.classList.remove('on');}}); b.classList.add('on'); }}; }});
  var v=document.getElementById('qtyv');
  document.getElementById('qp').onclick=function(){{ v.textContent=Math.min(5,+v.textContent+1); }};
  document.getElementById('qm').onclick=function(){{ v.textContent=Math.max(1,+v.textContent-1); }};
}})();
</script>"""
    return page(p["name"] + " — داري", p["desc"][:150], body, root="../")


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
  <div class="field"><label>طريقة الدفع</label><select id="f-pay"><option>كاش عند الاستلام</option><option>تقسيط 6 شهور</option><option>تقسيط 12 شهر</option></select></div>
  <div class="note" id="err" style="color:#a5391b"></div>
  <button class="btn" id="pay" style="margin-top:10px">أكّد الطلب</button>
</div>
</main>
<script>
(function(){
  var wrap=document.getElementById('cartwrap');
  function totals(c){ var sub=c.reduce(function(a,i){return a+i.price*i.qty;},0); var ship=sub>=3000||sub===0?0:50; return {sub:sub,ship:ship,total:sub+ship}; }
  function draw(){
    var c=M.read(M.KEY,[]);
    if(!c.length){ wrap.innerHTML='<div class="empty">السلة فاضية. <a href="index.html" style="color:#2563eb">اتفرج على القطع</a></div>'; document.getElementById('checkout').style.display='none'; return; }
    var t=totals(c);
    wrap.innerHTML='<div class="box"><div class="lines">'
      + c.map(function(i,x){ return '<div class="line"><a class="lname" href="p/'+i.slug+'.html">'+i.name+'</a>'
        + '<div class="lmeta">'+i.variant+(i.color?' · '+i.color:'')+(i.branch?' · معرض '+i.branch:'')+'</div>'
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
    var o={id:'DR-'+(2000+orders.length+1), at:Date.now(), name:name, phone:phone, city:city, addr:addr, pay:pay, items:c, total:t.total};
    orders.unshift(o); M.write(M.ORD,orders); M.write(M.KEY,[]);
    location.href='done.html?id='+o.id;
  };
  draw(); M.badge();
})();
</script>"""
    return page("السلة — داري", "سلة المشتريات وإتمام الطلب.", body)


def build_done():
    body = """<main class="wrap">
<div class="box" style="max-width:620px;margin:40px auto;text-align:center">
  <div style="width:56px;height:56px;margin:0 auto;border-radius:50%;background:#eef7ef;display:flex;align-items:center;justify-content:center">
    <svg viewBox="0 0 24 24" width="30" height="30" aria-hidden="true"><path d="M4 12.5l5 5L20 6.5" fill="none" stroke="#2f6b3a" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>
  </div>
  <h1 style="font-size:24px;margin:10px 0 6px">طلبك اتسجل</h1>
  <p style="color:#475569">هنكلمك على الرقم اللي كتبته قبل ما نجهز الشحنة.</p>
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
    + o.items.map(function(i){ return '<div class="row"><span>'+i.name+' · '+i.variant+' × '+i.qty+'</span><b>'+M.money(i.price*i.qty)+'</b></div>'; }).join('')
    + '<div class="row total"><span>الإجمالي</span><b>'+M.money(o.total)+'</b></div>'
    + '<div class="note" style="margin-top:8px">'+o.pay+' · التوصيل: '+o.city+' — '+o.addr+'</div>';
})();
</script>"""
    return page("تم الطلب — داري", "تأكيد الطلب.", body)


def build_admin():
    rows = ""
    for p in PRODUCTS:
        tot = sum(p["stock"].values())
        chips = "".join(
            f'<span class="pill{" low" if p["stock"].get(b,0) < 4 else ""}">{b} {p["stock"].get(b,0)}</span>'
            for b in BRANCHES
        )
        rows += (f'<div class="line"><div class="lname">{p["name"]}</div>'
                 f'<div class="lmeta">{p["brand"]} · إجمالي {tot} قطعة</div>'
                 f'<div class="lrow">{chips}</div></div>')
    body = f"""<main class="wrap">
<h1 style="font-size:24px;margin:22px 0 6px">لوحة التحكم</h1>
<p class="note">الطلبات بتتسجل في المتصفح ده، والمخزون موزع على الفروع.</p>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(150px,1fr));margin:18px 0 8px">
  <div class="box"><div class="note">الطلبات</div><div style="font-size:26px;font-weight:900" id="k-ord">0</div></div>
  <div class="box"><div class="note">الإيراد</div><div style="font-size:26px;font-weight:900" id="k-rev">0</div></div>
  <div class="box"><div class="note">قطع قاربت تخلص</div><div style="font-size:26px;font-weight:900">{sum(1 for p in PRODUCTS if sum(p['stock'].values())<12)}</div></div>
</div>
<h2 style="font-size:18px;margin:22px 0 8px">آخر الطلبات</h2>
<div class="box"><table><thead><tr><th>رقم الطلب</th><th>العميل</th><th>الدفع</th><th>الإجمالي</th></tr></thead><tbody id="ords"></tbody></table></div>
<h2 style="font-size:18px;margin:22px 0 8px">المخزون حسب المعرض</h2>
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
    return page("لوحة التحكم — داري", "طلبات ومخزون الفروع.", body, root="../")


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
