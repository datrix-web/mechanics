# -*- coding: utf-8 -*-
"""Real YouTube videos, one per lesson, with jump links tied to the video's own chapter markers.

Rules kept here:
- every id was checked against https://www.youtube.com/oembed (title + channel recorded below)
- timestamps are the creator's own chapter markers read from the watch page, not estimated
- embeds only (youtube-nocookie); nothing is downloaded or re-hosted
"""

VIDEOS = {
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
