# -*- coding: utf-8 -*-
"""Real YouTube videos, one per lesson, with jump links tied to the video's own chapter markers.

Rules kept here:
- every id was checked against https://www.youtube.com/oembed (title + channel recorded below)
- timestamps are the creator's own chapter markers read from the watch page, not estimated
- embeds only (youtube-nocookie); nothing is downloaded or re-hosted
"""

VIDEOS = {
 "scanners-guide": {
  "id": "UR9RLgfV-qM",
  "title": "Cheap vs Expensive OBD2 Scanners – One Stood Out!",
  "channel": "Project Farm",
  "why": "اختبار حقيقي لسكانرات من الرخيص للغالي على نفس العربية: كل جهاز بيعمل إيه وفين بيقف — الفرق العملي بين قارئ أكواد وجهاز فحص كامل.",
   "watch": "خد بالك من الفرق بين قارئ بيقرا المحرك بس وجهاز بيشوف كل الوحدات — ده اللي بيفرق في السعر وفي شغل الورشة.",
 },
 "smart-charging": {
  "id": "I_KmO-KaR4A",
  "title": "Ford BMS Battery Monitoring System: How it Works and How to Properly Charge Your Battery!",
  "channel": "FordTechMakuloco",
  "why": "نظام مراقبة البطارية في فورد: الحساس على القطب السالب، والفولت المتغير اللي الكمبيوتر بيحدده، وإزاي النظام بيحسب حالة الشحن — مثال حقيقي على الشحن الذكي في عربية حديثة.",
   "watch": "خد بالك من الحساس اللي راكب على القطب السالب، ومن الفولت وهو بيتغير بين الحمل والفرملة — ده نفس اللي هتقيسه بنفسك.",
 },
 "brakes": {
  "id": "awd4bLKcUIs",
  "title": "How a typical brake system works in a car",
  "channel": "Clint Hightower",
  "len": 447,
  "why": "شرح منظومة الفرامل الهيدروليكية بالترتيب: المكونات، الفحمات والأحذية، الخطوط والزيت والماستر سيلندر.",
  "chapters": [
   (37,   "المكونات من الدواسة للعجلة", "شوف سلسلة القوة كاملة وهي بتتحرك: الدواسة، السيرفو، الماستر سيلندر، والخطوط."),
   (112,  "فحمات الديسك مقابل أحذية الطنبورة", "الفرق العملي بين النظامين — يفسر ليه أرقام السماكة بتختلف من نظام للتاني."),
   (267,  "الخطوط والزيت والماستر سيلندر", "من هنا تفهم الدواسة اللينة: زيت، هوا، وتسريب داخلي في الماستر."),
  ],
 },
 "engine-cycle": {
  "id": "pQGhi36hYMQ",
  "title": "How Car Engines Work | A 3D Mechanical Exploration",
  "channel": "The Engineers Post",
  "why": "محرك مقطوع بالـ3D بيوضح الأشواط الأربعة والعلاقة بين الكرنك والكامة.",
  "watch": "اتفرّج على شوط القدرة وعلاقته بزاوية الكرنك، وبعده شوط العادم: ده اللي يفسر ليه الصمامات بتفتح في توقيت مش عشوائي.",
 },
 "engine-parts": {
  "id": "8TvqTj2D-aE",
  "title": "Engine Basics: Piston, Connecting Rod, and Crankshaft",
  "channel": "Peter Jones",
  "why": "البستم وذراع التوصيل والكرنك وهي بتتحرك مع بعض، بالتفكيك.",
  "watch": "ركّز على إزاي الحركة الترددية للبستم بتتحول لحركة دورانية في الكرنك، وعلى مكان رمان البيل.",
 },
 "transmission": {
  "id": "uXgSttKLsHs",
  "title": "Torque Converter Operation and Components - AUSV 2520",
  "channel": "WeberAuto",
  "why": "محاضرة جامعية على فتيس مقطوع: كونفرتر، مضخة، وتوربين — ده أدق شرح للفتيس الأوتوماتيك.",
  "watch": "خد بالك من الفرق بين المضخة والتوربين وإزاي الزيت هو اللي بينقل الحركة، ومنه تفهم ليه الفتيس بيسخن.",
 },
 "cooling": {
  "id": "k0ovUHEOtyE",
  "title": "Engine cooling system / how does it work? (3D animation)",
  "channel": "CARinfo3d (En)",
  "why": "دورة التبريد بالكامل بالـ3D: الطرمبة، الثرموستات، الردياتير، والمروحة.",
  "watch": "اتفرّج على لحظة فتح الثرموستات: قبلها المية بتلف في المحرك بس، وبعدها بتعدي على الردياتير — ودي فكرة الدرس كلها.",
 },
 "no-start": {
  "id": "W6jGYP-vPXM",
  "title": "Car Won't Start - The 8 MOST Common Reasons - No Start Diagnostics, Fix and Repairs",
  "channel": "TorqueCars",
  "why": "ثمانية أسباب للعربية اللي مش بتدور، مرتبة بترتيب الفحص.",
  "watch": "ركّز على الفرق بين «بتلف ومش بتدور» و«مش بتلف خالص»: الاتنين مشكلة مختلفة تمامًا وفحص مختلف.",
 },
 "check-engine": {
  "id": "LBCpCWEFnTg",
  "title": "How to Scan a Car for Trouble Codes (Check Engine Light Fix)",
  "channel": "2CarPros",
  "why": "قراءة الكود على العربية خطوة خطوة، وبعدها الربط بالفحص.",
  "watch": "خد بالك من الجزء اللي بيتكلم عن عدم استبدال القطعة بمجرد ظهور الكود، وإن الكود بيقول الدايرة مش القطعة.",
 },
 "suspension-noise": {
  "id": "scFbb43fwqk",
  "title": "How To Find Suspension Noises 101",
  "channel": "EricTheCarGuy",
  "why": "طريقة عملية لتحديد مصدر صوت العفشة على العربية.",
  "watch": "ركّز على اختبار هزّ العربية وسماع الصوت من تحت: الفرق بين الطقطقة والخبط بيوجهك لوصلة أو مساعد.",
 },
 "oil-leaks": {
  "id": "9nAmIaq6tDo",
  "title": "Finding an Oil Leak Using a Fluorescent Dye and Black Light",
  "channel": "Dave's AutoDIY",
  "why": "صبغة UV وكشاف أزرق: أوضح طريقة لتحديد مصدر تسريب الزيت.",
  "watch": "خد بالك من إن الفحص بيبدأ من أعلى نقطة مبلولة، وإن الصبغة بتتحط مع الزيت وتستنى مشوار.",
 },
 "ac-not-cooling": {
  "id": "80jSH8VQZms",
  "title": "How to use AC Gauges in Your Car (AC Problems)",
  "channel": "Scotty Kilmer",
  "why": "قراءة ضغوط التكييف على المانيفولد، وربطها بالعطل.",
  "watch": "ركّز على أرقام الضغط الواطي والعالي وقت التشغيل، وقارنها بأرقام الدرس (2-3 بار و12-16 بار).",
 },
 "live-data": {
  "id": "4VYOX-mUiq8",
  "title": "How to use the innova 5210 OBD2 scanner (read/clear codes, live data, drive cycle)",
  "channel": "MBRI Garage",
  "why": "سكانر عام شغال: كودات، بيانات حية، ودورة قيادة.",
  "watch": "خد بالك من شاشة البيانات الحية: اختيار البارامترات وسحب الأرقام، وده بالظبط طريقة الشغل اللي في الدرس.",
 },
 "battery-charging": {
  "id": "jdSKlg80DjU",
  "title": "How Alternators Work - Automotive Electricity Generator",
  "channel": "The Engineering Mindset",
  "why": "شرح الدينامو من جوه: المغناطيس الدوّار، الملفات الثابتة، والمنظّم اللي بيثبّت الفولت.",
  "watch": "ركّز على الجزء اللي بيشرح إزاي حركة السير بتتحول لتيار، وبعده المنظّم: ده اللي يفسر ليه الفولت بيثبت على 14.2 مهما كانت اللفة.",
 },
 "ignition": {
  "id": "Ey5WOsHJx6U",
  "title": "How An Ignition Coil Works",
  "channel": "Chuck Harder",
  "why": "بوبينة الإشعال وهي بتفك وتشتغل، وليه الملف بيولّد آلاف الفولت من 12 فولت.",
  "watch": "اتفرّج على لحظة قطع التيار في الملف الابتدائي، ولاحظ إن الشرارة بتيجي وقت القطع مش وقت التوصيل.",
 },
 "sensors": {
  "id": "C9Y7lYdb678",
  "title": "All Engine Sensors and Actuators Explained | MAP, TPS, APS, CMP, CKP, O2S",
  "channel": "Automotive Diagnosis: Cars Repair and Training Guides",
  "why": "كل حساسات المحرك في فيديو واحد بمخططات وإشارات، مناسب للمراجعة السريعة قبل الفحص.",
  "watch": "خد الحساسات اللي في الدرس بس: MAF/MAP، حساس الأكسجين، وحساس الكرنك. الباقي سيبه لما تحتاجه.",
 },
 "ecu": {
  "id": "NvLJOWrP-Ws",
  "title": "ECU all you ever wanted to know about it - Part I - The Basics",
  "channel": "D3Sshooter",
  "why": "شرح الـECU من ناحية الإلكترونيات: المدخلات، المعالجة، والمخرجات.",
  "watch": "ركّز على حلقة التحكم: الحساس بيقرا، الـECU بيقارن بالخريطة، والمشغّل بيتحرك — وده اللي بيتكرر كل لفة.",
 },
 "can-obd": {
  "id": "oYps7vT708E",
  "title": "CAN Bus Explained - A Simple Intro [v2.0 | 2021]",
  "channel": "CSS Electronics",
  "why": "شرح شبكة CAN من ناحية هندسية: الإطار، المعرّف، والأولوية.",
  "watch": "ركّز على شكل الرسالة (ID + بيانات) وإزاي وحدة واحدة بتبعت لناس كتير على سلكين بس.",
 },
 "turbo": {
  "id": "lrCwmpjR77U",
  "title": "Turbos: How They Work | Science Garage",
  "channel": "Donut",
  "why": "شرح بصري للتيربو: العادم بيلف التوربين، والكمبروسر بيضغط الهوا، والإنتركولر بيبرّده.",
  "watch": "خد بالك من علاقة البوست بالحرارة: الهوا المضغوط بيسخن، والإنتركولر مش رفاهية — من غيره الكثافة بتقل.",
 },
 "remap": {
  "id": "tKkCdmNdAZM",
  "title": "HOW TO TUNE A CAR! - Basics to FULL Dyno Session!",
  "channel": "Jimmy Oakes",
  "why": "جلسة داينو حقيقية: تعديل الخريطة وقراءة النتيجة على الأسطوانة.",
  "watch": "ركّز على إن كل تعديل بيتقاس على الداينو، وإن الزيادة في الباور بتيجي معها حرارة وضغط أعلى على المحرك.",
 },
 "body-electrics": {
  "id": "BcGT1bNrsAM",
  "title": "How to Fix Electrical Problems in Your Car (Ground Fault)",
  "channel": "Scotty Kilmer",
  "why": "أرضي ضعيف بيعمل أعطال غريبة — الفيديو بيوريك الاختبار على العربية.",
  "watch": "خد فكرة اختبار هبوط الجهد: بتقيس الفرق بين البطارية والجسم، ولو الفرق كبير فالأرضي هو المشكلة.",
 },
 "suspension-steering": {
  "id": "VDA9nu21aKc",
  "title": "Car Suspension Explained",
  "channel": "Oliver Pickard",
  "len": 2738,
  "why": "شرح كامل للعفشة: أنواع السوست، دور المساعدين، والفرق بين الذراعين والماكفرسون.",
  "chapters": [
   (722,  "أنواع السوست", "معدل السوستة بالكيلوجرام/سنتيمتر: ليه سوستة أنشف مش معناها عربية أحسن."),
   (1357, "دور المساعد", "المساعد مش بيشيل وزن — شوف إزاي بيقاوم الحركة ويمنع النطيط بعد المطب."),
   (1461, "عفشة الذراعين (Double wishbone)", "هندسة الذراعين وإزاي بتحافظ على الكامبر مع حركة العجلة."),
   (1985, "الماكفرسون", "النظام اللي في معظم العربيات الاقتصادية: مميزاته وحدوده."),
  ],
 },
}


def mmss(s):
    s = int(round(s))
    return "%d:%02d" % (s // 60, s % 60)

# Videos we build ourselves from real licensed photographs (no 3D, no drawings).
# Each entry: file under media/, poster frame, and the credit line shown under the player.
OURS = {
 "coding-adaptation": {
  "file": "media/coding-adaptation.mp4",
  "poster": "media/coding-adaptation.jpg",
  "title": "الكودنج والتكيف على جهاز حقيقي — من المنيو للقراءة بعد العملية",
  "credit": "صور حقيقية لجهاز فحص حقيقي ومنفذ OBD من Wikimedia Commons بترخيص حر — التفاصيل في ذيل الصفحة.",
 },
 "dealer-tools": {
  "file": "media/dealer-tools.mp4",
  "poster": "media/dealer-tools.jpg",
  "title": "سكانر الوكيل: إيه اللي بيعمله زيادة — صور حقيقية",
  "credit": "صور حقيقية من Wikimedia Commons بترخيص حر — التفاصيل في ذيل الصفحة.",
 },
 "dtc-reading": {
  "file": "media/dtc-reading.mp4",
  "poster": "media/dtc-reading.jpg",
  "title": "قراءة الأكواد على جهاز حقيقي — من المنفذ للشاشة",
  "credit": "صور حقيقية لجهاز فحص حقيقي ومنفذ OBD من Wikimedia Commons بترخيص حر — التفاصيل في ذيل الصفحة.",
 },
 "transmission-faults": {
  "file": "media/transmission-faults.mp4",
  "poster": "media/transmission-faults.jpg",
  "title": "أعطال الفتيس: السائل، الضغط، والأكواد — صور حقيقية",
  "credit": "صور حقيقية لمكونات حقيقية من Wikimedia Commons بترخيص حر — التفاصيل في ذيل الصفحة.",
 },
 "overheating": {
  "file": "media/overheating.mp4",
  "poster": "media/overheating.jpg",
  "title": "السخونة: من المؤشر لغاية الردياتير — صور حقيقية",
  "credit": "صور حقيقية لمكونات حقيقية من Wikimedia Commons وFlickr بترخيص حر — التفاصيل في ذيل الصفحة.",
 },
 "fuel-injection": {
  "file": "media/fuel-injection.mp4?v=3",
  "poster": "media/fuel-injection.jpg",
  "title": "دورة البنزين من التانك للرشاش — صور حقيقية",
  "credit": "صور حقيقية لمكونات حقيقية من Wikimedia Commons بترخيص حر — التفاصيل في ذيل الصفحة.",
 },
}
