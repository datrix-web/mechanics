# -*- coding: utf-8 -*-
"""Arabic callout labels drawn with libass (real Arabic shaping), each with a pointer
line and a dot on the part it names. Used on top of the photo video.

Each callout: start, end, text, label anchor (x,y in 1920x1080), and the part it points at.
"""
import math

W, H = 1920, 1080
BOX_COL = "&H00241A10"   # dark box (BGR), slightly blue-black
ACCENT = "&H00C8B43C"    # cyan-ish accent (BGR for #3CB4C8)


def ass_time(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def line_poly(x1, y1, x2, y2, w=5):
    """A thin rectangle from (x1,y1) to (x2,y2) as an ASS drawing polygon."""
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L * w / 2, dx / L * w / 2
    pts = [(x1 + nx, y1 + ny), (x2 + nx, y2 + ny), (x2 - nx, y2 - ny), (x1 - nx, y1 - ny)]
    return "m " + " l ".join(f"{int(px)} {int(py)}" for px, py in pts) + " c"


def circle_poly(cx, cy, r=8):
    """A small filled circle as four bezier arcs."""
    k = r * 0.5523
    return (f"m {int(cx)} {int(cy - r)} "
            f"b {int(cx + k)} {int(cy - r)} {int(cx + r)} {int(cy - k)} {int(cx + r)} {int(cy)} "
            f"b {int(cx + r)} {int(cy + k)} {int(cx + k)} {int(cy + r)} {int(cx)} {int(cy + r)} "
            f"b {int(cx - k)} {int(cy + r)} {int(cx - r)} {int(cy + k)} {int(cx - r)} {int(cy)} "
            f"b {int(cx - r)} {int(cy - k)} {int(cx - k)} {int(cy - r)} {int(cx)} {int(cy - r)} c")


def build(callouts, path, fade=0.35):
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Callout,Noto Sans Arabic,42,&H00FFFFFF,&H00FFFFFF,{BOX_COL},&H00000000,0,0,0,0,100,100,0,0,3,16,0,5,0,0,0,1
Style: Line,Noto Sans Arabic,10,{ACCENT},{ACCENT},{ACCENT},&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    for c in callouts:
        t0, t1 = c["start"], c["end"]
        lx, ly = c["label"]
        px, py = c["point"]
        # pointer starts just outside the label box, towards the part
        dx, dy = px - lx, py - ly
        L = math.hypot(dx, dy) or 1
        sx, sy = lx + dx / L * 26, ly + dy / L * 26
        fadein = f"\\fad({int(fade*1000)},300)"
        ev.append(f"Dialogue: 1,{ass_time(t0)},{ass_time(t1)},Line,,0,0,0,,"
                  f"{{\\an7\\pos(0,0){fadein}\\p1}}{line_poly(sx, sy, px, py)}{{\\p0}}")
        ev.append(f"Dialogue: 2,{ass_time(t0)},{ass_time(t1)},Line,,0,0,0,,"
                  f"{{\\an7\\pos(0,0){fadein}\\p1}}{circle_poly(px, py)}{{\\p0}}")
        ev.append(f"Dialogue: 3,{ass_time(t0)},{ass_time(t1)},Callout,,0,0,0,,"
                  f"{{\\pos({int(lx)},{int(ly)}){fadein}}}{c['text']}")
    open(path, "w", encoding="utf-8").write(head + "\n".join(ev) + "\n")
    return path
