# -*- coding: utf-8 -*-
"""تحدي الأعطال: hidden fault per session, modelled measuring tools (multimeter,
oscilloscope, OBD), part disconnect/replace that changes the running engine,
three difficulty levels, a score, a repaired end state, a question set that steps
up in difficulty, and a clearly local board. Every reading is modelled arithmetic
built from the lesson values, and the page says so."""


def coil_wave(drops=()):
    pts = []
    for i in range(60):
        pts.append(0.9 if i % 10 == 0 else 0.05)
    for d in drops:
        pts[d] = 0.05
    return pts


def inj_wave(wide=False):
    pts = []
    for i in range(60):
        if i % 12 == 0:
            pts += [0.95] * (4 if wide else 2) + [0.0] * (6 if wide else 8)
    while len(pts) < 60:
        pts.append(0.05)
    return pts[:60]


def crank_wave(gaps=()):
    pts = []
    for i in range(60):
        pts.append(0.9 if i % 2 == 0 else 0.1)
    for g in gaps:
        for k in range(g, min(60, g + 3)):
            pts[k] = 0.0
    return pts


def dc_wave(v):
    return [v] * 60


POINTS = [
    "البطارية +",
    "البطارية - (أرضي)",
    "طرف الدينامو B+",
    "إشارة الكويل 1",
    "إشارة الكويل 2",
    "إشارة البخاخ 1",
    "إشارة البخاخ 3",
    "حساس MAF",
    "حساس الكرنك",
    "خرطوم السحب",
    "فلتر الهوا",
    "خط البنزين (ضغط)",
]

PARTS = [
    "كويل الأسطوانة 2",
    "كويل الأسطوانة 1",
    "بخاخ الأسطوانة 3",
    "بخاخ الأسطوانة 1",
    "فلتر الهوا",
    "خرطوم السحب",
    "الدينامو",
    "البطارية",
    "حساس الكرنك",
    "طقم بوجيهات",
    "حساس MAF",
    "مضخة البنزين",
]

FAULTS = [
    {
        "id": "coil2",
        "level": 1,
        "name": "كويل الأسطوانة 2 ضعيف — ميسفاير تحت الحمل",
        "kind": "misfire",
        "part": "كويل الأسطوانة 2",
        "dtc": ["P0302 — Misfire في الأسطوانة 2"],
        "live": [["RPM", "780"], ["عداد الميسفاير أسطوانة 2", "18%"], ["باقي الأسطوانات", "0%"],
                 ["STFT", "+3%"], ["LTFT", "+4%"], ["حرارة المية", "88 °C"]],
        "read": {
            "البطارية +": {"v": "12.4 V"},
            "طرف الدينامو B+": {"v": "14.1 V"},
            "إشارة الكويل 1": {"v": "0.9 V متوسط — نبضات منتظمة", "ohm": "0.9 Ω ابتدائي"},
            "إشارة الكويل 2": {"v": "0.4 V متوسط — نبضات متقطعة", "ohm": "0.9 Ω ابتدائي"},
            "حساس الكرنك": {"v": "0.6 V متوسط — إشارة سليمة"},
        },
        "hint": {
            "إشارة الكويل 2": "المقاومة سليمة، بس متوسط الفولت نزل لنص القيمة: النبضة مش منتظمة تحت الحمل. المقاومة بتتكشف الملف الابتدائي المقطوع، مش الانهيار تحت الضغط.",
        },
        "wave": {
            "إشارة الكويل": {"note": "نبضات الكويل 2: فيه غيبتين واضحتين في الموجة (سقوط النبضة) رغم إن التردد مظبوط.", "pts": coil_wave((14, 15, 44, 45))},
        },
        "why": "الكويل بيسخن وبيضعف تحت الحمل فالشرارة بتغيب أحيانًا. ده بيسيب بنزين غير محترق في الأسطوانة 2، فالـECU يسجّل P0302 ويزود البنزين شوية. المقاومة على الأفوميتر بتبان سليمة لأن الملف لسه موصول، بس النبضة نفسها مش بتطلع كل مرة — وده اللي الأوسيلوسكوب بيوريك.",
    },
    {
        "id": "airfilter",
        "level": 1,
        "name": "فلتر هوا مسدود",
        "kind": "other",
        "part": "فلتر الهوا",
        "dtc": [],
        "live": [["RPM", "760"], ["MAF", "6.4 g/s في السلانسيه"], ["LTFT", "+9%"], ["STFT", "+2%"],
                 ["حمل المحرك", "24%"], ["حرارة المية", "90 °C"]],
        "read": {
            "حساس MAF": {"v": "1.05 V — أقل من المتوقع في السلانسيه"},
            "البطارية +": {"v": "12.5 V"},
            "فلتر الهوا": {"cont": "الهوا بيعدي بالعافية — انسداد واضح"},
        },
        "hint": {"فلتر الهوا": "الفلتر مش نقطة كهربية؛ الاستمرارية هنا استعارة للتدفق. الورق مليان تراب ومسدود، والـMAF بيقرا هوا أقل من اللازم فمفيش أكواد، بس الأداء ضعيف."},
        "wave": {"إشارة الكويل": {"note": "نبضات طبيعية ومنتظمة — الكهربا مش المشكلة.", "pts": coil_wave()}},
        "why": "فلتر مسدود بيقلل الهوا الداخل، فالـMAF بيقرا أقل والـECU بيقلل البنزين. النتيجة: سحب ضعيف خصوصًا على السرعات، من غير أي كود أعطال لأن كل الحساسات شغالة صح — العيب ميكانيكي بحت.",
    },
    {
        "id": "leanhose",
        "level": 2,
        "name": "تسريب هوا من خرطوم السحب بعد الـMAF",
        "kind": "lean",
        "part": "خرطوم السحب",
        "dtc": ["P0171 — خليط فقير (Bank 1)"],
        "live": [["RPM", "950"], ["LTFT", "+22%"], ["STFT", "+7%"], ["MAF", "9.1 g/s"],
                 ["حمل المحرك", "19%"], ["حرارة المية", "89 °C"]],
        "read": {
            "حساس MAF": {"v": "1.6 V — طبيعي"},
            "خرطوم السحب": {"cont": "تسريب — صوت سحب هوا عند السلانسيه"},
            "البطارية +": {"v": "12.6 V"},
        },
        "hint": {"حساس MAF": "الـMAF بيقرا صح، والـECU بيزوّد بنزين +22% عشان يعوّض هوا مش مقيس. الهوا الزيادة بيدخل بعد الحساس — يعني من خرطوم أو جوان.", "خرطوم السحب": "رشّة مية صابون على الخرطوم والمحرك شغال: لو الفقاعات ظهرت يبقى فيه تسريب."},
        "wave": {"إشارة الكويل": {"note": "نبضات منتظمة — مفيش ميسفاير.", "pts": coil_wave()}},
        "why": "هوا مش مقيس بيدخل بعد الـMAF، فالـECU بيحسب بنزين على هوا أقل من الحقيقي فالخليط يبقى فقير. الـLTFT بيطلع لفوق (فوق +20% رقم كبير) والسلانسيه بيعلى. الإصلاح مش حساس، الإصلاح سدّ التسريب.",
    },
    {
        "id": "alt",
        "level": 2,
        "name": "الدينامو مش بيشحن",
        "kind": "charge",
        "part": "الدينامو",
        "dtc": ["P0562 — جهد النظام منخفض"],
        "live": [["جهد النظام", "11.9 V والمحرك شغال"], ["RPM", "820"], ["حمل الدينامو", "0%"],
                 ["حالة البطارية", "75%"], ["STFT", "+1%"], ["LTFT", "+2%"]],
        "read": {
            "البطارية +": {"v": "12.1 V والمحرك واقف · 11.9 V والمحرك شغال"},
            "طرف الدينامو B+": {"v": "11.9 V — المفروض 13.8 إلى 14.4"},
            "البطارية - (أرضي)": {"cont": "استمرارية سليمة"},
        },
        "hint": {"طرف الدينامو B+": "الجهد على طرف الدينامو نفسه واطي والمحرك شغال. لو كان الكابل هو المشكلة، الجهد على الطرف يبقى عالي والبطارية واطية. هنا الاتنين واطيين، يبقى الدينامو مش بيولّد."},
        "wave": {"شحن الدينامو": {"note": "موجة جهد مسطحة على 11.9 V — مفيش تمويج من الدينامو.", "pts": dc_wave(0.55)}},
        "why": "الدينامو المفروض يطلع 13.8–14.4 فولت والمحرك شغال. لو الطرف B+ واطي، الشحن واقف والبطارية بتفضى والأنوار بتهفت. البطارية نفسها مش السبب هنا لأن جهدها وهي واقفة 12.1 فولت — يعني شحنتها ناقصة بس لسه بتشتغل.",
    },
    {
        "id": "inj3",
        "level": 3,
        "name": "بخاخ الأسطوانة 3 مسدود جزئيًا",
        "kind": "misfire",
        "part": "بخاخ الأسطوانة 3",
        "dtc": ["P0303 — Misfire في الأسطوانة 3"],
        "live": [["RPM", "800"], ["عداد الميسفاير أسطوانة 3", "25%"], ["STFT", "+6%"],
                 ["LTFT", "+14%"], ["ضغط البنزين", "3.8 bar"], ["حرارة المية", "91 °C"]],
        "read": {
            "إشارة البخاخ 1": {"v": "0.7 V متوسط — نبضة عادية", "ohm": "12.4 Ω"},
            "إشارة البخاخ 3": {"v": "0.9 V متوسط — النبضة أطول", "ohm": "12.6 Ω"},
            "البطارية +": {"v": "12.5 V"},
        },
        "hint": {"إشارة البخاخ 3": "المقاومة سليمة (ملف البخاخ مش مقطوع)، بس النبضة أطول: الـECU بيحاول يعوّض بنزين قليل داخل الأسطوانة. ده انسداد جزئي في البخاخ مش عيب كهربي."},
        "wave": {
            "إشارة البخاخ": {"note": "البخاخ 3: النبضة أعرض من البخاخ 1 بنسبة محسوسة، والتردد زي ما هو.", "pts": inj_wave(True)},
        },
        "why": "بخاخ مسدود جزئيًا بيرشّ بنزين أقل، فالأسطوانة 3 بتحرق أقل والـECU بيطوّل النبضة ويطلع الـLTFT. المقاومة سليمة لأن الملف سليم — الانسداد في الفوهة. الإصلاح تنضيف أو استبدال البخاخ، مش تغيير الكويل.",
    },
    {
        "id": "crank",
        "level": 3,
        "name": "حساس الكرنك متقطع — لا يبدأ أحيانًا",
        "kind": "nostart",
        "part": "حساس الكرنك",
        "dtc": ["P0335 — دايرة حساس الكرنك A"],
        "live": [["حالة المحرك", "مش بيدور في بعض المحاولات"], ["RPM أثناء التدوير", "0"],
                 ["جهد البطارية", "12.3 V"], ["STFT", "—"], ["LTFT", "—"], ["حرارة المية", "84 °C"]],
        "read": {
            "حساس الكرنك": {"v": "0.6 V وقت ما بيدور · 0.0 V وقت القطع", "ohm": "850 Ω"},
            "البطارية +": {"v": "12.3 V"},
            "طرف الدينامو B+": {"v": "14.0 V والمحرك شغال"},
        },
        "hint": {"حساس الكرنك": "المقاومة داخل المدى، بس فيه لحظات الإشارة بتنزل صفر. العطل متقطع: بيظهر أكتر وقت البرودة أو الاهتزاز. سجّل الإشارة على الأوسيلوسكوب وقت العطل نفسه."},
        "wave": {
            "حساس الكرنك": {"note": "موجة الكرنك: سنان منتظمة، وبعدين غيبة كاملة 3 سنان — دي اللحظة اللي الـECU مش شايف فيها المحرك بيلف فمايشغّلش البخاخات.", "pts": crank_wave((22, 23, 24, 50, 51, 52))},
        },
        "why": "الـECU بيحتاج إشارة الكرنك عشان يعرف المحرك بيلف فين ويبعت شرارة وبنزين. لو الإشارة اتقطعت ولو لحظة، المحرك مش بيدور — وأحيانًا بيدور عادي فورًا بعدها، وده اللي بيخلي العطل يبان متقطع. المقاومة سليمة لأن الحساس بيقرا صح وهو بارد، والعيب بيظهر بالحرارة والاهتزاز.",
    },
    {
        "id": "batt",
        "level": 1,
        "name": "بطارية ضعيفة — الجهد بيقع وقت التدوير",
        "kind": "charge",
        "part": "البطارية",
        "dtc": [],
        "live": [["جهد البطارية", "11.6 V واقفة · 9.8 V وقت التدوير"], ["RPM أثناء التدوير", "180"],
                 ["حالة البطارية", "20%"], ["حمل الدينامو", "85%"], ["حرارة المية", "30 °C"]],
        "read": {
            "البطارية +": {"v": "11.6 V واقفة · 9.8 V وقت التدوير"},
            "طرف الدينامو B+": {"v": "14.2 V والمحرك شغال — الشحن سليم"},
            "البطارية - (أرضي)": {"cont": "استمرارية سليمة"},
        },
        "hint": {
            "البطارية +": "الجهد واطي وهي واقفة، وبيقع لـ9.8 وقت التدوير، والدينامو بيطلع 14.2 والمحرك شغال. يعني الشحن شغال والعيب في البطارية نفسها — لو الدينامو هو السبب كان الجهد واطي وهو شغال كمان.",
        },
        "wave": {"شحن الدينامو": {"note": "تمويج شحن طبيعي على 14.2 فولت — الدينامو سليم، المشكلة في البطارية.", "pts": dc_wave(0.8)}},
        "why": "البطارية القديمة مقاومتها الداخلية بتزيد، فجهدها بيبان 11.6 وهي واقفة وبيقع تحت 10 فولت لحظة ما المارش بيسحب. الدينامو بيشحن عادي (14.2 فولت)، فاستبداله قطعة غلط. العلامة الحاسمة: الجهد بيسقط تحت الحمل مش وهو شغال.",
    },
    {
        "id": "maf",
        "level": 2,
        "name": "حساس MAF ملوّث — بيقرا هوا أقل من الحقيقي",
        "kind": "lean",
        "part": "حساس MAF",
        "dtc": ["P0101 — مدى أداء حساس MAF", "P0171 — خليط فقير (Bank 1)"],
        "live": [["RPM", "780"], ["MAF", "4.2 g/s في السلانسيه"], ["LTFT", "+18%"], ["STFT", "+5%"],
                 ["حمل المحرك", "21%"], ["حرارة المية", "90 °C"]],
        "read": {
            "حساس MAF": {"v": "0.9 V — أقل من المتوقع (المفروض 1.2 إلى 1.5 في السلانسيه)"},
            "فلتر الهوا": {"cont": "الهوا بيعدي كويس — الفلتر نضيف"},
            "خرطوم السحب": {"cont": "مفيش تسريب — مفيش فقاعات"},
            "البطارية +": {"v": "12.5 V"},
        },
        "hint": {
            "حساس MAF": "الفلتر نضيف والخرطوم مش بيسرّب، والـLTFT عالي: الهوا اللي الحساس بيقيسه أقل من الحقيقي. سلك الـMAF الملوّث بيقرا واطي — نضّفه الأول وشوف القراية قبل ما تغيّره.",
            "خرطوم السحب": "رشّة مية صابون على الخرطوم: مفيش فقاعات، يبقى التسريب مستبعد.",
        },
        "wave": {"إشارة الكويل": {"note": "نبضات منتظمة — مفيش ميسفاير. المشكلة في قياس الهوا مش في الإشعال.", "pts": coil_wave()}},
        "why": "سلك الـMAF الملوّث بيسخّن أقل من اللازم فبيقرا تدفق هوا أقل من الحقيقي. الـECU بيحسب بنزين على القراية الواطية فالخليط يبقى فقير والـLTFT بيطلع. الكود P0101 بيقول إن قراية الحساس مش منطقية، والفرق بينه وبين تسريب الخرطوم إن هنا الـMAF نفسه بيقرا غلط مش الهوا بيدخل من مكان تاني.",
    },
    {
        "id": "pump",
        "level": 3,
        "name": "مضخة بنزين ضعيفة — ضغط واطي تحت الحمل",
        "kind": "lean",
        "part": "مضخة البنزين",
        "dtc": ["P0087 — ضغط وقود منخفض", "P0300 — ميسفاير عشوائي"],
        "live": [["RPM", "800"], ["ضغط البنزين", "2.1 bar سلانسيه · 1.6 bar تحت الحمل"], ["LTFT", "+26%"],
                 ["STFT", "+8%"], ["عداد الميسفاير", "12% عشوائي"], ["حرارة المية", "92 °C"]],
        "read": {
            "خط البنزين (ضغط)": {"v": "2.1 bar في السلانسيه · 1.6 bar تحت الحمل — المفروض 3.5"},
            "إشارة البخاخ 1": {"v": "0.9 V متوسط — النبضة أطول من العادي", "ohm": "12.4 Ω"},
            "إشارة البخاخ 3": {"v": "0.9 V متوسط — نفس العرض", "ohm": "12.5 Ω"},
            "البطارية +": {"v": "12.6 V"},
            "طرف الدينامو B+": {"v": "14.1 V"},
        },
        "hint": {
            "خط البنزين (ضغط)": "الضغط واطي والـECU بيطوّل نبضة البخاخ عشان يعوّض. ضغط واطي مع نبضة أطول وبخاخات مقاومتها سليمة = المضخة مش قادرة، مش البخاخات.",
            "إشارة البخاخ 1": "النبضة أطول من العادي في كل البخاخات بنفس الشكل — يعني الـECU عارف إن فيه نقص بنزين وبيحاول يعوّضه، مش بخاخ بايظ لوحده.",
        },
        "wave": {"إشارة البخاخ": {"note": "نبضة البخاخ شكلها سليم بس أعرض — الـECU بيحاول يعوّض ضغط واطي.", "pts": inj_wave(True)}},
        "why": "المضخة لما تضعف بتفقد ضغطها تحت الحمل: 2.1 بار في السلانسيه و1.6 تحت الحمل بدل 3.5. الـECU بيطوّل نبضة البخاخ عشان يعوّض، فالبخاخات بتبان شغالة والضغط هو اللي غلط. الحاسم إن الضغط بيقع أكتر مع الحمل — ده اللي بيفرّق بين مضخة ضعيفة وفلتر بنزين مسدود.",
    },
]

QUESTIONS = [
    {"id": 1, "t": 1, "q": "بطارية سليمة ومحرك واقف، الفولت المفروض يكون كام؟",
     "o": ["10.5 فولت", "12.6 فولت", "14.4 فولت", "16 فولت"], "a": 1,
     "why": "البطارية المشحونة والسليمة بتقرا حوالي 12.6 فولت وهي واقفة. تحت 12.0 فولت معناها شحن ناقص، وتحت 11.8 معناها بطارية تعبانة."},
    {"id": 2, "t": 1, "q": "والمحرك شغال، الدينامو المفروض يشحن على كام؟",
     "o": ["12.0 فولت", "13.8 إلى 14.4 فولت", "15.5 إلى 16 فولت", "10.5 فولت"], "a": 1,
     "why": "الشحن الطبيعي 13.8–14.4 فولت. أقل من كده = شحن ضعيف، وأعلى من 15 = منظم جهد بايظ."},
    {"id": 3, "t": 1, "q": "مقاومة الملف الابتدائي للكويل عادةً في حدود كام؟",
     "o": ["0.5 إلى 1.5 أوم", "50 إلى 100 أوم", "500 إلى 1000 أوم", "صفر أوم"], "a": 0,
     "why": "الملف الابتدائي 0.5–1.5 أوم تقريبًا، والثانوي بالآلاف. المقاومة بتكشف القطع، مش الضعف تحت الحمل."},
    {"id": 4, "t": 1, "q": "حساس الكرنك بيقول للـECU إيه بالظبط؟",
     "o": ["درجة حرارة الزيت", "سرعة المحرك وموضع عمود الكرنك", "ضغط البنزين", "نسبة الأكسجين في العادم"], "a": 1,
     "why": "من إشارة الكرنك الـECU بيعرف المحرك بيلف بسرعة كام وفي أي موضع، وعلى أساسها يحدد وقت الشرارة وحقن البخاخ."},
    {"id": 5, "t": 2, "q": "قراءة LTFT عند +22% معناها إيه؟",
     "o": ["بنزين زيادة في الخليط", "هوا زيادة أو بنزين ناقص — الـECU بيزوّد بنزين ليعوّض", "حساس الأكسجين بايظ بالضرورة", "البطارية ضعيفة"], "a": 1,
     "why": "الـLTFT الموجب معناه الـECU بيضيف بنزين على المدى الطويل عشان يوصل للنسبة الصح. +20% وأكتر غالبًا تسريب هوا بعد الـMAF."},
    {"id": 6, "t": 2, "q": "عرض نبضة البخاخ في السلانسيه عادةً في حدود كام؟",
     "o": ["0.1 إلى 0.3 مللي ثانية", "2 إلى 4 مللي ثانية", "20 إلى 40 مللي ثانية", "ثانية كاملة"], "a": 1,
     "why": "في السلانسيه النبضة قصيرة، حوالي 2–4 مللي ثانية، وبتطول مع الحمل. المقارنة بين بخاخ وبخاخ على نفس المحرك هي أسرع طريقة تكشف الفرق."},
    {"id": 7, "t": 2, "q": "كود P0302 بيشاور على إيه؟",
     "o": ["ميسفاير في الأسطوانة 2", "حساس أكسجين Bank 2", "تسريب في دايرة التبريد", "عطل في ناقل الحركة"], "a": 0,
     "why": "P0302 = ميسفاير الأسطوانة 2. الرقم الأخير هو رقم الأسطوانة، وP0300 معناها ميسفاير عام في أكتر من أسطوانة."},
    {"id": 8, "t": 2, "q": "عداد ميسفاير عالي على أسطوانة واحدة، والكويل مقاومته سليمة. أول حاجة تشك فيها؟",
     "o": ["البطارية", "البوجيه أو البخاخ أو الكويل تحت الحمل", "الدينامو", "الرادياتير"], "a": 1,
     "why": "الميسفاير على أسطوانة واحدة بيخليك تشك في دايرة الأسطوانة دي: بوجيه، كويل، بخاخ، أو ضغط. المقاومة السليمة مش نفي للعيب، لأن الضعف بيظهر تحت الحمل والحرارة."},
    {"id": 9, "t": 3, "q": "عطل P0335 متقطع وبيظهر ساعات. إزاي تلقطه؟",
     "o": ["تغيّر حساس الكرنك على طول", "تسجّل إشارة الكرنك على الأوسيلوسكوب وقت العطل نفسه", "تقيس مقاومة الحساس وهو بارد وبس", "تفصل البطارية وتشوف"], "a": 1,
     "why": "العطل المتقطع مش بيبان في قياس لحظي. لازم تسجل الإشارة على الأوسيلوسكوب وقت ما المشكلة بتحصل، وتدوّر على غيبات أو سقوط في الموجة."},
    {"id": 10, "t": 3, "q": "هوا زيادة بعد الـMAF: إيه اللي بيحصل في الـfuel trim؟",
     "o": ["LTFT وSTFT الاتنين سالبين", "LTFT موجب وSTFT موجب", "الاتنين صفر", "STFT موجب والـLTFT مش بيتأثر"], "a": 1,
     "why": "الهوا الزيادة بتخلي الخليط فقير، فالـECU بيضيف بنزين: STFT موجب فورًا، ولو العطل مستمر الـLTFT بيطلع كمان. الموجب المستمر = تسريب هوا."},
    {"id": 11, "t": 3, "q": "استبدلت قطعة غلط والعطل لسه موجود. الخطوة الصح؟",
     "o": ["استبدل قطع تانية لحد ما يظبط", "ارجع للقراءات وقيس تاني قبل ما تفك أي حاجة", "اقفل الكود وامشي", "غيّر الـECU"], "a": 1,
     "why": "الاستبدال العشوائي بيضيّع وقت وفلوس وممكن يزوّد أعطال. ارجع للقراءات والمنطق: العَرَض، الكود، والقياس اللي بيأكد السبب قبل الفك."},
    {"id": 12, "t": 3, "q": "النسبة المثالية هوا:بنزين بالوزن في الاحتراق الكامل؟",
     "o": ["8.0 : 1", "14.7 : 1", "20 : 1", "1 : 1"], "a": 1,
     "why": "14.7 : 1 هي نسبة الستوشيومتري للبنزين. أقل من كده خليط غني، وأكتر خليط فقير — والـECU بيحاول يثبتها بالـfuel trim."},
    {"id": 13, "t": 1,
     "q": "الدينامو بيطلع 14.2 فولت والمحرك شغال، والبطارية بتقرا 11.6 وهي واقفة وبتقع لـ9.8 وقت التدوير. إيه الاستنتاج؟",
     "o": ["البطارية خفت والشحن سليم", "الدينامو بايظ", "كابل البطارية مقطوع", "المارش هو السبب"],
     "a": 0,
     "why": "الشحن شغال لأن الدينامو بيطلع 14.2 فولت. البطارية الواقفة على 11.6 والهبوط لـ9.8 وقت التدوير معناه إن مقاومتها الداخلية زادت — البطارية نفسها هي القطعة، مش الدينامو."},
    {"id": 14, "t": 1,
     "q": "لمبة المحرك نورت ثابتة والعربية ماشية عادي. أول حاجة تعملها إيه؟",
     "o": ["اقرا الأكواد وصورة اللحظة قبل أي مسح", "امسح الكود وكمّل مشوارك", "افصل قطب البطارية ربع ساعة", "غيّر البوجيهات على طول"],
     "a": 0,
     "why": "اللمبة الثابتة معناها خلل مسجّل. المسح بيمسح الدليل، وفصل البطارية بيمسح التعلّم والـfreeze frame. اقرا الأول: الأكواد وصورة اللحظة والـtrims."},
    {"id": 15, "t": 2,
     "q": "LTFT +22% في السلانسيه وحساس MAF بيقرا قراية طبيعية. إيه الأرجح؟",
     "o": ["تسريب هوا بعد الـMAF", "بخاخ مسدود", "كويل ضعيف", "بطارية تعبانة"],
     "a": 0,
     "why": "الـMAF بيقرا صح والـECU بيزوّد بنزين بقوة عشان يعوّض هوا مش مقيس. الهوا الزيادة بيدخل بعد الحساس — خرطوم أو جوان أو سيل مانيفولد."},
    {"id": 16, "t": 2,
     "q": "مقاومة الكويل 0.9 أوم زي الفابريكة، بس فيه ميسفاير تحت الحمل. إيه اللي بيحسم؟",
     "o": ["شكل النبضة على الأوسيلوسكوب", "قراية الفولت على البطارية", "كود الـO2", "ضغط البنزين"],
     "a": 0,
     "why": "الأفوميتر بيقيس الملف وهو بارد وثابت، فالانهيار تحت الحمل والحرارة مش بيبان. الأوسيلوسكوب بيوريك النبضة نفسها: لو فيه سقوط أو غيبة يبقى الكويل بيضعف تحت الضغط."},
    {"id": 17, "t": 3,
     "q": "ضغط البنزين 2.1 بار في السلانسيه و1.6 تحت الحمل، ونبضة البخاخ أعرض من العادي. القطعة الغلط إيه؟",
     "o": ["مضخة البنزين", "البخاخ", "حساس MAF", "كويل الإشعال"],
     "a": 0,
     "why": "النبضة الأعرض دليل إن الـECU بيحاول يعوّض نقص بنزين، ومقاومة البخاخات سليمة. الضغط اللي بيقع أكتر مع الحمل هو علامة المضخة الضعيفة. تغيير البخاخات هنا فلوس على الفاضي."},
    {"id": 18, "t": 3,
     "q": "إشارة الكرنك بتقطع لحظات، والمقاومة 850 أوم (داخل المدى). إيه الصح؟",
     "o": ["سجّل الإشارة على الأوسيلوسكوب وقت العطل وافحص الضفيرة", "غيّر الحساس فورًا", "امسح الكود وكمّل", "غيّر البطارية"],
     "a": 0,
     "why": "المقاومة السليمة مش نفي للعطل المتقطع. لازم تسجل الإشارة وقت القطع نفسه، وتفحص الضفيرة والفيشة والوصلة الأرضية قبل ما تحكم على الحساس."},
]

CSS = """<style>
.ch{display:grid;grid-template-columns:1fr 340px;gap:18px;align-items:start}
@media(max-width:900px){.ch{grid-template-columns:1fr}}
.panel{border:1px solid #1b2a3d;border-radius:16px;background:#080d15;padding:16px}
.panel h3{margin:0 0 10px;font-size:17px}
.car{position:relative;border:1px solid #16273a;border-radius:16px;background:radial-gradient(120% 120% at 50% 0%,#0d1a28 0%,#060a11 70%);padding:18px;min-height:210px}
.carbody{line-height:1;text-align:center}
.carbody img{display:block;width:100%;max-width:300px;height:auto;margin:0 auto;filter:drop-shadow(0 10px 20px rgba(0,0,0,.55))}
.state{margin-top:10px;text-align:center;font-size:14px;color:#9fb3c8}
.state b{color:#ffd479}
.rough{animation:sh .18s infinite}
@keyframes sh{0%{transform:translate(0)}25%{transform:translate(1px,-1px)}50%{transform:translate(-1px,1px)}75%{transform:translate(1px,1px)}100%{transform:translate(0)}}
.tools{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0}
.tbtn{border:1px solid #24384f;background:#0b1420;color:#c9d6e4;border-radius:10px;padding:7px 12px;font:inherit;font-size:13px;cursor:pointer}
.tbtn:hover{border-color:#37d6b0}
.readout{font-family:ui-monospace,monospace;background:#050a10;border:1px solid #16273a;border-radius:12px;padding:12px;color:#8ef0d0;font-size:13.5px;min-height:56px;white-space:pre-wrap;line-height:1.8}
.sel{background:#0b1420;color:#dbe6f2;border:1px solid #24384f;border-radius:10px;padding:8px;font:inherit;font-size:13px}
.parts{display:grid;gap:6px;max-height:340px;overflow:auto}
.part{display:flex;justify-content:space-between;align-items:center;gap:8px;border:1px solid #16273a;border-radius:10px;padding:7px 10px;background:#0a1119;font-size:13px;color:#c3d0de}
.part button{border:1px solid #2a4257;background:#101c29;color:#9fd8c6;border-radius:8px;padding:4px 9px;font:inherit;font-size:12px;cursor:pointer}
.part.done{opacity:.5}
.hud{display:flex;gap:14px;flex-wrap:wrap;font-size:13px;color:#9fb3c8}
.hud b{color:#e8f0f8}
.bar{height:6px;background:#101c29;border-radius:99px;overflow:hidden}
.bar i{display:block;height:100%;background:linear-gradient(90deg,#37d6b0,#2aa9c9);width:0;transition:width .3s}
.q{border-top:1px solid #101d2b;padding:12px 0}
.q:first-child{border-top:0}
.q h4{margin:0 0 8px;font-size:14.5px;color:#e8f0f8;font-weight:600}
.opt{display:block;width:100%;text-align:right;border:1px solid #1d3044;background:#0a1119;color:#c3d0de;border-radius:9px;padding:8px 11px;margin:5px 0;font:inherit;font-size:13px;cursor:pointer}
.opt:hover{border-color:#37d6b0}
.opt.right{border-color:#37d6b0;background:#0d2019;color:#d8fff2}
.opt.wrong{border-color:#7a2b2b;background:#1d0f0f;color:#ffc9c9}
.why{font-size:12.5px;color:#8fa2b6;margin-top:6px;line-height:1.8}
.tier{font-size:12.5px;color:#7fd7c4;margin:16px 0 4px;letter-spacing:.3px}
.tier:first-child{margin-top:0}
.done{text-align:center;padding:26px 14px}
.done h2{margin:0 0 8px}
.score{font-size:40px;color:#37d6b0;font-weight:700}
.board{width:100%;border-collapse:collapse;font-size:13px}
.board th,.board td{padding:7px 8px;border-bottom:1px solid #101d2b;text-align:right;color:#c3d0de}
.board th{color:#7f90a4;font-weight:600}
.authbox{display:flex;gap:10px;align-items:center;justify-content:space-between;flex-wrap:wrap;border:1px solid #1b2a3d;border-radius:14px;background:#080d15;padding:12px 14px;margin:0 0 14px}
.authbox .who{color:#9fb3c8;font-size:13px;line-height:1.8}
.authbox .who b{color:#e8f0f8}
.authbox .err{color:#ffb4b4;font-size:12.5px;flex-basis:100%}
.muted{color:#7f90a4}
</style>"""

JS = r"""<script>
(function(){
var FAULTS = __FAULTS__, POINTS = __POINTS__, PARTS = __PARTS__, QUESTIONS = __QUESTIONS__;
var S = {fault:null, level:1, checks:0, wrong:0, solved:false, started:0, disconnected:{}, replaced:{}};
var LVLNAME = {1:'1 · عطل واضح', 2:'2 · محتاج قياس', 3:'3 · متقطع'};
function el(id){return document.getElementById(id);}
function pickFault(level){
  var pool = FAULTS.filter(function(f){return f.level===level;});
  return pool[Math.floor(Math.random()*pool.length)];
}
function eff(){
  var f = S.fault, broken = !S.replaced[f.part];
  var out = {running:true, rough:false, nostart:false, note:''};
  if (S.disconnected[f.part]){ out.running=false; out.nostart=true; out.note='القطعة مفصولة، فالمحرك مش بيدور خالص.'; return out; }
  if (!broken){ out.note='المحرك شغال طبيعي. العطل اتصلح.'; return out; }
  if (f.kind==='nostart'){ out.nostart=true; out.running=false; out.note='المحرك بيدوّر ومش بيشتغل.'; }
  else if (f.kind==='misfire'){ out.rough=true; out.note='المحرك شغال بس بيرجّ، والرجّة بتزيد تحت الحمل.'; }
  else if (f.kind==='lean'){ out.rough=true; out.note='المحرك شغال، السلانسيه عالي شوية، وفيه تنتيش خفيف.'; }
  else if (f.kind==='charge'){ out.note='المحرك شغال، بس الأنوار بتهفت والبطارية بتنقص شحن.'; }
  else { out.note='المحرك شغال مع عَرَض: سحب ضعيف من غير كود.'; }
  return out;
}
function render(){
  var e = eff();
  el('carbody').classList.toggle('rough', !!e.rough);
  el('state').innerHTML = '<b>'+(S.replaced[S.fault.part] ? 'سليم' : 'فيه عطل')+'</b> · '+e.note;
  el('hud-lvl').textContent = LVLNAME[S.level];
  el('hud-checks').textContent = S.checks;
  el('hud-wrong').textContent = S.wrong;
  el('hud-time').textContent = Math.floor((Date.now()-S.started)/1000)+' ث';
  el('bar').style.width = Math.min(100, Math.round((S.checks/6)*100))+'%';
  el('parts').innerHTML = PARTS.map(function(p){
    var done = S.replaced[p], dis = S.disconnected[p];
    return '<div class="part'+(done?' done':'')+'"><span>'+p+(dis?' <em style="color:#ffcf7a">(مفصولة)</em>':'')+'</span>'+
      '<span><button data-act="toggle" data-part="'+p+'">'+(dis?'وصّل':'افصل')+'</button> '+
      '<button data-act="replace" data-part="'+p+'">استبدل</button></span></div>';
  }).join('');
}
function log(s){ el('readout').textContent = s; }
function measure(){
  var f = S.fault, mode = el('mode').value, pt = el('point').value;
  S.checks++;
  var v = f.read[pt] && f.read[pt][mode];
  if (v===undefined){ log('مفيش قراءة على النقطة دي في الوضع ده.\nجرّب وضع تاني أو نقطة تانية.'); render(); return; }
  var unit = mode==='v' ? 'فولت DC' : (mode==='ohm' ? 'مقاومة' : 'استمرارية');
  log(pt+'\n'+unit+': '+v+(f.hint&&f.hint[pt]?'\n\n'+f.hint[pt]:''));
  render();
}
function scope(){
  var f = S.fault, sig = el('signal').value; S.checks++;
  var w = f.wave && f.wave[sig];
  if (!w){ log(sig+'\nمفيش إشارة على القناة دي.'); render(); return; }
  drawWave(w); log(sig+'\n'+w.note); render();
}
function drawWave(w){
  var c = el('scope'), g = c.getContext('2d');
  g.clearRect(0,0,c.width,c.height);
  g.fillStyle='#050a10'; g.fillRect(0,0,c.width,c.height);
  g.strokeStyle='#12222f'; g.lineWidth=1;
  for(var x=0;x<c.width;x+=24){g.beginPath();g.moveTo(x,0);g.lineTo(x,c.height);g.stroke();}
  for(var y=0;y<c.height;y+=20){g.beginPath();g.moveTo(0,y);g.lineTo(c.width,y);g.stroke();}
  g.strokeStyle='#8ef0d0'; g.lineWidth=2; g.beginPath();
  var pts = w.pts, n = pts.length;
  for(var i=0;i<n;i++){ var X=i/(n-1)*c.width, Y=c.height-6-pts[i]*(c.height-14); if(i)g.lineTo(X,Y); else g.moveTo(X,Y); }
  g.stroke();
}
function obd(){
  var f = S.fault; S.checks++;
  log('أكواد مخزنة:\n'+(f.dtc.length?f.dtc.join('\n'):'مفيش أكواد مخزنة')+'\n\nالبيانات الحية:\n'+
    f.live.map(function(l){return l[0]+': '+l[1];}).join('\n'));
  render();
}
function finish(){
  S.solved = true;
  var secs = Math.floor((Date.now()-S.started)/1000);
  var score = Math.max(0, 100 - S.wrong*15 - Math.max(0,S.checks-6)*3 - Math.floor(secs/60)*2);
  var box = el('donebox');
  box.style.display='block';
  box.innerHTML = '<div class="panel done"><h2>العطل اتصلح</h2><p style="color:#9fb3c8">العطل كان: <b style="color:#ffd479">'+S.fault.name+'</b></p>'+
    '<div class="score">'+score+'</div><p style="color:#9fb3c8">من 100 · قياسات: '+S.checks+' · قطع غلط: '+S.wrong+' · وقت: '+secs+' ثانية</p>'+
    '<p style="color:#8fa2b6;font-size:13px;line-height:1.9;text-align:right;margin-top:10px">'+S.fault.why+'</p>'+
    '<p><button class="tbtn" id="again">عطل جديد</button></p></div>';
  saveScore(score);
  if (window.__engOnScore) window.__engOnScore(score, S.level);
  box.scrollIntoView({behavior:'smooth', block:'center'});
  el('again').onclick = function(){ start(S.level); };
}
function saveScore(score){
  try{
    var k='engdx.challenge.v1', arr=JSON.parse(localStorage.getItem(k)||'[]');
    arr.push({s:score, l:S.level, t:Date.now()}); arr.sort(function(a,b){return b.s-a.s;});
    localStorage.setItem(k, JSON.stringify(arr.slice(0,20)));
  }catch(e){}
  renderBoard();
}
function renderBoard(){
  var arr=[];
  try{ arr=JSON.parse(localStorage.getItem('engdx.challenge.v1')||'[]'); }catch(e){}
  el('board').innerHTML = arr.length ? arr.map(function(r,i){
    return '<tr><td>'+(i+1)+'</td><td>'+r.s+'</td><td>'+LVLNAME[r.l].split('·')[0]+'</td><td>'+new Date(r.t).toLocaleDateString('ar-EG')+'</td></tr>';
  }).join('') : '<tr><td colspan="4" style="color:#7f90a4">لسه مفيش نتائج. خلّص عطل وهيتسجل هنا.</td></tr>';
}
function start(level){
  S.level=level; S.fault=pickFault(level); S.checks=0; S.wrong=0; S.solved=false;
  S.started=Date.now(); S.disconnected={}; S.replaced={};
  el('donebox').style.display='none';
  el('point').innerHTML = POINTS.map(function(p){return '<option>'+p+'</option>';}).join('');
  el('signal').innerHTML = ['إشارة الكويل','إشارة البخاخ','حساس الكرنك','شحن الدينامو'].map(function(p){return '<option>'+p+'</option>';}).join('');
  log('العطل مخفي. اختار أداة وابدأ القياس، والمحرك بيرد على اللي بتعمله.');
  render(); renderBoard();
}
document.addEventListener('click', function(ev){
  var b = ev.target.closest('button'); if(!b) return;
  var act = b.getAttribute('data-act'); if(!act) return;
  var p = b.getAttribute('data-part');
  if (act==='toggle'){ S.disconnected[p] = !S.disconnected[p]; render(); return; }
  if (act==='replace'){
    if (S.replaced[p]) return;
    S.replaced[p] = true;
    if (p !== S.fault.part) S.wrong++;
    render();
    if (S.replaced[S.fault.part] && !S.solved) finish();
    return;
  }
});
el('mbtn').onclick = measure;
el('obtn').onclick = obd;
el('sbtn').onclick = scope;
(function(){
  var box = el('qbox'), tiers = {1:'المستوى الأول — أساسي', 2:'المستوى الثاني — متوسط', 3:'المستوى الثالث — متقدم'};
  var html = '';
  [1,2,3].forEach(function(t){
    html += '<div class="tier">'+tiers[t]+'</div>';
    QUESTIONS.filter(function(q){return q.t===t;}).forEach(function(q){
      html += '<div class="q"><h4>'+q.q+'</h4>'+q.o.map(function(o,oi){
        return '<button class="opt" data-q="'+q.id+'" data-o="'+oi+'">'+o+'</button>';
      }).join('')+'<div class="why" id="w-'+q.id+'"></div></div>';
    });
  });
  box.innerHTML = html;
  box.addEventListener('click', function(ev){
    var b = ev.target.closest('.opt'); if(!b) return;
    var qid = b.getAttribute('data-q'), oi = +b.getAttribute('data-o');
    var q = QUESTIONS.filter(function(x){return String(x.id)===String(qid);})[0];
    var btns = box.querySelectorAll('.opt[data-q="'+qid+'"]');
    for (var i=0;i<btns.length;i++) btns[i].classList.remove('right','wrong');
    b.classList.add(oi===q.a ? 'right' : 'wrong');
    if (oi!==q.a) btns[q.a].classList.add('right');
    el('w-'+qid).textContent = q.why;
  });
})();
[1,2,3].forEach(function(l){ var b=el('lvl'+l); if(b) b.onclick=function(){ start(l); }; });
start(1);
setInterval(function(){ if(!S.solved && el('hud-time')) el('hud-time').textContent = Math.floor((Date.now()-S.started)/1000)+' ث'; }, 1000);
})();
</script>"""


def page(head, nav, footer, root):
    import json
    js = (JS.replace("__FAULTS__", json.dumps(FAULTS, ensure_ascii=False))
            .replace("__POINTS__", json.dumps(POINTS, ensure_ascii=False))
            .replace("__PARTS__", json.dumps(PARTS, ensure_ascii=False))
            .replace("__QUESTIONS__", json.dumps(QUESTIONS, ensure_ascii=False)))
    body = f"""<main class="wrap lesson">
<div class="crumb"><a href="{root}index.html">الرئيسية</a> / <a href="{root}path/">المسار</a> / <span>تحدي الأعطال</span></div>
<h1>تحدي الأعطال</h1>
<p class="sub">عطل مخفي في العربية، وإنت اللي تلاقيه. أفوميتر وأوسيلوسكوب وجهاز أعطال، تفك وتركب قطع، والمحرك بيرد على اللي بتعمله.</p>

<div class="callout" style="margin:16px 0"><b class="t">إيه الحقيقي وإيه الموديل</b>
كل قراءة هنا <strong>محسوبة بموديل</strong> مبني على أرقام الدروس: جهد البطارية والشحن، مقاومة الكويل، عرض نبضة البخاخ، عداد الميسفاير، والـfuel trim. مفيش ECU حقيقي ولا عربية حقيقية ورا الشاشة، وده تمرين على المنطق والقياس — أرقام عربيتك إنت من كتالوجها.</div>

<div class="authbox" id="authbox"></div>

<div class="tools" style="margin-bottom:14px">
<button class="tbtn" id="lvl1">المستوى 1 · عطل واضح</button>
<button class="tbtn" id="lvl2">المستوى 2 · محتاج قياس</button>
<button class="tbtn" id="lvl3">المستوى 3 · متقطع</button>
</div>
<div class="hud" style="margin-bottom:8px">
<span>المستوى: <b id="hud-lvl">—</b></span><span>قياسات: <b id="hud-checks">0</b></span>
<span>قطع غلط: <b id="hud-wrong">0</b></span><span>الوقت: <b id="hud-time">0 ث</b></span></div>
<div class="bar" style="margin-bottom:16px"><i id="bar"></i></div>

<div class="ch">
<div>
  <div class="car"><div class="carbody" id="carbody"><img src="../assets/car-side.svg" alt="رسم جانبي للعربية" width="300" height="140"></div><div class="state" id="state">اختار مستوى من فوق، وابدأ القياس</div></div>

  <div class="panel" style="margin-top:14px">
    <h3>الأفوميتر</h3>
    <div class="tools">
      <select class="sel" id="mode" style="max-width:150px"><option value="v">فولت DC</option><option value="ohm">مقاومة</option><option value="cont">استمرارية</option></select>
      <select class="sel" id="point" style="max-width:230px"></select>
      <button class="tbtn" id="mbtn">اقيس</button>
    </div>
    <div style="margin-top:14px">
      <h3 style="font-size:15px">الأوسيلوسكوب</h3>
      <div class="tools">
        <select class="sel" id="signal" style="max-width:230px"></select>
        <button class="tbtn" id="sbtn">اعرض الموجة</button>
      </div>
      <canvas id="scope" width="620" height="150" style="width:100%;height:150px;border-radius:10px;border:1px solid #16273a;margin-top:8px"></canvas>
    </div>
    <div class="tools" style="margin-top:12px"><button class="tbtn" id="obtn">جهاز الأعطال OBD</button></div>
    <div class="readout" id="readout" style="margin-top:10px">—</div>
  </div>

  <div id="donebox" style="display:none;margin-top:14px"></div>
</div>

<div>
  <div class="panel">
    <h3>القطع</h3>
    <p style="color:#7f90a4;font-size:12.5px;margin:0 0 10px;line-height:1.8">افصل أو استبدل. كل قطعة غلط بتخصم من النتيجة، والمحرك بيرد على اللي بتعمله.</p>
    <div class="parts" id="parts"></div>
  </div>
  <div class="panel" style="margin-top:14px">
    <h3>الترتيب العالمي</h3>
    <p style="color:#7fd7c4;font-size:12px;margin:0 0 10px">أعلى ٢٠ درجة من كل اللاعبين المسجلين بجوجل.</p>
    <table class="board"><thead><tr><th>#</th><th>اللاعب</th><th>الدرجة</th></tr></thead><tbody id="gboard"><tr><td colspan="3" class="muted">بيحمّل…</td></tr></tbody></table>
  </div>
  <div class="panel" style="margin-top:14px">
    <h3>نتايجك على الجهاز</h3>
    <p style="color:#ffcf7a;font-size:12px;margin:0 0 10px">محلية على جهازك — بتتسجل حتى من غير حساب.</p>
    <table class="board"><thead><tr><th>#</th><th>الدرجة</th><th>المستوى</th><th>التاريخ</th></tr></thead><tbody id="board"></tbody></table>
  </div>
</div>
</div>

<h2 style="margin-top:32px">أسئلة التحدي — من السهل للصعب</h2>
<p style="color:#8fa2b6;font-size:13.5px">كل سؤال من أرقام الدروس. الإجابة الصح بتوريك السبب.</p>
<div class="panel" id="qbox" style="margin-top:12px"></div>
</main>"""
    title = "تحدي الأعطال — ENG:Datrix"
    desc = "عطل مخفي في العربية، أفوميتر وأوسيلوسكوب وجهاز أعطال، تفك وتركب قطع، ثلاث مستويات صعوبة، درجة، وأسئلة بتصعب تدريجيًا."
    mod = '<script type="module" src="../assets/challenge-auth.js?v=3"></script>'
    return (head(title, desc, root, "challenge") + nav("challenge", root) + CSS + body + footer(root) + js + mod)
