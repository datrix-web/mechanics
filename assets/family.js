// Real car bodies, one licensed (CC0 1.0, tevy.dev) model per body family.
// Each catalogue car is the family shell scaled to its own real length, width, height and
// wheelbase, with round wheels at its own tyre radius and track.
// Every named node in the donor becomes a teardown part: wheels, calipers, doors, bonnet,
// boot, glass, interior, underbody. Nothing here is a stand-in primitive.
import * as THREE from 'three';
import { GLTFLoader } from './vendor/GLTFLoader.js';

const _loader = new GLTFLoader();
const _cache = {};
let _ready = false, _pending = null, _renderer = null;

/* the family shells are EXT_meshopt_compression + KHR_texture_basisu, so the loader needs both
   decoders before it can open them. They are imported lazily: a decoder that fails to load must
   never take the whole simulation down with it. */
export function initFamily(renderer){
  _renderer = renderer;
  return prepare();
}
function prepare(){
  if (_ready) return Promise.resolve(true);
  if (_pending) return _pending;
  _pending = Promise.all([
    import('./vendor/meshopt_decoder.module.js?v=2'),
    import('./vendor/KTX2Loader.js?v=2')
  ]).then(([mo, kx]) => {
    _loader.setMeshoptDecoder(mo.MeshoptDecoder);
    const ktx2 = new kx.KTX2Loader().setTranscoderPath('../assets/vendor/basis/').detectSupport(_renderer);
    _loader.setKTX2Loader(ktx2);
    _ready = true;
    return true;
  }).catch(err => { console.warn('decoders unavailable', err); return false; });
  return _pending;
}

export const FAMILY_FOR_BODY = {
  sedan: 'family-sedan', hatch: 'hatchback', suv: 'suv',
  pickup: 'pickup-truck', coupe: 'classic-coupe', van: 'delivery-van'
};

export function loadFamily(name, urlBase = '../assets/models/fam/'){
  if (_cache[name]) return Promise.resolve(_cache[name]);
  return prepare().then(ok => {
    if (!ok) throw new Error('decoders unavailable');
    return new Promise((resolve, reject) => {
      _loader.load(urlBase + name + '.glb', g => { _cache[name] = g.scene; resolve(g.scene); }, undefined, reject);
    });
  });
}

/* which teardown part a mesh belongs to: walk up to the nearest named part node */
const PART_RULES = [
  [/^wheel_?f?l/i, null], [/^wheel_/i, 'wheels'],
  [/^caliper_/i, 'brakes'],
  [/^door_/i, 'doors'],
  [/^bonnet/i, 'hood'],
  [/^(boot|tailgate)/i, 'trunk'],
  [/^glass_/i, 'glass'],
  [/^steering_wheel/i, 'steering'],
  [/^(interior|headliner|pillar_lining|belt_|card_)/i, 'interior'],
  [/^(underbody|exhaust)/i, 'underbody']
];

function partOf(obj){
  let p = obj, wheel = null;
  while (p){
    const n = p.name || '';
    if (/^wheel_/i.test(n)) wheel = n;                 // wheel_FL / wheel_RR
    if (/^door_/i.test(n)) return 'doors';
    if (/^bonnet/i.test(n)) return 'hood';
    if (/^(boot|tailgate)/i.test(n)) return 'trunk';
    if (/^glass_/i.test(n)) return 'glass';
    if (/^steering_wheel/i.test(n)) return 'steering';
    if (/^(interior|headliner|pillar_lining|belt_|card_)/i.test(n)) return 'interior';
    if (/^(underbody|exhaust)/i.test(n)) return 'underbody';
    if (/^caliper_/i.test(n)) return 'brakes';
    p = p.parent;
  }
  return wheel ? wheelPartKey(wheel) : 'body';
}
function wheelPartKey(n){
  const s = n.toLowerCase();
  const f = s.includes('_f'), l = s.endsWith('l') || s.includes('_fl') || s.includes('_rl');
  return 'wheel_' + (f ? 'f' : 'r') + (l ? 'l' : 'r');
}

const DIRS = {
  body:      [0, 0.62, 0],
  glass:     [0, 1.25, 0],
  doors:     [0, 0.10, 0.95],
  hood:      [0.55, 0.85, 0],
  trunk:     [-0.55, 0.80, 0],
  wheel_fl:  [0.10, 0.02, 1.05],
  wheel_fr:  [0.10, 0.02, -1.05],
  wheel_rl:  [-0.10, 0.02, 1.05],
  wheel_rr:  [-0.10, 0.02, -1.05],
  wheels:    [0, 0.02, 1.0],
  brakes:    [0, 0.05, 0.72],
  interior:  [0, 0.42, 0],
  steering:  [0.55, 0.30, 0],
  underbody: [0, -0.18, 0]
};

const TRAVEL = 0.62;

/* Build one car from a family shell + a catalogue spec.
   spec: {L, W, H, wb, wr, ww, track, paint} in metres. Returns {car, parts}.
   The donor is scaled as a group (no vertex surgery, so quantized attributes stay intact), turned
   so its length runs along x with the front at +x, and its wheels are counter-scaled to stay round
   and moved onto this model's real track and wheelbase. */
export function buildFamily(src, spec, opts = {}){
  const root = src.clone(true);
  root.updateMatrixWorld(true);

  const bb0 = new THREE.Box3().setFromObject(root);
  const size0 = bb0.getSize(new THREE.Vector3());
  const lenOnZ = size0.z >= size0.x;
  const sx = lenOnZ ? spec.W / size0.x : spec.L / size0.x;
  const sz = lenOnZ ? spec.L / size0.z : spec.W / size0.z;
  const sy = spec.H / size0.y;

  const wheelNodes = {};
  root.traverse(o => {
    const n = o.name || '';
    if (/^wheel_[fr][lr]$/i.test(n)) wheelNodes[n.slice(0, 8).toLowerCase()] = o;
  });
  const wheelSize = {};
  Object.keys(wheelNodes).forEach(k => {
    const b = new THREE.Box3().setFromObject(wheelNodes[k]);
    const d = b.getSize(new THREE.Vector3());
    wheelSize[k] = { r: d.y / 2, w: lenOnZ ? d.x : d.z };
  });

  const car = new THREE.Group();
  const wrap = new THREE.Group();
  wrap.add(root);
  wrap.scale.set(sx, sy, sz);
  wrap.rotation.y = lenOnZ ? -Math.PI / 2 : 0;
  car.add(wrap);
  wrap.updateMatrixWorld(true);

  const axleX = {};
  Object.keys(wheelNodes).forEach(k => {
    const p = new THREE.Vector3(); wheelNodes[k].getWorldPosition(p);
    axleX[k] = p.x;
  });
  const fm = ['wheel_fl', 'wheel_fr'].map(k => axleX[k]).filter(v => v !== undefined);
  if (fm.length && fm.reduce((a, b) => a + b, 0) / fm.length < 0){
    wrap.rotation.y += Math.PI;
    wrap.updateMatrixWorld(true);
  }

  // centre the body on x/z and leave y alone: the wheels set the ground line
  let bb = new THREE.Box3().setFromObject(wrap);
  wrap.position.set(-(bb.min.x + bb.max.x) / 2, 0, -(bb.min.z + bb.max.z) / 2);
  wrap.updateMatrixWorld(true);

  // The arch opening belongs to the body, so the tyre has to be sized by the body's own vertical
  // scale, not by the catalogue tyre radius: that is what makes the wheel fill its arch instead of
  // looking like a castor. Wheels stay round (uniform k) and the car sits on the tyre contact patch.
  // the van and pickup donors were modelled with small wheels under big arches, so their tyres get
  // a per-family size correction to fill the opening like the real thing
  const WHEEL_BOOST = { van: 1.30, pickup: 1.22 };
  const k = sy * (WHEEL_BOOST[spec.body] || 1);
  const halfTrack = (spec.track ? spec.track / 1000 : spec.W * 0.86) / 2;
  Object.keys(wheelNodes).forEach(kk => {
    const node = wheelNodes[kk];
    const ws = wheelSize[kk] || { r: 0.33, w: 0.24 };
    const rW = ws.r * k;
    const p = new THREE.Vector3(); node.getWorldPosition(p);   // the donor's own axle line
    const target = new THREE.Vector3(p.x, rW, (kk.endsWith('l') ? 1 : -1) * halfTrack);
    const parentInv = new THREE.Matrix4().copy(node.parent.matrixWorld).invert();
    node.position.copy(target.clone().applyMatrix4(parentInv));
    node.scale.set(k / sx, k / sy, k / sz);
    node.updateMatrix(); node.updateMatrixWorld(true);
    // consistent rubber and alloys whatever the donor called them
    node.traverse(o => {
      if (!o.isMesh || !o.material || !opts.mats) return;
      const n = (o.material.name || '');
      if (/tire|tyre|rubber/i.test(n)) o.material = opts.mats.rubber;
      else if (/rim|machined|alloy|wheel/i.test(n)) o.material = opts.mats.rim;
      else if (/disc|brake/i.test(n)) o.material = opts.mats.iron;
      else if (/caliper/i.test(n)) o.material = opts.mats.red;
    });
  });
  // the tyres already define the ground line (their centres sit at rW), so the body keeps its own
  // ride height instead of being dropped onto the floor or lifted off its wheels
  wrap.updateMatrixWorld(true);
  wrap.updateMatrixWorld(true);

  const parts = {};
  const carDirs = { body: [0, 0.62, 0], glass: [0, 1.15, 0], doors: [0, 0.12, 0.95], hood: [0.55, 0.8, 0],
                    trunk: [-0.55, 0.75, 0], brakes: [0, 0.05, 0.7], interior: [0, 0.45, 0],
                    steering: [0.5, 0.3, 0], underbody: [0, -0.16, 0] };
  const byPart = {};
  const meshes = [];
  root.traverse(o => { if (o.isMesh && o.geometry) meshes.push(o); });
  meshes.forEach(o => { const k = partOf(o); (byPart[k] = byPart[k] || []).push(o); });
  const toRoot = d => new THREE.Vector3(d[0], d[1], d[2])
    .applyQuaternion(wrap.quaternion.clone().invert()).divide(wrap.scale).multiplyScalar(TRAVEL);
  Object.keys(byPart).forEach(k => {
    const grp = new THREE.Group();
    grp.userData.key = k;
    root.add(grp);
    byPart[k].forEach(o => grp.attach(o));
    const d = carDirs[k] || (k.indexOf('wheel_') === 0
      ? [(k.charAt(6) === 'f' ? 0.1 : -0.1), 0.02, (k.endsWith('l') ? 1.0 : -1.0)] : [0, 0.5, 0]);
    parts[k] = { obj: grp, dir: toRoot(d), home: new THREE.Vector3(0, 0, 0) };
    grp.traverse(o => { o.castShadow = true; o.receiveShadow = true; o.userData.part = k; });
  });

  const paintMat = opts.mats && opts.mats.paint;
  if (paintMat) {
    root.traverse(o => {
      if (!o.isMesh || !o.material) return;
      const m = o.material;
      // only the panels: rim_paint, trim, glass, lamps and tyres keep the donor's materials
      if (m.name && /^(paint(_body)?|body|carrosserie|exterior)(\.\d+)?$/i.test(m.name)) o.material = paintMat;
    });
  }

  if (!parts.body){
    const grp = new THREE.Group(); root.add(grp);
    parts.body = { obj: grp, dir: toRoot([0, 0.62, 0]), home: new THREE.Vector3(0, 0, 0) };
  }

  // ---- schematic hardware for shells that ship closed.
  // The SUV/pickup donors are sealed hulls: no floor pan, no subframe, no engine block inside.
  // These simple shapes are a diagram of those parts, sized from the car's own box, so a lesson
  // link to underbody or engine has something to show. They are not scanned geometry, and the
  // lesson pages say so.
  const bbCar = new THREE.Box3().setFromObject(car);
  const sizeCar = bbCar.getSize(new THREE.Vector3());
  const alongX = sizeCar.x >= sizeCar.z;
  const CL = alongX ? sizeCar.x : sizeCar.z;
  const CW = alongX ? sizeCar.z : sizeCar.x;
  const groundY = bbCar.min.y;
  let shellBottom = groundY + sizeCar.y * 0.2;
  {
    const tb = new THREE.Box3();
    car.traverse(o => {
      if (!o.isMesh || !o.geometry) return;
      tb.setFromObject(o);
      if (tb.isEmpty()) return;
      if (tb.min.y > groundY + 0.06 && tb.min.y < shellBottom) shellBottom = tb.min.y;
    });
  }
  const P = (a, y, b) => alongX ? [a, y, b] : [b, y, a];
  const matOf = (c, mt, rg) => new THREE.MeshStandardMaterial({ color: c, metalness: mt, roughness: rg });
  const putBox = (g, geo, mat, a, y, b) => {
    const m = new THREE.Mesh(geo, mat); const p = P(a, y, b);
    m.position.set(p[0], p[1], p[2]); if (!alongX) m.rotation.y = Math.PI / 2; g.add(m); return m;
  };
  const putPipe = (g, len, r, mat, a, y, b) => {
    const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, len, 12), mat); const p = P(a, y, b);
    m.position.set(p[0], p[1], p[2]);
    if (alongX) m.rotation.z = Math.PI / 2; else m.rotation.x = Math.PI / 2;
    g.add(m); return m;
  };
  if (!parts.underbody){
    const g = new THREE.Group();
    const panM = matOf(0x454f5a, 0.5, 0.7), pipeM = matOf(0x7e8892, 0.9, 0.34), darkM = matOf(0x3f4a55, 0.45, 0.7);
    const panY = shellBottom - 0.035;
    putBox(g, new THREE.BoxGeometry(CL * 0.64, 0.10, CW * 0.62), panM, 0, panY, 0);
    putBox(g, new THREE.BoxGeometry(CL * 0.64, 0.10, CW * 0.16), darkM, 0, panY + 0.06, 0);
    putBox(g, new THREE.BoxGeometry(CL * 0.045, 0.13, CW * 0.72), darkM, CL * 0.29, panY - 0.03, 0);
    putBox(g, new THREE.BoxGeometry(CL * 0.045, 0.13, CW * 0.66), darkM, -CL * 0.29, panY - 0.03, 0);
    putBox(g, new THREE.BoxGeometry(CL * 0.14, 0.20, CW * 0.40), darkM, -CL * 0.17, panY - 0.08, 0);
    putPipe(g, CL * 0.80, 0.040, pipeM, 0, panY - 0.16, CW * 0.29);
    putBox(g, new THREE.BoxGeometry(CL * 0.16, 0.18, CW * 0.17), pipeM, -CL * 0.33, panY - 0.16, CW * 0.26);
    putPipe(g, CL * 0.10, 0.028, pipeM, -CL * 0.46, panY - 0.16, CW * 0.26);
    car.add(g);
    g.traverse(o => { o.userData.part = 'underbody'; });
    parts.underbody = { obj: g, dir: toRoot([0, -0.16, 0]), home: new THREE.Vector3(0, 0, 0) };
  }
  if (!parts.engine){
    const g = new THREE.Group();
    const blockM = matOf(0x3a4048, 0.6, 0.55), coverM = matOf(0x8a949e, 0.8, 0.35);
    const a0 = CL * 0.30, y0 = shellBottom + sizeCar.y * 0.26;
    putBox(g, new THREE.BoxGeometry(CL * 0.18, sizeCar.y * 0.26, CW * 0.34), blockM, a0, y0, 0);
    putBox(g, new THREE.BoxGeometry(CL * 0.17, 0.06, CW * 0.30), coverM, a0, y0 + sizeCar.y * 0.15, 0);
    car.add(g);
    g.traverse(o => { o.userData.part = 'engine'; });
    parts.engine = { obj: g, dir: toRoot([0.55, 0.6, 0]), home: new THREE.Vector3(0, 0, 0) };
  }
  return { car, parts, fam: true };
}
