// Real car bodies, one licensed (CC0 1.0, tevy.dev) model per body family.
// Each catalogue car is the family shell scaled to its own real length, width, height and
// wheelbase, with round wheels at its own tyre radius and track.
// Every named node in the donor becomes a teardown part: wheels, calipers, doors, bonnet,
// boot, glass, interior, underbody. Nothing here is a stand-in primitive.
import * as THREE from 'three';
import { GLTFLoader } from './vendor/GLTFLoader.js';
import { DRACOLoader } from './vendor/DRACOLoader.js';

const _loader = new GLTFLoader();
// the shells ship Draco-compressed (Corolla E170: 11.5 MB -> 0.6 MB); decoder in assets/vendor/draco
const _draco = new DRACOLoader();
_draco.setDecoderPath(new URL('./vendor/draco/', import.meta.url).href);
_loader.setDRACOLoader(_draco);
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
// two dark nozzles ship on the bonnet of the licensed sedan shell, sitting on its front edge
// where the eye lands first. They are not a part of anything we teach, so the node is deleted from
// the clone rather than hidden: a hidden node comes back the moment another view turns it on.
const SHELL_DROP = ['washer_jets'];

export function buildFamily(src, spec, opts = {}){
  const root = src.clone(true);
  const DROP = SHELL_DROP.concat((opts.source && opts.source.drop) || []);
  // The donor's own wheels say where the ground is: the author sat the car on them, so their lowest
  // point is the contact patch even when the wheels themselves are not used. Their box is measured
  // here, before the drop, and carried through the same rotation and scale as the body.
  const _ghost = (opts.source && opts.source.wheelNode) ? root.getObjectByName(opts.source.wheelNode) : null;
  const _ghostBox = _ghost ? new THREE.Box3().setFromObject(_ghost) : null;
  DROP.forEach(nm => { const n = root.getObjectByName(nm); if (n && n.parent) n.parent.remove(n); });
  // Work out the donor's up axis from the body itself, never from a per-file setting: the longest
  // axis is the car's length, the shortest its height, the third its width. The donor is then turned
  // so height runs on y and length on z, which is what the length-along-x step below expects.
  const _axesNode = (opts.source && opts.source.bodyNode) ? root.getObjectByName(opts.source.bodyNode) : null;
  {
    const bbA = new THREE.Box3().setFromObject(_axesNode || root);
    const sA = bbA.getSize(new THREE.Vector3());
    const order = [['x', sA.x], ['y', sA.y], ['z', sA.z]].sort((a, b) => b[1] - a[1]);
    const shortAxis = order[2][0];
    if (shortAxis === 'z') root.rotation.x = -Math.PI / 2;        // Z-up: height on z
    else if (shortAxis === 'x') root.rotation.z = Math.PI / 2;    // X-up: stand it on y
    root.updateMatrixWorld(true);
  }

  // a donor can carry stray geometry outside the car (a shadow catcher, an origin cube). When the
  // source names its body node, the size and the ground line are taken from the car itself.
  const _bodyNode = (opts.source && opts.source.bodyNode) ? root.getObjectByName(opts.source.bodyNode) : null;
  const bb0 = new THREE.Box3().setFromObject(_bodyNode || root);
  const size0 = bb0.getSize(new THREE.Vector3());
  const lenOnZ = size0.z >= size0.x;
  // A sourced model is sized to ITS OWN published length, width and height (opts.source), so it is
  // never squashed to fit the catalogue car. The family shells have no entry and keep the old path.
  const SZ = (opts.source && opts.source.size) || null;
  const tgtL = SZ ? SZ.L : spec.L, tgtW = SZ ? SZ.W : spec.W, tgtH = SZ ? SZ.H : spec.H;
  let sx = lenOnZ ? tgtW / size0.x : tgtL / size0.x;
  let sz = lenOnZ ? tgtL / size0.z : tgtW / size0.z;
  let sy = tgtH / size0.y;
  // a source with uniform:true keeps its own proportions: one factor, taken from the length, so the
  // panels are never stretched to hit a catalogue number
  if (opts.source && opts.source.uniform){
    const kk0 = (lenOnZ ? tgtL / size0.z : tgtL / size0.x);
    sx = sz = sy = kk0;
  }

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
  // a donor whose front faces the other way carries yaw:PI in car-source.js; the front axle check
  // below cannot see it once the wheels are the sim's own, so the turn is stated per file
  if (opts.source && opts.source.yaw) wrap.rotation.y += opts.source.yaw;
  car.add(wrap);
  wrap.updateMatrixWorld(true);

  // ground line taken from the donor's own wheels, in the frame the body now sits in
  let _ghostGround = null;
  if (_ghostBox && !_ghostBox.isEmpty()){
    const gb = _ghostBox.clone().applyMatrix4(wrap.matrixWorld);
    _ghostGround = -gb.min.y;
  }

  // A donor can ship all four wheels merged into one node parked at the origin (an FBX export
  // artefact). Such a source asks for the sim's own wheels: four wheels built here, in the car's
  // own metres, on the model's real wheelbase, track and tyre radius, so they stay round, sit on
  // the ground, and detach in the teardown like any other wheel.
  if (opts.source && opts.source.wheels === 'sim'){
    const R = opts.source.tyreR || 0.32, TW = opts.source.tyreW || 0.205;
    const wbS = opts.source.wheelbase || 2.7, trS = opts.source.track || 1.54;
    const rubber = (opts.mats && opts.mats.rubber)
      || new THREE.MeshStandardMaterial({ color: 0x0d0e10, roughness: 0.98, metalness: 0.0 });
    const rim = (opts.mats && opts.mats.rim)
      || new THREE.MeshStandardMaterial({ color: 0x8d939a, roughness: 0.46, metalness: 0.45 });
    const hub = new THREE.MeshStandardMaterial({ color: 0x24282c, roughness: 0.7, metalness: 0.3 });
    [['wheel_fl', 1, 1], ['wheel_fr', 1, -1], ['wheel_rl', -1, 1], ['wheel_rr', -1, -1]].forEach(([k, fx, fz]) => {
      const g = new THREE.Group(); g.name = k; g.userData.simWheel = true;
      // a capped tyre is a solid disc of rubber: that is the black round shape. The alloy is a thin
      // face standing proud of the tyre's outer wall, on the outboard side of each wheel, so it is
      // never buried behind the tyre cap the way it was before.
      const tyre = new THREE.Mesh(new THREE.CylinderGeometry(R, R, TW, 32), rubber);
      tyre.rotation.x = Math.PI / 2;
      const alloy = new THREE.Mesh(new THREE.CylinderGeometry(R * 0.56, R * 0.56, 0.04, 24), rim);
      alloy.rotation.x = Math.PI / 2;
      alloy.position.z = fz * (TW / 2 + 0.015);
      const cap = new THREE.Mesh(new THREE.CylinderGeometry(R * 0.15, R * 0.15, 0.05, 14), hub);
      cap.rotation.x = Math.PI / 2;
      cap.position.z = fz * (TW / 2 + 0.03);
      g.add(tyre, alloy, cap);
      g.position.set(fx * wbS / 2, R, fz * trS / 2);
      car.add(g);
      wheelNodes[k] = g; wheelSize[k] = { r: R, w: TW };
    });
  }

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

  // centre the body on x/z and leave y alone: the wheels set the ground line. A donor whose wheels
  // are one merged node has no wheel nodes to read, so its own lowest point becomes the ground.
  // A donor can carry stray geometry outside the car itself (a mirrored duplicate, an origin cube).
  // Left in, it inflates the measured box and hangs below the ground line, so when the source names
  // its body node every mesh whose box is not inside the body's own box is removed before anything
  // is measured. The box is the body's, never the whole scene graph.
  if (_bodyNode && (!opts.source || opts.source.trimStray !== false)){
    // the body node also carries the donor's interior, so the reference box is the shell itself:
    // the meshes that wear the paint material. Anything reaching past that box is not bodywork.
    const pName = opts.source && opts.source.materials && opts.source.materials.paint;
    const bBox = new THREE.Box3();
    if (pName){
      _bodyNode.traverse(o => {
        if (!o.isMesh || !o.material) return;
        const mm = Array.isArray(o.material) ? o.material : [o.material];
        if (!mm.some(x => x && x.name && x.name.indexOf(pName) === 0)) return;   // main_paint, main_paint001 ...
        bBox.union(new THREE.Box3().setFromObject(o));
      });
    }
    if (bBox.isEmpty()) bBox.setFromObject(_bodyNode);
    const m = 0.12, my = 0.03, loose = [];
    wrap.traverse(o => {
      if (!o.isMesh || !o.geometry) return;
      const b = new THREE.Box3().setFromObject(o);
      if (b.isEmpty()) return;
      // glass and lamps sit on the surface of the car and are bodywork, not stray geometry: the
      // donor's glass mesh also carries mirrored panes far outside the shell, and those are cut
      // away by the clipping planes set on the glass material below
      const keepNames = [opts.source.materials && opts.source.materials.glass,
                         opts.source.materials && opts.source.materials.headlamp,
                         opts.source.materials && opts.source.materials.taillamp].filter(Boolean);
      const om = Array.isArray(o.material) ? o.material : [o.material];
      const inWin = (n) => { let q = n, hit = false; while (q && q !== wrap){ if (/window|glass/i.test(q.name || '')){ hit = true; break; } q = q.parent; } return hit; };
      if (om.some(x => x && keepNames.indexOf(x.name) >= 0) || inWin(o)) return;
      if (b.min.x < bBox.min.x - m || b.max.x > bBox.max.x + m ||
          b.min.y < bBox.min.y - my || b.max.y > bBox.max.y + my ||
          b.min.z < bBox.min.z - m || b.max.z > bBox.max.z + m) loose.push(o);
    });
    loose.forEach(o => { if (o.parent) o.parent.remove(o); });
    root.userData.strayDropped = loose.length;
  }
  // The donor's interior is a separate authoring pass and does not sit where the shell expects it:
  // through clear glass the seats and dash read as grey slabs floating in the cabin. The glass is
  // tinted here so the cabin reads as a dark interior, and anything that still reaches above the
  // roof line has already been removed by the body-box check above.
  if (opts.source && opts.source.materials && opts.source.materials.glass){
    const gName = opts.source.materials.glass;
    wrap.traverse(o => {
      if (!o.isMesh || !o.material) return;
      const mm = Array.isArray(o.material) ? o.material : [o.material];
      if (!mm.some(x => x && x.name === gName)) return;
      mm.forEach(x => {
        if (!x) return;
        x.transparent = false;
        x.opacity = 1;
        x.depthWrite = true;
        if (x.color) x.color.setHex(0x0b1218);
        if (x.roughness != null) x.roughness = 0.18;
        if (x.metalness != null) x.metalness = 0.25;
        if (x.envMapIntensity != null) x.envMapIntensity = 0.9;
        x.side = THREE.DoubleSide;
      });
    });
  }

  // The donor's cabin is authored apart from the shell and does not sit where the body expects it.
  // Behind tinted glass it reads as floating seats and a slab, so a source can ask for it to go.
  if (opts.source && opts.source.dropInterior){
    const gone = [];
    wrap.traverse(o => {
      if (!o.isMesh) return;
      let p = o, hit = false;
      while (p && p !== wrap){ if (/interior|furniture|dashboard|seat|carpet|steering|belt|speaker/i.test(p.name || '')){ hit = true; break; } p = p.parent; }
      if (hit) gone.push(o);
    });
    gone.forEach(o => { if (o.parent) o.parent.remove(o); });
    root.userData.interiorDropped = gone.length;
  }

  // The donor's glass mesh carries the windows of the car plus mirrored panes that land across the
  // bonnet. Rather than throw the glass away, the panes outside the shell are cut off with clipping
  // planes set on the shell's own box, and what is left is darkened so the cabin reads as a dark
  // interior from outside. The interior itself stays in the model for the teardown view.
  if (opts.source && opts.source.materials && opts.source.materials.glass){
    const gName = opts.source.materials.glass;
    const pName = (opts.source.materials.paint) || '';
    const shell = new THREE.Box3();
    wrap.traverse(o => {
      if (!o.isMesh || !o.material) return;
      const mm = Array.isArray(o.material) ? o.material : [o.material];
      if (!mm.some(x => x && x.name && x.name.indexOf(pName) === 0)) return;
      shell.union(new THREE.Box3().setFromObject(o));
    });
    if (!shell.isEmpty()){
      const pad = 0.04;
      const planes = [
        new THREE.Plane(new THREE.Vector3(1, 0, 0), -(shell.min.x - pad)),
        new THREE.Plane(new THREE.Vector3(-1, 0, 0), shell.max.x + pad),
        new THREE.Plane(new THREE.Vector3(0, 1, 0), -(shell.min.y - pad)),
        new THREE.Plane(new THREE.Vector3(0, -1, 0), shell.max.y + pad),
        new THREE.Plane(new THREE.Vector3(0, 0, 1), -(shell.min.z - pad)),
        new THREE.Plane(new THREE.Vector3(0, 0, -1), shell.max.z + pad)
      ];
      wrap.traverse(o => {
        if (!o.isMesh || !o.material) return;
        const mm = Array.isArray(o.material) ? o.material : [o.material];
        const inWin2 = (n) => { let q = n, hit = false; while (q && q !== wrap){ if (/window|glass/i.test(q.name || '')){ hit = true; break; } q = q.parent; } return hit; };
        if (!mm.some(x => x && x.name === gName) && !inWin2(o)) return;   // the windscreen wears a second material of its own
        mm.forEach(x => {
          if (!x) return;
          x.clippingPlanes = planes;
          x.clipShadows = true;
          x.transparent = true;
          x.opacity = 0.92;
          x.depthWrite = true;
          if (x.color) x.color.setHex(0x0a1016);
          if (x.roughness != null) x.roughness = 0.30;
          if (x.metalness != null) x.metalness = 0.10;
          if (x.envMapIntensity != null) x.envMapIntensity = 0.10;   // a dark tint, not a mirror of the studio
          x.side = THREE.DoubleSide;
        });
      });
    }
  }

  let bb = new THREE.Box3().setFromObject(wrap);
  let _groundY = 0;
  if (!Object.keys(wheelNodes).length){
    const gb = _bodyNode ? new THREE.Box3().setFromObject(_bodyNode) : bb;
    _groundY = -gb.min.y;
  }
  if (_ghostGround !== null) _groundY = _ghostGround;
  wrap.position.set(-(bb.min.x + bb.max.x) / 2, _groundY, -(bb.min.z + bb.max.z) / 2);
  wrap.updateMatrixWorld(true);

  // The arch opening belongs to the body, so the tyre has to be sized by the body's own vertical
  // scale, not by the catalogue tyre radius: that is what makes the wheel fill its arch instead of
  // looking like a castor. Wheels stay round (uniform k) and the car sits on the tyre contact patch.
  // the van and pickup donors were modelled with small wheels under big arches, so their tyres get
  // a per-family size correction to fill the opening like the real thing
  const WHEEL_BOOST = { van: 1.30, pickup: 1.22 };
  const k = sy * (WHEEL_BOOST[spec.body] || 1);
  // spec.track arrives in metres from the sim and in millimetres from the older callers: accept both
  const _track = (opts.source && opts.source.track)
    ? opts.source.track
    : (spec.track ? (spec.track > 20 ? spec.track / 1000 : spec.track) : spec.W * 0.86);
  const halfTrack = _track / 2;
  Object.keys(wheelNodes).forEach(kk => {
    const node = wheelNodes[kk];
    if (node.userData && node.userData.simWheel) return;   // already in the car's own metres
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
  // ...then correct the last millimetres: the lowest point of the tyre meshes themselves, measured
  // after every rotation and scale, is put exactly on the ground plane. Not the car's box, which
  // can include something hanging under it, and not the scene origin.
  {
    const tyre = new THREE.Box3();
    let seen = false;
    Object.keys(wheelNodes).forEach(kk => {
      wheelNodes[kk].traverse(o => {
        if (!o.isMesh || !o.geometry) return;
        tyre.expandByObject(o); seen = true;
      });
    });
    if (!seen) tyre.setFromObject(wrap);
    if (!tyre.isEmpty() && Math.abs(tyre.min.y) > 1e-4){
      wrap.position.y -= tyre.min.y;
      wrap.updateMatrixWorld(true);
    }
  }
  wrap.updateMatrixWorld(true);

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
  const WB = (opts.source && opts.source.wheelbase) ? opts.source.wheelbase : (spec.wb ? toM(spec.wb) : CL * 0.58);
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
  /* ---- the suspension is its own set of named parts, not one grey mass under the floor.
     Each piece below is a real component with its own name, its own place in the teardown order,
     and its own way of telling you it is worn. The numbers on the lesson page are teaching values,
     not a workshop manual: nothing here states a torque, because torque belongs to the model. */
  const susp = {};
  const sg = (k) => {
    if (!susp[k]){ const g = new THREE.Group(); g.userData.key = k; susp[k] = g; }
    return susp[k];
  };
  const putS = (k, geo, m, a, y, b, rotY, rotZ) => {
    const o = new THREE.Mesh(geo, m); const q = P(a, y, b);
    o.position.set(q[0], q[1], q[2]);
    if (alongX) { if (rotZ) o.rotation.z = rotZ; if (rotY) o.rotation.y = rotY; }
    else { o.rotation.y = Math.PI / 2; if (rotY) o.rotation.y += rotY; if (rotZ) o.rotation.z = rotZ; }
    sg(k).add(o); return o;
  };
  [-1, 1].forEach(sd => {
    rail(axF, sd * WID * 0.26); rail(axR, sd * WID * 0.26);
    put(new THREE.BoxGeometry(0.07, 0.07, WID * 0.55), M_STEEL, axF, sb - 0.06, 0);   // crossmembers
    put(new THREE.BoxGeometry(0.07, 0.07, WID * 0.52), M_STEEL, axR, sb - 0.06, 0);
    // lower control arm out to the wheel, and the strut standing on it
    putS('susp_arm', new THREE.BoxGeometry(0.34, 0.05, 0.09), M_DARK, axF, sb - 0.10, sd * WID * 0.36, sd * 0.25);
    putS('susp_arm', new THREE.BoxGeometry(0.30, 0.05, 0.09), M_DARK, axR, sb - 0.10, sd * WID * 0.34, sd * -0.2);
    putS('susp_ball', new THREE.SphereGeometry(0.035, 10, 8), M_ALLOY, axF, sb - 0.09, sd * WID * 0.44);
    putS('susp_ball', new THREE.SphereGeometry(0.032, 10, 8), M_ALLOY, axR, sb - 0.09, sd * WID * 0.42);
    putS('susp_strut', new THREE.CylinderGeometry(0.032, 0.032, CH * 0.42, 10), M_ALLOY, axF, sb + CH * 0.12, sd * WID * 0.33);
    putS('susp_spring', new THREE.CylinderGeometry(0.062, 0.062, CH * 0.24, 12), M_STEEL, axF, sb + CH * 0.10, sd * WID * 0.33);
    putS('susp_mount', new THREE.CylinderGeometry(0.055, 0.045, 0.05, 12), M_RUBBER, axF, sb + CH * 0.32, sd * WID * 0.33);
    putS('susp_strut', new THREE.CylinderGeometry(0.028, 0.028, CH * 0.34, 8), M_ALLOY, axR, sb + CH * 0.06, sd * WID * 0.32);
    putS('susp_spring', new THREE.CylinderGeometry(0.058, 0.058, CH * 0.20, 12), M_STEEL, axR, sb + CH * 0.05, sd * WID * 0.32);
    putS('susp_mount', new THREE.CylinderGeometry(0.050, 0.042, 0.05, 12), M_RUBBER, axR, sb + CH * 0.24, sd * WID * 0.32);
    putS('susp_hub', new THREE.CylinderGeometry(0.075, 0.075, 0.07, 14), M_STEEL, axF, sb + 0.02, sd * WID * 0.47, 0, Math.PI / 2);
    putS('susp_hub', new THREE.CylinderGeometry(0.070, 0.070, 0.07, 14), M_STEEL, axR, sb + 0.02, sd * WID * 0.45, 0, Math.PI / 2);
    putS('susp_tie', new THREE.CylinderGeometry(0.014, 0.014, 0.22, 8), M_STEEL, axF - 0.16, sb - 0.03, sd * WID * 0.40, Math.PI / 2);
    putS('susp_link', new THREE.CylinderGeometry(0.010, 0.010, CH * 0.13, 8), M_STEEL, axF - 0.05, sb + CH * 0.02, sd * WID * 0.40);
    putS('susp_link', new THREE.CylinderGeometry(0.010, 0.010, CH * 0.11, 8), M_STEEL, axR + 0.05, sb + CH * 0.02, sd * WID * 0.38);
    tube(CL * 0.52, 0.011, M_COPPER, 0, sb - 0.055, sd * WID * 0.19);   // brake line
    tube(CL * 0.50, 0.009, M_DARK, 0, sb - 0.075, sd * WID * 0.15);     // fuel line
  });
  // anti-roll bar: one bar across each axle, twisted into the arms by the links above
  putS('susp_arb', new THREE.CylinderGeometry(0.014, 0.014, WID * 0.66, 8), M_STEEL, axF - 0.05, sb + CH * 0.02, 0, 0, Math.PI / 2);
  putS('susp_arb', new THREE.CylinderGeometry(0.013, 0.013, WID * 0.62, 8), M_STEEL, axR + 0.05, sb + CH * 0.02, 0, 0, Math.PI / 2);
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
  // the suspension parts are mounted on the car at the same level as the floor pan
  const suspDir = { susp_arm:[0, -0.12, 0.55], susp_ball:[0, -0.14, 0.6], susp_strut:[0, 0.45, 0.6],
                    susp_spring:[0, 0.35, 0.55], susp_mount:[0, 0.6, 0.4], susp_hub:[0, 0.02, 0.9],
                    susp_tie:[0, 0.05, 0.55], susp_arb:[0, 0.05, 0.7], susp_link:[0, 0.1, 0.75] };
  Object.keys(susp).forEach(k => {
    car.add(susp[k]);
    susp[k].traverse(o => { o.userData.part = k; });
    parts[k] = { obj: susp[k], dir: toRoot(suspDir[k] || [0, 0.3, 0.5]), home: new THREE.Vector3(0, 0, 0) };
  });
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
  // the strut towers stay under the bonnet line: at their old height their tops came through the
  // closed hood as two dark blocks right where the eye lands on the front of the car
  putB(new THREE.BoxGeometry(0.09, CH * 0.22, 0.09), M_DARK, bayX + CL * 0.17, bayY + CH * 0.04, WID * 0.31);
  putB(new THREE.BoxGeometry(0.09, CH * 0.22, 0.09), M_DARK, bayX + CL * 0.17, bayY + CH * 0.04, -WID * 0.31);
  // dipstick
  putB(new THREE.CylinderGeometry(0.006, 0.006, 0.16, 6), M_COPPER, bayX - CL * 0.02, bayY + CH * 0.14, WID * 0.12, 0);
  // nothing in the bay may stand taller than the closed bonnet: anything that did showed up as a
  // dark block on the hood, which is the first place the eye lands on the front of the car
  const bayCeil = bayY + CH * 0.15;
  bay.traverse(o => {
    if (!o.isMesh || !o.geometry) return;
    o.geometry.computeBoundingBox();
    const bb = o.geometry.boundingBox;
    if (!bb) return;
    const top = o.position.y + bb.max.y;
    if (top > bayCeil) o.position.y -= (top - bayCeil);
  });
  car.add(bay);
  bay.traverse(o => { o.userData.part = 'engine'; });
  parts.engine = { obj: bay, dir: toRoot([0.55, 0.6, 0]), home: new THREE.Vector3(0, 0, 0) };
  // last word: both modelled assemblies are always present as parts, whatever the donor carried
  parts.underbody = { obj: under, dir: toRoot([0, -0.16, 0]), home: new THREE.Vector3(0, 0, 0) };
  return { car, parts, fam: true };
}
