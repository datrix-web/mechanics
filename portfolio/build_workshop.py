#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds the workshop inventory demo: workshop/*.html"""
import os, html, json

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("OUT_DIR") or os.path.join(BASE, "workshop")
FONT = os.environ.get("FONT_PATH", "../../assets/fonts/cairo.css")
HOME = os.environ.get("HOME_LINK", "../../index.html")

C = {"ink": "#101b24", "ink2": "#4a5b68", "mut": "#8798a5", "line": "#dfe6ec",
     "bg": "#f4f6f9", "card": "#ffffff", "acc": "#1b5e8c", "acc2": "#144a6f",
     "ok": "#1d7a4d", "warn": "#b45309", "bad": "#a5391b"}

PARTS = [
    dict(code="FLT-101", name="فلتر زيت تويوتا", cat="فلاتر", qty=24, minq=10, buy=180, sell=260, sup="الشرق لقطع الغيار"),
    dict(code="FLT-102", name="فلتر هواء هيونداي", cat="فلاتر", qty=6, minq=8, buy=210, sell=300, sup="الشرق لقطع الغيار"),
    dict(code="FLT-103", name="فلتر بنزين كيا", cat="فلاتر", qty=15, minq=6, buy=150, sell=220, sup="النور للتوريدات"),
    dict(code="BRK-201", name="طقم فرامل أمامي فيرنا", cat="فرامل", qty=4, minq=5, buy=850, sell=1200, sup="النور للتوريدات"),
    dict(code="BRK-202", name="دسك فرامل خلفي", cat="فرامل", qty=9, minq=4, buy=620, sell=900, sup="النور للتوريدات"),
    dict(code="IGN-301", name="بوجيهات NGK طقم 4", cat="كهرباء", qty=31, minq=12, buy=240, sell=340, sup="أبو المعاطي"),
    dict(code="IGN-302", name="كويل إشعال", cat="كهرباء", qty=3, minq=4, buy=480, sell=680, sup="أبو المعاطي"),
    dict(code="IGN-303", name="بطارية 70 أمبير", cat="كهرباء", qty=7, minq=5, buy=1900, sell=2450, sup="كلورايد مصر"),
    dict(code="ENG-401", name="سير كاتينة كامل", cat="محرك", qty=2, minq=3, buy=1450, sell=1900, sup="الشرق لقطع الغيار"),
    dict(code="ENG-402", name="طلمبة بنزين", cat="محرك", qty=5, minq=3, buy=1100, sell=1500, sup="النور للتوريدات"),
    dict(code="OIL-501", name="زيت موتور 5W-30 (5 لتر)", cat="زيوت", qty=40, minq=15, buy=1250, sell=1600, sup="موبيل البحيرة"),
    dict(code="OIL-502", name="زيت فتيس أوتوماتيك", cat="زيوت", qty=11, minq=6, buy=980, sell=1300, sup="موبيل البحيرة"),
    dict(code="ACC-601", name="مساحة زجاج أمامي", cat="كماليات", qty=18, minq=8, buy=90, sell=150, sup="أبو المعاطي"),
    dict(code="ACC-602", name="كشاف أمامي يمين", cat="كماليات", qty=1, minq=3, buy=1650, sell=2200, sup="الشرق لقطع الغيار"),
]

CATS = ["الكل", "فلاتر", "فرامل", "كهرباء", "محرك", "زيوت", "كماليات"]
SUPPLIERS = sorted({p["sup"] for p in PARTS})


def money(n):
    return f"{n:,} ج.م"


def status(q, m):
    if q <= 0:
        return ("خلص", C["bad"], "bad")
    if q < m:
        return ("تحت الحد", C["warn"], "warn")
    return ("متاح", C["ok"], "ok")


CSS = """
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:%(bg)s;color:%(ink)s;font-family:Cairo,system-ui,sans-serif;font-size:15px;line-height:1.75}
a{color:inherit;text-decoration:none}
.wrap{max-width:1180px;margin:0 auto;padding:0 16px}
header.top{position:sticky;top:0;z-index:20;background:rgba(244,246,249,.96);backdrop-filter:blur(10px);border-bottom:1px solid %(line)s}
.topin{display:flex;align-items:center;gap:12px;padding-block:12px;flex-wrap:wrap}
.logo{font-weight:900;font-size:18px}
.logo span{color:%(acc)s}
.nav{display:flex;gap:14px;font-size:13.5px;color:%(ink2)s;margin-inline-start:auto;flex-wrap:wrap}
.nav a.on{color:%(acc)s;font-weight:800}
h1{font-size:clamp(21px,5vw,30px);margin:20px 0 6px;font-weight:900;letter-spacing:-.3px}
.sub{color:%(ink2)s;margin:0 0 18px;font-size:14px}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:12px;margin:14px 0 8px}
.kpi{background:%(card)s;border:1px solid %(line)s;border-radius:14px;padding:14px}
.kpi .t{font-size:12.5px;color:%(mut)s}
.kpi .v{font-size:22px;font-weight:900;margin-top:2px}
.box{background:%(card)s;border:1px solid %(line)s;border-radius:14px;padding:16px;margin:14px 0}
.box h2{font-size:16px;margin:0 0 10px}
table{width:100%%;border-collapse:collapse;font-size:13.5px}
th,td{padding:10px 6px;border-bottom:1px solid %(line)s;text-align:start;white-space:nowrap}
th{color:%(mut)s;font-size:12px;font-weight:700}
td.wrap-cell{white-space:normal}
.rtab{table-layout:fixed;width:100%%}
.rtab th,.rtab td{padding:10px 6px;font-size:13px}
.rtab th:first-child,.rtab td:first-child{width:26%%}
.pct{display:flex;align-items:center;gap:6px}
.pct .track{flex:1;min-width:28px;height:8px;background:#eef2f6;border-radius:99px;overflow:hidden}
.pct .track i{display:block;height:8px;border-radius:99px}
.pct span{font-size:11px;color:#77828f;min-width:26px;text-align:left}
.plist{display:grid;gap:10px;grid-template-columns:repeat(auto-fill,minmax(240px,1fr))}
.pcard{display:block;background:#fff;border:1px solid #e6ecf2;border-radius:14px;padding:12px 14px;text-decoration:none;color:inherit}
.pcard .prow{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:6px}
.pcard b{font-size:15px;line-height:1.35}
.pcard .pmeta{display:flex;gap:8px;color:#77828f;font-size:12px;margin-bottom:8px}
.pcard .pmeta span{background:#f2f6fa;border-radius:8px;padding:2px 8px}
.pcard .qty{font-size:18px;font-weight:800}
.pcard .qty small{font-size:11px;font-weight:500;color:#77828f}
.pcard .prc{font-size:14px;font-weight:700;color:#0b6b5b}
.pcard .pmin{font-size:12px;color:#8b96a3}
.pill{display:inline-block;border-radius:99px;padding:2px 9px;font-size:11.5px;font-weight:700}
.pill.ok{background:#e8f4ee;color:%(ok)s}
.pill.warn{background:#fdf1e3;color:%(warn)s}
.pill.bad{background:#fbeae6;color:%(bad)s}
.bar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:12px 0}
.chip{border:1px solid %(line)s;background:#fff;border-radius:99px;padding:7px 13px;font-family:inherit;font-size:13px;color:%(ink2)s;cursor:pointer}
.chip.on{background:%(acc)s;color:#fff;border-color:%(acc)s}
input,select{font-family:inherit;font-size:13.5px;background:#fff;border:1px solid %(line)s;border-radius:9px;padding:8px 10px;color:%(ink)s;outline:none}
input[type=search]{flex:1;min-width:160px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;background:%(acc)s;color:#fff;border:0;border-radius:10px;padding:11px 18px;font-family:inherit;font-weight:800;font-size:14px;cursor:pointer}
.btn.ghost{background:#fff;color:%(ink)s;border:1px solid %(line)s}
.btn.sm{padding:7px 12px;font-size:13px}
.grid2{display:grid;grid-template-columns:1fr;gap:14px}
@media(min-width:820px){.grid2{grid-template-columns:1fr 1fr}}
.field{margin-bottom:12px}
.field label{display:block;font-size:12.5px;font-weight:700;color:%(mut)s;margin-bottom:4px}
.field input,.field select{width:100%%}
.note{font-size:12.5px;color:%(mut)s}
.empty{text-align:center;color:%(mut)s;padding:28px 0}
footer{margin-top:26px;border-top:1px solid %(line)s;padding:18px 0 30px;color:%(mut)s;font-size:12.5px}
footer .wrap{display:flex;gap:12px;flex-wrap:wrap;justify-content:space-between}
.msg{font-size:13px;font-weight:700;color:%(ok)s;min-height:20px}
""" % C

JS = r"""
(function(){
  var PK='ws.parts', MK='ws.moves', OK='ws.orders';
  function read(k,d){ try { return JSON.parse(localStorage.getItem(k)) || d; } catch(e){ return d; } }
  function write(k,v){ try { localStorage.setItem(k, JSON.stringify(v)); } catch(e){} }
  function seed(){
    if(!localStorage.getItem(PK)){ write(PK, window.SEED_PARTS || []); }
    if(!localStorage.getItem(MK)){ write(MK, window.SEED_MOVES || []); }
    if(!localStorage.getItem(OK)){ write(OK, []); }
  }
  function parts(){ seed(); return read(PK,[]); }
  function saveParts(p){ write(PK,p); }
  function moves(){ seed(); return read(MK,[]); }
  function addMove(m){ var a=moves(); a.unshift(m); write(MK,a); }
  function move(code, kind, qty, who, note){
    var ps=parts(), p=null;
    for(var i=0;i<ps.length;i++) if(ps[i].code===code) p=ps[i];
    if(!p) return null;
    var q=kind==='صرف' ? -Math.abs(qty) : Math.abs(qty);
    p.qty=Math.max(0, p.qty+q);
    saveParts(ps);
    addMove({code:code, name:p.name, kind:kind, qty:Math.abs(qty), who:who||'', note:note||'', at:Date.now()});
    return p.qty;
  }
  function money(n){ return n.toLocaleString('en-US') + ' ج.م'; }
  window.W = { parts:parts, saveParts:saveParts, moves:moves, move:move, money:money, PK:PK, MK:MK, OK:OK, seed:seed };
  document.addEventListener('DOMContentLoaded', function(){ seed(); });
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
<script>window.SEED_PARTS = {json.dumps(PARTS, ensure_ascii=False)};</script>
<script>window.SEED_MOVES = [];</script>
<script src="{root}store.js"></script>
<style>{CSS}</style>
</head>
<body>
<header class="top"><div class="wrap topin">
  <a class="logo" href="{root}index.html">مخزن<span> الورشة</span></a>
  <nav class="nav">
    <a href="{root}index.html"{cls('dash')}>الرئيسية</a>
    <a href="{root}parts.html"{cls('parts')}>الأصناف</a>
    <a href="{root}add.html"{cls('add')}>إضافة صنف</a>
    <a href="{root}suppliers.html"{cls('sup')}>الموردين</a>
    <a href="{root}report.html"{cls('rep')}>التقارير</a>
  </nav>
</div></header>
{body}
<footer><div class="wrap">
  <div>مخزن الورشة — نظام مخزون قطع غيار. عرض تجريبي من ENG:Datrix، والبيانات محفوظة في المتصفح.</div>
  <div><a href="{HOME}">رجوع للموقع الرئيسي</a></div>
</div></footer>
</body></html>
"""


def rows_low():
    out = ""
    for p in PARTS:
        if p["qty"] < p["minq"]:
            label, col, k = status(p["qty"], p["minq"])
            out += (f'<tr><td class="wrap-cell"><a href="p/{p["code"]}.html">{p["name"]}</a></td>'
                    f'<td>{p["code"]}</td><td>{p["qty"]}</td><td>{p["minq"]}</td>'
                    f'<td><span class="pill {k}">{label}</span></td></tr>')
    return out or '<tr><td colspan="4" class="empty">كل الأصناف فوق الحد الأدنى.</td></tr>'


def build_index():
    total_value = sum(p["qty"] * p["buy"] for p in PARTS)
    low = [p for p in PARTS if p["qty"] < p["minq"]]
    out_qty = sum(p["qty"] for p in PARTS)
    body = f"""<main class="wrap">
<h1>لوحة المخزن</h1>
<p class="sub">كل قطعة في الورشة، رصيدها، وحد الأمان بتاعها — والحركة بتتسجل أول بأول.</p>
<div class="kpis">
  <div class="kpi"><div class="t">الأصناف</div><div class="v">{len(PARTS)}</div></div>
  <div class="kpi"><div class="t">إجمالي القطع</div><div class="v">{out_qty}</div></div>
  <div class="kpi"><div class="t">قيمة المخزون بسعر الشراء</div><div class="v">{money(total_value)}</div></div>
  <div class="kpi"><div class="t">أصناف تحت الحد</div><div class="v" style="color:{C['warn']}">{len(low)}</div></div>
</div>
<div class="box">
  <h2>محتاج تطلبها</h2>
  <table><thead><tr><th>الصنف</th><th>الكود</th><th>الرصيد</th><th>حد الأمان</th><th>الحالة</th></tr></thead>
  <tbody>{rows_low()}</tbody></table>
</div>
<div class="grid2">
  <div class="box">
    <h2>آخر الحركات</h2>
    <table><thead><tr><th>الصنف</th><th>النوع</th><th>الكمية</th><th>الوقت</th></tr></thead>
    <tbody id="moves"></tbody></table>
  </div>
  <div class="box">
    <h2>أسرع اختصارات</h2>
    <p class="note">صرف قطعة لسيارة، أو توريد شحنة جديدة، أو إضافة صنف مش موجود.</p>
    <div class="bar">
      <a class="btn sm" href="parts.html">افتح الأصناف</a>
      <a class="btn sm ghost" href="add.html">ضيف صنف</a>
      <a class="btn sm ghost" href="report.html">التقرير الشهري</a>
    </div>
  </div>
</div>
</main>
<script>
(function(){{
  var m=W.moves().slice(0,6);
  document.getElementById('moves').innerHTML = m.length ? m.map(function(x){{
    var d=new Date(x.at);
    return '<tr><td class="wrap-cell">'+x.name+'</td><td>'+x.kind+'</td><td>'+x.qty+'</td><td>'+
      d.getHours()+':'+('0'+d.getMinutes()).slice(-2)+'</td></tr>';
  }}).join('') : '<tr><td colspan="4" class="empty">لسه مفيش حركة.</td></tr>';
}})();
</script>"""
    return page("لوحة المخزن — مخزن الورشة", "لوحة مخزون قطع الغيار: أرصدة، حد أمان، وحركة.", body, active="dash")


def build_parts():
    chips = "".join(f'<button class="chip{" on" if c=="الكل" else ""}" data-cat="{c}">{c}</button>' for c in CATS)
    body = f"""<main class="wrap">
<h1>الأصناف</h1>
<p class="sub">ابحث بالكود أو الاسم، أو فلتر بالتصنيف، وشوف الرصيد وحالته على طول.</p>
<div class="bar" id="cat">{chips}</div>
<div class="bar">
  <input type="search" id="q" placeholder="اكتب كود أو اسم القطعة">
  <span class="note" id="found"></span>
</div>
<div id="rows" class="plist"></div>
</main>
<script>
(function(){{
  var cat='الكل', q='';
  function pill(p){{
    if(p.qty<=0) return '<span class="pill bad">خلص</span>';
    if(p.qty<p.minq) return '<span class="pill warn">تحت الحد</span>';
    return '<span class="pill ok">متاح</span>';
  }}
  function draw(){{
    var ps=W.parts().slice().sort(function(a,b){{return a.code<b.code?-1:1;}});
    var n=0, html='';
    ps.forEach(function(p){{
      var ok=(cat==='الكل'||p.cat===cat)&&(!q||p.name.indexOf(q)>-1||p.code.toLowerCase().indexOf(q.toLowerCase())>-1);
      if(!ok) return; n++;
      html+='<a class="pcard" href="p/'+p.code+'.html" data-cat="'+p.cat+'">'
        + '<div class="prow"><b>'+p.name+'</b>'+pill(p)+'</div>'
        + '<div class="pmeta"><span>'+p.code+'</span><span>'+p.cat+'</span></div>'
        + '<div class="prow"><span class="qty">'+p.qty+' <small>قطعة</small></span>'
        + '<span class="prc">'+W.money(p.sell)+'</span></div>'
        + '<div class="pmin">حد الأمان '+p.minq+'</div></a>';
    }});
    document.getElementById('rows').innerHTML = html || '<p class="empty">مفيش نتايج.</p>';
    document.getElementById('found').textContent = n+' صنف';
  }}
  document.getElementById('cat').addEventListener('click', function(e){{
    var b=e.target.closest('.chip'); if(!b) return;
    [].forEach.call(this.children, function(x){{ x.classList.toggle('on', x===b); }});
    cat=b.dataset.cat; draw();
  }});
  document.getElementById('q').addEventListener('input', function(){{ q=this.value.trim(); draw(); }});
  draw();
}})();
</script>"""
    return page("الأصناف — مخزن الورشة", "قائمة قطع الغيار وأرصدتها.", body, active="parts")


def build_part(p):
    label, col, k = status(p["qty"], p["minq"])
    body = f"""<main class="wrap">
<h1>{p['name']}</h1>
<p class="sub">الكود {p['code']} · {p['cat']} · المورد: {p['sup']}</p>
<div class="kpis">
  <div class="kpi"><div class="t">الرصيد الحالي</div><div class="v" id="qty">{p['qty']}</div></div>
  <div class="kpi"><div class="t">حد الأمان</div><div class="v">{p['minq']}</div></div>
  <div class="kpi"><div class="t">سعر الشراء</div><div class="v">{money(p['buy'])}</div></div>
  <div class="kpi"><div class="t">سعر البيع</div><div class="v">{money(p['sell'])}</div></div>
</div>
<div class="grid2">
  <div class="box">
    <h2>حركة سريعة</h2>
    <div class="field"><label>الكمية</label><input id="q" type="number" value="1" min="1" inputmode="numeric"></div>
    <div class="field"><label>السيارة / البيان</label><input id="who" placeholder="مثال: فيرنا 2019 — لوحة 1234"></div>
    <div class="bar">
      <button class="btn" id="out">صرف من المخزن</button>
      <button class="btn ghost" id="in">توريد للمخزن</button>
    </div>
    <div class="msg" id="msg"></div>
    <div class="note">الحالة دلوقتي: <span class="pill {k}">{label}</span></div>
  </div>
  <div class="box">
    <h2>آخر حركات الصنف</h2>
    <table><thead><tr><th>النوع</th><th>الكمية</th><th>البيان</th></tr></thead><tbody id="moves"></tbody></table>
  </div>
</div>
<p class="note" style="margin-top:12px"><a href="../parts.html">رجوع للأصناف</a></p>
</main>
<script>
(function(){{
  var code='{p['code']}';
  function draw(){{
    var m=W.moves().filter(function(x){{return x.code===code;}}).slice(0,8);
    document.getElementById('moves').innerHTML=m.length?m.map(function(x){{
      return '<tr><td>'+x.kind+'</td><td>'+x.qty+'</td><td class="wrap-cell">'+(x.who||'—')+'</td></tr>';
    }}).join(''):'<tr><td colspan="3" class="empty">مفيش حركة على الصنف ده.</td></tr>';
    var ps=W.parts().filter(function(x){{return x.code===code;}})[0];
    document.getElementById('qty').textContent=ps?ps.qty:0;
  }}
  document.getElementById('out').onclick=function(){{
    var q=+document.getElementById('q').value||1, who=document.getElementById('who').value.trim();
    W.move(code,'صرف',q,who); document.getElementById('msg').textContent='اتصرف '+q+' من المخزن';
    draw();
  }};
  document.getElementById('in').onclick=function(){{
    var q=+document.getElementById('q').value||1, who=document.getElementById('who').value.trim();
    W.move(code,'توريد',q,who||'توريد من '+'{p['sup']}'); document.getElementById('msg').textContent='اتورد '+q+' للمخزن';
    draw();
  }};
  draw();
}})();
</script>"""
    return page(p["name"] + " — مخزن الورشة", p["name"] + " — رصيد وحركة.", body, root="../", active="parts")


def build_add():
    cats = "".join(f"<option>{c}</option>" for c in CATS[1:])
    sups = "".join(f"<option>{s}</option>" for s in SUPPLIERS)
    body = f"""<main class="wrap">
<h1>إضافة صنف</h1>
<p class="sub">سجّل قطعة جديدة بكودها وحد الأمان، وهتظهر في الأصناف على طول.</p>
<div class="box">
  <div class="field"><label>اسم الصنف</label><input id="f-name" placeholder="مثال: فلتر تكييف"></div>
  <div class="field"><label>الكود</label><input id="f-code" placeholder="مثال: FLT-104"></div>
  <div class="field"><label>التصنيف</label><select id="f-cat">{cats}</select></div>
  <div class="field"><label>المورد</label><select id="f-sup">{sups}</select></div>
  <div class="field"><label>الرصيد الابتدائي</label><input id="f-qty" type="number" value="0" min="0" inputmode="numeric"></div>
  <div class="field"><label>حد الأمان</label><input id="f-min" type="number" value="5" min="0" inputmode="numeric"></div>
  <div class="field"><label>سعر الشراء</label><input id="f-buy" type="number" value="0" min="0" inputmode="numeric"></div>
  <div class="field"><label>سعر البيع</label><input id="f-sell" type="number" value="0" min="0" inputmode="numeric"></div>
  <div class="msg" id="msg" style="color:{C['bad']}"></div>
  <button class="btn" id="save">حفظ الصنف</button>
</div>
</main>
<script>
(function(){{
  document.getElementById('save').onclick=function(){{
    var name=document.getElementById('f-name').value.trim(), code=document.getElementById('f-code').value.trim().toUpperCase();
    var msg=document.getElementById('msg');
    if(name.length<3){{ msg.textContent='اكتب اسم الصنف'; return; }}
    if(code.length<3){{ msg.textContent='اكتب كود للصنف'; return; }}
    var ps=W.parts();
    if(ps.some(function(p){{return p.code===code;}})){{ msg.textContent='الكود ده موجود بالفعل'; return; }}
    ps.push({{code:code, name:name, cat:document.getElementById('f-cat').value, sup:document.getElementById('f-sup').value,
      qty:+document.getElementById('f-qty').value||0, minq:+document.getElementById('f-min').value||0,
      buy:+document.getElementById('f-buy').value||0, sell:+document.getElementById('f-sell').value||0}});
    W.saveParts(ps);
    msg.style.color='#1d7a4d'; msg.textContent='اتحفظ. جاري التحويل للأصناف...';
    setTimeout(function(){{ location.href='parts.html'; }}, 700);
  }};
}})();
</script>"""
    return page("إضافة صنف — مخزن الورشة", "إضافة قطعة غيار جديدة للمخزن.", body, active="add")


def build_suppliers():
    rows = ""
    for s in SUPPLIERS:
        items = [p for p in PARTS if p["sup"] == s]
        val = sum(p["qty"] * p["buy"] for p in items)
        low = sum(1 for p in items if p["qty"] < p["minq"])
        flag = '<span class="pill warn">' + str(low) + ' تحت الحد</span>' if low else '—'
        rows += (f'<tr><td class="wrap-cell">{s}</td><td>{len(items)}</td><td>{money(val)}</td>'
                 f'<td>{flag}</td></tr>')
    body = f"""<main class="wrap">
<h1>الموردين</h1>
<p class="sub">مين بيورد إيه، وقيمة المخزون اللي جاي منه.</p>
<div class="box" style="overflow-x:auto">
<table><thead><tr><th>المورد</th><th>عدد الأصناف</th><th>قيمة المخزون</th><th>تحت الحد</th></tr></thead>
<tbody>{rows}</tbody></table>
</div>
</main>"""
    return page("الموردين — مخزن الورشة", "موردو قطع الغيار وقيمة مخزونهم.", body, active="sup")


def build_report():
    body = f"""<main class="wrap">
<h1>التقرير</h1>
<p class="sub">قيمة المخزون لكل تصنيف، وأكتر الأصناف اللي محتاجة طلب.</p>
<div class="box" style="overflow-x:auto">
<table class="rtab"><thead><tr><th>التصنيف</th><th>عدد القطع</th><th>قيمة المخزون</th><th>النسبة</th></tr></thead>
<tbody id="catrows"></tbody></table>
</div>
<div class="box">
  <h2>محتاجة طلب فورًا</h2>
  <table><thead><tr><th>الصنف</th><th>الرصيد</th><th>حد الأمان</th><th>المطلوب طلبه</th></tr></thead>
  <tbody id="lowrows"></tbody></table>
</div>
</main>
<script>
(function(){{
  var ps=W.parts(), cats={{}}, total=0;
  ps.forEach(function(p){{
    if(!cats[p.cat]) cats[p.cat]=[0,0];
    cats[p.cat][0]+=p.qty*p.buy; cats[p.cat][1]+=p.qty; total+=p.qty*p.buy;
  }});
  var keys=Object.keys(cats).sort(function(a,b){{return cats[b][0]-cats[a][0];}});
  document.getElementById('catrows').innerHTML=keys.map(function(k){{
    var pct=total?Math.round(cats[k][0]*100/total):0;
    return '<tr><td>'+k+'</td><td>'+cats[k][1]+'</td><td>'+W.money(cats[k][0])+'</td>'
      +'<td><div class="pct"><div class="track"><i style="width:'+pct+'%;background:{C["acc"]}"></i></div>'
      +'<span>'+pct+'%</span></div></td></tr>';
  }}).join('') || '<tr><td colspan="5" class="empty">مفيش بيانات.</td></tr>';
  var low=ps.filter(function(p){{return p.qty<p.minq;}});
  document.getElementById('lowrows').innerHTML=low.length?low.map(function(p){{
    return '<tr><td class="wrap-cell">'+p.name+'</td><td>'+p.qty+'</td><td>'+p.minq+'</td><td><b>'+Math.max(0,p.minq*2-p.qty)+'</b></td></tr>';
  }}).join(''):'<tr><td colspan="4" class="empty">مفيش أصناف تحت الحد.</td></tr>';
}})();
</script>"""
    return page("التقرير — مخزن الورشة", "تقرير قيمة المخزون والأصناف الناقصة.", body, active="rep")


def main():
    os.makedirs(os.path.join(OUT, "p"), exist_ok=True)
    open(os.path.join(OUT, "store.js"), "w", encoding="utf-8").write(JS)
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(build_index())
    open(os.path.join(OUT, "parts.html"), "w", encoding="utf-8").write(build_parts())
    open(os.path.join(OUT, "add.html"), "w", encoding="utf-8").write(build_add())
    open(os.path.join(OUT, "suppliers.html"), "w", encoding="utf-8").write(build_suppliers())
    open(os.path.join(OUT, "report.html"), "w", encoding="utf-8").write(build_report())
    for p in PARTS:
        open(os.path.join(OUT, "p", p["code"] + ".html"), "w", encoding="utf-8").write(build_part(p))
    print("built", len(PARTS) + 5, "pages")


if __name__ == "__main__":
    main()
