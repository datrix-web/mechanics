// ENG:Datrix — underbody (three.js): the parts you actually work on from below.
// Front subframe, control arms, struts, anti-roll bar, steering rack, front discs and
// calipers, half shafts, exhaust with cat and muffler, fuel tank, rear beam and shocks.
// Every part carries what it does, how it fails, and what to measure — a teaching model,
// not a scan of one car, and the page says so.
import * as THREE from './vendor/three.module.min.js';
import { OrbitControls } from './vendor/OrbitControls.js';
import { RoomEnvironment } from './vendor/RoomEnvironment.js';

export const UNDPARTS = [];

function mat(c, m, r) { return new THREE.MeshStandardMaterial({ color: c, metalness: m, roughness: r }); }
const M = {
  floor: new THREE.MeshStandardMaterial({color:0x24303d, metalness:0.4, roughness:0.6, transparent:true, opacity:0.42}),
  steel: mat(0x8d97a3, 0.95, 0.4),
  darkSteel: mat(0x4a535e, 0.85, 0.55),
  cast: mat(0x6b7480, 0.75, 0.55),
  rubber: mat(0x0b0c0f, 0.0, 0.95),
  spring: mat(0xc0392b, 0.55, 0.45),
  disc: mat(0x9aa4ae, 0.9, 0.35),
  caliper: mat(0xb42a35, 0.5, 0.5),
  exhaust: mat(0x7d7f83, 0.85, 0.5),
  cat: mat(0x9c8355, 0.8, 0.45),
  tank: mat(0x22282f, 0.3, 0.7),
  copper: mat(0xb87333, 1.0, 0.35),
};

function add(parent, geo, material, pos, opts = {}) {
  const m = new THREE.Mesh(geo, material);
  m.position.set(pos[0], pos[1], pos[2]);
  if (opts.rot) m.rotation.set(opts.rot[0], opts.rot[1], opts.rot[2]);
  m.castShadow = true; m.receiveShadow = true;
  m.userData = { id: opts.id || 'part', ar: opts.ar || '', en: opts.en || '', fn: opts.fn || '', wear: opts.wear || '', check: opts.check || '' };
  parent.add(m);
  UNDPARTS.push(m);
  return m;
}
const box = (w, h, d) => new THREE.BoxGeometry(w, h, d);
const cyl = (r1, r2, h, s = 20) => new THREE.CylinderGeometry(r1, r2, h, s);

function tube(parent, a, b, r, material, opts = {}, sag = 0) {
  const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b);
  const mid = A.clone().add(B).multiplyScalar(0.5); mid.y -= sag;
  const g = new THREE.TubeGeometry(new THREE.CatmullRomCurve3([A, mid, B]), 20, r, 10, false);
  return add(parent, g, material, [0, 0, 0], opts);
}

function build(root) {
  UNDPARTS.length = 0;

  // ---- floor pan and sills (what everything hangs from)
  add(root, box(74, 2.2, 150), M.floor, [0, 38, 0], { id: 'floor', ar: 'أرضية الشاسيه', en: 'Floor pan', fn: 'القاعدة اللي كل حاجة متعلقة فيها.', wear: 'صدأ من تحت، خصوصًا عند نقاط التعليق.', check: 'بص على الصدأ حوالين نقاط تثبيت المقصات والمساعدين.' });
  for (const s of [-1, 1]) {
    add(root, box(5, 10, 148), M.floor, [s * 38, 36, 0], { id: 'sill' + s, ar: 'الكمر الجانبي (السلّة)', en: 'Side sill', fn: 'يقوّي الجسم ويحمي الأرضية.', wear: 'صدأ من الرش والطين.', check: 'اطرق عليه بإيدك: صوت مخبوط وصدأ = محتاج شغل سمكرة.' });
  }

  // ---- front subframe and suspension
  add(root, box(64, 5, 30), M.darkSteel, [0, 14, -56], { id: 'subframe', ar: 'الشاسيه الأمامي (الفرعي)', en: 'Front subframe', fn: 'بيشيل المحرك والمقصات وعلبة الدركسيون.', wear: 'صدأ، أو مسامير مرتخية بعد خبطة.', check: 'اربط بالكتالوج، وبص على أي تشقق حوالين المسامير.' });
  for (const s of [-1, 1]) {
    add(root, box(26, 4, 12), M.cast, [s * 26, 12, -50], { id: 'lca' + s, ar: 'المقص السفلي', en: 'Lower control arm', fn: 'بيوصل العجلة بالشاسيه وبيسمح بالحركة لأعلى وأسفل.', wear: 'كاوتش البوشنج مشقوق أو صلية فيها لعب.', check: 'لعب أكتر من 1–2 مم في الصلية = تغيير. كاوتش مشقوق = تغيير البوشنج.' });
    add(root, cyl(3.2, 3.2, 22, 20), M.steel, [s * 30, 22, -50], { rot: [Math.PI / 2, 0, 0], id: 'strut' + s, ar: 'المساعد (السوستة + الشوك)', en: 'Strut', fn: 'بيمتص المطبات وبيحمل وزن العربية.', wear: 'تسريب زيت، أو خبط على المطبات.', check: 'أي زيت على جسم المساعد = خلص. لعب عمود أكتر من 1 مم = تغيير.' });
    add(root, new THREE.TorusGeometry(5.2, 0.7, 8, 30), M.spring, [s * 30, 27, -50], { rot: [Math.PI / 2, 0, 0], id: 'spring' + s, ar: 'سوستة المساعد', en: 'Coil spring', fn: 'بتحمل وزن العربية وترجّعها لمكانها.', wear: 'سوستة مكسورة أو مطبوطة من الحرارة.', check: 'قيس ارتفاع العربية من العجلة للرفرف وقارنه بالجهتين.' });
    add(root, box(20, 1.6, 3), M.steel, [s * 26, 18, -66], { id: 'arb' + s, ar: 'بار التوازن (المقص الأمامي)', en: 'Anti-roll bar link', fn: 'بيقلل الميل في الملفات.', wear: 'كاوتش البارات مشقوق = طقطقة على الأسفلت الناعم.', check: 'حرّك البار بإيدك: أي لعب = كاوتش أو صامولة.' });
    // brake: disc + caliper
    add(root, cyl(11, 11, 2.2, 34), M.disc, [s * 34, 20, -50], { rot: [0, 0, Math.PI / 2], id: 'disc' + s, ar: 'قرص الفرامل', en: 'Brake disc', fn: 'بيعمل سطح الاحتكاك مع الفحمات.', wear: 'تآكل، أخاديد، أو انحراف (runout).', check: 'سماكة القرص: أقل من الحد المكتوب على القرص نفسه = تغيير. انحراف أكتر من 0.05 مم = رجة في الدواسة.' });
    add(root, box(6, 7, 10), M.caliper, [s * 34, 26, -50], { id: 'caliper' + s, ar: 'كاليبر الفرامل', en: 'Brake caliper', fn: 'بيضغط الفحمات على القرص.', wear: 'موجهات ناشفة = الفرامل بتسخن وسحب لجنب.', check: 'سماكة الفحمات: أقل من 3 مم = تغيير. فرق أكتر من 2 مم بين العجلتين = كاليبر أو لي.' });
    add(root, cyl(3.4, 3.4, 34, 16), M.steel, [s * 16, 20, -50], { rot: [0, 0, Math.PI / 2], id: 'shaft' + s, ar: 'عمود العجل (نصف عمود)', en: 'Half shaft', fn: 'بينقل الحركة من الفتيس للعجلة.', wear: 'كاوتش البوت مشقوق = شحم خارج وطين داخل.', check: 'لف العجلة على الرفع واسمعلها: طقطقة في الملفات = صليات.' });
  }
  // steering rack + tie rods
  add(root, cyl(3.2, 3.2, 46, 20), M.darkSteel, [0, 20, -62], { rot: [0, 0, Math.PI / 2], id: 'rack', ar: 'علبة الدركسيون', en: 'Steering rack', fn: 'بتحوّل لف الدركسيون لحركة أطراف التوجيه.', wear: 'لعب في العمود أو بوت مشقوق.', check: 'لعب حر في الدركسيون أكتر من 2–3 سم = فحص العلبة والأطراف.' });
  for (const s of [-1, 1]) {
    tube(root, [s * 20, 20, -62], [s * 33, 20, -55], 1.1, M.steel, { id: 'tierod' + s, ar: 'طرف التوجيه', en: 'Tie rod end', fn: 'بيوصل العلبة بالعجلة.', wear: 'كاوتش مشقوق أو صامولة فيها لعب.', check: 'هز العجلة 3–9: أي لعب في الطرف = تغيير قبل ضبط الزوايا.' });
  }

  // ---- exhaust line: downpipe, cat, mid, muffler, tail
  tube(root, [-12, 12, -70], [-10, 8, -30], 2.2, M.exhaust, { id: 'downpipe', ar: 'ماسورة العادم (نازلة)', en: 'Downpipe', fn: 'بتطلع غازات العادم من المنيفولد.', wear: 'صدأ من نقطة التلحيم.', check: 'أي تسريب قبل الحساس بيقرا أكسجين غلط ويفوّق الخليط.' });
  add(root, cyl(4.2, 4.2, 22, 20), M.cat, [-10, 8, -16], { rot: [Math.PI / 2, 0, 0], id: 'cat', ar: 'الكاتاليتك (علبة التلوث)', en: 'Catalytic converter', fn: 'بيحوّل الغازات الضارة لخارج أنضف.', wear: 'انسداد أو كسر داخلي بعد سخونة أو خليط غني.', check: 'فرق الضغط قبل وبعد العلبة: فرق كبير = انسداد.' });
  tube(root, [-10, 8, -5], [-8, 8, 40], 2.0, M.exhaust, { id: 'midpipe', ar: 'ماسورة العادم الوسطى', en: 'Mid pipe', fn: 'بتوصل لعلبة الشكمان.', wear: 'صدأ وثقوب.', check: 'اطرق عليها: صوت مخبوط = صدأ من جوه.' });
  add(root, box(20, 9, 34), M.exhaust, [-6, 7, 60], { id: 'muffler', ar: 'علبة الشكمان', en: 'Muffler', fn: 'بتقلل صوت العادم.', wear: 'صدأ وثقوب، أو حواجز داخلية مكسورة.', check: 'صوت طنين زيادة = حواجز داخلية، تسريب من اللحامات = صدأ.' });
  tube(root, [-6, 6, 78], [-14, 6, 92], 1.6, M.exhaust, { id: 'tailpipe', ar: 'ماسورة الشكمان الخلفية', en: 'Tailpipe', fn: 'مخرج الغازات.', wear: 'صدأ.', check: 'بص على لون الدخان: أزرق = زيت، أبيض = مية/جوان، أسود = خليط غني.' });

  // ---- fuel tank and lines
  add(root, box(38, 16, 30), M.tank, [0, 12, 46], { id: 'tank', ar: 'تانك البنزين', en: 'Fuel tank', fn: 'بيخزن الوقود ومضخة البنزين جواه.', wear: 'صدأ أو تسريب من الوصلات.', check: 'ريحة بنزين أو بلل على التانك = تسريب، وده خطر حريق.' });
  tube(root, [14, 16, 44], [16, 14, -40], 0.5, M.copper, { id: 'fuelline', ar: 'خط البنزين', en: 'Fuel line', fn: 'بيوصل الوقود للمحرك.', wear: 'تآكل من الرش أو احتكاك.', check: 'بص على نقاط التثبيت: احتكاك = خط هيبوظ.' });

  // ---- lines, shields and the bits that fill the middle of a real underbody
  tube(root, [30, 22, -46], [34, 24, 62], 0.45, M.copper, { id: 'brakeline_r', ar: 'خط الفرامل الأيمن', en: 'Brake line (R)', fn: 'بيبعت ضغط الزيت للفرامل الخلفية.', wear: 'صدأ أو احتكاك على الجسم.', check: 'أي بلل أو صدأ نافذ = تغيير الخط، مش لحام.' });
  tube(root, [-30, 22, -46], [-34, 24, 62], 0.45, M.copper, { id: 'brakeline_l', ar: 'خط الفرامل الأيسر', en: 'Brake line (L)', fn: 'بيبعت ضغط الزيت للفرامل الخلفية.', wear: 'صدأ أو احتكاك.', check: 'بص على نقاط التثبيت كلها، والخط مشدود من غير شد زيادة.' });
  add(root, box(26, 0.8, 60), M.steel, [-8, 14, 6], { id: 'heatshield', ar: 'درع حرارة العادم', en: 'Heat shield', fn: 'بيمنع حرارة العادم عن أرضية العربية والتانك.', wear: 'مسامير مرتخية = رزّة وطنين.', check: 'حرّكه بإيدك: أي لعب = مسامير أو درع مكسور.' });
  add(root, cyl(9, 9, 6, 26), M.floor, [0, 30, 74], { id: 'sparewell', ar: 'بيت الاستبن', en: 'Spare wheel well', fn: 'مكان الاستبن في الشنطة.', wear: 'صدأ وتجمع مية.', check: 'بص جواه بعد المطر: مية = جوان الباب أو الشنطة.' });
  add(root, box(10, 7, 8), M.darkSteel, [26, 18, 52], { id: 'evap', ar: 'علبة الكربون (EVAP)', en: 'EVAP canister', fn: 'بتجمع أبخرة البنزين وترجعها للمحرك.', wear: 'انسداد أو كود EVAP.', check: 'لو الكود بيرجع بعد الإصلاح، اختبر العلبة والخراطيم قبل أي قطعة تانية.' });
  add(root, cyl(2.4, 2.4, 7, 18), M.steel, [20, 16, 20], { id: 'fuelfilter', ar: 'فلتر البنزين', en: 'Fuel filter', fn: 'بينضف الوقود قبل المضخة/البخاخات.', wear: 'انسداد = ضعف عزم وتقطيع على السرعات.', check: 'قيس ضغط الوقود قبل وبعد الفلتر لو تقدر.' });

  // ---- rear: beam + shocks
  add(root, box(66, 5, 8), M.darkSteel, [0, 12, 62], { id: 'rearbeam', ar: 'الجسر الخلفي', en: 'Rear beam', fn: 'بيربط العجل الخلفي بالجسم.', wear: 'بوشنج مشقوق.', check: 'هز العربية من الجنب: خبط = بوشنج الجسر.' });
  for (const s of [-1, 1]) {
    add(root, cyl(2.8, 2.8, 16, 16), M.steel, [s * 30, 16, 66], { id: 'rshock' + s, ar: 'المساعد الخلفي', en: 'Rear shock', fn: 'بيمتص مطبات العجل الخلفي.', wear: 'تسريب زيت.', check: 'أي زيت على الجسم = تغيير.' });
    add(root, cyl(10, 10, 2, 30), M.disc, [s * 33, 12, 66], { rot: [0, 0, Math.PI / 2], id: 'rdisc' + s, ar: 'فرامل خلفية (قرص/طنبورة)', en: 'Rear brake', fn: 'فرامل العجل الخلفي.', wear: 'تآكل أو صدأ من الوقفة.', check: 'قيس سماكة الفحمات/الطنبورة، وبص على صدأ عميق على السطح.' });
  }
}

export function mountUnderbody(host) {
  const W = () => host.clientWidth || 800;
  const H = () => host.clientHeight || 500;
  const renderer = new THREE.WebGLRenderer({ antialias: true });
  renderer.setPixelRatio(Math.min(2, window.devicePixelRatio || 1));
  renderer.setSize(W(), H());
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.1;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  host.appendChild(renderer.domElement);

  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0x070d14);
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;

  const camera = new THREE.PerspectiveCamera(38, W() / H(), 0.5, 900);
  camera.position.set(150, -120, 165);
  const controls = new OrbitControls(camera, renderer.domElement);
  controls.target.set(0, 14, 4);
  controls.enableDamping = true; controls.dampingFactor = 0.08;
  controls.minDistance = 60; controls.maxDistance = 420;

  scene.add(new THREE.HemisphereLight(0xdfe9f5, 0x0b1018, 0.85));
  const key = new THREE.DirectionalLight(0xffffff, 2.4);
  key.position.set(90, -120, 120);
  key.castShadow = true;
  key.shadow.mapSize.set(1024, 1024);
  key.shadow.camera.near = 10; key.shadow.camera.far = 520;
  key.shadow.camera.left = -140; key.shadow.camera.right = 140;
  key.shadow.camera.top = 140; key.shadow.camera.bottom = -140;
  scene.add(key);
  const rim = new THREE.DirectionalLight(0x66b8ff, 1.4);
  rim.position.set(-120, 60, -120);
  scene.add(rim);
  scene.add(new THREE.AmbientLight(0x2a3a4f, 1.2));

  const root = new THREE.Group();
  scene.add(root);
  build(root);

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
    if (o) host.dispatchEvent(new CustomEvent('undpick', { detail: o.userData }));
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

  return { scene, camera, parts: UNDPARTS };
}
