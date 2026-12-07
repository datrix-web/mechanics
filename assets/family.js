// Real car bodies, one licensed (CC0 1.0, tevy.dev) model per body family.
// Each catalogue car is the family shell scaled to its own real length, width, height and
// wheelbase, with round wheels at its own tyre radius and track.
// Every named node in the donor becomes a teardown part: wheels, calipers, doors, bonnet,
// boot, glass, interior, underbody. Nothing here is a stand-in primitive.
import * as THREE from 'three';
import { GLTFLoader } from './vendor/GLTFLoader.js';

const _loader = new GLTFLoader();
const _cache = {};

export const FAMILY_FOR_BODY = {
  sedan: 'family-sedan', hatch: 'hatchback', suv: 'suv',
  pickup: 'pickup-truck', coupe: 'classic-coupe', van: 'delivery-van'
};

export function loadFamily(name, urlBase = '../assets/models/fam/'){
  if (_cache[name]) return Promise.resolve(_cache[name]);
  return new Promise((resolve, reject) => {
    _loader.load(urlBase + name + '.glb', g => { _cache[name] = g.scene; resolve(g.scene); }, undefined, reject);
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
  // donors are modelled with width on x, height on y, length on z
  const sx = spec.W / size0.x, sy = spec.H / size0.y, sz = spec.L / size0.z;
  const S = new THREE.Matrix4().makeScale(sx, sy, sz);

  // donor axle positions (front / rear) after the scale, so the arches land on the real wheelbase
  const fz = [], rz = [];
  root.traverse(o => {
    const n = o.name || '';
    if (/^wheel_/i.test(n)){
      const p = new THREE.Vector3(); o.getWorldPosition(p); p.applyMatrix4(S);
      (/f/i.test(n.slice(6, 8)) ? fz : rz).push(p.z);
    }
  });
  const mean = a => a.reduce((x, y) => x + y, 0) / a.length;
  const a = bb0.min.z * sz, d = bb0.max.z * sz;
  let b = fz.length ? mean(fz) : a + (d - a) * 0.24;
  let c = rz.length ? mean(rz) : a + (d - a) * 0.76;
  if (b > c){ const t = b; b = c; c = t; }
  const over = Math.max(0.1, spec.L - spec.wb);
  const B = a + over * 0.45, C = B + spec.wb;
  const remap = z => {
    if (z <= b) return a + (B - a) * ((z - a) / Math.max(1e-6, b - a));
    if (z <= c) return B + (C - B) * ((z - b) / Math.max(1e-6, c - b));
    return C + (d - C) * ((z - c) / Math.max(1e-6, d - c));
  };

  // bake every mesh into one space: donor -> scaled -> length remapped -> length on x, front at +x
  const rot = new THREE.Matrix4().makeRotationY(-Math.PI / 2);
  const meshes = [];
  root.traverse(o => { if (o.isMesh && o.geometry && o.geometry.attributes.position) meshes.push(o); });
  const baked = meshes.map(o => {
    const g = o.geometry.clone();
    g.applyMatrix4(new THREE.Matrix4().multiplyMatrices(S, o.matrixWorld));
    const pos = g.attributes.position, v = new THREE.Vector3();
    for (let i = 0; i < pos.count; i++){
      v.fromBufferAttribute(pos, i);
      if (v.z > a && v.z < d) v.z = remap(v.z);
      pos.setXYZ(i, v.x, v.y, v.z);
    }
    g.applyMatrix4(rot);
    g.computeVertexNormals();
    return { g, m: o.material, part: partOf(o) };
  });

  // ground it and centre it
  const box = new THREE.Box3();
  baked.forEach(x => { x.g.computeBoundingBox(); box.union(x.g.boundingBox); });
  const dx = -(box.min.x + box.max.x) / 2, dy = -box.min.y, dz = -(box.min.z + box.max.z) / 2;
  baked.forEach(x => x.g.applyMatrix4(new THREE.Matrix4().makeTranslation(dx, dy, dz)));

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
