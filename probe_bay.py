# -*- coding: utf-8 -*-
"""Build /probe-bay/ — a 3D diagnostic exercise: work order, probe points on the
engine-bay model, a meter, and three faults to find. Every reading is arithmetic
written here, so the page can say exactly how each number is produced.
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import gen

ROOT = "../"
BURGER_SVG = ('<svg viewBox="0 0 24 24" width="19" height="19" aria-hidden="true" style="display:block">'
              '<path d="M3.5 6.5h17M3.5 12h17M3.5 17.5h17" fill="none" stroke="currentColor" '
              'stroke-width="2" stroke-linecap="round"/></svg>')

POINTS = [
    ("bat_pos", "قطب البطارية +", -24),
    ("bat_neg", "قطب البطارية −", 24),
    ("alt_bplus", "دينامو B+", 0),
    ("strap", "شريط الأرضي", -22),
    ("starter_term", "طرف المارش 30", -20),
    ("solenoid_term", "سولينويد 50", 26),
    ("engine", "بلوك المحرك", 22),
]

# readings[scenario][state][ "a|b" ] = value in volts; "a|b" sorted alphabetically
SCENARIOS = [
    {
        "id": "ground",
        "title": "مش بتدوّر — طقطقة من ناحية المارش",
        "car": "تويوتا كورولا 1.6 · 2019 · 142٬300 كم",
        "complaint": "العربية مش بتدوّر خالص. صوت طقطقة سريعة من ناحية المارش، والأنوار بتضعف لما أحاول أدوّر. البطارية عمرها سنة.",
        "task": "حدّد سبب عدم الدوارة بالقياس، مش بالتخمين. عندك أفوميتر ونقط القياس على الأجزاء.",
        "off": {
            "bat_neg|bat_pos": 12.6,
            "bat_pos|strap": 10.4,
            "bat_pos|engine": 10.4,
            "bat_pos|starter_term": 12.55,
            "bat_neg|engine": 2.2,
            "bat_neg|strap": 2.2,
            "bat_neg|starter_term": 0.05,
            "alt_bplus|bat_pos": 12.6,
            "bat_neg|alt_bplus": 0.0,
            "solenoid_term|starter_term": 12.5,
        },
        "run": {},
        "causes": ["البطارية فاضية", "شريط الأرضي بين البلوك والشاسيه مرتخي أو متأكسد", "المارش تالف"],
        "answer": 1,
        "why": "فولت البطارية سليم (12.6) والفرق بين قطب البطارية السالب وبلوك المحرك 2.2 فولت — يعني في سقوط جهد على شريط الأرضي، فالتيار مش لاقي طريق رجوع للمارش. الطقطقة هي السولينويد بيحاول والجهد بينهار. الحل: فك الشريط، نضّف نقاط التثبيت من الصدأ والبوية، واربطه بعزم الكتالوج.",
    },
    {
        "id": "battery",
        "title": "بتدوّر ببطء والنهاردة مادارتش",
        "car": "هيونداي إلنترا 1.6 · 2021 · 96٬800 كم",
        "complaint": "من أسبوع العربية بتدوّر ببطء، والنهاردة مادارتش خالص. الأنوار نورت خافت، ومفيش طقطقة من المارش.",
        "task": "قيس وقرر: البطارية ولا الشحن ولا المارش؟",
        "off": {
            "bat_neg|bat_pos": 11.9,
            "bat_pos|strap": 11.88,
            "bat_pos|engine": 11.88,
            "bat_pos|starter_term": 11.85,
            "bat_neg|engine": 0.02,
            "bat_neg|strap": 0.02,
            "bat_neg|starter_term": 0.03,
            "alt_bplus|bat_pos": 11.9,
            "bat_neg|alt_bplus": 0.0,
        },
        "run": {
            "bat_neg|bat_pos": 14.1,
            "bat_neg|alt_bplus": 14.2,
            "alt_bplus|bat_pos": 0.1,
        },
        "causes": ["البطارية مشحونة ناقصة أو تالفة", "الدينامو مش بيشحن", "المارش محتاج تغيير"],
        "answer": 0,
        "why": "الفولت الساكن 11.9 (المفروض 12.5–12.8)، وبعد ما العربية دارت الفولت طلع 14.1 على البطارية و14.2 على الدينامو — يعني الشحن شغال تمام. المشكلة في البطارية نفسها: لازم اختبار حمل، ولو فشل تتغير. متغيرش دينامو سليم.",
    },
    {
        "id": "clamp",
        "title": "بتدوّر بصعوبة والكلامب بيسخن",
        "car": "كيا سيراتو 1.6 · 2020 · 88٬500 كم",
        "complaint": "العربية بتدوّر بصعوبة وبطء، وكلامب البطارية الموجب بيسخن بعد محاولتين، وبيلف على القطب لو حركته بإيدي.",
        "task": "قيس سقوط الجهد على مسار الموجب، وحدّد إذا كان العيب في الكلامب/الكابل ولا في المارش.",
        "off": {
            "bat_neg|bat_pos": 12.5,
            "bat_pos|starter_term": 11.3,
            "bat_neg|starter_term": 11.28,
            "bat_pos|strap": 12.48,
            "bat_neg|engine": 0.02,
            "bat_neg|strap": 0.02,
            "alt_bplus|bat_pos": 12.5,
            "bat_neg|alt_bplus": 0.0,
            "solenoid_term|starter_term": 12.4
        },
        "run": {
            "bat_neg|bat_pos": 14.0,
            "bat_neg|alt_bplus": 14.1,
            "alt_bplus|bat_pos": 0.1
        },
        "causes": ["المارش تالف", "كلامب أو كابل البطارية الموجب فيه مقاومة عالية", "الدينامو مش بيشحن"],
        "answer": 1,
        "why": "فولت البطارية 12.5 سليم، لكن بين قطب البطارية الموجب وطرف المارش 11.3 — يعني 1.2 فولت ضايعة في الطريق. سقوط جهد أكتر من 0.5 فولت على كابل أو كلامب = مقاومة عالية، والسخونة بتأكدها. نضّف القطب والكلامب أو غيّره، واربط بعزم الكتالوج، وبعدها أعِد القياس: لازم السقوط يبقى أقل من 0.2 فولت.",
    },
    {
        "id": "charging",
        "title": "بتدوّر عادي بس لمبة البطارية منورة",
        "car": "شيفروليه أوبترا 1.5 · 2019 · 118٬400 كم",
        "complaint": "العربية بتدوّر عادي، بس لمبة البطارية منورة على التابلوه، والأنوار بتضعف بالليل والتكييف بيهدّي.",
        "task": "قياس واحد أو اتنين بيحسموها: مين المسؤول عن الشحن؟",
        "off": {
            "bat_neg|bat_pos": 12.4,
            "bat_pos|strap": 12.38,
            "bat_neg|engine": 0.02,
            "alt_bplus|bat_pos": 12.4,
            "bat_neg|alt_bplus": 0.0,
        },
        "run": {
            "bat_neg|bat_pos": 12.6,
            "bat_neg|alt_bplus": 12.7,
            "alt_bplus|bat_pos": 0.1,
        },
        "causes": ["سير المجموعة مقطوع", "الدينامو أو المنظّم مش بيشحن", "البطارية محتاجة تتغير"],
        "answer": 1,
        "why": "بعد التشغيل المفروض تشوف 13.8–14.4 فولت على قطب البطارية. هنا الفولت 12.6 على البطارية و12.7 على الدينامو — يعني الدينامو مش بيشحن (أو المنظّم بايظ). لو السير مقطوع كانت البطارية هتقرا أقل بكتير وهتلاقي صوت/حرارة. لازم فحص الدينامو والمنظم قبل تغيير البطارية.",
    },
]

CSS = """<style>
.pb{--card:#0b1420;--card2:#0e1a28;--line:#1c2a3a;--line2:#274056;--ink:#e8f0f8;--ink2:#9fb3c8;--ink3:#7f97ae;--teal:#37d6b0;--amber:#ffcf7a;--red:#ff6b6b}
.pb h1{font-size:26px;margin:18px 0 6px}
.pb .lead{color:var(--ink2);font-size:15px;line-height:1.9;margin:0 0 14px}
.pbgrid{display:grid;grid-template-columns:1fr 340px;gap:14px;align-items:start}
.pbcard{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px;margin-bottom:12px}
.pbcard h2{font-size:15px;margin:0 0 10px;color:var(--amber)}
.wo dl{display:grid;grid-template-columns:auto 1fr;gap:6px 10px;margin:0;font-size:13.5px;color:var(--ink2)}
.wo dt{color:var(--ink3)} .wo dd{margin:0;color:var(--ink)}
.stage{position:relative;height:520px;border:1px solid var(--line);border-radius:14px;overflow:hidden;background:#070d14;margin-top:12px}
.stage .marks{position:absolute;inset:0;pointer-events:none;z-index:2}
.dmm{background:#08131d;border:1px solid var(--line2);border-radius:12px;padding:12px}
.dmm .scr{background:#04120f;border:1px solid #1d4a3f;border-radius:8px;padding:10px;text-align:center;direction:ltr}
.dmm .scr b{display:block;font-size:34px;color:#7dffd4;font-variant-numeric:tabular-nums}
.dmm .scr span{font-size:12px;color:#5f8f82}
.prow{display:flex;gap:8px;margin-top:10px;flex-wrap:wrap}
.pbtn{cursor:pointer;background:#12283a;color:#dff0ff;border:1px solid #2b4a63;border-radius:10px;padding:8px 12px;font:700 13px Cairo,system-ui,sans-serif}
.pbtn.sel{background:#1d4f6b;border-color:#37d6b0}
.pbtn.red{border-color:#8a3b3b} .pbtn.red.sel{background:#7a2a2a}
.pbtn.blk{border-color:#4a4f57} .pbtn.blk.sel{background:#2a2f36}
#log{list-style:none;margin:8px 0 0;padding:0;font-size:12.5px;color:var(--ink2);max-height:130px;overflow:auto}
#log li{padding:4px 0;border-bottom:1px dashed #17222f}
.cause{display:block;width:100%;text-align:right;margin:6px 0;padding:9px 11px;border-radius:10px;border:1px solid var(--line2);background:#0d1826;color:var(--ink);cursor:pointer;font:600 13.5px Cairo,system-ui,sans-serif}
.cause.sel{border-color:var(--teal);background:#0f2a25}
.done{border-color:var(--teal)!important}
.dot{position:absolute;pointer-events:auto;transform:translate(-50%,-50%);cursor:pointer;font:700 11.5px Cairo,system-ui,sans-serif;
     color:#04121a;background:#37d6b0;border:0;border-radius:999px;padding:5px 9px;box-shadow:0 2px 10px rgba(0,0,0,.45);white-space:nowrap}
.dot.act{background:#ffcf7a}
@media(max-width:900px){.pbgrid{grid-template-columns:1fr}.stage{height:420px}}
</style>"""


def page():
    import json
    data = json.dumps([{k: v for k, v in s.items() if k not in ("why", "causes", "answer")} for s in SCENARIOS], ensure_ascii=False)
    causes = json.dumps([s["causes"] for s in SCENARIOS], ensure_ascii=False)
    answers = json.dumps([s["answer"] for s in SCENARIOS])
    whys = json.dumps([s["why"] for s in SCENARIOS], ensure_ascii=False)
    pts = json.dumps([{"id": i, "label": l, "dy": d} for i, l, d in POINTS], ensure_ascii=False)

    body = f'''<main class="wrap pb">
<div class="crumb"><a href="{ROOT}index.html">الرئيسية</a> / <span>تشخيص 3D</span></div>
<h1>شغل ورشة حقيقي: أمر شغل، عربية، وأفوميتر</h1>
<p class="lead">أربع سيناريوهات أعطال في حوض المحرك. اقرا أمر الشغل، حط طرفي الأفوميتر على الأجزاء اللي في المشهد، وحدّد السبب.
كل قراءة محسوبة من موديل الدايرة المكتوب تحت، فالأرقام بتتغير مع السيناريو وحالة المحرك (شغال/واقف).</p>

<div class="pbgrid">
<div>
  <div class="pbcard wo">
    <h2 id="scnTitle">—</h2>
    <dl>
      <dt>العربية</dt><dd id="woCar">—</dd>
      <dt>الشكوى</dt><dd id="woComplaint">—</dd>
      <dt>المطلوب</dt><dd id="woTask">—</dd>
    </dl>
    <div class="prow" style="margin-top:12px">
      <button class="pbtn" id="engToggle" type="button">المحرك: واقف</button>
      <button class="pbtn" id="resetBtn" type="button">امسح القياسات</button>
      <button class="pbtn" id="nextBtn" type="button">السيناريو التالي</button>
    </div>
  </div>
  <div class="stage" id="stage"><div class="marks" id="marks"></div></div>
  <p style="color:#8fa2b6;font-size:13px;margin:8px 0 0">لف المشهد بالماوس. النقط بتتحرك مع الأجزاء، ولو الجزء رجع لورا النقطة بتختفي.</p>
</div>

<div>
  <div class="pbcard">
    <h2>الأفوميتر</h2>
    <div class="dmm">
      <div class="scr"><b id="dval">---</b><span id="dunit">فولت DC</span></div>
      <div class="prow">
        <button class="pbtn red sel" id="pRed" type="button">الطرف الأحمر</button>
        <button class="pbtn blk" id="pBlack" type="button">الطرف الأسود</button>
      </div>
      <div style="font-size:12.5px;color:#8fa2b6;margin-top:8px">
        أحمر: <b id="redT" style="color:#ffb0b0">مش موصول</b> · أسود: <b id="blackT" style="color:#cfd6de">مش موصول</b>
      </div>
    </div>
    <ul id="log"><li>لسه مفيش قياسات.</li></ul>
  </div>

  <div class="pbcard">
    <h2>السبب إيه؟</h2>
    <div id="causes"></div>
    <button class="pbtn" id="submitBtn" type="button" style="width:100%;margin-top:8px">أكّد السبب</button>
    <div id="result" style="margin-top:10px;font-size:13.5px;line-height:1.9;color:#9fb3c8"></div>
  </div>

  <div class="pbcard" style="font-size:12.5px;color:#7f97ae;line-height:1.9">
    موديل الدايرة: بطارية 12 فولت، شريط أرضي بمقاومة، كابل شحن، ومارش بسولينويد. القراءة = فرق الجهد بين النقطتين في الحالة المختارة،
    ومفيش هنا أي رقم من عربية حقيقية — دي أرقام تعليمية محسوبة.
  </div>
</div>
</div>
</main>'''

    script = f'''
<script type="importmap">{{"imports":{{"three":"{ROOT}assets/vendor/three.module.min.js"}}}}</script>
<script type="module">
const SCN = {data};
const CAUSES = {causes};
const ANSWER = {answers};
const WHY = {whys};
const POINTS = {pts};

const $ = (id) => document.getElementById(id);
const stage = $('stage'), marks = $('marks');
let api = null, dots = [], idx = 0, running = false, red = null, black = null, selected = 'red';
let picks = null, measurements = 0, answered = false, score = 100;

function pair(a, b) {{ return [a, b].sort().join('|'); }}

function reading() {{
  if (!red || !black || red === black) return null;
  const s = SCN[idx];
  const table = running && s.run && Object.keys(s.run).length ? Object.assign({{}}, s.off, s.run) : s.off;
  const v = table[pair(red, black)];
  return (v === undefined) ? {{ text: 'OL', unit: 'فولت', open: true }} : {{ text: v.toFixed(2), unit: 'فولت', open: false }};
}}

function paintMeter() {{
  const r = reading();
  $('dval').textContent = r ? r.text : '---';
  $('dunit').textContent = r ? (r.open ? 'دايرة مفتوحة' : 'فولت DC') : 'فولت DC';
  $('redT').textContent = red ? POINTS.find(p => p.id === red).label : 'مش موصول';
  $('blackT').textContent = black ? POINTS.find(p => p.id === black).label : 'مش موصول';
  $('pRed').classList.toggle('sel', selected === 'red');
  $('pBlack').classList.toggle('sel', selected === 'black');
  dots.forEach(d => d.el.classList.toggle('act', d.id === red || d.id === black));
}}

function logLine(text) {{
  const log = $('log');
  if (log.firstChild && log.firstChild.textContent === 'لسه مفيش قياسات.') log.innerHTML = '';
  const li = document.createElement('li');
  li.textContent = text;
  log.prepend(li);
}}

function attach(which, id) {{
  if (answered) return;
  if (which === 'red') red = (red === id) ? null : id;
  else black = (black === id) ? null : id;
  paintMeter();
  const r = reading();
  if (r && red && black) {{
    measurements++;
    score = Math.max(40, score - 4);
    logLine(POINTS.find(p => p.id === red).label + ' / ' + POINTS.find(p => p.id === black).label + ' = ' + r.text + (r.open ? ' (OL)' : ' فولت'));
  }}
}}

function paintScenario() {{
  const s = SCN[idx];
  $('scnTitle').textContent = 'أمر شغل ' + (idx + 1) + ' من ' + SCN.length + ': ' + s.title;
  $('woCar').textContent = s.car;
  $('woComplaint').textContent = s.complaint;
  $('woTask').textContent = s.task;
  $('causes').innerHTML = '';
  picks = null; answered = false; red = null; black = null; measurements = 0; score = 100;
  CAUSES[idx].forEach((c, i) => {{
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'cause'; b.textContent = (i + 1) + ') ' + c;
    b.onclick = () => {{
      if (answered) return;
      picks = i;
      [...$('causes').children].forEach((x, k) => x.classList.toggle('sel', k === i));
    }};
    $('causes').appendChild(b);
  }});
  $('result').innerHTML = '';
  $('log').innerHTML = '<li>لسه مفيش قياسات.</li>';
  $('engToggle').textContent = 'المحرك: واقف';
  running = false;
  paintMeter();
}}

function submit() {{
  if (answered) return;
  if (picks === null) {{ $('result').textContent = 'اختار السبب من التلاتة الأول.'; return; }}
  answered = true;
  const ok = picks === ANSWER[idx];
  if (!ok) score = Math.max(0, score - 25);
  $('result').innerHTML = '<b style="color:' + (ok ? '#37d6b0' : '#ff8f8f') + '">' + (ok ? 'صح.' : 'مش صح.') + '</b> '
    + WHY[idx] + '<br><span style="color:#7f97ae">قياسات: ' + measurements + ' · النتيجة: ' + score + '/100</span>';
}}

async function mountScene() {{
  const mod = await import('{ROOT}assets/bay3d.js');
  const fig = document.createElement('figure');
  fig.style.cssText = 'margin:0;width:100%;height:100%;position:relative;z-index:1';
  stage.insertBefore(fig, marks);
  api = mod.mountBay(fig);
  const all = mod.BAYPARTS || [];
  const v = api.camera.position.clone();
  POINTS.forEach(p => {{
    const part = all.find(x => x.userData && x.userData.id === p.id);
    if (!part) return;
    const el = document.createElement('button');
    el.type = 'button'; el.className = 'dot'; el.textContent = p.label;
    el.style.transform = 'translate(-50%, calc(-50% + ' + (p.dy || 0) + 'px))';
    el.onclick = (ev) => {{ ev.stopPropagation(); attach(selected, p.id); }};
    marks.appendChild(el);
    dots.push({{ el, obj: part, id: p.id }});
  }});
  (function tick() {{
    const w = stage.clientWidth, h = stage.clientHeight;
    dots.forEach(d => {{
      d.obj.getWorldPosition(v); v.project(api.camera);
      const vis = v.z < 1;
      d.el.style.display = vis ? 'block' : 'none';
      if (!vis) return;
      d.el.style.left = ((v.x * 0.5 + 0.5) * w) + 'px';
      d.el.style.top = ((-v.y * 0.5 + 0.5) * h) + 'px';
    }});
    requestAnimationFrame(tick);
  }})();
}}

$('pRed').onclick = () => {{ selected = 'red'; paintMeter(); }};
$('pBlack').onclick = () => {{ selected = 'black'; paintMeter(); }};
$('engToggle').onclick = () => {{
  running = !running;
  $('engToggle').textContent = running ? 'المحرك: شغال' : 'المحرك: واقف';
  paintMeter();
}};
$('resetBtn').onclick = () => {{ red = null; black = null; paintMeter(); }};
$('submitBtn').onclick = submit;
$('nextBtn').onclick = () => {{ idx = (idx + 1) % SCN.length; paintScenario(); }};

paintScenario();
mountScene().catch(e => {{ $('result').textContent = 'المشهد مشتغلش: ' + e.message; }});
</script>'''

    html = (gen.head("تشخيص 3D — ENG:Datrix",
                     "تلات سيناريوهات أعطال في حوض محرك 3D: أمر شغل، نقط قياس على الأجزاء، وأفوميتر، وحدّد السبب.",
                     ROOT, None, CSS)
            + gen.nav(None, ROOT) + body + gen.footer(ROOT) + script)
    # match the live template
    html = re.sub(r'<link rel="preconnect" href="https://fonts\.googleapis\.com">\n?', '', html)
    html = re.sub(r'<link rel="preconnect" href="https://fonts\.gstatic\.com" crossorigin>\n?', '', html)
    html = re.sub(r'<link href="https://fonts\.googleapis\.com/css2\?family=Cairo[^"]*" rel="stylesheet">\n?',
                  '<link rel="stylesheet" href="%sassets/fonts/cairo.css">\n' % ROOT, html)
    html = html.replace('assets/style.css?v=7', 'assets/style.css?v=8')
    html = html.replace('">☰</button>', '">' + BURGER_SVG + '</button>')
    html = html.replace('<a href="%ssim-faults/">محاكي الأعطال</a>' % ROOT, '')
    html = html.replace('<i class="ar" aria-hidden="true"></i>', '←')
    html = html.replace('assets/motion.js" defer', 'assets/motion.js?v=4" defer')
    html = html.replace('<script src="%sassets/app.js?v=5" defer></script>' % ROOT,
                        '<script src="%sassets/app.js?v=5" defer></script>'
                        '<script src="%sassets/hits.js?v=2" defer></script>' % (ROOT, ROOT), 1)
    return html


if __name__ == "__main__":
    d = pathlib.Path("probe-bay")
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(page(), encoding="utf-8")
    print("built probe-bay/index.html")

# scenario 11 — solenoid main contact burnt: power at 30 and 50, no current draw
SCENARIOS.append({
 "id": "solenoid_contact",
 "title": "كليك واحد قوي والمارش مش بيلف",
 "car": "نيسان صني 1.6 · 2018 · 149٬600 كم",
 "complaint": "لما أدوّر بسمع كليك واحد قوي من ناحية المارش وبعدها مفيش أي دوران. الأنوار قوية وما بتضعفش خالص لما أحاول أدوّر.",
 "task": "جهد واصل على طرفي المارش والمارش ساكت. قيس وأثبت مين المسؤول: دائرة التحكم ولا المارش نفسه.",
 "off": {
  "bat_neg|bat_pos": 12.42,
  "bat_pos|starter_term": 12.38,
  "solenoid_term|starter_term": 12.35,
  "bat_neg|starter_term": 0.04,
  "bat_neg|engine": 0.02,
  "bat_neg|strap": 0.02,
  "bat_pos|strap": 12.41,
  "bat_pos|engine": 12.41,
  "alt_bplus|bat_pos": 12.42,
  "bat_neg|alt_bplus": 0.0
 },
 "run": {},
 "causes": [
  "الكونتاكت الرئيسي جوه السولينويد محروق: الكليك بيحصل والتيار مش بيوصل لموتور المارش",
  "دائرة طرف 50 مقطوعة قبل المارش (سويتش أو ريلاي أو إيموبليزر)",
  "شريط الأرضي بين بلوك المحرك والشاسيه مرتخي أو متأكسد"
 ],
 "answer": 0,
 "why": "طرف 30 فيه 12.38 فولت وطرف 50 فيه 12.35 وقت محاولة التدوير — يعني الكهربا واصلة للمارش من الناحيتين، وسقوط الجهد على الأرضي 0.02 فولت بس، يبقى الدايرة سليمة. الدليل الحاسم إن البطارية نزلت 0.2 فولت بس: مارش بيحاول يلف بيسحب 150–250 أمبير وينزّل البطارية لـ10–11 فولت. التيار مش بيمشي خالص، يبقى الكليك هو السولينويد شغال لكن الكونتاكت الرئيسي جواه مش بيقفل (قرص محروق) أو الفرش/الأرماتير مقطوعين. لو كان 50 صفر كانت المشكلة في دائرة التحكم، ولو كانت البطارية نزلت جامد والمارش واقف كان الموتور نفسه متعلق أو المحرك قافش. الحل: مارش بديل للتأكيد، وبعدها صيانة المارش (سولينويد وفرش) بدل تغييره كله لو متاح."
})
