// The car body, in one place.
//
// Everything the sim needs to put a real model on screen lives in this file: which file to load,
// the model's true size in metres, where its wheels sit, the triangle count we quote, and the names
// of the materials that carry paint, glass, rubber and lamps. Swapping in a better model is a file
// drop into assets/models/fam/ plus one entry here; no other file needs to change.
//
// Every entry must be a model we are licensed to redistribute and modify, and its credit line is
// printed on the page next to the canvas. No licence, no model.
export const SOURCES = {
  vinish_sport_sedan: {
    file: 'vinish-sport-sedan',
    title: 'Sport Sedan',
    author: 'vinish.dev',
    licence: 'CC BY 4.0',
    licenceUrl: 'https://creativecommons.org/licenses/by/4.0/',
    sourceUrl: 'https://vinish.dev/free-3d-models/realistic-cars',
    credit: '"Sport Sedan" by vinish.dev (https://vinish.dev/free-3d-models/), CC BY 4.0',
    // what the model actually is, for the label under the canvas
    whatAr: 'سيدان حديثة مرخّصة (تصميم أصلي، مش موديل تويوتا)',
    triangles: 110369,
    // published size in metres, measured on the file itself: length, width across the mirrors, height
    size: { L: 4.811, W: 2.105, H: 1.453 },
    wheelbase: 2.86,
    track: 1.60,
    materials: {
      paint: 'Paint_Grey', glass: 'Glass', tyre: 'Tyre',
      alloy: 'Alloy_Dark', headlamp: 'Lens', taillamp: 'Lens_Red'
    }
  },
  sketchfab_corolla_e170: {
    file: 'corolla-e170',
    title: 'toyota-corolla-e170-2017',
    author: 'Blender Boy',
    licence: 'CC BY-SA 4.0',
    licenceUrl: 'https://creativecommons.org/licenses/by-sa/4.0/',
    sourceUrl: 'https://sketchfab.com/3d-models/toyota-corolla-e170-2017-d87af59849814c5cb35a0c233f2c2f19',
    credit: '"toyota-corolla-e170-2017" by Blender Boy (https://sketchfab.com/Blender_Boy1), CC BY-SA 4.0',
    whatAr: 'كورولا E170 موديل 2017',
    // 755,890 triangles in the file as downloaded; simplified here to 152,785 with the silhouette and
    // the wheel arches kept, which is what the page quotes
    triangles: 152785,
    size: { L: 4.620, W: 1.776, H: 1.465 },
    wheelbase: 2.70,
    track: 1.52,
    uniform: true,
    bodyNode: 'e180_body_82',
    // this file is clean: its bumpers, lamps and wheels are separate nodes that sit outside the
    // painted shell, so the stray-geometry trim is switched off for it
    trimStray: false,
    // the file is Y-up with the nose at +z; the sim puts the front on +x, so it is turned half a turn
    yaw: Math.PI,
    wheelNode: 'e180_wheel.001_51',
    materials: {
      paint: 'e180body', glass: 'e180_glass', tyre: 'e180_black',
      alloy: 'e180_chrome', headlamp: 'e180_lights', taillamp: 'e180_tails'
    }
  },
  vinish_executive_sedan: {
    file: 'vinish-executive-sedan',
    title: 'Executive Sedan',
    author: 'vinish.dev',
    licence: 'CC BY 4.0',
    licenceUrl: 'https://creativecommons.org/licenses/by/4.0/',
    sourceUrl: 'https://vinish.dev/free-3d-models/realistic-cars',
    credit: '"Executive Sedan" by vinish.dev (https://vinish.dev/free-3d-models/), CC BY 4.0',
    whatAr: 'سيدان تنفيذية مرخّصة (تصميم أصلي، مش موديل تويوتا)',
    triangles: 107398,
    size: { L: 5.009, W: 2.165, H: 1.498 },
    wheelbase: 2.98,
    track: 1.60,
    materials: {
      paint: 'Paint_Blue', glass: 'Glass', tyre: 'Tyre',
      alloy: 'Alloy', headlamp: 'Lens', taillamp: 'Lens_Red'
    }
  }
};

// ?body=<key> puts one of these in place of the CC0 family shell. Nothing else turns it on, so the
// public page keeps the shell until the model has been looked at.
// Which catalogue car wears which sourced body by default, keyed by the model slug. A card that is
// not listed keeps the CC0 family shell; ?body=<key> still overrides it, and ?body=none forces the
// plain shell back for a comparison shot.
export const DEFAULT_BODY = {
  'toyota-corolla-2019': 'sketchfab_corolla_e170'
};

export function pickSource(qs, slug){
  const k = qs.get('body');
  if (k === 'none') return null;
  if (k && SOURCES[k]) return Object.assign({ key: k }, SOURCES[k]);
  const d = slug && DEFAULT_BODY[slug];
  return d && SOURCES[d] ? Object.assign({ key: d }, SOURCES[d]) : null;
}
