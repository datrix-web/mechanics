# -*- coding: utf-8 -*-
"""Build the dtc-reading lesson video from real photographs of a scan tool, with captions and callouts.

Usage:
  python3 render/dtc_build.py seg N
  python3 render/dtc_build.py final
"""
import os, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import photovid as PV          # noqa: E402
import callouts as CO          # noqa: E402

W, H, FPS = 1920, 1080, 30
WORK = "/tmp/pvd"
AUDIO = "audio/dtc-reading.mp3"
OUT = "media/dtc-reading.mp4"

IMAGES = [
    "media/obd/2016-07-odb-ii-connector-01.jpg",   # the port under the dash
    "media/obd/maxscan-oe509-img91.jpg",           # the 16-pin plug
    "media/obd/maxscan-oe509-img06.jpg",           # scanner with cable and plug
    "media/obd/maxscan-oe509-img08.jpg",           # scanner menu screen
    "media/obd/obd2-datenanzeigee.jpg",            # live data screen
    "media/obd/maxscan-oe509-img10.jpg",           # scanner and plug together
]

CAPTIONS = [
    "الكود عنوان، مش تشخيص. P0171 معناها خليط فقير في البنك الأول.",
    "مش معناها غيّر حساس الأكسجين. الكود بيحدد الدايرة، وإنت اللي بتحدد القطعة.",
    "وحدة الكنترول بتقارن قراءات، ولما قراءة تخرج عن المدى المسموح بتطلّع كود.",
    "الحرف الأول بيقولك النظام: نقل الحركة، أو الهيكل والفرامل، أو البودي، أو شبكة الاتصال.",
    "وفي كود المسفاير، الرقم الأخير هو رقم السلندر.",
    "الكود بيتسجل على مراحل: معلّق، وبعد دورتين قيادة مؤكد، وبعدها اللمبة بتولّع.",
    "والفريز فريم، صورة الأرقام لحظة ظهور الكود، أهم من الكود نفسه.",
    "امسح الكود بعد الإصلاح بس. المسح قبل الفحص بيمسح الدليل.",
]

CALLOUTS = [
    dict(start=1.0,  end=9.0,  text="منفذ الفحص تحت الطابلوة", label=(560, 820), point=(1430, 560)),
    dict(start=10.0, end=18.0, text="16 طرف", label=(560, 260), point=(980, 540)),
    dict(start=19.0, end=27.0, text="الجهاز والكابل", label=(1350, 300), point=(900, 560)),
    dict(start=28.0, end=36.5, text="قائمة الجهاز", label=(520, 780), point=(960, 430)),
    dict(start=37.0, end=46.0, text="البيانات الحية", label=(1300, 300), point=(950, 560)),
    dict(start=46.2, end=50.0, text="قراءات وحدة الكنترول", label=(520, 780), point=(900, 660)),
    dict(start=51.0, end=56.4, text="امسح بعد الإصلاح بس", label=(960, 220), point=(900, 620)),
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
