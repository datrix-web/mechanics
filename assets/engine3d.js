// ENG:Datrix — high-fidelity procedural inline-4 engine (three.js).
// Every part is its own mesh, every fastener its own mesh with a torque value and
// a tightening-sequence index, so the teardown removes them in the real reverse
// order and the rebuild torques them in the real order.
// Honest scope: geometry is modelled from the real layout of a 1.6 L four-cylinder
// (bore 79 mm, stroke 81.5 mm, bore spacing 92 mm, firing order 1-3-4-2). It is a
// teaching model, not a scan of one specific engine, and the page says so.
import * as THREE from './vendor/three.module.min.js';
import { OrbitControls } from './vendor/OrbitControls.js';
import { RoomEnvironment } from './vendor/RoomEnvironment.js';
import { RGBELoader } from './vendor/RGBELoader.js';

// procedural brushed-metal streaks: no external texture needed
function brushedTexture() {
  const c = document.createElement('canvas');
  c.width = 512; c.height = 512;
  const g = c.getContext('2d');
  g.fillStyle = '#808080'; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 9000; i++) {
    const y = Math.random() * 512, x = Math.random() * 512, w = 12 + Math.random() * 90;
    const v = 110 + Math.random() * 60;
    g.strokeStyle = `rgba(${v},${v},${v},${0.05 + Math.random() * 0.12})`;
    g.lineWidth = 0.6 + Math.random() * 1.2;
    g.beginPath(); g.moveTo(x, y); g.lineTo(x + w, y + (Math.random() - 0.5) * 1.5); g.stroke();
  }
  const t = new THREE.CanvasTexture(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.repeat.set(3, 3);
  return t;
}
const BRUSH = brushedTexture();
// Poly Haven CC0 PBR sets: cast aluminium, machined steel, grimy metal, rubber
const TL = new THREE.TextureLoader();
function texSet(name, rep2) {
  const base = new URL(`./engines/tex/${name}/${name}`, import.meta.url).href;
  const mk = (f, srgb) => {
    const t = TL.load(`${base}_${f}_1k.jpg`);
    t.wrapS = t.wrapT = THREE.RepeatWrapping;
    t.repeat.set(rep2, rep2);
    t.anisotropy = 8;
    if (srgb) t.colorSpace = THREE.SRGBColorSpace;
    return t;
  };
  return { map: mk('diff', true), roughnessMap: mk('rough'), normalMap: mk('nor_gl') };
}
const CAST = texSet('metal_plate_02', 6.0);   // cast aluminium
const MACH = texSet('metal_plate', 8.0);      // machined / brushed steel
const GRIME = texSet('rusty_metal_02', 3.0);  // grimy lower block and sump
const RUBBER = texSet('rubber_tiles', 1.3);   // hoses and seals

// roughness noise: varies roughness across each surface instead of a constant value
function noiseTexture() {
  const c = document.createElement('canvas');
  c.width = c.height = 256;
  const g = c.getContext('2d');
  const im = g.createImageData(256, 256);
  for (let i = 0; i < im.data.length; i += 4) {
    const v = 170 + Math.random() * 85;
    im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255;
  }
  g.putImageData(im, 0, 0);
  const t = new THREE.CanvasTexture(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(14, 14);
  return t;
}
const NOISE = noiseTexture();

const M = {
  iron:   new THREE.MeshPhysicalMaterial({ color: 0xb9b3ab, metalness: 0.25, roughness: 0.78, clearcoat: 0.1 }),
  alu:    new THREE.MeshPhysicalMaterial({ color: 0xd6dade, metalness: 0.35, roughness: 0.36, clearcoat: 0.12, clearcoatRoughness: 0.5 }),
  aluCast:new THREE.MeshPhysicalMaterial({ color: 0xb2b7bc, metalness: 0.28, roughness: 0.72 }),
  steel:  new THREE.MeshPhysicalMaterial({ color: 0xcfd4da, metalness: 0.45, roughness: 0.44, clearcoat: 0.04 }),
  chrome: new THREE.MeshPhysicalMaterial({ color: 0xc9cfd6, metalness: 1.0, roughness: 0.22, clearcoat: 0.05 }),
  piston: new THREE.MeshPhysicalMaterial({ color: 0xd2d7dc, metalness: 0.4, roughness: 0.32 }),
  ring:   new THREE.MeshPhysicalMaterial({ color: 0x2b3038, metalness: 1.0, roughness: 0.3 }),
  copper: new THREE.MeshPhysicalMaterial({ color: 0xb87333, metalness: 1.0, roughness: 0.28 }),
  bolt:   new THREE.MeshPhysicalMaterial({ color: 0x8a939c, metalness: 1.0, roughness: 0.52, clearcoat: 0.02 }),
  gasket: new THREE.MeshStandardMaterial({ color: 0x14171a, metalness: 0.15, roughness: 0.95 }),
  rubber: new THREE.MeshStandardMaterial({ color: 0x0f1114, metalness: 0.0, roughness: 0.95 }),
  plastic:new THREE.MeshStandardMaterial({ color: 0x1d232b, metalness: 0.1, roughness: 0.75 }),
  cover:  new THREE.MeshPhysicalMaterial({ color: 0xa9aeb4, metalness: 0.22, roughness: 0.55 }),
  hot:    new THREE.MeshStandardMaterial({ color: 0x6b5c4e, metalness: 0.6, roughness: 0.88 }),
  oil:    new THREE.MeshStandardMaterial({ color: 0x8a6b2f, metalness: 0.1, roughness: 0.2, transparent: true, opacity: 0.55 }),
};

Object.assign(M.aluCast, { map: CAST.map, roughnessMap: NOISE, normalMap: CAST.normalMap, normalScale: new THREE.Vector2(0.9, 0.9), roughness: 0.72 });
Object.assign(M.aluCast, { aoMap: CAST.map });
Object.assign(M.alu, { map: MACH.map, roughnessMap: NOISE, normalMap: MACH.normalMap, roughness: 0.36 });
Object.assign(M.steel, { map: MACH.map, roughnessMap: NOISE, normalMap: MACH.normalMap, roughness: 0.34 });
Object.assign(M.cover, { map: CAST.map, roughnessMap: NOISE, normalMap: CAST.normalMap, roughness: 0.55 });
Object.assign(M.iron, { map: GRIME.map, roughnessMap: NOISE, normalMap: GRIME.normalMap, normalScale: new THREE.Vector2(1.1, 1.1), roughness: 0.8 });
Object.assign(M.hot, { map: GRIME.map, normalMap: GRIME.normalMap, roughness: 0.9 });
Object.assign(M.piston, { map: MACH.map, roughnessMap: MACH.roughnessMap, normalMap: MACH.normalMap });
Object.assign(M.rubber, { map: RUBBER.map, roughnessMap: RUBBER.roughnessMap, normalMap: RUBBER.normalMap });

const BORE = 3.95, SPACING = 9.2, PIN_Y = -9.0, DECK = 11.0;
const X = [-13.8, -4.6, 4.6, 13.8];          // bore centres
const PHASE = [0, Math.PI, Math.PI, 0];      // crank throw phase per cylinder (1-3-4-2)

function hex(r, h) {
  const g = new THREE.CylinderGeometry(r, r, h, 6, 1);
  return g;
}
function cyl(r, h, seg = 32) { return new THREE.CylinderGeometry(r, r, h, seg); }
function box(w, h, d) { return new THREE.BoxGeometry(w, h, d); }
// rounded/bevelled box: reads as cast or machined metal under the studio light
function rbox(w, h, d, r = 0.7) {
  const W = w / 2 - r, H = h / 2 - r, s = new THREE.Shape();
  s.moveTo(-W, -H - r); s.lineTo(-W, H);
  s.quadraticCurveTo(-W, H + r, -W + r, H + r); s.lineTo(W - r, H + r);
  s.quadraticCurveTo(W, H + r, W, H); s.lineTo(W, -H);
  s.quadraticCurveTo(W, -H - r, W - r, -H - r); s.lineTo(-W + r, -H - r);
  s.quadraticCurveTo(-W, -H - r, -W, -H);
  const g = new THREE.ExtrudeGeometry(s, { depth: Math.max(0.4, d - 2 * r), bevelEnabled: true,
    bevelSize: r, bevelThickness: r, bevelSegments: 3, curveSegments: 10 });
  g.center();
  return g;
}
function tube(points, r, seg = 24) {
  return new THREE.TubeGeometry(new THREE.CatmullRomCurve3(points), seg, r, 12, false);
}
function helix(r, h, turns) {
  const pts = [];
  const n = turns * 16;
  for (let i = 0; i <= n; i++) {
    const t = i / n, a = t * turns * Math.PI * 2;
    pts.push(new THREE.Vector3(Math.cos(a) * r, t * h - h / 2, Math.sin(a) * r));
  }
  return new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), n, 0.16, 6, false);
}

// ---------------------------------------------------------------- registry
export const PARTS = [];      // every mesh: { mesh, id, ar, en, torque, step, group }
export const FASTENERS = [];  // bolts: { mesh, id, ar, torque, seq, step, partId }
let STEP = 0;

function add(parent, geo, mat, pos, opts = {}) {
  const m = new THREE.Mesh(geo, mat);
  m.position.set(pos[0], pos[1], pos[2]);
  if (opts.rot) m.rotation.set(opts.rot[0], opts.rot[1], opts.rot[2]);
  m.castShadow = true;
  m.receiveShadow = true;
  m.userData = {
    id: opts.id || 'part',
    ar: opts.ar || 'قطعة',
    en: opts.en || 'part',
    torque: opts.torque || '',
    step: opts.step != null ? opts.step : STEP,
    group: opts.group || '',
    base: m.position.clone(),
    explode: new THREE.Vector3(...(opts.explode || [0, 0, 0])),
    home: m.quaternion.clone(),
  };
  parent.add(m);
  PARTS.push(m);
  return m;
}

// A fastener: hex head + washer, its own mesh pair, with torque and sequence.
function bolt(parent, pos, axis, opts = {}) {
  const g = new THREE.Group();
  const r = opts.r || 0.62, len = opts.len || 1.3;
  const head = new THREE.Mesh(hex(r, len * 0.62), opts.mat || M.bolt);
  const washer = new THREE.Mesh(cyl(r * 1.25, 0.18, 20), M.steel);
  washer.position.y = -len * 0.42;
  head.castShadow = washer.castShadow = true;
  g.add(head, washer);
  g.position.set(pos[0], pos[1], pos[2]);
  if (axis === 'y') g.rotation.set(0, 0, 0);
  else if (axis === 'x') g.rotation.set(0, 0, Math.PI / 2);
  else g.rotation.set(Math.PI / 2, 0, 0);
  g.userData = {
    id: opts.id, ar: opts.ar || 'مسمار', en: 'bolt', torque: opts.torque || '',
    seq: opts.seq || 0, step: opts.step != null ? opts.step : STEP, group: 'fastener',
    base: g.position.clone(), home: g.quaternion.clone(),
    explode: new THREE.Vector3(0, 0, 0),
  };
  parent.add(g);
  PARTS.push(g);
  FASTENERS.push(g);
  return g;
}

// ---------------------------------------------------------------- the engine
export function buildEngine(root) {
  PARTS.length = 0; FASTENERS.length = 0;

  // ---- 0. cylinder block, liners, deck, main saddles
  STEP = 0;
  add(root, rbox(38, 24, 19, 1.6), M.aluCast, [0, 0, 0], { id: 'block', ar: 'بلوك الأسطوانات', en: 'Cylinder block', explode: [0, 0, 0], group: 'block', torque: 'بلوك مشدود — مفيش عزم للبلوك نفسه' });
  for (let i = 0; i < 4; i++) {
    add(root, cyl(BORE + 0.25, 21), M.steel, [X[i], 0.5, 0], { id: 'liner' + i, ar: 'جلبة أسطوانة ' + (i + 1), en: 'Cylinder liner ' + (i + 1), explode: [0, 6 + i, 0], group: 'block' });
    add(root, cyl(BORE, 0.6), M.iron, [X[i], DECK + 0.4, 0], { id: 'deck' + i, ar: 'فتحة أسطوانة ' + (i + 1), en: 'Bore ' + (i + 1), explode: [0, 7, 0], group: 'block' });
    add(root, box(9, 4, 2.2), M.iron, [X[i], -3.5, -9.6], { id: 'saddle' + i, ar: 'كرسي المحمل ' + (i + 1), en: 'Main saddle ' + (i + 1), explode: [0, -2, -2], group: 'block' });
  }
  for (let i = 0; i < 7; i++) {                    // cast ribs down both sides of the block
    for (const s2 of [-1, 1]) {
      add(root, box(34, 0.9, 1.1), M.aluCast, [0, -8 + i * 3.0, s2 * 9.7], { id: 'rib' + i + s2, ar: 'نتوء تقوية في البلوك', en: 'Block rib', explode: [0, 0, 0], group: 'block' });
    }
  }
  for (let i = 0; i < 6; i++) {                    // sump cooling fins
    add(root, box(33, 1.1, 0.7), M.aluCast, [0, -23.6, -6 + i * 2.4], { id: 'fin' + i, ar: 'زعنفة تبريد الكارتير', en: 'Sump cooling fin', explode: [0, -26, 0], group: 'sump' });
  }
  add(root, rbox(38, 1.2, 19, 0.45), M.aluCast, [0, DECK + 0.2, 0], { id: 'deckface', ar: 'سطح البلوك', en: 'Deck face', explode: [0, 8, 0], group: 'block' });

  // ---- 1. crankshaft: 5 main journals, 4 pins, 8 counterweights, nose, flange
  STEP = 1;
  const crank = new THREE.Group();
  crank.position.set(0, PIN_Y, 0);
  root.add(crank);
  const mains = [-18.4, -9.2, 0, 9.2, 18.4];
  mains.forEach((x, i) => {
    add(crank, cyl(3.2, 2.6), M.steel, [x, 0, 0], { rot: [0, 0, Math.PI / 2], id: 'main' + i, ar: 'محمل الكرنك ' + (i + 1), en: 'Main journal ' + (i + 1), explode: [0, -6, 0], group: 'crank', torque: 'مسامير الكرنك: 55 N·m ثم 90°' });
  });
  X.forEach((x, i) => {
    const a = PHASE[i], oy = Math.cos(a) * 4.6, oz = Math.sin(a) * 4.6;
    add(crank, cyl(2.8, 3.4), M.steel, [x, oy, oz], { rot: [0, 0, Math.PI / 2], id: 'pin' + i, ar: 'بنز بستم ' + (i + 1), en: 'Crank pin ' + (i + 1), explode: [0, -6, 0], group: 'crank' });
    for (const s of [-1, 1]) {
      add(crank, box(1.5, 6.4, 4.6), M.iron, [x + s * 2.4, -oy * 0.75, -oz * 0.75], { id: 'cw' + i + s, ar: 'ثقل موازن', en: 'Counterweight', explode: [0, -6, 0], group: 'crank' });
    }
  });
  add(crank, cyl(2.2, 3.0), M.steel, [20.6, 0, 0], { rot: [0, 0, Math.PI / 2], id: 'nose', ar: 'طرف الكرنك (بكرة)', en: 'Crank nose', explode: [4, -6, 0], group: 'crank' });
  add(crank, cyl(6.0, 1.2), M.steel, [-20.4, 0, 0], { rot: [0, 0, Math.PI / 2], id: 'flange', ar: 'فلانشة الحدافة', en: 'Flywheel flange', explode: [-4, -6, 0], group: 'crank' });

  // ---- 2. main caps + their bolts (sequence: centre outwards)
  STEP = 2;
  mains.forEach((x, i) => {
    add(root, rbox(9, 3.4, 5.2, 0.7), M.aluCast, [x, -13.6, 0], { id: 'cap' + i, ar: 'كرسي المحمل السفلي ' + (i + 1), en: 'Main cap ' + (i + 1), explode: [0, -12, 0], group: 'caps', torque: 'مسامير المحامل: 50 N·m' });
  });
  const capOrder = [2, 1, 3, 0, 4];
  mains.forEach((x, i) => {
    for (const s of [-1, 1]) {
      bolt(root, [x, -15.4, s * 3.2], 'y', { id: 'capbolt' + i + s, ar: 'مسمار محمل', torque: '50 N·m', seq: capOrder.indexOf(i) + 1, r: 0.7, len: 2.0, step: 2 });
    }
  });

  // ---- 3. rods, pistons, rings, pins
  STEP = 3;
  X.forEach((x, i) => {
    const a = PHASE[i], oy = Math.cos(a) * 4.6;
    const rodTop = 4.2, rodLen = 14.0;
    add(root, box(2.6, rodLen, 1.6), M.steel, [x, PIN_Y + oy + rodLen / 2 + 1.5, 0], { id: 'rod' + i, ar: 'بيل ' + (i + 1), en: 'Connecting rod ' + (i + 1), explode: [0, 4, 0], group: 'rods', torque: 'مسمار البيل: 30 N·m ثم 90°' });
    add(root, cyl(3.4, 3.2), M.steel, [x, PIN_Y + oy, 0], { rot: [0, 0, Math.PI / 2], id: 'bigend' + i, ar: 'رأس البيل الكبير ' + (i + 1), en: 'Big end ' + (i + 1), explode: [0, 4, 0], group: 'rods' });
    add(root, box(3.0, 1.5, 3.6), M.steel, [x, PIN_Y + oy - 1.6, 0], { id: 'rodcap' + i, ar: 'غطا رأس البيل ' + (i + 1), en: 'Rod cap ' + (i + 1), explode: [0, 4, 0], group: 'rods', torque: 'مسمار البيل: 30 N·m ثم 90°' });
    add(root, cyl(1.5, 3.0), M.steel, [x, PIN_Y + oy + rodLen + 2, 0], { rot: [0, 0, Math.PI / 2], id: 'smallend' + i, ar: 'رأس البيل الصغير ' + (i + 1), en: 'Small end ' + (i + 1), explode: [0, 4, 0], group: 'rods' });
    const py = PIN_Y + oy + rodLen + 6.5;
    add(root, cyl(BORE - 0.1, 5.0), M.piston, [x, py, 0], { id: 'piston' + i, ar: 'بستم ' + (i + 1), en: 'Piston ' + (i + 1), explode: [0, 12, 0], group: 'pistons', torque: 'البستم مشدود على البيل بمسمار البيل' });
    add(root, cyl(BORE - 0.5, 0.55), M.piston, [x, py + 2.35, 0], { id: 'crown' + i, ar: 'قمة البستم ' + (i + 1), en: 'Piston crown ' + (i + 1), explode: [0, 12, 0], group: 'pistons' });
    add(root, cyl(BORE - 0.45, 2.9), M.piston, [x, py - 3.3, 0], { id: 'skirt' + i, ar: 'تنورة البستم ' + (i + 1), en: 'Piston skirt ' + (i + 1), explode: [0, 12, 0], group: 'pistons' });
    for (const [k, dy] of [[1, 1.9], [2, 1.3], [3, 0.7]]) {
      add(root, new THREE.TorusGeometry(BORE - 0.12, 0.12, 8, 40), M.ring, [x, py + dy - 1.2, 0], { rot: [Math.PI / 2, 0, 0], id: 'ring' + i + k, ar: 'حلقة بستم ' + k, en: 'Piston ring ' + k, explode: [0, 13, 0], group: 'pistons' });
    }
    add(root, cyl(1.45, 3.4), M.chrome, [x, py - 1.9, 0], { rot: [0, 0, Math.PI / 2], id: 'pin' + i + 'p', ar: 'مسمار البستم', en: 'Piston pin', explode: [0, 12, 0], group: 'pistons' });
    for (const s of [-1, 1]) {
      bolt(root, [x, PIN_Y + oy - 0.4, s * 2.6], 'y', { id: 'rodbolt' + i + s, ar: 'مسمار البيل', torque: '30 N·m ثم 90°', seq: i + 1, r: 0.55, len: 1.5, step: 3 });
    }
  });

  // ---- 4. sump + gasket + drain plug
  STEP = 4;
  add(root, box(36, 0.35, 17), M.gasket, [0, -15.6, 0], { id: 'sumpgasket', ar: 'جوان الكارتير', en: 'Sump gasket', explode: [0, -18, 0], group: 'sump' });
  add(root, rbox(34, 7, 16, 1.2), M.aluCast, [0, -19.5, 0], { id: 'sump', ar: 'كارتير الزيت (حوض الزيت)', en: 'Oil sump', explode: [0, -26, 0], group: 'sump', torque: 'مسامير الكارتير: 12 N·m' });
  add(root, cyl(0.9, 1.0), M.bolt, [0, -23.4, 0], { id: 'drain', ar: 'طبة الزيت', en: 'Drain plug', explode: [0, -30, 0], group: 'sump', torque: 'طبة الزيت: 25 N·m وبوردة جديدة كل مرة' });
  for (let i = 0; i < 12; i++) {
    const x = -15.5 + (i % 6) * 6.2, z = (i < 6 ? -7.6 : 7.6);
    bolt(root, [x, -16.2, z], 'y', { id: 'sumpbolt' + i, ar: 'مسمار كارتير', torque: '12 N·m', seq: (i % 6) + 1, r: 0.5, len: 1.2, step: 4 });
  }

  // ---- 5. head gasket, head, head bolts (sequence: centre outwards, two stages)
  STEP = 5;
  add(root, box(38, 0.5, 19), M.gasket, [0, DECK + 1.3, 0], { id: 'hgasket', ar: 'جوان الوش', en: 'Head gasket', explode: [0, 10, 0], group: 'head' });
  add(root, rbox(38, 7.5, 19, 1.1), M.aluCast, [0, DECK + 5.3, 0], { id: 'head', ar: 'وش السلندر', en: 'Cylinder head', explode: [0, 16, 0], group: 'head', torque: 'مسامير الوش: 40 N·m ثم 90° ثم 90° على مرحلتين' });
  for (let i = 0; i < 4; i++) {
    for (const s of [-1, 1]) {
      add(root, cyl(1.1, 6.0), M.steel, [X[i], DECK + 5.3, s * 4.2], { id: 'port' + i + s, ar: 'مجرى ' + (s < 0 ? 'سحب' : 'عادم') + ' أسطوانة ' + (i + 1), en: 'Port', explode: [0, 17, 0], group: 'head' });
    }
  }
  for (let i = 0; i < 4; i++) {                    // combustion chambers under the head
    add(root, new THREE.SphereGeometry(3.6, 28, 16, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), M.iron,
      [X[i], DECK + 1.7, 0], { id: 'chamber' + i, ar: 'غرفة الاحتراق ' + (i + 1), en: 'Combustion chamber ' + (i + 1), explode: [0, 16, 0], group: 'head' });
  }
  const headSeq = [2, 3, 1, 4, 0, 5, 7, 6];
  let hs = 0;
  for (let i = 0; i < 4; i++) {
    for (const s of [-1, 1]) {
      const idx = hs++;
      bolt(root, [X[i], DECK + 9.6, s * 6.4], 'y', { id: 'headbolt' + i + s, ar: 'مسمار وش', torque: '40 N·m ثم 90° ثم 90°', seq: (headSeq.indexOf(idx % 8) + 1) || idx + 1, r: 0.72, len: 2.2, step: 5 });
    }
  }

  // ---- 6. valves, springs, retainers, buckets, cams
  STEP = 6;
  for (let i = 0; i < 4; i++) {
    for (const s of [-1, 1]) {
      const z = s * 2.4, tilt = s * 0.16;
      add(root, cyl(0.35, 6.0), M.chrome, [X[i], DECK + 3.4, z], { rot: [0, 0, 0], id: 'vstem' + i + s, ar: 'ساق صمام', en: 'Valve stem', explode: [0, 19, 0], group: 'valvetrain' });
      add(root, new THREE.ConeGeometry(1.35, 1.2, 24), M.chrome, [X[i], DECK + 0.7, z], { rot: [Math.PI, 0, 0], id: 'vhead' + i + s, ar: 'قرص الصمام ' + (s < 0 ? 'سحب' : 'عادم'), en: 'Valve head', explode: [0, 18, 0], group: 'valvetrain' });
      add(root, helix(1.0, 3.6, 6), M.steel, [X[i], DECK + 5.6, z], { id: 'spring' + i + s, ar: 'سوستة صمام', en: 'Valve spring', explode: [0, 20, 0], group: 'valvetrain', torque: 'شد السوستة: 25 N·m على الترتيب المتقاطع' });
      add(root, cyl(1.2, 0.5), M.steel, [X[i], DECK + 7.5, z], { id: 'ret' + i + s, ar: 'طبق السوستة', en: 'Retainer', explode: [0, 21, 0], group: 'valvetrain' });
      add(root, cyl(0.62, 2.6), M.aluCast, [X[i], DECK + 3.9, z], { id: 'guide' + i + s, ar: 'دليل الصمام', en: 'Valve guide', explode: [0, 19, 0], group: 'valvetrain' });
      add(root, cyl(1.15, 0.3), M.steel, [X[i], DECK + 4.4, z], { id: 'seat' + i + s, ar: 'قاعدة السوستة', en: 'Spring seat', explode: [0, 20, 0], group: 'valvetrain' });
      for (const kk of [-0.35, 0.35]) {
        add(root, new THREE.ConeGeometry(0.3, 0.7, 10), M.steel, [X[i] + kk, DECK + 7.9, z], { id: 'keeper' + i + s + kk, ar: 'نصف كلبش الصمام', en: 'Valve keeper', explode: [0, 21, 0], group: 'valvetrain' });
      }
      add(root, cyl(1.25, 1.6), M.steel, [X[i], DECK + 8.6, z], { id: 'bucket' + i + s, ar: 'كباس التكيه', en: 'Bucket tappet', explode: [0, 22, 0], group: 'valvetrain', torque: 'خلوص الصمام: 0.20 سحب / 0.25 عادم (بمقاسات)' });
    }
  }
  for (const s of [-1, 1]) {                       // cam bearing caps and their bolts
    for (let i = 0; i < 5; i++) {
      const cx = -16 + i * 8;
      add(root, box(2.6, 2.2, 4.2), M.aluCast, [cx, DECK + 9.4, s * 2.4], { id: 'camcap' + s + i, ar: 'كرسي الكامات', en: 'Cam bearing cap', explode: [0, 23, s * 3], group: 'valvetrain', torque: 'مسامير كرسي الكامات: 20 N·m' });
      for (const d of [-1, 1]) {
        bolt(root, [cx + d * 1.0, DECK + 10.7, s * 2.4], 'y', { id: 'camcapbolt' + s + i + d, ar: 'مسمار كرسي كامات', torque: '20 N·m', seq: i + 1, r: 0.4, len: 1.0, step: 6 });
      }
    }
    add(root, cyl(1.15, 36), M.steel, [0, DECK + 9.4, s * 2.4], { rot: [0, 0, Math.PI / 2], id: 'cam' + s, ar: 'عمود كامات ' + (s < 0 ? 'سحب' : 'عادم'), en: 'Camshaft', explode: [0, 24, s * 3], group: 'valvetrain', torque: 'مسامير الكامات: 20 N·m' });
    X.forEach((x, i) => {
      for (const d of [-1, 1]) {
        add(root, new THREE.CapsuleGeometry(1.0, 1.4, 6, 12), M.steel, [x + d * 1.6, DECK + 10.2, s * 2.4], { id: 'lobe' + s + i + d, ar: 'كامة', en: 'Cam lobe', explode: [0, 24, s * 3], group: 'valvetrain' });
      }
    });
  }

  // ---- 7. cam cover + coils on top
  STEP = 7;
  add(root, box(36, 0.4, 17), M.gasket, [0, DECK + 11.6, 0], { id: 'camgasket', ar: 'جوان غطا الكامات', en: 'Cam cover gasket', explode: [0, 26, 0], group: 'cover' });
  add(root, rbox(36, 4.0, 17, 1.3), M.cover, [0, DECK + 13.8, 0], { id: 'camcover', ar: 'غطا الكامات', en: 'Cam cover', explode: [0, 30, 0], group: 'cover', torque: 'مسامير الغطا: 10 N·m بالترتيب المتقاطع' });
  for (let i = 0; i < 8; i++) {
    const x = -15 + (i % 4) * 10, z = (i < 4 ? -6.4 : 6.4);
    bolt(root, [x, DECK + 15.9, z], 'y', { id: 'coverbolt' + i, ar: 'مسمار غطا كامات', torque: '10 N·m', seq: (i % 4) + 1, r: 0.45, len: 1.1, step: 7 });
  }
  add(root, cyl(2.3, 1.5, 28), M.plastic, [11, DECK + 16.1, 0], { id: 'oilcap', ar: 'غطا فتحة الزيت', en: 'Oil filler cap', explode: [0, 30, 0], group: 'cover', torque: 'غطا الزيت: بيتلف بالإيد' });
  for (let i = 0; i < 5; i++) {                    // machined ribs across the cam cover
    add(root, box(34, 0.5, 1.0), M.plastic, [0, DECK + 15.4, -6 + i * 3], { id: 'coverrib' + i, ar: 'نتوء غطا الكامات', en: 'Cam cover rib', explode: [0, 30, 0], group: 'cover' });
  }
  X.forEach((x, i) => {
    add(root, cyl(1.5, 4.2), M.rubber, [x, DECK + 12.4, 3.2], { id: 'coil' + i, ar: 'كويل ' + (i + 1), en: 'Ignition coil ' + (i + 1), explode: [0, 28, 4], group: 'ignition', torque: 'مسمار الكويل: 8 N·m' });
    add(root, cyl(0.55, 2.2), M.chrome, [x, DECK + 10.0, 3.2], { id: 'plug' + i, ar: 'بوجيه ' + (i + 1), en: 'Spark plug ' + (i + 1), explode: [0, 26, 4], group: 'ignition', torque: 'البوجيه: 25 N·m على بلوك ألومنيوم — متشدّش زيادة' });
  });

  // ---- 8. timing chain set at the front face
  STEP = 8;
  add(root, cyl(6.2, 1.0, 40), M.steel, [-19.6, 0, 0], { rot: [0, 0, Math.PI / 2], id: 'cranksprocket', ar: 'ترس الكرنك', en: 'Crankshaft sprocket', explode: [-6, 0, 0], group: 'timing', torque: 'مسمار الترس: 120 N·m + زاوية' });
  add(root, cyl(4.4, 1.0, 40), M.steel, [-19.6, DECK + 9.4, 2.4], { rot: [0, 0, Math.PI / 2], id: 'camsprocket', ar: 'ترس الكامات', en: 'Camshaft sprocket', explode: [-6, 0, 2], group: 'timing', torque: 'مسمار ترس الكامات: 60 N·m' });
  add(root, cyl(3.0, 0.9, 32), M.steel, [-19.6, DECK + 9.4, -2.4], { rot: [0, 0, Math.PI / 2], id: 'camsprocket2', ar: 'ترس كامات العادم', en: 'Exhaust cam sprocket', explode: [-6, 0, -2], group: 'timing' });
  add(root, cyl(2.2, 1.2, 24), M.steel, [-19.6, -2, -7], { rot: [0, 0, Math.PI / 2], id: 'idler', ar: 'ترس شداد', en: 'Idler', explode: [-6, -1, -4], group: 'timing' });
  const chain = new THREE.Group();
  const linkPts = [];
  for (let i = 0; i <= 60; i++) {
    const t = i / 60;
    const ang = t * Math.PI * 2;
    const rr = 1;
    const px = -19.6;
    const py = 1.5 + Math.sin(ang) * (DECK + 6) * 0.5 + 0;
    const pz = Math.cos(ang) * 8.4;
    linkPts.push(new THREE.Vector3(px, Math.max(-6, py), pz));
  }
  for (let i = 0; i < 64; i++) {                    // chain links around both sprockets
    const t = i / 64, a = t * Math.PI * 2;
    const y = 10.2 + Math.sin(a) * 10.6;
    const z = Math.cos(a) * 7.0;
    const m2 = add(root, box(0.7, 1.5, 0.9), M.steel, [-19.6, y, z], { id: 'link' + i, ar: 'لينك سير التوقيت', en: 'Timing chain link', explode: [-5, 0, 0], group: 'timing', torque: 'سير التوقيت بيتشد بضابط الشد — مفيش عزم مسامير' });
    m2.rotation.x = i % 2 ? Math.PI / 2 : 0;
  }
  add(root, box(2.4, 5.0, 2.4), M.aluCast, [-19.6, 2.0, 9.2], { id: 'tensioner', ar: 'ضابط شد السير', en: 'Chain tensioner', explode: [-5, 1, 5], group: 'timing', torque: 'مسمار الشداد: 25 N·m' });
  add(root, box(2.4, 5.0, 2.4), M.aluCast, [-19.6, 2.0, -9.2], { id: 'guide', ar: 'دليل السير', en: 'Chain guide', explode: [-5, 1, -5], group: 'timing', torque: 'مسمار الدليل: 25 N·m' });
  add(root, rbox(1.6, 30, 20, 0.6), M.aluCast, [-21.6, 1, 0], { id: 'timingcover', ar: 'غطا سير التوقيت', en: 'Timing cover', explode: [-9, 0, 0], group: 'timing', torque: 'مسامير الغطا: 12 N·m' });

  // ---- 9. ancillaries: water pump, thermostat, manifolds, injectors, sensors
  STEP = 9;
  add(root, cyl(4.4, 5.0), M.aluCast, [-16, -2, 12.4], { rot: [Math.PI / 2, 0, 0], id: 'waterpump', ar: 'مضخة الميه', en: 'Water pump', explode: [0, -2, 8], group: 'cooling', torque: 'مسامير المضخة: 20 N·m' });
  add(root, box(6, 4, 4), M.aluCast, [-4, DECK + 6, 12.4], { id: 'thermostat', ar: 'بيت الثرموستات', en: 'Thermostat housing', explode: [0, 8, 6], group: 'cooling', torque: 'مسامير البيت: 18 N·m' });
  add(root, cyl(2.6, 26), M.aluCast, [0, DECK + 14, -11.5], { rot: [0, 0, Math.PI / 2], id: 'plenum', ar: 'بلاك السحب', en: 'Intake plenum', explode: [0, 14, -8], group: 'intake', torque: 'مسامير المانيفولد: 22 N·m' });
  X.forEach((x, i) => {
    add(root, tube([new THREE.Vector3(x, DECK + 12.5, -9.5), new THREE.Vector3(x, DECK + 12.5, -4.0), new THREE.Vector3(x, DECK + 8.6, -4.2)], 1.35, 20), M.aluCast, [0, 0, 0], { id: 'runner' + i, ar: 'مجرى سحب ' + (i + 1), en: 'Intake runner ' + (i + 1), explode: [0, 12, -6], group: 'intake' });
    add(root, cyl(0.75, 4.4), M.steel, [x, DECK + 8.6, -3.0], { rot: [Math.PI / 2, 0, 0], id: 'injector' + i, ar: 'بخاخ ' + (i + 1), en: 'Injector ' + (i + 1), explode: [0, 10, -4], group: 'fuel', torque: 'البخاخ: 15 N·m (أورينج جديد)' });
    add(root, tube([new THREE.Vector3(x, DECK + 3.0, 6.4), new THREE.Vector3(x, DECK + 2.0, 9.6), new THREE.Vector3(x, DECK - 4, 11.4)], 1.2, 18), M.hot, [0, 0, 0], { id: 'exrun' + i, ar: 'مجرى عادم ' + (i + 1), en: 'Exhaust runner ' + (i + 1), explode: [0, 6, 8], group: 'exhaust' });
  });
  add(root, cyl(2.0, 24), M.hot, [0, DECK - 1, 12.4], { rot: [0, 0, Math.PI / 2], id: 'exmanifold', ar: 'مانيفولد العادم', en: 'Exhaust manifold', explode: [0, 2, 10], group: 'exhaust', torque: 'مسامير العادم: 30 N·m على البارد' });
  add(root, cyl(1.1, 3.2), M.plastic, [14, DECK + 6, 8.6], { rot: [Math.PI / 2, 0, 0], id: 'maf', ar: 'حساس تدفق الهوا (MAF)', en: 'MAF sensor', explode: [4, 8, 4], group: 'sensors', torque: 'مسمار الحساس: 8 N·m' });
  add(root, cyl(1.1, 3.2), M.plastic, [10, DECK + 3, -8.4], { rot: [Math.PI / 2, 0, 0], id: 'ckp', ar: 'حساس الكرنك (CKP)', en: 'Crank sensor', explode: [2, 2, -4], group: 'sensors', torque: 'مسمار الحساس: 8 N·m' });
  add(root, cyl(1.2, 2.6), M.plastic, [-8, DECK + 12, 6.4], { id: 'knock', ar: 'حساس تصفيق', en: 'Knock sensor', explode: [-2, 12, 4], group: 'sensors', torque: 'مسمار الحساس: 20 N·m' });
  add(root, cyl(1.3, 4.0), M.plastic, [16, -4, -8.4], { rot: [Math.PI / 2, 0, 0], id: 'o2', ar: 'حساس أكسجين', en: 'O2 sensor', explode: [4, -4, -4], group: 'sensors', torque: 'حساس الأكسجين: 45 N·m' });

  // ---- oil staining around the sump joint and the head gasket line
  const stainMat = new THREE.MeshStandardMaterial({ color: 0x1a1512, metalness: 0.2, roughness: 0.85, transparent: true, opacity: 0.75 });
  for (let i = 0; i < 7; i++) {
    const x = -15 + i * 5.0;
    add(root, box(4.2, 0.5, 0.9), stainMat, [x, -15.9, (i % 2 ? 1 : -1) * 7.9], { id: 'stain' + i, ar: 'أثر زيت', en: 'Oil stain', explode: [0, -18, 0], group: 'sump' });
  }
  for (let i = 0; i < 5; i++) {
    add(root, box(3.6, 0.45, 0.8), stainMat, [-13 + i * 6.5, DECK + 1.6, (i % 2 ? 1 : -1) * 9.2], { id: 'hstain' + i, ar: 'أثر زيت عند جوان الوش', en: 'Oil weep at head gasket', explode: [0, 10, 0], group: 'head' });
  }

  // ---- 10. flywheel
  STEP = 10;
  add(root, cyl(9.6, 1.1, 60), M.steel, [-24.6, PIN_Y, 0], { rot: [0, 0, Math.PI / 2], id: 'flywheel', ar: 'الحدافة', en: 'Flywheel', explode: [-12, -6, 0], group: 'flywheel', torque: 'مسامير الحدافة: 60 N·m + زاوية 90°' });
  add(root, cyl(2.6, 1.4, 24), M.steel, [-25.4, PIN_Y, 0], { rot: [0, 0, Math.PI / 2], id: 'clutchdisc', ar: 'قرص الدبرياج', en: 'Clutch disc', explode: [-14, -6, 0], group: 'flywheel' });
  for (let i = 0; i < 6; i++) {
    const a = (i / 6) * Math.PI * 2;
    bolt(root, [-24.9, PIN_Y + Math.cos(a) * 7.4, Math.sin(a) * 7.4], 'x', { id: 'flybolt' + i, ar: 'مسمار حدافة', torque: '60 N·m + 90°', seq: i + 1, r: 0.5, len: 1.6, step: 10 });
  }
  return root;
}

export const STEPS = [
  'بلوك الأسطوانات والأسطوانات',
  'عمود الكرنك',
  'كراسي المحامل ومساميرها',
  'البيلات والبساتم والحلقات',
  'الكارتير وجوانه وطبة الزيت',
  'جوان الوش ووش السلندر ومساميره',
  'الصمامات والسوست والكامات',
  'غطا الكامات والكويلات والبوجيهات',
  'سير التوقيت والتروس والشداد',
  'مضخة الميه والمانيفولدات والبخاخات والحساسات',
  'الحدافة وقرص الدبرياج',
];

// ---------------------------------------------------------------- viewer
const MAXSTEP = STEPS.length - 1;
// where each step parks once removed: a direction and a travel distance per step
const STEPDIR = {
  1: [0, -1, 0.18],    // crankshaft drops out of the bottom
  2: [0, -0.45, -1],   // main caps come out towards the viewer
  3: [1, 0.5, 0],      // rods, pistons and rings park in a row to the side
  4: [0, -1, 0],       // sump drops further down
  5: [0, 1, 0],        // head lifts
  6: [0, 1, 0.12],     // valves, springs, cams above the head
  7: [0, 1, 0.2],      // cam cover on top
  8: [-1, 0, 0],       // timing set off the front
  9: [0.25, 0.15, 1],  // manifolds, pump, injectors, sensors to the other side
  10: [-1, 0, 0],      // flywheel off the back
};
const STEPTRAVEL = { 1: 26, 2: 17, 3: 31, 4: 36, 5: 26, 6: 33, 7: 40, 8: 27, 9: 24, 10: 35 };

function css(el, o) { Object.assign(el.style, o); return el; }

export function mount(host) {
  const W = () => host.clientWidth || 800, H = () => host.clientHeight || 520;
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: false, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.setSize(W(), H());
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.32;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  css(renderer.domElement, { display: 'block', width: '100%', height: '100%', borderRadius: '14px' });
  const canvasWrap = css(document.createElement('div'), { position: 'relative', width: '100%', height: '100%' });
  canvasWrap.appendChild(renderer.domElement);
  host.appendChild(canvasWrap);

  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0x0a0e13);
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  new RGBELoader().load(new URL('./engines/hdri/studio_1k.hdr', import.meta.url).href, (t) => {
    t.mapping = THREE.EquirectangularReflectionMapping;
    try { scene.environment = pmrem.fromTexture(t, 0.02); } catch (e) { /* keep the room env */ }
  }, undefined, () => { /* keep the room env */ });
  scene.environmentIntensity = 1.9;

  const camera = new THREE.PerspectiveCamera(38, W() / H(), 0.5, 900);
  camera.position.set(46, 30, 52);
  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true;
  controls.dampingFactor = 0.07;
  controls.minDistance = 26;
  controls.maxDistance = 240;
  controls.target.set(-2, 0, 0);

  const key = new THREE.DirectionalLight(0xfff2e0, 4.2);
  key.position.set(58, 96, 62);
  key.castShadow = true;
  key.shadow.mapSize.set(2048, 2048);
  key.shadow.camera.near = 20; key.shadow.camera.far = 320;
  key.shadow.camera.left = -90; key.shadow.camera.right = 90;
  key.shadow.camera.top = 90; key.shadow.camera.bottom = -90;
  key.shadow.bias = -0.0008;
  key.shadow.radius = 3;
  scene.add(key);
  const fill = new THREE.DirectionalLight(0x9fc4ff, 0.7); fill.position.set(-70, 40, -60); scene.add(fill);
  const rim = new THREE.DirectionalLight(0xffd9a8, 0.8); rim.position.set(-40, -30, 70); scene.add(rim);
  scene.add(new THREE.HemisphereLight(0xbdd7ff, 0x0d1218, 0.3));

  const floor = new THREE.Mesh(new THREE.CircleGeometry(140, 64),
    new THREE.MeshStandardMaterial({ color: 0x0a1017, roughness: 0.92, metalness: 0.05 }));
  floor.rotation.x = -Math.PI / 2;
  floor.position.y = -34;
  floor.receiveShadow = true;
  scene.add(floor);
  // soft contact shadow under the block
  const sc = document.createElement('canvas'); sc.width = sc.height = 256;
  const sg = sc.getContext('2d');
  const grd = sg.createRadialGradient(128, 128, 8, 128, 128, 126);
  grd.addColorStop(0, 'rgba(0,0,0,0.72)'); grd.addColorStop(0.55, 'rgba(0,0,0,0.28)'); grd.addColorStop(1, 'rgba(0,0,0,0)');
  sg.fillStyle = grd; sg.fillRect(0, 0, 256, 256);
  const contact = new THREE.Mesh(new THREE.PlaneGeometry(120, 90),
    new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(sc), transparent: true, depthWrite: false }));
  contact.rotation.x = -Math.PI / 2;
  contact.position.set(0, -33.6, 0);
  scene.add(contact);

  const engine = new THREE.Group();
  scene.add(engine);
  buildEngine(engine);

  // selection highlight
  const box3 = new THREE.Box3();
  const hl = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1),
    new THREE.MeshBasicMaterial({ color: 0xffc23d, wireframe: true, transparent: true, opacity: 0.9 }));
  hl.visible = false;
  scene.add(hl);
  const glow = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1),
    new THREE.MeshBasicMaterial({ color: 0xffb020, transparent: true, opacity: 0.12 }));
  glow.visible = false;
  scene.add(glow);

  // ---- UI
  const bar = css(document.createElement('div'), {
    position: 'absolute', left: '10px', right: '10px', bottom: '10px', display: 'flex',
    gap: '8px', flexWrap: 'wrap', alignItems: 'center', padding: '8px 10px',
    background: 'rgba(10,16,22,.82)', border: '1px solid #1e2a36', borderRadius: '12px',
    backdropFilter: 'blur(6px)', font: '13px/1.4 system-ui, sans-serif', color: '#cfd8e3',
  });
  canvasWrap.appendChild(bar);
  const info = css(document.createElement('div'), {
    position: 'absolute', top: '10px', right: '10px', maxWidth: '290px', padding: '10px 12px',
    background: 'rgba(10,16,22,.88)', border: '1px solid #24313f', borderRadius: '12px',
    font: '13px/1.6 system-ui, sans-serif', color: '#dbe4ee', display: 'none',
  });
  canvasWrap.appendChild(info);
  const tip = css(document.createElement('div'), {
    position: 'absolute', pointerEvents: 'none', display: 'none', padding: '6px 9px',
    background: 'rgba(8,13,19,.94)', border: '1px solid #2f3f4f', borderRadius: '9px',
    font: '12px/1.5 system-ui, sans-serif', color: '#dbe4ee', whiteSpace: 'nowrap', zIndex: 5,
  });
  canvasWrap.appendChild(tip);
  const stepLbl = css(document.createElement('div'), {
    position: 'absolute', top: '10px', left: '10px', padding: '8px 12px',
    background: 'rgba(10,16,22,.88)', border: '1px solid #24313f', borderRadius: '12px',
    font: '13px/1.5 system-ui, sans-serif', color: '#9fd6ff',
  });
  canvasWrap.appendChild(stepLbl);

  const btn = (label, fn) => {
    const b = document.createElement('button');
    b.textContent = label;
    css(b, { background: '#16212c', color: '#dbe4ee', border: '1px solid #2a3947', borderRadius: '9px', padding: '7px 11px', cursor: 'pointer', font: 'inherit' });
    b.onclick = fn;
    bar.appendChild(b);
    return b;
  };

  // explode slider
  const slider = document.createElement('input');
  slider.type = 'range'; slider.min = '0'; slider.max = String(MAXSTEP); slider.step = '0.02'; slider.value = '0';
  css(slider, { width: '150px', accentColor: '#ffc23d' });
  bar.appendChild(slider);

  let k = 0, playing = false, dir = 1, sel = null;

  function outFactor(step) {
    const s = MAXSTEP - step;
    return Math.min(1, Math.max(0, k - s));
  }
  function applyExplode() {
    const v = new THREE.Vector3();
    for (const m of PARTS) {
      const f = outFactor(m.userData.step);
      const e = m.userData.explode;
      let d;
      if (m.userData.group === 'fastener') {
        d = v.set(0, 1, 0).applyQuaternion(m.userData.home).multiplyScalar(1.7 * f);
      } else {
        // one direction and one travel distance per assembly step, so the teardown
        // spreads into a readable exploded diagram instead of a stack
        const sd = STEPDIR[m.userData.step] || [0, 0, 0];
        const tv = STEPTRAVEL[m.userData.step] || 0;
        d = v.set(sd[0], sd[1], sd[2]).normalize().multiplyScalar(tv * f);
      }
      m.position.copy(m.userData.base).add(d);
      m.visible = true;
    }
    slider.value = String(k);
    const done = Math.min(MAXSTEP, Math.ceil(k));
    stepLbl.innerHTML = k <= 0.001
      ? 'المحرك مجمّع بالكامل — اسحب الشريط أو دوس «فك خطوة»'
      : `مفكوك ${Math.round(k)} من ${MAXSTEP} خطوة · آخر خطوة: ${STEPS[MAXSTEP - done + 1] || STEPS[0]}`;
  }
  let camTween = null;
  function fitView(instant) {
    const b = new THREE.Box3();
    for (const m of PARTS) if (m.visible) b.expandByObject(m);
    if (b.isEmpty()) return;
    const c = b.getCenter(new THREE.Vector3());
    const sph = b.getBoundingSphere(new THREE.Sphere());
    const dist = Math.max(34, (sph.radius / Math.sin((camera.fov * Math.PI / 180) / 2)) * 0.62);
    const dir = new THREE.Vector3().subVectors(camera.position, controls.target);
    if (dir.lengthSq() < 0.01) dir.set(0.85, 0.5, 0.95);
    dir.normalize();
    const pos = c.clone().add(dir.multiplyScalar(dist));
    if (instant) { controls.target.copy(c); camera.position.copy(pos); camTween = null; }
    else camTween = { t: 0, fromPos: camera.position.clone(), toPos: pos, fromTgt: controls.target.clone(), toTgt: c };
  }
  function setK(nk) { k = Math.max(0, Math.min(MAXSTEP, nk)); applyExplode(); fitView(false); }
  slider.oninput = () => { k = parseFloat(slider.value); applyExplode(); };

  const seqWrap = css(document.createElement('div'), {
    position: 'absolute', inset: '0', pointerEvents: 'none', display: 'none', zIndex: 4 });
  canvasWrap.appendChild(seqWrap);
  let seqOn = false;
  const seqLabels = new Map();
  btn('أرقام المسامير', () => {
    seqOn = !seqOn;
    seqWrap.style.display = seqOn ? 'block' : 'none';
    if (!seqOn) for (const d of seqLabels.values()) d.style.display = 'none';
  });
  function drawSeq() {
    if (!seqOn) return;
    const r0 = renderer.domElement.getBoundingClientRect();
    let shown = 0;
    for (const m of FASTENERS) {
      if (shown >= 60) break;
      let d = seqLabels.get(m);
      if (!d) {
        d = css(document.createElement('div'), {
          position: 'absolute', font: '10px/1 system-ui, sans-serif', color: '#0a0e13',
          background: '#ffc23d', borderRadius: '7px', padding: '2px 4px', transform: 'translate(-50%,-50%)' });
        seqWrap.appendChild(d); seqLabels.set(m, d);
      }
      const p = m.getWorldPosition(new THREE.Vector3()).project(camera);
      d.textContent = String(m.userData.seq);
      d.style.left = ((p.x * 0.5 + 0.5) * r0.width) + 'px';
      d.style.top = ((-p.y * 0.5 + 0.5) * r0.height) + 'px';
      d.style.display = p.z > 1 ? 'none' : 'block';
      shown++;
    }
  }
  let walking = false;
  async function walkTorque() {
    if (walking) return;
    // the step that is currently being rebuilt: the highest one still fully out
    const step = Math.max(0, MAXSTEP - Math.ceil(k) + 1);
    const list = FASTENERS.filter((b) => b.userData.step === step).sort((a, b) => a.userData.seq - b.userData.seq);
    if (!list.length) { stepLbl.textContent = 'مفيش مسامير في الخطوة دي'; return; }
    walking = true;
    for (let i = 0; i < list.length; i++) {
      const b = list[i];
      const bx = new THREE.Box3().setFromObject(b);
      const sz = bx.getSize(new THREE.Vector3()), c2 = bx.getCenter(new THREE.Vector3());
      hl.scale.set(sz.x + 1.2, sz.y + 1.2, sz.z + 1.2); hl.position.copy(c2); hl.visible = true;
      glow.scale.copy(hl.scale).multiplyScalar(1.1); glow.position.copy(c2); glow.visible = true;
      stepLbl.textContent = `اربط بالترتيب: مسمار ${i + 1} من ${list.length} · ${b.userData.ar} · ${b.userData.torque}`;
      await new Promise((r) => setTimeout(r, 900));
    }
    stepLbl.textContent = 'خلصت ترتيب الربط على الخطوة دي. ركّب الخطوة اللي بعدها.';
    walking = false;
  }
  btn('اربط بالترتيب', walkTorque);
  btn('فك خطوة', () => setK(Math.floor(k + 0.001) + 1));
  btn('ركّب خطوة', () => setK(Math.ceil(k - 0.001) - 1));
  btn('فك تلقائي', () => { playing = true; dir = 1; });
  btn('تجميع تلقائي', () => { playing = true; dir = -1; });
  btn('رجّع زي ما كان', () => { playing = false; setK(0); camera.position.set(72, 46, 78); controls.target.set(-2, 0, 0); sel = null; info.style.display = 'none'; hl.visible = glow.visible = false; });

  // ---- picking
  const ray = new THREE.Raycaster();
  const ptr = new THREE.Vector2();
  let down = null;
  let hoverAt = 0;
  renderer.domElement.addEventListener('pointermove', (e) => {
    const now = performance.now();
    if (now - hoverAt < 55) return;
    hoverAt = now;
    const r0 = renderer.domElement.getBoundingClientRect();
    ptr.set(((e.clientX - r0.left) / r0.width) * 2 - 1, -((e.clientY - r0.top) / r0.height) * 2 + 1);
    ray.setFromCamera(ptr, camera);
    const h = ray.intersectObjects(PARTS.filter((m) => m.visible), true)[0];
    let o = h ? h.object : null;
    while (o && !o.userData.id) o = o.parent;
    if (!o) { tip.style.display = 'none'; return; }
    const u = o.userData;
    const seqTxt = u.group === 'fastener' ? `<span style="color:#ffc23d">ترتيب الربط ${u.seq}</span> · ` : '';
    tip.innerHTML = `${seqTxt}${u.ar}${u.torque ? ' · ' + u.torque : ''}`;
    tip.style.display = 'block';
    tip.style.left = Math.min(r0.width - 260, e.clientX - r0.left + 14) + 'px';
    tip.style.top = (e.clientY - r0.top + 14) + 'px';
  });
  renderer.domElement.addEventListener('pointerleave', () => { tip.style.display = 'none'; });
  renderer.domElement.addEventListener('pointerdown', (e) => { down = { x: e.clientX, y: e.clientY }; });
  renderer.domElement.addEventListener('pointerup', (e) => {
    if (!down) return;
    if (Math.hypot(e.clientX - down.x, e.clientY - down.y) > 5) return;
    const r = renderer.domElement.getBoundingClientRect();
    ptr.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
    ray.setFromCamera(ptr, camera);
    const hit = ray.intersectObjects(PARTS.filter((m) => m.visible), true)[0];
    if (!hit) return;
    let o = hit.object;
    while (o && !o.userData.id) o = o.parent;
    if (!o) return;
    sel = o;
    const u = o.userData;
    box3.setFromObject(o);
    const size = box3.getSize(new THREE.Vector3()), c = box3.getCenter(new THREE.Vector3());
    hl.scale.set(size.x + 0.6, size.y + 0.6, size.z + 0.6); hl.position.copy(c); hl.visible = true;
    glow.scale.copy(hl.scale).multiplyScalar(1.06); glow.position.copy(c); glow.visible = true;
    info.style.display = 'block';
    info.innerHTML = `<b style="color:#ffc23d">${u.ar}</b><br><span style="color:#8fa3b6">${u.en}</span>`
      + (u.torque ? `<div style="margin-top:6px;color:#9fd6ff">عزم / ضبط: ${u.torque}</div><div style="margin-top:4px;color:#6f8496;font-size:11.5px">رقم تعليمي للمقارنة — الرقم اللي تتربط بيه من كتالوج عربيتك</div>` : '')
      + (u.group === 'fastener' ? `<div style="margin-top:4px;color:#8fa3b6">ترتيب الربط: ${u.seq}</div>` : '')
      + `<div style="margin-top:6px;color:#6f8496;font-size:12px">خطوة ${MAXSTEP - u.step + 1} من ${MAXSTEP}</div>`;
  });

  const clock = new THREE.Clock();
  function loop() {
    requestAnimationFrame(loop);
    const dt = Math.min(0.05, clock.getDelta());
    if (playing) {
      k = Math.max(0, Math.min(MAXSTEP, k + dir * dt * 1.6));
      applyExplode();
      if (k >= MAXSTEP || k <= 0) playing = false;
    }
    if (camTween) {
      camTween.t = Math.min(1, camTween.t + dt * 1.9);
      const e2 = 1 - Math.pow(1 - camTween.t, 3);
      camera.position.lerpVectors(camTween.fromPos, camTween.toPos, e2);
      controls.target.lerpVectors(camTween.fromTgt, camTween.toTgt, e2);
      if (camTween.t >= 1) camTween = null;
    }
    drawSeq();
    if (sel) { glow.material.opacity = 0.09 + 0.05 * Math.sin(performance.now() / 260); }
    controls.update();
    renderer.render(scene, camera);
  }
  addEventListener('resize', () => {
    renderer.setSize(W(), H());
    camera.aspect = W() / H();
    camera.updateProjectionMatrix();
  });
  applyExplode();
  fitView(true);
  loop();
  return { scene, camera, setK, get k() { return k; } };
}

export function mountAll() {
  document.querySelectorAll('[data-engine]').forEach((el) => {
    if (el.getAttribute('data-mounted')) return;
    el.setAttribute('data-mounted', '1');
    try {
      mount(el);
    } catch (e) {
      // surface the failure on the page instead of an empty box
      el.innerHTML = '<pre style="color:#ff9a9a;font:12px/1.5 monospace;padding:14px;white-space:pre-wrap">ENG3D ERROR: '
        + String(e && e.message ? e.message : e) + '</pre>';
      console.error('[eng3d]', e);
    }
  });
}
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mountAll);
else mountAll();
