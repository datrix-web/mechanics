// A phone WebView without WebGL used to leave this page dead: three's renderer throws when it
// cannot get a context, and every control below that line dies with it, so the canvas stayed
// empty and the part list never got built. This module keeps the exercise alive on those
// devices: a still drawing of the car, the same part descriptions, and a pointer to the
// browser when the page is open inside Facebook or Instagram.

const CORE = ['engine', 'gearbox', 'clutch', 'battery', 'radiator', 'ecu', 'exhaust', 'tank', 'brakes', 'susp', 'steering', 'interior'];

const IN_APP = /FBAN|FBAV|FB_IAB|FB4A|Instagram|Messenger|musical_ly|BytedanceWebview|Line\//i;

export function inAppNotice() {
  if (!IN_APP.test(navigator.userAgent)) return;
  const wrap = document.querySelector('.simwrap');
  if (!wrap || document.getElementById('ianote')) return;
  const n = document.createElement('div');
  n.className = 'ianote';
  n.id = 'ianote';
  n.innerHTML = '<b>إنت فاتح الصفحة من جوه فيسبوك</b>'
    + '<span>المجسم 3D بيشتغل أحسن في المتصفح العادي. دوس على النقط الثلاثة اللي فوق واختار «افتح في المتصفح»، أو كمّل من الرسمة الثابتة تحت.</span>';
  wrap.insertBefore(n, wrap.firstChild);
}

export function flatSim(PART_INFO) {
  const wrap = document.querySelector('.simwrap');
  if (!wrap) return;
  const hide = sel => { const e = document.querySelector(sel); if (e) e.style.display = 'none'; };
  ['#mksel', '.modelbar', '#types', '.simbot', '.legend', '#tapshint', '#shapebadge', '#bodyload', '.plabels'].forEach(hide);
  const cv = document.getElementById('c3d');
  if (cv) cv.style.display = 'none';

  const sub = document.querySelector('.wrap.lesson .sub');
  if (sub) sub.textContent = 'المتصفح ده مش بيعرض المجسم ثلاثي الأبعاد، فالصفحة بتحولك لرسمة ثابتة لنفس العربية. دوس على أي قطعة من القايمة تحت وتقرا اسمها ووظيفتها.';

  const note = document.createElement('div');
  note.className = 'flatnote';
  note.innerHTML = '<b>المتصفح ده مش بيدعم WebGL</b>'
    + '<span>المجسم ثلاثي الأبعاد مش هيشتغل هنا. دي رسمة ثابتة لنفس العربية، وتقدر تقرا وظيفة أي قطعة من القايمة تحت.</span>';
  const box = document.querySelector('.canvasbox');
  if (box) box.parentNode.insertBefore(note, box);

  if (box) {
    box.style.lineHeight = '0';
    box.innerHTML = '<img class="flatcar" src="../assets/car-side.svg" alt="رسم جانبي للعربية" width="300" height="140">';
    box.style.minHeight = '0';
  }

  const list = document.getElementById('plist');
  const panel = document.getElementById('pc');
  const keys = CORE.filter(k => PART_INFO[k]);
  if (list) {
    list.innerHTML = keys.map(k => '<button type="button" data-flat="' + k + '">' + PART_INFO[k].ar + '</button>').join('');
  }
  const open = k => {
    const p = PART_INFO[k];
    if (!p || !panel) return;
    document.getElementById('pcn').textContent = p.ar;
    document.getElementById('pce').textContent = p.en || '';
    document.getElementById('pcd').textContent = p.d || '';
    const link = document.getElementById('pcl');
    if (link) link.style.display = 'none';
    panel.classList.add('show');
  };
  if (list) list.addEventListener('click', ev => {
    const b = ev.target.closest('button[data-flat]');
    if (b) open(b.getAttribute('data-flat'));
  });
  const x = document.getElementById('pcx');
  if (x) x.onclick = () => panel.classList.remove('show');
}
