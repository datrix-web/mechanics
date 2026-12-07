#!/usr/bin/env python3
"""Trace a car's shape off a real photo.

Three views feed the body builder:
  side  -> the top outline (bonnet, screen base, roof, rear glass, boot) as height fractions
  front -> the body's width at each height, and how much narrower the greenhouse is than the body
  plan  -> the body's width at each point along the length (nose and tail taper)

Usage:
  python3 tools/trace.py side  photo.jpg  out_side.json  [--overlay out.png]
  python3 tools/trace.py front photo.jpg  out_front.json [--overlay out.png]
  python3 tools/trace.py plan  photo.jpg  out_plan.json  [--overlay out.png]

Each command writes a JSON array plus, with --overlay, a picture with the traced edge drawn on the
photo so the trace can be checked by eye before it is used. Photos must be clean side-on, head-on
or overhead shots of the car; anything at an angle will trace a distorted shape, so check the
overlay first.
"""
import json
import sys

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage


def car_mask(path, white_only=False):
    """Largest bright, low-saturation blob: works for white and silver cars on most backgrounds.
    For dark cars pass --white-only off and lower the brightness floor with --floor."""
    a = np.asarray(Image.open(path).convert("RGB")).astype(np.float32)
    mx = a.max(2)
    mn = a.min(2)
    sat = (mx - mn) / np.maximum(mx, 1)
    floor = 150 if white_only else 95
    mask = ((mx > floor) & (sat < 0.25)).astype(np.uint8)
    lab, n = ndimage.label(mask)
    if n == 0:
        raise SystemExit("nothing bright enough to trace: try a photo with a lighter car")
    sizes = ndimage.sum(mask, lab, range(1, n + 1))
    mask = (lab == (int(np.argmax(sizes)) + 1)).astype(np.uint8)
    return ndimage.binary_fill_holes(mask).astype(np.uint8), a


def bbox(m):
    ys, xs = np.nonzero(m)
    return xs.min(), xs.max(), ys.min(), ys.max()


def side_profile(m, n_pts=21):
    x0, x1, y0, y1 = bbox(m)
    ground, carh = y1, y1 - y0
    prof = []
    for i in range(n_pts):
        t = i / (n_pts - 1)
        x = int(round(x0 + t * (x1 - x0)))
        col = np.nonzero(m[:, x])[0]
        if len(col) == 0:
            continue
        prof.append([round(t, 3), round(float((ground - col.min()) / carh), 3)])
    return prof, (x0, x1, y0, y1)


def front_profile(m, n_pts=13):
    """Width of the silhouette at each height, from the ground up, as a fraction of max width."""
    x0, x1, y0, y1 = bbox(m)
    h = y1 - y0
    widths = []
    for i in range(n_pts):
        u = i / (n_pts - 1)                       # 0 = ground, 1 = roof
        y = int(round(y1 - u * h))
        row = np.nonzero(m[y, :])[0]
        widths.append((round(u, 3), int(row.min()), int(row.max()), int(row.max() - row.min())))
    wmax = max(w for _, _, _, w in widths) or 1
    return [[u, round(w / wmax, 3)] for u, _, _, w in widths], (x0, x1, y0, y1)


def plan_profile(m, n_pts=15):
    """Width of the silhouette at each point along the length, front (t=0) to rear (t=1)."""
    x0, x1, y0, y1 = bbox(m)
    widths = []
    for i in range(n_pts):
        t = i / (n_pts - 1)
        x = int(round(x0 + t * (x1 - x0)))
        col = np.nonzero(m[:, x])[0]
        widths.append((t, 0 if len(col) == 0 else int(col.max() - col.min())))
    wmax = max(w for _, w in widths) or 1
    return [[round(t, 3), round(w / wmax, 3)] for t, w in widths], (x0, x1, y0, y1)


def overlay(path, m, box, out):
    im = Image.open(path).convert("RGB")
    x0, x1, y0, y1 = box
    edges = m - np.roll(m, 1, 0)
    yy, xx = np.nonzero(edges)
    for X, Y in zip(xx, yy):
        im.putpixel((int(X), int(Y)), (255, 40, 40))
    d = ImageDraw.Draw(im)
    d.rectangle([x0, y0, x1, y1], outline=(255, 255, 255), width=1)
    d.text((x0 + 6, max(4, y0 - 16)), "red = traced edge  box = traced extent", fill=(255, 255, 255))
    im.save(out)


def main():
    if len(sys.argv) < 4:
        raise SystemExit(__doc__)
    kind, src, dst = sys.argv[1], sys.argv[2], sys.argv[3]
    out = None
    if "--overlay" in sys.argv:
        out = sys.argv[sys.argv.index("--overlay") + 1]
    white_only = "--dark-car" not in sys.argv
    m, _ = car_mask(src, white_only=white_only)
    if kind == "side":
        data, box = side_profile(m)
    elif kind == "front":
        data, box = front_profile(m)
    elif kind == "plan":
        data, box = plan_profile(m)
    else:
        raise SystemExit("kind must be side, front or plan")
    json.dump(data, open(dst, "w"))
    if out:
        overlay(src, m, box, out)
    print(kind, len(data), "points ->", dst, ("overlay " + out) if out else "")


if __name__ == "__main__":
    main()
