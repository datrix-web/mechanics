#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds the clinic demo: clinic/*.html"""
import os, html, json

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("OUT_DIR") or os.path.join(BASE, "clinic")
FONT = os.environ.get("FONT_PATH", "../../assets/fonts/cairo.css")
HOME = os.environ.get("HOME_LINK", "../../index.html")

C = {"ink": "#0e1c26", "ink2": "#42596a", "mut": "#8199a8", "line": "#dbe5ec",
     "bg": "#f2f7fa", "card": "#ffffff", "acc": "#0f5f7a", "acc2": "#0b4a60",
     "ok": "#1d7a4d", "warn": "#b45309", "bad": "#a5391b", "info": "#5b4b9a"}

TODAY = "2026-12-07"
TODAY_LABEL = "7 ديسمبر 2026"

DOCTORS = [
    dict(id="D-1", name="د. هالة منصور", spec="باطنة", fee=300, days="السبت والثلاثاء والخميس", room="عيادة 1"),
    dict(id="D-2", name="د. شريف عبد العال", spec="أطفال", fee=250, days="الحد والاثنين والأربع", room="عيادة 2"),
    dict(id="D-3", name="د. نهى كامل", spec="أسنان", fee=400, days="الثلاثاء والخميس والسبت", room="عيادة 3"),
]

PATIENTS = [
    dict(code="P-101", name="سعاد عبد الحميد", age=54, gender="أنثى", phone="0100 344 7712", doc="D-1",
         visits=[dict(date="2026-11-18", dx="ارتفاع ضغط الدم", rx="كونكور 5 مجم — قرص صباحًا", fee=300),
                 dict(date="2026-09-02", dx="متابعة تحاليل السكر", rx="ميتفورمين 500 — قرص بعد الغدا", fee=300)]),
    dict(code="P-102", name="ياسين محمود رشدي", age=7, gender="ذكر", phone="0111 220 9981", doc="D-2",
         visits=[dict(date="2026-11-25", dx="نزلة معوية حادة", rx="أموكسيل شراب 250 — 5 مل كل 8 ساعات", fee=250)]),
    dict(code="P-103", name="هند سمير الجندي", age=31, gender="أنثى", phone="0128 665 4430", doc="D-3",
         visits=[dict(date="2026-11-30", dx="تسوس ضرس علوي يمين", rx="حشو ضرس + مسكن عند اللزوم", fee=400)]),
    dict(code="P-104", name="عبد الرحمن فتحي", age=45, gender="ذكر", phone="0106 771 2299", doc="D-1",
         visits=[dict(date="2026-10-14", dx="التهاب شعبي", rx="زيثروماكس 500 — 3 أيام", fee=300)]),
    dict(code="P-105", name="مريم عمرو شلبي", age=24, gender="أنثى", phone="0109 552 1188", doc="D-3",
         visits=[dict(date="2026-11-11", dx="تنظيف جير", rx="تنظيف + غرغرة مطهرة", fee=400)]),
    dict(code="P-106", name="سيد إبراهيم الغزالي", age=62, gender="ذكر", phone="0122 908 3344", doc="D-1",
         visits=[dict(date="2026-11-20", dx="متابعة ضغط وسكر", rx="استمرار العلاج + تحليل تراكمي بعد شهر", fee=300)]),
    dict(code="P-107", name="ليلى حسن النجار", age=4, gender="أنثى", phone="0114 330 7766", doc="D-2",
         visits=[dict(date="2026-11-28", dx="حرارة وارتفاع بالحلق", rx="باراسيتامول شراب + مضاد حيوي 5 أيام", fee=250)]),
    dict(code="P-108", name="أحمد صابر الديب", age=38, gender="ذكر", phone="0101 887 6655", doc="D-1",
         visits=[]),
    dict(code="P-109", name="نجلاء محمود الشامي", age=29, gender="أنثى", phone="0115 442 9900", doc="D-3",
         visits=[dict(date="2026-11-05", dx="خلع ضرس عقل", rx="مضاد حيوي + كمادات باردة", fee=400)]),
    dict(code="P-110", name="طه عبد الله مرسي", age=51, gender="ذكر", phone="0100 663 1122", doc="D-1",
         visits=[dict(date="2026-10-30", dx="آلام بالركبة", rx="مسكن + فيتامين د", fee=300)]),
]

APPTS = [
    dict(id="A-1", code="P-101", doc="D-1", time="09:30", status="وصل"),
    dict(id="A-2", code="P-104", doc="D-1", time="10:00", status="وصل"),
    dict(id="A-3", code="P-108", doc="D-1", time="10:30", status="في الانتظار"),
    dict(id="A-4", code="P-106", doc="D-1", time="11:00", status="مؤكد"),
    dict(id="A-5", code="P-102", doc="D-2", time="09:45", status="في الانتظار"),
    dict(id="A-6", code="P-107", doc="D-2", time="10:15", status="ما جاش"),
    dict(id="A-7", code="P-103", doc="D-3", time="11:30", status="مؤكد"),
    dict(id="A-8", code="P-105", doc="D-3", time="12:00", status="ملغي"),
]
SLOTS = ["09:00", "09:30", "10:00", "10:30", "11:00", "11:30", "12:00", "12:30", "13:00"]
STATUSES = ["مؤكد", "في الانتظار", "وصل", "ما جاش", "ملغي"]


def money(n):
    return f"{n:,} ج.م"


def doc_name(i):
    for d in DOCTORS:
        if d["id"] == i:
            return d["name"]
    return "—"


def pat_name(c):
    for p in PATIENTS:
        if p["code"] == c:
            return p["name"]
    return c


def st_pill(st):
    k = {"وصل": "ok", "في الانتظار": "warn", "ما جاش": "bad", "ملغي": "bad", "مؤكد": "info"}.get(st, "info")
    return f'<span class="pill {k}">{st}</span>'


CSS = """
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:__BG__;color:__INK__;font-family:Cairo,system-ui,sans-serif;font-size:15px;line-height:1.75}
a{color:inherit;text-decoration:none}
.wrap{max-width:1180px;margin:0 auto;padding:0 16px}
header.top{position:sticky;top:0;z-index:20;background:rgba(242,247,250,.97);backdrop-filter:blur(10px);border-bottom:1px solid __LINE__}
.topin{display:flex;align-items:center;gap:12px;padding-block:12px;flex-wrap:wrap}
.logo{font-weight:900;font-size:18px}
.logo span{color:__ACC__}
.nav{display:flex;gap:14px;font-size:13.5px;color:__INK2__;margin-inline-start:auto;flex-wrap:wrap}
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
.pill.info{background:#eceaf7;color:__INFO__}
.bar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:12px 0}
.chip{border:1px solid __LINE__;background:#fff;border-radius:99px;padding:7px 13px;font-family:inherit;font-size:13px;color:__INK2__;cursor:pointer}
.chip.on{background:__ACC__;color:#fff;border-color:__ACC__}
input,select,textarea{font-family:inherit;font-size:13.5px;background:#fff;border:1px solid __LINE__;border-radius:9px;padding:8px 10px;color:__INK__;outline:none}
input[type=search]{flex:1;min-width:160px}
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
.slist{display:grid;gap:10px;grid-template-columns:repeat(auto-fill,minmax(240px,1fr))}
.scard{display:block;background:#fff;border:1px solid __LINE__;border-radius:14px;padding:12px 14px;color:inherit}
.scard .row{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:6px}
.scard b{font-size:15px}
.scard .meta{display:flex;gap:8px;color:__MUT__;font-size:12px;margin-bottom:8px}
.scard .meta span{background:#eef4f7;border-radius:8px;padding:2px 8px}
.scard .sm{font-size:12.5px;color:__INK2__;display:flex;justify-content:space-between;gap:8px}
.appt{display:flex;gap:10px;align-items:center;justify-content:space-between;flex-wrap:wrap;padding:10px 0;border-bottom:1px solid __LINE__}
.appt .who{font-weight:700}
.appt .t{font-weight:900;color:__ACC__}
.stbtns{display:flex;gap:5px;flex-wrap:wrap}
.stbtns button{border:1px solid __LINE__;background:#fff;border-radius:8px;padding:5px 9px;font-family:inherit;font-size:12px;cursor:pointer;color:__INK2__}
.stbtns button.on{background:__ACC__;color:#fff;border-color:__ACC__;font-weight:800}
.visit{border:1px solid __LINE__;border-radius:12px;padding:12px;margin-bottom:10px;background:#fbfdfe}
.visit .d{font-size:12px;color:__MUT__}
.visit b{display:block;margin:2px 0 4px}
.visit .rx{font-size:13px;color:__INK2__}
.big{font-size:26px;font-weight:900}
"""


def css():
    s = CSS
    for k, v in C.items():
        s = s.replace("__" + k.upper() + "__", v)
    return s


JS = r"""
(function(){
  var PK='cl.patients', DK='cl.doctors', AK='cl.appts', NK='cl.seq';
  var MO=['يناير','فبراير','مارس','أبريل','مايو','يونيو','يوليو','أغسطس','سبتمبر','أكتوبر','نوفمبر','ديسمبر'];
  function pad(n){ return ('0'+n).slice(-2); }
  function d2(s){ var p=s.split('-'); return new Date(+p[0], +p[1]-1, +p[2]); }
  function isoOf(d){ return d.getFullYear()+'-'+pad(d.getMonth()+1)+'-'+pad(d.getDate()); }
  function todayISO(){ var d=new Date(); return isoOf(d); }
  function todayLabel(){ var d=new Date(); return d.getDate()+' '+MO[d.getMonth()]+' '+d.getFullYear(); }
  function shiftDays(iso,n){ var d=d2(iso); d.setDate(d.getDate()+n); return isoOf(d); }
  function offsetFrom(anchor){ return Math.round((d2(todayISO())-d2(anchor))/86400000); }
  window.TODAY=todayISO(); window.TODAY_LABEL=todayLabel();
  document.addEventListener('DOMContentLoaded', function(){
    [].forEach.call(document.querySelectorAll('.js-today'), function(e){ e.textContent=window.TODAY_LABEL; });
  });

  function read(k,d){ try { var v=JSON.parse(localStorage.getItem(k)); return v===null?d:v; } catch(e){ return d; } }
  function write(k,v){ try { localStorage.setItem(k, JSON.stringify(v)); } catch(e){} }
  function seed(){
    if(!localStorage.getItem(PK)){
      var o=offsetFrom('2026-12-07');
      write(PK, (window.SEED_PATIENTS||[]).map(function(p){
        var c={}; for(var k in p) c[k]=p[k];
        c.visits=(p.visits||[]).map(function(v){ return {date:shiftDays(v.date,o), dx:v.dx, rx:v.rx, fee:v.fee}; });
        return c;
      }));
    }
    if(!localStorage.getItem(DK)) write(DK, window.SEED_DOCTORS||[]);
    if(!localStorage.getItem(AK)) write(AK, window.SEED_APPTS||[]);
  }
  function patients(){ seed(); return read(PK,[]); }
  function doctors(){ seed(); return read(DK,[]); }
  function appts(){ seed(); return read(AK,[]); }
  function savePatients(a){ write(PK,a); }
  function one(code){ var a=patients(); for(var i=0;i<a.length;i++) if(a[i].code===code) return a[i]; return null; }
  function doc(id){ var d=doctors(); for(var i=0;i<d.length;i++) if(d[i].id===id) return d[i]; return null; }
  function setStatus(id, st){
    var a=appts();
    for(var i=0;i<a.length;i++) if(a[i].id===id) a[i].status=st;
    write(AK,a);
  }
  function addAppt(o){
    var a=appts(), n=read(NK,0)+1; write(NK,n);
    var id='A-'+(100+n);
    a.push({id:id, code:o.code, doc:o.doc, time:o.time, status:'مؤكد', date:o.date||''});
    write(AK,a); return id;
  }
  function addPatient(o){
    var all=patients(), n=all.length+1;
    var code='P-'+(100+n);
    all.push({code:code, name:o.name, age:+o.age||0, gender:o.gender||'—', phone:o.phone||'—', doc:o.doc||'D-1', visits:[]});
    savePatients(all); return code;
  }
  function visits(code){ var p=one(code); return p? (p.visits||[]) : []; }
  function addVisit(code, v){
    var all=patients();
    for(var i=0;i<all.length;i++) if(all[i].code===code){ all[i].visits=(all[i].visits||[]); all[i].visits.unshift(v); }
    savePatients(all);
  }
  function fee(code){ var d=doc((one(code)||{}).doc); return d?d.fee:0; }
  function money(n){ return (n||0).toLocaleString('en-US') + ' ج.م'; }
  function count(st){ return appts().filter(function(a){ return a.status===st; }).length; }
  function revenue(){ var t=0; visits(''); return t; }
  window.W = { patients:patients, doctors:doctors, appts:appts, one:one, doc:doc, setStatus:setStatus,
    addAppt:addAppt, addPatient:addPatient, visits:visits, addVisit:addVisit, fee:fee, money:money, count:count,
    seed:seed, PK:PK, DK:DK, AK:AK };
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
<script>window.SEED_DOCTORS = {json.dumps(DOCTORS, ensure_ascii=False)};</script>
<script>window.SEED_PATIENTS = {json.dumps(PATIENTS, ensure_ascii=False)};</script>
<script>window.SEED_APPTS = {json.dumps(APPTS, ensure_ascii=False)};</script>
<script>window.SLOTS = {json.dumps(SLOTS, ensure_ascii=False)};</script>
<script src="{root}store.js"></script>
<style>{css()}</style>
</head>
<body>
<header class="top"><div class="wrap topin">
  <a class="logo" href="{root}index.html">عيادة <span>النيل</span></a>
  <nav class="nav">
    <a href="{root}index.html"{cls('home')}>الرئيسية</a>
    <a href="{root}appointments.html"{cls('appt')}>المواعيد</a>
    <a href="{root}patients.html"{cls('pat')}>المرضى</a>
    <a href="{root}doctors.html"{cls('doc')}>الأطباء</a>
    <a href="{root}noshow.html"{cls('no')}>متابعة الغياب</a>
  </nav>
</div></header>
{body}
<footer><div class="wrap">
  <div>عيادة النيل — نظام مواعيد وملفات مرضى. عرض تجريبي من ENG:Datrix، والبيانات محفوظة في المتصفح.</div>
  <div><a href="{HOME}">رجوع للموقع الرئيسي</a></div>
</div></footer>
</body></html>
"""


def today_rows():
    out = ""
    for a in sorted(APPTS, key=lambda x: x["time"]):
        out += (f'<tr><td>{a["time"]}</td>'
                f'<td class="wrap-cell"><a href="patient.html?code={a["code"]}">{pat_name(a["code"])}</a></td>'
                f'<td class="wrap-cell">{doc_name(a["doc"])}</td>'
                f'<td>{st_pill(a["status"])}</td></tr>')
    return out


def build_index():
    waiting = sum(1 for a in APPTS if a["status"] == "في الانتظار")
    arrived = sum(1 for a in APPTS if a["status"] == "وصل")
    noshow = sum(1 for a in APPTS if a["status"] == "ما جاش")
    body = f"""<main class="wrap">
<h1>لوحة العيادة</h1>
<p class="sub">مواعيد النهاردة، مين في الانتظار، ومين ما جاش — وتغيير حالة أي موعد بضغطة.</p>
<div class="kpis">
  <div class="kpi"><div class="t">مواعيد النهاردة</div><div class="v">{len(APPTS)}</div></div>
  <div class="kpi"><div class="t">في الانتظار</div><div class="v">{waiting}</div></div>
  <div class="kpi"><div class="t">تم الكشف</div><div class="v">{arrived}</div></div>
  <div class="kpi"><div class="t">ما جاش</div><div class="v" style="color:{C['bad']}">{noshow}</div></div>
</div>
<div class="box">
  <h2>طابور النهاردة — <span class="js-today"></span></h2>
  <p class="note">اضغط حالة الموعد على طول: وصل، ما جاش، أو ملغي — والأرقام فوق بتتحدث معاك.</p>
  <div id="queue"></div>
  <div class="msg" id="msg"></div>
</div>
<div class="grid2">
  <div class="box">
    <h2>محتاجين مكالمة</h2>
    <p class="note">مواعيد النهاردة اللي ما حضروش — كلّمهم وأعد الحجز من نفس الشاشة.</p>
    <div id="missed"></div>
  </div>
  <div class="box">
    <h2>اختصارات</h2>
    <div class="bar">
      <a class="btn sm" href="book.html">احجز موعد</a>
      <a class="btn sm ghost" href="patients.html">ملفات المرضى</a>
      <a class="btn sm ghost" href="noshow.html">تقرير الغياب</a>
    </div>
  </div>
</div>
</main>
<script>
(function(){{
  var ST=['مؤكد','في الانتظار','وصل','ما جاش','ملغي'];
  function pill(st){{ var k=st==='وصل'?'ok':(st==='في الانتظار'?'warn':(st==='مؤكد'?'info':'bad'));
    return '<span class="pill '+k+'">'+st+'</span>'; }}
  function draw(){{
    var list=W.appts().slice().sort(function(a,b){{ return a.time<b.time?-1:1; }});
    document.getElementById('queue').innerHTML=list.map(function(a){{
      var p=W.one(a.code)||{{name:a.code}};
      return '<div class="appt"><div><span class="t">'+a.time+'</span> '
        +'<a class="who" href="patient.html?code='+a.code+'">'+p.name+'</a>'
        +'<div class="note">'+(W.doc(a.doc)||{{name:''}}).name+' · '+pill(a.status)+'</div></div>'
        +'<div class="stbtns" data-id="'+a.id+'">'
        +ST.map(function(s){{ return '<button data-v="'+s+'"'+(a.status===s?' class="on"':'')+'>'+s+'</button>'; }}).join('')
        +'</div></div>';
    }}).join('')||'<p class="empty">مفيش مواعيد النهاردة.</p>';
    var miss=W.appts().filter(function(a){{ return a.status==='ما جاش'; }});
    document.getElementById('missed').innerHTML=miss.length?miss.map(function(a){{
      var p=W.one(a.code)||{{name:a.code, phone:''}};
      return '<div class="appt"><div><b>'+p.name+'</b><div class="note">'+a.time+' · '+(W.doc(a.doc)||{{name:''}}).name+'</div></div>'
        +'<div class="stbtns"><a class="btn sm ghost" href="book.html?code='+a.code+'">أعد الحجز</a></div></div>';
    }}).join(''):'<p class="empty">كل المواعيد حضرت.</p>';
    var kpis=document.querySelectorAll('.kpi .v');
    if(kpis.length>=4){{
      kpis[1].textContent=W.count('في الانتظار');
      kpis[2].textContent=W.count('وصل');
      kpis[3].textContent=W.count('ما جاش');
    }}
  }}
  document.getElementById('queue').addEventListener('click',function(e){{
    var b=e.target.closest('button'); if(!b) return;
    var wrap=b.closest('.stbtns');
    W.setStatus(wrap.dataset.id, b.dataset.v);
    document.getElementById('msg').textContent='اتحدثت الحالة: '+b.dataset.v;
    draw();
  }});
  draw();
}})();
</script>"""
    return page("عيادة النيل — لوحة العيادة", "مواعيد النهاردة وطابور الانتظار ومتابعة اللي ما جاش.", body, active="home")


def build_appointments():
    docs = "".join(f'<button class="chip{" on" if d["id"]=="all" else ""}" data-doc="{d["id"]}">{d["name"]}</button>'
                   for d in [dict(id="all", name="كل الأطباء")] + DOCTORS)
    body = f"""<main class="wrap">
<h1>المواعيد</h1>
<p class="sub">كل مواعيد النهاردة مرتبة بالساعة، وكل موعد بيتحول لحالة واحدة من خمس.</p>
<div class="bar" id="docs">{docs}</div>
<div class="box"><div id="list"></div></div>
<div class="msg" id="msg"></div>
</main>
<script>
(function(){{
  var ST=['مؤكد','في الانتظار','وصل','ما جاش','ملغي'], docf='all';
  function pill(st){{ var k=st==='وصل'?'ok':(st==='في الانتظار'?'warn':(st==='مؤكد'?'info':'bad'));
    return '<span class="pill '+k+'">'+st+'</span>'; }}
  function draw(){{
    var list=W.appts().filter(function(a){{ return docf==='all'||a.doc===docf; }}).sort(function(a,b){{ return a.time<b.time?-1:1; }});
    document.getElementById('list').innerHTML=list.map(function(a){{
      var p=W.one(a.code)||{{name:a.code, phone:''}};
      return '<div class="appt"><div><span class="t">'+a.time+'</span> '
        +'<a class="who" href="patient.html?code='+a.code+'">'+p.name+'</a>'
        +'<div class="note">'+(W.doc(a.doc)||{{name:''}}).name+' · '+(p.phone||'')+' · '+pill(a.status)+'</div></div>'
        +'<div class="stbtns" data-id="'+a.id+'">'
        +ST.map(function(s){{ return '<button data-v="'+s+'"'+(a.status===s?' class="on"':'')+'>'+s+'</button>'; }}).join('')
        +'</div></div>';
    }}).join('')||'<p class="empty">مفيش مواعيد للدكتور ده النهاردة.</p>';
  }}
  document.getElementById('docs').addEventListener('click',function(e){{
    var b=e.target.closest('.chip'); if(!b) return;
    [].forEach.call(this.children,function(x){{ x.classList.toggle('on',x===b); }});
    docf=b.dataset.doc; draw();
  }});
  document.getElementById('list').addEventListener('click',function(e){{
    var b=e.target.closest('button'); if(!b) return;
    W.setStatus(b.closest('.stbtns').dataset.id, b.dataset.v);
    document.getElementById('msg').textContent='اتحدثت الحالة: '+b.dataset.v;
    draw();
  }});
  draw();
}})();
</script>"""
    return page("المواعيد — عيادة النيل", "مواعيد اليوم وحالاتها.", body, active="appt")


def build_patients():
    body = f"""<main class="wrap">
<h1>المرضى</h1>
<p class="sub">ابحث بالاسم أو الكود أو التليفون، واضغط على المريض تشوف ملفه وزياراته.</p>
<div class="bar">
  <input type="search" id="q" placeholder="اسم المريض أو الكود أو التليفون">
  <span class="note" id="found"></span>
  <a class="btn sm ghost" href="book.html">مريض جديد وموعد</a>
</div>
<div id="list" class="slist"></div>
</main>
<script>
(function(){{
  function draw(){{
    var q=(document.getElementById('q').value||'').trim(), n=0, out='';
    W.patients().forEach(function(p){{
      if(q && p.name.indexOf(q)<0 && p.code.toLowerCase().indexOf(q.toLowerCase())<0 && (p.phone||'').replace(/ /g,'').indexOf(q.replace(/ /g,''))<0) return;
      n++;
      var v=(p.visits||[]).length;
      out+='<a class="scard" href="patient.html?code='+p.code+'">'
        +'<div class="row"><b>'+p.name+'</b><span class="pill info">'+p.code+'</span></div>'
        +'<div class="meta"><span>'+p.age+' سنة</span><span>'+p.gender+'</span></div>'
        +'<div class="sm"><span>'+(W.doc(p.doc)||{{name:''}}).name+'</span><span>'+v+' زيارة</span></div>'
        +'</a>';
    }});
    document.getElementById('list').innerHTML=out||'<p class="empty">مفيش مريض بالاسم ده.</p>';
    document.getElementById('found').textContent=n+' مريض';
  }}
  document.getElementById('q').addEventListener('input',draw);
  draw();
}})();
</script>"""
    return page("المرضى — عيادة النيل", "قائمة المرضى وملفاتهم.", body, active="pat")


def build_patient(p):
    code = p["code"]
    body = f"""<main class="wrap">
<p class="note" style="margin-top:16px"><a href="patients.html">← كل المرضى</a></p>
<h1 id="nm">{html.escape(p["name"])}</h1>
<p class="sub" id="sub">{p["code"]} · {p["age"]} سنة · {p["gender"]} · <span dir="ltr">{p["phone"]}</span></p>
<div class="kpis">
  <div class="kpi"><div class="t">الزيارات</div><div class="v" id="vc">—</div></div>
  <div class="kpi"><div class="t">آخر زيارة</div><div class="v" id="last" style="font-size:16px">—</div></div>
  <div class="kpi"><div class="t">إجمالي المدفوع</div><div class="v" id="paid">—</div></div>
  <div class="kpi"><div class="t">الطبيب</div><div class="v" id="doc" style="font-size:16px">—</div></div>
</div>
<div class="box">
  <h2>زيارة جديدة</h2>
  <div class="field"><label for="dx">التشخيص</label><input id="dx" placeholder="مثال: التهاب حلق"></div>
  <div class="field"><label for="rx">الروشتة</label><textarea id="rx" placeholder="مثال: أموكسيل 500 — كبسولة كل 8 ساعات لمدة 5 أيام"></textarea></div>
  <div class="bar">
    <input id="fee" type="number" inputmode="numeric" placeholder="قيمة الكشف" style="max-width:150px">
    <button class="btn sm" id="add">سجّل الزيارة</button>
    <a class="btn sm ghost" href="book.html?code={code}">احجز موعد</a>
  </div>
  <div class="msg" id="msg"></div>
</div>
<div class="box">
  <h2>تاريخ الزيارات</h2>
  <div id="visits"></div>
</div>
</main>
<script>
(function(){{
  var code=new URLSearchParams(location.search).get('code')||'{code}';
  function draw(){{
    var p=W.one(code);
    if(!p){{ document.querySelector('main').innerHTML='<p class="empty">المريض مش موجود. <a href="patients.html">رجوع للمرضى</a></p>'; return; }}
    document.getElementById('nm').textContent=p.name;
    document.getElementById('sub').innerHTML=p.code+' · '+p.age+' سنة · '+p.gender+' · <span dir="ltr">'+p.phone+'</span>';
    var v=p.visits||[], paid=v.reduce(function(t,x){{ return t+(+x.fee||0); }},0);
    document.getElementById('vc').textContent=v.length;
    document.getElementById('last').textContent=v.length?v[0].date:'—';
    document.getElementById('paid').textContent=W.money(paid);
    document.getElementById('doc').textContent=(W.doc(p.doc)||{{name:'—'}}).name;
    document.getElementById('visits').innerHTML=v.length?v.map(function(x){{
      return '<div class="visit"><div class="d">'+x.date+' · '+W.money(x.fee)+'</div>'
        +'<b>'+x.dx+'</b><div class="rx">'+x.rx+'</div></div>';
    }}).join(''):'<p class="empty">مفيش زيارات مسجلة.</p>';
    document.getElementById('fee').placeholder='قيمة الكشف ('+W.fee(code)+')';
  }}
  document.getElementById('add').addEventListener('click',function(){{
    var dx=document.getElementById('dx').value.trim();
    if(!dx){{ document.getElementById('msg').textContent='اكتب التشخيص الأول'; return; }}
    var fee=parseInt(document.getElementById('fee').value||'0',10)||W.fee(code);
    W.addVisit(code, {{date:window.TODAY, dx:dx, rx:document.getElementById('rx').value.trim()||'—', fee:fee}});
    document.getElementById('msg').textContent='اتسجلت الزيارة — '+W.money(fee);
    document.getElementById('dx').value=''; document.getElementById('rx').value=''; document.getElementById('fee').value='';
    draw();
  }});
  draw();
}})();
</script>"""
    return page("ملف المريض — عيادة النيل", "ملف المريض وزياراته.", body)


def build_book():
    docopts = "".join(f'<option value="{d["id"]}">{d["name"]} — {d["spec"]} ({money(d["fee"])})</option>' for d in DOCTORS)
    slotopts = "".join(f'<option value="{s}">{s}</option>' for s in SLOTS)
    patopts = "".join(f'<option value="{p["code"]}">{p["name"]} — {p["code"]}</option>' for p in PATIENTS)
    body = f"""<main class="wrap">
<h1>حجز موعد</h1>
<p class="sub">مريض موجود أو مريض جديد، اختار الطبيب والساعة والموعد بيتضاف لطابور النهاردة.</p>
<form class="box" id="frm">
  <div class="field"><label for="f-mode">نوع المريض</label>
    <select id="f-mode"><option value="old">مريض موجود</option><option value="new">مريض جديد</option></select></div>
  <div id="oldbox" class="field"><label for="f-pat">المريض</label><select id="f-pat">{patopts}</select></div>
  <div id="newbox" style="display:none">
    <div class="field"><label for="f-name">اسم المريض</label><input id="f-name" placeholder="الاسم بالكامل"></div>
    <div class="grid2">
      <div class="field"><label for="f-age">السن</label><input id="f-age" type="number" inputmode="numeric" placeholder="مثال: 34"></div>
      <div class="field"><label for="f-phone">التليفون</label><input id="f-phone" inputmode="tel" placeholder="01xxxxxxxxx"></div>
    </div>
  </div>
  <div class="grid2">
    <div class="field"><label for="f-doc">الطبيب</label><select id="f-doc">{docopts}</select></div>
    <div class="field"><label for="f-time">الساعة</label><select id="f-time">{slotopts}</select></div>
  </div>
  <div class="bar"><button class="btn" type="submit">احجز الموعد</button><span class="msg" id="msg"></span></div>
</form>
<p class="note">المواعيد بتتسجل في طابور النهاردة (<span class="js-today"></span>).</p>
</main>
<script>
(function(){{
  var params=new URLSearchParams(location.search);
  var pre=params.get('code');
  if(pre){{ document.getElementById('f-pat').value=pre; }}
  document.getElementById('f-mode').addEventListener('change',function(){{
    var isNew=this.value==='new';
    document.getElementById('newbox').style.display=isNew?'block':'none';
    document.getElementById('oldbox').style.display=isNew?'none':'block';
  }});
  document.getElementById('frm').addEventListener('submit',function(e){{
    e.preventDefault();
    var mode=document.getElementById('f-mode').value, code;
    if(mode==='new'){{
      var name=document.getElementById('f-name').value.trim();
      if(!name){{ document.getElementById('msg').textContent='اكتب اسم المريض'; return; }}
      code=W.addPatient({{ name:name, age:document.getElementById('f-age').value,
        phone:document.getElementById('f-phone').value.trim(), doc:document.getElementById('f-doc').value }});
    }} else code=document.getElementById('f-pat').value;
    var id=W.addAppt({{ code:code, doc:document.getElementById('f-doc').value, time:document.getElementById('f-time').value }});
    document.getElementById('msg').textContent='اتحجز الموعد '+id+' — '+(W.one(code)||{{}}).name;
    setTimeout(function(){{ location.href='appointments.html'; }}, 800);
  }});
}})();
</script>"""
    return page("حجز موعد — عيادة النيل", "حجز موعد لمريض موجود أو جديد.", body, active="appt")


def build_doctors():
    cards = ""
    for d in DOCTORS:
        n = sum(1 for a in APPTS if a["doc"] == d["id"])
        cards += (f'<div class="box"><div class="row" style="display:flex;justify-content:space-between;gap:8px">'
                  f'<b>{d["name"]}</b><span class="pill info">{d["spec"]}</span></div>'
                  f'<div class="note">{d["room"]} · أيام العمل: {d["days"]}</div>'
                  f'<div class="note">قيمة الكشف {money(d["fee"])} · مواعيد النهاردة <b>{n}</b></div></div>')
    body = f"""<main class="wrap">
<h1>الأطباء</h1>
<p class="sub">كل طبيب ومواعيده وقيمة كشفه، وعدد مرضاه النهاردة.</p>
{cards}
</main>"""
    return page("الأطباء — عيادة النيل", "أطباء العيادة ومواعيدهم.", body, active="doc")


def build_noshow():
    rows = ""
    for d in DOCTORS:
        tot = sum(1 for a in APPTS if a["doc"] == d["id"])
        miss = sum(1 for a in APPTS if a["doc"] == d["id"] and a["status"] == "ما جاش")
        p = round(miss * 100 / tot) if tot else 0
        rows += (f'<tr><td class="wrap-cell">{d["name"]}</td><td>{tot}</td><td>{miss}</td>'
                 f'<td><b>{p}%</b></td></tr>')
    missed = [a for a in APPTS if a["status"] == "ما جاش"]
    mrows = "".join(f'<tr><td>{a["time"]}</td><td class="wrap-cell"><a href="patient.html?code={a["code"]}">{pat_name(a["code"])}</a></td>'
                    f'<td class="wrap-cell">{doc_name(a["doc"])}</td>'
                    f'<td><a class="btn sm ghost" href="book.html?code={a["code"]}">أعد الحجز</a></td></tr>'
                    for a in missed) or '<tr><td colspan="4" class="empty">مفيش حد ما جاش.</td></tr>'
    body = f"""<main class="wrap">
<h1>متابعة الغياب</h1>
<p class="sub">مين ما جاش، ونسبة الغياب لكل طبيب — وأعد حجز الموعد من نفس الصفحة.</p>
<div class="kpis">
  <div class="kpi"><div class="t">مواعيد النهاردة</div><div class="v">{len(APPTS)}</div></div>
  <div class="kpi"><div class="t">ما جاش</div><div class="v" style="color:{C['bad']}">{len(missed)}</div></div>
  <div class="kpi"><div class="t">نسبة الغياب</div><div class="v">{round(len(missed)*100/len(APPTS))}%</div></div>
</div>
<div class="box">
  <h2>الغياب لكل طبيب</h2>
  <table><thead><tr><th>الطبيب</th><th>مواعيد</th><th>غياب</th><th>النسبة</th></tr></thead>
  <tbody>{rows}</tbody></table>
</div>
<div class="box">
  <h2>محتاجين مكالمة النهاردة</h2>
  <table><thead><tr><th>الساعة</th><th>المريض</th><th>الطبيب</th><th></th></tr></thead>
  <tbody>{mrows}</tbody></table>
</div>
</main>"""
    return page("متابعة الغياب — عيادة النيل", "تقرير الغياب لكل طبيب وإعادة الحجز.", body, active="no")


def main():
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "store.js"), "w", encoding="utf-8").write(JS)
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(build_index())
    open(os.path.join(OUT, "appointments.html"), "w", encoding="utf-8").write(build_appointments())
    open(os.path.join(OUT, "patients.html"), "w", encoding="utf-8").write(build_patients())
    open(os.path.join(OUT, "patient.html"), "w", encoding="utf-8").write(build_patient(PATIENTS[0]))
    open(os.path.join(OUT, "book.html"), "w", encoding="utf-8").write(build_book())
    open(os.path.join(OUT, "doctors.html"), "w", encoding="utf-8").write(build_doctors())
    open(os.path.join(OUT, "noshow.html"), "w", encoding="utf-8").write(build_noshow())
    print("built 7 pages")


if __name__ == "__main__":
    main()
