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
   spec: {L, W, H, wb, wr, ww, paint} in metres. Returns {car, parts}. */
export function buildFamily(src, spec, opts = {}){
  const root = src.clone(true);
  root.updateMatrixWorld(true);

  const bb0 = new THREE.Box3().setFromObject(root);
  const size0 = bb0.getSize(new THREE.Vector3());
  // work out which horizontal axis carries the length (donors are not all modelled the same way)
  const lenOnZ = size0.z >= size0.x;
  const sx = lenOnZ ? spec.W / size0.x : spec.L / size0.x;
  const sz = lenOnZ ? spec.L / size0.z : spec.W / size0.z;
  const sy = spec.H / size0.y;
  const S = new THREE.Matrix4().makeScale(sx, sy, sz);

  const ax = lenOnZ ? 'z' : 'x';                       // length axis in donor space
  const lo = (lenOnZ ? bb0.min.z : bb0.min.x) * (lenOnZ ? sz : sx);
  const hi = (lenOnZ ? bb0.max.z : bb0.max.x) * (lenOnZ ? sz : sx);

  // donor axle positions along the length axis, so the arches land on the real wheelbase
  const fAx = [], rAx = [];
  root.traverse(o => {
    const n = o.name || '';
    if (/^wheel_/i.test(n)){
      const p = new THREE.Vector3(); o.getWorldPosition(p); p.applyMatrix4(S);
      (/f/i.test(n.slice(6, 8)) ? fAx : rAx).push(lenOnZ ? p.z : p.x);
    }
  });
  const mean = a => a.reduce((x, y) => x + y, 0) / a.length;
  let b = fAx.length ? mean(fAx) : lo + (hi - lo) * 0.24;
  let c = rAx.length ? mean(rAx) : lo + (hi - lo) * 0.76;
  if (b > c){ const t = b; b = c; c = t; }
  const over = Math.max(0.1, spec.L - spec.wb);
  const B = lo + over * 0.45, C = B + spec.wb;
  const remap = v => {
    if (v <= b) return lo + (B - lo) * ((v - lo) / Math.max(1e-6, b - lo));
    if (v <= c) return B + (C - B) * ((v - b) / Math.max(1e-6, c - b));
    return C + (hi - C) * ((v - c) / Math.max(1e-6, hi - c));
  };

  // bake every mesh into one space: donor -> scaled -> length remapped -> length on z
  const toZ = new THREE.Matrix4().makeRotationY(Math.PI / 2);   // (x,y,z) -> (z, y, -x)
  const meshes = [];
  root.traverse(o => { if (o.isMesh && o.geometry && o.geometry.attributes.position) meshes.push(o); });
  const baked = meshes.map(o => {
    const g = o.geometry.clone();
    g.applyMatrix4(new THREE.Matrix4().multiplyMatrices(S, o.matrixWorld));
    const pos = g.attributes.position, v = new THREE.Vector3();
    for (let i = 0; i < pos.count; i++){
      v.fromBufferAttribute(pos, i);
      const t = lenOnZ ? v.z : v.x;
      if (t > lo && t < hi){
        const nt = remap(t);
        if (lenOnZ) v.z = nt; else v.x = nt;
      }
      pos.setXYZ(i, v.x, v.y, v.z);
    }
    if (!lenOnZ) g.applyMatrix4(toZ);
    g.computeVertexNormals();
    return { g, m: o.material, part: partOf(o) };
  });

  // ground it, centre it, and turn it so the front faces +x
  const norm = (list) => {
    const box = new THREE.Box3();
    list.forEach(x => { x.g.computeBoundingBox(); box.union(x.g.boundingBox); });
    return box;
  };
  let box = norm(baked);
  let frontX = 0, nF = 0;
  baked.forEach(x => { if (x.part === 'wheel_fl' || x.part === 'wheel_fr'){ x.g.computeBoundingBox(); frontX += (x.g.boundingBox.min.x + x.g.boundingBox.max.x) / 2; nF++; } });
  const flip = nF && frontX / nF < 0;
  const turn = new THREE.Matrix4().makeRotationY(flip ? Math.PI : 0).multiply(new THREE.Matrix4().makeRotationY(-Math.PI / 2));
  baked.forEach(x => x.g.applyMatrix4(turn));
  box = norm(baked);
  const shift = new THREE.Matrix4().makeTranslation(-(box.min.x + box.max.x) / 2, -box.min.y, -(box.min.z + box.max.z) / 2);
  baked.forEach(x => x.g.applyMatrix4(shift));

  // wheels: make each one round again and put it on this car's real radius, width and track
  const halfTrack = (spec.track ? spec.track / 1000 : spec.W * 0.86) / 2;
  const wheelBoxes = {};
  baked.forEach(x => {
    if (!x.part.startsWith('wheel_')) return;
    x.g.computeBoundingBox();
    (wheelBoxes[x.part] = wheelBoxes[x.part] || new THREE.Box3()).union(x.g.boundingBox);
  });
  const axleX = { wheel_fl: spec.wb / 2, wheel_fr: spec.wb / 2, wheel_rl: -spec.wb / 2, wheel_rr: -spec.wb / 2 };
  const sideZ = { wheel_fl: halfTrack, wheel_fr: -halfTrack, wheel_rl: halfTrack, wheel_rr: -halfTrack };
  baked.forEach(x => {
    if (!x.part.startsWith('wheel_')) return;
    const wb3 = wheelBoxes[x.part]; if (!wb3) return;
    const ctr = wb3.getCenter(new THREE.Vector3());
    const s = wb3.getSize(new THREE.Vector3());
    const kY = spec.wr / Math.max(1e-3, s.y / 2);       // disc plane is x-y, axle along z
    const kZ = spec.ww / Math.max(1e-3, s.z);
    const M = new THREE.Matrix4()
      .makeTranslation(ctr.x, ctr.y, ctr.z)
      .multiply(new THREE.Matrix4().makeScale(kY, kY, kZ))
      .multiply(new THREE.Matrix4().makeTranslation(-ctr.x, -ctr.y, -ctr.z));
    x.g.applyMatrix4(M);
    x.g.computeBoundingBox();
    const c2 = x.g.boundingBox.getCenter(new THREE.Vector3());
    x.g.applyMatrix4(new THREE.Matrix4().makeTranslation(
      axleX[x.part] - c2.x, spec.wr - c2.y, sideZ[x.part] - c2.z));
  });

  try {
    document.body.dataset.famdbg = JSON.stringify({
      size0: [size0.x, size0.y, size0.z].map(v => +v.toFixed(3)),
      scale: [sx, sy, sz].map(v => +v.toFixed(3)),
      lenOnZ, axles: [+b.toFixed(3), +c.toFixed(3)], span: [+lo.toFixed(3), +hi.toFixed(3)],
      final: [box.min.x, box.max.x, box.min.y, box.max.y, box.min.z, box.max.z].map(v => +v.toFixed(3)),
      parts: baked.reduce((a, x) => (a[x.part] = (a[x.part] || 0) + 1, a), {})
    });
  } catch(e){}
  // group into teardown parts
  const car = new THREE.Group();
  const parts = {};
  const mats = opts.mats;
  const paintMat = mats && mats.paint;
  baked.forEach(x => {
    const key = x.part;
    if (!parts[key]){
      const g = new THREE.Group();
      g.userData.key = key;
      const d = DIRS[key] || [0, 0.5, 0];
      parts[key] = { obj: g, dir: new THREE.Vector3(d[0], d[1], d[2]).multiplyScalar(TRAVEL), home: new THREE.Vector3(0, 0, 0) };
      car.add(g);
    }
    let mat = x.m;
    if (paintMat && mat && /paint|body|carrosserie|exterior/i.test(mat.name || '')) mat = paintMat;
    const m = new THREE.Mesh(x.g, mat);
    m.castShadow = true; m.receiveShadow = true;
    m.userData.part = key;
    parts[key].obj.add(m);
  });

  // a body needs to be there even if the donor names it oddly
  if (!parts.body){
    const g = new THREE.Group(); g.userData.key = 'body';
    parts.body = { obj: g, dir: new THREE.Vector3(0, 0.62 * TRAVEL, 0), home: new THREE.Vector3(0, 0, 0) };
    car.add(g);
  }
  return { car, parts, fam: true };
}
