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
