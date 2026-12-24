# -*- coding: utf-8 -*-
"""Build /underbody/ — 3D underbody explorer: click a part, read what it does, how it
fails, and what to measure. Values shown are teaching ranges; the page says so.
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

CSS = """<style>
.ub h1{font-size:26px;margin:18px 0 6px}
.ub .lead{color:var(--ink2);font-size:15px;line-height:1.9;margin:0 0 14px}
.ubgrid{display:grid;grid-template-columns:1fr 360px;gap:14px;align-items:start}
.ubcard{background:#0b1420;border:1px solid #1c2a3a;border-radius:14px;padding:14px;margin-bottom:12px}
.ubcard h2{font-size:15px;margin:0 0 10px;color:#ffcf7a}
.stage{position:relative;height:560px;border:1px solid #1c2a3a;border-radius:14px;overflow:hidden;background:#070d14}
#info b{display:block;font-size:16px;color:#e8f0f8;margin-bottom:2px}
#info .en{display:block;font-size:12.5px;color:#7f97ae;margin-bottom:10px}
#info dl{display:grid;grid-template-columns:auto 1fr;gap:6px 10px;margin:0;font-size:13.5px;color:#9fb3c8}
#info dt{color:#7f97ae} #info dd{margin:0;color:#e8f0f8}
.plist{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
.plist button{cursor:pointer;background:#12283a;color:#dff0ff;border:1px solid #2b4a63;border-radius:999px;padding:6px 10px;font:600 12.5px Cairo,system-ui,sans-serif}
.plist button:hover{background:#1d4f6b}
.warn{font-size:12.5px;color:#ffcf7a;line-height:1.9;margin-top:8px}
@media(max-width:900px){.ubgrid{grid-template-columns:1fr}.stage{height:440px}}
</style>"""


def page():
    body = f'''<main class="wrap ub">
<div class="crumb"><a href="{ROOT}index.html">الرئيسية</a> / <span>تحت العربية</span></div>
<h1>تحت العربية: كل قطعة بتعمل إيه وبتتلف إزاي</h1>
<p class="lead">مجسم 3D لتحت العربية: شاسيه، مقصات، مساعدين، فرامل، عادم، تانك بنزين، وجسر خلفي.
دوس على أي قطعة وهيطلع لك وظيفتها، علامات تلفها، واللي تقيسه عليها. الأرقام اللي في «اللي تقيسه» نطاقات تعليمية —
الرقم النهائي من كتالوج عربيتك.</p>
<div class="ubgrid">
  <div>
    <div class="stage" id="stage"></div>
    <p style="color:#8fa2b6;font-size:13px;margin:8px 0 0">لف المجسم بالماوس (من تحت لفوق)، ودوس على القطعة. أسماء القطع كلها تحت في القايمة لو حبيت توصلها بسرعة.</p>
  </div>
  <div>
    <div class="ubcard" id="info">
      <h2>القطعة</h2>
      <div id="infoBody" style="font-size:13.5px;color:#8fa2b6;line-height:1.9">دوس على أي قطعة في المجسم أو من القايمة تحت.</div>
    </div>
    <div class="ubcard">
      <h2>القطع</h2>
      <div class="plist" id="plist"></div>
      <div class="warn">الأرقام والنطاقات هنا للتعليم والتدريب. قيم الضبط النهائية دايمًا من كتالوج الصانع للموديل والسنة.</div>
    </div>
  </div>
</div>
</main>'''

    script = f'''
<script type="importmap">{{"imports":{{"three":"{ROOT}assets/vendor/three.module.min.js"}}}}</script>
<script type="module">
const stage = document.getElementById('stage');
const infoBody = document.getElementById('infoBody');
const plist = document.getElementById('plist');

function show(u) {{
  infoBody.innerHTML = '<b>' + (u.ar || '') + '</b><span class="en">' + (u.en || '') + '</span>'
    + '<dl><dt>وظيفتها</dt><dd>' + (u.fn || '—') + '</dd>'
    + '<dt>علامات التلف</dt><dd>' + (u.wear || '—') + '</dd>'
    + '<dt>اللي تقيسه</dt><dd>' + (u.check || '—') + '</dd></dl>';
}}

(async () => {{
  const mod = await import('{ROOT}assets/underbody3d.js');
  const api = mod.mountUnderbody(stage);
  stage.addEventListener('undpick', (e) => show(e.detail));
  const seen = new Set();
  (mod.UNDPARTS || []).forEach(p => {{
    const u = p.userData;
    if (!u || !u.id || seen.has(u.id) || !u.ar) return;
    seen.add(u.id);
    const b = document.createElement('button');
    b.type = 'button'; b.textContent = u.ar;
    b.onclick = () => show(u);
    plist.appendChild(b);
  }});
}})().catch(e => {{ infoBody.textContent = 'المجسم مشتغلش: ' + e.message; }});
</script>'''

    html = (gen.head("تحت العربية — ENG:Datrix",
                     "مجسم 3D لتحت العربية: كل قطعة وظيفتها وعلامات تلفها واللي تقيسه عليها.",
                     ROOT, None, CSS)
            + gen.nav(None, ROOT) + body + gen.footer(ROOT) + script)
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
    d = pathlib.Path("underbody")
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(page(), encoding="utf-8")
    print("built underbody/index.html")
