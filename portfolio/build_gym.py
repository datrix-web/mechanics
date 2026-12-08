#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds the gym demo: gym/*.html"""
import os, html, json

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("OUT_DIR") or os.path.join(BASE, "gym")
FONT = os.environ.get("FONT_PATH", "../../assets/fonts/cairo.css")
HOME = os.environ.get("HOME_LINK", "../../index.html")

C = {"ink": "#141a1f", "ink2": "#4b5560", "mut": "#87929d", "line": "#e2e7ec",
     "bg": "#f5f6f8", "card": "#ffffff", "acc": "#c2410c", "acc2": "#9a3412",
     "ok": "#1d7a4d", "warn": "#b45309", "bad": "#a5391b", "info": "#1b5e8c"}

TODAY = "2026-12-07"
TODAY_LABEL = "7 ديسمبر 2026"

PLANS = [
    dict(id="M", name="شهري", months=1, price=450),
    dict(id="Q", name="3 شهور", months=3, price=1200),
    dict(id="H", name="6 شهور", months=6, price=2100),
    dict(id="Y", name="سنوي", months=12, price=3600),
]

MEMBERS = [
    dict(code="G-101", name="محمود سيد القاضي", phone="0100 552 7781", plan="Q",
         start="2026-10-15", end="2027-01-15", frozen=0, visits=6, last="2026-12-07"),
    dict(code="G-102", name="إسلام رجب الحلواني", phone="0111 220 3345", plan="M",
         start="2026-11-10", end="2026-12-10", frozen=0, visits=9, last="2026-12-06"),
    dict(code="G-103", name="سارة أيمن عبد الحكيم", phone="0128 665 1199", plan="H",
         start="2026-08-01", end="2027-02-01", frozen=10, visits=4, last="2026-12-05"),
    dict(code="G-104", name="كريم أشرف الشناوي", phone="0106 771 2244", plan="M",
         start="2026-11-02", end="2026-12-02", frozen=0, visits=11, last="2026-11-28"),
    dict(code="G-105", name="نهى صلاح الدين", phone="0109 552 8890", plan="Q",
         start="2026-09-20", end="2026-12-20", frozen=5, visits=7, last="2026-12-07"),
    dict(code="G-106", name="أحمد فتحي بدران", phone="0122 908 1133", plan="Y",
         start="2026-05-12", end="2027-05-12", frozen=0, visits=14, last="2026-12-07"),
    dict(code="G-107", name="مصطفى هاني عوض", phone="0114 330 5522", plan="M",
         start="2026-11-28", end="2026-12-28", frozen=0, visits=3, last="2026-12-03"),
    dict(code="G-108", name="دينا مجدي راشد", phone="0101 887 3311", plan="Q",
         start="2026-10-05", end="2027-01-05", frozen=0, visits=5, last="2026-12-07"),
    dict(code="G-109", name="شريف عاطف العشري", phone="0115 442 6677", plan="M",
         start="2026-10-20", end="2026-11-20", frozen=0, visits=8, last="2026-11-15"),
    dict(code="G-110", name="هبة الله سامي", phone="0100 663 4455", plan="H",
         start="2026-07-01", end="2027-01-01", frozen=0, visits=12, last="2026-12-06"),
]

CHECKINS = [
    dict(code="G-101", time="06:40", kind="دخول"),
    dict(code="G-106", time="07:15", kind="دخول"),
    dict(code="G-105", time="08:05", kind="دخول"),
    dict(code="G-108", time="09:10", kind="دخول"),
]

CLASSES = [
    dict(name="كروس فيت", day="السبت", time="07:00", coach="كابتن رامي", cap=16, booked=13),
    dict(name="حديد ولياقة", day="السبت", time="18:00", coach="كابتن حسام", cap=20, booked=11),
    dict(name="زومبا", day="الاثنين", time="19:00", coach="كابتن مروة", cap=18, booked=18),
    dict(name="بوكس", day="الثلاثاء", time="20:00", coach="كابتن عمرو", cap=14, booked=6),
    dict(name="يوجا", day="الخميس", time="09:00", coach="كابتن داليا", cap=12, booked=4),
]


def money(n):
    return f"{n:,} ج.م"


def plan_name(i):
    for p in PLANS:
        if p["id"] == i:
            return p["name"]
    return i


def days_left(end):
    from datetime import date
    y, m, d = [int(x) for x in end.split("-")]
    ty, tm, td = [int(x) for x in TODAY.split("-")]
    return (date(y, m, d) - date(ty, tm, td)).days


def status_of(m):
    d = days_left(m["end"])
    if d < 0:
        return ("منتهي", "bad")
    if d <= 7:
        return ("بينتهي قريب", "warn")
    return ("نشط", "ok")


CSS = """
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:__BG__;color:__INK__;font-family:Cairo,system-ui,sans-serif;font-size:15px;line-height:1.75}
a{color:inherit;text-decoration:none}
.wrap{max-width:1180px;margin:0 auto;padding:0 16px}
header.top{position:sticky;top:0;z-index:20;background:rgba(245,246,248,.97);backdrop-filter:blur(10px);border-bottom:1px solid __LINE__}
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
.pill.info{background:#e8f0f7;color:__INFO__}
.bar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:12px 0}
.chip{border:1px solid __LINE__;background:#fff;border-radius:99px;padding:7px 13px;font-family:inherit;font-size:13px;color:__INK2__;cursor:pointer}
.chip.on{background:__ACC__;color:#fff;border-color:__ACC__}
input,select,textarea{font-family:inherit;font-size:13.5px;background:#fff;border:1px solid __LINE__;border-radius:9px;padding:8px 10px;color:__INK__;outline:none}
input[type=search]{flex:1;min-width:160px}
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
.scard .meta span{background:#f1f3f6;border-radius:8px;padding:2px 8px}
.scard .sm{font-size:12.5px;color:__INK2__;display:flex;justify-content:space-between;gap:8px}
.track{height:8px;background:#eef1f4;border-radius:99px;overflow:hidden;margin-top:6px}
.track i{display:block;height:8px;border-radius:99px;background:__ACC__}
.big{font-size:26px;font-weight:900}
.card-lg{background:#fff;border:1px solid __LINE__;border-radius:16px;padding:18px;margin:12px 0}
.plan{background:#fff;border:1px solid __LINE__;border-radius:16px;padding:16px}
.plan .p{font-size:22px;font-weight:900;color:__ACC__}
.plan ul{margin:8px 0 0;padding-inline-start:18px;font-size:13px;color:__INK2__}
.classrow{display:flex;justify-content:space-between;gap:8px;align-items:center;padding:10px 0;border-bottom:1px solid __LINE__;flex-wrap:wrap}
"""


def css():
    s = CSS
    for k, v in C.items():
        s = s.replace("__" + k.upper() + "__", v)
    return s


JS = r"""
(function(){
  var MK='gy.members', CK='gy.checkins', HK='gy.history', PK='gy.pay';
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
    if(!localStorage.getItem(MK)){
      var o=offsetFrom('2026-12-07');
      write(MK, (window.SEED_MEMBERS||[]).map(function(m){
        var c={}; for(var k in m) c[k]=m[k];
        c.start=shiftDays(m.start,o); c.end=shiftDays(m.end,o); c.last=shiftDays(m.last,o);
        return c;
      }));
    }
    if(!localStorage.getItem(CK)) write(CK, window.SEED_CHECKINS||[]);
    if(!localStorage.getItem(HK)) write(HK, []);
    if(!localStorage.getItem(PK)) write(PK, []);
  }
  function members(){ seed(); return read(MK,[]); }
  function save(a){ write(MK,a); }
  function one(code){ var a=members(); for(var i=0;i<a.length;i++) if(a[i].code===code) return a[i]; return null; }
  function plans(){ return window.PLANS||[]; }
  function plan(id){ var p=plans(); for(var i=0;i<p.length;i++) if(p[i].id===id) return p[i]; return null; }
  function today(){ return window.TODAY; }
  function d2(t){ var p=t.split('-'); return new Date(+p[0], +p[1]-1, +p[2]); }
  function daysLeft(code){
    var m=one(code); if(!m) return 0;
    return Math.round((d2(m.end)-d2(today()))/86400000);
  }
  function fmt(d){ var p=d.split('-'); return p[2]+'/'+p[1]+'/'+p[0]; }
  function addDays(iso, n){ var dt=d2(iso); dt.setDate(dt.getDate()+n);
    var m=('0'+(dt.getMonth()+1)).slice(-2), dd=('0'+dt.getDate()).slice(-2);
    return dt.getFullYear()+'-'+m+'-'+dd; }
  function freeze(code, n, reason){
    var a=members();
    for(var i=0;i<a.length;i++) if(a[i].code===code){
      a[i].end=addDays(a[i].end, Math.abs(n));
      a[i].frozen=(a[i].frozen||0)+Math.abs(n);
    }
    save(a);
    var h=read(HK,[]); h.unshift({code:code, type:'تجميد', days:Math.abs(n), reason:reason||'', at:today()}); write(HK,h);
    return one(code);
  }
  function renew(code, planId){
    var p=plan(planId), a=members();
    for(var i=0;i<a.length;i++) if(a[i].code===code){
      var base = daysLeft(code)>0 ? a[i].end : today();
      var months=p.months, dt=d2(base);
      var day=dt.getDate();
      dt.setMonth(dt.getMonth()+months);
      if(dt.getDate()<day) dt.setDate(0);
      var mm=('0'+(dt.getMonth()+1)).slice(-2), dd=('0'+dt.getDate()).slice(-2);
      a[i].end=dt.getFullYear()+'-'+mm+'-'+dd;
      a[i].plan=planId; a[i].start=today();
    }
    save(a);
    var h=read(HK,[]); h.unshift({code:code, type:'تجديد', plan:p.name, amount:p.price, at:today()}); write(HK,h);
    var pay=read(PK,[]); pay.unshift({code:code, amount:p.price, at:today()}); write(PK,pay);
    return one(code);
  }
  function checkin(code){
    var c=read(CK,[]); c.unshift({code:code, time:window.NOW||'10:00', kind:'دخول'}); write(CK,c);
    var a=members();
    for(var i=0;i<a.length;i++) if(a[i].code===code){ a[i].visits=(a[i].visits||0)+1; a[i].last=today(); }
    save(a);
    return c.length;
  }
  function checkedToday(code){ return read(CK,[]).some(function(c){ return c.code===code; }); }
  function checkins(){ seed(); return read(CK,[]); }
  function history(code){ var h=read(HK,[]); return code? h.filter(function(x){ return x.code===code; }) : h; }
  function money(n){ return (n||0).toLocaleString('en-US') + ' ج.م'; }
  function dw(n){ n=Math.abs(n); if(n===1) return 'يوم'; if(n===2) return 'يومين'; if(n<=10) return n+' أيام'; return n+' يوم'; }
  function expiring(){ return members().filter(function(m){ var d=daysLeft(m.code); return d>=0 && d<=7; }); }
  function active(){ return members().filter(function(m){ return daysLeft(m.code)>=0; }); }
  window.W = { members:members, one:one, plans:plans, plan:plan, daysLeft:daysLeft, fmt:fmt, freeze:freeze,
    renew:renew, checkin:checkin, checkedToday:checkedToday, checkins:checkins, history:history, money:money,
    expiring:expiring, active:active, dw:dw, seed:seed };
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
<script>window.SEED_MEMBERS = {json.dumps(MEMBERS, ensure_ascii=False)};</script>
<script>window.SEED_CHECKINS = {json.dumps(CHECKINS, ensure_ascii=False)};</script>
<script>window.PLANS = {json.dumps(PLANS, ensure_ascii=False)};</script>
<script>window.NOW = "10:20";</script>
<script src="{root}store.js"></script>
<style>{css()}</style>
</head>
<body>
<header class="top"><div class="wrap topin">
  <a class="logo" href="{root}index.html">جيم <span>النيل</span></a>
  <nav class="nav">
    <a href="{root}index.html"{cls('home')}>الرئيسية</a>
    <a href="{root}checkin.html"{cls('in')}>تسجيل دخول</a>
    <a href="{root}members.html"{cls('mem')}>المشتركين</a>
    <a href="{root}plans.html"{cls('plans')}>الاشتراكات</a>
    <a href="{root}classes.html"{cls('cls')}>الحصص</a>
  </nav>
</div></header>
{body}
<footer><div class="wrap">
  <div>جيم النيل — نظام عضويات ودخول. عرض تجريبي من ENG:Datrix، والبيانات محفوظة في المتصفح.</div>
  <div><a href="{HOME}">رجوع للموقع الرئيسي</a></div>
</div></footer>
</body></html>
"""


def build_index():
    act = sum(1 for m in MEMBERS if days_left(m["end"]) >= 0)
    exp = sum(1 for m in MEMBERS if 0 <= days_left(m["end"]) <= 7)
    revenue = sum(p["price"] for p in PLANS if False) or 12900
    exp_rows = "".join(
        f'<tr><td class="wrap-cell"><a href="member.html?code={m["code"]}">{m["name"]}</a></td>'
        f'<td>{plan_name(m["plan"])}</td><td><span dir="ltr">{".".join(reversed(m["end"].split("-")))}</span></td><td><b>{days_left(m["end"])}</b></td>'
        f'<td><a class="btn sm ghost" href="member.html?code={m["code"]}">جدّد</a></td></tr>'
        for m in MEMBERS if 0 <= days_left(m["end"]) <= 7
    ) or '<tr><td colspan="5" class="empty">مفيش عضويات بتنتهي الأسبوع ده.</td></tr>'
    body = f"""<main class="wrap">
<h1>لوحة الجيم</h1>
<p class="sub">مين دخل النهاردة، مين عضويته بتخلص، وتسجيل دخول في ثانية.</p>
<div class="kpis">
  <div class="kpi"><div class="t">مشتركين نشطين</div><div class="v">{act}</div></div>
  <div class="kpi"><div class="t">دخلوا النهاردة</div><div class="v">{len(CHECKINS)}</div></div>
  <div class="kpi"><div class="t">بتنتهي خلال 7 أيام</div><div class="v" style="color:{C['warn']}">{exp}</div></div>
  <div class="kpi"><div class="t">إيراد الشهر</div><div class="v">{money(revenue)}</div></div>
</div>
<div class="box">
  <h2>تسجيل دخول سريع</h2>
  <p class="note">اكتب اسم العضو أو الكود — لو العضوية منتهية أو متجمدة النظام هيقولك قبل ما تسجل.</p>
  <div class="bar">
    <input type="search" id="q" placeholder="اسم العضو أو الكود">
    <button class="btn sm" id="go">دوّر</button>
  </div>
  <div id="res"></div>
  <div class="msg" id="msg"></div>
</div>
<div class="grid2">
  <div class="box">
    <h2>عضويات بتنتهي قريب</h2>
    <table><thead><tr><th>العضو</th><th>الاشتراك</th><th>بينتهي</th><th>الباقي</th><th></th></tr></thead>
    <tbody>{exp_rows}</tbody></table>
  </div>
  <div class="box">
    <h2>آخر الدخول النهاردة</h2>
    <div id="today"></div>
  </div>
</div>
</main>
<script>
(function(){{
  function drawToday(){{
    var c=W.checkins().slice(0,6);
    document.getElementById('today').innerHTML=c.length?c.map(function(x){{
      var m=W.one(x.code)||{{name:x.code}};
      return '<div class="classrow"><div><b>'+m.name+'</b> <span class="note">'+x.time+'</span></div>'
        +'<span class="pill ok">دخول</span></div>';
    }}).join(''):'<p class="empty">محدش دخل النهاردة.</p>';
  }}
  document.getElementById('go').addEventListener('click',function(){{
    var q=(document.getElementById('q').value||'').trim();
    if(!q){{ document.getElementById('msg').textContent='اكتب اسم أو كود'; return; }}
    var m=null, all=W.members();
    for(var i=0;i<all.length;i++){{
      if(all[i].name.indexOf(q)>-1 || all[i].code.toLowerCase().indexOf(q.toLowerCase())>-1) {{ m=all[i]; break; }}
    }}
    var box=document.getElementById('res');
    if(!m){{ box.innerHTML='<p class="empty">مفيش عضو بالاسم ده.</p>'; return; }}
    var d=W.daysLeft(m.code);
    var st=d<0?'<span class="pill bad">العضوية منتهية</span>':(d<=7?'<span class="pill warn">باقي '+W.dw(d)+'</span>':'<span class="pill ok">باقي '+W.dw(d)+'</span>');
    box.innerHTML='<div class="card-lg"><div style="display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap">'
      +'<b>'+m.name+'</b>'+st+'</div>'
      +'<div class="note">'+m.code+' · '+W.plan(m.plan).name+' · بينتهي '+W.fmt(m.end)+'</div>'
      +'<div class="bar"><button class="btn sm" id="doin">سجّل دخول</button>'
      +'<a class="btn sm ghost" href="member.html?code='+m.code+'">ملف العضو</a></div></div>';
    document.getElementById('doin').addEventListener('click',function(){{
      if(d<0){{ document.getElementById('msg').textContent='العضوية منتهية — محتاج تجديد'; return; }}
      W.checkin(m.code);
      document.getElementById('msg').textContent='اتسجل دخول '+m.name;
      drawToday();
    }});
  }});
  drawToday();
}})();
</script>"""
    return page("جيم النيل — لوحة الجيم", "لوحة الجيم: دخول اليوم وعضويات بتنتهي قريب.", body, active="home")


def build_members():
    body = f"""<main class="wrap">
<h1>المشتركين</h1>
<p class="sub">كل عضو، اشتراكه، والأيام اللي باقية — والتجميد بيمدّ الأيام مش بيضيعها.</p>
<div class="bar">
  <input type="search" id="q" placeholder="اسم العضو أو الكود">
  <span class="note" id="found"></span>
  <a class="btn sm ghost" href="plans.html">الاشتراكات</a>
</div>
<div id="list" class="slist"></div>
</main>
<script>
(function(){{
  function draw(){{
    var q=(document.getElementById('q').value||'').trim(), n=0, out='';
    W.members().forEach(function(m){{
      if(q && m.name.indexOf(q)<0 && m.code.toLowerCase().indexOf(q.toLowerCase())<0) return;
      n++;
      var d=W.daysLeft(m.code);
      var st=d<0?'<span class="pill bad">منتهي</span>':(d<=7?'<span class="pill warn">باقي '+W.dw(d)+'</span>':'<span class="pill ok">نشط</span>');
      out+='<a class="scard" href="member.html?code='+m.code+'">'
        +'<div class="row"><b>'+m.name+'</b>'+st+'</div>'
        +'<div class="meta"><span>'+m.code+'</span><span>'+W.plan(m.plan).name+'</span></div>'
        +'<div class="sm"><span>بينتهي '+W.fmt(m.end)+'</span><span>'+m.visits+' زيارة</span></div>'
        +'</a>';
    }});
    document.getElementById('list').innerHTML=out||'<p class="empty">مفيش عضو بالاسم ده.</p>';
    document.getElementById('found').textContent=n+' عضو';
  }}
  document.getElementById('q').addEventListener('input',draw);
  draw();
}})();
</script>"""
    return page("المشتركين — جيم النيل", "قائمة المشتركين وحالة كل عضوية.", body, active="mem")


def build_member(m):
    code = m["code"]
    planopts = "".join(f'<option value="{p["id"]}">{p["name"]} — {money(p["price"])}</option>' for p in PLANS)
    body = f"""<main class="wrap">
<p class="note" style="margin-top:16px"><a href="members.html">← كل المشتركين</a></p>
<h1 id="nm">{html.escape(m["name"])}</h1>
<p class="sub" id="sub">{m["code"]} · <span dir="ltr">{m["phone"]}</span></p>
<div class="kpis">
  <div class="kpi"><div class="t">الباقي في العضوية</div><div class="v" id="left">—</div></div>
  <div class="kpi"><div class="t">الاشتراك</div><div class="v" id="plan" style="font-size:17px">—</div></div>
  <div class="kpi"><div class="t">بينتهي في</div><div class="v" id="end" style="font-size:17px">—</div></div>
  <div class="kpi"><div class="t">مرات الدخول</div><div class="v" id="visits">—</div></div>
</div>
<div class="grid2">
  <div class="box">
    <h2>تجميد العضوية</h2>
    <p class="note">التجميد بيوقف العدّاد: كل يوم تجميد بيتمدّ تاريخ الانتهاء بنفس عدد الأيام.</p>
    <div class="bar">
      <input id="fdays" type="number" inputmode="numeric" placeholder="عدد الأيام" style="max-width:130px">
      <input id="freason" placeholder="السبب (سفر، إصابة…)" style="flex:1;min-width:140px">
    </div>
    <button class="btn sm" id="freeze">جمّد العضوية</button>
    <div class="msg" id="fmsg"></div>
  </div>
  <div class="box">
    <h2>تجديد الاشتراك</h2>
    <div class="field"><label for="rplan">الخطة</label><select id="rplan">{planopts}</select></div>
    <button class="btn sm" id="renew">جدّد</button>
    <div class="msg" id="rmsg"></div>
  </div>
</div>
<div class="box">
  <h2>سجل العضوية</h2>
  <div id="hist"></div>
</div>
</main>
<script>
(function(){{
  var code=new URLSearchParams(location.search).get('code')||'{code}';
  function draw(){{
    var m=W.one(code);
    if(!m){{ document.querySelector('main').innerHTML='<p class="empty">العضو مش موجود. <a href="members.html">رجوع للمشتركين</a></p>'; return; }}
    var d=W.daysLeft(code);
    document.getElementById('nm').textContent=m.name;
    document.getElementById('sub').innerHTML=m.code+' · <span dir="ltr">'+m.phone+'</span>';
    document.getElementById('left').innerHTML=d<0?'<span style="color:{C["bad"]}">منتهي</span>':'<span dir="ltr">'+W.dw(d)+'</span>';
    document.getElementById('plan').textContent=W.plan(m.plan).name;
    document.getElementById('end').textContent=W.fmt(m.end);
    document.getElementById('visits').textContent=m.visits;
    var h=W.history(code);
    document.getElementById('hist').innerHTML=h.length?h.map(function(x){{
      return '<div class="classrow"><div><b>'+x.type+'</b> <span class="note">'+W.fmt(x.at)+'</span></div>'
        +'<span class="note">'+(x.type==='تجميد'? x.days+' يوم · '+(x.reason||'') : (x.plan||'')+' · '+W.money(x.amount||0))+'</span></div>';
    }}).join(''):'<p class="empty">مفيش حركات على العضوية.</p>';
  }}
  document.getElementById('freeze').addEventListener('click',function(){{
    var n=parseInt(document.getElementById('fdays').value||'0',10);
    if(!n||n<=0){{ document.getElementById('fmsg').textContent='اكتب عدد أيام صحيح'; return; }}
    var m=W.freeze(code,n,document.getElementById('freason').value.trim());
    document.getElementById('fmsg').textContent='اتجمّدت '+n+' يوم — العضوية بقت لـ '+W.fmt(m.end);
    document.getElementById('fdays').value=''; document.getElementById('freason').value='';
    draw();
  }});
  document.getElementById('renew').addEventListener('click',function(){{
    var pid=document.getElementById('rplan').value;
    var m=W.renew(code,pid);
    document.getElementById('rmsg').textContent='اتجددت ('+W.plan(pid).name+') — لحد '+W.fmt(m.end);
    draw();
  }});
  draw();
}})();
</script>"""
    return page("ملف العضو — جيم النيل", "ملف العضو: عضوية، تجميد وتجديد.", body)


def build_checkin():
    body = f"""<main class="wrap">
<h1>تسجيل الدخول</h1>
<p class="sub">الاستقبال بيكتب أول حرفين من الاسم، بيلاقي العضو، وبيسجّل الدخول بضغطة.</p>
<div class="bar"><input type="search" id="q" placeholder="اسم العضو أو الكود"><span class="note" id="found"></span></div>
<div id="list"></div>
<div class="msg" id="msg"></div>
</main>
<script>
(function(){{
  function draw(){{
    var q=(document.getElementById('q').value||'').trim(), n=0, out='';
    W.members().forEach(function(m){{
      if(q && m.name.indexOf(q)<0 && m.code.toLowerCase().indexOf(q.toLowerCase())<0) return;
      n++; if(n>8) return;
      var d=W.daysLeft(m.code), done=W.checkedToday(m.code);
      var st=d<0?'<span class="pill bad">منتهي</span>':(d<=7?'<span class="pill warn">باقي '+W.dw(d)+'</span>':'<span class="pill ok">نشط</span>');
      out+='<div class="card-lg"><div style="display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap">'
        +'<b>'+m.name+'</b>'+st+'</div>'
        +'<div class="note">'+m.code+' · '+W.plan(m.plan).name+' · بينتهي '+W.fmt(m.end)+'</div>'
        +'<div class="bar">'
        +(done?'<span class="pill info">اتسجل دخوله النهاردة</span>':'<button class="btn sm" data-code="'+m.code+'">سجّل دخول</button>')
        +'</div></div>';
    }});
    document.getElementById('list').innerHTML=out||'<p class="empty">مفيش عضو بالاسم ده.</p>';
    document.getElementById('found').textContent=n+' عضو';
  }}
  document.getElementById('q').addEventListener('input',draw);
  document.getElementById('list').addEventListener('click',function(e){{
    var b=e.target.closest('button[data-code]'); if(!b) return;
    var code=b.dataset.code, d=W.daysLeft(code);
    if(d<0){{ document.getElementById('msg').textContent='العضوية منتهية — لازم تجديد قبل الدخول'; return; }}
    W.checkin(code);
    document.getElementById('msg').textContent='اتسجل دخول '+(W.one(code)||{{}}).name;
    draw();
  }});
  draw();
}})();
</script>"""
    return page("تسجيل الدخول — جيم النيل", "تسجيل دخول الأعضاء في ثانية.", body, active="in")


def build_plans():
    cards = ""
    for p in PLANS:
        per = round(p["price"] / p["months"])
        cards += (f'<div class="plan"><div style="display:flex;justify-content:space-between;gap:8px">'
                  f'<b>{p["name"]}</b><span class="pill info">{p["months"]} شهر</span></div>'
                  f'<div class="p">{money(p["price"])}</div>'
                  f'<div class="note">بيطلع {money(per)} في الشهر</div>'
                  f'<ul><li>دخول غير محدود</li><li>{"حصص جماعية" if p["months"] >= 3 else "صالة حديد وكارديو"}</li>'
                  f'<li>{"تجميد لحد 30 يوم" if p["months"] >= 6 else "تجميد 15 يوم"}</li></ul></div>')
    body = f"""<main class="wrap">
<h1>الاشتراكات</h1>
<p class="sub">أربع خطط، وكل خطة بتوريك سعر الشهر الحقيقي قبل ما تدفع.</p>
<div class="grid2">{cards}</div>
<p class="note">التجميد متاح في كل الخطط: الأيام اللي بتوقفها بتتضاف في آخر الاشتراك.</p>
</main>"""
    return page("الاشتراكات — جيم النيل", "خطط الاشتراك وأسعارها.", body, active="plans")


def build_classes():
    rows = "".join(
        f'<div class="classrow"><div><b>{c["name"]}</b><div class="note">{c["day"]} · {c["time"]} · {c["coach"]}</div></div>'
        f'<div><span class="pill {"bad" if c["booked"] >= c["cap"] else "ok"}">{c["booked"]} / {c["cap"]}</span></div></div>'
        for c in CLASSES)
    body = f"""<main class="wrap">
<h1>الحصص</h1>
<p class="sub">جدول الحصص الجماعية وأماكنها — اللي مليان بيظهر أحمر على طول.</p>
<div class="box">{rows}</div>
<p class="note">الحجز في الاستقبال أو من تطبيق العضو.</p>
</main>"""
    return page("الحصص — جيم النيل", "جدول الحصص الجماعية.", body, active="cls")


def main():
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "store.js"), "w", encoding="utf-8").write(JS)
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(build_index())
    open(os.path.join(OUT, "members.html"), "w", encoding="utf-8").write(build_members())
    open(os.path.join(OUT, "member.html"), "w", encoding="utf-8").write(build_member(MEMBERS[0]))
    open(os.path.join(OUT, "checkin.html"), "w", encoding="utf-8").write(build_checkin())
    open(os.path.join(OUT, "plans.html"), "w", encoding="utf-8").write(build_plans())
    open(os.path.join(OUT, "classes.html"), "w", encoding="utf-8").write(build_classes())
    print("built 6 pages")


if __name__ == "__main__":
    main()
