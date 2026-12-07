# -*- coding: utf-8 -*-
"""Car catalog: makes -> models with published specs (world spec for the stated year).
Local Egyptian trims can differ; the site states that on every model page."""

def M(slug, ar, en, year, body, L, W, H, wb, track, wheelR, eng, cc, hp, hpRpm, nm, nmRpm, gear, fuel, drive, weight, acc):
    return dict(slug=slug, ar=ar, en=en, year=year, body=body, L=L, W=W, H=H, wb=wb, track=track,
                wheelR=wheelR, eng=eng, cc=cc, hp=hp, hpRpm=hpRpm, nm=nm, nmRpm=nmRpm,
                gear=gear, fuel=fuel, drive=drive, weight=weight, acc=acc)

MAKES = [
 {"slug":"toyota","ar":"تويوتا","en":"Toyota","models":[
   M("corolla-2019","كورولا 1.6","Corolla 1.6",2019,"sedan",4630,1780,1435,2700,1520,0.32,"1.6 بنزين",1598,122,6000,153,5200,"CVT","بنزين 92","أمامي",1290,10.8),
   M("yaris-2020","ياريس 1.5","Yaris 1.5",2020,"hatch",3940,1745,1470,2510,1490,0.30,"1.5 بنزين",1496,106,6000,140,4200,"CVT","بنزين 92","أمامي",1085,11.5),
   M("fortuner-2019","فورتشنر 2.7","Fortuner 2.7",2019,"suv",4795,1855,1835,2745,1545,0.37,"2.7 بنزين",2694,164,5200,245,4000,"أوتوماتيك 6","بنزين 92","خلفي / 4x4",2050,10.5)
 ]},
 {"slug":"hyundai","ar":"هيونداي","en":"Hyundai","models":[
   M("elantra-2021","إلنترا 1.6","Elantra 1.6",2021,"sedan",4620,1800,1450,2700,1560,0.32,"1.6 بنزين",1598,127,6300,155,4500,"CVT","بنزين 92","أمامي",1275,10.4),
   M("accent-2019","أكسنت 1.6","Accent 1.6",2019,"sedan",4440,1730,1470,2600,1516,0.30,"1.6 بنزين",1591,123,6300,156,4850,"أوتوماتيك 6","بنزين 92","أمامي",1180,10.9),
   M("tucson-2021","توكسون 1.6 تيربو","Tucson 1.6 T-GDI",2021,"suv",4500,1865,1650,2680,1615,0.35,"1.6 تيربو",1598,180,5500,265,1500,"DCT 7","بنزين 95","أمامي / 4x4",1620,9.0)
 ]},
 {"slug":"kia","ar":"كيا","en":"Kia","models":[
   M("cerato-2020","سيراتو 1.6","Cerato 1.6",2020,"sedan",4640,1800,1440,2700,1555,0.32,"1.6 بنزين",1591,128,6300,155,4850,"أوتوماتيك 6","بنزين 92","أمامي",1290,10.8),
   M("sportage-2019","سبورتاج 2.0","Sportage 2.0",2019,"suv",4480,1855,1645,2670,1610,0.35,"2.0 بنزين",1999,155,6200,192,4000,"أوتوماتيك 6","بنزين 92","أمامي",1545,10.9),
   M("picanto-2020","بيكانتو 1.2","Picanto 1.2",2020,"hatch",3595,1595,1485,2400,1400,0.28,"1.2 بنزين",1248,84,6000,122,4000,"أوتوماتيك 4","بنزين 92","أمامي",960,13.5),
   M("rio-2019","ريو 1.4","Rio 1.4",2019,"hatch",4065,1725,1450,2580,1500,0.30,"1.4 بنزين",1368,100,6000,133,4000,"أوتوماتيك 6","بنزين 92","أمامي",1130,12.2)
 ]},
 {"slug":"nissan","ar":"نيسان","en":"Nissan","models":[
   M("sunny-2020","صني 1.6","Sunny 1.6",2020,"sedan",4495,1740,1500,2600,1500,0.30,"1.6 بنزين",1598,120,6000,149,4000,"CVT","بنزين 92","أمامي",1105,11.7),
   M("qashqai-2019","قشقاي 2.0","Qashqai 2.0",2019,"suv",4384,1837,1590,2646,1585,0.34,"2.0 بنزين",1997,144,6000,200,4400,"CVT","بنزين 92","أمامي",1435,10.5)
 ]},
 {"slug":"chevrolet","ar":"شيفروليه","en":"Chevrolet","models":[
   M("optra-2019","أوبترا 1.5","Optra 1.5",2019,"sedan",4597,1736,1462,2640,1490,0.31,"1.5 بنزين",1485,110,5800,146,3800,"أوتوماتيك 6","بنزين 92","أمامي",1220,12.5)
 ]},
 {"slug":"fiat","ar":"فيات","en":"Fiat","models":[
   M("tipo-2019","تيبو 1.6","Tipo 1.6",2019,"sedan",4532,1792,1497,2636,1540,0.31,"1.6 بنزين",1598,110,5500,152,4500,"أوتوماتيك 6","بنزين 92","أمامي",1265,12.0),
   M("tipo-hatch-2019","تيبو هاتشباك 1.6","Tipo Hatchback 1.6",2019,"hatch",4368,1792,1495,2638,1540,0.31,"1.6 بنزين",1598,110,5500,152,4500,"أوتوماتيك 6","بنزين 92","أمامي",1265,12.0)
 ]},
 {"slug":"skoda","ar":"سكودا","en":"Skoda","models":[
   M("octavia-2019","أوكتافيا 1.4 TSI","Octavia 1.4 TSI",2019,"sedan",4670,1814,1461,2686,1543,0.32,"1.4 تيربو",1395,150,5000,250,1500,"DSG 7","بنزين 95","أمامي",1300,8.2),
   M("fabia-2020","فابيا 1.0 TSI","Fabia 1.0 TSI",2020,"hatch",3997,1732,1467,2470,1463,0.30,"1.0 تيربو",999,110,5500,200,2000,"DSG 7","بنزين 95","أمامي",1057,10.1)
 ]},
 {"slug":"renault","ar":"رينو","en":"Renault","models":[
   M("logan-2019","لوجان 1.6","Logan 1.6",2019,"sedan",4346,1733,1517,2635,1495,0.30,"1.6 بنزين",1598,105,5500,148,4250,"أوتوماتيك 4","بنزين 92","أمامي",1075,12.4),
   M("duster-2019","داستر 1.6","Duster 1.6",2019,"suv",4315,1822,1695,2673,1560,0.34,"1.6 بنزين",1598,115,5500,156,4000,"CVT","بنزين 92","أمامي",1320,12.0),
   M("sandero-stepway-2020","سانديرو ستيبواي 1.0 تيربو","Sandero Stepway 1.0 TCe",2020,"hatch",4080,1757,1618,2589,1510,0.31,"1.0 تيربو",999,101,5000,160,2000,"أوتوماتيك","بنزين 92","أمامي",1069,12.0)
 ]},
 {"slug":"peugeot","ar":"بيجو","en":"Peugeot","models":[
   M("301-2019","301 1.6","301 1.6",2019,"sedan",4442,1748,1466,2652,1500,0.30,"1.6 بنزين",1587,115,6050,150,4000,"أوتوماتيك 6","بنزين 92","أمامي",1165,11.8),
   M("2008-2021","2008 1.2 تيربو","2008 1.2 PureTech",2021,"suv",4300,1770,1550,2605,1550,0.33,"1.2 تيربو",1199,130,5500,230,1750,"أوتوماتيك 8","بنزين 95","أمامي",1205,9.1)
 ]},
 {"slug":"mitsubishi","ar":"ميتسوبيشي","en":"Mitsubishi","models":[
   M("lancer-ex-2017","لانسر EX 1.6","Lancer EX 1.6",2017,"sedan",4570,1760,1490,2635,1530,0.31,"1.6 بنزين",1590,117,6000,154,4250,"CVT","بنزين 92","أمامي",1240,11.9),
   M("attrage-2019","أتراج 1.2","Attrage 1.2",2019,"sedan",4245,1670,1515,2550,1450,0.29,"1.2 بنزين",1193,78,6000,100,4000,"CVT","بنزين 92","أمامي",915,13.7)
 ]},
 {"slug":"suzuki","ar":"سوزوكي","en":"Suzuki","models":[
   M("swift-2020","سويفت 1.2","Swift 1.2",2020,"hatch",3840,1735,1495,2450,1520,0.29,"1.2 بنزين",1242,83,6000,108,4400,"CVT","بنزين 92","أمامي",890,12.5)
 ]},
 {"slug":"honda","ar":"هوندا","en":"Honda","models":[
   M("civic-2019","سيفيك 1.8","Civic 1.8",2019,"sedan",4630,1798,1416,2700,1547,0.32,"1.8 بنزين",1798,141,6500,174,4300,"CVT","بنزين 92","أمامي",1245,10.2)
 ]},
 {"slug":"seat","ar":"سيات","en":"SEAT","models":[
   M("ibiza-2018","إيبيزا 1.6","Ibiza 1.6",2018,"hatch",4059,1780,1444,2464,1515,0.30,"1.6 بنزين",1598,110,5800,155,3800,"DSG 7","بنزين 92","أمامي",1085,10.4)
 ]},
 {"slug":"opel","ar":"أوبل","en":"Opel","models":[
   M("astra-2016","أسترا 1.6","Astra 1.6",2016,"hatch",4370,1814,1480,2662,1548,0.31,"1.6 بنزين",1598,115,6000,155,4000,"أوتوماتيك 6","بنزين 92","أمامي",1280,11.4)
 ]},
 {"slug":"mercedes","ar":"مرسيدس","en":"Mercedes-Benz","models":[
   M("c180-2019","C180","C 180",2019,"sedan",4686,1810,1442,2840,1565,0.34,"1.6 تيربو",1595,156,5300,250,1200,"أوتوماتيك 9","بنزين 95","خلفي",1480,8.3)
 ]},
 {"slug":"bmw","ar":"بي إم دبليو","en":"BMW","models":[
   M("320i-2019","320i","320i",2019,"sedan",4709,1827,1435,2851,1585,0.34,"2.0 تيربو",1998,184,5000,300,1350,"أوتوماتيك 8","بنزين 95","خلفي",1500,7.1)
 ]},
 {"slug":"byd","ar":"BYD","en":"BYD","models":[
   M("f3-2019","F3 1.5","F3 1.5",2019,"sedan",4605,1705,1490,2600,1470,0.30,"1.5 بنزين",1497,109,5800,145,4800,"أوتوماتيك 6","بنزين 92","أمامي",1180,12.2)
 ]},
 {"slug":"mg","ar":"MG","en":"MG","models":[
   M("mg5-2021","MG5 1.5","MG5 1.5",2021,"sedan",4601,1818,1489,2680,1560,0.32,"1.5 بنزين",1498,112,6000,150,4500,"CVT","بنزين 92","أمامي",1250,12.0),
   M("zs-2021","MG ZS 1.5","MG ZS 1.5",2021,"suv",4314,1809,1644,2585,1545,0.33,"1.5 بنزين",1498,112,6000,150,4500,"CVT","بنزين 92","أمامي",1318,12.1)
 ]}
]

ALL_MODELS = [(mk, m) for mk in MAKES for m in mk["models"]]

# make the slug globally unique and readable: <make>-<model>
for _mk, _m in ALL_MODELS:
    _s = _m["slug"]
    if not _s.startswith(_mk["slug"] + "-"):
        _m["slug"] = _mk["slug"] + "-" + _s
for _mk in MAKES:
    if _mk["slug"] == "mg":
        _mk["ar"] = "إم جي"
        for _m in _mk["models"]:
            _m["ar"] = _m["ar"].replace("MG ", "")
            _m["en"] = _m["en"].replace("MG ", "")
    if _mk["slug"] == "byd":
        _mk["ar"] = "بي واي دي"

# Side silhouette per model: (u from front 0..1, top height as a fraction of H).
# Corolla: traced pixel by pixel off a real side-on photo of the E170 sedan (Wikimedia Commons,
# CC BY-SA 2.0), normalised to the car's own height and length. The rest are drawn from the
# model's proportions: nose, hood line, windshield rake, roof run, rear glass, boot cut, tail height.
SIL = {
 "toyota-corolla-2019": [[0.0,0.301],[0.05,0.435],[0.1,0.525],[0.15,0.576],[0.2,0.612],[0.25,0.594],[0.3,0.612],[0.35,0.685],[0.4,0.783],[0.45,0.938],[0.5,0.964],[0.55,0.978],[0.6,0.982],[0.65,0.982],[0.7,0.975],[0.75,0.957],[0.8,0.909],[0.85,0.851],[0.9,0.79],[0.95,0.779],[1.0,0.449]],
 "hyundai-elantra-2021": [[0,0.28],[0.05,0.34],[0.12,0.40],[0.20,0.45],[0.27,0.52],[0.33,0.72],
   [0.38,0.95],[0.43,1.00],[0.55,1.00],[0.62,0.97],[0.70,0.86],[0.78,0.72],[0.86,0.64],
   [0.93,0.58],[1,0.44]],
 "hyundai-accent-2019": [[0,0.30],[0.06,0.36],[0.14,0.42],[0.22,0.46],[0.29,0.56],[0.34,0.76],
   [0.38,0.96],[0.42,1.00],[0.58,1.00],[0.64,0.98],[0.72,0.84],[0.80,0.74],[0.88,0.70],
   [0.95,0.55],[1,0.44]],
 "nissan-sunny-2020": [[0,0.32],[0.06,0.40],[0.14,0.46],[0.22,0.49],[0.30,0.58],[0.35,0.80],
   [0.40,0.98],[0.44,1.00],[0.60,1.00],[0.66,0.97],[0.74,0.82],[0.82,0.74],[0.90,0.70],
   [0.96,0.56],[1,0.46]],
}

# Where the cabin starts and ends along the length: the cowl (windscreen base) and the point where
# the roof line stops falling and the boot lid begins. Read off the same profile as SIL. The shell
# stops at the beltline between these two, and the greenhouse is lofted on top of it.
CABT = {
 "toyota-corolla-2019": [0.32, 0.79],
 "hyundai-elantra-2021": [0.33, 0.87],
 "hyundai-accent-2019": [0.34, 0.88],
 "nissan-sunny-2020": [0.35, 0.90],
}

for _mk, _m in ALL_MODELS:
    if _m["slug"] in SIL:
        _m["sil"] = SIL[_m["slug"]]
    if _m["slug"] in CABT:
        _m["cabT"] = CABT[_m["slug"]]

# Which licensed CC BY body from the vinish.dev "Realistic Cars" pack each model uses.
# Bodies are matched by body style; dimensions, colour and stance come from the model itself.
MESH_BY_BODY = {"sedan":"executive-sedan", "suv":"luxury-suv", "hatch":"hot-hatchback"}
MESH_OVERRIDE = {
    # fastback / sportier sedans use the fastback shells
    "hyundai-elantra-2021":"electric-fastback",
    "kia-cerato-2020":"sport-sedan",
    "fiat-tipo-2019":"sport-sedan",
    "honda-civic-2019":"sport-sedan",
    "skoda-octavia-2019":"sport-sedan",
    "mercedes-c180-2019":"sport-sedan",
    "bmw-320i-2019":"sport-sedan",
}
for _mk, _m in ALL_MODELS:
    _m["mesh"] = MESH_OVERRIDE.get(_m["slug"]) or MESH_BY_BODY.get(_m["body"], "executive-sedan")
