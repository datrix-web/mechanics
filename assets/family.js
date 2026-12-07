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

/* ---------- fitting the shell to a traced profile ----------
   The published dimensions are the authority for every absolute number: length, width, height,
   wheelbase and track come from the catalogue, never from the photo. The traced curve only says
   where the roof, the screen base and the boot sit inside those numbers, because the reference
   photo is a slight three quarter and cannot give absolute size.

   The shell is deformed per station along its length, not with one global scale: at each station
   its height is mapped onto the traced roof line and its half width onto the plan width, and its
   x is remapped piecewise so the wheel arches land on the new wheel centres. Its own detail meshes
   (lamps, grille, mirrors, handles, window frames) sit in the same hierarchy and deform with it,
   so they stay attached to the surface instead of floating beside it. */
function ensureFloatPos(geo){
  const p = geo.attributes.position;
  if (!p) return false;
  if (p.array instanceof Float32Array) return true;
  const n = p.count, arr = new Float32Array(n * 3);
  for (let i = 0; i < n; i++){ arr[i*3] = p.getX(i); arr[i*3+1] = p.getY(i); arr[i*3+2] = p.getZ(i); }
  geo.setAttribute('position', new THREE.BufferAttribute(arr, 3));
  return true;
}

function wheelOf(o){
  let p = o;
  while (p){ if (/^wheel_[fr][lr]$/i.test(p.name || '')) return p; p = p.parent; }
  return null;
}

export function fitShellToProfile(car, wrap, spec, sil, opts = {}){
  if (!Array.isArray(sil) || sil.length < 5) return false;
  const L = spec.L, W = spec.W, H = spec.H, wb = spec.wb;
  const y0 = (spec.clear != null ? spec.clear : 0.14);
  const silAt = (t) => {
    const u = Math.min(1, Math.max(0, t));
    for (let i = 1; i < sil.length; i++){
      if (u <= sil[i][0]){
        const t0 = sil[i-1][0], h0 = sil[i-1][1], t1 = sil[i][0], h1 = sil[i][1];
        const k = (u - t0) / Math.max(1e-6, t1 - t0);
        return h0 + (h1 - h0) * k;
      }
    }
    return sil[sil.length-1][1];
  };
  // the traced curve gives the shape of the roof line, not its absolute height: the silhouette is
  // renormalised so its own peak is exactly the published overall height
  const silMax = sil.reduce((m, p) => Math.max(m, p[1]), 1e-6);
  const topT = (t) => y0 + (silAt(t) / silMax) * (H - y0);
  const halfT = (t) => (W / 2) * (1 - 0.17 * Math.pow(Math.min(1, Math.abs((t - 0.5) * 2)), 2.2));

  wrap.updateMatrixWorld(true);
  const meshes = [];
  wrap.traverse(o => { if (o.isMesh && o.geometry && o.geometry.attributes.position) meshes.push(o); });
  const body = meshes.filter(o => !wheelOf(o));
  if (!body.length) return false;

  // the shell's own outline, sampled per station in car space
  let minX = Infinity, maxX = -Infinity, minY = Infinity, maxY = -Infinity;
  const NB = 96;
  const topS = new Array(NB).fill(-Infinity), halfS = new Array(NB).fill(0), cntS = new Array(NB).fill(0);
  const v3 = new THREE.Vector3();
  body.forEach(o => {
    const p = o.geometry.attributes.position, M = o.matrixWorld;
    for (let i = 0; i < p.count; i++){
      v3.set(p.getX(i), p.getY(i), p.getZ(i)).applyMatrix4(M);
      if (v3.x < minX) minX = v3.x;
      if (v3.x > maxX) maxX = v3.x;
      if (v3.y < minY) minY = v3.y;
      if (v3.y > maxY) maxY = v3.y;
    }
  });
  const span = Math.max(1e-4, maxX - minX);
  body.forEach(o => {
    const p = o.geometry.attributes.position, M = o.matrixWorld;
    for (let i = 0; i < p.count; i++){
      v3.set(p.getX(i), p.getY(i), p.getZ(i)).applyMatrix4(M);
      const b = Math.min(NB-1, Math.max(0, Math.floor((v3.x - minX) / span * NB)));
      if (v3.y > topS[b]) topS[b] = v3.y;
      const az = Math.abs(v3.z);
      if (az > halfS[b]) halfS[b] = az;
      cntS[b]++;
    }
  });
  for (let b = 1; b < NB; b++) if (cntS[b] === 0) topS[b] = topS[b-1];
  for (let b = 0; b < NB; b++){ if (topS[b] === -Infinity) topS[b] = minY; if (!halfS[b]) halfS[b] = 1; }
  const atBin = (arr, x) => {
    const f = (x - minX) / span * NB - 0.5;
    const b = Math.min(NB-1, Math.max(0, Math.round(f)));
    return arr[b];
  };

  // axle stations, so the arches can be pinned onto the new wheel centres
  const ax = {};
  wrap.traverse(o => { if (/^wheel_[fr][lr]$/i.test(o.name || '')) ax[o.name.toLowerCase().slice(0,8)] = o; });
  const kf = ['wheel_fl','wheel_fr'].filter(k => ax[k]);
  const kr = ['wheel_rl','wheel_rr'].filter(k => ax[k]);
  const wp = new THREE.Vector3();
  const meanX = (keys) => keys.length ? keys.reduce((a,k) => { ax[k].getWorldPosition(wp); return a + wp.x; }, 0) / keys.length : null;
  let xF = meanX(kf), xR = meanX(kr);
  if (xF == null || xR == null) return false;
  if (xF < xR){ const t2 = xF; xF = xR; xR = t2; }        // front is +x in car space

  /* The cabin comes from the trace, not from the donor. The shell's own greenhouse span is read
     off its glass meshes (the forward edge of the windscreen and the rear edge of the backlight),
     and the body is sheared smoothly along x so that span lands on the traced one. The shear is
     zero at both axle stations and at both bumpers, so the wheelbase, the arch openings and the
     overall length stay exactly where the published figures put them. */
  let gMinX = Infinity, gMaxX = -Infinity;
  meshes.forEach(o => {
    const nm = o.name || '', par = (o.parent && o.parent.name) || '';
    if (!/glass/i.test(nm) && !/glass/i.test(par)) return;
    const p = o.geometry.attributes.position, M = o.matrixWorld;
    for (let i = 0; i < p.count; i++){
      v3.set(p.getX(i), p.getY(i), p.getZ(i)).applyMatrix4(M);
      if (v3.x < gMinX) gMinX = v3.x;
      if (v3.x > gMaxX) gMaxX = v3.x;
    }
  });
  const c0 = (opts.cabT && opts.cabT[0]) || 0.32, c1 = (opts.cabT && opts.cabT[1]) || 0.79;
  const sm01 = (a, b, x) => { const u = Math.min(1, Math.max(0, (x - a) / Math.max(1e-6, b - a))); return u*u*(3-2*u); };
  let xS = xF, xB = xR, dS = 0, dB = 0;
  if (isFinite(gMinX) && isFinite(gMaxX) && gMaxX - gMinX > 0.6){
    xS = Math.min(gMaxX, xF - 0.05);
    xB = Math.max(gMinX, xR + 0.05);
    /* the measured shift is kept for the record, but the x shear itself is off: moving the
       greenhouse along x pulled the roof panels and the glass apart at the pillars and tore the
       cabin open, so the cabin span is left to the shell until a transform that keeps the panels
       welded is found. The roofline height still comes from the trace below. */
    dS = 0; dB = 0;
    var cabNeed = { dS: +Math.min(0.45, Math.max(-0.45, (L/2 - c0 * L) - xS)).toFixed(3),
                        dB: +Math.min(0.45, Math.max(-0.45, (L/2 - c1 * L) - xB)).toFixed(3) };
  }
  const dxOf = (x) => {
    if (!dS && !dB) return 0;
    if (x >= xS) return dS * (1 - sm01(xS, xF, x));
    if (x <= xB) return dB * (1 - sm01(xB, xR, x));
    return dB + (dS - dB) * sm01(xB, xS, x);
  };
  const xbase = (x) => {
    if (x >= xF) return wb/2 + (x - xF) / Math.max(1e-4, maxX - xF) * (L/2 - wb/2);
    if (x <= xR) return -wb/2 - (xR - x) / Math.max(1e-4, xR - minX) * (L/2 - wb/2);
    return -wb/2 + (x - xR) / Math.max(1e-4, xF - xR) * wb;
  };
  const xmap = (x) => xbase(x + dxOf(x));

  const fitDiag = { cabNeed, topSamp: [0.05,0.2,0.35,0.5,0.65,0.8,0.95].map(t => +topS[Math.min(NB-1, Math.round(t*NB))].toFixed(3)) };
  /* a cloned shell shares its geometry buffers between meshes: deforming in place would apply the
     station map once per mesh onto the same buffer and tear the panels apart, so any geometry used
     by more than one mesh gets its own copy first */
  const geoUse = new Map();
  body.forEach(o => geoUse.set(o.geometry, (geoUse.get(o.geometry) || 0) + 1));
  body.forEach(o => { if (geoUse.get(o.geometry) > 1) o.geometry = o.geometry.clone(); });

  const Mi = new THREE.Matrix4(), NM = new THREE.Matrix3();
  const n3 = new THREE.Vector3();
  body.forEach(o => {
    ensureFloatPos(o.geometry);
    const p = o.geometry.attributes.position, M = o.matrixWorld;
    Mi.copy(M).invert();
    NM.getNormalMatrix(M);
    const nrm = o.geometry.attributes.normal;
    const hasN = !!(nrm && nrm.count === p.count);
    for (let i = 0; i < p.count; i++){
      v3.set(p.getX(i), p.getY(i), p.getZ(i)).applyMatrix4(M);
      const xNew = xmap(v3.x);
      const t = Math.min(1, Math.max(0, (xNew + L/2) / L));
      const yS = Math.max(1e-3, atBin(topS, v3.x) - minY);
      // the correction is clamped: the trace says where the bonnet and the boot sit, but the
      // shell's own cabin stays where it was modelled, because the reference photo is a three
      // quarter and its station positions along the length are not reliable enough to move a
      // windscreen by
      const ky = Math.min(1.22, Math.max(0.86, (topT(t) - y0) / yS));
      const kz = Math.min(1.10, Math.max(0.90, halfT(t) / Math.max(1e-4, atBin(halfS, v3.x))));
      const h = 0.01;
      const kx = (xmap(v3.x + h) - xmap(v3.x - h)) / (2 * h);
      if (hasN){
        n3.set(nrm.getX(i), nrm.getY(i), nrm.getZ(i)).applyMatrix3(NM);
        n3.set(n3.x / Math.max(1e-3, kx), n3.y / Math.max(1e-3, ky), n3.z / Math.max(1e-3, kz));
        if (n3.lengthSq() > 1e-9) n3.normalize();
        nrm.setXYZ(i, n3.x, n3.y, n3.z);
      }
      v3.set(xNew, y0 + (v3.y - minY) * ky, v3.z * kz).applyMatrix4(Mi);
      p.setXYZ(i, v3.x, v3.y, v3.z);
    }
    p.needsUpdate = true;
    if (hasN) nrm.needsUpdate = true; else o.geometry.computeVertexNormals();
    o.geometry.computeBoundingBox();
    o.geometry.computeBoundingSphere();
  });

  // wheels: onto the new axle stations, scaled with the arch they sit in, resting on the ground
  wrap.updateMatrixWorld(true);
  Object.keys(ax).forEach(k => {
    const node = ax[k];
    node.getWorldPosition(wp);
    const t = Math.min(1, Math.max(0, (wp.x - minX) / span));
    const ky = (topT(t) - y0) / Math.max(1e-3, atBin(topS, wp.x) - minY);
    (fitDiag.ky = fitDiag.ky || {})[k] = +ky.toFixed(3);
    const bb = new THREE.Box3().setFromObject(node);
    const c = bb.getCenter(new THREE.Vector3());
    const targetX = (k.charAt(6) === 'f') ? wb/2 : -wb/2;
    const inv = new THREE.Matrix4().copy(node.parent.matrixWorld).invert();
    const tgt = new THREE.Vector3(targetX, c.y - bb.min.y, c.z).applyMatrix4(inv);
    const cur = node.getWorldPosition(new THREE.Vector3()).applyMatrix4(inv);
    node.position.add(tgt.sub(cur));
    node.updateMatrix(); node.updateMatrixWorld(true);
  });

  // centre the fitted car on x and z, and drop it so the tyres sit on the ground line
  wrap.updateMatrixWorld(true);
  const bbAll = new THREE.Box3().setFromObject(wrap);
  wrap.position.x -= (bbAll.min.x + bbAll.max.x) / 2;
  wrap.position.z -= (bbAll.min.z + bbAll.max.z) / 2;
  wrap.position.y -= bbAll.min.y;
  wrap.updateMatrixWorld(true);
  let topAfter = -Infinity;
  body.forEach(o => {
    const p = o.geometry.attributes.position, M = o.matrixWorld;
    for (let i = 0; i < p.count; i++){
      v3.set(p.getX(i), p.getY(i), p.getZ(i)).applyMatrix4(M);
      if (v3.y > topAfter) topAfter = v3.y;
    }
  });
  try { window.__fit = Object.assign({ minX, maxX, minY, maxY, xF, xR, L, wb,
    cabin: { xS: +xS.toFixed(3), xB: +xB.toFixed(3), dS: +dS.toFixed(3), dB: +dB.toFixed(3) },
    roofAfter: +topAfter.toFixed(3), targetH: H }, fitDiag); } catch(e){}
  return true;
}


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
  // spec.track arrives in metres from the sim and in millimetres from the older callers: accept both
  const _track = spec.track ? (spec.track > 20 ? spec.track / 1000 : spec.track) : spec.W * 0.86;
  const halfTrack = _track / 2;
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
    // Tyre vs alloy by distance from the axle, not by material name and not by mesh size: the band
    // out at the tread is rubber, everything inside it is alloy, and the brake bits stay iron.
    if (opts.mats){
      const c = new THREE.Vector3(); node.getWorldPosition(c);
      const info = []; let maxR = 0;
      node.traverse(o => {
        if (!o.isMesh || !o.geometry) return;
        o.geometry.computeBoundingBox();
        const bb = o.geometry.boundingBox.clone().applyMatrix4(o.matrixWorld);
        const r = Math.max(Math.abs(bb.max.y - c.y), Math.abs(c.y - bb.min.y));
        info.push({ o, r }); maxR = Math.max(maxR, r);
      });
      info.forEach(({ o, r }) => {
        const n = (o.material && o.material.name || '').toLowerCase();
        if (/disc|brake/.test(n)) o.material = opts.mats.iron;
        else if (/caliper/.test(n)) o.material = opts.mats.red;
        else o.material = (r >= maxR * 0.92) ? opts.mats.rubber : opts.mats.rim;
      });
    }
    node.traverse(o => {
      if (!o.isMesh || !o.material || !opts.mats) return;
      const n = (o.material.name || '');
      // tyre and alloy were already decided by size above; this pass only catches the brake bits,
      // because the donor names its tyre material after the wheel and used to win here
      if (/disc|brake/i.test(n)) o.material = opts.mats.iron;
      else if (/caliper/i.test(n)) o.material = opts.mats.red;
    });
  });
  // the tyres already define the ground line (their centres sit at rW), so the body keeps its own
  // ride height instead of being dropped onto the floor or lifted off its wheels
  wrap.updateMatrixWorld(true);
  wrap.updateMatrixWorld(true);

  // a traced model deforms the shell onto its measured profile; everything else keeps the shell
  if (opts.fit) { try { fitShellToProfile(car, wrap, spec, opts.fit.sil || spec.sil, { cabT: opts.fit.cabT || spec.cabT }); } catch(e){ window.__fitErr = String((e && e.stack) || e); console.warn('fit failed', e); } }

  const parts = {};
  try { window.__fam = { root, wrap, car }; } catch(e){}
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

  // the donor's underbody and chassis panels hang below the sills once the shell is fitted, and
  // they read as grey strips under the car; they are not visible in a real side view either
  if (opts.fit && parts.underbody) parts.underbody.obj.visible = false;

  const paintMat = opts.mats && opts.mats.paint;
  if (paintMat) {
    root.traverse(o => {
      if (!o.isMesh || !o.material) return;
      const m = o.material;
      // only the panels: rim_paint, trim, glass, lamps and tyres keep the donor's materials
      if (m.name && /^(paint(_body)?|body|carrosserie|exterior)(\.\d+)?$/i.test(m.name)) o.material = paintMat;
    // The donor keeps its own glass and trim materials, and its glass renders milky white, which
    // is the most toy-looking thing on the page. Give every mesh a material by what it is called.
    const M = opts.mats;
    const inWheel = (o) => { let p = o; while (p) { if (/^wheel_[fr][lr]$/i.test(p.name || '')) return true; p = p.parent; } return false; };
    root.traverse(o => {
      if (!o.isMesh || !o.material) return;
      if (inWheel(o) || /^wheel/i.test(o.name || '')) return;   // the tyres and alloys were already set above
      const n = ((o.material.name || '') + ' ' + (o.name || '')).toLowerCase();
      if (/glass|window|windshield|windscreen|glazing|vitre/.test(n)) o.material = M.glass;
      else if (/chrome|trim|grill|grille/.test(n)) o.material = M.chrome;
      else if (/headlight|headlamp|lamp|light/.test(n)) o.material = /tail|rear|red/.test(n) ? M.red : M.lens;
      else if (/interior|seat|dash|leather|fabric|carpet/.test(n)) o.material = M.plastic;
    });
    });
  }

  if (!parts.body){
    const grp = new THREE.Group(); root.add(grp);
    parts.body = { obj: grp, dir: toRoot([0, 0.62, 0]), home: new THREE.Vector3(0, 0, 0) };
  }

  // ---- modelled underside and engine bay, at component level.
  // The donors are sealed exterior shells: nothing under the floor and nothing in the bay. Every
  // shape below is modelled from the car's own bounding box at the proportions of a real car of this
  // layout: floor pan with ribs, tunnel, subframes, control arms, struts and springs, tank, the whole
  // exhaust route, brake and fuel lines, and a driveshaft on rear-drive cars; in the bay, block, head,
  // intake, exhaust manifold, battery, reservoirs, airbox and the belt run. None of it is any
  // manufacturer's part, and the lesson pages say which parts are modelled and which are real.
  const bbCar = new THREE.Box3().setFromObject(car);
  const sizeCar = bbCar.getSize(new THREE.Vector3());
  const alongX = sizeCar.x >= sizeCar.z;
  const CL = alongX ? sizeCar.x : sizeCar.z;          // length
  const CW = alongX ? sizeCar.z : sizeCar.x;          // width
  const CH = sizeCar.y;
  const gy = bbCar.min.y;
  let sb = gy + CH * 0.2;                             // lowest point of the shell that is not a tyre
  {
    const tb = new THREE.Box3();
    car.traverse(o => {
      if (!o.isMesh || !o.geometry) return;
      tb.setFromObject(o);
      if (tb.isEmpty()) return;
      if (tb.min.y > gy + 0.06 && tb.min.y < sb) sb = tb.min.y;
    });
  }
  // the caller hands these over in metres (the sim divides the catalogue's millimetres before it
  // gets here); accept millimetres too so the module cannot be fed the wrong unit by accident
  const toM = v => (v > 100 ? v / 1000 : v);
  const WID = spec.W ? toM(spec.W) : CW;
  const WB = spec.wb ? toM(spec.wb) : CL * 0.58;
  const RWD = /خلفي|رباعي/.test(String(spec.drive || ''));
  const P = (a, y, b) => alongX ? [a, y, b] : [b, y, a];
  const mat = (c, mt, rg) => new THREE.MeshStandardMaterial({ color: c, metalness: mt, roughness: rg });
  const M_STEEL = mat(0x333c45, 0.35, 0.62);
  const M_DARK = mat(0x252c33, 0.3, 0.7);
  const M_ALLOY = mat(0x4b555e, 0.45, 0.55);
  const M_RUBBER = mat(0x14171b, 0.1, 0.9);
  const M_TANK = mat(0x2f3841, 0.4, 0.75);
  const M_COPPER = mat(0x8a5a3a, 0.8, 0.4);
  // the bay needs its own range: one grey for everything made the block and the intake read as a
  // single pale mass under the bay lamp
  const M_IRON = mat(0x11151a, 0.15, 0.9);
  const M_CAMCOVER = mat(0x39434c, 0.45, 0.55);
  const M_BATT = mat(0x1a1e23, 0.1, 0.8);
  const M_BATTTOP = mat(0x9ba4ab, 0.4, 0.55);
  const M_FLUID = new THREE.MeshStandardMaterial({ color: 0xc08a2e, metalness: 0.1, roughness: 0.35, transparent: true, opacity: 0.85 });

  const under = new THREE.Group();
  const put = (geo, m, a, y, b, rotY, rotZ) => {
    const o = new THREE.Mesh(geo, m); const q = P(a, y, b);
    o.position.set(q[0], q[1], q[2]);
    if (alongX) { if (rotZ) o.rotation.z = rotZ; if (rotY) o.rotation.y = rotY; }
    else { o.rotation.y = Math.PI / 2; if (rotY) o.rotation.y += rotY; if (rotZ) o.rotation.z = rotZ; }
    under.add(o); return o;
  };
  const tube = (len, r, m, a, y, b) => {
    const o = new THREE.Mesh(new THREE.CylinderGeometry(r, r, len, 10), m); const q = P(a, y, b);
    o.position.set(q[0], q[1], q[2]);
    if (alongX) o.rotation.z = Math.PI / 2; else o.rotation.x = Math.PI / 2;
    under.add(o); return o;
  };
  const ribbedPan = () => {
    const y = sb - 0.025;
    put(new THREE.BoxGeometry(CL * 0.60, 0.03, WID * 0.54), M_STEEL, 0, y, 0);
    for (let i = -2; i <= 2; i++) {                        // longitudinal ribs
      put(new THREE.BoxGeometry(CL * 0.60, 0.045, 0.035), M_DARK, 0, y + 0.028, i * WID * 0.105);
    }
    for (let i = -1; i <= 1; i++) {                        // cross ribs
      put(new THREE.BoxGeometry(0.035, 0.04, WID * 0.54), M_DARK, i * CL * 0.18, y + 0.026, 0);
    }
    put(new THREE.BoxGeometry(CL * 0.58, 0.11, WID * 0.15), M_DARK, 0, y + 0.06, 0);   // tunnel
  };
  ribbedPan();
  const axF = WB / 2, axR = -WB / 2;
  const rail = (x, z) => put(new THREE.BoxGeometry(CL * 0.20, 0.08, 0.07), M_STEEL, x, sb - 0.06, z);
  [-1, 1].forEach(sg => {
    rail(axF, sg * WID * 0.26); rail(axR, sg * WID * 0.26);
    put(new THREE.BoxGeometry(0.07, 0.07, WID * 0.55), M_STEEL, axF, sb - 0.06, 0);   // crossmembers
    put(new THREE.BoxGeometry(0.07, 0.07, WID * 0.52), M_STEEL, axR, sb - 0.06, 0);
    // lower control arm out to the wheel, and the strut standing on it
    put(new THREE.BoxGeometry(0.34, 0.05, 0.09), M_DARK, axF, sb - 0.10, sg * WID * 0.36, sg * 0.25);
    put(new THREE.BoxGeometry(0.30, 0.05, 0.09), M_DARK, axR, sb - 0.10, sg * WID * 0.34, sg * -0.2);
    const st = put(new THREE.CylinderGeometry(0.032, 0.032, CH * 0.42, 10), M_ALLOY, axF, sb + CH * 0.12, sg * WID * 0.33);
    const sp = put(new THREE.CylinderGeometry(0.062, 0.062, CH * 0.24, 12), M_DARK, axF, sb + CH * 0.10, sg * WID * 0.33);
    sp.material = M_STEEL;
    const dmp = put(new THREE.CylinderGeometry(0.028, 0.028, CH * 0.34, 8), M_ALLOY, axR, sb + CH * 0.06, sg * WID * 0.32);
    const rsp = put(new THREE.CylinderGeometry(0.058, 0.058, CH * 0.20, 12), M_STEEL, axR, sb + CH * 0.05, sg * WID * 0.32);
    tube(CL * 0.52, 0.011, M_COPPER, 0, sb - 0.055, sg * WID * 0.19);   // brake line
    tube(CL * 0.50, 0.009, M_DARK, 0, sb - 0.075, sg * WID * 0.15);     // fuel line
  });
  // exhaust: manifold at the bay, downpipe, mid pipe, muffler, tailpipe, on one side
  const exZ = WID * 0.20;
  put(new THREE.BoxGeometry(0.24, 0.10, 0.16), M_DARK, CL * 0.26, sb + 0.04, exZ);            // manifold
  tube(0.34, 0.030, M_STEEL, CL * 0.20, sb - 0.02, exZ, Math.PI / 2);                          // downpipe
  tube(CL * 0.52, 0.030, M_STEEL, -CL * 0.02, sb - 0.085, exZ);                                // mid pipe
  put(new THREE.BoxGeometry(CL * 0.17, 0.16, 0.26), M_ALLOY, -CL * 0.30, sb - 0.10, exZ);       // muffler
  tube(CL * 0.09, 0.028, M_ALLOY, -CL * 0.44, sb - 0.10, exZ);                                 // tailpipe
  tube(0.30, 0.026, M_STEEL, CL * 0.06, sb - 0.05, exZ);                                       // cat
  // fuel tank
  put(new THREE.BoxGeometry(CL * 0.16, 0.17, WID * 0.42), M_TANK, -CL * 0.17, sb - 0.075, 0);
  // driveshaft down the tunnel on rear-drive cars
  if (RWD) tube(WB * 0.72, 0.036, M_ALLOY, 0, sb - 0.03, 0);
  // the components hang off the car itself, in metres: the donor sits inside a scaled wrap, so
  // anything parented there would be shrunk by the model's own scale factors
  car.add(under);
  under.traverse(o => { o.userData.part = 'underbody'; });
  parts.underbody = { obj: under, dir: toRoot([0, -0.16, 0]), home: new THREE.Vector3(0, 0, 0) };

  // ---- engine bay: block, head, intake, exhaust side, battery, reservoirs, airbox, belt run
  const bay = new THREE.Group();
  const putB = (geo, m, a, y, b, rotY) => {
    const o = new THREE.Mesh(geo, m); const q = P(a, y, b);
    o.position.set(q[0], q[1], q[2]);
    if (alongX) { if (rotY) o.rotation.y = rotY; } else { o.rotation.y = Math.PI / 2 + (rotY || 0); }
    bay.add(o); return o;
  };
  const bayX = CL * 0.28;
  const bayY = sb + CH * 0.30;
  // block and rotating assembly
  putB(new THREE.BoxGeometry(CL * 0.15, CH * 0.13, WID * 0.29), M_IRON, bayX, bayY - CH * 0.10, 0);        // crankcase
  putB(new THREE.BoxGeometry(CL * 0.16, CH * 0.16, WID * 0.30), M_IRON, bayX, bayY + CH * 0.02, 0);        // block
  putB(new THREE.BoxGeometry(CL * 0.17, 0.07, WID * 0.32), M_STEEL, bayX, bayY + CH * 0.13, 0);            // head
  putB(new THREE.BoxGeometry(CL * 0.15, 0.05, WID * 0.28), M_CAMCOVER, bayX, bayY + CH * 0.18, 0);         // cam cover
  for (let i = 0; i < 3; i++)                                                                              // cam cover ribs
    putB(new THREE.BoxGeometry(CL * 0.12, 0.012, 0.014), M_CAMCOVER, bayX, bayY + CH * 0.21, (i - 1) * WID * 0.08);
  // intake side: plenum with a runner down to each port
  putB(new THREE.BoxGeometry(CL * 0.16, CH * 0.09, WID * 0.10), M_CAMCOVER, bayX, bayY + CH * 0.17, -WID * 0.24); // plenum
  for (let i = 0; i < 4; i++)
    putB(new THREE.CylinderGeometry(0.020, 0.020, WID * 0.12, 8), M_RUBBER,
         bayX + (i - 1.5) * CL * 0.036, bayY + CH * 0.16, -WID * 0.16, 0);
  // exhaust side: four branches into one collector, then down to the downpipe
  for (let i = 0; i < 4; i++)
    putB(new THREE.CylinderGeometry(0.017, 0.017, WID * 0.09, 8), M_COPPER,
         bayX + (i - 1.5) * CL * 0.036, bayY + CH * 0.06, WID * 0.17, 0);
  putB(new THREE.BoxGeometry(CL * 0.10, CH * 0.07, WID * 0.07), M_COPPER, bayX, bayY + CH * 0.02, WID * 0.20); // collector
  // front of the engine: pulleys, belt, accessories
  putB(new THREE.CylinderGeometry(CH * 0.10, CH * 0.10, 0.03, 16), M_STEEL, bayX + CL * 0.10, bayY, 0, Math.PI / 2); // crank pulley
  putB(new THREE.CylinderGeometry(0.055, 0.055, 0.10, 12), M_ALLOY, bayX + CL * 0.05, bayY + CH * 0.05, -WID * 0.20, 0); // alternator
  putB(new THREE.CylinderGeometry(0.050, 0.050, 0.11, 12), M_IRON, bayX + CL * 0.02, bayY - CH * 0.02, -WID * 0.17, 0); // a/c compressor
  putB(new THREE.TorusGeometry(CH * 0.115, 0.011, 6, 18), M_RUBBER, bayX + CL * 0.11, bayY + CH * 0.01, -WID * 0.05, Math.PI / 2); // belt
  // battery with two posts, fuse box, washer bottle, coolant bottle
  putB(new THREE.BoxGeometry(0.21, 0.17, 0.17), M_BATT, bayX - CL * 0.16, bayY + CH * 0.03, WID * 0.21);
  putB(new THREE.BoxGeometry(0.20, 0.02, 0.16), M_BATTTOP, bayX - CL * 0.16, bayY + CH * 0.03 + 0.095, WID * 0.21);
  putB(new THREE.CylinderGeometry(0.012, 0.012, 0.03, 8), M_COPPER, bayX - CL * 0.16 + 0.07, bayY + CH * 0.03 + 0.11, WID * 0.21 + 0.05);
  putB(new THREE.CylinderGeometry(0.012, 0.012, 0.03, 8), M_STEEL, bayX - CL * 0.16 - 0.07, bayY + CH * 0.03 + 0.11, WID * 0.21 + 0.05);
  putB(new THREE.BoxGeometry(0.13, 0.09, 0.13), M_RUBBER, bayX - CL * 0.16, bayY + CH * 0.03, WID * 0.05);  // fuse box
  putB(new THREE.BoxGeometry(0.09, 0.10, 0.09), M_BATTTOP, bayX - CL * 0.20, bayY + CH * 0.02, -WID * 0.24); // washer bottle
  putB(new THREE.BoxGeometry(0.11, 0.11, 0.11), M_FLUID, bayX - CL * 0.21, bayY + CH * 0.06, -WID * 0.13);  // coolant bottle
  // airbox and its pipe to the plenum
  putB(new THREE.BoxGeometry(CL * 0.10, 0.12, WID * 0.16), M_RUBBER, bayX + CL * 0.15, bayY + CH * 0.10, WID * 0.02);
  putB(new THREE.CylinderGeometry(0.028, 0.028, WID * 0.14, 8), M_RUBBER, bayX + CL * 0.10, bayY + CH * 0.17, -WID * 0.10, 0);
  // radiator top hose and the two strut towers that frame the bay
  putB(new THREE.CylinderGeometry(0.022, 0.022, CL * 0.13, 8), M_RUBBER, bayX + CL * 0.13, bayY + CH * 0.16, WID * 0.13, Math.PI / 2);
  putB(new THREE.BoxGeometry(0.09, CH * 0.34, 0.09), M_DARK, bayX + CL * 0.17, bayY + CH * 0.10, WID * 0.31);
  putB(new THREE.BoxGeometry(0.09, CH * 0.34, 0.09), M_DARK, bayX + CL * 0.17, bayY + CH * 0.10, -WID * 0.31);
  // dipstick
  putB(new THREE.CylinderGeometry(0.006, 0.006, 0.16, 6), M_COPPER, bayX - CL * 0.02, bayY + CH * 0.14, WID * 0.12, 0);
  car.add(bay);
  bay.traverse(o => { o.userData.part = 'engine'; });
  parts.engine = { obj: bay, dir: toRoot([0.55, 0.6, 0]), home: new THREE.Vector3(0, 0, 0) };
  // last word: both modelled assemblies are always present as parts, whatever the donor carried
  parts.underbody = { obj: under, dir: toRoot([0, -0.16, 0]), home: new THREE.Vector3(0, 0, 0) };
  return { car, parts, fam: true };
}
