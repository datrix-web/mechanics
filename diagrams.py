# -*- coding: utf-8 -*-
"""Hand-built SVG schematics (dark theme)."""

def defs(mid="a"):
    return (f'<defs><marker id="ar{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0 0 L10 5 L0 10 z" fill="#19c6ff"/></marker>'
            f'<marker id="aw{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0 0 L10 5 L0 10 z" fill="#ffb648"/></marker></defs>')

def txt(x, y, t, cls="svg-lbl", anchor="middle", size=None):
    s = f' font-size="{size}"' if size else ""
    return f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}"{s}>{t}</text>'

# ---------- 1. four stroke ----------
def four_stroke():
    W, H = 860, 400
    phases = [("السحب", "البستم نازل · صمام السحب مفتوح", 1),
              ("الضغط", "البستم طالع · الصمامين مقفولين", 2),
              ("الاشتعال", "شمعة بتولّع · البستم نازل بقوة", 3),
              ("العادم", "البستم طالع · صمام العادم مفتوح", 4)]
    out = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="أشواط المحرك الأربعة">', defs("4s")]
    for i, (name, sub, n) in enumerate(phases):
        x = 20 + i * 210
        cy_top, cy_bot = 70, 300
        # cylinder
        out.append(f'<rect x="{x}" y="{cy_top}" width="170" height="{cy_bot-cy_top}" rx="10" class="box"/>')
        # head
        out.append(f'<rect x="{x-6}" y="{cy_top-26}" width="182" height="26" rx="8" class="box-a"/>')
        # valves
        if n in (1, 4):
            vx = x + 40 if n == 1 else x + 130
            out.append(f'<path d="M{vx} {cy_top-2} v22" class="ln-a"/>')
            out.append(f'<path d="M{vx-14} {cy_top+20} h28" stroke="#19c6ff" stroke-width="4" stroke-linecap="round"/>')
        else:
            for vx in (x + 40, x + 130):
                out.append(f'<path d="M{vx} {cy_top-2} v16" class="ln"/>')
                out.append(f'<path d="M{vx-12} {cy_top+14} h24" stroke="#5b7a9e" stroke-width="4"/>')
        # spark
        if n == 3:
            out.append(f'<circle cx="{x+85}" cy="{cy_top+34}" r="9" fill="rgba(255,182,72,.25)" stroke="#ffb648"/>')
            for a in range(0, 360, 45):
                import math
                dx, dy = math.cos(math.radians(a))*20, math.sin(math.radians(a))*20
                out.append(f'<line x1="{x+85+dx*0.4:.0f}" y1="{cy_top+34+dy*0.4:.0f}" x2="{x+85+dx:.0f}" y2="{cy_top+34+dy:.0f}" stroke="#ffb648" stroke-width="2"/>')
        # piston positions
        py = {1: 240, 2: 110, 3: 200, 4: 130}[n]
        out.append(f'<rect x="{x+12}" y="{py}" width="146" height="46" rx="6" fill="#12202f" stroke="#2f6bff"/>')
        out.append(f'<path d="M{x+85} {py+46} v40" class="ln"/>')
        # gas fill
        if n in (2, 3):
            out.append(f'<rect x="{x+12}" y="{cy_top+40}" width="146" height="{py-cy_top-40}" rx="6" fill="rgba(255,182,72,.13)"/>')
        if n == 1:
            out.append(f'<rect x="{x+12}" y="{cy_top+40}" width="146" height="{py-cy_top-40}" rx="6" fill="rgba(25,198,255,.08)"/>')
        out.append(txt(x + 85, 42, name, "svg-lbl", "middle", 16))
        out.append(txt(x + 85, 366, sub, "svg-sm"))
        out.append(txt(x + 85, 388, f"شوط {n} · 180°", "svg-sm"))
    out.append('</svg>')
    return "".join(out)

# ---------- 2. engine cutaway ----------
def engine_cut():
    out = ['<svg viewBox="0 0 860 470" role="img" aria-label="مقطع في المحرك">', defs("ec")]
    # block
    out.append('<rect x="120" y="120" width="360" height="250" rx="14" class="box"/>')
    out.append('<rect x="120" y="86" width="360" height="38" rx="10" class="box-a"/>')
    out.append(txt(300, 112, "وش السلندر · Head", "svg-lbl", "middle", 13))
    # cylinders
    for i in range(2):
        x = 150 + i * 170
        out.append(f'<rect x="{x}" y="150" width="120" height="150" rx="8" fill="#070d16" stroke="rgba(120,180,255,.35)"/>')
        out.append(f'<rect x="{x+6}" y="205" width="108" height="42" rx="4" fill="#14283d" stroke="#2f6bff"/>')
        out.append(f'<path d="M{x+60} 247 v46" class="ln"/>')
        out.append(f'<circle cx="{x+60}" cy="330" r="26" fill="none" stroke="#19c6ff" stroke-width="3"/>')
        out.append(txt(x + 60, 158, "أسطوانة", "svg-sm"))
    # crank line
    out.append('<path d="M150 330 H470" class="ln-d"/>')
    out.append(txt(430, 352, "الكرنك · Crankshaft", "svg-sm", "middle"))
    # cam
    out.append('<circle cx="300" cy="60" r="20" fill="none" stroke="#19c6ff" stroke-width="3"/>')
    out.append('<circle cx="300" cy="60" r="6" fill="#19c6ff"/>')
    out.append(txt(300, 34, "الكاميرا · Camshaft (نصف سرعة الكرنك)", "svg-sm"))
    # valves
    for x in (200, 400):
        out.append(f'<path d="M{x} 100 v34" stroke="#19c6ff" stroke-width="3"/>')
        out.append(f'<path d="M{x-13} 134 h26" stroke="#19c6ff" stroke-width="5" stroke-linecap="round"/>')
    # belt
    out.append('<path d="M240 60 H360" class="ln-d"/>')
    # labels right
    out.append('<path d="M480 330 l60 -20" class="ln"/>')
    out.append(txt(548, 318, "الكرنك", "svg-lbl", "start", 13))
    out.append('<path d="M300 380 l40 30" class="ln"/>')
    out.append(txt(345, 425, "حوض الزيت والمضخة", "svg-lbl", "start", 13))
    # legend
    out.append('<rect x="560" y="60" width="270" height="180" rx="12" class="box"/>')
    items = ["وش السلندر · Head", "البلوك · Block", "البستم والشنابر · Piston & Rings", "البيل · Connecting Rod", "الكرنك · Crankshaft", "الكاميرا والصمامات"]
    for i, t in enumerate(items):
        out.append(f'<circle cx="588" cy="{90+i*24}" r="4" fill="#19c6ff"/>')
        out.append(txt(600, f'{94+i*24}', t, "svg-sm", "start"))
    out.append('</svg>')
    return "".join(out)

# ---------- 3. powertrain ----------
def powertrain():
    out = ['<svg viewBox="0 0 880 300" role="img" aria-label="مسار الحركة من المحرك للعجل">', defs("pt")]
    boxes = [("المحرك", "Engine", 20), ("الفاتر / الدبرياج", "Clutch", 180), ("صندوق التروس", "Gearbox", 340),
             ("التاج والبنيون", "Final drive", 500), ("الفرق", "Differential", 640)]
    for name, en, x in boxes:
        out.append(f'<rect x="{x}" y="90" width="140" height="76" rx="12" class="box-a"/>')
        out.append(txt(x + 70, 122, name, "svg-lbl", "middle", 13.5))
        out.append(txt(x + 70, 146, en, "svg-sm", "middle"))
    for x in (160, 320, 480, 620):
        out.append(f'<path d="M{x+20} 128 H{x+56}" class="ln-a" marker-end="url(#arpt)"/>')
    # wheels
    out.append('<path d="M710 128 H760" class="ln-a" marker-end="url(#arpt)"/>')
    out.append('<circle cx="790" cy="128" r="34" fill="none" stroke="#19c6ff" stroke-width="3"/>')
    out.append('<circle cx="790" cy="128" r="10" fill="#19c6ff"/>')
    out.append(txt(790, 186, "العجل", "svg-sm"))
    # ratios
    out.append(txt(410, 232, "كل ما النسبة تقل، العزم يزيد والسرعة تقل — والعكس", "svg-lbl", "middle", 13))
    out.append(txt(410, 258, "Wheel RPM = Engine RPM ÷ (نسبة الغيار × نسبة التاج والبنيون)", "svg-sm", "middle"))
    out.append('</svg>')
    return "".join(out)

# ---------- 4. cooling ----------
def cooling():
    out = ['<svg viewBox="0 0 880 380" role="img" aria-label="دورة التبريد">', defs("cl")]
    out.append('<rect x="40" y="130" width="170" height="120" rx="12" class="box-a"/>')
    out.append(txt(125, 176, "المحرك", "svg-lbl", "middle", 14))
    out.append(txt(125, 200, "Engine block", "svg-sm"))
    out.append('<rect x="330" y="120" width="150" height="90" rx="12" class="box"/>')
    out.append(txt(405, 158, "الثرموستات", "svg-lbl", "middle", 13))
    out.append(txt(405, 180, "Thermostat", "svg-sm"))
    out.append('<rect x="590" y="70" width="180" height="200" rx="12" class="box"/>')
    out.append(txt(680, 110, "الرادياتير", "svg-lbl", "middle", 14))
    for i in range(7):
        out.append(f'<path d="M620 {130+i*20} H740" class="ln-d"/>')
    out.append(txt(680, 292, "التبريد بالهوا", "svg-sm"))
    # flow
    out.append('<path d="M210 160 H330" class="ln-a" marker-end="url(#arcl)"/>')
    out.append('<path d="M480 150 H590" class="ln-a" marker-end="url(#arcl)"/>')
    out.append('<path d="M660 270 V320 H125 V250" class="ln-a" marker-end="url(#arcl)"/>')
    out.append(txt(392, 340, "مضخة المياه بترجع السايل بارد للمحرك", "svg-sm"))
    # pump
    out.append('<circle cx="125" cy="320" r="24" fill="none" stroke="#19c6ff" stroke-width="3"/>')
    out.append(txt(125, 362, "المضخة", "svg-sm"))
    # cap
    out.append('<rect x="800" y="60" width="60" height="34" rx="8" class="box-w"/>')
    out.append(txt(830, 82, "غطا", "svg-sm"))
    out.append(txt(830, 46, "1.0 bar", "svg-sm"))
    out.append('</svg>')
    return "".join(out)

DIAGRAMS = {
    "four_stroke": four_stroke(),
    "engine_cut": engine_cut(),
    "powertrain": powertrain(),
    "cooling": cooling(),
}


# ---------- 5. battery cutaway ----------
def battery_cut():
    W, H = 900, 440
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="مقطع تعليمي في بطارية رصاص 12 فولت" style="direction:ltr">', defs("bt")]
    # case and electrolyte
    o.append('<rect x="40" y="110" width="560" height="250" rx="12" class="box"/>')
    o.append('<rect x="48" y="152" width="544" height="200" rx="8" fill="rgba(25,198,255,.07)" stroke="none"/>')
    o.append('<path d="M48 152 H592" class="ln-a" stroke-dasharray="6 5"/>')
    o.append(txt(58, 146, "منسوب الإلكتروليت", cls="svg-sm", anchor="start"))
    # six cells with plates
    cw = 544 / 6.0
    for i in range(6):
        x0 = 48 + i * cw
        if i:
            o.append(f'<path d="M{x0:.1f} 114 V358" class="ln-d"/>')
        for j, amber in enumerate([False, True, False, True]):
            pw = (cw - 18) / 4.0
            px = x0 + 9 + j * pw
            cls = "box-w" if amber else "box-a"
            o.append(f'<rect x="{px:.1f}" y="196" width="{pw - 5:.1f}" height="142" rx="3" class="{cls}"/>')
        o.append(f'<rect x="{x0 + cw/2 - 13:.1f}" y="98" width="26" height="14" rx="4" class="box"/>')
    # terminals
    o.append('<rect x="78" y="86" width="34" height="26" rx="5" fill="rgba(255,182,72,.25)" stroke="#ffb648" stroke-width="1.5"/>')
    o.append(txt(95, 78, "+", cls="svg-lbl", size="15"))
    o.append('<rect x="520" y="86" width="34" height="26" rx="5" fill="rgba(120,180,255,.18)" stroke="rgba(120,180,255,.7)" stroke-width="1.5"/>')
    o.append(txt(537, 78, "−", cls="svg-lbl", size="15"))
    o.append('<path d="M95 96 C 190 52, 440 52, 537 96" class="ln-w"/>')
    o.append(txt(316, 44, "6 خلايا على التوالي · 6 × 2.1 = 12.6 فولت", cls="svg-lbl"))
    # labels in their own column, leaders to the parts
    L = [(175, "لوح موجب: أكسيد رصاص (PbO₂)", 470, 250),
         (215, "لوح سالب: رصاص إسفنجي (Pb)", 470, 300),
         (255, "إلكتروليت: ماء مقطّر + حمض كبريتيك", 440, 200),
         (295, "فواصل بين الخلايا", 330, 130),
         (335, "غطاء تهوية لكل خلية", 330, 100)]
    for ly, label, tx_, ty in L:
        o.append(f'<path d="M622 {ly-4} L{tx_} {ty}" class="ln-d"/>')
        o.append(txt(632, ly, label, cls="svg-sm", anchor="start"))
    # the three readings a learner actually sees
    chips = [("ساكنة 12 ساعة", "12.6 فولت", "box-g"),
             ("وقت التدوير", "10 – 11 فولت", "box-w"),
             ("المحرك شغّال", "13.8 – 14.4 فولت", "box-a")]
    for i, (name, val, cls) in enumerate(chips):
        x = 40 + i * 190
        o.append(f'<rect x="{x}" y="382" width="176" height="44" rx="10" class="{cls}"/>')
        o.append(txt(x + 88, 400, name, cls="svg-sm"))
        o.append(txt(x + 88, 418, val, cls="svg-lbl"))
    o.append('</svg>')
    return "".join(o)

# ---------- 6. starting circuit ----------
def start_circuit():
    W, H = 900, 470
    o = [f'<svg viewBox="0 55 {W} 400" role="img" aria-label="دائرة تدوير تعليمية: بطارية، فيوز، كونتاكت، سولينويد، مارش، أرضي" style="direction:ltr">', defs("st")]
    # battery
    o.append('<rect x="40" y="250" width="150" height="96" rx="10" class="box"/>')
    o.append(txt(115, 288, "بطارية 12 فولت", cls="svg-lbl"))
    o.append(txt(115, 310, "القطب الموجب فوق", cls="svg-sm"))
    o.append('<circle cx="58" cy="250" r="5" fill="#ffb648"/>')
    o.append('<circle cx="172" cy="250" r="5" fill="rgba(120,180,255,.8)"/>')
    # main fuse
    o.append('<rect x="250" y="150" width="110" height="52" rx="8" class="box-w"/>')
    o.append(txt(305, 182, "فيوز رئيسي", cls="svg-lbl"))
    # ignition switch
    o.append('<rect x="250" y="270" width="110" height="56" rx="8" class="box-a"/>')
    o.append(txt(305, 296, "مفتاح الكونتاكت", cls="svg-lbl"))
    o.append(txt(305, 314, "وضع START", cls="svg-sm"))
    # solenoid / relay
    o.append('<rect x="430" y="150" width="150" height="80" rx="10" class="box"/>')
    o.append(txt(505, 182, "سولينويد", cls="svg-lbl"))
    o.append(txt(505, 202, "طرف 30 · طرف 50", cls="svg-sm"))
    # starter motor
    o.append('<circle cx="700" cy="190" r="46" class="box"/>')
    o.append('<circle cx="700" cy="190" r="16" class="box-a"/>')
    o.append(txt(700, 196, "مارش", cls="svg-lbl"))
    o.append(txt(700, 258, "موتور التدوير", cls="svg-sm"))
    # earth
    o.append('<path d="M700 236 V300" class="ln"/>')
    o.append('<path d="M666 300 H734" stroke="#8ea4c1" stroke-width="3"/>')
    o.append('<path d="M676 310 H724" stroke="#8ea4c1" stroke-width="3"/>')
    o.append('<path d="M686 320 H714" stroke="#8ea4c1" stroke-width="3"/>')
    o.append(txt(700, 342, "أرضي المحرك (الشاسيه)", cls="svg-sm"))
    # heavy cables (amber, thick)
    o.append('<path d="M172 250 V210 H250" class="ln-w" stroke-width="5"/>')
    o.append('<path d="M360 176 H430" class="ln-w" stroke-width="5"/>')
    o.append('<path d="M580 176 H654" class="ln-w" stroke-width="5"/>')
    # control wire (thin cyan)
    o.append('<path d="M305 270 V226" class="ln-a"/>')
    o.append('<path d="M360 298 H505 V230" class="ln-a"/>')
    # return path to battery negative
    o.append('<path d="M58 250 V420 H790 V342" class="ln-d"/>')
    o.append(txt(430, 442, "مسار الرجوع: من أرضي المحرك إلى قطب البطارية السالب", cls="svg-sm"))
    # test points
    T = [(215, 210, 215, 196, "12.6 فولت ساكنة", "middle"),
         (505, 230, 505, 348, "8–10 فولت وقت التدوير", "middle"),
         (700, 236, 752, 300, "أقل من 0.2 فولت", "start")]
    for cx, cy, lx, ly, label, an in T:
        o.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="rgba(53,217,155,.25)" stroke="#35d99b" stroke-width="2"/>')
        o.append(txt(lx, ly, label, cls="svg-sm", anchor=an))
    # legend
    o.append('<path d="M40 380 H90" class="ln-w" stroke-width="5"/>')
    o.append(txt(98, 384, "كابل سميك (تيار عالي)", cls="svg-sm", anchor="start"))
    o.append('<path d="M300 380 H350" class="ln-a"/>')
    o.append(txt(358, 384, "سلك تحكم رفيع", cls="svg-sm", anchor="start"))
    o.append('</svg>')
    return "".join(o)


DIAGRAMS["battery_cut"] = battery_cut()
# ---------- 7. charging circuit ----------
def charge_circuit():
    W, H = 900, 430
    o = [f'<svg viewBox="0 20 {W} 400" role="img" aria-label="دائرة شحن تعليمية: دينامو ومنظم ومصباح تحذير وبطارية" style="direction:ltr">', defs("ch")]
    # alternator body
    o.append('<circle cx="640" cy="170" r="74" class="box"/>')
    o.append('<circle cx="640" cy="170" r="46" class="box-a"/>')
    o.append(txt(640, 166, "دينامو", cls="svg-lbl"))
    o.append(txt(640, 186, "Alternator", cls="svg-sm"))
    o.append(txt(742, 206, "بيلف من سير المحرك", cls="svg-sm", anchor="start"))
    # regulator inside
    o.append('<rect x="560" y="232" width="160" height="46" rx="8" class="box-g"/>')
    o.append(txt(640, 252, "المنظّم", cls="svg-lbl"))
    o.append(txt(640, 268, "يثبّت 14.2 فولت", cls="svg-sm"))
    # battery
    o.append('<rect x="60" y="150" width="150" height="92" rx="10" class="box"/>')
    o.append(txt(135, 186, "بطارية", cls="svg-lbl"))
    o.append(txt(135, 208, "12 فولت", cls="svg-sm"))
    o.append('<circle cx="78" cy="150" r="5" fill="#ffb648"/>')
    o.append('<circle cx="192" cy="150" r="5" fill="rgba(120,180,255,.8)"/>')
    # ignition + warning lamp
    o.append('<rect x="300" y="60" width="120" height="48" rx="8" class="box-a"/>')
    o.append(txt(360, 90, "مفتاح الكونتاكت", cls="svg-lbl"))
    o.append('<circle cx="500" cy="84" r="16" fill="rgba(255,182,72,.18)" stroke="#ffb648" stroke-width="1.6"/>')
    o.append('<path d="M489 73 L511 95 M511 73 L489 95" stroke="#ffb648" stroke-width="1.4"/>')
    o.append(txt(500, 56, "مصباح التحذير", cls="svg-lbl"))
    # heavy charge cable
    o.append('<path d="M192 150 V120 H566 V170" class="ln-w" stroke-width="5"/>')
    o.append(txt(300, 170, "كابل الشحن (سميك)", cls="svg-sm", anchor="middle"))
    # control / excitation wire
    o.append('<path d="M420 84 H484" class="ln-a"/>')
    o.append('<path d="M516 84 H640 V124" class="ln-a"/>')
    o.append(txt(700, 70, "سلك تحفيز رفيع", cls="svg-sm", anchor="start"))
    # earth path
    o.append('<path d="M640 244 V330 H135 V242" class="ln-d"/>')
    o.append('<path d="M110 330 H160" stroke="#8ea4c1" stroke-width="3"/>')
    o.append('<path d="M120 340 H150" stroke="#8ea4c1" stroke-width="3"/>')
    o.append(txt(230, 356, "أرضي المحرك ثم قطب البطارية السالب", cls="svg-sm", anchor="start"))
    # test points
    o.append('<circle cx="135" cy="120" r="7" fill="rgba(53,217,155,.25)" stroke="#35d99b" stroke-width="2"/>')
    o.append(txt(135, 106, "13.8–14.4 فولت والمحرك شغّال", cls="svg-sm"))
    o.append('<circle cx="566" cy="170" r="7" fill="rgba(53,217,155,.25)" stroke="#35d99b" stroke-width="2"/>')
    o.append(txt(534, 200, "B+", cls="svg-sm", anchor="middle"))
    o.append('<circle cx="300" cy="330" r="7" fill="rgba(53,217,155,.25)" stroke="#35d99b" stroke-width="2"/>')
    o.append(txt(300, 386, "سقوط الفولت على الأرضي: أقل من 0.2 فولت", cls="svg-sm", anchor="start"))
    o.append('</svg>')
    return "".join(o)


DIAGRAMS["start_circuit"] = start_circuit()
# ---------- 8. fuse and relay ----------
def fuse_relay():
    W, H = 900, 470
    o = [f'<svg viewBox="0 30 {W} 420" role="img" aria-label="دائرة تعليمية: فيوز في خط القدرة وكتاوت بيشيل الحمل الكبير" style="direction:ltr">', defs("fr")]
    # battery
    o.append('<rect x="30" y="230" width="150" height="92" rx="10" class="box"/>')
    o.append(txt(105, 266, "بطارية", cls="svg-lbl"))
    o.append(txt(105, 288, "12 فولت", cls="svg-sm"))
    o.append('<circle cx="48" cy="230" r="5" fill="#ffb648"/>')
    o.append('<circle cx="162" cy="230" r="5" fill="rgba(120,180,255,.8)"/>')
    # main feed with the fuse
    o.append('<path d="M162 230 V140 H250" class="ln-w" stroke-width="5"/>')
    o.append('<rect x="250" y="118" width="110" height="44" rx="8" class="box-w"/>')
    o.append(txt(305, 146, "فيوز 15 أمبير", cls="svg-lbl"))
    o.append('<path d="M360 140 H430" class="ln-w" stroke-width="5"/>')
    # relay body
    o.append('<rect x="430" y="104" width="210" height="176" rx="12" class="box"/>')
    o.append(txt(535, 84, "كتاوت", cls="svg-lbl"))
    # coil
    o.append('<rect x="452" y="170" width="52" height="72" rx="6" class="box-g"/>')
    o.append(txt(478, 212, "ملف", cls="svg-sm"))
    o.append(txt(440, 164, "85", cls="svg-sm", anchor="end"))
    o.append(txt(440, 258, "86", cls="svg-sm", anchor="end"))
    # contact: feed in at 30, out at 87
    o.append('<path d="M430 140 H560" class="ln-w" stroke-width="4"/>')
    o.append('<circle cx="560" cy="140" r="4" fill="#ffb648"/>')
    o.append('<path d="M560 140 L602 176" stroke="#ffb648" stroke-width="3"/>')
    o.append('<circle cx="560" cy="212" r="4" fill="#ffb648"/>')
    o.append(txt(576, 132, "30", cls="svg-sm", anchor="start"))
    o.append(txt(576, 228, "87", cls="svg-sm", anchor="start"))
    o.append(txt(620, 160, "كونتاكت", cls="svg-sm", anchor="start"))
    # coil return to earth
    o.append('<path d="M478 242 V300" class="ln-d"/>')
    o.append('<path d="M456 300 H500" stroke="#8ea4c1" stroke-width="3"/>')
    o.append('<path d="M464 310 H492" stroke="#8ea4c1" stroke-width="3"/>')
    # control switch feeding the coil
    o.append('<rect x="250" y="196" width="110" height="48" rx="8" class="box-a"/>')
    o.append(txt(305, 226, "مفتاح صغير", cls="svg-lbl"))
    o.append('<path d="M305 196 V166" class="ln-a"/>')
    o.append('<path d="M305 166 H452" class="ln-a"/>')
    o.append('<path d="M360 220 H452" class="ln-a"/>')
    # load and earth on the contact side
    o.append('<path d="M560 212 V340 H700" class="ln-w" stroke-width="4"/>')
    o.append('<rect x="700" y="316" width="110" height="48" rx="8" class="box"/>')
    o.append(txt(755, 346, "الحمل", cls="svg-lbl"))
    o.append('<path d="M810 340 H850" class="ln"/>')
    o.append('<path d="M834 340 V362" class="ln"/>')
    o.append('<path d="M812 362 H856" stroke="#8ea4c1" stroke-width="3"/>')
    o.append('<path d="M820 372 H848" stroke="#8ea4c1" stroke-width="3"/>')
    # test points
    o.append('<circle cx="400" cy="140" r="7" fill="rgba(53,217,155,.25)" stroke="#35d99b" stroke-width="2"/>')
    o.append(txt(392, 96, "12 فولت دائمًا", cls="svg-sm"))
    o.append('<circle cx="560" cy="270" r="7" fill="rgba(53,217,155,.25)" stroke="#35d99b" stroke-width="2"/>')
    o.append(txt(620, 300, "0 فولت والمفتاح مقفول · 12 فولت وهو مفتوح", cls="svg-sm", anchor="start"))
    o.append(txt(30, 412, "الفيوز بيحمي السلك مش الجهاز: الفيوز الأكبر من المكتوب بيسمح بتيار يسيح السلك قبل ما يقطع.", cls="svg-sm", anchor="start"))
    o.append(txt(30, 434, "الكتاوت بيخلّي المفتاح يشيل تيار صغير (ملف) ويسلّم الحمل الكبير للكونتاكت.", cls="svg-sm", anchor="start"))
    o.append('</svg>')
    return "".join(o)


DIAGRAMS["charge_circuit"] = charge_circuit()
# ---------- 9. earth points ----------
def earth_points():
    W, H = 900, 450
    o = [f'<svg viewBox="0 30 {W} 400" role="img" aria-label="قياس الأرضي: سقوط الفولت بين نقطة أرضي الحمل وقطب البطارية السالب" style="direction:ltr">', defs("ep")]
    # battery
    o.append('<rect x="40" y="180" width="150" height="92" rx="10" class="box"/>')
    o.append(txt(115, 216, "بطارية", cls="svg-lbl"))
    o.append(txt(115, 238, "12 فولت", cls="svg-sm"))
    o.append('<circle cx="58" cy="180" r="5" fill="#ffb648"/>')
    o.append('<circle cx="172" cy="180" r="5" fill="rgba(120,180,255,.8)"/>')
    o.append(txt(196, 186, "−", cls="svg-lbl", size="15"))
    # chassis rail
    o.append('<rect x="40" y="330" width="800" height="16" rx="6" fill="rgba(120,180,255,.10)" stroke="rgba(120,180,255,.35)"/>')
    o.append(txt(60, 372, "جسم العربية (الشاسيه) — هو الأرضي", cls="svg-sm", anchor="start"))
    # battery negative strap down to the chassis
    o.append('<path d="M172 180 V246 H214 V330" class="ln-w" stroke-width="4"/>')
    o.append(txt(228, 262, "شريط أرضي البطارية", cls="svg-sm", anchor="start"))
    # the load and its earth bolt
    o.append('<rect x="560" y="120" width="140" height="64" rx="10" class="box"/>')
    o.append(txt(630, 150, "الحمل", cls="svg-lbl"))
    o.append(txt(630, 170, "لمبة · موتور · حساس", cls="svg-sm"))
    o.append('<path d="M560 152 H470 V120" class="ln-w" stroke-width="4"/>')
    o.append(txt(470, 108, "+12 فولت", cls="svg-sm", anchor="middle"))
    o.append('<path d="M700 152 H760 V330" class="ln"/>')
    o.append('<circle cx="760" cy="330" r="9" fill="rgba(255,120,80,.25)" stroke="#ff7b52" stroke-width="2"/>')
    o.append(txt(778, 300, "مسمار أرضي الحمل", cls="svg-sm", anchor="start"))
    # meter across: from the load earth bolt to the battery negative post
    o.append('<path d="M760 300 L760 250 H470 V214 H196" class="ln-a" stroke-dasharray="6 5"/>')
    o.append('<circle cx="470" cy="250" r="26" fill="#08101b" stroke="#19c6ff" stroke-width="2"/>')
    o.append(txt(470, 256, "V", cls="svg-lbl", size="16"))
    o.append(txt(470, 300, "الأفوميتر على فولت DC", cls="svg-sm"))
    # the two readings
    o.append('<rect x="470" y="360" width="180" height="42" rx="10" class="box-g"/>')
    o.append(txt(560, 378, "أرضي سليم", cls="svg-sm"))
    o.append(txt(560, 394, "أقل من 0.2 فولت", cls="svg-lbl"))
    o.append('<rect x="664" y="360" width="176" height="42" rx="10" class="box-w"/>')
    o.append(txt(752, 378, "أرضي وحش", cls="svg-sm"))
    o.append(txt(752, 394, "أكتر من 0.2 فولت", cls="svg-lbl"))
    o.append(txt(40, 424, "قيس والحمل شغّال: لو الفولت بين نقطة الأرضي وقطب البطارية السالب عدّى 0.2 فولت، الأرضي هو العطل — نضّفه أو غيّر المسمار.", cls="svg-sm", anchor="start"))
    o.append('</svg>')
    return "".join(o)


DIAGRAMS["fuse_relay"] = fuse_relay()
DIAGRAMS["earth_points"] = earth_points()


# ---------- 10. three-wire sensor ----------
def sensor_3wire():
    W, H = 900, 470
    o = [f'<svg viewBox="0 30 {W} 430" role="img" aria-label="حساس تلات أطراف: تغذية مرجعية وأرضي وإشارة، وقياس الإشارة بالأفوميتر" style="direction:ltr">', defs("s3")]
    # ECU
    o.append('<rect x="650" y="70" width="200" height="230" rx="12" class="box"/>')
    o.append(txt(750, 100, "الكمبيوتر", cls="svg-lbl"))
    o.append(txt(750, 122, "ECU", cls="svg-sm"))
    # sensor body
    o.append('<rect x="70" y="150" width="170" height="130" rx="12" class="box"/>')
    o.append(txt(155, 140, "الحساس", cls="svg-lbl"))
    # the three wires
    o.append('<path d="M650 120 H560 V170 H240" class="ln-a"/>')
    o.append('<path d="M650 215 H240" class="ln-a" stroke-width="3"/>')
    o.append('<path d="M650 280 H460 V260 H240" class="ln"/>')
    o.append(txt(500, 112, "5 فولت مرجعي", cls="svg-sm"))
    o.append(txt(400, 205, "سلك الإشارة", cls="svg-sm"))
    o.append(txt(340, 250, "أرضي مرجعي", cls="svg-sm"))
    # variable resistor inside the sensor, fed from Vref to ground, wiper to signal
    o.append('<path d="M240 170 H160 V192" class="ln-a"/>')
    o.append('<rect x="140" y="192" width="40" height="48" rx="4" class="box-g"/>')
    o.append('<path d="M160 240 V260 H240" class="ln"/>')
    o.append('<path d="M240 215 H196" class="ln-a" stroke-width="2.5"/>')
    o.append('<path d="M196 215 H180" stroke="#19c6ff" stroke-width="2.5" marker-end="url(#ars3)"/>')
    o.append(txt(160, 292, "مقاومة متغيرة", cls="svg-sm"))
    # meter across signal and ground reference
    o.append('<circle cx="520" cy="215" r="7" fill="rgba(53,217,155,.25)" stroke="#35d99b" stroke-width="2"/>')
    o.append('<circle cx="460" cy="260" r="7" fill="rgba(53,217,155,.25)" stroke="#35d99b" stroke-width="2"/>')
    o.append('<circle cx="520" cy="330" r="30" fill="#08101b" stroke="#19c6ff" stroke-width="2"/>')
    o.append(txt(520, 338, "V", cls="svg-lbl", size="17"))
    o.append('<path d="M520 222 V300" class="ln-a" stroke-dasharray="6 5"/>')
    o.append('<path d="M460 267 V392 H520 V360" class="ln" stroke-dasharray="6 5"/>')
    o.append(txt(60, 412, "الأفوميتر على فولت DC", cls="svg-sm", anchor="start"))
    # what the reading means
    o.append('<rect x="650" y="320" width="200" height="46" rx="10" class="box-g"/>')
    o.append(txt(750, 340, "إشارة بتتحرك", cls="svg-sm"))
    o.append(txt(750, 358, "مع الحرارة أو اللفات", cls="svg-sm"))
    o.append('<rect x="650" y="374" width="200" height="46" rx="10" class="box-w"/>')
    o.append(txt(750, 394, "0 أو 5 فولت واقفة", cls="svg-sm"))
    o.append(txt(750, 412, "سلك مقطوع أو قصر", cls="svg-sm"))
    o.append(txt(30, 440, "أي حساس تلات أطراف: تغذية مرجعية وأرضي مرجعي وإشارة. لو الإشارة واقفة على طرف المدى، العطل في السلك أو الأرضي قبل الحساس نفسه.", cls="svg-sm", anchor="start"))
    o.append('</svg>')
    return "".join(o)


# ---------- 11. ignition coil and plug ----------
def ignition_coil():
    W, H = 900, 470
    o = [f'<svg viewBox="0 30 {W} 430" role="img" aria-label="كويل الإشعال: ملف ابتدائي وثانوي والبوجيه، وأماكن القياس" style="direction:ltr">', defs("ic")]
    # battery
    o.append('<rect x="30" y="230" width="150" height="88" rx="10" class="box"/>')
    o.append(txt(105, 264, "بطارية", cls="svg-lbl"))
    o.append(txt(105, 286, "12 فولت", cls="svg-sm"))
    o.append('<circle cx="48" cy="230" r="5" fill="#ffb648"/>')
    o.append('<circle cx="162" cy="230" r="5" fill="rgba(120,180,255,.8)"/>')
    o.append(txt(40, 222, "+", cls="svg-sm", anchor="end"))
    o.append(txt(176, 222, "−", cls="svg-sm", anchor="start"))
    # negative post down to the body
    o.append('<path d="M162 318 V326" class="ln"/>')
    o.append('<path d="M136 328 H188" stroke="#8ea4c1" stroke-width="3"/>')
    o.append('<path d="M145 336 H179" stroke="#8ea4c1" stroke-width="3"/>')
    o.append('<path d="M154 344 H170" stroke="#8ea4c1" stroke-width="3"/>')
    # feed and fuse
    o.append('<path d="M48 230 V170 H230" class="ln-w" stroke-width="5"/>')
    o.append('<rect x="230" y="148" width="110" height="44" rx="8" class="box-w"/>')
    o.append(txt(285, 176, "فيوز", cls="svg-lbl"))
    o.append('<path d="M340 170 H445 V150" class="ln-w" stroke-width="5"/>')
    # coil body
    o.append('<rect x="390" y="110" width="220" height="170" rx="12" class="box"/>')
    o.append(txt(500, 134, "كويل الإشعال", cls="svg-lbl"))
    o.append('<rect x="410" y="152" width="70" height="100" rx="6" class="box-g"/>')
    o.append(txt(445, 208, "ابتدائي", cls="svg-sm"))
    o.append('<rect x="520" y="152" width="70" height="100" rx="6" class="box-a"/>')
    o.append(txt(555, 208, "ثانوي", cls="svg-sm"))
    # primary to the switching module and earth
    o.append('<path d="M445 252 V315 H520" class="ln" stroke-width="3"/>')
    o.append('<rect x="520" y="280" width="170" height="70" rx="10" class="box-a"/>')
    o.append(txt(605, 308, "وحدة الإشعال", cls="svg-sm"))
    o.append(txt(605, 330, "بتقطع الأرضي", cls="svg-sm"))
    o.append('<path d="M605 350 V362" class="ln"/>')
    o.append('<path d="M583 364 H627" stroke="#8ea4c1" stroke-width="3"/>')
    o.append('<path d="M591 374 H619" stroke="#8ea4c1" stroke-width="3"/>')
    o.append('<path d="M599 384 H611" stroke="#8ea4c1" stroke-width="3"/>')
    # secondary high tension to the plug
    o.append('<path d="M555 152 V80 H800 V296" stroke="#ffb648" stroke-width="3" stroke-dasharray="7 5" fill="none"/>')
    o.append(txt(620, 70, "20–40 ألف فولت", cls="svg-sm"))
    # plug
    o.append('<circle cx="800" cy="304" r="9" fill="rgba(255,182,72,.28)" stroke="#ffb648" stroke-width="2"/>')
    o.append('<path d="M800 313 V326" stroke="#ffb648" stroke-width="3"/>')
    o.append('<path d="M776 328 H824" stroke="#8ea4c1" stroke-width="3"/>')
    o.append('<path d="M800 328 V344" stroke="#8ea4c1" stroke-width="3"/>')
    o.append(txt(800, 372, "بوجيه", cls="svg-sm"))
    o.append(txt(800, 392, "فتحة 0.7–1.1 مم", cls="svg-sm"))
    # test point on the feed
    o.append('<circle cx="445" cy="150" r="7" fill="rgba(53,217,155,.25)" stroke="#35d99b" stroke-width="2"/>')
    o.append(txt(300, 118, "12 فولت والفقد أقل من 0.5", cls="svg-sm"))
    # resistances
    o.append('<rect x="30" y="350" width="230" height="44" rx="10" class="box-g"/>')
    o.append(txt(145, 368, "الابتدائي: 0.5–1.5 أوم", cls="svg-sm"))
    o.append(txt(145, 386, "بين طرفي الملف", cls="svg-sm"))
    o.append('<rect x="270" y="350" width="250" height="44" rx="10" class="box-g"/>')
    o.append(txt(395, 368, "الثانوي: 5–15 كيلو أوم", cls="svg-sm"))
    o.append(txt(395, 386, "بين طرف الابتدائي والبوجيه", cls="svg-sm"))
    o.append(txt(30, 432, "الابتدائي بياخد 12 فولت ولحظة قطعه بترفع الفولت في الثانوي لعشرات الآلاف اللي بتقفز شرارة البوجيه. قيس المقاومة والأفوميتر مفصول عن الدايرة.", cls="svg-sm", anchor="start"))
    o.append('</svg>')
    return "".join(o)


# ---------- 12. multimeter modes ----------
def meter_modes():
    W, H = 900, 470
    o = [f'<svg viewBox="0 30 {W} 430" role="img" aria-label="أوضاع الأفوميتر: الفولت في التوازي والمقاومة والدايرة مفصولة والأمبير في التوالي" style="direction:ltr">', defs("mm")]
    for i, (title, sub, cls) in enumerate([("فولت ⎓", "توازي مع الحمل", "box-g"),
                                           ("أوم Ω", "والدايرة مفصولة", "box-a"),
                                           ("أمبير A", "توالي في الدايرة", "box-w")]):
        x0 = 20 + i * 295
        o.append(f'<rect x="{x0}" y="60" width="280" height="320" rx="12" fill="rgba(120,180,255,.04)" stroke="rgba(120,180,255,.22)"/>')
        o.append(txt(x0 + 140, 90, title, cls="svg-lbl", size="16"))
        o.append(txt(x0 + 140, 356, sub, cls="svg-sm"))
    # --- panel A: volts, probes in parallel across the load
    x = 20
    o.append(f'<rect x="{x+20}" y="200" width="80" height="46" rx="6" class="box"/>')
    o.append(txt(x + 60, 228, "بطارية", cls="svg-sm"))
    o.append(f'<circle cx="{x+40}" cy="200" r="4" fill="#ffb648"/>')
    o.append(f'<circle cx="{x+80}" cy="200" r="4" fill="rgba(120,180,255,.8)"/>')
    o.append(f'<rect x="{x+165}" y="200" width="80" height="46" rx="6" class="box"/>')
    o.append(txt(x + 205, 228, "حمل", cls="svg-sm"))
    o.append(f'<path d="M{x+40} 200 V168 H{x+180} V200" class="ln-w" stroke-width="4"/>')
    o.append(f'<path d="M{x+245} 200 V250 H{x+80} V200" class="ln"/>')
    o.append(f'<circle cx="{x+140}" cy="130" r="24" fill="#08101b" stroke="#19c6ff" stroke-width="2"/>')
    o.append(txt(x + 140, 137, "V", cls="svg-lbl", size="15"))
    o.append(f'<path d="M{x+140} 154 V168" class="ln-a" stroke-dasharray="5 4"/>')
    o.append(f'<path d="M{x+164} 130 H{x+245} V250" class="ln-a" stroke-dasharray="5 4"/>')
    # --- panel B: ohms, circuit dead
    x = 315
    o.append(f'<rect x="{x+20}" y="200" width="70" height="40" rx="6" fill="rgba(120,140,160,.10)" stroke="rgba(120,140,160,.45)" stroke-dasharray="4 4"/>')
    o.append(f'<path d="M{x+28} 208 L{x+82} 232" stroke="#ff7b52" stroke-width="3"/>')
    o.append(f'<path d="M{x+82} 208 L{x+28} 232" stroke="#ff7b52" stroke-width="3"/>')
    o.append(txt(x + 55, 262, "مفصولة", cls="svg-sm"))
    o.append(f'<rect x="{x+150}" y="196" width="100" height="44" rx="6" class="box-g"/>')
    o.append(txt(x + 200, 222, "سلك", cls="svg-sm"))
    o.append(f'<circle cx="{x+200}" cy="130" r="24" fill="#08101b" stroke="#19c6ff" stroke-width="2"/>')
    o.append(txt(x + 200, 137, "Ω", cls="svg-lbl", size="15"))
    o.append(f'<path d="M{x+188} 152 V196" class="ln-a" stroke-dasharray="5 4"/>')
    o.append(f'<path d="M{x+212} 152 V196" class="ln-a" stroke-dasharray="5 4"/>')
    # --- panel C: amps, in series
    x = 610
    o.append(f'<rect x="{x+16}" y="200" width="76" height="46" rx="6" class="box"/>')
    o.append(txt(x + 54, 228, "بطارية", cls="svg-sm"))
    o.append(f'<circle cx="{x+34}" cy="200" r="4" fill="#ffb648"/>')
    o.append(f'<circle cx="{x+74}" cy="200" r="4" fill="rgba(120,180,255,.8)"/>')
    o.append(f'<circle cx="{x+140}" cy="128" r="24" fill="#08101b" stroke="#19c6ff" stroke-width="2"/>')
    o.append(txt(x + 140, 135, "A", cls="svg-lbl", size="15"))
    o.append(f'<path d="M{x+34} 200 V128 H{x+116}" class="ln-w" stroke-width="4"/>')
    o.append(f'<path d="M{x+164} 128 H{x+210} V200" class="ln-w" stroke-width="4"/>')
    o.append(f'<rect x="{x+180}" y="200" width="70" height="46" rx="6" class="box"/>')
    o.append(txt(x + 215, 228, "حمل", cls="svg-sm"))
    o.append(f'<path d="M{x+250} 200 V250 H{x+74} V200" class="ln"/>')
    o.append(txt(30, 412, "الفولت بيتقاس في التوازي والحمل موصّل، والمقاومة والاستمرارية والدايرة مفصولة عن الكهربا، والأمبير في التوالي عشان التيار يعدي جوّه الأفوميتر.", cls="svg-sm", anchor="start"))
    o.append(txt(30, 436, "أشهر حرقة فيوز داخلي: الأفوميتر سايبه على وضع الأمبير وتقيس بيه فولت على البطارية.", cls="svg-sm", anchor="start"))
    o.append('</svg>')
    return "".join(o)


# ---------- 13. smart charging with LIN control ----------
def smart_charge():
    W, H = 900, 470
    o = [f'<svg viewBox="0 30 {W} 440" role="img" aria-label="الشحن الذكي: دينامو بمنظّم بيتحكم فيه الكمبيوتر وحساس على كابل البطارية" style="direction:ltr">', defs("sc")]
    # alternator
    o.append('<rect x="50" y="140" width="190" height="150" rx="12" class="box"/>')
    o.append(txt(145, 168, "دينامو", cls="svg-lbl"))
    o.append('<rect x="70" y="200" width="150" height="66" rx="8" class="box-g"/>')
    o.append(txt(145, 226, "المنظّم", cls="svg-sm"))
    o.append(txt(145, 248, "بيتحكم في الفولت", cls="svg-sm"))
    # battery
    o.append('<rect x="700" y="140" width="160" height="96" rx="10" class="box"/>')
    o.append(txt(780, 176, "بطارية", cls="svg-lbl"))
    o.append(txt(780, 198, "AGM", cls="svg-sm"))
    o.append('<circle cx="718" cy="140" r="5" fill="#ffb648"/>')
    o.append('<circle cx="842" cy="140" r="5" fill="rgba(120,180,255,.8)"/>')
    # B+ cable
    o.append('<path d="M240 165 H700" class="ln-w" stroke-width="5"/>')
    o.append(txt(470, 152, "كابل B+ سميك", cls="svg-sm"))
    # negative through the battery sensor to the body
    o.append('<path d="M842 140 V250 H780 V282" class="ln"/>')
    o.append('<rect x="700" y="282" width="160" height="62" rx="8" class="box-a"/>')
    o.append(txt(780, 306, "حساس البطارية", cls="svg-sm"))
    o.append(txt(780, 328, "تيار · فولت · حرارة", cls="svg-sm"))
    o.append('<path d="M780 344 V382" class="ln"/>')
    o.append('<rect x="600" y="382" width="270" height="14" rx="6" fill="rgba(120,180,255,.10)" stroke="rgba(120,180,255,.35)"/>')
    o.append(txt(640, 416, "جسم العربية", cls="svg-sm", anchor="start"))
    # ECU and the two control lines
    o.append('<rect x="380" y="270" width="200" height="90" rx="12" class="box"/>')
    o.append(txt(480, 300, "الكمبيوتر", cls="svg-lbl"))
    o.append(txt(480, 322, "بيدير الشحن", cls="svg-sm"))
    o.append('<path d="M240 240 H380" stroke="#ffb648" stroke-width="2.5" stroke-dasharray="7 5" fill="none"/>')
    o.append(txt(310, 230, "LIN", cls="svg-sm"))
    o.append('<path d="M700 310 H580" stroke="#ffb648" stroke-width="2.5" stroke-dasharray="7 5" fill="none"/>')
    o.append(txt(640, 300, "LIN", cls="svg-sm"))
    # test point on the B+ at the battery
    o.append('<circle cx="660" cy="165" r="7" fill="rgba(53,217,155,.25)" stroke="#35d99b" stroke-width="2"/>')
    o.append(txt(600, 132, "13.2–15.0 فولت متغير", cls="svg-sm"))
    # readings
    o.append('<rect x="50" y="306" width="290" height="44" rx="10" class="box-g"/>')
    o.append(txt(195, 324, "الفولت بيتحرك بالتصميم", cls="svg-sm"))
    o.append(txt(195, 342, "مش عطل", cls="svg-sm"))
    o.append('<rect x="50" y="358" width="290" height="44" rx="10" class="box-w"/>')
    o.append(txt(195, 376, "ثابت على 12.2 دايمًا", cls="svg-sm"))
    o.append(txt(195, 394, "الشحن واقف", cls="svg-sm"))
    o.append(txt(30, 448, "الدينامو مش بيفضل على 14.4: الكمبيوتر بيقول للمنظّم يطلع فولت قد إيه، وحساس على كابل البطارية السالب بيقيس التيار والحرارة.", cls="svg-sm", anchor="start"))
    o.append('</svg>')
    return "".join(o)


DIAGRAMS["sensor_3wire"] = sensor_3wire()
DIAGRAMS["ignition_coil"] = ignition_coil()
DIAGRAMS["meter_modes"] = meter_modes()
DIAGRAMS["smart_charge"] = smart_charge()


# ---------- 14. lighting circuit ----------
def light_circuit():
    W, H = 900, 470
    o = [f'<svg viewBox="0 30 {W} 460" role="img" aria-label="دايرة إنارة: فيوز ومفتاح ولمبة وأرضي، وسقوط الفولت على التغذية" style="direction:ltr">', defs("lc")]
    # battery
    o.append('<rect x="30" y="200" width="150" height="88" rx="10" class="box"/>')
    o.append(txt(105, 234, "بطارية", cls="svg-lbl"))
    o.append(txt(105, 256, "12 فولت", cls="svg-sm"))
    o.append('<circle cx="48" cy="200" r="5" fill="#ffb648"/>')
    o.append('<circle cx="162" cy="200" r="5" fill="rgba(120,180,255,.8)"/>')
    o.append(txt(38, 192, "+", cls="svg-sm", anchor="end"))
    o.append(txt(176, 192, "−", cls="svg-sm", anchor="start"))
    # negative strap to the body
    o.append('<path d="M162 200 V240 H210 V330" class="ln" stroke-width="3"/>')
    # chassis
    o.append('<rect x="30" y="330" width="840" height="14" rx="6" fill="rgba(120,180,255,.10)" stroke="rgba(120,180,255,.35)"/>')
    o.append(txt(50, 372, "جسم العربية — الأرضي المشترك", cls="svg-sm", anchor="start"))
    # feed: fuse then switch then lamp
    o.append('<path d="M48 200 V150 H240" class="ln-w" stroke-width="5"/>')
    o.append('<rect x="240" y="128" width="110" height="44" rx="8" class="box-w"/>')
    o.append(txt(295, 156, "فيوز 15 أمبير", cls="svg-sm"))
    o.append('<path d="M350 150 H430" class="ln-w" stroke-width="4"/>')
    o.append('<rect x="430" y="128" width="120" height="44" rx="8" class="box-a"/>')
    o.append(txt(490, 156, "مفتاح", cls="svg-lbl"))
    o.append('<path d="M550 150 H670" class="ln-w" stroke-width="4"/>')
    # lamp
    o.append('<circle cx="700" cy="150" r="26" fill="rgba(255,182,72,.14)" stroke="#ffb648" stroke-width="2"/>')
    o.append('<path d="M682 132 L718 168" stroke="#ffb648" stroke-width="2"/>')
    o.append('<path d="M718 132 L682 168" stroke="#ffb648" stroke-width="2"/>')
    o.append('<path d="M700 176 V272" class="ln"/>')
    o.append('<path d="M676 274 H724" stroke="#8ea4c1" stroke-width="3"/>')
    o.append('<path d="M684 284 H716" stroke="#8ea4c1" stroke-width="3"/>')
    o.append('<path d="M692 294 H708" stroke="#8ea4c1" stroke-width="3"/>')
    o.append(txt(760, 150, "اللمبة", cls="svg-sm", anchor="start"))
    # voltage drop across the feed, probes at both ends of the same wire
    o.append('<circle cx="390" cy="150" r="7" fill="rgba(53,217,155,.25)" stroke="#35d99b" stroke-width="2"/>')
    o.append('<circle cx="620" cy="150" r="7" fill="rgba(53,217,155,.25)" stroke="#35d99b" stroke-width="2"/>')
    o.append('<circle cx="505" cy="236" r="28" fill="#08101b" stroke="#19c6ff" stroke-width="2"/>')
    o.append(txt(505, 244, "V", cls="svg-lbl", size="16"))
    o.append('<path d="M390 157 V210 H479" class="ln-a" stroke-dasharray="6 5"/>')
    o.append('<path d="M620 157 V210 H531" class="ln-a" stroke-dasharray="6 5"/>')
    o.append(txt(505, 288, "سقوط الفولت على السلك", cls="svg-sm"))
    # readings
    o.append('<rect x="330" y="358" width="290" height="42" rx="10" class="box-g"/>')
    o.append(txt(475, 384, "أقل من 0.5 فولت = السلك والوصلة سليمين", cls="svg-sm"))
    o.append('<rect x="330" y="406" width="290" height="42" rx="10" class="box-w"/>')
    o.append(txt(475, 432, "أكتر = سلك رفيع أو طرف مسموم أو أرضي مصدّي", cls="svg-sm"))
    o.append(txt(30, 474, "لمبة مش نوّرة: الفيوز بالاستمرارية أولًا، وبعدها المفتاح، وبعدها سقوط الفولت على التغذية (أقل من 0.5) وعلى الأرضي (أقل من 0.2). اللمبة آخر حاجة تشك فيها.", cls="svg-sm", anchor="start"))
    o.append('</svg>')
    return "".join(o)


# ---------- 15. parasitic draw ----------
def parasitic_draw():
    W, H = 900, 470
    o = [f'<svg viewBox="0 30 {W} 460" role="img" aria-label="قياس التيار السارق: أفوميتر في التوالي على الكابل السالب بعد ما الوحدات تنام" style="direction:ltr">', defs("pd")]
    # battery
    o.append('<rect x="700" y="100" width="160" height="96" rx="10" class="box"/>')
    o.append(txt(780, 136, "بطارية", cls="svg-lbl"))
    o.append(txt(780, 158, "60 أمبير/ساعة", cls="svg-sm"))
    o.append('<circle cx="718" cy="100" r="5" fill="#ffb648"/>')
    o.append('<circle cx="842" cy="196" r="5" fill="rgba(120,180,255,.8)"/>')
    o.append(txt(708, 92, "+", cls="svg-sm", anchor="end"))
    o.append(txt(856, 200, "−", cls="svg-sm", anchor="start"))
    # B+ bus feeding the loads, each through its own fuse
    o.append('<path d="M718 100 V60 H250 V334" class="ln-w" stroke-width="4"/>')
    o.append(txt(430, 50, "خط +12 دايم (على الفيوزات)", cls="svg-sm"))
    loads = [("وحدة صوت / شاشة", 110, "فيوز 15"), ("لمبة الشنطة", 210, "فيوز 7.5"), ("كاميرا أو جهاز تتبع", 310, "فيوز 5")]
    for name, y, fuse in loads:
        o.append(f'<path d="M250 {y+24} H320" class="ln-w" stroke-width="3"/>')
        o.append(f'<rect x="320" y="{y}" width="86" height="48" rx="6" class="box-w"/>')
        o.append(txt(363, y + 29, fuse, cls="svg-sm"))
        o.append(f'<path d="M406 {y+24} H470" class="ln-w" stroke-width="3"/>')
        o.append(f'<rect x="470" y="{y}" width="170" height="48" rx="6" class="box"/>')
        o.append(txt(555, y + 29, name, cls="svg-sm"))
        o.append(f'<path d="M640 {y+24} H660" class="ln"/>')
    # earth bus to the body
    o.append('<path d="M660 134 V392" class="ln"/>')
    o.append('<rect x="380" y="392" width="500" height="14" rx="6" fill="rgba(120,180,255,.10)" stroke="rgba(120,180,255,.35)"/>')
    o.append(txt(600, 430, "جسم العربية", cls="svg-sm", anchor="start"))
    # ammeter in series in the negative cable
    o.append('<path d="M842 196 V240 H808" class="ln-w" stroke-width="4"/>')
    o.append('<circle cx="780" cy="240" r="28" fill="#08101b" stroke="#19c6ff" stroke-width="2"/>')
    o.append(txt(780, 247, "A", cls="svg-lbl", size="16"))
    o.append('<path d="M752 240 H720 V392" class="ln-w" stroke-width="4"/>')
    o.append(txt(780, 292, "أفوميتر على 10 أمبير — في التوالي", cls="svg-sm"))
    # readings
    o.append('<rect x="30" y="110" width="190" height="58" rx="10" class="box-g"/>')
    o.append(txt(125, 134, "20–50 مللي أمبير", cls="svg-sm"))
    o.append(txt(125, 156, "بعد 30–60 دقيقة = سليم", cls="svg-sm"))
    o.append('<rect x="30" y="182" width="190" height="58" rx="10" class="box-w"/>')
    o.append(txt(125, 206, "أكتر من 50 مللي أمبير", cls="svg-sm"))
    o.append(txt(125, 228, "فيه دايرة مش بتنام", cls="svg-sm"))
    o.append(txt(30, 474, "القياس بعد ما الوحدات تنام. اشيل فيوز فيوز والفيوز اللي ينزل معاه الرقم هو الدايرة المسؤولة — ومتفتحش باب وإنت على وضع الأمبير.", cls="svg-sm", anchor="start"))
    o.append('</svg>')
    return "".join(o)


DIAGRAMS["light_circuit"] = light_circuit()
DIAGRAMS["parasitic_draw"] = parasitic_draw()


# ---------- 16. brake hydraulic circuit and bleed order ----------
def brake_bleed():
    W, H = 900, 470
    o = [f'<svg viewBox="0 30 {W} 450" role="img" aria-label="دايرة الفرامل الهيدروليكية وترتيب تطهير الهوا" style="direction:ltr">', defs("bb")]
    # pedal
    o.append('<path d="M60 250 L104 190" stroke="#8ea4c1" stroke-width="4" stroke-linecap="round"/>')
    o.append('<rect x="46" y="246" width="34" height="14" rx="5" class="box"/>')
    o.append(txt(74, 288, "الدواسة", cls="svg-sm"))
    # master cylinder and reservoir
    o.append('<rect x="120" y="172" width="120" height="58" rx="8" class="box"/>')
    o.append(txt(180, 206, "الماستر", cls="svg-lbl"))
    o.append('<path d="M104 200 H120" class="ln-w" stroke-width="4"/>')
    o.append('<rect x="140" y="108" width="90" height="46" rx="6" class="box-g"/>')
    o.append(txt(185, 136, "خزان السايل", cls="svg-sm"))
    o.append('<path d="M185 154 V172" class="ln"/>')
    # the car, four wheels
    o.append('<rect x="400" y="66" width="400" height="256" rx="24" fill="rgba(120,180,255,.04)" stroke="rgba(120,180,255,.25)"/>')
    o.append(txt(600, 56, "العربية من فوق", cls="svg-sm"))
    wheels = [(700, 116, "3", "أمامي يمين"), (480, 116, "4", "أمامي شمال"),
              (700, 286, "1", "خلفي يمين"), (480, 286, "2", "خلفي شمال")]
    for x, y, n, name in wheels:
        o.append(f'<circle cx="{x}" cy="{y}" r="26" fill="rgba(255,182,72,.10)" stroke="#ffb648" stroke-width="2"/>')
        o.append(txt(x, y + 6, n, cls="svg-lbl", size="15"))
        o.append(txt(x, y + 46, name, cls="svg-sm"))
    # lines from the master junction to the four wheels
    o.append('<path d="M240 200 H330 V116 H452" class="ln-w" stroke-width="3"/>')
    o.append('<path d="M330 200 V286 H452" class="ln-w" stroke-width="3"/>')
    o.append('<path d="M330 116 H672" class="ln-w" stroke-width="3"/>')
    o.append('<path d="M330 286 H672" class="ln-w" stroke-width="3"/>')
    # bleed screw and bottle at the first wheel
    o.append('<circle cx="726" cy="286" r="8" fill="rgba(53,217,155,.2)" stroke="#35d99b" stroke-width="2"/>')
    o.append('<path d="M734 286 H790 V330" class="ln-a" stroke-dasharray="5 4"/>')
    o.append('<rect x="770" y="330" width="56" height="62" rx="6" fill="rgba(25,198,255,.10)" stroke="rgba(25,198,255,.45)"/>')
    o.append(txt(798, 408, "زجاجة", cls="svg-sm"))
    o.append(txt(800, 274, "صمام التهوية", cls="svg-sm", anchor="start"))
    # readings
    o.append('<rect x="40" y="330" width="300" height="46" rx="10" class="box-g"/>')
    o.append(txt(190, 358, "دواسة صلبة ومش بتنزل = مفيش هوا", cls="svg-sm"))
    o.append('<rect x="40" y="386" width="300" height="46" rx="10" class="box-w"/>')
    o.append(txt(190, 414, "دواسة طرية = هوا لسه أو تسريب", cls="svg-sm"))
    o.append(txt(30, 464, "الترتيب من الأبعد عن الماستر للأقرب: خلفي يمين ← خلفي شمال ← أمامي يمين ← أمامي شمال. الترتيب بيختلف من موديل للتاني، والعربيات اللي فيها ABS بتحتاج جهاز أو وضع خدمة للتطهير.", cls="svg-sm", anchor="start"))
    o.append('</svg>')
    return "".join(o)


# ---------- 17. fuel trim ----------
def fuel_trim():
    W, H = 900, 470
    o = [f'<svg viewBox="0 30 {W} 450" role="img" aria-label="حلقة الوقود: ماف وبوابة وبخاخات وحساس أكسجين، والكمبيوتر بيعدّل بالـfuel trim" style="direction:ltr">', defs("ft")]
    # intake chain
    chain = [("فلتر هوا", 30, 110), ("حساس ماف", 152, 90), ("بوابة", 254, 80), ("مانيفولد", 346, 104)]
    for name, x, w in chain:
        o.append(f'<rect x="{x}" y="100" width="{w}" height="58" rx="8" class="box"/>')
        o.append(txt(x + w / 2, 134, name, cls="svg-sm"))
    o.append('<path d="M140 129 H152" class="ln-w" stroke-width="3"/>')
    o.append('<path d="M242 129 H254" class="ln-w" stroke-width="3"/>')
    o.append('<path d="M334 129 H346" class="ln-w" stroke-width="3"/>')
    o.append('<path d="M450 129 H486" class="ln-w" stroke-width="3"/>')
    # engine and exhaust
    o.append('<rect x="486" y="86" width="140" height="96" rx="10" class="box-a"/>')
    o.append(txt(556, 128, "المحرك", cls="svg-lbl"))
    o.append(txt(556, 150, "حريق الخليط", cls="svg-sm"))
    o.append('<path d="M626 129 H680" class="ln" stroke-width="3"/>')
    o.append('<rect x="680" y="100" width="110" height="58" rx="8" class="box"/>')
    o.append(txt(735, 126, "حساس O2", cls="svg-sm"))
    o.append(txt(735, 144, "بيقيس الأكسجين", cls="svg-sm"))
    o.append('<path d="M790 129 H840" class="ln" stroke-width="3" marker-end="url(#arft)"/>')
    o.append(txt(826, 112, "عادم", cls="svg-sm"))
    # injector command
    o.append('<path d="M556 182 V220" class="ln-a" stroke-width="3" marker-end="url(#arft)"/>')
    o.append(txt(542, 206, "نبضة بخاخ", cls="svg-sm", anchor="end"))
    # ECU
    o.append('<rect x="400" y="222" width="300" height="86" rx="12" class="box"/>')
    o.append(txt(550, 252, "الكمبيوتر ECU", cls="svg-lbl"))
    o.append(txt(550, 276, "بيعدّل زمن الحقن على قراءة O2", cls="svg-sm"))
    o.append('<path d="M688 158 V222" class="ln-a" stroke-width="3" marker-end="url(#arft)"/>')
    # trims
    o.append('<rect x="712" y="222" width="158" height="40" rx="8" class="box-g"/>')
    o.append(txt(791, 247, "STFT قصير المدى", cls="svg-sm"))
    o.append('<rect x="712" y="268" width="158" height="40" rx="8" class="box-g"/>')
    o.append(txt(791, 293, "LTFT طويل المدى", cls="svg-sm"))
    # the scale
    o.append('<rect x="30" y="336" width="840" height="26" rx="6" fill="rgba(120,180,255,.06)" stroke="rgba(120,180,255,.25)"/>')
    o.append('<rect x="30" y="336" width="210" height="26" rx="6" fill="rgba(255,123,82,.20)"/>')
    o.append('<rect x="240" y="336" width="420" height="26" fill="rgba(53,217,155,.16)"/>')
    o.append('<rect x="660" y="336" width="210" height="26" rx="6" fill="rgba(255,182,72,.20)"/>')
    o.append(txt(140, 354, "غني −25%", cls="svg-sm"))
    o.append(txt(450, 354, "مظبوط −5% إلى +5%", cls="svg-sm"))
    o.append(txt(765, 354, "فقير +25%", cls="svg-sm"))
    # conclusions
    o.append('<rect x="30" y="382" width="400" height="46" rx="10" class="box-w"/>')
    o.append(txt(230, 410, "بيتحسن مع اللفة العالية = تسريب هوا بعد الماف", cls="svg-sm"))
    o.append('<rect x="450" y="382" width="420" height="46" rx="10" class="box-a"/>')
    o.append(txt(660, 410, "بيسوء أو ثابت = ضغط بنزين أو بخاخ مسدود", cls="svg-sm"))
    o.append(txt(30, 460, "الـtrim هو تعديل الكمبيوتر لزمن الحقن عشان يوصّل الخليط للرقم اللي عايزه. اقراه في السلانسيه وبعدها على 2500 لفة، والفرق بين القراءتين هو اللي بيقولك تسريب هوا ولا نقص بنزين.", cls="svg-sm", anchor="start"))
    o.append('</svg>')
    return "".join(o)


DIAGRAMS["brake_bleed"] = brake_bleed()
DIAGRAMS["fuel_trim"] = fuel_trim()


# ---------- 18. control loop ----------
def ecu_loop():
    W, H = 900, 470
    o = [f'<svg viewBox="0 30 {W} 440" role="img" aria-label="حلقة التحكم: حساس وكمبيوتر وأمر ونتيجة وقياس" style="direction:ltr">', defs("el")]
    # the four stages
    o.append('<rect x="60" y="90" width="170" height="72" rx="10" class="box"/>')
    o.append(txt(145, 120, "الحساسات", cls="svg-lbl"))
    o.append(txt(145, 142, "قراءة الواقع", cls="svg-sm"))
    o.append('<rect x="350" y="90" width="200" height="72" rx="10" class="box-a"/>')
    o.append(txt(450, 118, "الكمبيوتر", cls="svg-lbl"))
    o.append(txt(450, 140, "بيقارن بالخريطة", cls="svg-sm"))
    o.append('<rect x="660" y="90" width="190" height="72" rx="10" class="box"/>')
    o.append(txt(755, 118, "الأمر", cls="svg-lbl"))
    o.append(txt(755, 140, "بخاخ · كويل · بوابة", cls="svg-sm"))
    o.append('<rect x="350" y="300" width="200" height="72" rx="10" class="box"/>')
    o.append(txt(450, 330, "النتيجة", cls="svg-lbl"))
    o.append(txt(450, 352, "عزم · حرارة · عادم", cls="svg-sm"))
    # the loop arrows
    o.append('<path d="M230 126 H344" class="ln-a" stroke-width="3" marker-end="url(#arel)"/>')
    o.append(txt(288, 112, "إشارة", cls="svg-sm"))
    o.append('<path d="M550 126 H654" class="ln-a" stroke-width="3" marker-end="url(#arel)"/>')
    o.append(txt(602, 112, "أمر", cls="svg-sm"))
    o.append('<path d="M755 162 V240 H550 V294" class="ln-a" stroke-width="3" marker-end="url(#arel)"/>')
    o.append(txt(800, 246, "فعل", cls="svg-sm"))
    o.append('<path d="M350 336 H145 V168" class="ln-a" stroke-width="3" marker-end="url(#arel)"/>')
    o.append(txt(230, 320, "قياس تاني", cls="svg-sm"))
    # where the loop breaks
    o.append('<rect x="30" y="386" width="270" height="44" rx="10" class="box-g"/>')
    o.append(txt(165, 413, "تغذية 12 فولت ثابتة", cls="svg-sm"))
    o.append('<rect x="315" y="386" width="270" height="44" rx="10" class="box-g"/>')
    o.append(txt(450, 413, "أرضي أقل من 0.1 فولت", cls="svg-sm"))
    o.append('<rect x="600" y="386" width="270" height="44" rx="10" class="box-g"/>')
    o.append(txt(735, 413, "مرجع 5 فولت ±0.2", cls="svg-sm"))
    o.append(txt(30, 462, "الحلقة دي هي اللي بتفك أي عطل كنترول: لو الإشارة الداخلة صح والأمر طالع والخريطة معقولة، العطل في التنفيذ أو في الأرضي والتغذية — مش في الكمبيوتر.", cls="svg-sm", anchor="start"))
    o.append('</svg>')
    return "".join(o)


# ---------- 20. turbo path ----------
def turbo_path():
    W, H = 900, 450
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="مسار الهوا والعادم في محرك تيربو" style="direction:ltr">', defs("tb")]
    A = 'url(#artb)'
    o.append('<rect x="20" y="45" width="120" height="66" rx="8" class="box"/>')
    o.append(txt(80, 78, "فلتر هوا", cls="svg-sm"))
    o.append(f'<path d="M140 78 H196" class="ln-a" stroke-width="3" marker-end="{A}"/>')
    o.append('<circle cx="240" cy="78" r="36" fill="#08101b" stroke="#19c6ff" stroke-width="3"/>')
    o.append(txt(240, 74, "ضاغط", cls="svg-sm"))
    o.append(txt(240, 92, "compressor", cls="svg-sm", size="9"))
    o.append(f'<path d="M276 78 H340" class="ln-a" stroke-width="3" marker-end="{A}"/>')
    o.append('<rect x="340" y="45" width="170" height="66" rx="8" class="box"/>')
    o.append(txt(425, 72, "إنتركولر", cls="svg-sm"))
    o.append(txt(425, 94, "بيبرّد الهوا المضغوط", cls="svg-sm", size="10"))
    o.append(f'<path d="M510 78 H560" class="ln-a" stroke-width="3" marker-end="{A}"/>')
    o.append('<rect x="560" y="45" width="120" height="66" rx="8" class="box"/>')
    o.append(txt(620, 72, "بوابة", cls="svg-sm"))
    o.append(txt(620, 92, "throttle", cls="svg-sm", size="9"))
    o.append(f'<path d="M680 78 H730" class="ln-a" stroke-width="3" marker-end="{A}"/>')
    o.append('<rect x="730" y="25" width="150" height="120" rx="10" class="box-a"/>')
    o.append(txt(805, 78, "المحرك", cls="svg-lbl"))
    o.append(txt(805, 102, "أسطوانات", cls="svg-sm"))
    o.append('<path d="M805 145 V300 H282" stroke="#ffb648" stroke-width="3" fill="none" marker-end="url(#awtb)"/>')
    o.append('<circle cx="240" cy="300" r="36" fill="#08101b" stroke="#ffb648" stroke-width="3"/>')
    o.append(txt(240, 296, "توربين", cls="svg-sm"))
    o.append(txt(240, 314, "turbine", cls="svg-sm", size="9"))
    o.append('<path d="M204 300 H150" stroke="#ffb648" stroke-width="3" fill="none" marker-end="url(#awtb)"/>')
    o.append('<rect x="20" y="267" width="130" height="66" rx="8" class="box"/>')
    o.append(txt(85, 294, "الشكمان", cls="svg-sm"))
    o.append(txt(85, 314, "عادم خارج", cls="svg-sm", size="10"))
    o.append('<path d="M240 114 V264" stroke="#5b7a9e" stroke-width="3" stroke-dasharray="7 6" fill="none"/>')
    o.append(txt(252, 196, "عمود واحد", cls="svg-sm", anchor="start"))
    o.append(txt(430, 186, "الهوا بيدخل من فوق", cls="svg-sm", size="10"))
    o.append(txt(430, 204, "والعادم بيرجع من تحت", cls="svg-sm", size="10"))
    o.append('<rect x="20" y="368" width="420" height="54" rx="10" class="box-g"/>')
    o.append(txt(230, 400, "هوا أكتر + بنزين أكتر = عزم أكتر", cls="svg-sm"))
    o.append('<rect x="460" y="368" width="420" height="54" rx="10" class="box-w"/>')
    o.append(txt(670, 390, "الضغط الزايد بيتحدد ببوابة العادم", cls="svg-sm"))
    o.append(txt(670, 410, "(wastegate) أو فان متغير", cls="svg-sm"))
    o.append(txt(20, 444, "العادم هو اللي بيلف التوربين، والتوربين على نفس عمود الضاغط — مفيش سير ولا موتور كهربا.", cls="svg-sm", anchor="start"))
    o.append('</svg>')
    return "".join(o)


# ---------- 21. no start: three pillars ----------
def no_start():
    W, H = 900, 380
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="أركان التشغيل التلاتة: شرارة ووقود وضغط" style="direction:ltr">', defs("ns")]
    cols = [("شرارة · Spark", ["افصل الكويل وحط بوجيه", "على جسم معدني نضيف", "لازم شرارة زرقا قوية", "صفرا أو ضعيفة = كويل/بوجيه", "مفيش خالص = إشارة أو كويل"]),
            ("وقود · Fuel", ["رشّة سبراي في المنيفولد", "دارت ثواني ووقفت = بنزين", "اسمع الطرمبة عند الكونتاكت", "قيس الضغط على الريل", "ضغط واطي = طرمبة أو فلتر"]),
            ("ضغط · Compression", ["قيس الانضغاط على البارد", "10–14 بار للبنزين", "أقل من 8 = شنبر أو صمامات", "فرق كبير بين أسطوانتين = توقيت", "قيس كل الأسطوانات مش واحدة"])]
    for i, (title, lines) in enumerate(cols):
        x = 30 + i * 290
        o.append(f'<rect x="{x}" y="24" width="260" height="52" rx="10" class="box-a"/>')
        o.append(txt(x + 130, 56, title, cls="svg-lbl"))
        o.append(f'<rect x="{x}" y="84" width="260" height="206" rx="10" class="box"/>')
        for j, ln in enumerate(lines):
            o.append(txt(x + 130, 118 + j * 32, ln, cls="svg-sm"))
    o.append('<rect x="20" y="302" width="860" height="62" rx="10" class="box-w"/>')
    o.append(txt(450, 326, "التلاتة موجودين وبرضه مش بتدور؟", cls="svg-sm"))
    o.append(txt(450, 350, "دوّر على التوقيت وإشارة الكرنك/الكام — من غيرها الكمبيوتر مش بيرش بنزين ولا بيشعل", cls="svg-sm"))
    o.append('</svg>')
    return "".join(o)


# ---------- 22. fuel path ----------
def fuel_path():
    W, H = 900, 470
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="مسار البنزين من التانك للبخاخ" style="direction:ltr">', defs("fp")]
    A = 'url(#arfp)'
    o.append('<rect x="20" y="70" width="170" height="110" rx="10" class="box"/>')
    o.append(txt(105, 96, "التانك", cls="svg-sm"))
    o.append('<circle cx="105" cy="142" r="26" fill="#08101b" stroke="#19c6ff" stroke-width="3"/>')
    o.append(txt(105, 147, "طرمبة", cls="svg-sm", size="10"))
    o.append(f'<path d="M190 140 H250" stroke="#19c6ff" stroke-width="3" fill="none" marker-end="{A}"/>')
    o.append('<rect x="250" y="108" width="150" height="64" rx="8" class="box"/>')
    o.append(txt(325, 136, "فلتر بنزين", cls="svg-sm"))
    o.append(txt(325, 158, "بيحجز الصدأ والمية", cls="svg-sm", size="10"))
    o.append(f'<path d="M400 140 H450" stroke="#19c6ff" stroke-width="3" fill="none" marker-end="{A}"/>')
    o.append('<rect x="450" y="100" width="190" height="80" rx="10" class="box-a"/>')
    o.append(txt(545, 132, "الريل · Rail", cls="svg-lbl"))
    o.append(txt(545, 156, "ضغط ثابت", cls="svg-sm"))
    for x in (480, 530, 580, 630):
        o.append(f'<rect x="{x-8}" y="180" width="16" height="30" rx="3" fill="#12202f" stroke="#19c6ff" stroke-width="2"/>')
        for dx, dy in ((-7, 16), (0, 20), (7, 16)):
            o.append(f'<line x1="{x}" y1="210" x2="{x+dx}" y2="{210+dy}" stroke="#ffb648" stroke-width="2"/>')
    o.append('<rect x="440" y="236" width="230" height="90" rx="10" class="box"/>')
    o.append(txt(555, 268, "المحرك · منافذ السحب", cls="svg-sm"))
    o.append(txt(555, 292, "البخاخ بيرشّ قدام صمام السحب", cls="svg-sm", size="10"))
    o.append('<path d="M640 140 H780 V350 H105 V182" stroke="#5b7a9e" stroke-width="2.5" stroke-dasharray="7 6" fill="none"/>')
    o.append(txt(690, 338, "خط رجوع للتانك (الأنظمة القديمة)", cls="svg-sm", anchor="end"))
    o.append('<rect x="20" y="392" width="420" height="58" rx="10" class="box-g"/>')
    o.append(txt(230, 414, "ضغط الريل ثابت = الكمية بتتحدد بمدة", cls="svg-sm"))
    o.append(txt(230, 434, "فتح البخاخ (2–15 مللي ثانية)", cls="svg-sm"))
    o.append('<rect x="460" y="392" width="420" height="58" rx="10" class="box-w"/>')
    o.append(txt(670, 414, "البخاخ المباشر GDI: الضغط 40–200 بار", cls="svg-sm"))
    o.append(txt(670, 434, "والبخاخ جوه الأسطوانة مش في المنيفولد", cls="svg-sm"))
    o.append('</svg>')
    return "".join(o)



# ---------- 19. CAN bus ----------
def can_bus():
    W, H = 900, 470
    o = [f'<svg viewBox="0 30 {W} 500" role="img" aria-label="شبكة CAN: سلكين ومقاومتين 120 أوم وقياس 60 أوم" style="direction:ltr">', defs("cb")]
    # the two bus wires
    o.append('<path d="M60 140 H870" stroke="#ffb648" stroke-width="3" fill="none"/>')
    o.append('<path d="M60 180 H870" stroke="#19c6ff" stroke-width="3" fill="none"/>')
    o.append(txt(300, 130, "CAN H", cls="svg-sm"))
    o.append(txt(300, 202, "CAN L", cls="svg-sm"))
    # the two 120 ohm terminators, between the pair
    o.append('<rect x="322" y="144" width="20" height="32" rx="4" class="box-w"/>')
    o.append('<rect x="850" y="144" width="20" height="32" rx="4" class="box-w"/>')
    o.append(txt(332, 226, "120 أوم", cls="svg-sm"))
    o.append(txt(838, 226, "120 أوم", cls="svg-sm"))
    # units hanging on the pair, each tapped on both wires
    units = [("مقبس OBD", 30, 110, "طرف 6 و14", 85), ("الكمبيوتر ECU", 170, 140, "ECU", 240),
             ("فتيس TCM", 350, 130, "TCM", 415), ("فرامل ABS", 500, 130, "ABS", 565),
             ("بودي BCM", 650, 130, "BCM", 715)]
    for name, x, w, sub, tx in units:
        o.append(f'<rect x="{x}" y="240" width="{w}" height="80" rx="8" class="box"/>')
        o.append(txt(x + w / 2, 272, name, cls="svg-sm"))
        o.append(txt(x + w / 2, 294, sub, cls="svg-sm"))
        o.append(f'<path d="M{tx} 240 V140" class="ln" stroke-width="2"/>')
        o.append(f'<circle cx="{tx}" cy="180" r="4" fill="#19c6ff"/>')
        o.append(f'<circle cx="{tx}" cy="140" r="4" fill="#ffb648"/>')
    # meter across the pair, at the far end
    o.append('<circle cx="790" cy="395" r="26" fill="#08101b" stroke="#19c6ff" stroke-width="2"/>')
    o.append(txt(790, 402, "Ω", cls="svg-lbl", size="15"))
    o.append('<path d="M782 140 V369" class="ln-a" stroke-dasharray="6 5"/>')
    o.append('<path d="M798 180 V369" class="ln-a" stroke-dasharray="6 5"/>')
    o.append(txt(700, 402, "والكونتاكت مقفول", cls="svg-sm", anchor="end"))
    # readings
    o.append('<rect x="30" y="432" width="270" height="44" rx="10" class="box-g"/>')
    o.append(txt(165, 459, "60 أوم = الشبكة سليمة", cls="svg-sm"))
    o.append('<rect x="315" y="432" width="270" height="44" rx="10" class="box-w"/>')
    o.append(txt(450, 459, "120 أوم = مقاومة مقطوعة من طرف", cls="svg-sm"))
    o.append('<rect x="600" y="432" width="270" height="44" rx="10" class="box-a"/>')
    o.append(txt(735, 459, "0 أوم = قصر بين السلكين", cls="svg-sm"))
    o.append(txt(30, 508, "الشبكة سلكين مجدولين بيشيلوا كل الوحدات، وفي آخر كل طرف مقاومة 120 أوم. قيس بين طرف 6 و14 والكونتاكت مقفول: 60 أوم معناه الطرفين موجودين.", cls="svg-sm", anchor="start"))
    o.append('</svg>')
    return "".join(o)


DIAGRAMS["turbo_path"] = turbo_path()
DIAGRAMS["no_start"] = no_start()
DIAGRAMS["fuel_path"] = fuel_path()
DIAGRAMS["ecu_loop"] = ecu_loop()
DIAGRAMS["can_bus"] = can_bus()

# ---------- 22. overheating gauge and checks ----------
def overheat_gauge():
    import math
    W, H = 900, 496
    cx, cy, r = 180, 240, 118

    def pt(t, rad):
        a = math.radians(180 - (t - 40) / 90.0 * 180)
        return cx + rad * math.cos(a), cy - rad * math.sin(a)

    def arc(t1, t2, rad, col, w):
        x1, y1 = pt(t1, rad)
        x2, y2 = pt(t2, rad)
        return f'<path d="M{x1:.1f} {y1:.1f} A{rad} {rad} 0 0 1 {x2:.1f} {y2:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'

    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="عداد الحرارة: 85 إلى 95 تشغيل طبيعي، وفوق 110 وقفة فورية" style="direction:ltr">', defs("oh")]
    o.append(arc(40, 130, r, "rgba(120,180,255,.22)", 11))
    o.append(arc(85, 95, r, "#35d99b", 13))
    o.append(arc(95, 110, r, "#ffb648", 13))
    o.append(arc(110, 130, r, "#ff5f56", 13))
    for t in range(40, 131, 10):
        x1, y1 = pt(t, r - 9)
        x2, y2 = pt(t, r - 2)
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="rgba(120,180,255,.4)" stroke-width="1.5"/>')
    for t in (40, 70, 85, 95, 110, 130):
        x, y = pt(t, r + 16)
        o.append(txt(x, y + 4, f"{t}", cls="svg-sm"))
    nx, ny = pt(112, r - 30)
    o.append(f'<path d="M{cx} {cy} L{nx:.1f} {ny:.1f}" stroke="#ff5f56" stroke-width="4" stroke-linecap="round"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="9" fill="#08101b" stroke="#ff5f56" stroke-width="3"/>')
    o.append(txt(cx, cy + 52, "112 °م", cls="svg-lbl", size="24"))
    o.append(txt(cx, cy + 74, "سخونة — وقفة", cls="svg-sm"))
    o.append(txt(cx, cy + 106, "85–95 °م = التشغيل الطبيعي", cls="svg-sm"))
    o.append(txt(cx, cy + 126, "عداد الطابلوه تقريبي، والرقم", cls="svg-sm"))
    o.append(txt(cx, cy + 144, "الحقيقي في البيانات الحية (ECT)", cls="svg-sm"))
    rows = [
        ("الثرموستات", "الخرطوم العلوي بارد والمحرك سخن = قافل", "بيفتح على 82–90 °م · تسخين بطيء = فاتح دايمًا"),
        ("المروحة", "شغّل التكييف: لو المروحة اشتغلت", "والحرارة نزلت، المشكلة في تشغيل المروحة"),
        ("المضخة", "السخان بارد على السلانسيه", "= تدفق ضعيف من الطرمبة"),
        ("غازات الاحتراق", "كاشف في القربة بيتلوّن", "= وش أو جوان، مش الرادياتير"),
        ("الغطا", "1.0–1.3 بار بيرفع الغليان لـ125 °م", "غطا بايظ = سخونة على السرعة"),
    ]
    for i, (t, l1, l2) in enumerate(rows):
        y = 60 + i * 70
        o.append(txt(380, y, t, cls="svg-lbl", size="14", anchor="start"))
        o.append(txt(380, y + 22, l1, cls="svg-sm", anchor="start"))
        o.append(txt(380, y + 42, l2, cls="svg-sm", anchor="start"))
        if i < len(rows) - 1:
            o.append(f'<path d="M380 {y+52} H880" class="ln-d"/>')
    o.append('<rect x="30" y="396" width="840" height="46" rx="10" class="box-a"/>')
    o.append(txt(450, 424, "فوق 110°: اطفي التكييف، شغّل السخان على أعلى حرارة، واقف وطفّي بأمان. متفتحش الغطا قبل 30–45 دقيقة.", cls="svg-sm"))
    o.append(txt(30, 474, "السخونة ستة أسباب شائعة، وكل سبب ليه اختبار. ابدأ بالمنسوب والغطا، وبعدين الثرموستات والمروحة، وبعدين التدفق، وجوان الرأس آخر الاحتمالات مش أولها.", cls="svg-sm", anchor="start"))
    o.append('</svg>')
    return "".join(o)


# ---------- 23. check engine: from code to part ----------
def check_engine_map():
    W, H = 900, 486
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="من كود لمبة المحرك للقطعة: الأكواد وصورة اللحظة والقياس الحاسم">', defs("ce")]
    # the lamp and the two readings of it
    o.append('<circle cx="450" cy="50" r="20" fill="rgba(255,182,72,.12)" stroke="#ffb648" stroke-width="2"/>')
    o.append(txt(450, 56, "!", cls="svg-lbl", size="18"))
    o.append('<rect x="60" y="26" width="330" height="48" rx="10" class="box-w"/>')
    o.append(txt(225, 55, "ثابتة = خلل مسجّل، كمّل وانت ماشي", cls="svg-sm"))
    o.append('<rect x="510" y="26" width="330" height="48" rx="10" class="box-a"/>')
    o.append(txt(675, 55, "بتقطع = وقف بأسرع ما يمكن", cls="svg-sm"))
    o.append('<path d="M450 72 V96" class="ln-d" marker-end="url(#awce)"/>')
    # read first
    o.append('<rect x="150" y="100" width="600" height="62" rx="10" class="box-a"/>')
    o.append(txt(450, 126, "اقرأ الأول — قبل أي مسح", cls="svg-lbl", size="14"))
    o.append(txt(450, 148, "الأكواد + المعلّقة (pending) + صورة اللحظة: لفة، حمل، حرارة، سرعة", cls="svg-sm"))
    # three code families
    cols = [
        ("P0171 / P0174", "خليط فقير",
         ["LTFT موجب في السلانسيه", "وبيرجع صفر على 2500", "= تسريب هوا بعد الـMAF", "موجب في الحالتين", "= ضغط وقود أو MAF"]),
        ("P0300 – P0304", "قطع شرارة",
         ["بدّل الكويل أو البوجيه", "من أسطوانة سليمة", "لو الكود اتنقل معاهم", "= القطعة دي هي السبب"]),
        ("P0420", "كفاءة الكتالست",
         ["اقرا الحساس الخلفي", "ثابت أو متموج زي الأمامي", "= كتالست أو حساس خلفي", "قبل ما تغيّر الكتالست"]),
    ]
    for i, (code, meaning, lines) in enumerate(cols):
        x = 40 + i * 280
        o.append(f'<path d="M450 162 V180 H{x+130} V196" class="ln-d" marker-end="url(#awce)"/>')
        o.append(f'<rect x="{x}" y="200" width="260" height="184" rx="10" class="box"/>')
        o.append(f'<rect x="{x}" y="200" width="260" height="46" rx="10" class="box-a"/>')
        o.append(txt(x + 130, 222, code, cls="svg-lbl", size="13"))
        o.append(txt(x + 130, 240, meaning, cls="svg-sm"))
        for j, line in enumerate(lines):
            o.append(txt(x + 130, 272 + j * 22, line, cls="svg-sm"))
    o.append('<rect x="30" y="404" width="840" height="46" rx="10" class="box-g"/>')
    o.append(txt(450, 432, "الكود بيرجع بعد 50–100 كم لو المشكلة لسه موجودة — المسح مش إصلاح.", cls="svg-sm"))
    o.append(txt(450, 478, "اللمبة رسالة، والكود عنوان، والأرقام الحية هي التفاصيل. الكود لوحده نادرًا بيقولك القطعة الغلط — اللي بيقولك هو صورة اللحظة والـtrims.", cls="svg-sm"))
    o.append('</svg>')
    return "".join(o)


DIAGRAMS["overheat_gauge"] = overheat_gauge()
DIAGRAMS["check_engine_map"] = check_engine_map()

# ---------- 24. live data on the scanner screen ----------
def live_data_screen():
    W, H = 900, 470
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="شاشة البيانات الحية: ست قياسات في السلانسيه وعلى 2500 لفة والمقارنة بينهم">', defs("ld")]
    # scanner body and screen
    o.append('<rect x="30" y="24" width="540" height="400" rx="20" class="box"/>')
    o.append('<rect x="50" y="52" width="500" height="344" rx="10" fill="#070e17" stroke="rgba(120,180,255,.2)"/>')
    o.append(txt(300, 78, "بيانات حية · ست قياسات على الشاشة", cls="svg-lbl", size="13"))
    o.append('<path d="M60 92 H540" class="ln-d"/>')
    # column headers
    o.append(txt(160, 112, "القياس", cls="svg-sm"))
    o.append(txt(348, 112, "سلانسيه", cls="svg-sm"))
    o.append(txt(468, 112, "2500 لفة", cls="svg-sm"))
    o.append('<path d="M60 120 H540" class="ln-d"/>')
    rows = [
        ("حرارة السايل ECT", "88 °م", "90 °م", "ok"),
        ("هوا الداخل MAF", "1.8 جم/ث", "6.5 جم/ث", "warn"),
        ("التصحيح الطويل LTFT", "+19%", "+6%", "bad"),
        ("ضغط المنيفولد MAP", "34 ك.ب", "22 ك.ب", "ok"),
        ("حساس الأكسجين O2", "بيذبذب", "بيذبذب", "ok"),
        ("عدّاد الميسفاير", "0", "0", "ok"),
    ]
    colors = {"ok": "#cfe0f5", "warn": "#ffb648", "bad": "#ff5f56"}
    for i, (name, a, b, st) in enumerate(rows):
        y = 148 + i * 40
        o.append(txt(160, y, name, cls="svg-sm"))
        o.append(txt(348, y, a, cls="svg-sm", size="12"))
        o.append(txt(468, y, b, cls="svg-sm", size="12"))
        if st != "ok":
            o.append(f'<circle cx="530" cy="{y-4}" r="5" fill="{colors[st]}"/>')
        if i < len(rows) - 1:
            o.append(f'<path d="M60 {y+14} H540" class="ln-d"/>')
    o.append(txt(300, 380, "MAF أقل من 2 جم/ث وLTFT موجب 19% = هوا بيدخل مش متقاس", cls="svg-sm"))
    # the method on the right
    o.append('<rect x="596" y="24" width="274" height="96" rx="10" class="box-a"/>')
    o.append(txt(733, 52, "قارن نفس القياس في الحالتين", cls="svg-lbl", size="12"))
    o.append(txt(733, 76, "السلانسيه بيوريك التسريبات", cls="svg-sm"))
    o.append(txt(733, 96, "والتحميل بيوريك ضغط الوقود والتدفق", cls="svg-sm"))
    o.append('<rect x="596" y="136" width="274" height="96" rx="10" class="box-w"/>')
    o.append(txt(733, 164, "الفرق في السلانسيه بس", cls="svg-lbl", size="12"))
    o.append(txt(733, 188, "= تسريب هوا بعد الـMAF", cls="svg-sm"))
    o.append(txt(733, 208, "والرشّ على مسار السحب بيأكده", cls="svg-sm"))
    o.append('<rect x="596" y="248" width="274" height="96" rx="10" class="box"/>')
    o.append(txt(733, 276, "الفرق في الحالتين", cls="svg-lbl", size="12"))
    o.append(txt(733, 300, "= ضغط وقود أو قراءة MAF", cls="svg-sm"))
    o.append(txt(733, 320, "قيس الضغط على الريل قبل أي تغيير", cls="svg-sm"))
    o.append(txt(450, 438, "البيانات الحية مش أرقام تتفرج عليها: ست قياسات بس، وكل واحد بيتقارن بمداه المرجعي", cls="svg-sm"))
    o.append(txt(450, 456, "وبنفس القياس في حالة تانية — والفرق بين السلانسيه والتحميل هو اللي بيقول المشكلة فين", cls="svg-sm"))
    o.append('</svg>')
    return "".join(o)


DIAGRAMS["live_data_screen"] = live_data_screen()

# ---------- 25. anatomy of a DTC ----------
def dtc_anatomy():
    W, H = 900, 470
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="تشريح كود العطل: الحرف والنظام ورقم السلندر، وحالات الكود، وصورة اللحظة">', defs("dt")]
    # the code itself
    o.append('<rect x="300" y="34" width="300" height="66" rx="10" fill="#070e17" stroke="rgba(25,198,255,.5)"/>')
    for i, ch in enumerate("P0301"):
        o.append(txt(330 + i * 60, 78, ch, cls="svg-lbl", size="34"))
    # three callouts
    parts = [("P", "مجموعة نقل الحركة", "C هيكل · B بودي · U شبكة"), ("03", "نظام الإشعال", "ميسفاير في السلندر"), ("01", "رقم السلندر", "السلندر واحد بالظبط")]
    xs = [330, 420, 540]
    for i, (code, t1, t2) in enumerate(parts):
        x = 40 + i * 280
        o.append(f'<path d="M{xs[i]} 100 V118 H{x+130} V132" class="ln-d" marker-end="url(#awdt)"/>')
        o.append(f'<rect x="{x}" y="136" width="260" height="76" rx="10" class="box"/>')
        o.append(txt(x + 130, 160, code + " = " + t1, cls="svg-lbl", size="12"))
        o.append(txt(x + 130, 184, t2, cls="svg-sm"))
    # states of the code
    o.append(txt(165, 242, "حالة الكود", cls="svg-lbl", size="12"))
    states = [("Pending", "ظهر مرة واحدة، لسه مش مؤكد", "box"), ("Confirmed", "اتأكد بعد دورتين قيادة", "box-w"), ("Permanent", "بيفضل لحد الإصلاح", "box-a")]
    for i, (name, note, cls) in enumerate(states):
        x = 30 + i * 290
        o.append(f'<rect x="{x}" y="252" width="270" height="62" rx="10" class="{cls}"/>')
        o.append(txt(x + 135, 276, name, cls="svg-lbl", size="12"))
        o.append(txt(x + 135, 298, note, cls="svg-sm"))
        if i < 2:
            o.append(f'<path d="M{x+272} 283 H{x+288}" class="ln-a" stroke-width="2" marker-end="url(#ardt)"/>')
    # freeze frame
    o.append('<rect x="30" y="330" width="840" height="72" rx="10" class="box-g"/>')
    o.append(txt(450, 356, "صورة اللحظة (Freeze Frame) أهم من الكود نفسه", cls="svg-lbl", size="12"))
    o.append(txt(450, 382, "2400 لفة · حمل 45% · حرارة 88 °م · سرعة 60 كم/س — الظروف اللي ظهر فيها العطل", cls="svg-sm"))
    o.append(txt(450, 430, "الحرف بيقول النظام، والأرقام بتقول الجزء، وحالة الكود بتقول هو مؤكد ولا لسه — والقطعة بتتحدد بالقياس مش بالكود", cls="svg-sm"))
    o.append('</svg>')
    return "".join(o)


DIAGRAMS["dtc_anatomy"] = dtc_anatomy()

# ---------- 26. suspension noise: five points on a lifted car ----------
def suspension_points():
    W, H = 900, 470
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="العربية مرفوعة: خمس نقط قياس تحدد القطعة المسؤولة عن الصوت">', defs("sp")]
    # lift
    o.append('<rect x="90" y="392" width="16" height="46" rx="3" class="box"/>')
    o.append('<rect x="452" y="392" width="16" height="46" rx="3" class="box"/>')
    o.append('<rect x="70" y="382" width="418" height="12" rx="4" class="box-a"/>')
    # body
    o.append('<path d="M70 300 V250 Q70 236 88 232 L190 226 L250 178 Q262 168 280 168 L390 168 Q406 168 416 178 L466 226 L500 234 Q512 238 512 252 V300 Z" fill="#0d1726" stroke="rgba(120,180,255,.35)" stroke-width="2"/>')
    # windows
    o.append('<path d="M262 182 L300 182 L300 222 L214 222 Z" fill="rgba(25,198,255,.12)" stroke="rgba(25,198,255,.35)"/>')
    o.append('<path d="M312 182 L384 182 Q394 182 400 190 L424 220 L312 220 Z" fill="rgba(25,198,255,.12)" stroke="rgba(25,198,255,.35)"/>')
    # wheels
    for cx in (150, 432):
        o.append(f'<circle cx="{cx}" cy="322" r="42" fill="#070e17" stroke="rgba(120,180,255,.5)" stroke-width="3"/>')
        o.append(f'<circle cx="{cx}" cy="322" r="18" fill="none" stroke="rgba(120,180,255,.35)" stroke-width="2"/>')
    # numbered points
    pts = [(150, 268, "1"), (250, 296, "2"), (196, 214, "3"), (508, 250, "4"), (432, 322, "5")]
    for x, y, n in pts:
        o.append(f'<circle cx="{x}" cy="{y}" r="15" fill="#08101b" stroke="#19c6ff" stroke-width="2.5"/>')
        o.append(txt(x, y + 5, n, cls="svg-lbl", size="14"))
    # legend
    rows = [
        ("1", "لعب رمان العجل", "حرّك العجلة 12–6 و3–9: أقل من 0.05 مم"),
        ("2", "وصلة المقص (sway link)", "مفيش حركة بالإيد — أي لعب = الوصلة"),
        ("3", "كوباية المساعد من فوق", "تشقق المطاط أو صدا في القاعدة = طرقات"),
        ("4", "الارتفاع عن الأرض يمين وشمال", "قيس من نفس النقطة: الفرق أقل من 10 مم"),
        ("5", "القرص والتيل", "انحراف أقل من 0.05 مم وتيل أكتر من 3 مم"),
    ]
    for i, (n, t1, t2) in enumerate(rows):
        y = 76 + i * 70
        o.append(f'<circle cx="596" cy="{y-4}" r="13" fill="#08101b" stroke="#19c6ff" stroke-width="2"/>')
        o.append(txt(596, y + 1, n, cls="svg-lbl", size="12"))
        o.append(txt(745, y - 2, t1, cls="svg-lbl", size="12"))
        o.append(txt(745, y + 20, t2, cls="svg-sm"))
    o.append('<rect x="30" y="410" width="840" height="42" rx="10" class="box-g"/>')
    o.append(txt(450, 436, "العجلة في إيدك والعتلة تحت كل وصلة: القطعة اللي بتتحرك زيادة هي المتهمة، مش الصوت.", cls="svg-sm"))
    o.append('</svg>')
    return "".join(o)


DIAGRAMS["suspension_points"] = suspension_points()

# ---------- 27. AC pressures in four quadrants ----------
def ac_pressures():
    W, H = 900, 470
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="ضغوط التكييف الأربعة: الواطي والعالي وأربع حالات وسبب كل حالة">', defs("ac")]
    # axes
    o.append('<path d="M380 62 V352" stroke="rgba(120,180,255,.45)" stroke-width="2"/>')
    o.append('<path d="M120 212 H640" stroke="rgba(120,180,255,.45)" stroke-width="2"/>')
    o.append('<path d="M380 62 V48" class="ln-d" marker-end="url(#awac)"/>')
    o.append('<path d="M120 212 H108" class="ln-d" marker-end="url(#awac)"/>')
    quads = [
        (128, 68, "الواطي واطي · العالي واطي", "نقص فريون", "ابحث عن التسريب قبل أي شحن", "box-g"),
        (388, 68, "الواطي عالي · العالي عالي", "شحن زيادة أو مكثف مسدود", "أو مروحة ضعيفة — اغسل المكثف الأول", "box-w"),
        (128, 224, "الواطي واطي · العالي عالي", "صمام التمدد أو المجفف مسدود", "الدايرة بتضغط ومش بتعدّي", "box-a"),
        (388, 224, "الضغوط بتتحرك والكمبروسر بيفصل", "حساس الضغط بيفصل على الحماية", "اقرا الضغط الحقيقي مش الكهربائي", "box"),
    ]
    for x, y, t1, t2, t3, cls in quads:
        o.append(f'<rect x="{x}" y="{y}" width="244" height="132" rx="10" class="{cls}"/>')
        o.append(txt(x + 122, y + 30, t1, cls="svg-sm"))
        o.append(txt(x + 122, y + 64, t2, cls="svg-lbl", size="12"))
        o.append(txt(x + 122, y + 92, t3, cls="svg-sm"))
    o.append('<rect x="650" y="62" width="228" height="150" rx="10" class="box"/>')
    o.append(txt(764, 88, "حرارة الهوا من الفتحة", cls="svg-lbl", size="12"))
    o.append(txt(764, 116, "جو 30–35° ← 4–8° من الفتحة", cls="svg-sm"))
    o.append(txt(764, 140, "جو 35–42° ← 8–12°", cls="svg-sm"))
    o.append(txt(764, 164, "فرق أقل من 8 درجات عن الجو", cls="svg-sm"))
    o.append(txt(764, 188, "= الدايرة فيها مشكلة، كمّل للضغوط", cls="svg-sm"))
    o.append('<rect x="650" y="224" width="228" height="132" rx="10" class="box-w"/>')
    o.append(txt(764, 250, "القياس الصح", cls="svg-lbl", size="12"))
    o.append(txt(764, 276, "1500 لفة · مروحة أعلى سرعة", cls="svg-sm"))
    o.append(txt(764, 298, "أبواب مفتوحة · بعد 5 دقايق", cls="svg-sm"))
    o.append(txt(764, 320, "الفريون مش بيتاكل: نقص = تسريب", cls="svg-sm"))
    o.append(txt(450, 374, "المحور الرأسي: الضغط الواطي · المحور الأفقي: الضغط العالي", cls="svg-sm"))
    o.append('<rect x="30" y="392" width="840" height="44" rx="10" class="box-g"/>')
    o.append(txt(450, 420, "الضغوط الأربعة بتقول السبب قبل أي شحن: الاتنين واطي = نقص، الاتنين عالي = حمل حراري، وواطي مع عالي = انسداد.", cls="svg-sm"))
    o.append(txt(450, 458, "الشحن من غير إصلاح بيضيع في أسبوعين، وصبغة UV أو كاشف إلكتروني بيحدد الوصلة في دقايق.", cls="svg-sm"))
    o.append('</svg>')
    return "".join(o)


DIAGRAMS["ac_pressures"] = ac_pressures()

# ---------- 28. suspension angles and tyre wear ----------
def susp_angles():
    o = ['<svg viewBox="0 0 900 420" role="img" aria-label="زوايا العجل الأربعة ووين بياكل الكاوتش" style="direction:ltr">', defs("sa")]
    cards = [(30, 52, 0), (460, 52, 1), (30, 224, 2), (460, 224, 3)]
    for x, y, i in cards:
        o.append(f'<rect x="{x}" y="{y}" width="410" height="152" rx="12" class="box"/>')
        ox, oy = x, y
        cx = ox + 262

        if i == 0:  # camber, front view
            o.append(f'<path d="M{ox+80} {oy+34} V{oy+128}" stroke="rgba(120,180,255,.3)" stroke-width="1.2" stroke-dasharray="5 5"/>')
            o.append(f'<g transform="rotate(10 {ox+80} {oy+82})"><rect x="{ox+64}" y="{oy+38}" width="32" height="88" rx="7" fill="#12202f" stroke="#19c6ff" stroke-width="1.6"/>'
                     f'<rect x="{ox+90}" y="{oy+44}" width="6" height="76" rx="2" fill="rgba(255,86,86,.85)"/></g>')
            o.append(txt(cx, oy+34, "Camber · ميل العجلة (منظر أمامي)", cls="svg-lbl", size="13"))
            o.append(txt(cx, oy+66, "الكاوتش بياكل من ناحية واحدة", cls="svg-sm"))
            o.append(txt(cx, oy+92, "والدركسيون بيسحب ناحية", cls="svg-sm"))
            o.append(txt(cx, oy+122, "السبب: وصلة، رمان، أو خبطة رصيف", cls="svg-sm"))
        elif i == 1:  # toe, top view
            o.append(f'<g transform="rotate(-6 {ox+44} {oy+82})"><rect x="{ox+30}" y="{oy+40}" width="26" height="84" rx="6" fill="#12202f" stroke="#ffb648" stroke-width="1.6"/></g>')
            o.append(f'<g transform="rotate(6 {ox+132} {oy+82})"><rect x="{ox+118}" y="{oy+40}" width="26" height="84" rx="6" fill="#12202f" stroke="#ffb648" stroke-width="1.6"/></g>')
            o.append(f'<path d="M{ox+62} {oy+56} H{ox+92}" class="ln-w" marker-end="url(#awsa)"/>')
            o.append(f'<path d="M{ox+118} {oy+56} H{ox+88}" class="ln-w" marker-end="url(#awsa)"/>')
            o.append(f'<path d="M{ox+46} {oy+104} H{ox+130}" stroke="rgba(120,180,255,.28)" stroke-width="1.2" stroke-dasharray="5 5"/>')
            o.append(txt(cx, oy+34, "Toe · اتجاه العجلة (منظر من فوق)", cls="svg-lbl", size="13"))
            o.append(txt(cx, oy+66, "أكل «مسنن» على عرض الكاوتش", cls="svg-sm"))
            o.append(txt(cx, oy+92, "وثبات وحش على السرعة", cls="svg-sm"))
            o.append(txt(cx, oy+122, "ضبط زوايا بيحلها في نص ساعة", cls="svg-sm"))
        elif i == 2:  # caster, side view
            o.append(f'<circle cx="{ox+86}" cy="{oy+92}" r="24" fill="#12202f" stroke="#19c6ff" stroke-width="1.6"/>')
            o.append(f'<path d="M{ox+86} {oy+18} V{oy+120}" stroke="rgba(120,180,255,.3)" stroke-width="1.2" stroke-dasharray="5 5"/>')
            o.append(f'<path d="M{ox+70} {oy+24} L{ox+82} {oy+88}" class="ln-a" marker-end="url(#arsa)"/>')
            o.append(txt(cx, oy+34, "Caster · ميل محور التوجيه (جانبي)", cls="svg-lbl", size="13"))
            o.append(txt(cx, oy+66, "الدركسيون مش بيرجع لوحده", cls="svg-sm"))
            o.append(txt(cx, oy+92, "أو تقيل في اللف عند الركن", cls="svg-sm"))
            o.append(txt(cx, oy+122, "السبب: تيل الدركسيون أو الطرمبة", cls="svg-sm"))
        else:  # thrust angle, top view
            o.append(f'<rect x="{ox+46}" y="{oy+30}" width="80" height="100" rx="10" fill="#0b1522" stroke="rgba(120,180,255,.35)" stroke-width="1.4"/>')
            o.append(f'<path d="M{ox+86} {oy+36} V{oy+124}" stroke="rgba(120,180,255,.25)" stroke-width="1.2" stroke-dasharray="4 4"/>')
            o.append(f'<path d="M{ox+44} {oy+118} L{ox+130} {oy+102}" stroke="rgba(255,86,86,.9)" stroke-width="3" stroke-linecap="round"/>')
            o.append(txt(cx, oy+34, "Thrust angle · اتجاه المحور الخلفي", cls="svg-lbl", size="13"))
            o.append(txt(cx, oy+66, "العربية ماشية «بالعرض»", cls="svg-sm"))
            o.append(txt(cx, oy+92, "والدركسيون مايل وهي على المستقيم", cls="svg-sm"))
            o.append(txt(cx, oy+122, "السبب: خبطة في المحور الخلفي أو الشاسيه", cls="svg-sm"))

    o.append('<rect x="30" y="386" width="840" height="30" rx="8" class="box-g"/>')
    o.append(txt(450, 406, "الضبط بعد التأكد إن مفيش بوش في الوصلات — ضبط زوايا على وصلة مخلوعة فلوس على الأرض.", cls="svg-sm"))
    o.append('</svg>')
    return "".join(o)


DIAGRAMS["susp_angles"] = susp_angles()

# ---------- 29. which scanner do you actually need ----------
def scanner_choice():
    o = ['<svg viewBox="0 0 900 420" role="img" aria-label="إمتى القارئ الرخيص كفاية وإمتى تحتاج جهاز أكبر" style="direction:ltr">', defs("sc")]
    rows = [
        (30, "لمبة المحرك منوّرة والعربية بتشتغل؟",
             "قارئ OBD2 بسيط كفاية", "الكود + freeze frame + trims — 70% من مشاكل المحرك", "box-g"),
        (130, "العرض في ABS أو إيرباج أو تكييف أو عدادات؟",
             "محتاج جهاز يقرا الوحدة نفسها", "القارئ الرخيص مش هيشوف الوحدة أصلًا", "box-w"),
        (230, "هتعمل coding أو برمجة مفاتيح أو معايرة؟",
             "جهاز احترافي أو جهاز وكيل", "وده اللي بيتدفع فيه فلوس — مش للقراءة", "box-a"),
    ]
    for y, q, res, why, cls in rows:
        o.append(f'<rect x="470" y="{y}" width="400" height="76" rx="12" class="box"/>')
        o.append(txt(670, y + 30, q, cls="svg-lbl", size="12"))
        o.append(txt(450, y + 24, "لو آه", cls="svg-sm"))
        o.append(f'<path d="M462 {y+38} H438" class="ln" stroke="#19c6ff" stroke-width="2" marker-end="url(#arsc)"/>')
        o.append(f'<rect x="30" y="{y}" width="400" height="76" rx="12" class="{cls}"/>')
        o.append(txt(230, y + 30, res, cls="svg-lbl", size="12.5"))
        o.append(txt(230, y + 56, why, cls="svg-sm"))

    o.append('<rect x="30" y="330" width="400" height="76" rx="12" class="box"/>')
    o.append(txt(230, 358, "الأرقام بتتغير بشكل غير منطقي؟", cls="svg-lbl", size="12"))
    o.append(txt(230, 384, "شك في الجهاز المقلد (ELM327) قبل العربية", cls="svg-sm"))
    o.append('<rect x="470" y="330" width="400" height="76" rx="12" class="box-g"/>')
    o.append(txt(670, 358, "الجهاز بيديك أرقام، مش سبب", cls="svg-lbl", size="12"))
    o.append(txt(670, 384, "نفس الكود + فيزياء مختلفة = سبب مختلف", cls="svg-sm"))
    o.append('</svg>')
    return "".join(o)


DIAGRAMS["scanner_choice"] = scanner_choice()

# ---------- 30. coding versus adaptation ----------
def coding_vs_adaptation():
    o = ['<svg viewBox="0 0 900 400" role="img" aria-label="الفرق بين الكودنج والتكيف وأدوات الأمان" style="direction:ltr">', defs("ca")]
    o.append('<rect x="470" y="34" width="400" height="216" rx="14" class="box-a"/>')
    o.append(txt(670, 66, "الكودنج · بتكتب إعداد", cls="svg-lbl", size="14"))
    o.append(txt(670, 92, "بتغيّر قيمة ثابتة في الموديول", cls="svg-sm"))
    chips_r = ["كود البخاخ", "نوع البطارية", "حجم الإطار", "تفعيل خاصية"]
    for k, t in enumerate(chips_r):
        cx = 670 + (95 if k % 2 else -95)
        cy = 128 + (56 if k > 1 else 0)
        o.append(f'<rect x="{cx-85}" y="{cy-22}" width="170" height="44" rx="9" class="box"/>')
        o.append(txt(cx, cy + 4, t, cls="svg-sm", size="11"))
    o.append(txt(670, 234, "كتابة رقم غلط = موديول مش بيتصلح بفك وتركيب", cls="svg-sm"))

    o.append('<rect x="30" y="34" width="400" height="216" rx="14" class="box-g"/>')
    o.append(txt(230, 66, "التكيف · بتخلّيه يتعلم من جديد", cls="svg-lbl", size="14"))
    o.append(txt(230, 92, "بتمسح القيم اللي الكمبيوتر اتعلمها", cls="svg-sm"))
    chips_l = ["تعليم الخانق", "ناقل الحركة", "حساس الكرنك", "قيم الخليط"]
    for k, t in enumerate(chips_l):
        cx = 230 + (95 if k % 2 else -95)
        cy = 128 + (56 if k > 1 else 0)
        o.append(f'<rect x="{cx-85}" y="{cy-22}" width="170" height="44" rx="9" class="box"/>')
        o.append(txt(cx, cy + 4, t, cls="svg-sm", size="11"))
    o.append(txt(230, 234, "التعليم بيمشي بالعربية، مش على السلانسيه بس", cls="svg-sm"))

    o.append('<path d="M450 262 V286" class="ln-d" marker-end="url(#arca)"/>')
    rules = [("بطارية مشحونة", "وشاحن مثبت وقت الكتابة"),
             ("نسخة احتياطية", "قبل أي كتابة لو الجهاز بيدعم"),
             ("سجّل القديم", "الرقم اللي هتكتبه مش هيرجع لوحده")]
    for k, (t1, t2) in enumerate(rules):
        x = 30 + k * 288
        o.append(f'<rect x="{x}" y="292" width="270" height="70" rx="12" class="box-w"/>')
        o.append(txt(x + 135, 318, t1, cls="svg-lbl", size="12"))
        o.append(txt(x + 135, 342, t2, cls="svg-sm"))
    o.append('</svg>')
    return "".join(o)


DIAGRAMS["coding_vs_adaptation"] = coding_vs_adaptation()

# ---------- 31. remap: what changes and what it costs ----------
def remap_limits():
    o = ['<svg viewBox="0 0 900 420" role="img" aria-label="الفرق بين ريماپ محترم وريماپ بيبيع مخاطرة، ومقياس حرارة العادم" style="direction:ltr">', defs("rm")]
    o.append('<rect x="470" y="34" width="400" height="222" rx="14" class="box-g"/>')
    o.append(txt(670, 64, "ريماپ محترم", cls="svg-lbl", size="14"))
    for k, t in enumerate(["يعدل الوقود والتوقيت وضغط التيربو",
                           "الحمايات شغالة زي ما هي",
                           "قياس EGT والعزم تحت الحمل",
                           "15–25% زيادة على تيربو صغير"]):
        o.append(txt(670, 96 + k * 30, t, cls="svg-sm", size="11"))
    o.append(txt(670, 232, "وبيوقف عند حد التيربو والوقود", cls="svg-sm"))

    o.append('<rect x="30" y="34" width="400" height="222" rx="14" class="box-w"/>')
    o.append(txt(230, 64, "ريماپ بيبيع مخاطرة", cls="svg-lbl", size="14"))
    for k, t in enumerate(["يقفل الحمايات عشان رقم الداينو",
                           "يرفع الضغط من غير قياس حرارة",
                           "أرقام على الداينو بس، مش على الطريق",
                           "عمر الموتور هو التمن"]):
        o.append(txt(230, 96 + k * 30, t, cls="svg-sm", size="11"))
    o.append(txt(230, 232, "وأول اللي بيتأثر: التيربو والصمامات", cls="svg-sm"))

    # EGT scale
    o.append(txt(450, 286, "حرارة العادم عند مدخل التيربو (EGT)", cls="svg-lbl", size="12"))
    o.append('<rect x="60" y="300" width="669" height="16" rx="8" fill="rgba(53,217,155,.45)"/>')
    o.append('<rect x="729" y="300" width="111" height="16" rx="8" fill="rgba(255,86,86,.55)"/>')
    for v, x in [(300, 60), (400, 172), (600, 395), (800, 618), (900, 729), (1000, 840)]:
        o.append(f'<path d="M{x} 300 V318" stroke="rgba(120,180,255,.5)" stroke-width="1"/>')
        o.append(txt(x, 336, str(v), cls="svg-sm", size="9.5"))
    o.append('<path d="M729 292 V284" stroke="#ff5656" stroke-width="2"/>')
    o.append(txt(729, 278, "الحد الآمن", cls="svg-sm", size="10"))

    o.append('<rect x="30" y="360" width="840" height="44" rx="10" class="box"/>')
    o.append(txt(450, 380, "على محرك غير تيربو الريماپ بيجيب 3–8% بس — وأغلب اللي بيحسّه السواق بيبقى من حساس الدوس والفتيس مش قدرة زيادة.", cls="svg-sm"))
    o.append(txt(450, 398, "وأي ريماپ بيخرج العربية من ضمان المصنع.", cls="svg-sm"))
    o.append('</svg>')
    return "".join(o)


DIAGRAMS["remap_limits"] = remap_limits()

# ---------- 32. transmission: fluid condition and diagnosis order ----------
def trans_fluid_order():
    o = ['<svg viewBox="0 0 900 420" role="img" aria-label="حالة سائل الفتيس وترتيب التشخيص قبل الفك" style="direction:ltr">', defs("tf")]
    o.append(txt(450, 34, "لون السائل بيقول حاجة قبل ما تفك أي حاجة", cls="svg-lbl", size="13"))
    sw = [("#c0392b", "أحمر شفاف", "سليم"),
          ("#8a5a2b", "بني فاتح", "عمر متقدم — غيّره"),
          ("#452812", "بني غامق", "حرارة أو كلتشات"),
          ("#101318", "أسود برايش", "تلف ميكانيكي"),
          ("#d18a9e", "وردي/حليبي", "ماء من الردياتير")]
    for k, (col, t1, t2) in enumerate(sw):
        x = 60 + k * 160
        o.append(f'<rect x="{x}" y="52" width="40" height="64" rx="8" fill="{col}" stroke="rgba(255,255,255,.25)" stroke-width="1.2"/>')
        if k == 3:
            for dx, dy in [(8, 12), (22, 26), (12, 44), (26, 52), (18, 8)]:
                o.append(f'<circle cx="{x+dx}" cy="{52+dy}" r="2" fill="rgba(200,210,225,.75)"/>')
        o.append(txt(x + 20, 138, t1, cls="svg-sm", size="10.5"))
        o.append(txt(x + 20, 158, t2, cls="svg-sm", size="9.5"))

    steps = [("١ · السائل والحرارة", "لون ومستوى وحرارة التشغيل"),
             ("٢ · ضغط الخط", "سلانسيه وحمل — قارنه بجدول الموديل"),
             ("٣ · الأكواد والبرمجة", "اقرا أكواد الفتيس قبل أي حكم"),
             ("٤ · الفك آخر حاجة", "بعد التلاتة دول بس")]
    for k, (t1, t2) in enumerate(steps):
        x = 30 + k * 212
        o.append(f'<rect x="{x}" y="196" width="186" height="86" rx="12" class="box"/>')
        o.append(txt(x + 93, 226, t1, cls="svg-lbl", size="12"))
        o.append(txt(x + 93, 254, t2, cls="svg-sm", size="10"))
        if k < 3:
            o.append(f'<path d="M{x+190} 239 H{x+210}" class="ln" stroke="#19c6ff" stroke-width="2" marker-end="url(#artf)"/>')

    o.append('<rect x="30" y="302" width="840" height="44" rx="10" class="box-w"/>')
    o.append(txt(450, 330, "زيت محروق جدًا + زحلقة: تغيير الزيت لوحده بيزوّد الزحلقة، لأنه بيكشف الكلتشات التالفة. التغيير جزء من الإصلاح، مش بديل عنه.", cls="svg-sm"))
    o.append('<rect x="30" y="356" width="840" height="44" rx="10" class="box-g"/>')
    o.append(txt(450, 384, "الضغط هو الحقيقة: كل اللي الفتيس بيعمله بيتنفذ بضغط زيت. ضغط أقل من المطلوب = زحلقة مهما غيّرت قطع.", cls="svg-sm"))
    o.append('</svg>')
    return "".join(o)


DIAGRAMS["trans_fluid_order"] = trans_fluid_order()

# ---------- 33. oil leak: read from top down ----------
def oil_leak_map():
    o = ['<svg viewBox="0 0 900 420" role="img" aria-label="أماكن تسريب الزيت على المحرك من فوق لتحت" style="direction:ltr">', defs("ol")]
    o.append(txt(370, 34, "أعلى نقطة مبلولة هي المصدر — اقرا من فوق لتحت", cls="svg-lbl", size="13"))

    o.append('<rect x="180" y="96" width="380" height="200" rx="10" fill="#0d1726" stroke="rgba(120,180,255,.35)" stroke-width="1.4"/>')
    o.append('<rect x="204" y="66" width="332" height="30" rx="7" fill="rgba(25,198,255,.12)" stroke="rgba(25,198,255,.5)" stroke-width="1.3"/>')
    for k in range(3):
        o.append(f'<path d="M{244 + k*90} 70 V92" stroke="rgba(120,180,255,.35)" stroke-width="1.2"/>')
    o.append('<path d="M204 296 H536 L506 340 H234 Z" fill="rgba(255,182,72,.1)" stroke="rgba(255,182,72,.45)" stroke-width="1.3"/>')
    o.append('<circle cx="166" cy="250" r="24" fill="#0b1522" stroke="#19c6ff" stroke-width="1.4"/>')
    o.append('<circle cx="166" cy="250" r="9" fill="rgba(25,198,255,.25)" stroke="#19c6ff" stroke-width="1"/>')
    for cx in (280, 350, 420, 490):
        o.append(f'<path d="M{cx} 150 V250" stroke="rgba(120,180,255,.16)" stroke-width="1.2" stroke-dasharray="4 6"/>')
    o.append('<rect x="570" y="150" width="96" height="150" rx="8" fill="#0b1522" stroke="rgba(120,180,255,.35)" stroke-width="1.3"/>')
    o.append(txt(618, 230, "الفتيس", cls="svg-sm", size="10"))

    pts = [(240, 96, "1"), (500, 80, "2"), (198, 200, "3"), (560, 236, "4"), (300, 318, "5"), (486, 330, "6")]
    for x, y, n in pts:
        o.append(f'<circle cx="{x}" cy="{y}" r="12" fill="#19c6ff" stroke="#061019" stroke-width="1.5"/>')
        o.append(f'<text x="{x}" y="{y+4}" text-anchor="middle" font-size="11" font-weight="700" fill="#061019">{n}</text>')

    o.append('<rect x="690" y="60" width="200" height="286" rx="12" class="box"/>')
    leg = [("1", "غطاء الصمامات"), ("2", "PCV وخرطوم التهوية"), ("3", "السيل الأمامي (كرنك)"),
           ("4", "السيل الخلفي"), ("5", "جوان حوض الزيت"), ("6", "فلتر الزيت والطبة")]
    for k, (n, t) in enumerate(leg):
        y = 92 + k * 38
        o.append(f'<circle cx="862" cy="{y-4}" r="10" fill="rgba(25,198,255,.18)" stroke="rgba(25,198,255,.6)" stroke-width="1"/>')
        o.append(f'<text x="862" y="{y}" text-anchor="middle" font-size="10" font-weight="700" fill="#9fd8ff">{n}</text>')
        o.append(txt(840, y, t, cls="svg-sm", size="10.5", anchor="end"))
    o.append(txt(790, 330, "الخلفي أغلى إصلاح: بيفك الفتيس", cls="svg-sm", size="9.5"))

    o.append('<rect x="30" y="362" width="840" height="46" rx="10" class="box-g"/>')
    o.append(txt(450, 382, "نظّف وجفّف → شغّل 10 دقايق واقف → امشي 5 كم وارجع → اقرا من تحت بضوء قوي.", cls="svg-sm"))
    o.append(txt(450, 400, "نقطة كل يوم = راقب · نقطة كل ساعة = صلّح · وافحص PCV وضغط الكارتير قبل أي جوان جديد.", cls="svg-sm"))
    o.append('</svg>')
    return "".join(o)


DIAGRAMS["oil_leak_map"] = oil_leak_map()

# ---------- 34. piston to crank: the moving chain ----------
def piston_chain():
    o = ['<svg viewBox="0 0 900 400" role="img" aria-label="من ضغط الاحتراق لحد الكرنك والمجموعات الثلاثة للمحرك" style="direction:ltr">', defs("pc")]
    # cylinder
    o.append('<path d="M170 60 V250 M290 60 V250" stroke="rgba(120,180,255,.55)" stroke-width="3" fill="none"/>')
    o.append('<path d="M164 60 H296" stroke="rgba(120,180,255,.55)" stroke-width="3"/>')
    o.append('<rect x="178" y="118" width="104" height="52" rx="5" fill="#12202f" stroke="#19c6ff" stroke-width="1.6"/>')
    o.append('<path d="M178 128 H282 M178 138 H282" stroke="rgba(25,198,255,.5)" stroke-width="1.2"/>')
    # pressure arrows
    o.append('<path d="M230 74 V110" class="ln-w" stroke="#ffb648" stroke-width="2.5" marker-end="url(#awpc)"/>')
    o.append(txt(230, 50, "ضغط الاحتراق", cls="svg-sm", size="10.5"))
    # rod and crank
    o.append('<path d="M230 170 L328 268" stroke="#9fd8ff" stroke-width="7" stroke-linecap="round"/>')
    o.append('<circle cx="300" cy="296" r="40" fill="none" stroke="rgba(120,180,255,.45)" stroke-width="1.6" stroke-dasharray="6 5"/>')
    o.append('<circle cx="300" cy="296" r="9" fill="#19c6ff"/>')
    o.append('<path d="M262 306 A40 40 0 0 1 300 256" stroke="#19c6ff" stroke-width="2" fill="none" marker-end="url(#arpc)"/>')
    o.append(txt(372, 316, "الكرنك", cls="svg-sm", size="10.5"))
    o.append(txt(258, 232, "البيل", cls="svg-sm", size="10.5"))
    # motion hints
    o.append('<path d="M140 120 V228" class="ln-d" marker-end="url(#arpc)"/>')
    o.append('<path d="M140 228 V120" class="ln-d" marker-end="url(#arpc)"/>')
    o.append(txt(112, 170, "حركة", cls="svg-sm", size="9.5"))
    o.append(txt(112, 184, "مستقيمة", cls="svg-sm", size="9.5"))
    o.append(txt(300, 348, "حركة دورانية", cls="svg-sm", size="9.5"))

    # three groups
    groups = [("المجموعة الثابتة", "البلوك والوش", "شرخ، تآكل، مياه في الزيت", "box"),
              ("المجموعة المتحركة", "البستم، البيل، الكرنك", "طرق، استهلاك زيت، فقد ضغط", "box-a"),
              ("التوقيت والتغذية", "الكاميرا، الصمامات، الحقن", "توقيت غلط، تكاتك، خليط غلط", "box-g")]
    for k, (t1, t2, t3, cls) in enumerate(groups):
        y = 56 + k * 96
        o.append(f'<rect x="480" y="{y}" width="390" height="80" rx="12" class="{cls}"/>')
        o.append(txt(675, y + 26, t1, cls="svg-lbl", size="12.5"))
        o.append(txt(675, y + 48, t2, cls="svg-sm", size="10.5"))
        o.append(txt(675, y + 68, "علامات التلف: " + t3, cls="svg-sm", size="9.5"))

    o.append('<rect x="30" y="356" width="840" height="34" rx="9" class="box-w"/>')
    o.append(txt(450, 378, "أي خلل في أي حلقة من السلسلة دي بيبان كصوت أو استهلاك زيت أو فقد ضغط — والخلوص بيتقاس بفيّلر جيج والمحرك بارد.", cls="svg-sm"))
    o.append('</svg>')
    return "".join(o)


DIAGRAMS["piston_chain"] = piston_chain()

# ---------- 35. what an agent-level tool adds ----------
def dealer_tool_matrix():
    o = ['<svg viewBox="0 0 900 420" role="img" aria-label="مقارنة تغطية السكانر العام وأجهزة ما بعد البيع وجهاز الوكيل" style="direction:ltr">', defs("dt")]
    cols = [(700, "جهاز الوكيل"), (470, "ما بعد البيع"), (240, "سكانر عام")]
    for x, t in cols:
        o.append(txt(x, 46, t, cls="svg-lbl", size="12.5"))
    o.append('<path d="M40 60 H860" stroke="rgba(120,180,255,.22)" stroke-width="1.2"/>')

    rows = [("قراءة أكواد المحرك", 2, 2, 2),
            ("بيانات حية أساسية", 2, 2, 2),
            ("كل الوحدات: ABS وإيرباج وبودي", 0, 1, 2),
            ("معايرة: دركسيون، رادار، كاميرا", 0, 1, 2),
            ("برمجة وترميز وحدات", 0, 1, 2),
            ("تشخيص موجّه بمخطط المصنّع", 0, 0, 2)]
    for k, (label, a, b, c) in enumerate(rows):
        y = 96 + k * 42
        if k % 2 == 0:
            o.append(f'<rect x="40" y="{y-26}" width="820" height="36" rx="8" fill="rgba(120,180,255,.045)"/>')
        o.append(txt(858, y, label, cls="svg-sm", size="10.5", anchor="end"))
        for x, v in ((240, a), (470, b), (700, c)):
            if v == 2:
                o.append(f'<circle cx="{x}" cy="{y-4}" r="8" fill="rgba(53,217,155,.85)"/>')
                o.append(f'<path d="M{x-4} {y-4} l3 3 l5 -6" stroke="#04140d" stroke-width="1.8" fill="none" stroke-linecap="round"/>')
            elif v == 1:
                o.append(f'<circle cx="{x}" cy="{y-4}" r="8" fill="rgba(255,182,72,.8)"/>')
                o.append(f'<path d="M{x-4} {y-4} h8" stroke="#1a1005" stroke-width="1.8" stroke-linecap="round"/>')
            else:
                o.append(f'<circle cx="{x}" cy="{y-4}" r="8" fill="none" stroke="rgba(140,160,185,.45)" stroke-width="1.4"/>')
                o.append(f'<path d="M{x-4} {y-4} h8" stroke="rgba(140,160,185,.6)" stroke-width="1.6" stroke-linecap="round"/>')

    o.append('<rect x="40" y="352" width="820" height="52" rx="10" class="box-g"/>')
    o.append(txt(450, 374, "أخضر = بيعملها · برتقالي = بتختلف من ماركة لماركة وجهاز لجهاز · رمادي = مش متاحة.", cls="svg-sm"))
    o.append(txt(450, 394, "الميزة الحقيقية للوكيل: المخطط الرسمي والخطوات والبرمجة — مش قراءة الأكواد.", cls="svg-sm"))
    o.append('</svg>')
    return "".join(o)


DIAGRAMS["dealer_tool_matrix"] = dealer_tool_matrix()


# ================= lessons still without a drawing (2026-12-07) =================

def _b(x, y, w, h, cls="box", rx=10):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="{cls}"/>'

def _t(x, y, s, cls="svg-sm", anchor="middle", size=None, ltr=False):
    st = ' style="direction:ltr"' if ltr else ''
    sz = f' font-size="{size}"' if size else ''
    return f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}"{sz}{st}>{s}</text>'

def _arr(d, mid="n"):
    return f'<path d="{d}" class="ln-d" marker-end="url(#aw{mid})"/>'


def ohm_law():
    W, H = 900, 420
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="قانون أوم: الجهد والتيار والمقاومة، والتوالي والتوازي">', defs("oh")]
    cards = [("الجهد (فولت)", "V = I × R"), ("التيار (أمبير)", "I = V ÷ R"), ("المقاومة (أوم)", "R = V ÷ I")]
    for i, (lab, f) in enumerate(cards):
        x = 30 + i * 290
        o.append(_b(x, 30, 260, 100, "box"))
        o.append(_t(x + 130, 62, lab, "svg-sm"))
        o.append(_t(x + 130, 105, f, "svg-lbl", size=22, ltr=True))
    o.append(_b(30, 160, 400, 170, "box"))
    o.append(_t(230, 190, "توالي: المقاومة بتتجمع", "svg-lbl"))
    o.append(f'<path d="M70 265 H130 M130 265 H190" class="ln-d"/>')
    o.append(_b(60, 240, 60, 50, "box-a"))
    o.append(_t(90, 270, "12.6V", "svg-sm", ltr=True))
    o.append(_b(190, 250, 60, 30, "box"))
    o.append(_t(220, 271, "R1", "svg-sm", ltr=True))
    o.append(f'<path d="M250 265 H300" class="ln-d"/>')
    o.append(_b(300, 250, 60, 30, "box"))
    o.append(_t(330, 271, "R2", "svg-sm", ltr=True))
    o.append(f'<path d="M360 265 H390 V310 H90 V290" class="ln-d"/>')
    o.append(_t(230, 322, "توالي: المقاومة بتتجمع والتيار واحد في نفس المسار", "svg-sm"))
    o.append(_b(470, 160, 400, 170, "box"))
    o.append(_t(670, 190, "توازي: المقاومة بتقل", "svg-lbl"))
    o.append(_b(500, 240, 60, 50, "box-a"))
    o.append(_t(530, 270, "12.6V", "svg-sm", ltr=True))
    o.append(f'<path d="M560 265 H620 M620 220 V310" class="ln-d"/>')
    o.append(_b(620, 205, 70, 30, "box"))
    o.append(_t(655, 226, "R1", "svg-sm", ltr=True))
    o.append(_b(620, 295, 70, 30, "box"))
    o.append(_t(655, 316, "R2", "svg-sm", ltr=True))
    o.append(f'<path d="M690 220 H740 V310 H690 M740 265 H770" class="ln-d"/>')
    o.append(_t(670, 348, "توازي: المقاومة بتقل وكل مسار بياخد تياره", "svg-sm"))
    o.append(_b(30, 355, 840, 46, "box-g"))
    o.append(_t(450, 384, "مثال: بطارية 12.6 فولت ولمبة 3 أوم تعطي تيار 4.2 أمبير. زوّد المقاومة والتيار بيقل.", "svg-sm"))
    o.append('</svg>')
    return "".join(o)


def six_steps():
    W, H = 900, 380
    steps = [("١", "اسمع الشكوى", "إمتى بتحصل، وبعد إيه، ومن إمتى"),
             ("٢", "افهم المنظومة", "إيه اللي لازم يحصل عشان الحاجة تشتغل"),
             ("٣", "اقرا الأكواد والبيانات", "الكود عنوان، والـfreeze frame تفاصيل"),
             ("٤", "اختار القياس الحاسم", "قياس واحد يفرّق بين احتمالين"),
             ("٥", "قيس وقارن", "القراية مقابل المدى، مش مقابل إحساسك"),
             ("٦", "أصلح وأكّد", "صلّح السبب، وبعدين أعِد نفس القياس")]
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="منهج التشخيص في ست خطوات">', defs("ss")]
    for i, (n, name, sub) in enumerate(steps):
        col, row = i % 3, i // 3
        x = 20 + col * 295
        y = 30 + row * 150
        o.append(_b(x, y, 270, 110, "box"))
        o.append(_b(x, y, 46, 110, "box-a", 10))
        o.append(_t(x + 23, y + 68, n, "svg-lbl", size=24))
        o.append(_t(x + 158, y + 45, name, "svg-lbl", size=15))
        o.append(_t(x + 158, y + 78, sub, "svg-sm"))
        if col < 2:
            o.append(_arr(f"M{x+272} {y+55} H{x+290}", "ss"))
    o.append(_arr("M740 145 V170 H155 V196", "ss"))
    o.append(_b(20, 300, 860, 50, "box-g"))
    o.append(_t(450, 331, "القاعدة: كل خطوة بتضيّق الاحتمالات. تغيير قطعة قبل القياس مش تشخيص — ده تخمين بفلوس.", "svg-sm"))
    o.append('</svg>')
    return "".join(o)


def misfire_swap():
    W, H = 900, 400
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="خطوات عزل الميسفاير بتبديل الكويل والبخاخ">', defs("ms")]
    o.append(_b(300, 20, 300, 56, "box-a"))
    o.append(_t(450, 55, "P0302 — ميسفاير أسطوانة 2", "svg-lbl", size=15))
    o.append(_arr("M450 76 V110", "ms"))
    o.append(_b(280, 112, 340, 56, "box"))
    o.append(_t(450, 146, "بدّل الكويل مع أسطوانة سليمة", "svg-lbl", size=14))
    o.append(_arr("M450 168 V200", "ms"))
    o.append(_b(330, 202, 240, 46, "box-w"))
    o.append(_t(450, 231, "الكود اتنقل مع الكويل؟", "svg-sm"))
    o.append(_arr("M370 248 V270 H180 V300", "ms"))
    o.append(_arr("M530 248 V270 H720 V300", "ms"))
    o.append(_b(40, 302, 280, 56, "box-g"))
    o.append(_t(180, 326, "أيوه — الكويل هو السبب", "svg-lbl", size=14))
    o.append(_t(180, 348, "غيّر الكويل ورجّع البوجيه", "svg-sm"))
    o.append(_b(560, 302, 320, 56, "box"))
    o.append(_t(720, 326, "لأ — بدّل البخاخ بنفس الطريقة", "svg-lbl", size=14))
    o.append(_t(720, 348, "اتنقل؟ البخاخ · متقلش؟ ضغط أو ميكانيكا", "svg-sm"))
    o.append('</svg>')
    return "".join(o)


def scope_anatomy():
    W, H = 900, 380
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="قراءة الموجة على الأوسيلوسكوب: فولت لكل قسم، زمن لكل قسم، والدور">', defs("sa")]
    o.append(_b(20, 20, 620, 250, "box", 12))
    for i in range(1, 10):
        x = 20 + i * 62
        o.append(f'<path d="M{x} 20 V270" stroke="rgba(55,214,176,.14)" stroke-width="1"/>')
    for j in range(1, 5):
        y = 20 + j * 50
        o.append(f'<path d="M20 {y} H640" stroke="rgba(55,214,176,.14)" stroke-width="1"/>')
    pts = []
    x = 30
    for cyc in range(3):
        pts += [(x, 220), (x + 18, 220), (x + 18, 60), (x + 40, 60), (x + 40, 220)]
        x += 60
        pts += [(x, 220), (x + 6, 220), (x + 6, 34), (x + 12, 34), (x + 12, 220)]
        x += 60
    o.append('<polyline fill="none" stroke="#ffd166" stroke-width="2.4" points="' + " ".join(f"{a},{b}" for a, b in pts) + '"/>')
    o.append(_t(90, 250, "dwell: الكويل متأرض", "svg-sm", anchor="start"))
    o.append(_t(300, 40, "ساكنة", "svg-sm", anchor="start"))
    o.append(_t(640, 40, "V/div", "svg-sm", anchor="end", ltr=True))
    o.append(_t(640, 300, "time/div", "svg-sm", anchor="end", ltr=True))
    notes = [("الفولت لكل قسم", "بيرفع أو بيوطّي الموجة على الشاشة — مش بيغيّرها"),
             ("الزمن لكل قسم", "بيوسّع النبضة أو بيضغطها عشان تشوف تفاصيلها"),
             ("الدور (trigger)", "بيثبّت الموجة عشان تبان واقفة مش بتجري"),
             ("القاعدة المستقرة", "شكل الموجة ثابت = دايرة سليمة · الشكل بيرقص = عيب")]
    for i, (h, s) in enumerate(notes):
        y = 30 + i * 90
        o.append(_b(660, y, 220, 76, "box"))
        o.append(_t(770, y + 30, h, "svg-lbl", size=13))
        o.append(_t(770, y + 56, s, "svg-sm"))
    o.append(_b(20, 320, 860, 46, "box-g"))
    o.append(_t(450, 349, "الأفوميتر بيقولك متوسط، والأوسيلوسكوب بيقولك الشكل. النبضة الغايبة والقصيرة بتفرّق بين عطل كهربي وعطل ميكانيكي.", "svg-sm"))
    o.append('</svg>')
    return "".join(o)


def torque_zones():
    W, H = 900, 330
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="مناطق عزم الربط: مشدود ناقص، العزم الصح، وزيادة بتكسر المسمار">', defs("tz")]
    zones = [(40, 250, "rgba(90,140,200,.25)", "مش مشدود كفاية", "بيفك بالاهتزاز ويسيّب تسريب"),
             (290, 300, "rgba(53,217,155,.25)", "العزم الصح", "المسمار بيشد لطوله المرن ويثبت"),
             (590, 270, "rgba(200,80,80,.28)", "زيادة عن اللازم", "المسمار بيستطيل ويقطم — أو الصامولة بتقشّر")]
    for x, w, fill, name, note in zones:
        o.append(f'<rect x="{x}" y="120" width="{w}" height="52" rx="10" fill="{fill}" stroke="#1b2a3d"/>')
        o.append(_t(x + w / 2, 152, name, "svg-lbl", size=14))
        o.append(_t(x + w / 2, 200, note, "svg-sm"))
    o.append(_t(450, 90, "عزم الربط = قوة × مسافة (نيوتن متر)", "svg-lbl", size=16))
    o.append(f'<path d="M40 172 H860" class="ln-d"/>')
    o.append(_b(40, 225, 860, 46, "box"))
    o.append(_t(450, 254, "المفتاح الديناميكي بيطقطق لما يوصل للرقم: الطقطقة إشارة توقف. والرقم من كتالوج العربية مش من الإحساس.", "svg-sm"))
    o.append(_b(40, 278, 860, 40, "box-g"))
    o.append(_t(450, 304, "بعد كل استخدام فك ضغط السوستة — المفتاح المخزّن مشدود بيفقد دقته.", "svg-sm"))
    o.append('</svg>')
    return "".join(o)


def lift_points():
    W, H = 900, 360
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="نقاط الرفع الأربعة والفرق بين الكوريك والستاند">', defs("lp")]
    o.append(_b(40, 50, 420, 250, "box", 22))
    o.append(_t(250, 90, "من تحت العربية", "svg-lbl", size=15))
    for (cx, cy, lab) in [(90, 120, "١"), (410, 120, "٢"), (90, 250, "٣"), (410, 250, "٤")]:
        o.append(f'<circle cx="{cx}" cy="{cy}" r="16" fill="rgba(53,217,155,.18)" stroke="#37d6b0" stroke-width="2"/>')
        o.append(_t(cx, cy + 6, lab, "svg-lbl", size=13))
    o.append(_t(250, 180, "نقاط الرفع = أطراف الشاسيه", "svg-sm"))
    o.append(_t(250, 205, "مش الصاج ولا الكارتير ولا ماسورة العادم", "svg-sm"))
    o.append(_b(500, 50, 360, 110, "box"))
    o.append(_t(680, 82, "الكوريك: للتبديل بس", "svg-lbl", size=14))
    o.append(_t(680, 110, "شغّال على نقطة واحدة — بيميل لو العربية اتحركت", "svg-sm"))
    o.append(_t(680, 138, "عمره ما يبقى بديل الستاند", "svg-sm"))
    o.append(_b(500, 190, 360, 110, "box-g"))
    o.append(_t(680, 222, "الستاند: للشغل تحت العربية", "svg-lbl", size=14))
    o.append(_t(680, 250, "اتنين على الأقل، على نقطة ثابتة، والعربية مستوية", "svg-sm"))
    o.append(_t(680, 278, "وحط عجلة احتياطية تحت الشاسيه كتأمين", "svg-sm"))
    o.append(_b(40, 312, 820, 40, "box-w"))
    o.append(_t(450, 338, "أي شغل تحت العربية بستاند — مش بالكوريك. الكوريك بيفشل فجأة من غير إنذار.", "svg-sm"))
    o.append('</svg>')
    return "".join(o)


def fluid_colors():
    W, H = 900, 300
    fluids = [("#d99a2b", "زيت المحرك", "بني غامق = وقت التغيير · لَبَني = مية في الزيت"),
              ("#c0392b", "زيت الفتيس", "أحمر فاتح سليم · بني محروق = حرارة"),
              ("#2ecc71", "مية الردياتير", "أخضر أو وردي حسب النوع — متخلطهمش"),
              ("#e8d17a", "زيت الفرامل", "أصفر فاتح · غامق = رطوبة ووقت تغيير"),
              ("#3aa0ff", "مية المساحات", "أزرق أو أصفر — مش مية حنفية")]
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="ألوان سوائل العربية ومعنى كل لون">', defs("fc")]
    for i, (col, name, note) in enumerate(fluids):
        x = 20 + i * 174
        o.append(_b(x, 30, 160, 190, "box"))
        o.append(f'<rect x="{x+16}" y="46" width="128" height="52" rx="8" fill="{col}" opacity=".85"/>')
        o.append(_t(x + 80, 128, name, "svg-lbl", size=14))
        for j, part in enumerate(note.split(" · ")):
            o.append(_t(x + 80, 158 + j * 22, part, "svg-sm"))
    o.append(_b(20, 238, 860, 44, "box-g"))
    o.append(_t(450, 266, "اللون والمستوى بيقولوا إن كان فيه خلط أو حرارة أو رطوبة — قبل ما السائل يبوّظ القطعة.", "svg-sm"))
    o.append('</svg>')
    return "".join(o)


def service_grid():
    W, H = 900, 340
    cols = ["كل 5 آلاف", "10 آلاف", "20 ألف", "40 ألف", "80 ألف"]
    rows = [("زيت المحرك والفلتر", [1, 0, 0, 0, 0]),
            ("فلتر الهوا", [0, 1, 0, 0, 0]),
            ("فلتر البنزين", [0, 0, 1, 0, 0]),
            ("البوجيهات", [0, 0, 0, 1, 0]),
            ("سير الكاتينة أو المجموعة", [0, 0, 0, 0, 1]),
            ("زيت الفتيس", [0, 0, 0, 1, 0])]
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="جدول الصيانة حسب المسافة: إيه اللي بيتغير كل كام كيلو">', defs("sg")]
    x0, step = 300, 118
    for i, c in enumerate(cols):
        o.append(_t(x0 + i * step + 59, 44, c, "svg-lbl", size=13))
    for r, (name, due) in enumerate(rows):
        y = 66 + r * 42
        o.append(f'<rect x="20" y="{y-22}" width="860" height="36" rx="8" fill="rgba(120,180,255,.045)"/>')
        o.append(_t(150, y, name, "svg-sm"))
        for i, d in enumerate(due):
            cx = x0 + i * step + 59
            if d:
                o.append(f'<circle cx="{cx}" cy="{y-6}" r="11" fill="rgba(53,217,155,.9)"/>')
                o.append(f'<path d="M{cx-5} {y-6} l3 3 l6 -7" stroke="#04140d" stroke-width="2" fill="none" stroke-linecap="round"/>')
            else:
                o.append(f'<circle cx="{cx}" cy="{y-6}" r="6" fill="none" stroke="rgba(140,160,185,.35)" stroke-width="1.4"/>')
    o.append(_b(20, 300, 860, 34, "box-g"))
    o.append(_t(450, 323, "الأرقام دي دليل عام — جدول عربيتك في الكتالوج هو الحكم، خصوصًا في الزيوت والسيور.", "svg-sm"))
    o.append('</svg>')
    return "".join(o)


for _k, _f in [("ohm_law", ohm_law), ("six_steps", six_steps), ("misfire_swap", misfire_swap),
               ("scope_anatomy", scope_anatomy), ("torque_zones", torque_zones),
               ("lift_points", lift_points), ("fluid_colors", fluid_colors),
               ("service_grid", service_grid)]:
    DIAGRAMS[_k] = _f()


def tool_kit():
    W, H = 900, 380
    buy = ["طقم مفاتيح جوز 8-19 مم", "طقم بوكسات 1/4 و3/8", "مفتاح ديناميكي 20-200 نيوتن",
           "كوريك أرضي وستاندين", "مصباح LED ومغناطيس للصواميل"]
    skip = ["مفتاح إنجليزي للشد", "بوكس مقاس غلط «بيتكّي»", "مفك رخيص بيقشّر الراس",
            "عدة بوصة لعربية متري", "كوريك العربية للشغل تحتها"]
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="العدة اللي تستحق تشتريها واللي مش محتاجها">', defs("tk")]
    for col, (title, items, cls) in enumerate([("تشتريها", buy, "box-g"), ("تتجنبها", skip, "box-w")]):
        x = 30 + col * 440
        o.append(_b(x, 30, 400, 250, "box"))
        o.append(_b(x, 30, 400, 46, cls, 10))
        o.append(_t(x + 200, 60, title, "svg-lbl", size=15))
        for i, it in enumerate(items):
            y = 100 + i * 34
            o.append(_t(x + 200, y, it, "svg-sm"))
            _c = "rgba(53,217,155,.75)" if col == 0 else "rgba(200,120,80,.85)"
            o.append(f'<circle cx="{x+20}" cy="{y-5}" r="4" fill="{_c}"/>')
    o.append(_b(30, 296, 840, 40, "box-a"))
    o.append(_t(450, 322, "أغلب العربيات فيها النظامين مع بعض: متري في المحرك والفتيس، وبوصة في أجزاء أمريكية — المفتاح الغلط بيقشّر الصامولة.", "svg-sm"))
    o.append('</svg>')
    return "".join(o)


def safety_zones():
    W, H = 900, 330
    cards = [("البطارية", "افصل السالب الأول · وشّح النظارة · ممنوع شرارة قريبة"),
             ("الوقود", "متشتغلش على دايرة بنزين مفتوحة جنب سخان أو شرارة"),
             ("الحرارة", "متفتحش غطا الردياتير وهو سخن — افتح بعد ما يبرد"),
             ("الكهربا", "افصل الكونتاكت واقطع الكهربا قبل أي فيشة أو ضفيرة"),
             ("الرفع", "ستاند مش كوريك · والعربية مستوية على أرض صلبة"),
             ("الطقم", "من غير خاتم وساعة وسلسلة · شعر طويل مرفوع")]
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="مخاطر الورشة الستة وقاعدة كل واحدة">', defs("sz")]
    for i, (name, rule) in enumerate(cards):
        col, row = i % 3, i // 3
        x = 20 + col * 295
        y = 24 + row * 130
        o.append(_b(x, y, 270, 112, "box"))
        o.append(_b(x, y, 270, 36, "box-w", 10))
        o.append(_t(x + 135, y + 25, name, "svg-lbl", size=14))
        words = rule.split(" · ")
        for j, w in enumerate(words[:2]):
            o.append(_t(x + 135, y + 66 + j * 22, w, "svg-sm"))
    o.append(_b(20, 288, 860, 34, "box-g"))
    o.append(_t(450, 311, "الحاجة اللي بتأذي قبل ما العربية تأذي: الشرارة والضغط والحرارة والوزن — مش العطل نفسه.", "svg-sm"))
    o.append('</svg>')
    return "".join(o)


def system_map():
    W, H = 900, 450
    ins = ["MAF / MAP — هوا", "حساس الكرنك — سرعة", "O2 — خليط", "حرارة المية", "طلب السواق"]
    outs = ["بخاخات — بنزين", "كويل وبوجيهات — شرارة", "ثرموستات ومراوح", "بوابة — هوا"]
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="خريطة منظومات العربية: مدخلات، كنترول، ومخرجات">', defs("sm")]
    o.append(_b(30, 30, 250, 46, "box-a"))
    o.append(_t(155, 59, "المدخلات (حساسات)", "svg-lbl", size=14))
    for i, it in enumerate(ins):
        y = 92 + i * 46
        o.append(_b(30, y, 250, 38, "box", 8))
        o.append(_t(155, y + 25, it, "svg-sm"))
        o.append(_arr(f"M282 {y+19} H350", "sm"))
    o.append(_b(352, 120, 196, 160, "box-a", 14))
    o.append(_t(450, 175, "كنترول المحرك", "svg-lbl", size=16))
    o.append(_t(450, 205, "يقرا · يقارن · يقرر", "svg-sm"))
    o.append(_t(450, 230, "كل 10-100 مللي ثانية", "svg-sm"))
    o.append(_b(620, 30, 250, 46, "box-g"))
    o.append(_t(745, 59, "المخرجات (تنفيذ)", "svg-lbl", size=14))
    for i, it in enumerate(outs):
        y = 92 + i * 46
        o.append(_b(620, y, 250, 38, "box", 8))
        o.append(_t(745, y + 25, it, "svg-sm"))
        o.append(_arr(f"M550 {170} H590 V{y+19} H618", "sm"))
    o.append(_b(30, 344, 840, 40, "box"))
    o.append(_t(450, 370, "كل منظومة ليها نفس الحلقة: حساس بيقيس، كنترول بيقرر، عضو تنفيذي بينفّذ — والعطل في أي طرف منها بيكسر الحلقة.", "svg-sm"))
    o.append(_b(30, 394, 840, 34, "box-g"))
    o.append(_t(450, 417, "الحساسات بتشتغل بجهد مرجعي 5 فولت وأرضي مشترك، فالأرضي الوحش بيخبّل أكتر من حساس واحد في نفس الوقت.", "svg-sm"))
    o.append('</svg>')
    return "".join(o)


def oil_steps():
    W, H = 900, 330
    steps = [("١", "سخّن دقيقتين", "الزيت السخن بيطلع كل الوسخ"),
             ("٢", "ارفع وأمّن بستاند", "والعربية مستوية"),
             ("٣", "فرّغ من الطبة", "وانتبه لحرارة الزيت"),
             ("٤", "غيّر الفلتر ودهّن الجوان", "العزم من الكتالوج"),
             ("٥", "عبّي وقيس بالعيار", "بين العلامتين مش فوق")]
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="خطوات تغيير الزيت والفلتر">', defs("os")]
    for i, (n, name, sub) in enumerate(steps):
        x = 20 + i * 176
        o.append(_b(x, 40, 160, 130, "box"))
        o.append(_t(x + 80, 78, n, "svg-lbl", size=22))
        o.append(_t(x + 80, 108, name, "svg-lbl", size=13))
        o.append(_t(x + 80, 138, sub, "svg-sm"))
        if i < 4:
            o.append(_arr(f"M{x+162} 105 H{x+174}", "os"))
    o.append(_b(20, 190, 420, 60, "box-w"))
    o.append(_t(230, 214, "الطبة: جوان جديد وعزم بالكتالوج", "svg-lbl", size=13))
    o.append(_t(230, 238, "زيادة الشد بتقشّر الطبة أو بتشرخ الكارتير", "svg-sm"))
    o.append(_b(460, 190, 420, 60, "box-g"))
    o.append(_t(670, 214, "الزيت الزيادة أخطر من الناقص", "svg-lbl", size=13))
    o.append(_t(670, 238, "الزيادة بتتخض وتعمل رغوة والطرمبة تسحب هوا", "svg-sm"))
    o.append(_b(20, 262, 860, 44, "box"))
    o.append(_t(450, 290, "بعد التشغيل دقيقتين: قيس تاني، وبص تحت العربية على أي تنقيط. العيار مقروء والعربية على أرض مستوية ومطفية من 5 دقايق.", "svg-sm"))
    o.append('</svg>')
    return "".join(o)


def filter_belt_check():
    W, H = 900, 400
    filters = [("فلتر الهوا", "سحب ضعيف وبنزين أكتر من غير كود"),
               ("فلتر الزيت", "بايباس بيفتح = زيت غير مفلتر بيروح للمحرك"),
               ("فلتر البنزين", "ضغط واطي تحت الحمل وتقطيع على السرعات"),
               ("فلتر التكييف", "هوا قليل وريحة — مش عطل ميكانيكي")]
    checks = [("تشققات طولية", "مطاط ناشف من الحرارة والعمر"),
              ("لمعة على السطح", "السير بيزحف — شد ناقص أو بكرة"),
              ("صوت صرير", "بكرة أو شد — مش السير نفسه دايمًا"),
              ("سير الكاتينة", "مفيش فحص بالعين: يتغير بالمدة أو المسافة")]
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="الفلاتر الأربعة والسيور: إيه اللي تفحصه وإيه اللي بيحصل لو استنيت">', defs("fb")]
    o.append(_b(20, 24, 420, 40, "box-a"))
    o.append(_t(230, 50, "الفلاتر: عَرَض من غير كود", "svg-lbl", size=14))
    for i, (n, s) in enumerate(filters):
        y = 76 + i * 62
        o.append(_b(20, y, 420, 54, "box", 8))
        o.append(_t(230, y + 23, n, "svg-lbl", size=13))
        o.append(_t(230, y + 44, s, "svg-sm"))
    o.append(_b(460, 24, 420, 40, "box-a"))
    o.append(_t(670, 50, "السيور: أربع علامات", "svg-lbl", size=14))
    for i, (n, s) in enumerate(checks):
        y = 76 + i * 62
        o.append(_b(460, y, 420, 54, "box", 8))
        o.append(_t(670, y + 23, n, "svg-lbl", size=13))
        o.append(_t(670, y + 44, s, "svg-sm"))
    o.append(_b(20, 330, 860, 56, "box-w"))
    o.append(_t(450, 356, "سير الكاتينة المقطوع بيلوي الصبابات وبيبوّظ الراس — التوفير فيه أغلى إصلاح في العربية.", "svg-sm"))
    o.append(_t(450, 378, "والفلتر المسدود مش بيدي كود: بيقلل الأداء ويزوّد الاستهلاك، وبعدها بيفضح نفسه في ضغط البنزين.", "svg-sm"))
    o.append('</svg>')
    return "".join(o)


def tyre_wear():
    W, H = 900, 400
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="أشكال تآكل الإطار ومعنى كل شكل">', defs("tw")]
    o.append(_b(20, 24, 300, 340, "box"))
    o.append(_t(170, 54, "عمق النقشة", "svg-lbl", size=14))
    o.append(f'<path d="M70 90 H270" stroke="rgba(120,180,255,.25)" stroke-width="2"/>')
    for i in range(6):
        x = 80 + i * 32
        o.append(f'<rect x="{x}" y="120" width="16" height="90" rx="4" fill="rgba(140,160,185,.5)"/>')
    o.append(_t(170, 240, "الحد القانوني 1.6 مم", "svg-lbl", size=13))
    o.append(_t(170, 266, "وبعد 3 مم أداء المية بيقل", "svg-sm"))
    o.append(_t(170, 292, "المؤشر بين النقشة بيقولك", "svg-sm"))
    o.append(_t(170, 316, "قيس بعملة أو مقياس مش بالعين", "svg-sm"))
    wears = [("تآكل في النص", "ضغط زيادة — الإطار منتفخ في النص"),
             ("تآكل على الطرفين", "ضغط ناقص — الإطار قاعد على جنبه"),
             ("تآكل على جانب واحد", "زوايا أو مقصات — محتاج ضبط زوايا"),
             ("بقع وأكل غير منتظم", "ترصيص أو بلي أو مساعد بايظ")]
    for i, (n, s) in enumerate(wears):
        y = 40 + i * 82
        o.append(_b(340, y, 540, 70, "box", 10))
        o.append(_t(610, y + 30, n, "svg-lbl", size=14))
        o.append(_t(610, y + 54, s, "svg-sm"))
    o.append(_b(20, 374, 860, 22, "box-g"))
    o.append(_t(450, 391, "شكل الأكل هو اللي يقولك السبب — مش الإطار.", "svg-sm"))
    o.append('</svg>')
    return "".join(o)


def engine_map():
    W, H = 900, 400
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="خريطة تشغيل المحرك: اللفات والحمل والمناطق">', defs("em")]
    o.append(_b(60, 40, 620, 280, "box", 12))
    o.append(f'<rect x="70" y="50" width="290" height="130" rx="10" fill="rgba(53,217,155,.16)"/>')
    o.append(_t(215, 120, "منطقة الاقتصاد", "svg-lbl", size=14))
    o.append(_t(215, 146, "حمل خفيف ولفات متوسطة", "svg-sm"))
    o.append(f'<rect x="370" y="50" width="300" height="130" rx="10" fill="rgba(255,182,72,.16)"/>')
    o.append(_t(520, 120, "منطقة القدرة", "svg-lbl", size=14))
    o.append(_t(520, 146, "حمل عالي — بنزين أكتر وحرارة أعلى", "svg-sm"))
    o.append(f'<rect x="70" y="190" width="600" height="120" rx="10" fill="rgba(90,140,200,.14)"/>')
    o.append(_t(370, 245, "الحد: لو طلبت أكتر من هنا، الكنترول بيقلل — أو بيحمي", "svg-lbl", size=13))
    o.append(_t(370, 272, "الحماية: تقليل ضغط التيربو، تأخير التوقيت، أو قطع وقود", "svg-sm"))
    o.append(_t(370, 330, "لفات المحرك ←", "svg-sm"))
    o.append(f'<path d="M60 320 H690" class="ln-d"/>')
    o.append(_t(40, 175, "الحمل ↑", "svg-sm", anchor="middle"))
    o.append(_b(710, 40, 170, 130, "box-a"))
    o.append(_t(795, 70, "اللي بيحدد", "svg-lbl", size=13))
    o.append(_t(795, 96, "هوا داخلي", "svg-sm"))
    o.append(_t(795, 118, "حرارة وضغط", "svg-sm"))
    o.append(_t(795, 140, "طلب السواق", "svg-sm"))
    o.append(_b(710, 190, 170, 120, "box"))
    o.append(_t(795, 218, "الحمل =", "svg-lbl", size=13))
    o.append(_t(795, 244, "الهوا الداخل", "svg-sm"))
    o.append(_t(795, 266, "مقسوم على", "svg-sm"))
    o.append(_t(795, 288, "أقصى هوا ممكن", "svg-sm"))
    o.append(_b(60, 348, 820, 34, "box-g"))
    o.append(_t(470, 371, "نفس الحساس بيقرا رقم مختلف في كل نقطة من الخريطة — عشان كده القراية من غير حمل ولفات مش معناها حاجة.", "svg-sm"))
    o.append('</svg>')
    return "".join(o)


def trans_pressures():
    W, H = 900, 400
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="ضغط خط الفتيس الأوتوماتيك مع دعسة البنزين، وترتيب الكلتشات">', defs("tp")]
    o.append(_b(30, 30, 480, 300, "box", 12))
    o.append(_t(270, 60, "ضغط الخط مع دعسة البنزين", "svg-lbl", size=14))
    o.append(f'<path d="M70 290 H470 M70 290 V80" stroke="rgba(120,180,255,.3)" stroke-width="2"/>')
    o.append(_t(270, 316, "دعسة البنزين ←", "svg-sm"))
    o.append(_t(56, 185, "الضغط", "svg-sm", anchor="middle"))
    o.append('<polyline fill="none" stroke="#ffd166" stroke-width="3" points="70,250 160,240 260,190 370,120 460,95"/>')
    o.append('<polyline fill="none" stroke="#5ad1ff" stroke-width="2.4" stroke-dasharray="7 6" points="70,235 160,215 260,160 370,100 460,80"/>')
    o.append(_t(400, 205, "زيت سخن", "svg-sm"))
    o.append(_t(400, 150, "زيت بارد", "svg-sm"))
    o.append(_b(540, 30, 340, 140, "box"))
    o.append(_t(710, 58, "ليه الضغط بيتغير", "svg-lbl", size=14))
    o.append(_t(710, 88, "الكنترول بيرفع الضغط مع الحمل", "svg-sm"))
    o.append(_t(710, 112, "عشان الكلتشات تمسك من غير زحلقة", "svg-sm"))
    o.append(_t(710, 136, "وفي السلانسيه بيقلل عشان النقلة تبقى ناعمة", "svg-sm"))
    o.append(_b(540, 190, 340, 140, "box-g"))
    o.append(_t(710, 218, "الزيت الحار بيغيّر كل حاجة", "svg-lbl", size=14))
    o.append(_t(710, 248, "الضغط بيقل مع الحرارة — عشان كده", "svg-sm"))
    o.append(_t(710, 272, "القياس بيتعمل والفتيس على حرارة شغله", "svg-sm"))
    o.append(_t(710, 296, "والمستوى واللون مش رفاهية", "svg-sm"))
    o.append(_b(30, 348, 850, 34, "box-w"))
    o.append(_t(455, 371, "زيت ناقص أو ضغط واطي = زحلقة وحرارة وكلتشات بتحرق. وضغط عالي = نقلات عنيفة.", "svg-sm"))
    o.append('</svg>')
    return "".join(o)


def tuning_limits():
    W, H = 900, 340
    bars = [("قدرة المحرك", 55, "زيادة معقولة ببرمجة", "بعد الحد: سبيكة وطرنبة بنزين"),
            ("حرارة العادم (EGT)", 70, "خليط غني بيبرد العادم", "فوق 900° بتشوي الصباب والتيربو"),
            ("عزم الفتيس", 45, "الفتيس بيتحمل لحد معين", "فوق كده: كلتشات وتروس بتتكسر")]
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="حدود التيوننج الآمن: القدرة وحرارة العادم وعزم الفتيس">', defs("tl")]
    for i, (name, pct, safe, over) in enumerate(bars):
        y = 30 + i * 96
        o.append(_t(795, y + 26, name, "svg-lbl", size=14))
        o.append(f'<rect x="150" y="{y+8}" width="480" height="26" rx="8" fill="rgba(120,180,255,.08)" stroke="#1b2a3d"/>')
        o.append(f'<rect x="150" y="{y+8}" width="{480*pct//100}" height="26" rx="8" fill="rgba(53,217,155,.55)"/>')
        o.append(f'<rect x="{150+480*pct//100}" y="{y+8}" width="{480*(100-pct)//100}" height="26" rx="8" fill="rgba(200,80,80,.45)"/>')
        o.append(_t(150 + 480 * pct // 100 - 26, y + 26, "الحد", "svg-sm"))
        o.append(_t(795, y + 56, safe, "svg-sm"))
        o.append(_t(795, y + 76, over, "svg-sm"))
    o.append(_b(20, 300, 860, 34, "box-g"))
    o.append(_t(450, 323, "الرقم اللي بيكسر مش القدرة لوحدها: حرارة العادم وعزم الفتيس هما اللي بيحددوا إنت واقف فين.", "svg-sm"))
    o.append('</svg>')
    return "".join(o)


for _k, _f in [("tool_kit", tool_kit), ("safety_zones", safety_zones), ("system_map", system_map),
               ("oil_steps", oil_steps), ("filter_belt_check", filter_belt_check), ("tyre_wear", tyre_wear),
               ("engine_map", engine_map), ("trans_pressures", trans_pressures), ("tuning_limits", tuning_limits)]:
    DIAGRAMS[_k] = _f()


def fuel_pump_circuit():
    W, H = 900, 400
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="دائرة طرمبة البنزين: فيوز وريلاي وأطراف 30 و87 و85 و86 وأرضي" style="direction:ltr">', defs("fp")]
    # battery
    o.append(_b(40, 160, 150, 84, "box"))
    o.append(_t(115, 194, "بطارية", "svg-lbl", size=15))
    o.append(_t(115, 216, "12.6 فولت", "svg-sm"))
    o.append(f'<circle cx="58" cy="160" r="5" fill="#ffb648"/>')
    o.append(f'<circle cx="172" cy="160" r="5" fill="rgba(120,180,255,.8)"/>')
    o.append(_t(58, 148, "+", "svg-lbl", size=14))
    o.append(_t(172, 148, "−", "svg-lbl", size=14))
    # fuse
    o.append(_b(250, 96, 130, 52, "box-a"))
    o.append(_t(315, 120, "فيوز 15A", "svg-lbl", size=14))
    o.append(_t(315, 138, "يحمي السلك", "svg-sm"))
    # relay
    o.append(_b(430, 78, 190, 130, "box"))
    o.append(_t(525, 104, "ريلاي الطرمبة", "svg-lbl", size=15))
    o.append(_t(452, 132, "30", "svg-sm", anchor="start"))
    o.append(_t(452, 176, "87", "svg-sm", anchor="start"))
    o.append(_t(598, 132, "86", "svg-sm", anchor="end"))
    o.append(_t(598, 176, "85", "svg-sm", anchor="end"))
    o.append(f'<path d="M470 126 H500 V182 H470" fill="none" stroke="#19c6ff" stroke-width="2"/>')
    o.append(_t(525, 156, "ملف + كونتاكت", "svg-sm"))
    # pump
    o.append(f'<circle cx="770" cy="196" r="46" class="box"/>')
    o.append(_t(770, 190, "طرمبة", "svg-lbl", size=15))
    o.append(_t(770, 210, "بنزين", "svg-sm"))
    # ECU
    o.append(_b(430, 262, 190, 66, "box-g"))
    o.append(_t(525, 288, "الكمبيوتر (ECU)", "svg-lbl", size=14))
    o.append(_t(525, 308, "بيأرضي طرف 85", "svg-sm"))
    # ignition
    o.append(_b(250, 8, 150, 44, "box-a"))
    o.append(_t(325, 36, "كونتاكت +12", "svg-lbl", size=13))
    # wires
    o.append('<path d="M190 160 V122 H248" class="ln-w" stroke-width="5"/>')          # battery+ -> fuse
    o.append('<path d="M380 122 H430" class="ln-w" stroke-width="5"/>')               # fuse -> 30
    o.append('<path d="M620 130 H700 V170 H726" class="ln-w" stroke-width="5"/>')     # 87 -> pump
    o.append(_t(660, 158, "طرف 87", "svg-sm"))
    o.append('<path d="M325 52 V96" class="ln-a"/>')                                  # ignition -> 86 (via fuse area)
    o.append('<path d="M325 52 H600 V108" class="ln-a"/>')
    o.append('<path d="M525 208 V262" class="ln-a"/>')                                # 85 -> ECU
    o.append('<path d="M770 242 V296" class="ln"/>')                                  # pump - -> ground
    o.append('<path d="M744 296 h52 M752 302 h36 M760 308 h20" stroke="#5b7a9e" stroke-width="2.5"/>')
    o.append(_t(770, 328, "أرضي الشاسيه", "svg-sm"))
    o.append('<path d="M115 244 V286" class="ln"/>')                                  # battery - -> ground
    o.append('<path d="M89 286 h52 M97 292 h36 M105 298 h20" stroke="#5b7a9e" stroke-width="2.5"/>')
    o.append(_t(115, 318, "أرضي", "svg-sm"))
    # notes
    o.append(_b(30, 336, 400, 52, "box-w"))
    o.append(_t(230, 358, "طرف 30 دايم فيه 12 فولت حتى والمفتاح مقفول.", "svg-sm"))
    o.append(_t(230, 378, "طرف 87 هو اللي بيروح للطرمبة، ومبيبقاش فيه فولت غير لما الريلاي يشتغل.", "svg-sm"))
    o.append(_b(452, 336, 420, 52, "box-g"))
    o.append(_t(662, 358, "30 فيه فولت و87 مفيش؟ يبقى الريلاي أو أمر الكمبيوتر على 85.", "svg-sm"))
    o.append(_t(662, 378, "87 فيه فولت والطرمبة مش شغالة؟ يبقى الأرضي أو الطرمبة نفسها.", "svg-sm"))
    o.append('</svg>')
    return "".join(o)

DIAGRAMS["fuel_pump_circuit"] = fuel_pump_circuit()


def starter_circuit():
    W, H = 900, 400
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="دائرة المارش: طرف 30 الدايم وطرف 50 من مفتاح الكونتاكت والسولينويد وشريط الأرضي" style="direction:ltr">', defs("st")]
    # battery
    o.append(_b(40, 170, 150, 84, "box"))
    o.append(_t(115, 204, "بطارية", "svg-lbl", size=15))
    o.append(_t(115, 226, "12.6 فولت", "svg-sm"))
    o.append('<circle cx="58" cy="170" r="5" fill="#ffb648"/>')
    o.append('<circle cx="172" cy="170" r="5" fill="rgba(120,180,255,.8)"/>')
    o.append(_t(58, 158, "+", "svg-lbl", size=14))
    o.append(_t(172, 158, "−", "svg-lbl", size=14))
    # ignition switch
    o.append(_b(250, 30, 170, 46, "box-a"))
    o.append(_t(335, 58, "مفتاح الكونتاكت (ST)", "svg-lbl", size=13))
    # neutral / clutch switch
    o.append(_b(250, 106, 170, 46, "box-a"))
    o.append(_t(335, 128, "سويتش الفتيس (Neutral)", "svg-lbl", size=12))
    o.append(_t(335, 144, "أو دبرياج أوتوماتيك", "svg-sm"))
    # starter + solenoid
    o.append(_b(620, 96, 150, 54, "box-g"))
    o.append(_t(695, 118, "سولينويد", "svg-lbl", size=14))
    o.append(_t(695, 138, "طرف 50", "svg-sm"))
    o.append('<circle cx="700" cy="222" r="56" class="box"/>')
    o.append(_t(700, 216, "مارش", "svg-lbl", size=15))
    o.append(_t(700, 236, "موتور", "svg-sm"))
    o.append(_t(620, 176, "30", "svg-lbl", size=13, anchor="end"))
    # engine block + ground strap
    o.append(_b(430, 268, 170, 60, "box"))
    o.append(_t(515, 296, "بلوك المحرك", "svg-lbl", size=14))
    o.append(_t(515, 314, "أرضي المارش بيعدي من هنا", "svg-sm"))
    # heavy cable battery + -> terminal 30
    o.append('<path d="M190 170 H604 V150" class="ln-w" stroke-width="5"/>')
    o.append(_t(420, 162, "كابل سميك (بيشيل 150–300 أمبير)", "svg-sm"))
    # terminal 50 wire
    o.append('<path d="M335 76 V106" class="ln-a"/>')
    o.append('<path d="M420 128 H560 V122 H618" class="ln-a"/>')
    o.append(_t(520, 110, "سلك رفيع — أمر تشغيل بس", "svg-sm"))
    # solenoid -> motor
    o.append('<path d="M695 150 V166" class="ln-w" stroke-width="4"/>')
    # battery - -> engine block (strap)
    o.append('<path d="M172 254 V298 H430" class="ln"/>')
    o.append(_t(300, 292, "شريط الأرضي", "svg-sm"))
    # engine block -> starter body ground
    o.append('<path d="M600 298 H644 V252" class="ln"/>')
    # notes
    o.append(_b(30, 336, 410, 52, "box-w"))
    o.append(_t(235, 358, "طرف 30 فيه 12 فولت دايم من البطارية.", "svg-sm"))
    o.append(_t(235, 378, "طرف 50 مبيبقاش فيه فولت غير وقت التدوير — لأنه أمر، مش تغذية.", "svg-sm"))
    o.append(_b(460, 336, 412, 52, "box-g"))
    o.append(_t(666, 358, "50 فيه 12 والمارش ساكت؟ مارش أو أرضي.", "svg-sm"))
    o.append(_t(666, 378, "30 فيه 12 و50 صفر؟ المشكلة في المفتاح أو سويتش الفتيس أو الريلاي.", "svg-sm"))
    o.append('</svg>')
    return "".join(o)

DIAGRAMS["starter_circuit"] = starter_circuit()


def vdrop_test():
    W, H = 900, 520
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="اختبار سقوط الجهد: مكان طرفي الأفوميتر على كابل الموجب وعلى شريط الأرضي أثناء التدوير" style="direction:ltr">', defs("vd")]
    # battery
    o.append(_b(30, 50, 140, 80, "box"))
    o.append(_t(100, 82, "بطارية", "svg-lbl", size=14))
    o.append(_t(100, 102, "12.6 فولت", "svg-sm"))
    o.append('<circle cx="46" cy="50" r="5" fill="#ffb648"/>')
    o.append('<circle cx="154" cy="50" r="5" fill="rgba(120,180,255,.8)"/>')
    # starter
    o.append('<circle cx="790" cy="90" r="50" class="box"/>')
    o.append(_t(790, 84, "مارش", "svg-lbl", size=14))
    o.append(_t(790, 104, "طرف 30", "svg-sm"))
    # engine block
    o.append(_b(690, 190, 180, 54, "box"))
    o.append(_t(780, 214, "بلوك المحرك", "svg-lbl", size=13))
    o.append(_t(780, 232, "نقطة أرضي الشاسيه", "svg-sm"))
    # heavy positive cable with a bad joint
    o.append('<path d="M170 50 H420 V90 H738" class="ln-w" stroke-width="5"/>')
    o.append('<circle cx="420" cy="90" r="7" fill="rgba(255,120,120,.5)" stroke="#ff7b7b" stroke-width="1.5"/>')
    o.append(_t(420, 72, "كلامب / وصلة", "svg-sm"))
    # ground strap
    o.append('<path d="M154 130 V250 H690" class="ln"/>')
    o.append(_t(420, 244, "شريط الأرضي", "svg-sm"))
    # meter leads sketch: red/black dots
    o.append('<circle cx="170" cy="50" r="6" fill="#ff5a5a"/>')
    o.append('<circle cx="738" cy="90" r="6" fill="#0b0c0f" stroke="#9fb3c8"/>')
    o.append('<circle cx="154" cy="130" r="6" fill="#ff5a5a"/>')
    o.append('<circle cx="690" cy="250" r="6" fill="#0b0c0f" stroke="#9fb3c8"/>')
    # boxes
    o.append(_b(30, 320, 270, 150, "box-a"))
    o.append(_t(165, 348, "أ) سقوط على الموجب", "svg-lbl", size=14))
    o.append(_t(165, 376, "أحمر على قطب البطارية +", "svg-sm"))
    o.append(_t(165, 398, "أسود على طرف 30", "svg-sm"))
    o.append(_t(165, 428, "0.42 فولت = سليم", "svg-lbl", size=13))
    o.append(_t(165, 452, "(أقل من 0.5)", "svg-sm"))
    o.append(_b(315, 320, 270, 150, "box-a"))
    o.append(_t(450, 348, "ب) سقوط على الأرضي", "svg-lbl", size=14))
    o.append(_t(450, 376, "أحمر على قطب البطارية −", "svg-sm"))
    o.append(_t(450, 398, "أسود على بلوك المحرك", "svg-sm"))
    o.append(_t(450, 428, "0.05 فولت = سليم", "svg-lbl", size=13))
    o.append(_t(450, 452, "(أقل من 0.5)", "svg-sm"))
    o.append(_b(600, 320, 270, 150, "box-w"))
    o.append(_t(735, 348, "القاعدة", "svg-lbl", size=14))
    o.append(_t(735, 376, "0.5 فولت أقصى على أي جانب", "svg-sm"))
    o.append(_t(735, 398, "أكتر من كده = مقاومة عالية", "svg-sm"))
    o.append(_t(735, 428, "قيس وإنت بتدوّر (تحت حمل)", "svg-lbl", size=13))
    o.append(_t(735, 452, "مش والعربية واقفة", "svg-sm"))
    o.append('</svg>')
    return "".join(o)

DIAGRAMS["vdrop_test"] = vdrop_test()


def starter_inside():
    W, H = 900, 420
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="المارش من جوه: السولينويد والبنيون والكونتاكت والموتور والفرش" style="direction:ltr">', defs("si")]
    # body
    o.append(_b(150, 90, 560, 220, "box"))
    o.append(_t(430, 78, "جسم المارش", "svg-lbl", size=14))
    # solenoid
    o.append(_b(180, 110, 170, 80, "box-g"))
    o.append(_t(265, 136, "سولينويد", "svg-lbl", size=14))
    o.append(_t(265, 158, "ملف سحب + ملف تثبيت", "svg-sm"))
    o.append(_t(265, 176, "طرف 50 بيدخله أمر", "svg-sm"))
    # contact
    o.append(_b(380, 118, 120, 64, "box-a"))
    o.append(_t(440, 142, "كونتاكت", "svg-lbl", size=13))
    o.append(_t(440, 162, "30 ← الموتور", "svg-sm"))
    # pinion
    o.append('<circle cx="560" cy="150" r="34" class="box"/>')
    o.append(_t(560, 146, "بنيون", "svg-lbl", size=13))
    o.append(_t(560, 164, "ترس", "svg-sm"))
    o.append('<circle cx="650" cy="150" r="46" fill="none" stroke="#5b7a9e" stroke-width="2" stroke-dasharray="5 5"/>')
    o.append(_t(650, 214, "ترس الفلاي ويل", "svg-sm"))
    # motor
    o.append(_b(200, 220, 300, 70, "box"))
    o.append(_t(350, 246, "موتور المارش", "svg-lbl", size=14))
    o.append(_t(350, 268, "أرماتور + فرش (فحمات)", "svg-sm"))
    # lever
    o.append('<path d="M300 202 H552 V188" class="ln-a"/>')
    o.append(_t(430, 196, "الذراع بيزق البنيون", "svg-sm"))
    # wires
    o.append('<path d="M60 60 H430 V118" class="ln-w" stroke-width="5"/>')
    o.append(_t(60, 48, "من البطارية (30)", "svg-sm", anchor="start"))
    o.append('<path d="M60 340 H265 V192" class="ln-a"/>')
    o.append(_t(60, 356, "أمر التشغيل (50)", "svg-sm", anchor="start"))
    o.append('<path d="M440 182 V220" class="ln-w" stroke-width="4"/>')
    # notes
    o.append(_b(30, 372, 410, 40, "box-w"))
    o.append(_t(235, 396, "50 بيدخل: السولينويد بيزق البنيون للترس وبعدها يقفل الكونتاكت.", "svg-sm"))
    o.append(_b(460, 372, 412, 40, "box-g"))
    o.append(_t(666, 396, "30 بيدخل: الكونتاكت بيوصّله للموتور، والرجوع أرضي من جسم المارش.", "svg-sm"))
    o.append('</svg>')
    return "".join(o)

DIAGRAMS["starter_inside"] = starter_inside()


def clutch_hydraulic():
    W, H = 900, 400
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="دايرة الدبرياج الهيدروليكية: الدواسة والماستر وخط السائل والسلايف وبليه الفصل" style="direction:ltr">', defs("cl")]
    # pedal
    o.append('<path d="M60 300 L60 150" stroke="#8fb4d8" stroke-width="6" stroke-linecap="round"/>')
    o.append('<rect x="40" y="296" width="44" height="14" rx="5" class="box-a"/>')
    o.append(_t(62, 334, "الدواسة", "svg-sm"))
    o.append(_t(62, 128, "شوط حر 10–25 مم", "svg-sm"))
    o.append('<path d="M60 150 H150" class="ln"/>')
    # reservoir
    o.append(_b(150, 40, 130, 56, "box"))
    o.append(_t(215, 64, "خزان السائل", "svg-lbl", size=13))
    o.append(_t(215, 84, "DOT4", "svg-sm"))
    # master
    o.append('<path d="M215 96 V150" class="ln"/>')
    o.append(_b(150, 150, 150, 90, "box-a"))
    o.append(_t(225, 180, "الماستر", "svg-lbl", size=14))
    o.append(_t(225, 202, "بيحوّل الدوسة لضغط", "svg-sm"))
    o.append(_t(225, 222, "فيه صمام رجوع", "svg-sm"))
    # line
    o.append('<path d="M300 195 H470" class="ln-a"/>')
    o.append(_t(385, 184, "خط السائل", "svg-sm"))
    o.append('<path d="M470 195 H560" class="ln-a"/>')
    # slave
    o.append(_b(560, 150, 150, 90, "box-g"))
    o.append(_t(635, 180, "السلايف", "svg-lbl", size=14))
    o.append(_t(635, 202, "بيحرّك الذراع", "svg-sm"))
    o.append(_t(635, 222, "فيه مسمار تنفيس", "svg-sm"))
    # release bearing + clutch
    o.append(f'<circle cx="800" cy="195" r="46" class="box"/>')
    o.append(_t(800, 190, "بلية", "svg-lbl", size=13))
    o.append(_t(800, 210, "الفصل", "svg-sm"))
    o.append('<path d="M710 195 H754" class="ln-w" stroke-width="4"/>')
    # air bubble note
    o.append('<circle cx="430" cy="195" r="9" fill="rgba(255,182,72,.25)" stroke="#ffb648"/>')
    o.append(_t(430, 226, "هوا هنا = فصل ناقص", "svg-sm"))
    # notes
    o.append(_b(30, 344, 410, 44, "box-w"))
    o.append(_t(235, 370, "سائل ناقص أو هوا في الخط = الدواسة بتنزل للأرض والعربية بتقرقش.", "svg-sm"))
    o.append(_b(460, 344, 412, 44, "box-g"))
    o.append(_t(666, 370, "التنفيس من الأبعد للأقرب، والسائل الجديد فوق طول الوقت.", "svg-sm"))
    o.append('</svg>')
    return "".join(o)

DIAGRAMS["clutch_hydraulic"] = clutch_hydraulic()


def abs_loop():
    W, H = 900, 400
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="دورة ABS: حساس سرعة وترس نبض ووحدة وصمامات وكاليبر" style="direction:ltr">', defs("ab")]
    # wheel + tone ring
    o.append('<circle cx="740" cy="170" r="74" class="box"/>')
    o.append('<circle cx="740" cy="170" r="46" fill="none" stroke="#5b7a9e" stroke-width="2" stroke-dasharray="4 4"/>')
    o.append(_t(740, 164, "العجلة", "svg-lbl", size=14))
    o.append(_t(740, 184, "ترس النبض", "svg-sm"))
    # sensor
    o.append(_b(614, 96, 96, 44, "box-a"))
    o.append(_t(662, 124, "حساس سرعة", "svg-sm"))
    o.append('<path d="M662 140 V156" class="ln-a"/>')
    o.append(_t(560, 84, "بيقرا الأسنان", "svg-sm"))
    # module
    o.append(_b(370, 120, 180, 96, "box-g"))
    o.append(_t(460, 146, "وحدة ABS", "svg-lbl", size=14))
    o.append(_t(460, 168, "بتقارن سرعة الأربع", "svg-sm"))
    o.append(_t(460, 186, "وبتحكم في الضغط", "svg-sm"))
    # sensor -> module
    o.append('<path d="M614 118 H550" class="ln-a"/>')
    # valve block
    o.append(_b(170, 120, 150, 96, "box"))
    o.append(_t(245, 146, "بلوك الصمامات", "svg-lbl", size=13))
    o.append(_t(245, 168, "يفتح ويقفل", "svg-sm"))
    o.append(_t(245, 186, "ويقلل الضغط", "svg-sm"))
    o.append('<path d="M370 168 H320" class="ln"/>')
    # caliper
    o.append(_b(40, 130, 110, 76, "box-a"))
    o.append(_t(95, 156, "الكاليبر", "svg-lbl", size=13))
    o.append(_t(95, 176, "على الطنبورة", "svg-sm"))
    o.append('<path d="M170 168 H150" class="ln-w" stroke-width="4"/>')
    # pedal note
    o.append(_t(95, 236, "من الماستر", "svg-sm"))
    o.append('<path d="M95 206 V130" class="ln" stroke-dasharray="0"/>')
    # notes
    o.append(_b(30, 300, 410, 84, "box-w"))
    o.append(_t(235, 326, "الحساس بيبعت نبضات بعدد أسنان الترس اللي بتعدي.", "svg-sm"))
    o.append(_t(235, 348, "الترس متشقق أو متسخ = نبضات ناقصة، والوحدة بتفصل المنظومة.", "svg-sm"))
    o.append(_t(235, 370, "عشان كده اللمبة بتنور من غير ما يكون فيه عطل في الفرامل نفسها.", "svg-sm"))
    o.append(_b(460, 300, 412, 84, "box-g"))
    o.append(_t(666, 326, "الوحدة بتقارن سرعة كل عجلة بالباقي.", "svg-sm"))
    o.append(_t(666, 348, "عجلة بطأت أكتر من الباقي = بداية قفل، فالوحدة بتقلل الضغط عليها.", "svg-sm"))
    o.append(_t(666, 370, "النتيجة: العجلة بتفضل بتلف، والدركسيون بيفضل تحت السيطرة.", "svg-sm"))
    o.append('</svg>')
    return "".join(o)

DIAGRAMS["abs_loop"] = abs_loop()



def fan_circuit():
    W, H = 900, 430
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="دائرة مروحة التبريد: بطارية، فيوز، ريلاي، موتور، وأرضي، وتحكم من ECU" style="direction:ltr">', defs("fc")]
    # battery
    o.append(_b(30, 50, 120, 60, "box-a"))
    o.append(_t(90, 78, "البطارية", "svg-lbl", size=13))
    o.append(_t(90, 98, "12.6 فولت", "svg-sm"))
    # fuse
    o.append(_b(178, 58, 104, 40, "box"))
    o.append(_t(230, 84, "فيوز 30 أمبير", "svg-sm"))
    o.append('<path d="M150 78 H178" class="ln-w" stroke-width="4"/>')
    # relay
    o.append(_b(320, 26, 168, 142, "box-g"))
    o.append(_t(404, 48, "ريلاي المروحة", "svg-lbl", size=13))
    o.append(_b(336, 60, 132, 34, "box"))
    o.append(_t(402, 82, "كونتاكت القدرة", "svg-sm"))
    o.append(_b(336, 110, 132, 34, "box"))
    o.append(_t(402, 132, "ملف التحكم", "svg-sm"))
    o.append('<path d="M282 78 H336" class="ln-w" stroke-width="4"/>')
    o.append('<path d="M468 78 H656" class="ln-w" stroke-width="4"/>')
    o.append(_t(404, 186, "الملف بيقفل الكونتاكت", "svg-sm"))
    # motor
    o.append('<circle cx="700" cy="78" r="44" class="box"/>')
    o.append(_t(700, 72, "موتور", "svg-lbl", size=13))
    o.append(_t(700, 92, "المروحة", "svg-sm"))
    # ground
    o.append('<path d="M700 122 V148" class="ln"/>')
    o.append('<path d="M676 148 H724" class="ln" stroke-width="3"/>')
    o.append('<path d="M684 156 H716" class="ln"/>')
    o.append('<path d="M692 164 H708" class="ln"/>')
    o.append(_t(700, 182, "أرضي الشاسيه", "svg-sm"))
    # ECU
    o.append(_b(320, 222, 175, 78, "box-w"))
    o.append(_t(407, 248, "ECU", "svg-lbl", size=13))
    o.append(_t(407, 270, "بيشغّل الريلاي عند 95°م", "svg-sm"))
    o.append(_t(407, 290, "وبيفصله عند 90°م", "svg-sm"))
    o.append('<path d="M402 222 V144" class="ln-a"/>')
    # sensor
    o.append(_b(110, 230, 150, 62, "box"))
    o.append(_t(185, 256, "حساس حرارة", "svg-lbl", size=12))
    o.append(_t(185, 278, "في المية", "svg-sm"))
    o.append('<path d="M260 260 H320" class="ln"/>')
    # notes
    o.append(_b(30, 328, 412, 86, "box-w"))
    o.append(_t(236, 352, "المروحة واقفة والموتور سخن: قيس 12 فولت على فيشة المروحة.", "svg-sm"))
    o.append(_t(236, 374, "فولت موجود = الموتور أو الأرضي. مفيش فولت = فيوز أو ريلاي أو إشارة ECU.", "svg-sm"))
    o.append(_t(236, 396, "قيس الفيوز بالاستمرارية مش بالعين، والريلاي بيتأكد بالكليك والسمع.", "svg-sm"))
    o.append(_b(458, 328, 412, 86, "box-g"))
    o.append(_t(664, 352, "فيه كليك والكونتاكت مقفول والمروحة واقفة = الموتور أو الأرضي.", "svg-sm"))
    o.append(_t(664, 374, "مفيش كليك خالص = الملف أو إشارة الـECU أو الحساس.", "svg-sm"))
    o.append(_t(664, 396, "المروحة بتشتغل متأخر أوي = الحساس أو الريلاي، مش الرادياتير.", "svg-sm"))
    o.append('</svg>')
    return "".join(o)

DIAGRAMS["fan_circuit"] = fan_circuit()
