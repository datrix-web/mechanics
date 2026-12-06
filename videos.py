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
