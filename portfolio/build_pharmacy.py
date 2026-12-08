#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds the pharmacy demo: pharmacy/*.html"""
import os, html, json

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("OUT_DIR") or os.path.join(BASE, "pharmacy")
FONT = os.environ.get("FONT_PATH", "../../assets/fonts/cairo.css")
HOME = os.environ.get("HOME_LINK", "../../index.html")

C = {"ink": "#0d1f1c", "ink2": "#3f5b55", "mut": "#7f978f", "line": "#dce8e3",
     "bg": "#f2f8f6", "card": "#ffffff", "acc": "#0b7a63", "acc2": "#075c4a",
     "ok": "#1d7a4d", "warn": "#b45309", "bad": "#a5391b", "info": "#1b5e8c"}

# expiry dates are ISO strings; the page recomputes days-to-expiry against the real date
ITEMS = [
    dict(code="PH-101", name="باراسيتامول 500 مجم", form="أقراص", price=25, qty=120, exp="2027-06-30", batch="B-4471"),
    dict(code="PH-102", name="أوجمنتين 1 جم", form="أقراص", price=185, qty=34, exp="2027-02-28", batch="B-8812"),
    dict(code="PH-103", name="كونكور 5 مجم", form="أقراص", price=95, qty=48, exp="2027-09-30", batch="B-2210"),
    dict(code="PH-104", name="فيتامين د 50000", form="كبسولات", price=60, qty=26, exp="2026-12-31", batch="B-1190"),
    dict(code="PH-105", name="أوميجا 3", form="كبسولات", price=140, qty=18, exp="2027-04-30", batch="B-3320"),
    dict(code="PH-106", name="شراب كحة للأطفال", form="شراب", price=55, qty=22, exp="2026-12-20", batch="B-7745"),
    dict(code="PH-107", name="قطرة عين مرطبة", form="قطرة", price=45, qty=9, exp="2027-01-31", batch="B-5561"),
    dict(code="PH-108", name="مرهم مضاد حيوي", form="مرهم", price=38, qty=15, exp="2026-11-30", batch="B-9902"),
    dict(code="PH-109", name="أنسولين قلم", form="حقن", price=320, qty=6, exp="2027-03-31", batch="B-6678"),
    dict(code="PH-110", name="أموكسيسيلين 500", form="كبسولات", price=75, qty=40, exp="2027-07-31", batch="B-4409"),
    dict(code="PH-111", name="محلول معالجة جفاف", form="أكياس", price=12, qty=60, exp="2027-08-31", batch="B-1123"),
    dict(code="PH-112", name="كريم واقي شمس", form="كريم", price=210, qty=11, exp="2027-05-31", batch="B-8877"),
]
FORMS = ["الكل", "أقراص", "كبسولات", "شراب", "قطرة", "مرهم", "حقن", "أكياس", "كريم"]


def money(n):
    return f"{n:,} ج.م"


CSS = """
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:__BG__;color:__INK__;font-family:Cairo,system-ui,sans-serif;font-size:15px;line-height:1.75}
a{color:inherit;text-decoration:none}
.wrap{max-width:1120px;margin:0 auto;padding:0 16px}
header.top{position:sticky;top:0;z-index:20;background:rgba(242,248,246,.97);backdrop-filter:blur(10px);border-bottom:1px solid __LINE__}
.topin{display:flex;align-items:center;gap:12px;padding-block:12px;flex-wrap:wrap}
.logo{font-weight:900;font-size:18px}
.logo span{color:__ACC__}
.nav{display:flex;gap:13px;font-size:13.5px;color:__INK2__;margin-inline-start:auto;flex-wrap:wrap}
.nav a.on{color:__ACC__;font-weight:800}
h1{font-size:clamp(21px,5vw,30px);margin:20px 0 6px;font-weight:900;letter-spacing:-.3px}
h2{font-size:16px;margin:0 0 10px}
.sub{color:__INK2__;margin:0 0 18px;font-size:14px}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:12px;margin:14px 0 8px}
.kpi{background:__CARD__;border:1px solid __LINE__;border-radius:14px;padding:14px}
.kpi .t{font-size:12.5px;color:__MUT__}
.kpi .v{font-size:22px;font-weight:900;margin-top:2px}
.box{background:__CARD__;border:1px solid __LINE__;border-radius:14px;padding:16px;margin:14px 0}
table{width:100%;border-collapse:collapse;font-size:13.5px}
th,td{padding:10px 6px;border-bottom:1px solid __LINE__;text-align:start;white-space:normal}
th{color:__MUT__;font-size:12px;font-weight:700}
.pill{display:inline-block;border-radius:99px;padding:2px 9px;font-size:11.5px;font-weight:700}
.pill.ok{background:#e6f4ec;color:__OK__}
.pill.warn{background:#fdf1e3;color:__WARN__}
.pill.bad{background:#fbeae6;color:__BAD__}
.pill.info{background:#e8f0f7;color:__INFO__}
.bar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:12px 0}
.chip{border:1px solid __LINE__;background:#fff;border-radius:99px;padding:7px 13px;font-family:inherit;font-size:13px;color:__INK2__;cursor:pointer}
.chip.on{background:__ACC__;color:#fff;border-color:__ACC__}
input,select,textarea{font-family:inherit;font-size:13.5px;background:#fff;border:1px solid __LINE__;border-radius:9px;padding:8px 10px;color:__INK__;outline:none}
input[type=search]{flex:1;min-width:150px}
textarea{width:100%;min-height:70px;resize:vertical}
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
.slist{display:grid;gap:10px;grid-template-columns:repeat(auto-fill,minmax(240px,1fr))}
.scard{display:block;background:#fff;border:1px solid __LINE__;border-radius:14px;padding:12px 14px;color:inherit}
.scard .row{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:6px}
.scard b{font-size:15px}
.scard .meta{display:flex;gap:8px;color:__MUT__;font-size:12px;margin-bottom:8px}
.scard .meta span{background:#eef5f2;border-radius:8px;padding:2px 8px}
.scard .sm{font-size:12.5px;color:__INK2__;display:flex;justify-content:space-between;gap:8px}
.line{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:9px 0;border-bottom:1px solid __LINE__}
.line .pill{flex:0 0 auto;align-self:center}
.line b{font-weight:800}
.qty{display:inline-flex;align-items:center;gap:8px}
.qty button{width:30px;height:30px;border-radius:8px;border:1px solid __LINE__;background:#fff;font-family:inherit;font-size:16px;font-weight:800;cursor:pointer;color:__INK__}
.done{background:#eaf6ef;border:1px solid #b9dcc7;border-radius:14px;padding:16px;margin:12px 0}
.done .code{font-size:20px;font-weight:900;color:__OK__}
.warnbox{background:#fdf6ec;border:1px solid #f0dcc0;border-radius:12px;padding:12px;margin:10px 0;font-size:13px;color:#7a4a10}
"""


def css():
    s = CSS
    for k, v in C.items():
        s = s.replace("__" + k.upper() + "__", v)
    return s


JS = r"""
(function(){
  var IK='ph.items', RK='ph.rx', SK='ph.seq';
  var MO=['يناير','فبراير','مارس','أبريل','مايو','يونيو','يوليو','أغسطس','سبتمبر','أكتوبر','نوفمبر','ديسمبر'];
  function pad(n){ return ('0'+n).slice(-2); }
  function d2(s){ var p=s.split('-'); return new Date(+p[0], +p[1]-1, +p[2]); }
  function isoOf(d){ return d.getFullYear()+'-'+pad(d.getMonth()+1)+'-'+pad(d.getDate()); }
  function todayISO(){ return isoOf(new Date()); }
  window.TODAY=todayISO();
  function read(k,d){ try { var v=JSON.parse(localStorage.getItem(k)); return v===null?d:v; } catch(e){ return d; } }
  function write(k,v){ try { localStorage.setItem(k, JSON.stringify(v)); } catch(e){} }
  function seed(){ if(!localStorage.getItem(IK)) write(IK, window.SEED_ITEMS||[]); if(!localStorage.getItem(RK)) write(RK, []); }
  function items(){ seed(); return read(IK,[]); }
  function save(a){ write(IK,a); }
  function one(code){ var a=items(); for(var i=0;i<a.length;i++) if(a[i].code===code) return a[i]; return null; }
  function daysTo(iso){ return Math.round((d2(iso)-d2(todayISO()))/86400000); }
  function fmt(iso){ var p=iso.split('-'); return p[2]+'/'+p[1]+'/'+p[0]; }
  function st(it){
    var d=daysTo(it.exp);
    if(d<0) return {label:'منتهي', k:'bad', d:d};
    if(d<=30) return {label:'بينتهي خلال '+d+' يوم', k:'bad', d:d};
    if(d<=90) return {label:'باقي '+d+' يوم', k:'warn', d:d};
    return {label:'سليم', k:'ok', d:d};
  }
  function money(n){ return (n||0).toLocaleString('en-US') + ' ج.م'; }
  function dispense(code, qty){
    var a=items();
    for(var i=0;i<a.length;i++) if(a[i].code===code){ a[i].qty=Math.max(0, a[i].qty-Math.abs(qty)); }
    save(a);
  }
  function addRx(o){
    var n=read(SK,0)+1; write(SK,n);
    var code='RX-'+(1000+n);
    var list=read(RK,[]);
    list.unshift({code:code, lines:o.lines, total:o.total, patient:o.patient||'', doctor:o.doctor||'', at:todayISO()});
    write(RK,list);
    o.lines.forEach(function(l){ dispense(l.code, l.qty); });
    return code;
  }
  function rx(){ seed(); return read(RK,[]); }
  window.W = { items:items, one:one, daysTo:daysTo, fmt:fmt, st:st, money:money, dispense:dispense, addRx:addRx, rx:rx,
    todayISO:todayISO, save:save };
  document.addEventListener('DOMContentLoaded', function(){
    [].forEach.call(document.querySelectorAll('.js-today'), function(e){ e.textContent=new Date().getDate()+' '+MO[new Date().getMonth()]+' '+new Date().getFullYear(); });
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
<script>window.SEED_ITEMS = {json.dumps(ITEMS, ensure_ascii=False)};</script>
<script src="{root}store.js"></script>
<style>{css()}</style>
</head>
<body>
<header class="top"><div class="wrap topin">
  <a class="logo" href="{root}index.html">صيدلية <span>النيل</span></a>
  <nav class="nav">
    <a href="{root}index.html"{cls('home')}>الرئيسية</a>
    <a href="{root}stock.html"{cls('stock')}>المخزون</a>
    <a href="{root}rx.html"{cls('rx')}>عدّاد الروشتة</a>
    <a href="{root}expiry.html"{cls('exp')}>الصلاحية</a>
  </nav>
</div></header>
{body}
<footer><div class="wrap">
  <div>صيدلية النيل — عرض تجريبي من ENG:Datrix. البيانات محفوظة في المتصفح، والوصفات للعرض فقط.</div>
  <div><a href="{HOME}">رجوع للموقع الرئيسي</a></div>
</div></footer>
</body></html>
"""


def build_index():
    value = sum(i["qty"] * i["price"] for i in ITEMS)
    body = f"""<main class="wrap">
<h1>لوحة الصيدلية</h1>
<p class="sub">المخزون، اللي قرب ينتهي، وعدّاد الروشتة اللي بيقولك الدوا موجود ولا لأ قبل ما تصرفه.</p>
<div class="kpis">
  <div class="kpi"><div class="t">أصناف</div><div class="v" id="n">—</div></div>
  <div class="kpi"><div class="t">قيمة المخزون</div><div class="v" id="val">—</div></div>
  <div class="kpi"><div class="t">بينتهي خلال 90 يوم</div><div class="v" id="exp" style="color:{C['warn']}">—</div></div>
  <div class="kpi"><div class="t">وصفات مصروفة</div><div class="v" id="rxn">—</div></div>
</div>
<div class="box">
  <h2>عدّاد الروشتة — السريع</h2>
  <p class="note">اكتب اسم الدوا أو الكود، شوف المتاح والصلاحية، وضيفه للروشتة.</p>
  <div class="bar"><input type="search" id="q" placeholder="اسم الدوا أو الكود"><span class="note" id="found"></span></div>
  <div id="list"></div>
  <div class="bar"><a class="btn sm" href="rx.html">افتح عدّاد الروشتة الكامل</a></div>
</div>
<div class="box">
  <h2>محتاج طلب من المخزن</h2>
  <div id="low"></div>
</div>
</main>
<script>
(function(){{
  var its=W.items();
  document.getElementById('n').textContent=its.length;
  document.getElementById('val').textContent=W.money(its.reduce(function(t,i){{ return t+i.qty*i.price; }},0));
  var exp=its.filter(function(i){{ var d=W.daysTo(i.exp); return d<=90; }});
  document.getElementById('exp').textContent=exp.length;
  document.getElementById('rxn').textContent=W.rx().length;
  document.getElementById('low').innerHTML=exp.length?exp.sort(function(a,b){{ return W.daysTo(a.exp)-W.daysTo(b.exp); }}).map(function(i){{
    var s=W.st(i);
    return '<div class="line"><div><b>'+i.name+'</b><div class="note">'+i.code+' · دفعة '+i.batch+' · ينتهي '+W.fmt(i.exp)+'</div></div>'
      +'<span class="pill '+s.k+'">'+s.label+'</span></div>';
  }}).join(''):'<p class="empty">مفيش حاجة قربت تنتهي.</p>';
  function draw(){{
    var q=(document.getElementById('q').value||'').trim(), n=0, out='';
    its.forEach(function(i){{
      if(q && i.name.indexOf(q)<0 && i.code.toLowerCase().indexOf(q.toLowerCase())<0) return;
      n++; if(n>6) return;
      var s=W.st(i);
      out+='<div class="line"><div><b>'+i.name+'</b><div class="note">'+i.form+' · متاح '+i.qty+' · '+W.money(i.price)+'</div></div>'
        +'<span class="pill '+s.k+'">'+s.label+'</span></div>';
    }});
    document.getElementById('list').innerHTML=out||'<p class="empty">مفيش دوا بالاسم ده.</p>';
    document.getElementById('found').textContent=n+' نتيجة';
  }}
  document.getElementById('q').addEventListener('input',draw);
  draw();
}})();
</script>"""
    return page("صيدلية النيل — لوحة الصيدلية", "مخزون الصيدلية والصلاحيات وعدّاد الروشتة.", body, active="home")


def build_stock():
    chips = "".join(f'<button class="chip{" on" if f=="الكل" else ""}" data-form="{f}">{f}</button>' for f in FORMS)
    body = f"""<main class="wrap">
<h1>المخزون</h1>
<p class="sub">كل صنف وكميته وصلاحيته — واللي قرب ينتهي بيظهر بلونه على طول.</p>
<div class="bar" id="forms">{chips}</div>
<div class="bar"><input type="search" id="q" placeholder="اسم الدوا أو الكود"><span class="note" id="found"></span></div>
<div id="list" class="slist"></div>
</main>
<script>
(function(){{
  var form='الكل';
  function draw(){{
    var q=(document.getElementById('q').value||'').trim(), n=0, out='';
    W.items().forEach(function(i){{
      if(form!=='الكل' && i.form!==form) return;
      if(q && i.name.indexOf(q)<0 && i.code.toLowerCase().indexOf(q.toLowerCase())<0) return;
      n++;
      var s=W.st(i);
      out+='<a class="scard" href="item.html?code='+i.code+'">'
        +'<div class="row"><b>'+i.name+'</b><span class="pill '+s.k+'">'+s.label+'</span></div>'
        +'<div class="meta"><span>'+i.form+'</span><span>'+i.code+'</span></div>'
        +'<div class="sm"><span>متاح '+i.qty+'</span><span>'+W.money(i.price)+'</span></div>'
        +'<div class="note">ينتهي '+W.fmt(i.exp)+' · دفعة '+i.batch+'</div></a>';
    }});
    document.getElementById('list').innerHTML=out||'<p class="empty">مفيش نتايج.</p>';
    document.getElementById('found').textContent=n+' صنف';
  }}
  document.getElementById('forms').addEventListener('click',function(e){{
    var b=e.target.closest('.chip'); if(!b) return;
    [].forEach.call(this.children,function(x){{ x.classList.toggle('on',x===b); }});
    form=b.dataset.form; draw();
  }});
  document.getElementById('q').addEventListener('input',draw);
  draw();
}})();
</script>"""
    return page("المخزون — صيدلية النيل", "مخزون الأصناف والصلاحيات.", body, active="stock")


def build_item(it):
    body = f"""<main class="wrap">
<p class="note" style="margin-top:16px"><a href="stock.html">← المخزون</a></p>
<h1 id="nm">{html.escape(it["name"])}</h1>
<p class="sub" id="sub">{it["code"]} · {it["form"]}</p>
<div class="kpis">
  <div class="kpi"><div class="t">المتاح</div><div class="v" id="qty">—</div></div>
  <div class="kpi"><div class="t">السعر</div><div class="v" id="pr">—</div></div>
  <div class="kpi"><div class="t">الصلاحية</div><div class="v" id="exp" style="font-size:16px">—</div></div>
  <div class="kpi"><div class="t">الدفعة</div><div class="v" id="batch" style="font-size:16px">—</div></div>
</div>
<div class="box">
  <h2>صرف من المخزون</h2>
  <div class="bar">
    <div class="qty"><button id="minus">−</button><span id="q">1</span><button id="plus">+</button></div>
    <button class="btn sm" id="out">اصرف</button>
    <a class="btn sm ghost" href="rx.html">عدّاد الروشتة</a>
  </div>
  <div class="msg" id="msg"></div>
  <div id="warn"></div>
</div>
</main>
<script>
(function(){{
  var code=new URLSearchParams(location.search).get('code')||'{it["code"]}';
  var qty=1;
  function draw(){{
    var i=W.one(code);
    if(!i){{ document.querySelector('main').innerHTML='<p class="empty">الصنف مش موجود.</p>'; return; }}
    var s=W.st(i);
    document.getElementById('nm').textContent=i.name;
    document.getElementById('sub').textContent=i.code+' · '+i.form;
    document.getElementById('qty').textContent=i.qty;
    document.getElementById('pr').textContent=W.money(i.price);
    document.getElementById('exp').textContent=W.fmt(i.exp);
    document.getElementById('batch').textContent=i.batch;
    document.getElementById('warn').innerHTML = s.d<=30 ? '<div class="warnbox">الصلاحية: '+s.label+' — رتّب البديل أو ارجعه للمورد.</div>' : '';
  }}
  document.getElementById('plus').addEventListener('click',function(){{ qty++; document.getElementById('q').textContent=qty; }});
  document.getElementById('minus').addEventListener('click',function(){{ qty=Math.max(1,qty-1); document.getElementById('q').textContent=qty; }});
  document.getElementById('out').addEventListener('click',function(){{
    var i=W.one(code), s=W.st(i);
    if(s.d<0){{ document.getElementById('msg').textContent='الصنف منتهي — مينفعش يتصرف'; return; }}
    if(i.qty<qty){{ document.getElementById('msg').textContent='المتاح '+i.qty+' بس'; return; }}
    W.dispense(code,qty);
    document.getElementById('msg').textContent='اتصرف '+qty+' — الباقي '+(W.one(code).qty);
    draw();
  }});
  draw();
}})();
</script>"""
    return page("صنف — صيدلية النيل", "بيانات الصنف وصلاحيته.", body)


def build_rx():
    body = f"""<main class="wrap">
<h1>عدّاد الروشتة</h1>
<p class="sub">ضيف أدوية الروشتة واحد واحد، والنظام يتحقق من المتاح والصلاحية قبل ما يصرف.</p>
<div class="box">
  <div class="bar"><input type="search" id="q" placeholder="اكتب اسم الدوا أو الكود"><span class="note" id="found"></span></div>
  <div id="sug"></div>
</div>
<div class="box">
  <h2>الروشتة</h2>
  <div id="lines"></div>
  <div id="totals"></div>
  <div id="warn"></div>
  <div class="grid2" style="margin-top:10px">
    <div class="field"><label for="pat">اسم المريض</label><input id="pat" placeholder="اسم المريض"></div>
    <div class="field"><label for="doc">الطبيب</label><input id="doc" placeholder="اسم الطبيب"></div>
  </div>
  <div class="bar"><button class="btn" id="go">اصرف الروشتة</button><span class="msg" id="msg"></span></div>
</div>
<div id="done"></div>
</main>
<script>
(function(){{
  var lines=[];
  function drawSug(){{
    var q=(document.getElementById('q').value||'').trim(), n=0, out='';
    if(q) W.items().forEach(function(i){{
      if(i.name.indexOf(q)<0 && i.code.toLowerCase().indexOf(q.toLowerCase())<0) return;
      n++; if(n>5) return;
      var s=W.st(i);
      out+='<div class="line"><div><b>'+i.name+'</b><div class="note">'+i.form+' · متاح '+i.qty+' · '+W.money(i.price)+'</div></div>'
        +'<div class="qty"><span class="pill '+s.k+'">'+s.label+'</span>'
        +'<button class="btn sm" data-add="'+i.code+'">ضيف</button></div></div>';
    }});
    document.getElementById('sug').innerHTML=out||(q?'<p class="empty">مفيش دوا بالاسم ده.</p>':'');
    document.getElementById('found').textContent=q?n+' نتيجة':'';
  }}
  function drawLines(){{
    var tot=0;
    document.getElementById('lines').innerHTML=lines.length?lines.map(function(l,idx){{
      var i=W.one(l.code), s=W.st(i); tot+=i.price*l.qty;
      return '<div class="line"><div><b>'+i.name+'</b><div class="note">'+i.form+' · '+W.money(i.price)+' × '+l.qty
        +' · متاح '+i.qty+'</div></div>'
        +'<div class="qty"><span class="pill '+s.k+'">'+s.label+'</span>'
        +'<button data-rm="'+idx+'">✕</button></div></div>';
    }}).join(''):'<p class="empty">الروشتة فاضية.</p>';
    document.getElementById('totals').innerHTML=lines.length?'<div class="line"><span>الإجمالي</span><b style="color:{C['acc']};font-size:17px">'+W.money(tot)+'</b></div>':'';
    var warn=lines.filter(function(l){{ var i=W.one(l.code); return W.daysTo(i.exp)<=30; }});
    document.getElementById('warn').innerHTML=warn.length?'<div class="warnbox">في '+warn.length+' دوا صلاحيته قريبة — راجع الدفعة قبل الصرف.</div>':'';
  }}
  document.getElementById('q').addEventListener('input',drawSug);
  document.getElementById('sug').addEventListener('click',function(e){{
    var b=e.target.closest('button[data-add]'); if(!b) return;
    var code=b.dataset.add, i=W.one(code);
    var ex=lines.filter(function(l){{ return l.code===code; }})[0];
    if(ex) ex.qty++; else lines.push({{code:code, qty:1}});
    document.getElementById('q').value=''; drawSug(); drawLines();
  }});
  document.getElementById('lines').addEventListener('click',function(e){{
    var b=e.target.closest('button[data-rm]'); if(!b) return;
    lines.splice(+b.dataset.rm,1); drawLines();
  }});
  document.getElementById('go').addEventListener('click',function(){{
    if(!lines.length){{ document.getElementById('msg').textContent='الروشتة فاضية'; return; }}
    for(var k=0;k<lines.length;k++){{
      var i=W.one(lines[k].code);
      if(W.daysTo(i.exp)<0){{ document.getElementById('msg').textContent=i.name+' منتهي — شيله من الروشتة'; return; }}
      if(i.qty<lines[k].qty){{ document.getElementById('msg').textContent=i.name+': المتاح '+i.qty+' بس'; return; }}
    }}
    var tot=0; lines.forEach(function(l){{ tot+=W.one(l.code).price*l.qty; }});
    var code=W.addRx({{lines:lines.slice(), total:tot, patient:document.getElementById('pat').value.trim(), doctor:document.getElementById('doc').value.trim()}});
    document.getElementById('done').innerHTML='<div class="done"><div class="note">رقم الروشتة</div><div class="code">'+code+'</div>'
      +'<p class="note">اتصرفت '+lines.length+' صنف · الإجمالي '+W.money(tot)+'</p>'
      +'<div class="bar"><a class="btn sm ghost" href="stock.html">المخزون</a><a class="btn sm ghost" href="index.html">الرئيسية</a></div></div>';
    lines=[]; drawLines();
  }});
  drawLines();
}})();
</script>"""
    return page("عدّاد الروشتة — صيدلية النيل", "صرف روشتة مع فحص المتاح والصلاحية.", body, active="rx")


def build_expiry():
    body = f"""<main class="wrap">
<h1>الصلاحية</h1>
<p class="sub">اللي منتهي، واللي بينتهي خلال 30 و90 يوم، وقيمة المخزون المعرّضة للخسارة.</p>
<div class="kpis">
  <div class="kpi"><div class="t">منتهي</div><div class="v" id="k0" style="color:{C['bad']}">—</div></div>
  <div class="kpi"><div class="t">خلال 30 يوم</div><div class="v" id="k30" style="color:{C['bad']}">—</div></div>
  <div class="kpi"><div class="t">خلال 90 يوم</div><div class="v" id="k90" style="color:{C['warn']}">—</div></div>
  <div class="kpi"><div class="t">قيمة معرّضة</div><div class="v" id="kval">—</div></div>
</div>
<div class="box">
  <h2>مرتّب بالأقرب انتهاءً</h2>
  <div id="list"></div>
</div>
</main>
<script>
(function(){{
  var its=W.items().slice().sort(function(a,b){{ return W.daysTo(a.exp)-W.daysTo(b.exp); }});
  var d0=its.filter(function(i){{ return W.daysTo(i.exp)<0; }});
  var d30=its.filter(function(i){{ var d=W.daysTo(i.exp); return d>=0 && d<=30; }});
  var d90=its.filter(function(i){{ var d=W.daysTo(i.exp); return d>30 && d<=90; }});
  document.getElementById('k0').textContent=d0.length;
  document.getElementById('k30').textContent=d30.length;
  document.getElementById('k90').textContent=d90.length;
  document.getElementById('kval').textContent=W.money(d0.concat(d30,d90).reduce(function(t,i){{ return t+i.qty*i.price; }},0));
  document.getElementById('list').innerHTML=its.map(function(i){{
    var s=W.st(i);
    return '<div class="line"><div><b>'+i.name+'</b><div class="note">'+i.code+' · دفعة '+i.batch+' · '+i.qty+' علبة · '+W.money(i.qty*i.price)+'</div></div>'
      +'<div style="text-align:left"><div>'+W.fmt(i.exp)+'</div><span class="pill '+s.k+'">'+s.label+'</span></div></div>';
  }}).join('');
}})();
</script>"""
    return page("الصلاحية — صيدلية النيل", "تقرير صلاحيات المخزون.", body, active="exp")


def main():
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "store.js"), "w", encoding="utf-8").write(JS)
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(build_index())
    open(os.path.join(OUT, "stock.html"), "w", encoding="utf-8").write(build_stock())
    open(os.path.join(OUT, "item.html"), "w", encoding="utf-8").write(build_item(ITEMS[0]))
    open(os.path.join(OUT, "rx.html"), "w", encoding="utf-8").write(build_rx())
    open(os.path.join(OUT, "expiry.html"), "w", encoding="utf-8").write(build_expiry())
    print("built 5 pages")


if __name__ == "__main__":
    main()
