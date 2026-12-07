# Verified videos used on the site

Method: every id checked with https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=ID&format=json
(title + channel recorded below). Timestamps are the creator's own chapter markers read from the
watch page (macroMarkersListItemRenderer), never estimated. Embeds only, via youtube-nocookie.

| lesson | video id | oEmbed title | channel | length | chapters used |
|---|---|---|---|---|---|
| brakes | awd4bLKcUIs | How a typical brake system works in a car | Clint Hightower | 7:27 | 0:37 components, 1:52 pads vs shoes, 4:27 lines/fluid/master |
| suspension-steering | VDA9nu21aKc | Car Suspension Explained | Oliver Pickard | 45:38 | 12:02 springs, 22:37 shock absorbers, 24:21 double wishbone, 33:05 MacPherson |
| dealer-tools | FXP8zHiEGV8 | إستخدام برنامج كشف أعطال مرسيدس (شرح من برنامج معتمد) | Equipment Engineering | هيثم عامر | — | none (vidwatch fallback) |
| smart-charging | WxE_nwRzQUM | الدينمو الذكي ( smart alternator ) شرح كامل | Mohammed Alrahmani | — | none (vidwatch fallback) |
| check-engine | 14OgLnq7Bgc | لمبة فحص المحرك نورت؟ إمتى تقلق وإمتى تمشي عادي | mohamed mahmoud _ محترف ذاتي | — | none (vidwatch fallback) |

Checked and rejected for these two lessons (no chapter markers, so no groundable timestamps):
X5mUOftPxAc (Bendix), 2JZTUPiKPtc (AMSOIL), 82qBBJ8iwcc, B8pbMwseuvo (AutoZone), Au_SRabG_64,
xpndEZKrBPc, bMg_j5_AGMg, KJ0koDXk6PY, 3fG_3IRSiIk, B5AdchiDeDw (chapters exist but the video
surveys brake types, not our hydraulic lesson), i9ch7Yxaadg, heALCMAM1Po (Snap-on ABS livestream,
chapters exist - good candidate for a faults/ABS lesson), UhlPqqDUmUM, _D_vg8gnMms, zRsAw5h6Thw,
rRtGxJSCGCI, x0oi9SHJPvg (chapters exist, good for a geometry-focused lesson), 3_SoZV0YuaU,
O-n7IvzPtME, hGZRairqHNI, 97qYsy9kkhY.

## Photo-sourced videos (real photographs, CC-licensed)

### fuel-injection assets (Wikimedia Commons)

| file | Commons title | author | licence | source |
|---|---|---|---|---|
| 06A906036F-Noozle-of-Fuel-Injector.jpg | 06A906036F Noozle of Fuel Injector.jpg | Europartsgiant | CC0 | https://commons.wikimedia.org/wiki/File%3A06A906036F_Noozle_of_Fuel_Injector.jpg |
| FUEL-INJECTOR---NARA---17420796.jpg | FUEL INJECTOR - NARA - 17420796.jpg | Unknown authorUnknown author or not provided | Public domain | https://commons.wikimedia.org/wiki/File%3AFUEL_INJECTOR_-_NARA_-_17420796.jpg |
| FUEL-INJECTOR---NARA---17421433.jpg | FUEL INJECTOR - NARA - 17421433.jpg | Martin Brown | Public domain | https://commons.wikimedia.org/wiki/File%3AFUEL_INJECTOR_-_NARA_-_17421433.jpg |
| FUEL-INJECTOR---NARA---17421434.jpg | FUEL INJECTOR - NARA - 17421434.jpg | Martin Brown | Public domain | https://commons.wikimedia.org/wiki/File%3AFUEL_INJECTOR_-_NARA_-_17421434.jpg |
| FUEL-INJECTOR---NARA---17468446.jpg | FUEL INJECTOR - NARA - 17468446.jpg | Martin Brown | Public domain | https://commons.wikimedia.org/wiki/File%3AFUEL_INJECTOR_-_NARA_-_17468446.jpg |
| FUEL-INJECTOR---NARA---17468447.jpg | FUEL INJECTOR - NARA - 17468447.jpg | Martin Brown | Public domain | https://commons.wikimedia.org/wiki/File%3AFUEL_INJECTOR_-_NARA_-_17468447.jpg |
| Fuel-injectors.JPG | Fuel injectors.JPG | Snewkirk7953 | CC BY-SA 3.0 | https://commons.wikimedia.org/wiki/File%3AFuel_injectors.JPG |
| Unit-injector-early.jpg | Unit injector early.jpg | user:Panoha | CC BY-SA 3.0 | https://commons.wikimedia.org/wiki/File%3AUnit_injector_early.jpg |
| Unit-injector-early-cropped-.jpg | Unit injector early (cropped).jpg | user:Panoha | CC BY-SA 3.0 | https://commons.wikimedia.org/wiki/File%3AUnit_injector_early_%28cropped%29.jpg |
| Unit-injector-late-prod.jpg | Unit injector late prod.jpg | Panoha | CC BY-SA 3.0 | https://commons.wikimedia.org/wiki/File%3AUnit_injector_late_prod.jpg |
| Bosch-common-rail-injector.JPG | Bosch common rail injector.JPG | Panoha | CC BY-SA 3.0 | https://commons.wikimedia.org/wiki/File%3ABosch_common_rail_injector.JPG |
| Bosch-common-rail-injector-cropped-.JPG | Bosch common rail injector (cropped).JPG | Panoha | CC BY-SA 3.0 | https://commons.wikimedia.org/wiki/File%3ABosch_common_rail_injector_%28cropped%29.JPG |

### Callouts (fuel-injection)
`render/callouts.py` writes an .ass file with one label per shot: a filled box, a cyan pointer line
and a dot on the part it names. Arabic is shaped by libass, so no image rendering is needed.
Labels are pure Arabic; Latin inside an Arabic label (e.g. "ECU") reorders badly in libass, so the
engine control unit is written "الكنترول" in callouts. Callouts are composited over the photo video
with a second `subtitles=` filter, after the narration captions.

### overheating assets (in progress, Wikimedia Commons)

| file | Commons title | author | licence | source |
|---|---|---|---|---|
| gauge.jpg | Close-up of temperature gauge on car dashboard (49006317368).jpg | Ivan Radic | CC BY 2.0 | https://commons.wikimedia.org/wiki/File:Close-up_of_temperature_gauge_on_car_dashboard_(49006317368).jpg |
| thermostat.jpg | Replacement Thermostat.jpg | Hoikka1 | CC BY-SA 3.0 | https://commons.wikimedia.org/wiki/File:Replacement_Thermostat.jpg |
| radiator-cap.jpg | Tappo pressurizzato per radiatore.jpg | A7N8X | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Tappo_pressurizzato_per_radiatore.jpg |
| coolant-level.jpg | Antifreeze in the radiator.jpg | EvelynGiggles | CC BY 2.0 | https://commons.wikimedia.org/wiki/File:Antifreeze_in_the_radiator.jpg |
| radiator.jpg | Saab radiator + fan (Flickr) | gull@cyberspace.org | CC BY 2.0 | https://www.flickr.com/photos/22426639@N06/3685045195 |

Rejected after looking at the full-size file (recorded so they are not reused):
"Water pump.jpg" (Sze Ning) is a hand pump in a field, not an engine pump; "Radiator.jpg" (Daryl Mitchell)
is a cast-iron house radiator; "Automobile radiator.jpg" and "Honeycomb radiator tubes.jpg" are
529 px and 381 px and the second is a line drawing. The radiator with its electric fan came from Flickr (CC BY 2.0) through Openverse.
Still needed: a real engine water pump; the narration line about the pump is carried by the
thermostat and radiator shots for now, and no drawing or render is used in its place.

### transmission-faults assets (in progress, Wikimedia Commons)

| file | Commons title | author | licence | source |
|---|---|---|---|---|
| gearbox.jpg | Porsche-gearbox-cutaway.jpg | (see file page) | CC BY-SA 3.0 | https://commons.wikimedia.org/wiki/File:Porsche-gearbox-cutaway.jpg |
| cv-joint.jpg | Gelenk-welle.jpg | Nutzdatenbegleiter | CC BY-SA 3.0 | https://commons.wikimedia.org/wiki/File:Gelenk-welle.jpg |
| synchronizer.jpg | Sincronizzatore.jpg | A7N8X | CC BY-SA 3.0 | https://commons.wikimedia.org/wiki/File:Sincronizzatore.jpg |
| clutch.jpg | Pull type clutch.jpg | Panoha | CC BY-SA 3.0 | https://commons.wikimedia.org/wiki/File:Pull_type_clutch.jpg |

Rejected: Clutchdisc.jpg (450 px) and Automatic transmission cut.jpg (505 px) are too small to hold
up at 1080p. The clutch came from Commons (Panoha, 2560 px).

## Self-built lesson videos (real photographs, our narration)

| lesson | file | length | shots | callouts |
|---|---|---|---|---|
| fuel-injection | media/fuel-injection.mp4 | 51.8 s | 5 | 9 |
| overheating | media/overheating.mp4 | 50.1 s | 5 | 7 |
| transmission-faults | media/transmission-faults.mp4 | 68.0 s | 6 | 12 |

Built by `render/cooling_build.py` / `render/trans_build.py` (same shape as `render/photovid.py`):
one slow push or pan per still, captions from the narration script, then a second subtitle pass for the
callouts. Encode settings that do not get the box killed: `-preset ultrafast -crf 26..30 -threads 2
-filter_threads 1`; heavier presets are SIGKILLed. Every shot is a real photograph of a real part;
no drawing and no 3D render is ever substituted.

### dtc-reading assets (Wikimedia Commons)

| file | Commons title | author | licence | source |
|---|---|---|---|---|
| 2016-07-odb-ii-connector-01.jpg | 2016-07 ODB-II connector 01.JPG | 0x010C | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:2016-07_ODB-II_connector_01.JPG |
| maxscan-oe509-img06.jpg | MaxScan OE509 img06.jpg | Arp | Public domain | https://commons.wikimedia.org/wiki/File:MaxScan_OE509_img06.jpg |
| maxscan-oe509-img08.jpg | MaxScan OE509 img08.jpg | Arp | Public domain | https://commons.wikimedia.org/wiki/File:MaxScan_OE509_img08.jpg |
| maxscan-oe509-img10.jpg | MaxScan OE509 img10.jpg | Arp | Public domain | https://commons.wikimedia.org/wiki/File:MaxScan_OE509_img10.jpg |
| maxscan-oe509-img91.jpg | MaxScan OE509 img91.jpg | Arp | Public domain | https://commons.wikimedia.org/wiki/File:MaxScan_OE509_img91.jpg |
| obd2-datenanzeigee.jpg | OBD2 Datenanzeigee.JPG | KarleHorn | CC BY 3.0 | https://commons.wikimedia.org/wiki/File:OBD2_Datenanzeigee.JPG |

### dealer-tools assets (Wikimedia Commons)

| file | Commons title | author | licence | source |
|---|---|---|---|---|
| young-mechanic-with-laptop-doing-car-dia.jpg | Young mechanic with laptop doing car diagnostic at automobile repair shop | Shixart1985 | CC BY 2.0 | https://commons.wikimedia.org/wiki/File:Young_mechanic_with_laptop_doing_car_diagnostic_at_automobile_repair_shop.jpg |
| young-mechanic-with-modern-laptop-doing-.jpg | Young mechanic with modern laptop doing car diagnostic at automobile repair shop | Shixart1985 | CC BY 2.0 | https://commons.wikimedia.org/wiki/File:Young_mechanic_with_modern_laptop_doing_car_diagnostic_at_automobile_repair_shop.jpg |
| tacho-vcds.jpg | Tacho VCDS.jpg | PCI-Support-Bernhard | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Tacho_VCDS.jpg |

The dealer-tools video also reuses the OBD-II port and MaxScan photos recorded under dtc-reading.

### coding-adaptation video (67.3 s, 5 shots, 5 callouts)

Reuses the licensed photographs already recorded above; no new downloads:

| shot | file | author | licence | source |
|---|---|---|---|---|
| 1 | young-mechanic-with-modern-laptop-doing-.jpg | Shixart1985 | CC BY 2.0 | https://commons.wikimedia.org/wiki/File:Young_mechanic_with_modern_laptop_doing_car_diagnostic_at_automobile_repair_shop.jpg |
| 2 | maxscan-oe509-img06.jpg | Arp | Public domain | https://commons.wikimedia.org/wiki/File:MaxScan_OE509_img06.jpg |
| 3 | obd2-datenanzeigee.jpg | KarleHorn | CC BY 3.0 | https://commons.wikimedia.org/wiki/File:OBD2_Datenanzeigee.JPG |
| 4 | young-mechanic-with-laptop-doing-car-dia.jpg | Shixart1985 | CC BY 2.0 | https://commons.wikimedia.org/wiki/File:Young_mechanic_with_laptop_doing_car_diagnostic_at_automobile_repair_shop.jpg |
| 5 | 2016-07-odb-ii-connector-01.jpg | 0x010C | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:2016-07_ODB-II_connector_01.JPG |

Callouts: برمجة وتكيف / قايمة الوظائف / قيم التصحيح (on the fuel-trim line of a live-data screen) /
نسخة قبل الكتابة / الوظيفة مش مدعومة. Captions are Arabic only.

### Verified YouTube embeds (checked through YouTube's oEmbed endpoint)

| lesson | video | channel | url |
|---|---|---|---|
| scanners-guide | Cheap vs Expensive OBD2 Scanners – One Stood Out! | Project Farm | https://www.youtube.com/watch?v=UR9RLgfV-qM |
| smart-charging | Ford BMS Battery Monitoring System: How it Works and How to Properly Charge Your Battery! | FordTechMakuloco | https://www.youtube.com/watch?v=I_KmO-KaR4A |
| brakes | How a typical brake system works in a car | Clint Hightower | https://www.youtube.com/watch?v=awd4bLKcUIs |
| engine-cycle | How Car Engines Work | A 3D Mechanical Exploration | The Engineers Post | https://www.youtube.com/watch?v=pQGhi36hYMQ |
| engine-parts | Engine Basics: Piston, Connecting Rod, and Crankshaft | Peter Jones | https://www.youtube.com/watch?v=8TvqTj2D-aE |
| transmission | Torque Converter Operation and Components - AUSV 2520 | WeberAuto | https://www.youtube.com/watch?v=uXgSttKLsHs |
| cooling | Engine cooling system / how does it work? (3D animation) | CARinfo3d (En) | https://www.youtube.com/watch?v=k0ovUHEOtyE |
| no-start | Car Won't Start - The 8 MOST Common Reasons - No Start Diagnostics, Fix and Repairs | TorqueCars | https://www.youtube.com/watch?v=W6jGYP-vPXM |
| check-engine | How to Scan a Car for Trouble Codes (Check Engine Light Fix) | 2CarPros | https://www.youtube.com/watch?v=LBCpCWEFnTg |
| suspension-noise | How To Find Suspension Noises 101 | EricTheCarGuy | https://www.youtube.com/watch?v=scFbb43fwqk |
| oil-leaks | Finding an Oil Leak Using a Fluorescent Dye and Black Light | Dave's AutoDIY | https://www.youtube.com/watch?v=9nAmIaq6tDo |
| ac-not-cooling | How to use AC Gauges in Your Car (AC Problems) | Scotty Kilmer | https://www.youtube.com/watch?v=80jSH8VQZms |
| live-data | How to use the innova 5210 OBD2 scanner (read/clear codes, live data, drive cycle) | MBRI Garage | https://www.youtube.com/watch?v=4VYOX-mUiq8 |
| battery-charging | How Alternators Work - Automotive Electricity Generator | The Engineering Mindset | https://www.youtube.com/watch?v=jdSKlg80DjU |
| ignition | How An Ignition Coil Works | Chuck Harder | https://www.youtube.com/watch?v=Ey5WOsHJx6U |
| sensors | All Engine Sensors and Actuators Explained | MAP, TPS, APS, CMP, CKP, O2S | Automotive Diagnosis: Cars Repair and Training Guides | https://www.youtube.com/watch?v=C9Y7lYdb678 |
| ecu | ECU all you ever wanted to know about it - Part I - The Basics | D3Sshooter | https://www.youtube.com/watch?v=NvLJOWrP-Ws |
| can-obd | CAN Bus Explained - A Simple Intro [v2.0 \| 2021] | CSS Electronics | https://www.youtube.com/watch?v=oYps7vT708E |
| turbo | Turbos: How They Work | Science Garage | Donut | https://www.youtube.com/watch?v=lrCwmpjR77U |
| remap | HOW TO TUNE A CAR! - Basics to FULL Dyno Session! | Jimmy Oakes | https://www.youtube.com/watch?v=tKkCdmNdAZM |
| body-electrics | How to Fix Electrical Problems in Your Car (Ground Fault) | Scotty Kilmer | https://www.youtube.com/watch?v=BcGT1bNrsAM |
| suspension-steering | Car Suspension Explained | Oliver Pickard | https://www.youtube.com/watch?v=VDA9nu21aKc |

## Status change (7 December, 07:00)

Mahmoud asked for explanation videos from YouTube instead of our own builds, so every lesson now embeds one verified YouTube video and the six self-built photo videos below are retired: their mp4 files stay in `media/` but no page links them. The licence tables above remain as the record of what was used and how, in case they are ever brought back. The 22 YouTube embeds in use are listed in the table above that section.

Swapped 2026-12-07 (user asked for better Arabic alternatives to the three weak ones): the old ids
_km5zhYOw08 (English BMW-tools), NmdGxYe5ND8 (English Ford), wu5icNaNLSo (generic dashboard lights) are
replaced above. Each new id re-checked with oEmbed (title + channel) and confirmed embeddable.
