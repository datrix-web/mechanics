# -*- coding: utf-8 -*-
"""Build the transmission-faults lesson video from real photographs, with captions and callouts.

Usage:
  python3 render/trans_build.py seg N     # build one segment
  python3 render/trans_build.py final     # concat + captions + callouts + narration
"""
import os, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import photovid as PV          # noqa: E402
import callouts as CO          # noqa: E402

W, H, FPS = 1920, 1080, 30
WORK = "/tmp/pvt"
AUDIO = "audio/transmission-faults.mp3"
OUT = "media/transmission-faults.mp4"

# Four real parts, six shots: the gearbox cutaway and the clutch carry two shots each
# because they are the parts the narration spends the most time on.
IMAGES = [
    "media/trans/gearbox.jpg",
    "media/trans/clutch.jpg",
    "media/trans/synchronizer.jpg",
    "media/trans/cv-joint.jpg",
    "media/trans/gearbox.jpg",
    "media/trans/clutch.jpg",
]

CAPTIONS = [
    "أغلب أعطال الفتيس الأوتوماتيك بتبدأ من حرارة أو مستوى سائل غلط.",
    "السائل بيشتغل هيدروليكي، بينقل الضغط، وبيبرّد، وبيزيّت.",
    "اقرا لون السائل الأول: أحمر شفاف سليم، وبني غامق محروق يعني حرارة عالية.",
    "أسود فيه رايش يعني تلف ميكانيكي، والفتيس محتاج فك.",
    "بعد اللون، الضغط: كل حاجة الفتيس بيعملها بتتنفذ بضغط زيت.",
    "لو الضغط أقل من المطلوب، النقلات هتزحلق مهما غيّرت قطع.",
    "الاختبار الصح: قياس ضغط الخط عند السلانسيه وعند الحمل، ومقارنته بجدول الشركة.",
    "بعد كده الأكواد: تأخير في التعشيق، زحلقة على التاني، نقلة خشنة من الأول للتاني.",
    "دخول وضع الطوارئ واهتزاز على سرعة ثابتة، كل عرض ليه احتمال مختلف.",
]

CALLOUTS = [
    dict(start=1.0,  end=8.0,  text="التروس", label=(560, 260), point=(980, 520)),
    dict(start=8.2,  end=11.2, text="عمود الخرج", label=(1400, 700), point=(1500, 620)),
    dict(start=12.0, end=17.0, text="قرص الكلتش", label=(520, 780), point=(960, 560)),
    dict(start=17.2, end=22.5, text="السوسته الدبرياج", label=(1300, 260), point=(980, 470)),
    dict(start=23.0, end=28.5, text="حلقة التزامن", label=(560, 300), point=(1000, 540)),
    dict(start=28.7, end=33.8, text="سنة الحلقة", label=(1300, 760), point=(980, 620)),
    dict(start=34.5, end=40.0, text="الكوبلن", label=(520, 300), point=(980, 560)),
    dict(start=40.2, end=45.2, text="الرمان بلي", label=(1350, 300), point=(900, 520)),
    dict(start=46.0, end=51.0, text="التروس بضغط الزيت", label=(560, 780), point=(1000, 560)),
    dict(start=51.2, end=56.5, text="عمود الخرج", label=(1350, 760), point=(1500, 620)),
    dict(start=57.0, end=62.5, text="الكلتشات", label=(520, 300), point=(980, 560)),
    dict(start=62.7, end=67.6, text="قرص الكلتش", label=(1350, 760), point=(960, 560)),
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
