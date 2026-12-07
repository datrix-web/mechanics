# -*- coding: utf-8 -*-
"""The ابدأ من الصفر page: five ordered levels, prerequisites, practical checks,
and progress ticked off in the browser with no accounts."""
import html
from curriculum import LEVELS, stats

def esc(t): return html.escape(str(t), quote=False)

STYLE = """<style>
.path-hero{display:grid;gap:14px;padding:8px 0 4px}
.lvl{border:1px solid #1b2a3d;border-radius:16px;background:#080d15;padding:18px 18px 6px;margin:0 0 18px}
.lvl h3{margin:0 0 6px;font-size:19px}
.lvl .sub{color:#93a4b8;font-size:14px;line-height:1.8;margin:0 0 12px}
.lvl .out{background:#0b1420;border:1px solid #16273a;border-radius:12px;padding:10px 14px;margin:0 0 14px}
.lvl .out b{display:block;font-size:13px;color:#7fd7c4;margin-bottom:6px}
.lvl .out ul{margin:0;padding-inline-start:18px;color:#b9c7d6;font-size:14px;line-height:1.9}
.lrow{display:flex;gap:10px;align-items:flex-start;padding:9px 0;border-top:1px solid #101d2b}
.lrow:first-of-type{border-top:0}
.lrow .box{flex:0 0 auto;margin-top:3px}
.lrow .box input{width:18px;height:18px;accent-color:#37d6b0;cursor:pointer}
.lrow .ttl{flex:1 1 auto;min-width:0}
.lrow .ttl a{color:#e8f0f8;font-weight:600;text-decoration:none;font-size:15px}
.lrow .ttl a:hover{color:#37d6b0}
.lrow .ttl p{margin:3px 0 0;color:#7f90a4;font-size:13px;line-height:1.7}
.lrow .pre{color:#63748a;font-size:12px;margin-top:4px}
.lrow.off .ttl a{color:#6b7c91}
.lrow.done .ttl a{color:#5f7d74;text-decoration:line-through}
.pbar{height:6px;background:#101c29;border-radius:99px;overflow:hidden;margin:10px 0 0}
.pbar i{display:block;height:100%;width:0;background:linear-gradient(90deg,#37d6b0,#2aa9c9);transition:width .25s}
.chk{border:1px dashed #24405a;border-radius:14px;padding:14px 16px;margin:14px 0 6px;background:#070c13}
.chk b.h{display:block;color:#ffd479;font-size:14px;margin-bottom:4px}
.chk p.i{color:#8fa2b6;font-size:13px;margin:0 0 8px}
.chk ul{margin:0;padding-inline-start:18px;color:#c3d0de;font-size:14px;line-height:1.9}
.reset{background:none;border:1px solid #24384f;color:#8fa2b6;border-radius:9px;padding:6px 12px;font:inherit;font-size:13px;cursor:pointer}
.authbox{display:flex;gap:10px;align-items:center;justify-content:space-between;flex-wrap:wrap;border:1px solid #1b2a3d;border-radius:14px;background:#080d15;padding:12px 14px;margin:16px 0}
.authbox .who{color:#9fb3c8;font-size:13px;line-height:1.8}
.authbox .who b{color:#e8f0f8}
.authbox .err{color:#ffb4b4;font-size:12.5px;flex-basis:100%}
.note-honest{border:1px solid #2b3a2a;background:#0c130c;border-radius:12px;padding:12px 14px;color:#9fb3a4;font-size:13px;line-height:1.8;margin:12px 0}
</style>"""

SCRIPT = """<script>
(function(){
 var KEY='engdx.path.v1';
 function load(){try{return JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){return {}}}
 var state=load();
 function save(){try{localStorage.setItem(KEY,JSON.stringify(state))}catch(e){}}
 function paint(){
  document.querySelectorAll('.lrow').forEach(function(r){
   var s=r.getAttribute('data-slug'), on=!!state[s];
   var cb=r.querySelector('input'); if(cb) cb.checked=on;
   r.classList.toggle('done',on);
  });
  document.querySelectorAll('.lvl').forEach(function(L){
   var rows=L.querySelectorAll('.lrow'), tot=0, done=0;
   rows.forEach(function(r){tot++; if(state[r.getAttribute('data-slug')])done++;});
   var bar=L.querySelector('.pbar i'); if(bar) bar.style.width=(tot?Math.round(done*100/tot):0)+'%';
   var n=L.querySelector('.pcount'); if(n) n.textContent=done+' من '+tot;
  });
  var all=document.querySelectorAll('.lrow'), d=0;
  all.forEach(function(r){if(state[r.getAttribute('data-slug')])d++;});
  var g=document.getElementById('gtot'); if(g) g.textContent=d+' من '+all.length;
 }
 document.addEventListener('change',function(e){
  var cb=e.target.closest('.lrow input'); if(!cb) return;
  var slug=cb.closest('.lrow').getAttribute('data-slug');
  if(cb.checked) state[slug]=1; else delete state[slug];
  save(); paint();
 });
 var r=document.getElementById('resetPath');
 if(r) r.addEventListener('click',function(){ state={}; save(); paint(); });
 paint();
 window.__engPathPaint=paint;
 document.addEventListener('engdx-progress',paint);
})();
</script>"""

def _lesson_href(slug):
    return "../" + slug + "/"

def _rows(level, known, by_slug):
    out = []
    for l in level["lessons"]:
        slug = l["slug"]
        off = slug not in known
        if off:
            title, sub = l["title"], l["sub"]
            pre = "متطلب سابق: " + "، ".join(by_slug.get(p, p) for p in l["pre"]) if l["pre"] else ""
            out.append(f'<div class="lrow off" data-slug="{esc(slug)}"><span class="box"></span><div class="ttl">'
                       f'<a href="../mechanics/">' + esc(title) + ' <span class="tag soon">قريبًا</span></a>'
                       f'<p>' + esc(sub) + '</p>' + (f'<div class="pre">{esc(pre)}</div>' if pre else '') +
                       '</div></div>')
        else:
            les = known[slug]
            pre = "متطلب سابق: " + "، ".join(by_slug.get(p, p) for p in l["pre"]) if l["pre"] else "مفيش متطلب"
            out.append(f'<div class="lrow" data-slug="{esc(slug)}"><span class="box"><input type="checkbox" aria-label="خلصت الدرس"></span>'
                       f'<div class="ttl"><a href="' + _lesson_href(slug) + '">' + esc(les["title"]) + '</a>'
                       f'<p>' + esc(l.get("why") or les.get("sub", "")) + '</p>'
                       f'<div class="pre">{esc(pre)} · {les.get("minutes", 8)} دقيقة</div></div></div>')
    return "".join(out)

def page(head, nav, footer, root, lessons):
    known = {l["slug"]: l for l in lessons}
    by_slug = {l["slug"]: l["title"] for l in lessons}
    for L in LEVELS:
        for l in L["lessons"]:
            if l.get("new"):
                by_slug[l["slug"]] = l["title"]
    blocks = []
    for L in LEVELS:
        blocks.append(
            f'<section class="lvl" id="l{L["n"]}"><h3>المستوى {L["n"]} · {esc(L["title"].split(":")[0])} '
            f'<span class="pcount" style="color:#7f90a4;font-size:13px;font-weight:400"></span></h3>'
            f'<p class="sub">{esc(L["sub"])}</p>'
            f'<div class="out"><b>بعد المستوى ده هتقدر:</b><ul>' + "".join(f'<li>{esc(x)}</li>' for x in L["outcome"]) + '</ul></div>'
            + _rows(L, known, by_slug) +
            f'<div class="pbar"><i></i></div>'
            f'<div class="chk"><b class="h">{esc(L["check"]["title"])}</b><p class="i">{esc(L["check"]["intro"])}</p><ul>'
            + "".join(f'<li>{esc(t)}</li>' for t in L["check"]["tasks"]) + '</ul></div></section>')
    st = stats()
    total = sum(s["total"] for s in st)
    body = f"""<main>
<section class="hero"><div class="wrap">
<span class="eyebrow"><i></i>مسار كامل · من الصفر للاحتراف</span>
<h1 class="big">ابدأ من الصفر، وخلّص محترف</h1>
<p class="lede">خمس مستويات بالترتيب: الأساسيات، الصيانة الدورية، الكهربا والإلكترونيات، الأعطال والتشخيص، والمستوى المهني. كل درس مكتوب قبله إنت محتاج تعرف إيه، وكل مستوى بيقفل باختبار عملي على عربية حقيقية.</p>
<div class="hero-actions"><a class="btn pri" href="#l1">ابدأ من المستوى الأول ←</a><a class="btn gho" href="../mechanics/">كل الدروس</a></div>
<div class="stats">
<div class="stat"><b>{total}</b><span>درس في المسار · على ٥ مستويات</span></div>
<div class="stat"><b>5</b><span>اختبارات عملية على عربية</span></div>
<div class="stat"><b id="gtot">0 من {total}</b><span>تقدمك · بيتحفظ على جهازك</span></div>
<div class="stat"><b>0</b><span>تسجيل · مفيش حساب ولا إيميل</span></div>
</div>
</div></section>
<section><div class="wrap">
<div class="authbox" id="authbox"></div>
<div class="sec-head"><div><div class="kicker">المسار</div><h2>الخمس مستويات</h2><p>متمشيش لمستوى قبل اللي قبله. الدرس اللي لسه مش مكتوب مكتوب عليه «قريبًا» وبيوديك على أقرب درس جاهز.</p></div>
<button class="reset" id="resetPath">تصفير التقدم</button></div>
{''.join(blocks)}
<div class="note-honest"><b>عن الأمانة:</b> المسار مبني على مبادئ الهندسة الميكانيكية والكهربائية، وأرقام القياس فيه هي أرقام حقيقية من المنظومات. أرقام العزم وضغوط الإطارات بتاعة عربيتك بالتحديد من كتالوجها. وأي حاجة في المحاكاة موديل محسوب، مش قراءة من عربية حقيقية، وده مكتوب في مكانه.</div>
</div></section>
</main>"""
    title = "ابدأ من الصفر للاحتراف — مسار ENG:Datrix"
    desc = "مسار تعليمي من الصفر للاحتراف في ميكانيكا السيارات: خمس مستويات، متطلبات قبل كل درس، اختبار عملي في آخر كل مستوى، وتقدم بيتحفظ على جهازك من غير تسجيل."
    mod = ('<script type="importmap">{"imports":{"three":"../assets/vendor/three.module.min.js"}}</script>'
           '<script type="module" src="../assets/path-sync.js?v=1"></script>')
    return (head(title, desc, root, "path") + nav("path", root) + STYLE + body + footer(root) + SCRIPT + mod)
