# -*- coding: utf-8 -*-
"""Build one or more car model pages from catalog.py, matching the live page template.

The live site's HTML is ahead of gen.py in a few template details (local Cairo font,
SVG menu icon, no simulator link in the nav, "←" instead of the empty icon span,
hits.js). Regenerating the whole site would roll those back, so this script builds
only the model pages you ask for and applies the same template fixes to them, then
adds a card to cars/index.html (after its anchor model, or at the end).

Usage:
    python3 build_cars.py <model-slug>[:<anchor-slug>] ...
    python3 build_cars.py fiat-linea-2014:toyota-corolla-2019
    python3 build_cars.py chery-tiggo-4-pro-2021 --source "https://..." --source-gen "جيل 2021"

Every added model must already be in catalog.py with figures taken from a source
you can name; pass --source/--source-gen so the page says where the numbers came from.
"""
import re
import sys
import pathlib
import argparse

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import catalog
import cars
import gen

ROOT = "../../"
BODY_AR = {"sedan": "سيدان", "hatch": "هاتشباك", "suv": "SUV", "pickup": "بيك أب", "van": "فان", "coupe": "كوبيه"}
BURGER_SVG = ('<svg viewBox="0 0 24 24" width="19" height="19" aria-hidden="true" style="display:block">'
              '<path d="M3.5 6.5h17M3.5 12h17M3.5 17.5h17" fill="none" stroke="currentColor" '
              'stroke-width="2" stroke-linecap="round"/></svg>')


def modernize(html):
    html = re.sub(r'<link rel="preconnect" href="https://fonts\.googleapis\.com">\n?', '', html)
    html = re.sub(r'<link rel="preconnect" href="https://fonts\.gstatic\.com" crossorigin>\n?', '', html)
    html = re.sub(r'<link href="https://fonts\.googleapis\.com/css2\?family=Cairo[^"]*" rel="stylesheet">\n?',
                  '<link rel="stylesheet" href="%sassets/fonts/cairo.css">\n' % ROOT, html)
    html = html.replace('assets/style.css?v=7', 'assets/style.css?v=8')
    html = html.replace('">☰</button>', '">' + BURGER_SVG + '</button>')
    html = html.replace('<a href="%ssim-faults/">محاكي الأعطال</a>' % ROOT, '')
    html = html.replace('<i class="ar" aria-hidden="true"></i>', '←')
    html = html.replace('assets/motion.js" defer', 'assets/motion.js?v=4" defer')
    html = html.replace('<script src="%sassets/app.js?v=5" defer></script>' % ROOT,
                        '<script src="%sassets/app.js?v=5" defer></script>'
                        '<script src="%sassets/hits.js?v=2" defer></script>' % (ROOT, ROOT), 1)
    return html


def fmt(n):
    if n is None:
        return None
    if isinstance(n, float):
        return ("%.1f" % n).rstrip('0').rstrip('.')
    return f"{n:,}".replace(",", "٬")


def card(mk, m):
    tag = f'<span class="tag ready">{fmt(m["acc"])}ث</span>' if m["acc"] is not None else ''
    return (f'<a class="row" href="../cars/{m["slug"]}/">\n'
            f'<span class="n">{mk["ar"][:2]}</span>\n'
            f'<div><h4>{mk["ar"]} {m["ar"]}</h4>\n'
            f'<p>{BODY_AR.get(m["body"], m["body"])} · {m["year"]} · {m["eng"]} · {m["hp"]} حصان · {m["gear"]}</p></div>\n'
            f'{tag}</a>')


def build(slug, source=None, source_gen=None, anchor=None, source_name=None, source_host=None):
    by = {m["slug"]: (mk, m) for mk in catalog.MAKES for m in mk["models"]}
    if slug not in by:
        print("not in catalog:", slug)
        return False
    mk, m = by[slug]
    title = f"{mk['ar']} {m['ar']} — {gen.SITE}"
    desc = f"مواصفات {mk['ar']} {m['ar']} {m['year']} وأرقامها، ومجسم 3D بأبعادها."
    html = (gen.head(title, desc, ROOT, "cars") + gen.nav("cars", ROOT)
            + cars.model_page(mk, m, gen.head, gen.nav, gen.footer, ROOT) + gen.footer(ROOT))
    html = modernize(html)
    if source:
        gen_note = f" ({source_gen})" if source_gen else ""
        site_name = source_name or "ويكيبيديا"
        host = source_host or "en.wikipedia.org"
        note = (f'<p class="note-small" id="src">مصدر الأرقام: {site_name}'
                f'{gen_note}، <a href="{source}" rel="noopener" target="_blank">{host}</a>، '
                'مراجَعة 25 ديسمبر 2026. النسخة المصرية قد تختلف في التجهيز، والأبعاد واحدة.</p>\n')
        i = html.find('<h2 id="sim"')
        if i > 0:
            html = html[:i] + note + html[i:]
    d = pathlib.Path("cars") / slug
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(html, encoding="utf-8")

    # card in the catalog index
    ip = pathlib.Path("cars/index.html")
    s = ip.read_text(encoding="utf-8")
    if f'href="../cars/{slug}/"' not in s:
        if anchor:
            a = f'<a class="row" href="../cars/{anchor}/">'
            i = s.find(a)
            if i > 0:
                j = s.find('</a>', i) + 4
                s = s[:j] + card(mk, m) + s[j:]
            else:
                anchor = None
        if not anchor:
            i = s.find('</div>', s.find('id="carsrows"'))
            s = s[:i] + card(mk, m) + s[i:]
        # make chip for a brand new make
        if f'data-make="{mk["slug"]}"' not in s:
            chips = list(re.finditer(r'<button class="chip mk" data-make="[a-z]+">[^<]*</button>', s))
            if chips:
                e = chips[-1].end()
                s = s[:e] + f'<button class="chip mk" data-make="{mk["slug"]}">{mk["ar"]}</button>' + s[e:]
        ip.write_text(s, encoding="utf-8")
    print("built", slug)
    return True


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("models", nargs="+", help="slug or slug:anchor-slug")
    ap.add_argument("--source", default=None)
    ap.add_argument("--source-gen", default=None)
    ap.add_argument("--source-name", default=None)
    ap.add_argument("--source-host", default=None)
    a = ap.parse_args()
    ok = 0
    for spec in a.models:
        if ":" in spec:
            slug, anchor = spec.split(":", 1)
        else:
            slug, anchor = spec, None
        ok += 1 if build(slug, a.source, a.source_gen, anchor, a.source_name, a.source_host) else 0
    print("done", ok)
