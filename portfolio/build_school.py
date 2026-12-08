#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds the school management demo: school/*.html"""
import os, html, json

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("OUT_DIR") or os.path.join(BASE, "school")
FONT = os.environ.get("FONT_PATH", "../../assets/fonts/cairo.css")
HOME = os.environ.get("HOME_LINK", "../../index.html")

C = {"ink": "#10201b", "ink2": "#465a53", "mut": "#849791", "line": "#dde6e2",
     "bg": "#f3f7f5", "card": "#ffffff", "acc": "#0f6b52", "acc2": "#0b5240",
     "ok": "#1d7a4d", "warn": "#b45309", "bad": "#a5391b", "info": "#1b5e8c"}

DAYS = ["2026-11-25", "2026-11-26", "2026-11-29", "2026-11-30",
        "2026-12-01", "2026-12-02", "2026-12-03", "2026-12-06"]
TODAY = "2026-12-07"
TODAY_LABEL = "7 ديسمبر 2026"

SUBJECTS = ["رياضيات", "لغة عربية", "علوم", "إنجليزي", "دراسات"]

STUDENTS = [
    dict(code="S-101", name="يوسف محمد الشاذلي", cls="1/أ", parent="محمد الشاذلي",
         phone="0100 234 8871", fee=6500, paid=4500, abs=1, late=2,
         marks=[18, 16, 17, 15, 19]),
    dict(code="S-102", name="ملك أحمد عبد الرحمن", cls="1/أ", parent="أحمد عبد الرحمن",
         phone="0111 908 4432", fee=6500, paid=6500, abs=0, late=0,
         marks=[19, 18, 20, 17, 18]),
    dict(code="S-103", name="عمر خالد الديب", cls="1/أ", parent="خالد الديب",
         phone="0128 771 6054", fee=6500, paid=3000, abs=4, late=1,
         marks=[12, 14, 11, 13, 15]),
    dict(code="S-104", name="حبيبة سامي قنديل", cls="1/أ", parent="سامي قنديل",
         phone="0106 552 1198", fee=6500, paid=6500, abs=1, late=0,
         marks=[17, 19, 16, 18, 17]),
    dict(code="S-201", name="مصطفى إبراهيم عوض", cls="1/ب", parent="إبراهيم عوض",
         phone="0109 344 7721", fee=6500, paid=2000, abs=5, late=3,
         marks=[10, 12, 9, 11, 13]),
    dict(code="S-202", name="نور الدين طارق حجازي", cls="1/ب", parent="طارق حجازي",
         phone="0122 660 3390", fee=6500, paid=5000, abs=2, late=1,
         marks=[16, 15, 18, 14, 16]),
    dict(code="S-203", name="سلمى وليد الشرقاوي", cls="1/ب", parent="وليد الشرقاوي",
         phone="0101 887 2244", fee=6500, paid=6500, abs=0, late=0,
         marks=[20, 18, 19, 19, 18]),
    dict(code="S-301", name="أحمد جمال الشامي", cls="2/أ", parent="جمال الشامي",
         phone="0114 220 9987", fee=7200, paid=3600, abs=3, late=2,
         marks=[15, 13, 14, 12, 16]),
    dict(code="S-302", name="فاطمة عادل منصور", cls="2/أ", parent="عادل منصور",
         phone="0100 776 5512", fee=7200, paid=7200, abs=1, late=0,
         marks=[18, 20, 17, 18, 19]),
    dict(code="S-303", name="كريم حسام البنا", cls="2/أ", parent="حسام البنا",
         phone="0115 908 3311", fee=7200, paid=2400, abs=6, late=4,
         marks=[11, 10, 12, 9, 12]),
]
CLASSES = ["الكل", "1/أ", "1/ب", "2/أ"]

# attendance pattern per student: the abs/late counts are spread over the 8 days
def attendance(s):
    rec = {}
    days = list(DAYS)
    n_abs, n_late = s["abs"], s["late"]
    for i in range(n_abs):
        rec[days[i % len(days)]] = "غائب"
    for i in range(n_late):
        d = days[(n_abs + i) % len(days)]
        if d not in rec:
            rec[d] = "متأخر"
    return [dict(date=d, status=rec.get(d, "حاضر")) for d in DAYS]


def money(n):
    return f"{n:,} ج.م"


def pct(part, whole):
    return round(part * 100 / whole) if whole else 0


def st_pill(st):
    k = {"حاضر": "ok", "متأخر": "warn", "غائب": "bad"}.get(st, "ok")
    return f'<span class="pill {k}">{st}</span>'


CSS = """
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:__BG__;color:__INK__;font-family:Cairo,system-ui,sans-serif;font-size:15px;line-height:1.75}
a{color:inherit;text-decoration:none}
.wrap{max-width:1180px;margin:0 auto;padding:0 16px}
header.top{position:sticky;top:0;z-index:20;background:rgba(243,247,245,.97);backdrop-filter:blur(10px);border-bottom:1px solid __LINE__}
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
td.wrap-cell{white-space:normal}
.pill{display:inline-block;border-radius:99px;padding:2px 9px;font-size:11.5px;font-weight:700}
.pill.ok{background:#e6f4ec;color:__OK__}
.pill.warn{background:#fdf1e3;color:__WARN__}
.pill.bad{background:#fbeae6;color:__BAD__}
.pill.info{background:#e8f0f7;color:__INFO__}
.bar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:12px 0}
.chip{border:1px solid __LINE__;background:#fff;border-radius:99px;padding:7px 13px;font-family:inherit;font-size:13px;color:__INK2__;cursor:pointer}
.chip.on{background:__ACC__;color:#fff;border-color:__ACC__}
input,select,textarea{font-family:inherit;font-size:13.5px;background:#fff;border:1px solid __LINE__;border-radius:9px;padding:8px 10px;color:__INK__;outline:none}
input[type=search]{flex:1;min-width:160px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;background:__ACC__;color:#fff;border:0;border-radius:10px;padding:11px 18px;font-family:inherit;font-weight:800;font-size:14px;cursor:pointer}
.btn.ghost{background:#fff;color:__INK__;border:1px solid __LINE__}
.btn.sm{padding:7px 12px;font-size:13px}
.btn:disabled{opacity:.55}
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
.scard .meta span{background:#f0f5f3;border-radius:8px;padding:2px 8px}
.scard .sm{font-size:12.5px;color:__INK2__;display:flex;justify-content:space-between;gap:8px}
.track{height:8px;background:#eef3f1;border-radius:99px;overflow:hidden;margin-top:6px}
.track i{display:block;height:8px;border-radius:99px;background:__ACC__}
.att{display:flex;gap:6px;flex-wrap:wrap}
.att button{border:1px solid __LINE__;background:#fff;border-radius:8px;padding:6px 10px;font-family:inherit;font-size:12.5px;cursor:pointer;color:__INK2__}
.att button.on[data-v=حاضر]{background:#e6f4ec;border-color:#9fd3b9;color:__OK__;font-weight:800}
.att button.on[data-v=متأخر]{background:#fdf1e3;border-color:#e7c294;color:__WARN__;font-weight:800}
.att button.on[data-v=غائب]{background:#fbeae6;border-color:#e3b0a4;color:__BAD__;font-weight:800}
.parent{max-width:640px;margin:0 auto}
.parent .head{background:__ACC__;color:#fff;border-radius:0 0 18px 18px;padding:20px 18px 22px}
.parent .head h1{color:#fff;margin:6px 0 4px}
.parent .head .n{opacity:.85;font-size:13px}
.big{font-size:30px;font-weight:900;line-height:1.2}
"""


def css():
    s = CSS
    for k, v in C.items():
        s = s.replace("__" + k.upper() + "__", v)
    return s


JS = r"""
(function(){
  var SK='sc.students', AK='sc.att', GK='sc.grades', FK='sc.fees';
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
  function shiftAtt(seed){
    var o=offsetFrom('2026-12-06'), out={};
    Object.keys(seed).forEach(function(k){ out[k]=seed[k].map(function(r){ return {date:shiftDays(r.date,o), status:r.status}; }); });
    return out;
  }
  function seed(){
    if(!localStorage.getItem(SK)) write(SK, window.SEED_STUDENTS||[]);
    if(!localStorage.getItem(AK)) write(AK, shiftAtt(window.SEED_ATT||{}));
    if(!localStorage.getItem(GK)) write(GK, window.SEED_GRADES||{});
    if(!localStorage.getItem(FK)) write(FK, window.SEED_FEES||{});
  }
  function students(){ seed(); return read(SK,[]); }
  function saveStudents(a){ write(SK,a); }
  function att(){ seed(); return read(AK,{}); }
  function grades(){ seed(); return read(GK,{}); }
  function fees(){ seed(); return read(FK,{}); }
  function one(code){ var a=students(); for(var i=0;i<a.length;i++) if(a[i].code===code) return a[i]; return null; }
  function attOf(code){ var a=att(); return a[code] || []; }
  function setAtt(code, date, status){
    var a=att(); if(!a[code]) a[code]=[];
    var found=false;
    for(var i=0;i<a[code].length;i++){ if(a[code][i].date===date){ a[code][i].status=status; found=true; } }
    if(!found) a[code].push({date:date, status:status});
    a[code].sort(function(x,y){ return x.date<y.date?-1:1; });
    write(AK,a);
  }
  function marksOf(code){ var g=grades(); return g[code] || (one(code)||{}).marks || []; }
  function setMarks(code, arr){ var g=grades(); g[code]=arr; write(GK,g); }
  function feeOf(code){ var f=fees(); if(f[code]) return f[code]; var s=one(code); return {total:s?s.fee:0, paid:s?s.paid:0}; }
  function pay(code, amount){
    var f=fees(); var cur=feeOf(code);
    cur.paid=Math.min(cur.total, cur.paid+Math.abs(amount));
    f[code]=cur; write(FK,f); return cur;
  }
  function absCount(code){ return attOf(code).filter(function(r){ return r.status==='غائب'; }).length; }
  function rate(code){ var a=attOf(code); if(!a.length) return 100;
    var p=a.filter(function(r){ return r.status!=='غائب'; }).length; return Math.round(p*100/a.length); }
  function money(n){ return (n||0).toLocaleString('en-US') + ' ج.م'; }
  function avg(marks){ if(!marks.length) return 0; var t=0; marks.forEach(function(m){ t+=m; }); return Math.round(t*10/marks.length)/10; }
  window.W = { students:students, saveStudents:saveStudents, one:one, att:attOf, setAtt:setAtt,
    marks:marksOf, setMarks:setMarks, fee:feeOf, pay:pay, absCount:absCount, rate:rate,
    money:money, avg:avg, seed:seed, SK:SK, AK:AK, GK:GK, FK:FK };
  document.addEventListener('DOMContentLoaded', function(){ seed(); });
})();
"""


def page(title, desc, body, root="", active="", extra_scripts=""):
    def cls(k):
        return ' class="on"' if k == active else ''
    att_seed = {s["code"]: attendance(s) for s in STUDENTS}
    grades_seed = {s["code"]: s["marks"] for s in STUDENTS}
    fees_seed = {s["code"]: {"total": s["fee"], "paid": s["paid"]} for s in STUDENTS}
    return f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="{C['bg']}">
<link rel="stylesheet" href="{FONT}">
<script>window.SEED_STUDENTS = {json.dumps(STUDENTS, ensure_ascii=False)};</script>
<script>window.SEED_ATT = {json.dumps(att_seed, ensure_ascii=False)};</script>
<script>window.SEED_GRADES = {json.dumps(grades_seed, ensure_ascii=False)};</script>
<script>window.SEED_FEES = {json.dumps(fees_seed, ensure_ascii=False)};</script>
<script>window.SUBJECTS = {json.dumps(SUBJECTS, ensure_ascii=False)};</script>
<script src="{root}store.js"></script>
<style>{css()}</style>
</head>
<body>
<header class="top"><div class="wrap topin">
  <a class="logo" href="{root}index.html">مدرسة <span>النيل</span></a>
  <nav class="nav">
    <a href="{root}index.html"{cls('home')}>الرئيسية</a>
    <a href="{root}students.html"{cls('students')}>الطلاب</a>
    <a href="{root}attendance.html"{cls('att')}>الحضور</a>
    <a href="{root}grades.html"{cls('grades')}>الدرجات</a>
    <a href="{root}fees.html"{cls('fees')}>المصروفات</a>
  </nav>
</div></header>
{body}
<footer><div class="wrap">
  <div>مدرسة النيل — نظام إدارة. عرض تجريبي من ENG:Datrix، والبيانات محفوظة في المتصفح.</div>
  <div><a href="{HOME}">رجوع للموقع الرئيسي</a></div>
</div></footer>
{extra_scripts}
</body></html>
"""


def low_students():
    out = ""
    for s in STUDENTS:
        a = s["abs"]
        if a >= 3:
            out += (f'<tr><td class="wrap-cell"><a href="student.html?code={s["code"]}">{s["name"]}</a></td>'
                    f'<td>{s["cls"]}</td><td><b>{a}</b></td><td>{s["late"]}</td>'
                    f'<td><span class="pill bad">تنبيه ولي الأمر</span></td></tr>')
    return out or '<tr><td colspan="5" class="empty">مفيش طالب متجاوز حد الغياب.</td></tr>'


def dues_students():
    out = ""
    for s in STUDENTS:
        rem = s["fee"] - s["paid"]
        if rem > 0:
            p = pct(s["paid"], s["fee"])
            out += (f'<tr><td class="wrap-cell"><a href="student.html?code={s["code"]}">{s["name"]}</a></td>'
                    f'<td>{money(s["fee"])}</td><td>{money(s["paid"])}</td>'
                    f'<td><b>{money(rem)}</b></td>'
                    f'<td><div class="track" style="width:90px"><i style="width:{p}%"></i></div></td></tr>')
    return out or '<tr><td colspan="5" class="empty">كل المصروفات مسددة.</td></tr>'


def build_index():
    present = sum(1 for s in STUDENTS if s["abs"] < 3)
    total_dues = sum(s["fee"] - s["paid"] for s in STUDENTS)
    avg_att = round(sum(pct(8 - s["abs"], 8) for s in STUDENTS) / len(STUDENTS))
    body = f"""<main class="wrap">
<h1>لوحة المدرسة</h1>
<p class="sub">حضور النهاردة، غياب متكرر محتاج متابعة، ومصروفات لسه عليها باقي — في شاشة واحدة.</p>
<div class="kpis">
  <div class="kpi"><div class="t">الطلاب</div><div class="v">{len(STUDENTS)}</div></div>
  <div class="kpi"><div class="t">نسبة الحضور</div><div class="v">{avg_att}%</div></div>
  <div class="kpi"><div class="t">حضروا النهاردة</div><div class="v">{present}</div></div>
  <div class="kpi"><div class="t">متأخرات مصروفات</div><div class="v" style="color:{C['warn']}">{money(total_dues)}</div></div>
</div>
<div class="grid2">
  <div class="box">
    <h2>غياب متكرر — كلم ولي الأمر</h2>
    <table><thead><tr><th>الطالب</th><th>الفصل</th><th>غياب</th><th>تأخير</th><th>الحالة</th></tr></thead>
    <tbody>{low_students()}</tbody></table>
  </div>
  <div class="box">
    <h2>مصروفات عليها باقي</h2>
    <table><thead><tr><th>الطالب</th><th>المطلوب</th><th>المدفوع</th><th>الباقي</th><th></th></tr></thead>
    <tbody>{dues_students()}</tbody></table>
  </div>
</div>
<div class="box">
  <h2>حضور النهاردة — <span class="js-today"></span></h2>
  <p class="note">سجّل الحضور لكل فصل بضغطة، أو افتح كشف ولي الأمر وابعته على واتساب.</p>
  <div class="bar">
    <a class="btn sm" href="attendance.html">سجّل حضور</a>
    <a class="btn sm ghost" href="students.html">كل الطلاب</a>
    <a class="btn sm ghost" href="fees.html">تحصيل مصروفات</a>
  </div>
</div>
</main>"""
    return page("مدرسة النيل — لوحة المدرسة", "لوحة إدارة المدرسة: حضور، غياب متكرر ومصروفات.", body, active="home")


def build_students():
    chips = "".join(f'<button class="chip{" on" if c=="الكل" else ""}" data-cls="{c}">{c}</button>' for c in CLASSES)
    body = f"""<main class="wrap">
<h1>الطلاب</h1>
<p class="sub">ابحث بالاسم أو الكود، أو اختار الفصل — واضغط على الطالب تشوف ملفه الكامل.</p>
<div class="bar" id="cls">{chips}</div>
<div class="bar">
  <input type="search" id="q" placeholder="اكتب اسم الطالب أو الكود">
  <span class="note" id="found"></span>
  <a class="btn sm ghost" href="add.html">ضيف طالب</a>
</div>
<div id="list" class="slist"></div>
</main>
<script>
(function(){{
  var cls='الكل', q='';
  function draw(){{
    var out='', n=0;
    W.students().forEach(function(s){{
      if(cls!=='الكل' && s.cls!==cls) return;
      if(q && s.name.indexOf(q)<0 && s.code.toLowerCase().indexOf(q.toLowerCase())<0) return;
      n++;
      var rem=W.fee(s.code).total-W.fee(s.code).paid;
      out+='<a class="scard" href="student.html?code='+s.code+'">'
        +'<div class="row"><b>'+s.name+'</b><span class="pill info">'+s.cls+'</span></div>'
        +'<div class="meta"><span>'+s.code+'</span><span>غياب '+W.absCount(s.code)+'</span></div>'
        +'<div class="sm"><span>حضور '+W.rate(s.code)+'%</span><span>'+(rem>0?'باقي '+W.money(rem):'مصروفات مسددة')+'</span></div>'
        +'</a>';
    }});
    document.getElementById('list').innerHTML=out||'<p class="empty">مفيش طالب بالاسم ده.</p>';
    document.getElementById('found').textContent=n+' طالب';
  }}
  document.getElementById('cls').addEventListener('click',function(e){{
    var b=e.target.closest('.chip'); if(!b) return;
    [].forEach.call(this.children,function(x){{ x.classList.toggle('on',x===b); }});
    cls=b.dataset.cls; draw();
  }});
  document.getElementById('q').addEventListener('input',function(){{ q=this.value.trim(); draw(); }});
  draw();
}})();
</script>"""
    return page("الطلاب — مدرسة النيل", "قائمة الطلاب مع الحضور والمصروفات.", body, active="students")


def build_student(s):
    code = s["code"]
    body = f"""<main class="wrap">
<p class="note" style="margin-top:16px"><a href="students.html">← كل الطلاب</a></p>
<h1 id="nm">{html.escape(s["name"])}</h1>
<p class="sub" id="sub">{s["code"]} · فصل {s["cls"]} · ولي الأمر: {html.escape(s["parent"])} · {s["phone"]}</p>
<div class="kpis">
  <div class="kpi"><div class="t">نسبة الحضور</div><div class="v" id="rate">—</div></div>
  <div class="kpi"><div class="t">مرات الغياب</div><div class="v" id="abs">—</div></div>
  <div class="kpi"><div class="t">المتوسط العام</div><div class="v" id="avg">—</div></div>
  <div class="kpi"><div class="t">باقي المصروفات</div><div class="v" id="rem">—</div></div>
</div>
<div class="box">
  <h2>حضور النهاردة — <span class="js-today"></span></h2>
  <div class="att" id="att">
    <button data-v="حاضر">حاضر</button>
    <button data-v="متأخر">متأخر</button>
    <button data-v="غائب">غائب</button>
  </div>
  <div class="msg" id="msg"></div>
</div>
<div class="grid2">
  <div class="box">
    <h2>سجل الحضور</h2>
    <table><thead><tr><th>التاريخ</th><th>الحالة</th></tr></thead><tbody id="hist"></tbody></table>
  </div>
  <div class="box">
    <h2>الدرجات</h2>
    <table><thead><tr><th>المادة</th><th>الدرجة</th><th>من</th></tr></thead><tbody id="marks"></tbody></table>
  </div>
</div>
<div class="box">
  <h2>المصروفات</h2>
  <p class="note" id="feeline"></p>
  <div class="bar">
    <input id="amt" type="number" inputmode="numeric" placeholder="المبلغ" style="max-width:140px">
    <button class="btn sm" id="pay">سجّل دفع</button>
    <a class="btn sm ghost" href="fees.html">كل المصروفات</a>
  </div>
  <div class="msg" id="paymsg"></div>
</div>
<div class="box">
  <h2>كشف ولي الأمر</h2>
  <p class="note">صفحة جاهزة تبعت لولي الأمر على واتساب: حضوره، درجاته، والباقي عليه — من غير ما يدخل أي نظام.</p>
  <a class="btn sm" href="parent.html?code={code}">افتح كشف ولي الأمر</a>
</div>
</main>
<script>
(function(){{
  var code=new URLSearchParams(location.search).get('code')||'{code}';
  function draw(){{
    var s=W.one(code); if(!s){{ document.querySelector('main').innerHTML='<p class="empty">الطالب مش موجود. <a href="students.html">رجوع للطلاب</a></p>'; return; }}
    var a=W.att(code), f=W.fee(code), m=W.marks(code);
    document.getElementById('nm').textContent=s.name;
    document.getElementById('sub').innerHTML=s.code+' · فصل '+s.cls+' · ولي الأمر: '+s.parent+' · <span dir="ltr">'+s.phone+'</span>';
    document.getElementById('rate').textContent=W.rate(code)+'%';
    document.getElementById('abs').textContent=W.absCount(code);
    document.getElementById('avg').innerHTML='<span dir="ltr">'+W.avg(m)+' / 20</span>';
    document.getElementById('rem').textContent=f.total-f.paid>0?W.money(f.total-f.paid):'مسدد';
    document.getElementById('hist').innerHTML=a.slice().reverse().map(function(r){{
      return '<tr><td>'+r.date+'</td><td>'+pill(r.status)+'</td></tr>';
    }}).join('')||'<tr><td colspan="2" class="empty">مفيش سجل.</td></tr>';
    document.getElementById('marks').innerHTML=m.map(function(v,i){{
      return '<tr><td>'+window.SUBJECTS[i]+'</td><td><b>'+v+'</b></td><td>20</td></tr>';
    }}).join('');
    document.getElementById('feeline').textContent='المطلوب '+W.money(f.total)+' · المدفوع '+W.money(f.paid)+' · الباقي '+W.money(f.total-f.paid);
    var today=(a.filter(function(r){{return r.date===window.TODAY;}})[0]||{{}}).status||'';
    [].forEach.call(document.getElementById('att').children,function(b){{ b.classList.toggle('on', b.dataset.v===today); }});
  }}
  function pill(st){{ var k=st==='غائب'?'bad':(st==='متأخر'?'warn':'ok');
    return '<span class="pill '+k+'">'+st+'</span>'; }}
  document.getElementById('att').addEventListener('click',function(e){{
    var b=e.target.closest('button'); if(!b) return;
    W.setAtt(code,window.TODAY,b.dataset.v);
    document.getElementById('msg').textContent='اتسجل: '+b.dataset.v;
    draw();
  }});
  document.getElementById('pay').addEventListener('click',function(){{
    var v=parseInt(document.getElementById('amt').value||'0',10);
    if(!v||v<=0){{ document.getElementById('paymsg').textContent='اكتب مبلغ صحيح'; return; }}
    var f=W.pay(code,v);
    document.getElementById('paymsg').textContent='اتسجل دفع '+W.money(v)+' — الباقي '+W.money(f.total-f.paid);
    document.getElementById('amt').value='';
    draw();
  }});
  draw();
}})();
</script>"""
    return page(f'ملف الطالب — مدرسة النيل', 'ملف الطالب: حضور، درجات ومصروفات.', body)


def build_attendance():
    chips = "".join(f'<button class="chip{" on" if c=="الكل" else ""}" data-cls="{c}">{c}</button>' for c in CLASSES)
    body = f"""<main class="wrap">
<h1>تسجيل الحضور</h1>
<p class="sub">اختار الفصل، اضغط حالة كل طالب، واحفظ — الحضور بيتحدّث في ملفه على طول.</p>
<div class="bar" id="cls">{chips}</div>
<div class="bar"><span class="note js-today"></span></div>
<div class="box">
  <div id="list"></div>
  <div class="bar"><button class="btn" id="save">حفظ الحضور</button><span class="msg" id="msg"></span></div>
</div>
</main>
<script>
(function(){{
  var cls='1/أ', picked={{}};
  function pill(st){{ var k=st==='غائب'?'bad':(st==='متأخر'?'warn':'ok');
    return '<span class="pill '+k+'">'+st+'</span>'; }}
  function draw(){{
    var out='';
    W.students().forEach(function(s){{
      if(cls!=='الكل' && s.cls!==cls) return;
      var cur=(W.att(s.code).filter(function(r){{return r.date===window.TODAY;}})[0]||{{}}).status||'حاضر';
      picked[s.code]=picked[s.code]||cur;
      out+='<div class="box" style="margin:8px 0;padding:12px"><div class="row" style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap">'
        +'<div><b>'+s.name+'</b> <span class="note">'+s.code+'</span></div>'
        +'<div class="att" data-code="'+s.code+'">'
        +['حاضر','متأخر','غائب'].map(function(v){{
            return '<button data-v="'+v+'"'+(picked[s.code]===v?' class="on"':'')+'>'+v+'</button>';
          }}).join('')
        +'</div></div></div>';
    }});
    document.getElementById('list').innerHTML=out||'<p class="empty">مفيش طلاب في الفصل ده.</p>';
  }}
  document.getElementById('cls').addEventListener('click',function(e){{
    var b=e.target.closest('.chip'); if(!b) return;
    [].forEach.call(this.children,function(x){{ x.classList.toggle('on',x===b); }});
    cls=b.dataset.cls; picked={{}}; draw();
  }});
  document.getElementById('list').addEventListener('click',function(e){{
    var b=e.target.closest('button'); if(!b) return;
    var wrap=b.closest('.att'); var code=wrap.dataset.code;
    picked[code]=b.dataset.v;
    [].forEach.call(wrap.children,function(x){{ x.classList.toggle('on',x===b); }});
  }});
  document.getElementById('save').addEventListener('click',function(){{
    var n=0;
    Object.keys(picked).forEach(function(code){{ W.setAtt(code,window.TODAY,picked[code]); n++; }});
    document.getElementById('msg').textContent='اتسجل حضور '+n+' طالب';
  }});
  draw();
}})();
</script>"""
    return page("تسجيل الحضور — مدرسة النيل", "تسجيل حضور الفصل في دقيقة.", body, active="att")


def build_grades():
    chips = "".join(f'<button class="chip{" on" if c=="1/أ" else ""}" data-cls="{c}">{c}</button>'
                    for c in CLASSES if c != "الكل")
    body = f"""<main class="wrap">
<h1>الدرجات</h1>
<p class="sub">اختار الفصل، عدّل درجة أي مادة، واحفظ — متوسط الطالب بيتحسب لوحده.</p>
<div class="bar" id="cls">{chips}</div>
<div id="rows"></div>
<div class="bar"><button class="btn" id="save">حفظ الدرجات</button><span class="msg" id="msg"></span></div>
</main>
<script>
(function(){{
  var cls='1/أ';
  function draw(){{
    var out='';
    W.students().forEach(function(s){{
      if(s.cls!==cls) return;
      var m=W.marks(s.code);
      out+='<div class="box" style="margin:10px 0;padding:14px">'
        +'<div class="row" style="display:flex;justify-content:space-between;gap:8px;align-items:center">'
        +'<a href="student.html?code='+s.code+'"><b>'+s.name+'</b></a>'
        +'<span class="pill info" id="avg-'+s.code+'">'+W.avg(m)+' / 20</span></div>'
        +'<div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:10px">'
        +window.SUBJECTS.map(function(sub,i){{
            return '<label style="font-size:12px;color:#849791">'+sub
              +'<input data-code="'+s.code+'" data-i="'+i+'" type="number" inputmode="numeric" value="'+m[i]+'" style="width:100%;margin-top:2px"></label>';
          }}).join('')
        +'</div></div>';
    }});
    document.getElementById('rows').innerHTML=out||'<p class="empty">مفيش طلاب.</p>';
  }}
  document.getElementById('cls').addEventListener('click',function(e){{
    var b=e.target.closest('.chip'); if(!b) return;
    [].forEach.call(this.children,function(x){{ x.classList.toggle('on',x===b); }});
    cls=b.dataset.cls; draw();
  }});
  document.getElementById('save').addEventListener('click',function(){{
    var buf={{}};
    document.querySelectorAll('#rows input').forEach(function(inp){{
      var c=inp.dataset.code; buf[c]=buf[c]||W.marks(c).slice();
      buf[c][+inp.dataset.i]=Math.max(0,Math.min(20,parseInt(inp.value||'0',10)||0));
    }});
    Object.keys(buf).forEach(function(c){{ W.setMarks(c,buf[c]); }});
    document.getElementById('msg').textContent='اتحفظت درجات '+Object.keys(buf).length+' طالب';
    draw();
  }});
  draw();
}})();
</script>"""
    return page("الدرجات — مدرسة النيل", "إدخال درجات الطلاب لكل مادة.", body, active="grades")


def build_fees():
    body = f"""<main class="wrap">
<h1>المصروفات</h1>
<p class="sub">كل طالب وباقي عليه كام، وتحصيل القسط في ثانية.</p>
<div class="box">
  <table><thead><tr><th>الطالب</th><th>الفصل</th><th>المطلوب</th><th>المدفوع</th><th>الباقي</th></tr></thead>
  <tbody id="rows"></tbody></table>
</div>
<div class="msg" id="msg"></div>
</main>
<script>
(function(){{
  function draw(){{
    var out='';
    W.students().forEach(function(s){{
      var f=W.fee(s.code), rem=f.total-f.paid;
      out+='<tr><td class="wrap-cell"><a href="student.html?code='+s.code+'">'+s.name+'</a></td>'
        +'<td>'+s.cls+'</td><td>'+W.money(f.total)+'</td><td>'+W.money(f.paid)+'</td>'
        +'<td><b style="color:'+(rem>0?'{C["warn"]}':'{C["ok"]}')+'">'+(rem>0?W.money(rem):'مسدد')+'</b></td></tr>';
    }});
    document.getElementById('rows').innerHTML=out;
  }}
  draw();
}})();
</script>"""
    return page("المصروفات — مدرسة النيل", "متابعة مصروفات الطلاب والمتأخرات.", body, active="fees")


def build_add():
    opts = "".join(f'<option value="{c}">{c}</option>' for c in CLASSES if c != "الكل")
    body = f"""<main class="wrap">
<h1>ضيف طالب</h1>
<p class="sub">البيانات الأساسية بس، والباقي بيتحسب لوحده.</p>
<form class="box" id="frm">
  <div class="field"><label for="f-name">اسم الطالب</label><input id="f-name" required placeholder="مثال: يوسف محمد الشاذلي"></div>
  <div class="grid2">
    <div class="field"><label for="f-cls">الفصل</label><select id="f-cls">{opts}</select></div>
    <div class="field"><label for="f-fee">المصروفات السنوية</label><input id="f-fee" type="number" inputmode="numeric" value="6500"></div>
  </div>
  <div class="grid2">
    <div class="field"><label for="f-parent">ولي الأمر</label><input id="f-parent" placeholder="اسم ولي الأمر"></div>
    <div class="field"><label for="f-phone">تليفون ولي الأمر</label><input id="f-phone" inputmode="tel" placeholder="01xxxxxxxxx"></div>
  </div>
  <div class="bar"><button class="btn" type="submit">حفظ الطالب</button><span class="msg" id="msg"></span></div>
</form>
</main>
<script>
(function(){{
  document.getElementById('frm').addEventListener('submit',function(e){{
    e.preventDefault();
    var name=document.getElementById('f-name').value.trim();
    if(!name){{ document.getElementById('msg').textContent='اكتب اسم الطالب'; return; }}
    var all=W.students();
    var code='S-'+(100+all.length+1);
    var fee=parseInt(document.getElementById('f-fee').value||'6500',10);
    all.push({{ code:code, name:name, cls:document.getElementById('f-cls').value,
      parent:document.getElementById('f-parent').value.trim()||'—',
      phone:document.getElementById('f-phone').value.trim()||'—',
      fee:fee, paid:0, abs:0, late:0, marks:[0,0,0,0,0] }});
    W.saveStudents(all);
    document.getElementById('msg').textContent='اتحفظ '+name+' — الكود '+code;
    setTimeout(function(){{ location.href='student.html?code='+code; }}, 700);
  }});
}})();
</script>"""
    return page("ضيف طالب — مدرسة النيل", "إضافة طالب جديد للمدرسة.", body, active="students")


def build_parent(s):
    code = s["code"]
    body = f"""<main class="parent">
<div class="head">
  <div class="n">مدرسة النيل — كشف ولي الأمر</div>
  <h1 id="pnm">{html.escape(s["name"])}</h1>
  <div class="n" id="pcls">فصل {s["cls"]} · ولي الأمر: {html.escape(s["parent"])}</div>
</div>
<div class="wrap">
<div class="box">
  <h2>الحضور</h2>
  <div class="big" id="rate">—</div>
  <div class="note" id="absline">—</div>
  <div class="track"><i id="bar" style="width:0%"></i></div>
  <div id="hist" style="margin-top:10px"></div>
</div>
<div class="box">
  <h2>الدرجات</h2>
  <table><tbody id="marks"></tbody></table>
  <p class="note" id="avgline"></p>
</div>
<div class="box">
  <h2>المصروفات</h2>
  <div class="big" id="rem">—</div>
  <div class="note" id="feeline"></div>
</div>
<div class="box">
  <h2>محتاج حاجة؟</h2>
  <a class="btn" href="tel:01000000000">اتصل بالمدرسة</a>
  <p class="note" style="margin-top:8px">الكشف ده بيتحدّث أول بأول مع تسجيل الحضور والدرجات.</p>
</div>
</div>
</main>
<script>
(function(){{
  var code=new URLSearchParams(location.search).get('code')||'{code}';
  var rate=W.rate(code), f=W.fee(code), m=W.marks(code), stu=W.one(code);
  if(stu){{ document.getElementById('pnm').textContent=stu.name;
    document.getElementById('pcls').textContent='فصل '+stu.cls+' · ولي الأمر: '+stu.parent; }}
  document.getElementById('rate').textContent=rate+'%';
  document.getElementById('bar').style.width=rate+'%';
  document.getElementById('absline').textContent='غاب '+W.absCount(code)+' مرة من '+W.att(code).length+' يوم دراسي';
  document.getElementById('hist').innerHTML=W.att(code).slice().reverse().slice(0,5).map(function(r){{
    var k=r.status==='غائب'?'bad':(r.status==='متأخر'?'warn':'ok');
    return '<div style="display:flex;justify-content:space-between;gap:8px;padding:6px 0;border-bottom:1px solid #eef3f1">'
      +'<span class="note">'+r.date+'</span><span class="pill '+k+'">'+r.status+'</span></div>';
  }}).join('');
  document.getElementById('marks').innerHTML=m.map(function(v,i){{
    return '<tr><td>'+window.SUBJECTS[i]+'</td><td style="text-align:left"><span dir="ltr"><b>'+v+'</b> / 20</span></td></tr>';
  }}).join('');
  document.getElementById('avgline').textContent='المتوسط العام '+W.avg(m)+' من 20';
  var rem=f.total-f.paid;
  document.getElementById('rem').textContent=rem>0?W.money(rem):'مسدد بالكامل';
  document.getElementById('feeline').textContent='المطلوب '+W.money(f.total)+' · المدفوع '+W.money(f.paid);
}})();
</script>"""
    # parent page: no nav, own minimal shell
    att_seed = {x["code"]: attendance(x) for x in STUDENTS}
    grades_seed = {x["code"]: x["marks"] for x in STUDENTS}
    fees_seed = {x["code"]: {"total": x["fee"], "paid": x["paid"]} for x in STUDENTS}
    return f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>كشف ولي الأمر — {html.escape(s["name"])}</title>
<meta name="description" content="كشف ولي الأمر: الحضور والدرجات والمصروفات.">
<meta name="theme-color" content="{C['acc']}">
<link rel="stylesheet" href="{FONT}">
<script>window.SEED_STUDENTS = {json.dumps(STUDENTS, ensure_ascii=False)};</script>
<script>window.SEED_ATT = {json.dumps(att_seed, ensure_ascii=False)};</script>
<script>window.SEED_GRADES = {json.dumps(grades_seed, ensure_ascii=False)};</script>
<script>window.SEED_FEES = {json.dumps(fees_seed, ensure_ascii=False)};</script>
<script>window.SUBJECTS = {json.dumps(SUBJECTS, ensure_ascii=False)};</script>
<script src="store.js"></script>
<style>{css()}</style>
</head>
<body>
{body}
<footer><div class="wrap">
  <div>كشف تجريبي من مدرسة النيل — عرض من ENG:Datrix.</div>
  <div><a href="index.html">دخول المدرسة</a></div>
</div></footer>
</body></html>
"""


def main():
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "store.js"), "w", encoding="utf-8").write(JS)
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(build_index())
    open(os.path.join(OUT, "students.html"), "w", encoding="utf-8").write(build_students())
    open(os.path.join(OUT, "attendance.html"), "w", encoding="utf-8").write(build_attendance())
    open(os.path.join(OUT, "grades.html"), "w", encoding="utf-8").write(build_grades())
    open(os.path.join(OUT, "fees.html"), "w", encoding="utf-8").write(build_fees())
    open(os.path.join(OUT, "add.html"), "w", encoding="utf-8").write(build_add())
    open(os.path.join(OUT, "student.html"), "w", encoding="utf-8").write(build_student(STUDENTS[0]))
    open(os.path.join(OUT, "parent.html"), "w", encoding="utf-8").write(build_parent(STUDENTS[0]))
    print("built 8 pages")


if __name__ == "__main__":
    main()
