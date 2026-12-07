import * as THREE from 'three';
import { OrbitControls } from './vendor/OrbitControls.js';
import { RGBELoader } from './vendor/RGBELoader.js';
import { GLTFLoader } from './vendor/GLTFLoader.js';
import { DRACOLoader } from './vendor/DRACOLoader.js';

export const TYPES = {
  sedan:  {ar:'سيدان', L:4.68, W:1.82, H:1.44, wb:2.72, wr:0.33, ww:0.24, clear:0.14, paint:0x1e5fa8, cab:[0.33,0.80],
           parts:['engine','gearbox','torque','radiator','battery','ecu','exhaust','tank','steering','brakes','susp','wheels','doors','hood','trunk','glass','lights','body']},
  hatch:  {ar:'هاتشباك', L:4.02, W:1.76, H:1.46, wb:2.50, wr:0.31, ww:0.22, clear:0.14, paint:0x1f8a72, cab:[0.26,0.90],
           parts:['engine','gearbox','clutch','radiator','battery','ecu','exhaust','tank','steering','brakes','susp','wheels','doors','hood','glass','lights','body']},
  suv:    {ar:'SUV', L:4.82, W:1.95, H:1.78, wb:2.85, wr:0.38, ww:0.27, clear:0.22, paint:0x3b4453, cab:[0.28,0.86],
           parts:['engine','gearbox','torque','transfer','radiator','battery','ecu','exhaust','tank','steering','brakes','susp','wheels','doors','hood','trunk','glass','lights','body']},
  pickup: {ar:'بيك أب', L:5.28, W:1.92, H:1.80, wb:3.15, wr:0.38, ww:0.28, clear:0.23, paint:0x8a5f33,
           parts:['engine','gearbox','clutch','radiator','battery','ecu','exhaust','tank','steering','brakes','susp','wheels','doors','hood','glass','lights','chassis','body']},
  diesel: {ar:'ديزل', L:4.72, W:1.84, H:1.50, wb:2.78, wr:0.34, ww:0.25, clear:0.15, paint:0x4d545e,
           parts:['engine','turbo','intercooler','dpf','gearbox','torque','radiator','battery','ecu','exhaust','tank','steering','brakes','susp','wheels','doors','hood','trunk','glass','lights','body']},
  auto:   {ar:'أوتوماتيك', L:4.70, W:1.83, H:1.45, wb:2.74, wr:0.33, ww:0.24, clear:0.14, paint:0x8a2b38,
           parts:['engine','gearbox','torque','radiator','battery','ecu','exhaust','tank','steering','brakes','susp','wheels','doors','hood','trunk','glass','lights','body']},
  coupe:  {ar:'كوبيه', L:4.50, W:1.80, H:1.34, wb:2.70, wr:0.33, ww:0.25, clear:0.13, paint:0x1b2b45, cab:[0.30,0.76],
           parts:['engine','gearbox','clutch','radiator','battery','ecu','exhaust','tank','steering','brakes','susp','wheels','doors','hood','trunk','glass','lights','body']},
  van:    {ar:'فان', L:5.20, W:1.98, H:2.18, wb:3.10, wr:0.35, ww:0.26, clear:0.20, paint:0xe8ebee, cab:[0.28,0.94],
           parts:['engine','gearbox','clutch','radiator','battery','ecu','exhaust','tank','steering','brakes','susp','wheels','doors','glass','lights','body']},
  hybrid: {ar:'هجين', L:4.66, W:1.80, H:1.46, wb:2.70, wr:0.33, ww:0.23, clear:0.14, paint:0x267a5e,
           parts:['engine','motor','inverter','hybat','gearbox','radiator','battery','ecu','exhaust','tank','steering','brakes','susp','wheels','doors','hood','trunk','glass','lights','body']}
};

export const PART_INFO = {
  body:{ar:'الهيكل',en:'Body shell',d:'القشرة الخارجية اللي شايلة كل حاجة: بتمسك المحرك والفتيس والعفشة. مصممة تتشوّه عمدًا في الحادثة عشان تمتص الصدمة بدل ما توصل للركاب.'},
  glass:{ar:'الزجاج',en:'Glazing',d:'الزجاج الأمامي والخلفي والجانبي. الأمامي مُلصّق في الهيكل وبيشارك في صلابة الجسم، عشان كده ما بيتغيرش زي الجانبي.'},
  doors:{ar:'الأبواب',en:'Doors',d:'كل باب فيه قفل، وحديد أمان داخلي، وموتور زجاج، وأحيانًا وحدة تحكم. الأسلاك بتعدي من الهيكل للباب في خرطوم مرن.'},
  hood:{ar:'الكبوت',en:'Hood',d:'غطا المحرك. بيفتح بمفصلتين وقفل، وفيه عزل صوت وحرارة من تحت، وبيمتص طاقة صدمة عشان يحمي المشاة.'},
  trunk:{ar:'الشنطة',en:'Trunk',d:'صندوق التحميل. تحته التانك والفرق في عربيات كتير، وفي الهاتشباك بتبقى باب كامل.'},
  engine:{ar:'المحرك',en:'Engine',d:'قلب العربية: بيحوّل وقود لحرارة، والحرارة لضغط، والضغط لشغل على البستم.'},
  gearbox:{ar:'صندوق التروس',en:'Gearbox',d:'بيحوّل بين سرعة وعزم. كل غيار نسبة، والنسبة هي اللي تحدد العربية تجري إزاي أو تشد إزاي.'},
  clutch:{ar:'الدبرياج',en:'Clutch',d:'قرص احتكاك بيفصل المحرك عن الفتيس وقت التغيير. علامة تلفه: العربية تعلى في اللفات من غير ما تجري.'},
  torque:{ar:'محوّل العزم',en:'Torque converter',d:'بديل الدبرياج في الأوتوماتيك: زيت بين توربينتين بيضاعف العزم عند الطلعة، وبيقفل عليه كلاتش في السرعات العالية.'},
  transfer:{ar:'صندوق التحويل',en:'Transfer case',d:'بيوزع الحركة بين المحور الأمامي والخلفي في الـ4×4: دفع خلفي، دفع رباعي دائم، ودفع رباعي ثقيل.'},
  motor:{ar:'الموتور الكهربائي',en:'Traction motor',d:'في الهجين بيساعد المحرك في الطلعة، وبيشحن البطارية بالفرملة بدل ما الطاقة تتحول حرارة في الفرامل.'},
  inverter:{ar:'الإنفرتر',en:'Inverter',d:'بيحوّل التيار المستمر من البطارية لتيار متردد بيشغّل الموتور، وبيرجّعه مستمر وقت الشحن.'},
  hybat:{ar:'بطارية الهجين',en:'HV battery',d:'بطارية جهد عالي (200–400 فولت) تحت الكنبة. الكابلات البرتقالية دي خطر: ممنوع تلمسها قبل الفصل بالبروتوكول.'},
  turbo:{ar:'التيربو',en:'Turbocharger',d:'توربين بياخد طاقة غازات العادم ويشغّل ضاغط هوا، فيدخل هوا أكتر للأسطوانة = وقود أكتر = قدرة أكتر.'},
  intercooler:{ar:'الإنتركولر',en:'Intercooler',d:'بيبرّد الهوا بعد الضغط. الهوا البارد أكثف = أكسجين أكتر في نفس الحجم، والقدرة بتيجي من هنا.'},
  dpf:{ar:'فلتر الجزيئات',en:'DPF',d:'في الديزل: بيحجز السخام، وبيتحرق تلقائيًا لما الحرارة تعلى. المشاوير القصيرة بتسدّه.'},
  radiator:{ar:'الرادياتير',en:'Radiator',d:'بيبدد حرارة السايل في الهوا. الثرموستات بيفتح الطريق عليه لما العربية تسخن، والغطا صمام ضغط بيرفع نقطة الغليان.'},
  battery:{ar:'البطارية',en:'12V battery',d:'بتشغّل المارش وكل الإلكترونيات. 12.6 فولت ممتلئة، وتحت 11.9 نصها رايح. أثناء التشغيل لازم 13.8–14.4 من الدينامو.'},
  ecu:{ar:'كمبيوتر المحرك',en:'ECU',d:'بيقرأ الحساسات، وبيقرر حقن وتوقيت على خرائط محفوظة، وبيصحّح نفسه في حلقة مغلقة.'},
  exhaust:{ar:'العادم',en:'Exhaust',d:'من المانيفولد للشكمان: الكتاليزر ينضّف الغازات، والصندوق يخفّض الصوت. الضغط الراجع العالي بيقتل القدرة.'},
  tank:{ar:'تانك الوقود',en:'Fuel tank',d:'مخزن الوقود، جواه مضخة وفلتر، وليه نظام تجميع أبخرة (EVAP) بيمنع البنزين يتبخر في الهوا.'},
  steering:{ar:'علبة الدركسيون',en:'Steering rack',d:'بتترجم لفة الطارة لحركة أفقية للعجل. النسبة بينهم بتحدد العربية حساسة ولا ثقيلة.'},
  brakes:{ar:'الفرامل',en:'Brakes',d:'أقراص وكاليبرات. الدوسة بتتحول ضغط هيدروليكي، والكاليبر بيعصّر التيل على القرص، فالطاقة تتحول حرارة.'},
  susp:{ar:'المساعدين والسست',en:'Suspension',d:'بتمتص المطبات وتحافظ على العجل ملتصق بالأرض. المساعد بيتحكم في سرعة الحركة، والسستة بتشيل الوزن.'},
  susp_arm:{ar:'مقص سفلي',en:'Lower control arm',d:'بيمسك العجل من تحت ويوصّله بالشاسيه بمفصلة، فأقدر أقول إن العجل يطلع وينزل من غير ما يتزحلق لقدام ولورا. قيمة تعليمية: الجلبة لو مشقوقة أو بقت لينة زيادة، العجل بيتحرك لورا تحت الفرملة والعربية بتحدف ناحية واحدة.'},
  susp_ball:{ar:'بيضة المقص',en:'Ball joint',d:'المفصلة اللي بتخلّي العجل يلف مع الدريكسيون ويطلع وينزل في نفس الوقت. قيمة تعليمية: ارفع العربية وحرّك العجل من فوق لتحت بإيدك — أي خبط أو فراغ قبل ما العجل يبدأ يتحرك = البيضة خلاص، ومش بتتصلح بتشحيم.'},
  susp_strut:{ar:'المساعد',en:'Shock absorber',d:'بيحوّل حركة السستة لزيت بيمر من فتحات صغيرة، فالعربية بتهدى بعد المطب بدل ما تتنطط. قيمة تعليمية: مساعد سليم بيرجع لطوله في ثانية لثانيتين بعد ما تضغطه وتسيبه بإيدك؛ لو رجع أبطأ، أو لقيت زيت مبلل على جسمه، يبقى انتهى — وبيتغيروا في أزواج على نفس المحور.'},
  susp_spring:{ar:'السستة',en:'Coil spring',d:'شايلة وزن العربية كلها، والمساعد بس بيمسكها. قيمة تعليمية: ارتفاع العربية عند كل عجلة لازم يبقى متساوي يمين وشمال بفرق أقل من 1 سم على أرض مستوية؛ فرق أكبر = سستة تعبانة أو حاجة في التعليق متقوّسة.'},
  susp_mount:{ar:'قاعدة المساعد',en:'Strut top mount',d:'الكاوتش اللي بيمسك راس المساعد في الشاسيه ويعزل خبطه عن جسم العربية. قيمة تعليمية: خبطة معدنية في المطبات الصغيرة بتيجي من هنا أكتر ما بتيجي من المساعد نفسه؛ بص على الكاوتش لو مشقوق أو نازل لتحت.'},
  susp_hub:{ar:'بلي العجل',en:'Wheel hub bearing',d:'البلي اللي العجل بيلف عليه، وهو اللي شايل وزن العربية على العجلة. قيمة تعليمية: ونة بتزيد مع السرعة وبتقل لما تلف الدركسيون ناحية والعتلة ناحية تانية = بلي، مش كاوتش. لو سِخن بعد مشوار قصير، متسوقش عليه.'},
  susp_tie:{ar:'علاقة الدريكسيون',en:'Tie rod end',d:'بتنقل حركة علبة الدريكسيون للعجلة، وهي اللي بتضبط اتجاه العجل. قيمة تعليمية: أي فراغ فيها بيخلّي الدركسيون فيه بلاي قبل ما العجل يستجيب، وبيأكل الكاوتش من ناحية واحدة — والضبط بيتغير بعد تغييرها، فمش بتتغير وتتمشي.'},
  susp_arb:{ar:'بار التوازن',en:'Anti-roll bar',d:'بار ملتوي بيربط العجلتين على نفس المحور ببعض، فبيقلل ميل العربية في الملفات. قيمة تعليمية: لو البار مكسور أو الوصلات مفكوكة، العربية بتميل أكتر في الملف وممكن ترفع عجلة داخلية.'},
  susp_link:{ar:'وصلة بار التوازن',en:'Stabilizer link',d:'وصلة صغيرة بين البار والمقص. قيمة تعليمية: أول حاجة بتخبط على المطبات الصغيرة والدركسيون واقف — خبطة خفيفة سريعة في كل مطب، ومش بتبان غير لما البار يتحرك.'},
  wheels:{ar:'العجل والكاوتش',en:'Wheels & tyres',d:'نقطة التلامس الوحيدة مع الأرض. كل قوة دفع وفرملة وانعطاف بتعدي من أربع بقع في حجم الكف.'},
  lights:{ar:'الكشافات',en:'Headlights',d:'الإضاءة الأمامية: من الهالوجين للـLED للمصفوفة اللي بتقفل جزء من الشعاع عشان ما تعميش اللي قدامك.'},
  interior:{ar:'الصالون والطابلوه',en:'Cabin',d:'الكراسي والطابلوه والدركسيون والوسائد الهوائية. الطابلوه فيه عدادات وتحكم التكييف، والدركسيون بيوصّل حركتك للعلبة عبر عمود.'},
  chassis:{ar:'الشاسيه',en:'Ladder frame',d:'في البيك أب والـSUV الثقيل: إطار حديدي منفصل عن الجسم، بيتحمل الشد والحمل، والجسم مركّب عليه بعوازل.'}
};

export function createViewer(canvas) {
  const smallScreen = Math.min(innerWidth, innerHeight) < 760 || /Mobi|Android/i.test(navigator.userAgent);
  const renderer = new THREE.WebGLRenderer({canvas, antialias: !smallScreen, powerPreference: 'high-performance'});
  renderer.setPixelRatio(Math.min(devicePixelRatio, smallScreen ? 1.5 : 2));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.28;
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;

  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0x05080e);
  scene.fog = new THREE.Fog(0x05080e, 22, 55);

  const camera = new THREE.PerspectiveCamera(30, 1, 0.1, 200);
  camera.position.set(4.9, 3.15, 5.6);

  const controls = new OrbitControls(camera, canvas);
  controls.enableDamping = true;
  controls.dampingFactor = 0.075;
  controls.minDistance = 3.0;
  controls.maxDistance = 17;
  controls.maxPolarAngle = Math.PI * 0.495;
  controls.target.set(0, 0.78, 0);

  const hemi = new THREE.HemisphereLight(0xdfe9f5, 0x0b1018, 1.1); scene.add(hemi);
  const key = new THREE.DirectionalLight(0xffffff, 3.6);
  key.position.set(6, 9, 5); key.castShadow = true;
  key.shadow.mapSize.set(smallScreen ? 1024 : 2048, smallScreen ? 1024 : 2048);
  key.shadow.camera.near = 1; key.shadow.camera.far = 32;
  key.shadow.camera.left = -9; key.shadow.camera.right = 9;
  key.shadow.camera.top = 9; key.shadow.camera.bottom = -9;
  key.shadow.bias = -0.0004;
  key.shadow.radius = smallScreen ? 2.5 : 3.5;
  key.shadow.blurSamples = smallScreen ? 8 : 16;
  scene.add(key);
  const rim = new THREE.DirectionalLight(0x66b8ff, 3.0); rim.position.set(-7, 4.5, -6); scene.add(rim);
  const fill = new THREE.DirectionalLight(0x88c8ff, 1.0); fill.position.set(0, 2.5, 8); scene.add(fill);
  scene.add(new THREE.AmbientLight(0x2a3a4f, 1.5));

  const floor = new THREE.Mesh(new THREE.CircleGeometry(17, 64),
    new THREE.MeshStandardMaterial({color:0x0a1018, roughness:0.16, metalness:0.55, envMapIntensity:0.9}));
  floor.rotation.x = -Math.PI/2; floor.receiveShadow = true; scene.add(floor);
  const grid = new THREE.GridHelper(34, 68, 0x1b3550, 0x0f1b2b);
  grid.material.transparent = true; grid.material.opacity = 0.45; grid.position.y = 0.003;
  scene.add(grid);

  const pmrem = new THREE.PMREMGenerator(renderer);
  pmrem.compileEquirectangularShader();
  new RGBELoader().load('../assets/vendor/studio.hdr', (hdr) => {
    hdr.mapping = THREE.EquirectangularReflectionMapping;
    scene.environment = pmrem.fromEquirectangular(hdr).texture;
    hdr.dispose();
  }, undefined, () => {});

  // soft contact shadow under the car
  const cvs = document.createElement('canvas');
  cvs.width = cvs.height = 256;
  const ctx = cvs.getContext('2d');
  const grd = ctx.createRadialGradient(128, 128, 10, 128, 128, 126);
  grd.addColorStop(0, 'rgba(0,0,0,0.85)');
  grd.addColorStop(0.55, 'rgba(0,0,0,0.45)');
  grd.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.fillStyle = grd; ctx.fillRect(0, 0, 256, 256);
  const shadowTex = new THREE.CanvasTexture(cvs);
  const contact = new THREE.Mesh(new THREE.PlaneGeometry(1, 1),
    new THREE.MeshBasicMaterial({map:shadowTex, transparent:true, depthWrite:false, opacity:0.9}));
  contact.rotation.x = -Math.PI / 2;
  contact.position.y = 0.006;
  contact.scale.set(6.4, 2.6, 1);
  scene.add(contact);

  return {renderer, scene, camera, controls, contact};
}

export function makeMaterials(paintHex) {
  return {
    paint: new THREE.MeshPhysicalMaterial({color:paintHex, metalness:0.34, roughness:0.23, clearcoat:1, clearcoatRoughness:0.03, envMapIntensity:2.15}),
    paintDark: new THREE.MeshPhysicalMaterial({color:0x0a0d12, metalness:0.4, roughness:0.5, clearcoat:0.5, envMapIntensity:0.8}),
    glass: new THREE.MeshPhysicalMaterial({color:0x0b1317, metalness:0.0, roughness:0.02, transparent:true, opacity:0.52, envMapIntensity:2.4, clearcoat:1, clearcoatRoughness:0.02, side:THREE.DoubleSide}),
    chrome: new THREE.MeshStandardMaterial({color:0xc8d6e6, metalness:1, roughness:0.12, envMapIntensity:1.6}),
    rubber: new THREE.MeshStandardMaterial({color:0x0b0c0f, metalness:0, roughness:0.95, envMapIntensity:0.5}),
    rim: new THREE.MeshStandardMaterial({color:0xc3ccd6, metalness:1, roughness:0.21, envMapIntensity:1.5}),
    rimDark: new THREE.MeshStandardMaterial({color:0x272d35, metalness:0.92, roughness:0.44, envMapIntensity:0.8}),
    steel: new THREE.MeshStandardMaterial({color:0x8d97a3, metalness:0.95, roughness:0.4}),
    iron: new THREE.MeshStandardMaterial({color:0x4c545e, metalness:0.8, roughness:0.6}),
    alu: new THREE.MeshStandardMaterial({color:0xb9c3cf, metalness:0.9, roughness:0.35}),
    plastic: new THREE.MeshStandardMaterial({color:0x12171f, metalness:0.05, roughness:0.75}),
    copper: new THREE.MeshStandardMaterial({color:0xb87333, metalness:1, roughness:0.35}),
    red: new THREE.MeshStandardMaterial({color:0xb42a35, metalness:0.3, roughness:0.5}),
    blue: new THREE.MeshStandardMaterial({color:0x1d4fd6, metalness:0.4, roughness:0.45}),
    lens: new THREE.MeshPhysicalMaterial({color:0xe6f4ff, metalness:0, roughness:0.02, transparent:true, opacity:0.55, envMapIntensity:2.6})
  };
}


/* A wheel that reads as a wheel: tread band, rounded sidewall shoulders, a dished alloy
   face with spokes and a brake disc behind it. Axis is +z. */
export function makeWheel(wr, ww, mats, withBrake = true){
  const g = new THREE.Group();
  const hw = ww/2;
  const tread = new THREE.Mesh(new THREE.CylinderGeometry(wr*0.985, wr*0.985, ww*0.82, 44, 1, true), mats.rubber);
  tread.rotation.x = Math.PI/2; tread.castShadow = true; g.add(tread);
  [-1, 1].forEach(s => {
    const sh = new THREE.Mesh(new THREE.TorusGeometry(wr*0.90, ww*0.19, 12, 44), mats.rubber);
    sh.position.z = s*hw*0.80; sh.castShadow = true; g.add(sh);
  });
  const barrel = new THREE.Mesh(new THREE.CylinderGeometry(wr*0.66, wr*0.66, ww*0.92, 36, 1, true), mats.rimDark);
  barrel.rotation.x = Math.PI/2; g.add(barrel);
  // an open wheel face: the spokes stand proud of the barrel, so the wheel reads as a wheel
  // instead of a flat disc with a hub in the middle
  const inner = new THREE.Mesh(new THREE.CylinderGeometry(wr*0.30, wr*0.30, ww*0.06, 24), mats.rimDark);
  inner.rotation.x = Math.PI/2; inner.position.z = hw*0.30; g.add(inner);
  for (let i=0;i<5;i++){
    const sp = new THREE.Group();
    const bar = new THREE.Mesh(new THREE.BoxGeometry(wr*0.62, wr*0.125, ww*0.16), mats.rim);
    bar.position.set(wr*0.30, 0, hw*0.36); bar.castShadow = true;
    sp.add(bar); sp.rotation.z = i*Math.PI*2/5;
    g.add(sp);
  }
  const lip = new THREE.Mesh(new THREE.TorusGeometry(wr*0.645, ww*0.055, 8, 40), mats.rim);
  lip.position.z = hw*0.50; g.add(lip);
  const hub = new THREE.Mesh(new THREE.CylinderGeometry(wr*0.155, wr*0.155, ww*0.16, 20), mats.chrome);
  hub.rotation.x = Math.PI/2; hub.position.z = hw*0.56; g.add(hub);
  if (withBrake){
    const disc = new THREE.Mesh(new THREE.CylinderGeometry(wr*0.56, wr*0.56, 0.028, 28), mats.iron);
    disc.rotation.x = Math.PI/2; disc.position.z = -hw*0.10; g.add(disc);
    const cal = new THREE.Mesh(new THREE.BoxGeometry(wr*0.20, wr*0.34, 0.07), mats.red);
    cal.position.set(-wr*0.20, wr*0.44, -hw*0.05); g.add(cal);
  }
  return g;
}

/* ---------- geometry helpers ---------- */
const V3 = (x,y,z)=>new THREE.Vector3(x,y,z);
/* Cut a set of faces out of the body shell and float them a few millimetres proud of it.
   This is how the glass, the bonnet, the boot lid and the roof become separate parts that can be
   highlighted, isolated and pulled out, while they keep the exact shape of the measured body. */
function sliceFaces(srcGeo, pred, offset){
  const g = srcGeo.index ? srcGeo.toNonIndexed() : srcGeo.clone();
  const pos = g.attributes.position, nor = g.attributes.normal;
  const out = [];
  for (let i=0;i<pos.count;i+=3){
    const ax=pos.getX(i),  ay=pos.getY(i),  az=pos.getZ(i);
    const bx=pos.getX(i+1),by=pos.getY(i+1),bz=pos.getZ(i+1);
    const cx=pos.getX(i+2),cy=pos.getY(i+2),cz=pos.getZ(i+2);
    const mx=(ax+bx+cx)/3, my=(ay+by+cy)/3, mz=(az+bz+cz)/3;
    const nx=(nor.getX(i)+nor.getX(i+1)+nor.getX(i+2))/3;
    const ny=(nor.getY(i)+nor.getY(i+1)+nor.getY(i+2))/3;
    const nz=(nor.getZ(i)+nor.getZ(i+1)+nor.getZ(i+2))/3;
    if (!pred(mx,my,mz,nx,ny,nz)) continue;
    const ln = Math.hypot(nx,ny,nz) || 1;
    const dx = nx/ln*offset, dy = ny/ln*offset, dz = nz/ln*offset;
    out.push(ax+dx,ay+dy,az+dz, bx+dx,by+dy,bz+dz, cx+dx,cy+dy,cz+dz);
  }
  const ng = new THREE.BufferGeometry();
  ng.setAttribute('position', new THREE.Float32BufferAttribute(out,3));
  ng.computeVertexNormals();
  return ng;
}

function mesh(geo, mat, x=0,y=0,z=0){ const m=new THREE.Mesh(geo,mat); m.position.set(x,y,z); m.castShadow=true; m.receiveShadow=true; return m; }
function box(w,h,d,mat,x,y,z){ return mesh(new THREE.BoxGeometry(w,h,d), mat, x,y,z); }
function cyl(rt,rb,h,mat,x,y,z,seg=24){ return mesh(new THREE.CylinderGeometry(rt,rb,h,seg), mat, x,y,z); }
function tube(points, r, mat, seg=48){ const c=new THREE.CatmullRomCurve3(points); return mesh(new THREE.TubeGeometry(c, seg, r, 10, false), mat); }

function extrudeProfile(pts, depth, mat, bevel=0.05){
  const s = new THREE.Shape();
  s.moveTo(pts[0][0], pts[0][1]);
  for (let i=1;i<pts.length;i++) s.lineTo(pts[i][0], pts[i][1]);
  s.closePath();
  const g = new THREE.ExtrudeGeometry(s, {depth, bevelEnabled:true, bevelSize:bevel, bevelThickness:bevel, bevelSegments:3, curveSegments:12});
  g.translate(0,0,-depth/2);
  const m = new THREE.Mesh(g, mat);
  m.castShadow = true; m.receiveShadow = true;
  return m;
}

function taper(obj, beltY, roofY, kRoof=0.26, kEnd=0.10, halfL=2.3){
  const p = obj.geometry.attributes.position;
  for (let i=0;i<p.count;i++){
    const x=p.getX(i), y=p.getY(i), z=p.getZ(i);
    const ry = Math.min(1, Math.max(0,(y-beltY)/(roofY-beltY+1e-6)));
    const rx = Math.min(1, Math.max(0,(Math.abs(x)-(halfL*0.62))/(halfL*0.42)));
    p.setZ(i, z*(1-kRoof*ry)*(1-kEnd*rx));
  }
  p.needsUpdate = true; obj.geometry.computeVertexNormals();
}


/* ---------- lofted body ---------- */
function squircle(w, yb, yt, n=3.4, M=32){
  const cy=(yb+yt)/2, hy=Math.max(0.01,(yt-yb)/2), pts=[];
  for(let j=0;j<M;j++){
    const th = j/M*Math.PI*2, c=Math.cos(th), si=Math.sin(th);
    const z = Math.sign(c)*Math.pow(Math.abs(c), 2/n)*w;
    const y = cy + Math.sign(si)*Math.pow(Math.abs(si), 2/n)*hy;
    pts.push([z,y]);
  }
  return pts;
}
function loft(sections, mat, capStart=true, capEnd=true){
  const M = sections[0].pts.length, N = sections.length;
  const pos=[], idx=[];
  for (let i=0;i<N;i++){ const s=sections[i];
    for (let j=0;j<M;j++){ pos.push(s.x, s.pts[j][1], s.pts[j][0]); } }
  for (let i=0;i<N-1;i++){
    for (let j=0;j<M;j++){
      const j2=(j+1)%M, a=i*M+j, b=i*M+j2, c=(i+1)*M+j2, d=(i+1)*M+j;
      idx.push(a,c,b, a,d,c);
    }
  }
  // caps
  if (capStart){ const c0 = pos.length/3; pos.push(sections[0].x, (sections[0].pts.reduce((a,p)=>a+p[1],0))/M, 0);
    for(let j=0;j<M;j++){ idx.push(c0, (j+1)%M, j); } }
  if (capEnd){ const c1 = pos.length/3, base=(N-1)*M; const s=sections[N-1];
    pos.push(s.x, (s.pts.reduce((a,p)=>a+p[1],0))/M, 0);
    for(let j=0;j<M;j++){ idx.push(c1, base+j, base+(j+1)%M); } }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos,3));
  g.setIndex(idx); g.computeVertexNormals();
  const m = new THREE.Mesh(g, mat); m.castShadow=true; m.receiveShadow=true; m.material.side = THREE.DoubleSide; return m;
}
function lerpKeys(keys, t){
  if (t<=keys[0][0]) return keys[0][1];
  for (let i=0;i<keys.length-1;i++){
    const [t0,v0]=keys[i],[t1,v1]=keys[i+1];
    if (t>=t0 && t<=t1) return v0 + (v1-v0)*(t-t0)/(t1-t0);
  }
  return keys[keys.length-1][1];
}

/* ---------- car builder ---------- */
/* ---------- licensed CC BY 4.0 base meshes (vinish.dev) ---------- */
export const MESH_BASE = { sedan:'executive-sedan', suv:'luxury-suv', hatch:'hot-hatchback',
  fastback:'electric-fastback', sport:'sport-sedan' };
const _gltfLoader = new GLTFLoader();
const _gltfDraco = new DRACOLoader();
_gltfDraco.setDecoderPath(new URL('./vendor/draco/', import.meta.url).href);
_gltfLoader.setDRACOLoader(_gltfDraco);
const _meshCache = {};

export function loadBodyBase(body, urlBase = '../assets/models/'){
  // body is the licensed shell name from the catalog (spec.mesh), or a body type as a fallback
  const name = MESH_BASE[body] || body || MESH_BASE.sedan;
  if (_meshCache[name]) return Promise.resolve(_meshCache[name]);
  return new Promise((resolve, reject) => {
    _gltfLoader.load(urlBase + name + '.glb',
      g => { _meshCache[name] = g.scene; resolve(g.scene); },
      undefined,
      err => reject(err));
  });
}

/* Fit a base mesh to a model's real dimensions and split it into teardown parts. */
/* Fit a licensed base mesh to a model: real dimensions plus that model's side silhouette. */
export function fitBodyMesh(src, spec, mats){
  const root = src.clone(true);
  root.updateMatrixWorld(true);

  const bb0 = new THREE.Box3().setFromObject(root);
  const size0 = bb0.getSize(new THREE.Vector3());
  const zLo = bb0.min.z, zHi = bb0.max.z, len0 = Math.max(1e-3, zHi - zLo);
  const yFloor = bb0.min.y, h0 = Math.max(1e-3, bb0.max.y - yFloor);

  // which end is the front? wheel node names carry it
  let frontIsLow = true, sawWheels = false;
  root.traverse(o => {
    const n = o.name || '';
    if (/wheel_?f/i.test(n)) { frontIsLow = o.position.z < 0 ? true : frontIsLow; sawWheels = true; }
  });
  if (!sawWheels) frontIsLow = true;

  // split wheel nodes from body meshes
  const wheelNodes = [], wheelInfo = [], bodyMeshes = [];
  root.traverse(o => {
    if (/^wheel/i.test(o.name || '') && o.children.length) wheelNodes.push(o);
  });
  const isInWheel = (o) => wheelNodes.some(w => { let p = o; while (p) { if (p === w) return true; p = p.parent; } return false; });
  root.traverse(o => { if (o.isMesh && o.geometry && o.geometry.attributes.position && !isInWheel(o)) bodyMeshes.push(o); });

  // Per-model shape = the licensed shell scaled to that model's real width, height and length,
  // then a continuous piecewise-linear remap of the length axis that puts the donor's axles on
  // this model's real wheelbase and overhangs. It is a function of z only, so neighbouring
  // vertices move together and the panels stay joined. (A per-station vertical silhouette warp
  // was tried twice and rejected: it tears the shell.)
  root.scale.set(spec.W / size0.x, spec.H / size0.y, spec.L / size0.z);
  root.updateMatrixWorld(true);

  const _bbS = new THREE.Box3().setFromObject(root);
  const zLo2 = _bbS.min.z, zHi2 = _bbS.max.z;
  const fAxle = [], rAxle = [];
  wheelNodes.forEach(w => {
    const p = new THREE.Vector3();
    w.getWorldPosition(p);
    (/wheel_?f/i.test(w.name || '') ? fAxle : rAxle).push(p.z);
  });
  if (fAxle.length && rAxle.length){
    const mean = a => a.reduce((x, y) => x + y, 0) / a.length;
    const a = zLo2, d = zHi2;
    let b = mean(fAxle), c = mean(rAxle);
    if (b > c){ const t = b; b = c; c = t; }
    // targets: same overall length, this model's wheelbase, overhangs split 45 / 55
    const over = Math.max(0.1, spec.L - spec.wb);
    const A = a, B = a + over * 0.45, C = B + spec.wb, D = d;
    if (b > a && c > b && c < d && C < d && B > A){
      const remap = (z) => {
        if (z <= b) return A + (B - A) * ((z - a) / Math.max(1e-6, b - a));
        if (z <= c) return B + (C - B) * ((z - b) / Math.max(1e-6, c - b));
        return C + (D - C) * ((z - c) / Math.max(1e-6, d - c));
      };
      const v2 = new THREE.Vector3(), inv2 = new THREE.Matrix4();
      bodyMeshes.forEach(o => {
        const pos = o.geometry.attributes.position;
        inv2.copy(o.matrixWorld).invert();
        for (let i = 0; i < pos.count; i++){
          v2.fromBufferAttribute(pos, i).applyMatrix4(o.matrixWorld);
          if (v2.z > a && v2.z < d) v2.z = remap(v2.z);
          v2.applyMatrix4(inv2);
          pos.setXYZ(i, v2.x, v2.y, v2.z);
        }
        pos.needsUpdate = true;
        o.geometry.computeVertexNormals();
        o.geometry.computeBoundingSphere();
      });
      wheelNodes.forEach(w => {
        const p = new THREE.Vector3();
        w.getWorldPosition(p);
        if (p.z > a && p.z < d) w.position.z += (remap(p.z) - p.z) / Math.max(1e-6, root.scale.z);
      });
      root.updateMatrixWorld(true);
    }
  }

  // real glass instead of the donor's flat dark panels
  bodyMeshes.forEach(o => {
    const m = o.material;
    if (m && m.name && /glass|window|glazing|windshield/i.test(m.name)) o.material = mats.glass;
  });

  // exterior panels in the model's colour
  const tally = new Map();
  let namedPaint = null;
  bodyMeshes.forEach(o => {
    const m = o.material;
    if (!m || !m.color) return;
    if (m.transparent && m.opacity < 0.95) return;
    // the donor packs name their paint materials (Paint_Blue, CarPaint, Body ...): trust the name
    if (namedPaint === null && /paint|body|carrosserie|exterior/i.test(m.name || '')) namedPaint = m.color.getHex();
    if (m.metalness !== undefined && m.metalness > 0.85 && (m.roughness || 0) < 0.35) return;
    const l = (m.color.r + m.color.g + m.color.b) / 3;
    if (l < 0.12) return;
    const sz = new THREE.Box3().setFromObject(o).getSize(new THREE.Vector3());
    const vol = Math.max(0.0001, sz.x * sz.y * sz.z);
    const k = m.color.getHex();
    tally.set(k, (tally.get(k) || 0) + vol);
  });
  let bodyColor = namedPaint, best = 0;
  if (bodyColor === null) tally.forEach((val, k) => { if (val > best) { best = val; bodyColor = k; } });
  if (bodyColor === null){
    // nothing qualified as paint: fall back to the biggest opaque material so every car still
    // takes the model's colour instead of keeping the donor's
    const byKey = new Map();
    bodyMeshes.forEach(o => {
      const m = o.material;
      if (!m || !m.color || (m.transparent && m.opacity < 0.95)) return;
      const sz = new THREE.Box3().setFromObject(o).getSize(new THREE.Vector3());
      const k = m.color.getHex();
      byKey.set(k, (byKey.get(k) || 0) + Math.max(1e-4, sz.x * sz.y * sz.z));
    });
    let best2 = 0;
    byKey.forEach((val, k) => { if (val > best2) { best2 = val; bodyColor = k; } });
  }
  bodyMeshes.forEach(o => {
    const m = o.material;
    if (m && m.color && bodyColor !== null && m.color.getHex() === bodyColor &&
        !(m.transparent && m.opacity < 0.95)) o.material = mats.paint;
    o.castShadow = true; o.receiveShadow = true;
  });

  // where the axles ended up, before the whole thing is rotated into place
  wheelNodes.forEach(w => {
    const p = new THREE.Vector3();
    w.getWorldPosition(p);
    wheelInfo.push({ z: p.z, side: (p.x < 0 ? -1 : 1) });
  });

  const wrap = new THREE.Group();
  wrap.add(root);
  wrap.rotation.y = Math.PI / 2;
  wrap.updateMatrixWorld(true);
  const bbW = new THREE.Box3().setFromObject(wrap);
  wrap.position.y -= bbW.min.y;
  wrap.position.x -= (bbW.min.x + bbW.max.x) / 2;
  wrap.position.z -= (bbW.min.z + bbW.max.z) / 2;

  // The donor's wheels are scaled non-uniformly with the shell, so they come out as ellipses.
  // Hide them and drop in round wheels at this model's real radius, width and track.
  // The fit scales the shell non-uniformly, so the donor's own wheels came out as ellipses and sat
  // inboard. Counter-scale each wheel node about its own centre so the wheel is round again and at
  // this model's real radius, and keep it in the arch the shell already cut for it.
  wheelNodes.forEach(w => {
    w.updateWorldMatrix(true, true);
    const ws = new THREE.Vector3(); w.getWorldScale(ws);
    const bb = new THREE.Box3().setFromObject(w);
    const sz = bb.getSize(new THREE.Vector3());
    const r0 = Math.max(sz.y, sz.x) / 2;            // round face lies in the vertical plane
    const k = (spec.wr || 0.32) / Math.max(1e-3, r0);
    w.scale.set(k / Math.max(1e-4, ws.x), k / Math.max(1e-4, ws.y), k / Math.max(1e-4, ws.z));
    w.updateMatrixWorld(true);
  });
  // The family shells carry no wheels of their own, so the car was standing on its sills with bare
  // suspension arms showing. Lift the shell to a real ride height and bolt on round wheels at this
  // model's real tyre radius, track and wheelbase, which is what the arches were cut for.
  if (!wheelInfo.length){
    const radius = spec.wr || 0.32, width = spec.ww || (radius * 0.72);
    const halfTrack = (spec.track || (spec.W - 0.14)) / 2;
    const clear = spec.clear || 0.14;
    wrap.position.y += clear;
    [-1, 1].forEach(ax => [-1, 1].forEach(sd => {
      const wheel = makeWheel(radius, width, mats, true);
      wheel.position.set(ax * spec.wb / 2, radius, sd * halfTrack);
      wrap.add(wheel);
    }));
  }
  try { document.body.dataset.wheels = JSON.stringify({ info: wheelInfo, sc: root.scale.toArray(), span: [zLo2, zHi2] }); } catch(e){}
  return { root: wrap, bodyColor };
}

export function buildCar(spec, mats){
  const T = (typeof spec === 'string') ? TYPES[spec]
          : Object.assign({}, TYPES[spec.body] || TYPES.sedan, spec);
  const L=T.L, W=T.W, H=T.H, wb=T.wb, wr=T.wr, ww=T.ww, cl=T.clear;
  const y0 = cl;                       // body bottom
  const belt = H*0.66;                 // beltline: real cars sit at about two thirds of roof height
  const roof = H;
  /* ----- real side silhouette -----
     T.sil is the published side outline of this exact model, sampled along the length from the
     front bumper (t=0) to the rear bumper (t=1), height as a fraction of the roof. It is what
     separates a Corolla from an Accent: bonnet height and slope, cowl, roof peak and its
     position, rear glass rake, boot height, bumper heights. Where a model has no measured
     profile we fall back to the generic type curve. */
  const sil = (Array.isArray(T.sil) && T.sil.length > 4) ? T.sil : null;
  const silAt = (t) => {
    if (!sil) return 0;
    const u = Math.min(1, Math.max(0, t));
    for (let i=1;i<sil.length;i++){
      if (u <= sil[i][0]){
        const [t0,h0] = sil[i-1], [t1,h1] = sil[i];
        const k = (u - t0) / Math.max(1e-6, t1 - t0);
        return h0 + (h1-h0)*k;
      }
    }
    return sil[sil.length-1][1];
  };
  const silY = (t) => y0 + silAt(t) * (H - y0);
  const halfL = L/2, halfW = W/2;

  /* ----- cabin span and beltline, read off the same measured profile -----
     c0 is the cowl (windscreen base) and c1 the point where the roof line stops falling and the
     boot lid starts. A traced model carries them as T.cabT; otherwise they are the dips either
     side of the roof. Everything above the beltline is a separate loft, so the body no longer
     extrudes the roof out of one slab. */
  const isPickup = (T.parts || []).includes('chassis');
  let c0 = isPickup ? 0.30 : (T.cab ? T.cab[0] : 0.33), c1 = isPickup ? 0.66 : (T.cab ? T.cab[1] : 0.80);
  if (sil && !isPickup){
    if (Array.isArray(T.cabT) && T.cabT.length === 2){ c0 = T.cabT[0]; c1 = T.cabT[1]; }
    else {
      let a = null, b = null;
      for (let i=1;i<200;i++){ const t=i/200; if (silY(t) > belt+0.04){ if (a===null) a=t; b=t; } }
      if (a !== null && b - a > 0.12){ c0 = a; c1 = b; }
    }
  }
  /* the beltline the doors stop at: the measured cowl height, easing up towards the rear deck */
  const beltAt = (t) => {
    if (!sil) return belt;
    const u = Math.min(1, Math.max(0, (t-c0)/Math.max(1e-6, c1-c0)));
    const s = u*u*(3-2*u);
    return silY(c0) + (silY(c1)-silY(c0))*0.42*s;
  };
  /* shell top: measured bonnet and boot outside the cabin, the beltline through it, eased at both
     ends so the body does not step under the A and C pillars */
  const deckTop = (t) => {
    if (!sil) return belt;
    const w = 0.03;
    if (t <= c0-w || t >= c1+w) return silY(t);
    const bl = beltAt(Math.min(c1, Math.max(c0, t)));
    if (t < c0){ const k=(t-(c0-w))/w; return silY(t)*(1-k)+bl*k; }
    if (t > c1){ const k=(t-c1)/w; return bl*(1-k)+silY(t)*k; }
    return bl;
  };
  const car = new THREE.Group();
  const parts = {};

  const addPart = (key, obj, dir) => {
    const g = new THREE.Group();
    g.userData.key = key;
    g.add(obj);
    g.position.set(0,0,0);
    car.add(g);
    parts[key] = {obj:g, dir: V3(dir[0],dir[1],dir[2]), home: V3(0,0,0)};
    return g;
  };

  /* ----- lower body (lofted) ----- */
  let topKeys;
  if (sil && !isPickup){
    // bonnet, boot and both bumper heights come straight from the measured outline; through the
    // cabin the shell stops at the beltline, where the greenhouse loft takes over
    topKeys = [];
    for (let i=0;i<=60;i++){ const t = i/60; topKeys.push([t, deckTop(t)]); }
  } else {
    topKeys = isPickup
      ? [[0, y0+0.18],[0.05, y0+0.30],[0.12, belt*0.92],[0.26, belt],[0.44, belt*0.99],[0.50, belt*0.72],[0.98, belt*0.72],[1, y0+0.26]]
      : [[0, y0+0.16],[0.04, y0+0.30],[0.11, belt*0.88],[0.24, belt*0.99],[0.40, belt],[0.86, belt],[0.96, belt*0.96],[1, y0+0.26]];
  }
  const widthKeys = [[0, W*0.40],[0.07, W*0.455],[0.18, W*0.50],[0.80, W*0.50],[0.94, W*0.475],[1, W*0.42]];
  /* ----- body shell: extruded side profile with real wheel arches ----- */
  const archR = wr + 0.035;
  const shape = new THREE.Shape();
  const N = 48;
  shape.moveTo(-halfL, y0);
  for (let i=0;i<N;i++){
    const t = i/(N-1);
    shape.lineTo(-halfL + t*L, lerpKeys(topKeys, t));
  }
  shape.lineTo(halfL, y0);
  shape.lineTo(wb/2 + archR, y0);
  shape.lineTo(wb/2 + archR, wr);
  shape.absarc(wb/2, wr, archR, 0, Math.PI, false);
  shape.lineTo(wb/2 - archR, y0);
  shape.lineTo(-wb/2 + archR, y0);
  shape.lineTo(-wb/2 + archR, wr);
  shape.absarc(-wb/2, wr, archR, 0, Math.PI, false);
  shape.lineTo(-wb/2 - archR, y0);
  shape.lineTo(-halfL, y0);

  const shellDepth = W*0.90;
  const bodyGeo = new THREE.ExtrudeGeometry(shape, {
    depth: shellDepth, bevelEnabled:true, bevelThickness:0.05, bevelSize:0.05,
    bevelSegments:3, steps:1, curveSegments:16
  });
  bodyGeo.translate(0, 0, -shellDepth/2);
  // tumblehome (the greenhouse leans in above the shoulder) and plan taper (the nose and tail are
  // narrower than the middle) are what stop the body reading as a slab
  const tumble = (y) => {
    const ky = Math.min(1, Math.max(0, (y - belt*0.80) / Math.max(0.01, roof - belt*0.80)));
    return 1 - 0.20*ky;
  };
  const planTaper = (x) => 1 - 0.17*Math.pow(Math.min(1, Math.abs(x)/halfL), 2.2);
  const halfWAt = (x, y) => lerpKeys(widthKeys, (x + halfL)/L) * tumble(y) * planTaper(x);
  {
    const p = bodyGeo.attributes.position;
    for (let i=0;i<p.count;i++){
      const x = p.getX(i), y = p.getY(i), z = p.getZ(i);
      p.setZ(i, z * tumble(y) * planTaper(x));
    }
    bodyGeo.computeVertexNormals();
  }
  mats.paint.side = THREE.DoubleSide;
  const bodyGrp = new THREE.Group();
  bodyGrp.add(mesh(bodyGeo, mats.paint));
  // fender lips over the arches
  if (!sil) [[-1,-1],[-1,1],[1,-1],[1,1]].forEach(([sx,sz])=>{
    const lip = mesh(new THREE.TorusGeometry(archR, 0.03, 8, 26, Math.PI), mats.paintDark,
      sx*(wb/2), wr, sz*(W*0.45 - 0.012));
    lip.rotation.y = Math.PI/2;
    bodyGrp.add(lip);
  });
  // bumpers + sills
  if (!sil){
    bodyGrp.add(box(0.13, 0.19, W*0.80, mats.paintDark, -halfL+0.045, y0+0.14, 0));
    bodyGrp.add(box(0.13, 0.19, W*0.80, mats.paintDark,  halfL-0.045, y0+0.14, 0));
  }
  bodyGrp.add(box(L*0.36, 0.05, W*0.56, mats.paintDark, 0, y0+0.015, 0));
  addPart('body', bodyGrp, [0, 1.9, 0]);

  /* ----- greenhouse: glass loft + roof + pillars ----- */
  const cabLen = (c1-c0)*L;
  const roofKeys = [[0, belt-0.02],[0.10, roof-0.03],[0.22, roof],[0.78, roof],[0.90, roof-0.04],[1, belt-0.02]];
  // real roof line: windscreen rake, roof peak position and rear glass rake come from the profile
  const roofAtU = (u) => sil ? Math.min(roof, silY(c0 + u*(c1-c0))) : lerpKeys(roofKeys, u);
  const roofAt = (u) => roofAtU(u);
  const cabW = W*0.33;
  const xa = -halfL + (c0+0.055*(c1-c0))*L, xb = -halfL + (c0+0.60*(c1-c0))*L, xc = -halfL + (c1-0.04*(c1-c0))*L;

  if (sil && !isPickup){
    /* ----- greenhouse: lofted from the beltline up to the measured roof line -----
       One closed section per station, so the windscreen rake, the roof crown and the backlight
       all come from the traced outline, and the section is narrower at the top than at the belt
       so the greenhouse tapers in against the body. Glass and roof are then cut out of the loft. */
    const GN = 28;
    const bodyHalfAt = (x) => lerpKeys(widthKeys, (x+halfL)/L) * planTaper(x);
    const ghSec = (u) => {
      const t = c0 + u*(c1-c0), x = -halfL + t*L;
      const yb = deckTop(t) - 0.015;
      const yt = Math.max(yb + 0.03, silY(t));
      const h = yt - yb;
      const wb = bodyHalfAt(x) * 0.93;
      const wt = bodyHalfAt(x) * 0.66 * (0.93 + 0.07*Math.sin(Math.PI*u));
      // the last side point is the roof rail: the glass/roof split lands exactly on it, so the
      // boundary never cuts through a quad and leaves a sawtooth edge
      const right = [[wb, yb], [wb*0.995, yb+0.34*h], [wt*1.02, yb+0.60*h], [wt*0.99, yb+0.74*h]];
      const crown = [[wt*0.93, yt-0.020*h], [wt*0.72, yt-0.004*h], [wt*0.36, yt], [0, yt]];
      const pts = [];
      right.forEach(p=>pts.push(p));
      crown.forEach(p=>pts.push(p));
      for (let k=crown.length-1;k>=0;k--) pts.push([-crown[k][0], crown[k][1]]);
      for (let k=right.length-1;k>=0;k--) pts.push([-right[k][0], right[k][1]]);
      pts.push([-wb*0.45, yb-0.004], [wb*0.45, yb-0.004]);
      // wound the other way, so the loft's normals face out and the roof is lit like the body
      pts.reverse();
      return {x, pts, yb, yt, wt};
    };
    const gsecs = [];
    for (let i=0;i<GN;i++) gsecs.push(ghSec(i/(GN-1)));
    const ghGeo = loft(gsecs, mats.paint, true, true).geometry;
    /* glass and roof are split by where the face sits on the loft, not by its normal: the ring's
       winding flips the normals in places, and a normal test then punched holes in the roof */
    const isRoofFace = (x, y) => {
      const t = (x+halfL)/L, yb = deckTop(t), yt = Math.max(yb+0.03, silY(t));
      return y > yb + 0.74*(yt-yb);   // the roof rail ring point: above it is paint, below is glass
    };
    const glassGeo = sliceFaces(ghGeo, (x,y,z,nx,ny,nz) =>
      Math.abs(nx) < 0.70 && y > deckTop((x+halfL)/L) - 0.02 && !isRoofFace(x,y), 0.006);
    addPart('glass', mesh(glassGeo, mats.glass), [0, 1.5, 0]);
    const roofGeo = sliceFaces(ghGeo, (x,y,z,nx,ny,nz) => Math.abs(nx) < 0.70 && isRoofFace(x,y), 0.004);
    const roofGrp0 = new THREE.Group(); roofGrp0.add(mesh(roofGeo, mats.paint));
    // pillars sit on the loft's own skin, not beside it
    [0.045, 0.50, 0.955].forEach(u=>{
      const s2 = ghSec(u);
      [-1,1].forEach(sd=>{
        const ph = Math.max(0.05, (s2.yt-s2.yb)*0.72);
        roofGrp0.add(box(0.055, ph, 0.035, mats.paintDark, s2.x, s2.yb + ph/2, sd*s2.wt*0.90));
      });
    });
    addPart('roof', roofGrp0, [0, 1.75, 0]);
  } else {
  const gsecs = [];
  const GN = 26;
  for (let i=0;i<GN;i++){
    const u = i/(GN-1), x = -halfL + (c0 + u*(c1-c0))*L;
    const yt = roofAtU(u);
    const w = cabW * (0.86 + 0.14*Math.sin(Math.PI*u));
    gsecs.push({x, pts: squircle(w, belt-0.03, yt, 4.0)});
  }
  addPart('glass', loft(gsecs, mats.glass), [0, 1.5, 0]);

  const roofGrp = new THREE.Group();
  const rsecs = [];
  for (let i=0;i<GN;i++){
    const u = i/(GN-1), x = -halfL + (c0 + u*(c1-c0))*L;
    const yt = roofAtU(u);
    const w = cabW * (0.86 + 0.14*Math.sin(Math.PI*u)) * 0.97;
    rsecs.push({x, pts: squircle(w, yt-0.03, yt+0.02, 4.6)});
  }
  roofGrp.add(loft(rsecs, mats.paint));
  const pil = (x, y1, y2, z)=>{
    const p = box(0.085, Math.abs(y2-y1), 0.055, mats.paintDark, x, (y1+y2)/2, z);
    roofGrp.add(p);
  };
  [-1,1].forEach(s=>{
    pil(xa, belt-0.05, roofAt(0.055)-0.035, s*cabW*0.80);
    pil(xb, belt-0.05, roofAt(0.60)-0.035, s*cabW*0.82);
    pil(xc, belt-0.05, roofAt(0.96)-0.035, s*cabW*0.80);
  });
  addPart('roof', roofGrp, [0, 1.75, 0]);
  }

  /* ----- doors ----- */
  const doors = new THREE.Group();
  const dH = belt-y0-0.08;
  const xd0 = -halfL + (c0+0.06*(c1-c0))*L, xd1 = -halfL + (c1-0.05*(c1-c0))*L;
  const seamZ = (x, y) => halfWAt(x, y) * 0.998;   // the seam is on the skin, not beside it
  [-1,1].forEach(s2=>{
    const zA = seamZ(xd0, y0+0.05+dH/2), zB = seamZ((xd0+xd1)/2, y0+0.05+dH/2), zC = seamZ(xd1, y0+0.05+dH/2);
    const sH = dH*0.92, sY = y0+0.04+sH/2;
    doors.add(box(0.010, sH, 0.010, mats.paintDark, xd0, sY, s2*zA*0.995));
    doors.add(box(0.010, sH, 0.010, mats.paintDark, (xd0+xd1)/2, sY, s2*zB*0.995));
    doors.add(box(0.010, sH, 0.010, mats.paintDark, xd1, sY, s2*zC*0.995));
    const hx1 = xd0+(xd1-xd0)*0.34, hx2 = xd0+(xd1-xd0)*0.84, hy = belt-0.11;
    doors.add(box(0.14,0.026,0.016, mats.chrome, hx1, hy, s2*seamZ(hx1, hy)*1.004));
    doors.add(box(0.14,0.026,0.016, mats.chrome, hx2, hy, s2*seamZ(hx2, hy)*1.004));
    const mx = xa + 0.04, my = belt - 0.055, mz = seamZ(mx, my);
    const mBase = sil ? halfWAt(mx, beltAt((mx+halfL)/L)) : mz;
    doors.add(box(0.030,0.026,0.045, mats.paintDark, mx, my+0.01, s2*(mBase+0.02)));
    doors.add(box(0.075,0.050,0.045, mats.paintDark, mx, my+0.03, s2*(mBase+0.055)));
  });
  addPart('doors', doors, [0,0,1.7]);

  /* ----- hood & trunk (follow body top) ----- */
  function topPanel(t0, t1, inset, mat){
    const secs = [];
    const n = 10;
    for (let i=0;i<n;i++){
      const t = t0 + (t1-t0)*i/(n-1);
      const x = -halfL + t*L;
      const yt = lerpKeys(topKeys, t), w = lerpKeys(widthKeys, t)*inset;
      secs.push({x, pts: squircle(w, yt-0.035, yt+0.004, 4.5, 20)});
    }
    return loft(secs, mat);
  }
  if (sil && !isPickup){
    const hoodGeo = sliceFaces(bodyGeo, (x,y,z,nx,ny,nz) =>
      ny > 0.50 && x > -halfL+0.02*L && x < -halfL+0.31*L, 0.005);
    addPart('hood', mesh(hoodGeo, mats.paint), [0, 1.5, 0]);
    if (T.parts.includes('trunk')){
      const trunkGeo = sliceFaces(bodyGeo, (x,y,z,nx,ny,nz) =>
        ny > 0.45 && x > halfL-0.18*L && x < halfL-0.02*L, 0.005);
      addPart('trunk', mesh(trunkGeo, mats.paint), [0, 1.4, 0]);
    }
  } else {
    const hood = topPanel(0.035, 0.285, 0.93, mats.paint);
    addPart('hood', hood, [0, 1.5, 0]);
    if (T.parts.includes('trunk')){
      const trunk = topPanel(0.845, 0.975, 0.93, mats.paint);
      addPart('trunk', trunk, [0, 1.4, 0]);
    }
  }

  /* ----- wheels ----- */
  const wheelsGrp = new THREE.Group();
  const brakeGrp = new THREE.Group();
  const suspGrp = new THREE.Group();
  const wx = wb/2, wz = halfW - ww*0.55;
  [[-1,-1],[-1,1],[1,-1],[1,1]].forEach(([sx,sz])=>{
    const g = new THREE.Group();
    const tire = cyl(wr, wr, ww, mats.rubber, 0,0,0, 32);
    tire.rotation.x = Math.PI/2;
    g.add(tire);
    const rimD = cyl(wr*0.64, wr*0.64, ww*1.02, mats.rim, 0,0,0, 28);
    rimD.rotation.x = Math.PI/2; g.add(rimD);
    for (let i=0;i<5;i++){
      const sp = box(wr*0.95, 0.05, 0.05, mats.rim, 0,0,0);
      sp.rotation.z = i*Math.PI/5; g.add(sp);
    }
    g.add(cyl(wr*0.16, wr*0.16, ww*1.06, mats.chrome, 0,0,0, 16).rotateX(Math.PI/2));
    g.position.set(sx*wx, wr, sz*wz);
    wheelsGrp.add(g);

    // brake disc + caliper
    const disc = cyl(wr*0.74, wr*0.74, 0.026, mats.iron, sx*wx, wr, sz*(wz-ww*0.55), 24);
    disc.rotation.x = Math.PI/2; brakeGrp.add(disc);
    const cal = box(0.10, 0.16, 0.06, mats.red, sx*wx+0.12, wr+0.02, sz*(wz-ww*0.55));
    brakeGrp.add(cal);

    // strut + spring
    const st = cyl(0.035,0.035,0.42, mats.chrome, sx*wx, wr+0.30, sz*(halfW-0.22), 12);
    suspGrp.add(st);
    const helixPts = [];
    for (let i=0;i<=44;i++){
      const a = i/44*Math.PI*7;
      helixPts.push(V3(sx*wx + Math.cos(a)*0.075, wr+0.13 + i*0.0055, sz*(halfW-0.22) + Math.sin(a)*0.075));
    }
    suspGrp.add(tube(helixPts, 0.012, mats.steel, 90));
    suspGrp.add(box(0.10,0.06,0.10, mats.iron, sx*wx, wr+0.50, sz*(halfW-0.22)));
  });
  /* ----- cabin: seats, dash, steering wheel (what you see once the shell comes off) ----- */
  const cabinGrp = new THREE.Group();
  const seatMat = mats.plastic, trimMat = mats.paintDark;
  const seatBase = (x, z) => {
    const b = box(0.52, 0.13, 0.50, seatMat, x, y0+0.42, z); cabinGrp.add(b);
    const back = box(0.13, 0.60, 0.48, seatMat, x-0.30, y0+0.74, z);
    back.rotation.z = 0.14; cabinGrp.add(back);
    const head = box(0.10, 0.16, 0.26, seatMat, x-0.34, y0+1.10, z); cabinGrp.add(head);
  };
  seatBase(belt*0.55,  W*0.19); seatBase(belt*0.55, -W*0.19);
  cabinGrp.add(box(0.56, 0.14, W*0.66, seatMat, -belt*0.72, y0+0.40, 0));
  const rearBack = box(0.13, 0.54, W*0.66, seatMat, -belt*0.72-0.32, y0+0.70, 0);
  rearBack.rotation.z = 0.12; cabinGrp.add(rearBack);
  cabinGrp.add(box(0.30, 0.26, W*0.86, trimMat, belt*0.86, y0+0.66, 0));
  cabinGrp.add(box(0.26, 0.10, W*0.80, mats.plastic, belt*0.86, y0+0.80, 0));
  cabinGrp.add(box(0.62, 0.15, 0.22, trimMat, belt*0.42, y0+0.34, 0));
  const sw = new THREE.Mesh(new THREE.TorusGeometry(0.17, 0.022, 8, 28), mats.plastic);
  sw.position.set(belt*0.70, y0+0.78, W*0.21); sw.rotation.y = Math.PI/2; cabinGrp.add(sw);
  cabinGrp.add(cyl(0.035,0.035,0.30, mats.steel, belt*0.70, y0+0.78, W*0.21).rotateZ(Math.PI/2));
  addPart('interior', cabinGrp, [0,0.9,0]);

  addPart('wheels', wheelsGrp, [0,0,2.4]);
  addPart('brakes', brakeGrp, [0,0.3,1.9]);
  addPart('susp', suspGrp, [0,1.2,1.2]);

  /* ----- engine bay ----- */
  const engX = -halfL + 0.52;
  const eng = new THREE.Group();
  eng.add(box(0.58, 0.40, 0.52, mats.iron, engX, y0+0.34, 0));
  eng.add(box(0.58, 0.15, 0.50, mats.alu, engX, y0+0.61, 0));
  eng.add(box(0.50, 0.07, 0.40, mats.plastic, engX, y0+0.72, 0));
  eng.add(box(0.44, 0.12, 0.38, mats.plastic, engX, y0+0.16, 0));
  for (let i=0;i<4;i++){
    const t = cyl(0.028,0.028,0.20, mats.steel, engX-0.18+i*0.12, y0+0.50, 0.28, 10);
    t.rotation.x = 0.5; eng.add(t);
  }
  eng.add(cyl(0.09,0.09,0.5, mats.plastic, engX+0.02, y0+0.50, -0.30, 14).rotateX(Math.PI/2));
  addPart('engine', eng, [0, 1.1, 0]);

  /* ----- driveline ----- */
  const gb = new THREE.Group();
  gb.add(box(0.40, 0.30, 0.36, mats.alu, engX+0.62, y0+0.28, 0));
  gb.add(cyl(0.13,0.13,0.14, mats.steel, engX+0.40, y0+0.30, 0, 16).rotateZ(Math.PI/2));
  if (T.parts.includes('torque')) gb.add(cyl(0.17,0.14,0.10, mats.chrome, engX+0.40, y0+0.30, 0, 20).rotateZ(Math.PI/2));
  addPart('gearbox', gb, [0.9, 0.7, 0]);

  if (T.parts.includes('clutch')) addPart('clutch', cyl(0.15,0.15,0.04, mats.iron, engX+0.40, y0+0.30, 0, 20).rotateZ(Math.PI/2), [0.6,0.5,0]);
  if (T.parts.includes('torque')) addPart('torque', cyl(0.19,0.16,0.12, mats.chrome, engX+0.40, y0+0.30, 0, 24).rotateZ(Math.PI/2), [0.6,0.5,0]);

  const halfShafts = new THREE.Group();
  [-1,1].forEach(s=>{
    const sh = cyl(0.035,0.035, Math.abs(wz)*0.9, mats.steel, engX+0.62, y0+0.28, s*wz*0.45, 10);
    sh.rotation.x = Math.PI/2; halfShafts.add(sh);
  });
  addPart('shafts', halfShafts, [0,0,1.2]);

  if (T.parts.includes('transfer')){
    addPart('transfer', box(0.28,0.22,0.30, mats.alu, engX+0.85, y0+0.24, 0.10), [0.7,0.9,0]);
    const prop = cyl(0.04,0.04, wb*0.9, mats.steel, 0.1, y0+0.20, 0, 10);
    prop.rotation.z = Math.PI/2;
    addPart('propshaft', prop, [0,0.8,0]);
  }

  if (T.parts.includes('chassis')){
    const ch = new THREE.Group();
    [-1,1].forEach(s=> ch.add(box(L*0.95, 0.12, 0.10, mats.iron, 0, y0-0.02, s*W*0.34)));
    ch.add(box(0.10, 0.10, W*0.72, mats.iron, -halfL+0.5, y0-0.02, 0));
    ch.add(box(0.10, 0.10, W*0.72, mats.iron, halfL-0.6, y0-0.02, 0));
    addPart('chassis', ch, [0,-0.9,0]);
  }

  /* ----- cooling / electrics ----- */
  const rad = new THREE.Group();
  rad.add(box(0.06, 0.44, W*0.62, mats.iron, -halfL+0.16, y0+0.34, 0));
  for (let i=0;i<9;i++) rad.add(box(0.02, 0.40, 0.012, mats.steel, -halfL+0.13, y0+0.34, -W*0.28 + i*(W*0.56/8)));
  addPart('radiator', rad, [-1.5, 0.6, 0]);

  addPart('battery', box(0.26,0.20,0.18, mats.plastic, -halfL+0.30, y0+0.52, W*0.30), [-0.8, 1.0, 0.6]);
  addPart('ecu', box(0.20,0.05,0.15, mats.alu, -halfL+0.66, y0+0.62, -W*0.28), [-0.5, 1.3, -0.4]);

  const ex = new THREE.Group();
  const exPts = [V3(engX, y0+0.14, 0.2), V3(engX+0.5, y0+0.10, 0.05), V3(0.4, y0+0.10, 0), V3(halfL-0.5, y0+0.12, 0.05)];
  ex.add(tube(exPts, 0.035, mats.steel, 60));
  ex.add(cyl(0.10,0.10,0.26, mats.alu, 0.45, y0+0.10, 0, 16).rotateZ(Math.PI/2));
  ex.add(box(0.34,0.16,0.24, mats.iron, halfL-0.35, y0+0.10, 0.05));
  addPart('exhaust', ex, [0.4, -0.7, 0]);

  addPart('tank', box(0.62,0.16,0.86, mats.plastic, 0.55, y0+0.10, 0), [0, -1.2, 0]);

  const st = new THREE.Group();
  st.add(cyl(0.05,0.05,W*0.62, mats.iron, -halfL+0.46, y0+0.30, 0, 12).rotateX(Math.PI/2));
  [-1,1].forEach(s=>{
    const tie = cyl(0.022,0.022,0.22, mats.steel, -halfL+0.46, y0+0.28, s*W*0.28, 8);
    tie.rotation.x = Math.PI/2; st.add(tie);
  });
  addPart('steering', st, [-1.1, 0.4, 0]);

  const lights = new THREE.Group();
  if (sil && !isPickup){
    /* on a traced body the lamps sit where the measured outline puts them: just under the bonnet
       edge at the nose and under the boot lid at the tail, and inboard of the skin */
    const hy = silY(0.035) - 0.10, ty = silY(0.965) - 0.11;
    [-1,1].forEach(s=>{
      const hz = halfWAt(-halfL+0.10, hy) * 0.74;
      lights.add(box(0.06, 0.11, hz*0.72, mats.lens, -halfL+0.075, hy, s*hz));
      const tz = halfWAt(halfL-0.10, ty) * 0.74;
      lights.add(box(0.05, 0.10, tz*0.70, mats.red, halfL-0.065, ty, s*tz));
    });
    // grille and the lower intake are what make the front end read as a car at a glance
    lights.add(box(0.05, 0.13, W*0.44, mats.paintDark, -halfL+0.045, silY(0.03)-0.30, 0));
    lights.add(box(0.04, 0.10, W*0.34, mats.paintDark, -halfL+0.035, y0+0.10, 0));
    lights.add(box(0.04, 0.09, W*0.30, mats.paintDark,  halfL-0.035, y0+0.12, 0));
  } else {
    [-1,1].forEach(s=>{
      lights.add(box(0.05, 0.12, 0.30, mats.lens, -halfL+0.04, belt-0.14, s*W*0.32));
      lights.add(box(0.04, 0.10, 0.24, mats.red, halfL-0.03, belt-0.12, s*W*0.32));
    });
  }
  addPart('lights', lights, [-1.2, 0.4, 0]);

  /* ----- type extras ----- */
  if (T.parts.includes('turbo')){
    const tu = new THREE.Group();
    tu.add(cyl(0.10,0.10,0.10, mats.alu, engX+0.1, y0+0.30, -0.34, 20).rotateX(Math.PI/2));
    tu.add(mesh(new THREE.TorusGeometry(0.10,0.05,10,20), mats.iron, engX+0.1, y0+0.30, -0.42).rotateX(0));
    addPart('turbo', tu, [0, 1.2, -1.1]);
  }
  if (T.parts.includes('intercooler')) addPart('intercooler', box(0.08, 0.26, W*0.5, mats.alu, -halfL+0.10, y0+0.16, 0), [-1.4, 0.2, 0]);
  if (T.parts.includes('dpf')) addPart('dpf', cyl(0.10,0.10,0.30, mats.iron, 0.15, y0+0.08, 0, 16).rotateZ(Math.PI/2), [0, -0.8, 0.8]);
  if (T.parts.includes('motor')) addPart('motor', cyl(0.16,0.16,0.22, mats.copper, engX+0.58, y0+0.34, 0, 20).rotateZ(Math.PI/2), [0.6, 1.2, 0]);
  if (T.parts.includes('inverter')) addPart('inverter', box(0.22,0.10,0.26, mats.blue, engX+0.34, y0+0.66, -0.16), [-0.4, 1.5, -0.4]);
  if (T.parts.includes('hybat')) addPart('hybat', box(0.95,0.10,0.80, mats.blue, 0.35, y0+0.02, 0), [0, -1.6, 0]);

  return {car, parts, T};
}
