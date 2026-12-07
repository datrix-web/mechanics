# -*- coding: utf-8 -*-
"""Build the scanners-guide lesson video from real photographs, with captions and callouts."""
import os, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import photovid as PV          # noqa: E402
import callouts as CO          # noqa: E402

W, H, FPS = 1920, 1080, 30
WORK = "/tmp/pvsg"
AUDIO = "audio/scanners-guide.mp3"
OUT = "media/scanners-guide.mp4"

IMAGES = [
    "media/obd/bluetooth-elm327-obd2-scanner-img-6320.jpg",
    "media/obd/maxscan-oe509-img08.jpg",
    "media/obd/maxscan-oe509-img10.jpg",
    "media/obd/obd2-datenanzeigee.jpg",
    "media/obd/maxscan-oe509-img06.jpg",
    "media/obd/2016-07-odb-ii-connector-01.jpg",
]

CAPTIONS = [
    "السكانر مش جهاز واحد: قارئ رخيص، وجهاز ورشة، وجهاز وكيل.",
    "القارئ الرخيص بيقرا أكواد المحرك والانبعاثات بس، ويمسحها.",
    "جهاز الورشة بيقرا كل الوحدات: الفرامل والإيرباج والفتيس.",
    "والبيانات الحية هي اللي بتقولك السبب، مش الكود لوحده.",
    "وجهاز الوكيل بيزيد الاختبار في الاتجاهين والبرمجة والتكيف.",
    "ولو الوظيفة مش مدعومة، فده مش عطل في العربية: الجهاز مش عنده بروتوكول الشركة.",
]

CALLOUTS = [
    dict(start=1.0,  end=12.8, text="قارئ أكواد", label=(520, 240), point=(900, 500)),
    dict(start=14.7, end=26.5, text="أكواد المحرك بس", label=(520, 820), point=(1000, 500)),
    dict(start=28.4, end=40.2, text="كل الوحدات", label=(1330, 300), point=(1000, 520)),
    dict(start=42.2, end=54.0, text="بيانات حية", label=(1620, 600), point=(1490, 740)),
    dict(start=56.0, end=67.8, text="اختبار وبرمجة", label=(520, 260), point=(1000, 540)),
    dict(start=69.5, end=81.5, text="الوظيفة مش مدعومة", label=(520, 800), point=(1430, 560)),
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
                    "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "30",
                    "-threads", "2", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k",
                    "-shortest", "-movflags", "+faststart", OUT], check=True)
    print("final", OUT, dur_of(OUT), "s")


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "seg":
        seg(int(sys.argv[2]))
    elif mode == "final":
        final()
