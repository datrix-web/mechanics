#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds the restaurant demo: restaurant/*.html"""
import os, html, json

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("OUT_DIR") or os.path.join(BASE, "restaurant")
FONT = os.environ.get("FONT_PATH", "../../assets/fonts/cairo.css")
HOME = os.environ.get("HOME_LINK", "../../index.html")

C = {"ink": "#20140d", "ink2": "#5c4a3d", "mut": "#8d7b6d", "line": "#ecdfd3",
     "bg": "#fbf6f1", "card": "#ffffff", "acc": "#b02a1c", "acc2": "#8d1f13",
     "ok": "#1d7a4d", "warn": "#b45309", "bad": "#a5391b", "gold": "#a97b18"}

DISHES = [
    dict(code="R-01", name="شاورما لحم بلدي", cat="ساندوتشات", price=95, img="shawarma",
         desc="لحم بلدي متتبّل على السيخ، عيش صاج، طحينة وخيار مخلل.", hot=True),
    dict(code="R-02", name="فرخة مشوية على الفحم", cat="مشاوي", price=210, img="grilled-chicken",
         desc="نص فرخة متبّلة بالتوابل المصرية، مع أرز بالشعرية وسلطة.", hot=True),
    dict(code="R-03", name="مشاوي مشكلة (فرد)", cat="مشاوي", price=320, img="mixed-grill",
         desc="كباب وكفتة وشيش طاووق، مع عيش بلدي وطحينة.", hot=False),
    dict(code="R-04", name="طبق لحمة مشوية", cat="مشاوي", price=280, img="roast-meat",
         desc="قطع لحم مشوية على الجريل مع بطاطس مقلية وصوص الفلفل.", hot=False),
    dict(code="R-05", name="بيتزا مارجريتا", cat="بيتزا", price=160, img="pizza",
         desc="عجينة مخمّرة 24 ساعة، صوص طماطم وموتزاريلا وريحان.", hot=True),
    dict(code="R-06", name="برجر لحم بلدي", cat="ساندوتشات", price=140, img="burger",
         desc="قرص لحم 150 جرام، شيدر، بصل مكرمل وصوص البيت.", hot=True),
    dict(code="R-07", name="فتوش", cat="مقبلات", price=65, img="fattoush",
         desc="خضار طازة وعيش محمّص ودبس رمان وسمّاق.", hot=False),
    dict(code="R-08", name="كنافة بالمكسرات", cat="حلو", price=85, img="kunafa",
         desc="كنافة ناعمة بالسمن البلدي وجبنة ومكسرات، تتقدم سخنة.", hot=True),
    dict(code="R-09", name="عصير برتقال فريش", cat="مشروبات", price=45, img="juice",
         desc="برتقال طبيعي معصور في المحل، من غير سكر مضاف.", hot=False),
]
CATS = ["الكل", "مشاوي", "ساندوتشات", "بيتزا", "مقبلات", "حلو", "مشروبات"]
DELIVERY = 25
FREE_OVER = 300


def money(n):
    return f"{n:,} ج.م"


def dish_by(code):
    for d in DISHES:
        if d["code"] == code:
            return d
    return None


CSS = """
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:__BG__;color:__INK__;font-family:Cairo,system-ui,sans-serif;font-size:15px;line-height:1.75}
a{color:inherit;text-decoration:none}
.wrap{max-width:1120px;margin:0 auto;padding:0 16px}
header.top{position:sticky;top:0;z-index:20;background:rgba(251,246,241,.97);backdrop-filter:blur(10px);border-bottom:1px solid __LINE__}
.topin{display:flex;align-items:center;gap:12px;padding-block:12px;flex-wrap:wrap}
.logo{font-weight:900;font-size:18px}
.logo span{color:__ACC__}
.nav{display:flex;gap:13px;font-size:13.5px;color:__INK2__;margin-inline-start:auto;flex-wrap:wrap;align-items:center}
.nav a.on{color:__ACC__;font-weight:800}
.cartlink{background:__ACC__;color:#fff;border-radius:99px;padding:5px 12px;font-weight:800;font-size:12.5px}
h1{font-size:clamp(21px,5vw,30px);margin:20px 0 6px;font-weight:900;letter-spacing:-.3px}
h2{font-size:16px;margin:0 0 10px}
.sub{color:__INK2__;margin:0 0 18px;font-size:14px}
.hero{background:linear-gradient(160deg,#2a1509,#5a2a12);color:#fff;border-radius:18px;padding:22px 18px;margin:16px 0}
.hero h1{color:#fff;margin:0 0 6px}
.hero p{margin:0 0 14px;color:#f0dccd;font-size:14px}
.box{background:__CARD__;border:1px solid __LINE__;border-radius:14px;padding:16px;margin:14px 0}
.grid{display:grid;gap:12px;grid-template-columns:repeat(auto-fill,minmax(160px,1fr))}
.dcard{background:#fff;border:1px solid __LINE__;border-radius:14px;overflow:hidden;display:block;color:inherit}
.dcard img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block}
.dcard .b{padding:9px 11px 11px}
.dcard b{font-size:14px;display:block;line-height:1.35}
.dcard .p{color:__ACC__;font-weight:900;font-size:14px;margin-top:2px}
.dcard .c{font-size:11.5px;color:__MUT__}
.pill{display:inline-block;border-radius:99px;padding:2px 9px;font-size:11.5px;font-weight:700}
.pill.ok{background:#e6f4ec;color:__OK__}
.pill.warn{background:#fdf1e3;color:__WARN__}
.pill.hot{background:#fbeae6;color:__ACC__}
.pill.gold{background:#fbf2dc;color:__GOLD__}
.bar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:12px 0}
.chip{border:1px solid __LINE__;background:#fff;border-radius:99px;padding:7px 13px;font-family:inherit;font-size:13px;color:__INK2__;cursor:pointer}
.chip.on{background:__ACC__;color:#fff;border-color:__ACC__}
input,select,textarea{font-family:inherit;font-size:13.5px;background:#fff;border:1px solid __LINE__;border-radius:9px;padding:8px 10px;color:__INK__;outline:none}
input[type=search]{flex:1;min-width:150px}
textarea{width:100%;min-height:64px;resize:vertical}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;background:__ACC__;color:#fff;border:0;border-radius:10px;padding:11px 18px;font-family:inherit;font-weight:800;font-size:14px;cursor:pointer}
.btn.ghost{background:#fff;color:__INK__;border:1px solid __LINE__}
.btn.sm{padding:7px 12px;font-size:13px}
.grid2{display:grid;grid-template-columns:1fr;gap:14px}
@media(min-width:820px){.grid2{grid-template-columns:1fr 1fr}}
.field{margin-bottom:12px}
.field label{display:block;font-size:12.5px;font-weight:700;color:__MUT__;margin-bottom:4px}
.field input,.field select{width:100%}
.note{font-size:12.5px;color:__MUT__}
.empty{text-align:center;color:__MUT__;padding:28px 0}
footer{margin-top:26px;border-top:1px solid __LINE__;padding:18px 0 30px;color:__MUT__;font-size:12.5px}
footer .wrap{display:flex;gap:12px;flex-wrap:wrap;justify-content:space-between}
.msg{font-size:13px;font-weight:700;color:__OK__;min-height:20px}
.row{display:flex;gap:10px;align-items:center;justify-content:space-between;flex-wrap:wrap}
.line{display:flex;justify-content:space-between;gap:8px;padding:8px 0;border-bottom:1px solid __LINE__}
.line b{font-weight:800}
.qty{display:inline-flex;align-items:center;gap:8px}
.qty button{width:30px;height:30px;border-radius:8px;border:1px solid __LINE__;background:#fff;font-family:inherit;font-size:16px;font-weight:800;cursor:pointer;color:__INK__}
.done{background:#eaf6ef;border:1px solid #b9dcc7;border-radius:14px;padding:16px;margin:12px 0}
.done .code{font-size:20px;font-weight:900;color:__OK__}
.deal{background:linear-gradient(160deg,#fdf3e6,#fbe7d6);border:1px solid #f0d6bd;border-radius:16px;padding:16px}
.deal .total{font-size:24px;font-weight:900;color:__ACC__}
.meal{border:1px solid __LINE__;border-radius:12px;padding:10px 12px;margin:8px 0;background:#fff}
.meal b{display:block;font-size:14px}
"""


def css():
    s = CSS
    for k, v in C.items():
        s = s.replace("__" + k.upper() + "__", v)
    return s


JS = r"""
(function(){
  var CK='rs.cart', OK='rs.orders', BK='rs.books';
  function read(k,d){ try { var v=JSON.parse(localStorage.getItem(k)); return v===null?d:v; } catch(e){ return d; } }
  function write(k,v){ try { localStorage.setItem(k, JSON.stringify(v)); } catch(e){} }
  function cart(){ return read(CK,{}); }
  function saveCart(c){ write(CK,c); }
  function add(code, n){
    var c=cart(); c[code]=(c[code]||0)+Math.max(1,n||1); saveCart(c); return c[code];
  }
  function setQty(code, n){
    var c=cart(); if(n<=0) delete c[code]; else c[code]=n; saveCart(c); return c;
  }
  function count(){ var c=cart(), t=0; Object.keys(c).forEach(function(k){ t+=c[k]; }); return t; }
  function dishes(){ return window.DISHES||[]; }
  function dish(code){ var d=dishes(); for(var i=0;i<d.length;i++) if(d[i].code===code) return d[i]; return null; }
  function subtotal(){
    var c=cart(), t=0;
    Object.keys(c).forEach(function(k){ var d=dish(k); if(d) t+=d.price*c[k]; });
    return t;
  }
  function delivery(){ var s=subtotal(); return (s>=window.FREE_OVER||s===0)?0:window.DELIVERY; }
  function total(){ return subtotal()+delivery(); }
  function money(n){ return (n||0).toLocaleString('en-US') + ' ج.م'; }
  function placeOrder(o){
    var n=read('rs.seq',0)+1; write('rs.seq',n);
    var code='RS-'+(1000+n);
    var list=read(OK,[]), sub=subtotal(), del=delivery(), tot=sub+del;
    list.unshift({code:code, items:cart(), subtotal:sub, delivery:del, total:tot,
      type:o.type, addr:o.addr||'', name:o.name||'', phone:o.phone||'', note:o.note||'', at:Date.now()});
    write(OK,list); saveCart({});
    return {code:code, total:tot};
  }
  function book(o){
    var n=read('rs.bseq',0)+1; write('rs.bseq',n);
    var code='TB-'+(2000+n);
    var list=read(BK,[]);
    list.unshift({code:code, date:o.date, time:o.time, guests:o.guests, name:o.name, phone:o.phone, at:Date.now()});
    write(BK,list);
    return code;
  }
  function lastOrder(){ var l=read(OK,[]); return l[0]||null; }
  window.W = { cart:cart, add:add, setQty:setQty, count:count, dishes:dishes, dish:dish,
    subtotal:subtotal, delivery:delivery, total:total, money:money, placeOrder:placeOrder, book:book,
    lastOrder:lastOrder, FREE_OVER:window.FREE_OVER, DELIVERY:window.DELIVERY };
  document.addEventListener('DOMContentLoaded', function(){
    var n=count(), badge=document.querySelector('.cartlink');
    if(badge) badge.textContent='السلة ('+n+')';
  });
})();
"""


def page(title, desc, body, root="", active=""):
    def cls(k):
        return ' class="on"' if k == active else ''
    return f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="{C['bg']}">
<link rel="stylesheet" href="{FONT}">
<script>window.DISHES = {json.dumps(DISHES, ensure_ascii=False)};</script>
<script>window.DELIVERY = {DELIVERY}; window.FREE_OVER = {FREE_OVER};</script>
<script src="{root}store.js"></script>
<style>{css()}</style>
</head>
<body>
<header class="top"><div class="wrap topin">
  <a class="logo" href="{root}index.html">مطعم <span>النيل</span></a>
  <nav class="nav">
    <a href="{root}menu.html"{cls('menu')}>المنيو</a>
    <a href="{root}deal.html"{cls('deal')}>حاسبة العزيمة</a>
    <a href="{root}book.html"{cls('book')}>احجز ترابيزة</a>
    <a href="{root}cart.html" class="cartlink">السلة (0)</a>
  </nav>
</div></header>
{body}
<footer><div class="wrap">
  <div>مطعم النيل — عرض تجريبي من ENG:Datrix. الصور من Pexels بترخيص مجاني، والطلب مش حقيقي.</div>
  <div><a href="{HOME}">رجوع للموقع الرئيسي</a></div>
</div></footer>
</body></html>
"""


def cards(cat="الكل"):
    out = ""
    for d in DISHES:
        if cat != "الكل" and d["cat"] != cat:
            continue
        hot = '<span class="pill hot">الأكثر طلبًا</span>' if d["hot"] else ""
        out += (f'<a class="dcard" href="dish.html?code={d["code"]}">'
                f'<img src="img/{d["img"]}.jpg" alt="{html.escape(d["name"])}" loading="lazy">'
                f'<div class="b"><b>{html.escape(d["name"])}</b>'
                f'<div class="c">{d["cat"]} {hot}</div>'
                f'<div class="p">{money(d["price"])}</div></div></a>')
    return out


def build_index():
    body = f"""<main class="wrap">
<div class="hero">
  <h1>مطعم النيل — أكل بلدي على أصوله</h1>
  <p>مشاوي على الفحم، ساندوتشات سخنة، وحلو بلدي. توصيل لحد باب البيت، أو ترابيزة محجوزة باسمك.</p>
  <div class="bar">
    <a class="btn" href="menu.html">اطلب من المنيو</a>
    <a class="btn ghost" href="book.html">احجز ترابيزة</a>
  </div>
</div>
<div class="box">
  <h2>حاسبة العزيمة</h2>
  <p class="note">قولنا عدد الأفراد والميزانية للفرد، وإحنا نركّب لك وجبة كاملة (مقبلات + طبق رئيسي + حلو + مشروب) في الميزانية.</p>
  <div class="bar">
    <input id="g" type="number" inputmode="numeric" value="4" style="max-width:100px" aria-label="عدد الأفراد">
    <input id="b" type="number" inputmode="numeric" value="250" style="max-width:120px" aria-label="الميزانية للفرد">
    <button class="btn sm" id="calc">احسب الوجبة</button>
    <a class="btn sm ghost" href="deal.html">التفاصيل</a>
  </div>
  <div id="dealout"></div>
</div>
<div class="box">
  <div class="row"><h2>الأكثر طلبًا</h2><a class="note" href="menu.html">كل المنيو ←</a></div>
  <div class="grid">{cards()}</div>
</div>
</main>
<script>
(function(){{
  function buildMeal(per){{
    var left=per, chosen=[];
    [['مشاوي','ساندوتشات','بيتزا',0.6],['مقبلات',0,0.6],['حلو',0,0.6],['مشروبات',0,1]].forEach(function(spec){{
      var cats=spec.slice(0, spec.length-1), share=spec[spec.length-1];
      var cap=Math.min(left, per*share);
      var cands=W.dishes().filter(function(d){{ return cats.indexOf(d.cat)>-1 && d.price<=cap; }})
        .sort(function(a,b){{ return b.price-a.price; }});
      if(cands.length){{ chosen.push(cands[0]); left-=cands[0].price; }}
    }});
    return {{chosen:chosen, sum:per-left}};
  }}
  document.getElementById('calc').addEventListener('click',function(){{
    var g=Math.max(1,parseInt(document.getElementById('g').value||'1',10));
    var per=Math.max(50,parseInt(document.getElementById('b').value||'0',10));
    var m=buildMeal(per), chosen=m.chosen, sum=m.sum;
    if(!chosen.length){{ document.getElementById('dealout').innerHTML='<p class="empty">الميزانية قليلة — جرّب رقم أعلى.</p>'; return; }}
    var each=sum, tot=sum*g;
    document.getElementById('dealout').innerHTML='<div class="deal"><div class="note">وجبة الفرد</div>'
      +chosen.map(function(d){{ return '<div class="meal"><b>'+d.name+'</b><span class="note">'+d.cat+' · '+W.money(d.price)+'</span></div>'; }}).join('')
      +'<div class="line"><span>سعر الوجبة للفرد</span><b>'+W.money(each)+'</b></div>'
      +'<div class="line"><span>الإجمالي لـ '+g+' أفراد</span><b>'+W.money(tot)+'</b></div>'
      +'<p class="note">'+((each<=per)?'داخل الميزانية':'أعلى من الميزانية شوية')+' — الميزانية كانت '+W.money(per)+' للفرد.</p>'
      +'<div class="bar"><a class="btn sm" href="menu.html">اطلب الوجبة دي</a></div></div>';
  }});
}})();
</script>"""
    return page("مطعم النيل — أكل بلدي على أصوله", "منيو مشاوي وساندوتشات، حجز ترابيزة وتوصيل.", body, active="home")


def build_menu():
    chips = "".join(f'<button class="chip{" on" if c=="الكل" else ""}" data-cat="{c}">{c}</button>' for c in CATS)
    body = f"""<main class="wrap">
<h1>المنيو</h1>
<p class="sub">كل الأطباق بالأسعار، والصور من المطبخ نفسه.</p>
<div class="bar" id="cats">{chips}</div>
<div class="bar"><input type="search" id="q" placeholder="دوّر على طبق"><span class="note" id="found"></span></div>
<div class="grid" id="grid"></div>
</main>
<script>
(function(){{
  var cat='الكل';
  function draw(){{
    var q=(document.getElementById('q').value||'').trim(), n=0, out='';
    W.dishes().forEach(function(d){{
      if(cat!=='الكل' && d.cat!==cat) return;
      if(q && d.name.indexOf(q)<0) return;
      n++;
      out+='<a class="dcard" href="dish.html?code='+d.code+'">'
        +'<img src="img/'+d.img+'.jpg" alt="'+d.name+'" loading="lazy">'
        +'<div class="b"><b>'+d.name+'</b><div class="c">'+d.cat+(d.hot?' <span class="pill hot">الأكثر طلبًا</span>':'')+'</div>'
        +'<div class="p">'+W.money(d.price)+'</div></div></a>';
    }});
    document.getElementById('grid').innerHTML=out||'<p class="empty">مفيش طبق بالاسم ده.</p>';
    document.getElementById('found').textContent=n+' طبق';
  }}
  document.getElementById('cats').addEventListener('click',function(e){{
    var b=e.target.closest('.chip'); if(!b) return;
    [].forEach.call(this.children,function(x){{ x.classList.toggle('on',x===b); }});
    cat=b.dataset.cat; draw();
  }});
  document.getElementById('q').addEventListener('input',draw);
  draw();
}})();
</script>"""
    return page("المنيو — مطعم النيل", "منيو المطعم بالأسعار والصور.", body, active="menu")


def build_dish(d):
    body = f"""<main class="wrap">
<p class="note" style="margin-top:16px"><a href="menu.html">← المنيو</a></p>
<div class="grid2" style="margin-top:8px">
  <div><img src="img/{d["img"]}.jpg" alt="{html.escape(d["name"])}" style="width:100%;border-radius:16px;aspect-ratio:4/5;object-fit:cover;display:block"></div>
  <div>
    <h1 id="nm">{html.escape(d["name"])}</h1>
    <p class="sub">{d["cat"]}</p>
    <p id="ds">{html.escape(d["desc"])}</p>
    <div class="line"><span>السعر</span><b id="pr">{money(d["price"])}</b></div>
    <div class="bar">
      <div class="qty"><button id="minus">−</button><span id="q">1</span><button id="plus">+</button></div>
      <button class="btn" id="add">أضف للسلة</button>
      <a class="btn ghost" href="cart.html">السلة</a>
    </div>
    <div class="msg" id="msg"></div>
    <p class="note">التوصيل {money(DELIVERY)} — ومجاني للطلبات فوق {money(FREE_OVER)}.</p>
  </div>
</div>
</main>
<script>
(function(){{
  var code=new URLSearchParams(location.search).get('code')||'{d["code"]}';
  var qty=1, d=W.dish(code);
  if(d){{ document.getElementById('nm').textContent=d.name;
    document.getElementById('ds').textContent=d.desc;
    document.getElementById('pr').textContent=W.money(d.price);
    document.querySelector('img').src='img/'+d.img+'.jpg';
  }}
  document.getElementById('plus').addEventListener('click',function(){{ qty++; document.getElementById('q').textContent=qty; }});
  document.getElementById('minus').addEventListener('click',function(){{ qty=Math.max(1,qty-1); document.getElementById('q').textContent=qty; }});
  document.getElementById('add').addEventListener('click',function(){{
    W.add(code,qty);
    document.getElementById('msg').textContent='اتضاف '+qty+' × '+d.name+' — السلة بقت '+W.count();
    document.querySelector('.cartlink').textContent='السلة ('+W.count()+')';
  }});
}})();
</script>"""
    return page(f'{d["name"]} — مطعم النيل', d["desc"], body)


def build_cart():
    body = f"""<main class="wrap">
<h1>السلة</h1>
<p class="sub">راجع طلبك، اختار توصيل أو استلام، وأكّد.</p>
<div class="box"><div id="items"></div><div class="msg" id="msg"></div></div>
<div class="box" id="formbox">
  <h2>بيانات الطلب</h2>
  <div class="field"><label for="type">نوع الطلب</label>
    <select id="type"><option value="توصيل">توصيل</option><option value="استلام من الفرع">استلام من الفرع</option></select></div>
  <div class="field" id="addrbox"><label for="addr">العنوان</label><input id="addr" placeholder="الشارع، رقم العمارة، الدور، علامة مميزة"></div>
  <div class="grid2">
    <div class="field"><label for="name">الاسم</label><input id="name" placeholder="اسمك"></div>
    <div class="field"><label for="phone">التليفون</label><input id="phone" inputmode="tel" placeholder="01xxxxxxxxx"></div>
  </div>
  <div class="field"><label for="note">ملاحظات</label><textarea id="note" placeholder="مثال: من غير بصل، صوص زيادة"></textarea></div>
  <div class="bar"><button class="btn" id="order">أكّد الطلب</button><span class="note" id="fee"></span></div>
</div>
<div id="done"></div>
</main>
<script>
(function(){{
  function draw(){{
    var c=W.cart(), out='', empty=!Object.keys(c).length;
    Object.keys(c).forEach(function(code){{
      var d=W.dish(code); if(!d) return;
      out+='<div class="line"><div><b>'+d.name+'</b><div class="note">'+W.money(d.price)+' × '+c[code]+'</div></div>'
        +'<div class="qty"><button data-code="'+code+'" data-d="-1">−</button><span>'+c[code]+'</span>'
        +'<button data-code="'+code+'" data-d="1">+</button></div></div>';
    }});
    if(empty) out='<p class="empty">السلة فاضية — اختار من المنيو الأول.</p>';
    else out+='<div class="line"><span>الإجمالي الفرعي</span><b>'+W.money(W.subtotal())+'</b></div>'
      +'<div class="line"><span>التوصيل</span><b>'+(W.delivery()?W.money(W.delivery()):'مجاني')+'</b></div>'
      +'<div class="line"><span>الإجمالي</span><b style="color:{C["acc"]};font-size:17px">'+W.money(W.total())+'</b></div>';
    document.getElementById('items').innerHTML=out;
    document.getElementById('fee').textContent = W.subtotal()>=W.FREE_OVER ? 'التوصيل مجاني فوق '+W.money(W.FREE_OVER) : 'ضيف '+W.money(Math.max(0,W.FREE_OVER-W.subtotal()))+' والتوصيل يبقى مجاني';
    document.querySelector('.cartlink').textContent='السلة ('+W.count()+')';
  }}
  document.getElementById('items').addEventListener('click',function(e){{
    var b=e.target.closest('button'); if(!b) return;
    var code=b.dataset.code, d=+b.dataset.d;
    W.setQty(code, (W.cart()[code]||0)+d);
    draw();
  }});
  document.getElementById('type').addEventListener('change',function(){{
    document.getElementById('addrbox').style.display = this.value==='توصيل'?'block':'none';
  }});
  document.getElementById('order').addEventListener('click',function(){{
    if(!W.count()){{ document.getElementById('msg').textContent='السلة فاضية'; return; }}
    var type=document.getElementById('type').value;
    var addr=document.getElementById('addr').value.trim();
    var name=document.getElementById('name').value.trim();
    var phone=document.getElementById('phone').value.trim();
    if(type==='توصيل' && !addr){{ document.getElementById('msg').textContent='اكتب العنوان للتوصيل'; return; }}
    if(!name||!phone){{ document.getElementById('msg').textContent='اكتب الاسم والتليفون'; return; }}
    var r=W.placeOrder({{type:type, addr:addr, name:name, phone:phone, note:document.getElementById('note').value.trim()}});
    document.getElementById('formbox').style.display='none';
    document.getElementById('items').innerHTML='<p class="empty">تم إرسال الطلب.</p>';
    document.getElementById('done').innerHTML='<div class="done"><div class="note">رقم الطلب</div>'
      +'<div class="code">'+r.code+'</div>'
      +'<p class="note">'+type+' · الإجمالي '+W.money(r.total)+' — المطبخ بدأ يجهّز، والوقت المتوقع 35 دقيقة.</p>'
      +'<div class="bar"><a class="btn sm ghost" href="menu.html">اطلب تاني</a><a class="btn sm ghost" href="book.html">احجز ترابيزة</a></div></div>';
    document.querySelector('.cartlink').textContent='السلة (0)';
  }});
  draw();
}})();
</script>"""
    return page("السلة — مطعم النيل", "راجع طلبك وأكّده.", body, active="menu")


def build_book():
    body = f"""<main class="wrap">
<h1>احجز ترابيزة</h1>
<p class="sub">اختار اليوم والساعة وعدد الأفراد، والحجز بيتأكد على طول برقم.</p>
<form class="box" id="frm">
  <div class="grid2">
    <div class="field"><label for="date">اليوم</label><input id="date" type="date"></div>
    <div class="field"><label for="time">الساعة</label>
      <select id="time"><option>13:00</option><option>14:00</option><option>15:00</option><option>19:00</option><option>20:00</option><option>21:00</option><option>22:00</option></select></div>
  </div>
  <div class="field"><label for="guests">عدد الأفراد</label>
    <select id="guests"><option>2</option><option>3</option><option>4</option><option>5</option><option>6</option><option>8</option><option>10</option></select></div>
  <div class="grid2">
    <div class="field"><label for="name">الاسم</label><input id="name" placeholder="اسمك"></div>
    <div class="field"><label for="phone">التليفون</label><input id="phone" inputmode="tel" placeholder="01xxxxxxxxx"></div>
  </div>
  <div class="bar"><button class="btn" type="submit">أكّد الحجز</button><span class="msg" id="msg"></span></div>
</form>
<div id="done"></div>
<p class="note">الترابيزة بتتحفظ 20 دقيقة بعد الموعد، ولو جيت بعد كده بنلاقي لك بديل لو فيه مكان.</p>
</main>
<script>
(function(){{
  var d=new Date(), iso=d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2);
  document.getElementById('date').value=iso;
  document.getElementById('date').min=iso;
  document.getElementById('frm').addEventListener('submit',function(e){{
    e.preventDefault();
    var name=document.getElementById('name').value.trim(), phone=document.getElementById('phone').value.trim();
    if(!name||!phone){{ document.getElementById('msg').textContent='اكتب الاسم والتليفون'; return; }}
    var code=W.book({{date:document.getElementById('date').value, time:document.getElementById('time').value,
      guests:document.getElementById('guests').value, name:name, phone:phone}});
    document.getElementById('frm').style.display='none';
    document.getElementById('done').innerHTML='<div class="done"><div class="note">رقم الحجز</div>'
      +'<div class="code">'+code+'</div>'
      +'<p class="note">'+name+' · '+document.getElementById('guests').value+' أفراد · '
      +document.getElementById('date').value+' الساعة '+document.getElementById('time').value+'</p>'
      +'<div class="bar"><a class="btn sm ghost" href="menu.html">شوف المنيو قبل ما تيجي</a></div></div>';
  }});
}})();
</script>"""
    return page("احجز ترابيزة — مطعم النيل", "حجز ترابيزة في المطعم.", body, active="book")


def build_deal():
    body = f"""<main class="wrap">
<h1>حاسبة العزيمة</h1>
<p class="sub">حدّد عدد الأفراد والميزانية للفرد، والنظام يركّب وجبة كاملة من المنيو الحقيقي جوه الميزانية.</p>
<div class="box">
  <div class="grid2">
    <div class="field"><label for="g">عدد الأفراد</label><input id="g" type="number" inputmode="numeric" value="6"></div>
    <div class="field"><label for="b">الميزانية للفرد</label><input id="b" type="number" inputmode="numeric" value="220"></div>
  </div>
  <div class="bar"><button class="btn" id="calc">احسب العزيمة</button><a class="btn ghost" href="menu.html">المنيو الكامل</a></div>
  <div id="out"></div>
</div>
</main>
<script>
(function(){{
  function buildMeal(per){{
    var left=per, chosen=[];
    [['مشاوي','ساندوتشات','بيتزا',0.6],['مقبلات',0,0.6],['حلو',0,0.6],['مشروبات',0,1]].forEach(function(spec){{
      var cats=spec.slice(0, spec.length-1), share=spec[spec.length-1];
      var cap=Math.min(left, per*share);
      var cands=W.dishes().filter(function(d){{ return cats.indexOf(d.cat)>-1 && d.price<=cap; }})
        .sort(function(a,b){{ return b.price-a.price; }});
      if(cands.length){{ chosen.push(cands[0]); left-=cands[0].price; }}
    }});
    return {{chosen:chosen, sum:per-left}};
  }}
  document.getElementById('calc').addEventListener('click',function(){{
    var g=Math.max(1,parseInt(document.getElementById('g').value||'1',10));
    var per=Math.max(50,parseInt(document.getElementById('b').value||'0',10));
    var m=buildMeal(per), chosen=m.chosen, sum=m.sum;
    if(!chosen.length){{ document.getElementById('out').innerHTML='<p class="empty">الميزانية قليلة — جرّب رقم أعلى.</p>'; return; }}
    document.getElementById('out').innerHTML='<div class="deal"><div class="note">وجبة الفرد</div>'
      +chosen.map(function(d){{ return '<div class="meal"><b>'+d.name+'</b><span class="note">'+d.cat+' · '+W.money(d.price)+'</span></div>'; }}).join('')
      +'<div class="line"><span>للوجبة الواحدة</span><b>'+W.money(sum)+'</b></div>'
      +'<div class="line"><span>الإجمالي لـ '+g+' أفراد</span><b>'+W.money(sum*g)+'</b></div>'
      +'<p class="note">'+(sum<=per?'داخل الميزانية':'أعلى من الميزانية شوية')+'</p>'
      +'<div class="bar"><a class="btn sm" href="book.html">احجز ترابيزة للعزيمة</a></div></div>';
  }});
}})();
</script>"""
    return page("حاسبة العزيمة — مطعم النيل", "ركّب وجبة كاملة داخل ميزانيتك.", body, active="deal")


def main():
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "store.js"), "w", encoding="utf-8").write(JS)
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(build_index())
    open(os.path.join(OUT, "menu.html"), "w", encoding="utf-8").write(build_menu())
    open(os.path.join(OUT, "dish.html"), "w", encoding="utf-8").write(build_dish(DISHES[0]))
    open(os.path.join(OUT, "cart.html"), "w", encoding="utf-8").write(build_cart())
    open(os.path.join(OUT, "book.html"), "w", encoding="utf-8").write(build_book())
    open(os.path.join(OUT, "deal.html"), "w", encoding="utf-8").write(build_deal())
    print("built 6 pages")


if __name__ == "__main__":
    main()
