# -*- coding: utf-8 -*-
"""Build the overheating lesson video from real photographs, with captions and callouts.

Usage:
  python3 render/cooling_build.py seg 0      # build one segment (~10 s of video)
  python3 render/cooling_build.py final      # concat + captions + callouts + narration
"""
import os, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import photovid as PV          # noqa: E402
import callouts as CO          # noqa: E402

W, H, FPS = 1920, 1080, 30
WORK = "/tmp/pvc"
AUDIO = "audio/overheating.mp3"
OUT = "media/overheating.mp4"

IMAGES = [
    "media/cooling/radiator-cap.jpg",
    "media/cooling/coolant-level.jpg",
    "media/cooling/thermostat.jpg",
    "media/cooling/radiator.jpg",
    "media/cooling/gauge.jpg",
]

CAPTIONS = [
    "المحرك مصمم يشتغل بين 85 و95 درجة، وفوق المية الضغط بيرتفع.",
    "العداد على الطابلوة تقريبي، والرقم الحقيقي من حساس حرارة سائل التبريد.",
    "لو عندك سكانر، اقرا الرقم قبل أي حاجة.",
    "ابدأ بالمستوى والغطا، لأن الغطا هو اللي بيحفظ الضغط.",
    "والضغط بيرفع نقطة الغليان لـ125 درجة.",
    "بعده الثرموستات: خرطوم علوي بارد والمحرك سخن يبقى قافل.",
    "وبعده المروحة، والتدفق في الردياتير، وأخيرًا الطرمبة وجوان الرأس.",
    "ولو الحرارة وصلت للأحمر: شغّل التدفئة على سخن، اقف بأمان، وطفّي.",
    "ومتفتحش الغطا وهو سخن.",
]

CALLOUTS = [
    dict(start=1.2,  end=9.0,  text="غطا الضغط", label=(560, 300), point=(1180, 560)),
    dict(start=11.0, end=18.6, text="المستوى واللون", label=(520, 800), point=(1150, 700)),
    dict(start=21.0, end=28.4, text="الثرموستات", label=(600, 220), point=(1050, 560)),
    dict(start=31.0, end=38.2, text="المروحة", label=(1400, 780), point=(1080, 620)),
    dict(start=38.4, end=44.0, text="شبكة الردياتير", label=(420, 760), point=(760, 900)),
    dict(start=46.0, end=48.6, text="المؤشر على 90", label=(560, 300), point=(790, 600)),
    dict(start=48.8, end=51.2, text="والمنطقة الحمرا جنبه", label=(1250, 300), point=(1350, 500)),
]


def dur_of(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                                capture_output=True, text=True).stdout.strip())


def seg(i):
    os.makedirs(WORK, exist_ok=True)
    total = dur_of(AUDIO)
    n = len(IMAGES)
    seg_len = total / n
    img = IMAGES[i]
    p = os.path.join(WORK, "s%d.mp4" % i)
    if i % 2 == 0:
        z = "zoompan=z='min(zoom+0.0009,1.18)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
    else:
        z = f"zoompan=z='1.14':x='(iw-iw/zoom)*on/{max(1, int(seg_len*FPS))}':y='ih/2-(ih/zoom/2)'"
    vf = (f"scale={int(W*1.3)}:-2,{z}:d={int(seg_len*FPS)}:s={W}x{H}:fps={FPS},"
          f"eq=contrast=1.06:saturation=0.96,vignette=PI/5")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-threads", "2", "-filter_threads", "1",
                    "-loop", "1", "-i", img, "-t", f"{seg_len:.3f}", "-vf", vf, "-an",
                    "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", p], check=True)
    print("seg", i, img, f"{seg_len:.2f}s")


def final():
    total = dur_of(AUDIO)
    lst = os.path.join(WORK, "list.txt")
    open(lst, "w").write("\n".join("file '%s'" % os.path.join(WORK, "s%d.mp4" % i) for i in range(len(IMAGES))))
    PV.build_ass(CAPTIONS, total, os.path.join(WORK, "cap.ass"))
    CO.build(CALLOUTS, os.path.join(WORK, "call.ass"))
    fonts = "fontsdir=/usr/share/fonts/truetype/noto"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-threads", "2", "-filter_threads", "1",
                    "-f", "concat", "-safe", "0", "-i", lst, "-i", AUDIO,
                    "-vf", f"subtitles={WORK}/cap.ass:{fonts},subtitles={WORK}/call.ass:{fonts}",
                    "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "26",
                    "-threads", "2", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k",
                    "-shortest", "-movflags", "+faststart", OUT], check=True)
    print("final", OUT, dur_of(OUT), "s")


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "seg":
        seg(int(sys.argv[2]))
    elif mode == "final":
        final()
