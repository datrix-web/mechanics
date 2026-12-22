// ENG:Datrix — engine bay (three.js): battery, alternator, starter, fuse box, ECU
// A teaching model of a front-engine bay, built procedurally to real proportions so a
// learner can put the meter's probe on the actual part: battery +, battery -, the
// alternator B+ stud, the starter solenoid, the fuse box and the engine ground strap.
// Nothing here is a scan of one car; the page says so.
import * as THREE from './vendor/three.module.min.js';
import { OrbitControls } from './vendor/OrbitControls.js';
import { RoomEnvironment } from './vendor/RoomEnvironment.js';

export const BAYPARTS = [];

function mat(color, metalness, roughness) {
  return new THREE.MeshStandardMaterial({ color, metalness, roughness });
}
const M = {
  body: mat(0x2b3a4a, 0.55, 0.42),
  bodyDark: mat(0x161f2a, 0.4, 0.6),
  plastic: mat(0x12171f, 0.05, 0.78),
  rubber: mat(0x0b0c0f, 0.0, 0.95),
  steel: mat(0x8d97a3, 0.95, 0.38),
  alu: mat(0xb9c3cf, 0.9, 0.32),
  copper: mat(0xb87333, 1.0, 0.35),
  brass: mat(0xc9a227, 1.0, 0.3),
  red: mat(0xb42a35, 0.35, 0.5),
  black: mat(0x0e1218, 0.2, 0.7),
  case: mat(0x1b2430, 0.5, 0.45),
  lead: mat(0x6b7280, 0.85, 0.5),
  cable: mat(0x1a1f27, 0.1, 0.85),
  orange: mat(0xd97706, 0.3, 0.55),
};

function add(parent, geo, material, pos, opts = {}) {
  const m = new THREE.Mesh(geo, material);
  m.position.set(pos[0], pos[1], pos[2]);
  if (opts.rot) m.rotation.set(opts.rot[0], opts.rot[1], opts.rot[2]);
  if (opts.scale) m.scale.set(opts.scale[0], opts.scale[1], opts.scale[2]);
  m.castShadow = true;
  m.receiveShadow = true;
  m.userData = { id: opts.id || 'part', ar: opts.ar || '', en: opts.en || '', kind: opts.kind || '' };
  parent.add(m);
  BAYPARTS.push(m);
  return m;
}

function box(w, h, d) { return new THREE.BoxGeometry(w, h, d); }
function cyl(r1, r2, h, seg = 24) { return new THREE.CylinderGeometry(r1, r2, h, seg); }
function rbox(w, h, d, r = 1) {
  const g = new THREE.BoxGeometry(w, h, d, 4, 4, 4);
  const p = g.attributes.position;
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i), y = p.getY(i), z = p.getZ(i);
    const k = 1 - r * 0.06;
    p.setXYZ(i, x * (Math.abs(x) > w * 0.45 ? k : 1), y * (Math.abs(y) > h * 0.45 ? k : 1), z * (Math.abs(z) > d * 0.45 ? k : 1));
  }
  g.computeVertexNormals();
  return g;
}

// A cable between two points, drawn as a tube so it reads as a real wire.
function cable(parent, a, b, sag = 2.2, r = 0.55, material = M.cable, opts = {}) {
  const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b);
  const mid = A.clone().add(B).multiplyScalar(0.5);
  mid.y -= sag;
  const curve = new THREE.CatmullRomCurve3([A, mid, B]);
  const geo = new THREE.TubeGeometry(curve, 24, r, 10, false);
  return add(parent, geo, material, [0, 0, 0], opts);
}

function buildBay(root) {
  BAYPARTS.length = 0;

  // ---- bay floor and firewall (the frame everything sits in)
  add(root, box(96, 1.2, 62), M.bodyDark, [0, -9.4, 0], { id: 'floor', ar: 'أرضية حوض المحرك', en: 'Bay floor' });
  add(root, box(96, 34, 1.4), M.body, [0, 8, -30], { id: 'firewall', ar: 'حاجز الحوض (التابلوه)', en: 'Firewall' });
  add(root, box(1.4, 30, 60), M.body, [-47, 7, 0], { id: 'apron_l', ar: 'رفرف داخلي شمال', en: 'Inner fender L' });
  add(root, box(1.4, 30, 60), M.body, [47, 7, 0], { id: 'apron_r', ar: 'رفرف داخلي يمين', en: 'Inner fender R' });

  // ---- engine block in the middle (the thing the bay is built around)
  const eng = new THREE.Group();
  eng.position.set(-4, -1, 2);
  root.add(eng);
  add(eng, rbox(40, 26, 22, 1.6), M.alu, [0, 0, 0], { id: 'engine', ar: 'بلوك المحرك', en: 'Engine block' });
  add(eng, rbox(38, 8, 20, 1.2), M.case, [0, 16, 0], { id: 'head', ar: 'وش السلندر', en: 'Cylinder head' });
  add(eng, rbox(34, 4, 16, 0.8), M.plastic, [0, 22, 0], { id: 'camcover', ar: 'غطا الكامة', en: 'Cam cover' });
  for (let i = 0; i < 4; i++) {
    add(eng, cyl(1.6, 1.6, 3.2), M.black, [-13 + i * 8.6, 24.4, 2], { id: 'coil' + i, ar: 'كويل أسطوانة ' + (i + 1), en: 'Coil ' + (i + 1) });
    add(eng, cyl(1.1, 1.1, 2.6), M.steel, [-13 + i * 8.6, 21.6, -6.4], { id: 'injector' + i, ar: 'بخاخ أسطوانة ' + (i + 1), en: 'Injector ' + (i + 1) });
  }
  add(eng, cyl(2.2, 2.2, 12, 20), M.alu, [16, 6, 14], { rot: [0, 0, Math.PI / 2], id: 'alt_bracket', ar: 'كمسكة الدينامو', en: 'Alternator bracket' });

  // ---- battery: case, two posts, and the clamp hardware
  const bat = new THREE.Group();
  bat.position.set(-30, -2, 18);
  root.add(bat);
  add(bat, rbox(20, 15, 13, 0.9), M.black, [0, 0, 0], { id: 'battery', ar: 'البطارية', en: 'Battery' });
  add(bat, box(18, 1.2, 11), M.bodyDark, [0, 7.8, 0], { id: 'bat_lid', ar: 'غطا البطارية', en: 'Battery lid' });
  add(bat, cyl(1.5, 1.5, 2.4), M.lead, [6.4, 8.8, 0], { id: 'bat_pos', ar: 'قطب البطارية الموجب (+)', en: 'Battery +', kind: 'probe' });
  add(bat, cyl(1.5, 1.5, 2.4), M.lead, [-6.4, 8.8, 0], { id: 'bat_neg', ar: 'قطب البطارية السالب (−)', en: 'Battery −', kind: 'probe' });
  add(bat, box(4.2, 2.6, 4.2), M.brass, [6.4, 10.4, 0], { id: 'bat_clamp_pos', ar: 'كلامب الموجب', en: 'Positive clamp' });
  add(bat, box(4.2, 2.6, 4.2), M.steel, [-6.4, 10.4, 0], { id: 'bat_clamp_neg', ar: 'كلامب السالب', en: 'Negative clamp' });
  add(bat, box(21, 2.4, 3), M.steel, [0, -7.6, 4.4], { id: 'bat_hold', ar: 'كمسكة البطارية', en: 'Battery hold-down' });

  // ---- starter under the intake side, bolted to the block flange
  const st = new THREE.Group();
  st.position.set(6, -12, 4);
  root.add(st);
  add(st, cyl(5.2, 5.2, 13, 28), M.case, [0, 0, 0], { rot: [0, 0, Math.PI / 2], id: 'starter', ar: 'المارش (السلف)', en: 'Starter' });
  add(st, cyl(2.4, 2.4, 6.4, 20), M.case, [9.4, 0, 0], { rot: [0, 0, Math.PI / 2], id: 'solenoid', ar: 'السولينويد', en: 'Solenoid' });
  add(st, cyl(0.9, 0.9, 2.2), M.brass, [9.4, 3.4, 0], { id: 'starter_term', ar: 'طرف المارش (30)', en: 'Starter B+', kind: 'probe' });
  add(st, cyl(0.9, 0.9, 2.2), M.steel, [9.4, -3.4, 0], { id: 'solenoid_term', ar: 'طرف إشارة السولينويد (50)', en: 'Solenoid 50', kind: 'probe' });

  // ---- alternator on the belt side, with its B+ stud
  const alt = new THREE.Group();
  alt.position.set(34, 2, 16);
  root.add(alt);
  add(alt, cyl(7.4, 7.4, 12, 30), M.alu, [0, 0, 0], { rot: [0, 0, Math.PI / 2], id: 'alternator', ar: 'الدينامو', en: 'Alternator' });
  for (let i = 0; i < 8; i++) {
    add(alt, box(1.2, 7.2, 0.9), M.case, [0, 0, 0], { rot: [0, 0, Math.PI / 2], scale: [1, 1, 1], id: 'alt_fin' + i, ar: 'زعانف الدينامو', en: 'Alt fin' }).rotation.set(0, (i * Math.PI) / 4, Math.PI / 2);
  }
  add(alt, cyl(5.6, 5.6, 1.4, 30), M.steel, [6.4, 0, 0], { rot: [0, 0, Math.PI / 2], id: 'alt_pulley', ar: 'بكرة الدينامو', en: 'Alt pulley' });
  add(alt, cyl(0.9, 0.9, 2.6), M.brass, [0, 5.2, 3.4], { id: 'alt_bplus', ar: 'طرف الدينامو B+', en: 'Alternator B+', kind: 'probe' });

  // ---- fuse box with a few fuses and relays on the lid
  const fb = new THREE.Group();
  fb.position.set(30, 6, -22);
  root.add(fb);
  add(fb, rbox(17, 8, 13, 0.7), M.plastic, [0, 0, 0], { id: 'fusebox', ar: 'علبة الفيوزات', en: 'Fuse box' });
  add(fb, box(16, 1, 12), M.bodyDark, [0, 4.4, 0], { id: 'fusebox_lid', ar: 'غطا علبة الفيوزات', en: 'Fuse box lid' });
  for (let i = 0; i < 5; i++) add(fb, box(1.6, 1.4, 1.2), i % 2 ? M.orange : M.red, [-6 + i * 3, 5.6, -3], { id: 'fuse' + i, ar: 'فيوز', en: 'Fuse' });
  add(fb, box(3.4, 2.4, 3.4), M.black, [4.4, 6, 2.6], { id: 'relay', ar: 'ريلاي', en: 'Relay' });

  // ---- ECU on the firewall
  const ecu = new THREE.Group();
  ecu.position.set(2, 10, -26);
  root.add(ecu);
  add(ecu, rbox(16, 7, 3.2, 0.5), M.alu, [0, 0, 0], { id: 'ecu', ar: 'كمبيوتر المحرك (ECU)', en: 'ECU' });
  add(ecu, box(13, 1.4, 1), M.plastic, [0, -2.6, 2], { id: 'ecu_conn', ar: 'فيشة الكمبيوتر', en: 'ECU connector' });

  // ---- ground strap: block to chassis, the wire that causes half the ghosts
  cable(root, [-18, 6, -6], [-44, 2, -14], 1.4, 0.7, M.cable, { id: 'strap', ar: 'شريط الأرضي (بلوك ← شاسيه)', en: 'Engine ground strap', kind: 'probe' });
  add(root, cyl(1.1, 1.1, 1.2), M.steel, [-18, 6, -6], { id: 'strap_block', ar: 'أرضي البلوك', en: 'Ground at block' });
  add(root, cyl(1.1, 1.1, 1.2), M.steel, [-44, 2, -14], { id: 'strap_chassis', ar: 'أرضي الشاسيه', en: 'Ground at chassis' });

  // ---- battery cables: positive to starter and alternator, negative to chassis
  cable(root, [-23.6, 8, 18], [6, -4, 4], 3.4, 0.95, M.red, { id: 'cable_pos', ar: 'كابل البطارية الموجب', en: 'Battery positive cable' });
  cable(root, [-23.6, 8, 18], [34, 7, 16], 3.0, 0.8, M.red, { id: 'cable_charge', ar: 'كابل الشحن (دينامو ← بطارية)', en: 'Charge cable' });
  cable(root, [-36.4, 8, 18], [-44, 1, -10], 2.4, 0.85, M.cable, { id: 'cable_neg', ar: 'كابل الأرضي من البطارية', en: 'Battery negative cable' });
  cable(root, [6, -8.6, 4], [2, -6, -22], 2.0, 0.6, M.cable, { id: 'cable_starter', ar: 'كابل المارش', en: 'Starter cable' });

  // ---- a couple of bay landmarks so it reads as an engine bay
  add(root, rbox(6, 16, 40, 0.8), M.alu, [-44, 2, 4], { id: 'radiator', ar: 'الردياتير', en: 'Radiator' });
  add(root, cyl(3.4, 3.4, 12, 24), M.alu, [-40, 12, -18], { id: 'coolant_bottle', ar: 'قربة المية', en: 'Coolant bottle' });
  add(root, box(10, 6, 8), M.plastic, [-30, 12, -20], { id: 'airbox', ar: 'علبة فلتر الهوا', en: 'Air box' });
  add(root, cyl(2.2, 2.2, 10, 20), M.plastic, [-22, 12, -18], { rot: [0, 0, Math.PI / 2], id: 'maf', ar: 'حساس MAF', en: 'MAF sensor' });
  // ---- plumbing and belt: what makes a bay read as a bay and not as boxes
  cable(root, [-41, 14, -8], [-16, 20, 0], 2.6, 1.5, M.rubber, { id: 'hose_upper', ar: 'خرطوم الردياتير العلوي', en: 'Upper radiator hose' });
  cable(root, [-41, -4, 8], [-14, -6, 6], 2.2, 1.5, M.rubber, { id: 'hose_lower', ar: 'خرطوم الردياتير السفلي', en: 'Lower radiator hose' });
  cable(root, [-30, 16, -20], [-6, 20, -8], 1.6, 1.2, M.plastic, { id: 'intake_pipe', ar: 'ماسورة سحب الهوا', en: 'Intake pipe' });
  cable(root, [-40, 18, -18], [-36, 10, -14], 1.2, 0.7, M.rubber, { id: 'bottle_hose', ar: 'خرطوم قربة المية', en: 'Coolant bottle hose' });
  add(root, rbox(30, 3, 18, 0.6), M.plastic, [-2, 25.4, 2], { id: 'engine_cover', ar: 'غطا المحرك (بلاستيك)', en: 'Engine cover' });
  // pulleys on the belt side, and the belt itself as one loop
  const pul = [[20, 2, 16, 6.2], [30, 4, 16, 3.2], [12, -6, 16, 7.2], [24, -8, 16, 2.6]];
  pul.forEach((pp, i) => add(root, cyl(pp[3], pp[3], 1.8, 26), i === 2 ? M.steel : M.case,
    [pp[0], pp[1], pp[2]], { rot: [Math.PI / 2, 0, 0], id: 'pulley' + i, ar: 'بكرة (سيور)', en: 'Pulley' }));
  const beltPts = pul.map((pp) => new THREE.Vector3(pp[0], pp[1], pp[2]));
  beltPts.push(beltPts[0]);
  const beltCurve = new THREE.CatmullRomCurve3(beltPts, true);
  add(root, new THREE.TubeGeometry(beltCurve, 60, 0.55, 8, true), M.rubber, [0, 0, 0],
    { id: 'belt', ar: 'سير المجموعة', en: 'Drive belt' });
  // battery label plate, so the + side reads at a glance
  add(root, box(6, 3, 0.4), M.red, [-33.6, 2.4, 24.9], { id: 'bat_label', ar: 'ملصق البطارية', en: 'Battery label' });

}

export function mountBay(host) {
  const W = () => host.clientWidth || 800;
  const H = () => host.clientHeight || 480;
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: false });
  renderer.setPixelRatio(Math.min(2, window.devicePixelRatio || 1));
  renderer.setSize(W(), H());
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.15;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  host.appendChild(renderer.domElement);

  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0x070d14);
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;

  const camera = new THREE.PerspectiveCamera(38, W() / H(), 0.5, 500);
  camera.position.set(78, 52, 96);
  const controls = new OrbitControls(camera, renderer.domElement);
  controls.target.set(0, 2, 0);
  controls.enableDamping = true;
  controls.dampingFactor = 0.08;
  controls.minDistance = 40;
  controls.maxDistance = 240;
  controls.maxPolarAngle = Math.PI * 0.49;

  scene.add(new THREE.HemisphereLight(0xdfe9f5, 0x0b1018, 0.9));
  const key = new THREE.DirectionalLight(0xffffff, 2.6);
  key.position.set(60, 90, 60);
  key.castShadow = true;
  key.shadow.mapSize.set(1024, 1024);
  key.shadow.camera.near = 10; key.shadow.camera.far = 320;
  key.shadow.camera.left = -90; key.shadow.camera.right = 90;
  key.shadow.camera.top = 90; key.shadow.camera.bottom = -90;
  key.shadow.bias = -0.0006;
  scene.add(key);
  const rim = new THREE.DirectionalLight(0x66b8ff, 1.6);
  rim.position.set(-70, 40, -50);
  scene.add(rim);
  scene.add(new THREE.AmbientLight(0x2a3a4f, 1.1));

  const root = new THREE.Group();
  scene.add(root);
  buildBay(root);

  const ray = new THREE.Raycaster();
  const ndc = new THREE.Vector2();
  renderer.domElement.addEventListener('pointerdown', (e) => {
    const r = renderer.domElement.getBoundingClientRect();
    ndc.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
    ray.setFromCamera(ndc, camera);
    const hits = ray.intersectObjects(root.children, true);
    if (!hits.length) return;
    let o = hits[0].object;
    while (o && !o.userData.id) o = o.parent;
    if (o && host.dataset.onpick) {
      host.dispatchEvent(new CustomEvent('baypick', { detail: { id: o.userData.id, ar: o.userData.ar } }));
    }
  });

  addEventListener('resize', () => {
    renderer.setSize(W(), H());
    camera.aspect = W() / H();
    camera.updateProjectionMatrix();
  });

  (function loop() {
    requestAnimationFrame(loop);
    controls.update();
    renderer.render(scene, camera);
  })();

  return { scene, camera, parts: BAYPARTS };
}
