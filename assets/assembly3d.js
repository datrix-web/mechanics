// 3D exploded assemblies for ENG:Datrix lessons and repair references.
// One shared viewer: rotatable, zoomable, parts labelled in Arabic, the part you
// click highlighted in colour, and torque values called out on the fasteners.
// Every spec below is a teaching model built from the real part layout and the
// maker-typical torque bands; the page says so next to the figure.
import * as THREE from './vendor/three.module.min.js';
import { OrbitControls } from './vendor/OrbitControls.js';

const STEEL = 0x8d99a6, ALLOY = 0x6f7d8c, DARK = 0x2a3a4c, COPPER = 0xc07a3a, HOT = 0xb4482f;

function box(w, h, d, color, opts = {}) {
  return { type: 'box', size: [w, h, d], color, ...opts };
}
function cyl(r, h, color, opts = {}) {
  return { type: 'cyl', size: [r, h], color, ...opts };
}

export const SPECS = {
  engine_cut: {
    title: 'المحرك مفكوك: الوش، الأسطوانات، البستم، البيل، والكرنك',
    note: 'نموذج تعليمي مبني على ترتيب أجزاء المحرك الحقيقي. العزم المكتوب على المسامير هو المدى الشائع في محركات 1.4–1.6 لتر، وليس رقم مصنع عربيتك.',
    parts: [
      { id: 'block', label: 'البلوك', en: 'Cylinder block', geo: box(3.2, 1.9, 1.7, DARK), pos: [0, 0, 0], explode: [0, 0, 0] },
      { id: 'head', label: 'وش السلندر', en: 'Cylinder head', geo: box(3.3, 0.5, 1.8, ALLOY), pos: [0, 1.25, 0], explode: [0, 1.6, 0], torque: 'مسامير الوش: 45 N·m ثم زاوية 90° على مرحلتين' },
      { id: 'cam', label: 'غطا الكامات', en: 'Cam cover', geo: box(3.0, 0.35, 1.6, 0x3f4d5c), pos: [0, 1.72, 0], explode: [0, 3.0, 0], torque: 'مسامير الغطا: 10 N·m بالترتيب المتقاطع' },
      { id: 'camshaft', label: 'عمود الكامات', en: 'Camshaft', geo: cyl(0.11, 2.9, STEEL), rot: [0, 0, Math.PI / 2], pos: [0, 1.02, 0], explode: [0, 2.4, 0] },
      { id: 'piston1', label: 'بستم 1', en: 'Piston 1', geo: cyl(0.3, 0.45, 0xd8dee6), pos: [-1.05, 0.55, 0], explode: [-1.4, 0.9, 0], torque: 'مسمار البيل: 30 N·m ثم 90°' },
      { id: 'piston2', label: 'بستم 2', en: 'Piston 2', geo: cyl(0.3, 0.45, 0xd8dee6), pos: [-0.35, 0.55, 0], explode: [-0.45, 0.9, 0] },
      { id: 'piston3', label: 'بستم 3', en: 'Piston 3', geo: cyl(0.3, 0.45, 0xd8dee6), pos: [0.35, 0.55, 0], explode: [0.45, 0.9, 0] },
      { id: 'piston4', label: 'بستم 4', en: 'Piston 4', geo: cyl(0.3, 0.45, 0xd8dee6), pos: [1.05, 0.55, 0], explode: [1.4, 0.9, 0] },
      { id: 'crank', label: 'عمود الكرنك', en: 'Crankshaft', geo: cyl(0.14, 3.0, COPPER), rot: [0, 0, Math.PI / 2], pos: [0, -0.55, 0], explode: [0, -1.5, 0], torque: 'مسامير الكرنك: 55 N·m ثم 90°' },
      { id: 'pan', label: 'حوض الزيت', en: 'Oil pan', geo: box(2.9, 0.4, 1.5, 0x35424f), pos: [0, -0.95, 0], explode: [0, -2.6, 0], torque: 'طبة الزيت: 25 N·m (بوردة جديدة كل مرة)' },
      { id: 'flywheel', label: 'الحدافة', en: 'Flywheel', geo: cyl(0.62, 0.12, STEEL), rot: [0, 0, Math.PI / 2], pos: [-1.75, -0.55, 0], explode: [-1.8, -0.4, 0], torque: 'مسامير الحدافة: 60 N·m + زاوية' },
      { id: 'plug', label: 'بوجيه', en: 'Spark plug', geo: cyl(0.06, 0.28, 0xe8e2d0), pos: [1.05, 1.12, 0.55], explode: [1.1, 2.1, 0.8], torque: 'البوجيه: 25 N·m (بلوك ألومنيوم — متشدّش زيادة)' },
    ],
  },

  powertrain: {
    title: 'مسار الحركة مفكوك: محرك ← دبرياج ← فتيس ← كردان ← فرق',
    note: 'الترتيب هو ترتيب السيارات الخلفية الدفع الحقيقي. المقاسات تقريبية للنسب فقط.',
    parts: [
      { id: 'engine', label: 'المحرك', en: 'Engine', geo: box(1.6, 1.3, 1.4, DARK), pos: [-2.6, 0, 0], explode: [-1.4, 0, 0] },
      { id: 'clutch', label: 'الدبرياج', en: 'Clutch', geo: cyl(0.5, 0.22, STEEL), rot: [0, 0, Math.PI / 2], pos: [-1.6, 0, 0], explode: [-0.7, 0, 0], torque: 'مسامير الدبرياج: 25 N·m بالتبادل' },
      { id: 'gearbox', label: 'الفتيس', en: 'Gearbox', geo: box(1.5, 0.8, 0.9, ALLOY), pos: [-0.6, 0, 0], explode: [0, 0, 0] },
      { id: 'shaft', label: 'عمود الكردان', en: 'Driveshaft', geo: cyl(0.09, 2.2, STEEL), rot: [0, 0, Math.PI / 2], pos: [1.1, -0.1, 0], explode: [0, 0.9, 0] },
      { id: 'diff', label: 'الفرق', en: 'Differential', geo: box(0.9, 0.7, 0.8, ALLOY), pos: [2.6, -0.15, 0], explode: [1.0, 0, 0], torque: 'طبة الفرق: 30 N·m' },
      { id: 'axleL', label: 'عمود عجل شمال', en: 'Half shaft', geo: cyl(0.07, 0.9, STEEL), rot: [0, 0, Math.PI / 2], pos: [2.6, -0.15, -0.85], explode: [0, 0, -1.2] },
      { id: 'axleR', label: 'عمود عجل يمين', en: 'Half shaft', geo: cyl(0.07, 0.9, STEEL), rot: [0, 0, Math.PI / 2], pos: [2.6, -0.15, 0.85], explode: [0, 0, 1.2] },
    ],
  },

  cooling: {
    title: 'دورة التبريد مفكوكة: المحرك ← ثرموستات ← رادياتير ← مضخة',
    note: 'الترتيب والوظائف حقيقية. أرقام الضغط والحرارة على القطع هي المدى الشائع في عربية ركوب.',
    parts: [
      { id: 'engine', label: 'المحرك (قناة المياه)', en: 'Water jacket', geo: box(1.8, 1.4, 1.2, DARK), pos: [0, 0, 0], explode: [0, 0, 0] },
      { id: 'stat', label: 'الثرموستات', en: 'Thermostat', geo: cyl(0.28, 0.3, COPPER), pos: [1.3, 0.3, 0], explode: [1.4, 0, 0], torque: 'بيت الثرموستات: 20 N·m' },
      { id: 'rad', label: 'الرادياتير', en: 'Radiator', geo: box(0.35, 1.5, 2.0, ALLOY), pos: [2.6, 0, 0], explode: [2.0, 0, 0], torque: 'خراطيم الرادياتير: 5 N·m (كلبسات)' },
      { id: 'pump', label: 'مضخة المياه', en: 'Water pump', geo: cyl(0.3, 0.35, STEEL), rot: [0, 0, Math.PI / 2], pos: [-1.2, 0.2, 0], explode: [-1.3, 0, 0], torque: 'مسامير المضخة: 25 N·m' },
      { id: 'fan', label: 'المروحة', en: 'Fan', geo: cyl(0.55, 0.12, 0x3f4d5c), rot: [0, 0, Math.PI / 2], pos: [2.15, 0, 0], explode: [1.2, 0, 0] },
      { id: 'cap', label: 'غطا الضغط', en: 'Pressure cap', geo: cyl(0.18, 0.16, HOT), pos: [2.6, 0.9, 0], explode: [0.6, 1.2, 0], torque: '1.0 bar (14.5 psi) — بيفتح عندها' },
    ],
  },
};

const CSS = `
.asm3d{margin:18px 0;scroll-margin-top:90px;border:1px solid #1b2a3d;border-radius:16px;background:#070c13;overflow:hidden}
.asm3d .stage{position:relative;height:380px;cursor:grab}
.asm3d .stage:active{cursor:grabbing}
.asm3d canvas{display:block;width:100%;height:100%}
.asm3d .lbl{position:absolute;max-width:42%;overflow:hidden;text-overflow:ellipsis;transform:translate(-50%,-50%);pointer-events:none;font-size:12px;color:#cfe0ef;background:rgba(6,12,20,.82);border:1px solid #22364a;border-radius:8px;padding:2px 7px;white-space:nowrap}
.asm3d .lbl b{color:#7fd7c4;font-weight:600}
.asm3d .bar{display:flex;gap:12px;align-items:center;padding:10px 14px;border-top:1px solid #101d2b;background:#080d15;flex-wrap:wrap}
.asm3d .bar label{font-size:12.5px;color:#9fb3c8}
.asm3d input[type=range]{flex:1 1 160px;accent-color:#37d6b0}
.asm3d .btn{border:1px solid #24384f;background:#0b1420;color:#c9d6e4;border-radius:9px;padding:5px 11px;font:inherit;font-size:12.5px;cursor:pointer}
.asm3d .btn:hover{border-color:#37d6b0}
.asm3d .info{padding:0 14px 12px;font-size:13px;color:#9fb3c8;line-height:1.9;min-height:0}
.asm3d .info b{color:#ffd479}
.asm3d figcaption{font-size:12.5px;color:#7f90a4;padding:0 14px 12px;line-height:1.8}
@media(max-width:700px){.asm3d .stage{height:300px}}
`;

let cssDone = false;
function injectCSS() {
  if (cssDone) return;
  const s = document.createElement('style');
  s.textContent = CSS;
  document.head.appendChild(s);
  cssDone = true;
}

function makeMesh(p) {
  let g;
  if (p.geo.type === 'box') g = new THREE.BoxGeometry(...p.geo.size);
  else g = new THREE.CylinderGeometry(p.geo.size[0], p.geo.size[0], p.geo.size[1], 28);
  const m = new THREE.MeshStandardMaterial({ color: p.geo.color, metalness: 0.55, roughness: 0.42 });
  const mesh = new THREE.Mesh(g, m);
  mesh.userData.base = p.geo.color;
  mesh.userData.spec = p;
  return mesh;
}

export function mount(el) {
  injectCSS();
  const key = el.getAttribute('data-spec');
  const spec = SPECS[key];
  if (!spec) return;
  const stage = document.createElement('div');
  stage.className = 'stage';
  const bar = document.createElement('div');
  bar.className = 'bar';
  bar.innerHTML = '<label>الفك: <b class="pc">0%</b></label>' +
    '<input type="range" min="0" max="100" value="0" aria-label="نسبة فك القطع">' +
    '<button class="btn" data-act="reset">رجّع زي ما كان</button>' +
    '<button class="btn" data-act="spin">لف تلقائي</button>';
  const info = document.createElement('div');
  info.className = 'info';
  info.innerHTML = '<b>دوس على أي قطعة</b> تشوف اسمها وقيمة العزم بتاعها. اسحب لتدوير، وعجلة الماوس للتقريب.';
  el.appendChild(stage);
  el.appendChild(bar);
  el.appendChild(info);
  if (spec.note) {
    const cap = document.createElement('figcaption');
    cap.textContent = spec.note;
    el.appendChild(cap);
  }

  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0x070c13);
  const camera = new THREE.PerspectiveCamera(42, 1, 0.1, 200);
  camera.position.set(4.6, 3.4, 6.4);
  const renderer = new THREE.WebGLRenderer({ antialias: true });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  stage.appendChild(renderer.domElement);
  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true;
  controls.dampingFactor = 0.08;
  controls.minDistance = 2.5;
  controls.maxDistance = 18;
  controls.target.set(0, 0.2, 0);

  scene.add(new THREE.HemisphereLight(0xbfd8ff, 0x0a1018, 1.15));
  const key1 = new THREE.DirectionalLight(0xffffff, 1.5); key1.position.set(5, 8, 6); scene.add(key1);
  const key2 = new THREE.DirectionalLight(0x6fd8ff, 0.7); key2.position.set(-6, 3, -4); scene.add(key2);
  const grid = new THREE.GridHelper(14, 14, 0x14263a, 0x0e1a26);
  grid.position.y = -2.4; scene.add(grid);

  const meshes = [];
  spec.parts.forEach((p) => {
    const mesh = makeMesh(p);
    mesh.position.set(...p.pos);
    if (p.rot) mesh.rotation.set(...p.rot);
    mesh.userData.home = new THREE.Vector3(...p.pos);
    mesh.userData.explode = new THREE.Vector3(...(p.explode || [0, 0, 0]));
    scene.add(mesh);
    meshes.push(mesh);
  });

  // labels
  const labels = spec.parts.map((p) => {
    const d = document.createElement('div');
    d.className = 'lbl';
    d.textContent = p.label;
    d.style.display = 'none';
    stage.appendChild(d);
    return d;
  });

  let explode = 0, spin = false, hovered = null, picked = null;
  const ray = new THREE.Raycaster();
  const ndc = new THREE.Vector2();

  function setColors() {
    meshes.forEach((m) => {
      const on = m === picked ? 'pick' : (m === hovered ? 'hover' : null);
      if (on === 'pick') m.material.color.setHex(0xffd479);
      else if (on === 'hover') m.material.color.setHex(0x37d6b0);
      else m.material.color.setHex(m.userData.base);
      m.material.emissive = new THREE.Color(on === 'pick' ? 0x4a3400 : (on === 'hover' ? 0x0b2a24 : 0x000000));
    });
  }

  function pick(ev) {
    const r = renderer.domElement.getBoundingClientRect();
    ndc.x = ((ev.clientX - r.left) / r.width) * 2 - 1;
    ndc.y = -((ev.clientY - r.top) / r.height) * 2 + 1;
    ray.setFromCamera(ndc, camera);
    const hits = ray.intersectObjects(meshes, false);
    return hits.length ? hits[0].object : null;
  }

  renderer.domElement.addEventListener('pointermove', (ev) => {
    const h = pick(ev);
    if (h !== hovered) { hovered = h; setColors(); }
    renderer.domElement.style.cursor = h ? 'pointer' : 'grab';
  });
  renderer.domElement.addEventListener('pointerdown', (ev) => {
    const h = pick(ev);
    if (!h) return;
    picked = (picked === h) ? null : h;
    setColors();
    if (picked) {
      const p = picked.userData.spec;
      info.innerHTML = '<b>' + p.label + '</b> · ' + (p.en || '') +
        (p.torque ? '<br>عزم الربط: ' + p.torque : '<br>مفيش عزم ربط خاص بالقطعة دي لوحدها.');
    }
  });

  bar.querySelector('input').addEventListener('input', (ev) => {
    explode = ev.target.value / 100;
    bar.querySelector('.pc').textContent = ev.target.value + '%';
    meshes.forEach((m) => {
      m.position.copy(m.userData.home).addScaledVector(m.userData.explode, explode);
    });
  });
  bar.querySelector('[data-act=reset]').onclick = () => {
    const inp = bar.querySelector('input'); inp.value = 0; inp.dispatchEvent(new Event('input'));
    picked = null; setColors();
    info.innerHTML = '<b>دوس على أي قطعة</b> تشوف اسمها وقيمة العزم بتاعها.';
    camera.position.set(4.6, 3.4, 6.4); controls.target.set(0, 0.2, 0);
  };
  bar.querySelector('[data-act=spin]').onclick = (ev) => {
    spin = !spin;
    ev.target.textContent = spin ? 'وقّف اللف' : 'لف تلقائي';
  };

  function resize() {
    const w = stage.clientWidth || 600, h = stage.clientHeight || 380;
    renderer.setSize(w, h, false);
    camera.aspect = w / h; camera.updateProjectionMatrix();
  }
  resize();
  window.addEventListener('resize', resize);

  const v = new THREE.Vector3();
  function tick() {
    requestAnimationFrame(tick);
    if (spin) { const a = 0.006; const x = camera.position.x, z = camera.position.z;
      camera.position.x = x * Math.cos(a) - z * Math.sin(a);
      camera.position.z = x * Math.sin(a) + z * Math.cos(a); }
    controls.update();
    meshes.forEach((m, i) => {
      const d = labels[i];
      const show = (m === picked || m === hovered || explode > 0.25);
      if (!show) { d.style.display = 'none'; return; }
      v.copy(m.position).project(camera);
      const r = renderer.domElement.getBoundingClientRect();
      d.style.display = 'block';
      d.style.left = ((v.x * 0.5 + 0.5) * r.width) + 'px';
      d.style.top = ((-v.y * 0.5 + 0.5) * r.height) + 'px';
      d.style.opacity = v.z > 1 ? 0 : 1;
    });
    renderer.render(scene, camera);
  }
  setColors();
  tick();
}

export function mountAll() {
  document.querySelectorAll('[data-spec]').forEach((el) => {
    if (el.getAttribute('data-mounted')) return;
    el.setAttribute('data-mounted', '1');
    mount(el);
  });
}

if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mountAll);
else mountAll();
