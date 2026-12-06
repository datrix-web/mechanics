# -*- coding: utf-8 -*-
"""Build a lesson video out of real photographs: slow push/pan, Arabic captions, our narration."""
import json, os, subprocess, sys

W, H, FPS = 1920, 1080, 30

def ass_time(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def build_ass(lines, dur, path, font="Noto Sans Arabic"):
    total = sum(len(l) for l in lines) or 1
    t = 0.3
    out = [f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{font},54,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,0,0,0,0,100,100,0,0,1,3.2,1.4,2,120,120,74,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""]
    for line in lines:
        share = (dur - 0.6) * len(line) / total
        start, end = t, min(dur - 0.2, t + share - 0.08)
        out.append(f"Dialogue: 0,{ass_time(start)},{ass_time(end)},Cap,,0,0,0,,{line}")
        t += share
    open(path, "w", encoding="utf-8").write("\n".join(out) + "\n")

def build(images, audio, out, caption_lines, workdir="/tmp/pv"):
    os.makedirs(workdir, exist_ok=True)
    dur = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",audio],
                               capture_output=True, text=True).stdout.strip())
    n = len(images); seg = dur / n; parts = []
    for i, img in enumerate(images):
        p = os.path.join(workdir, f"s{i}.mp4")
        if i % 2 == 0:
            z = "zoompan=z='min(zoom+0.0009,1.18)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
        else:
            z = f"zoompan=z='1.14':x='(iw-iw/zoom)*on/{max(1,int(seg*FPS))}':y='ih/2-(ih/zoom/2)'"
        vf = (f"scale={int(W*1.3)}:-2,{z}:d={int(seg*FPS)}:s={W}x{H}:fps={FPS},"
              f"eq=contrast=1.06:saturation=0.96,vignette=PI/5")
        subprocess.run(["ffmpeg","-y","-v","error","-loop","1","-i",img,"-t",f"{seg:.3f}",
                        "-vf",vf,"-an","-c:v","libx264","-crf","18","-pix_fmt","yuv420p",p],check=True)
        parts.append(p)
    lst = os.path.join(workdir, "list.txt")
    open(lst,"w").write("\n".join(f"file '{p}'" for p in parts))
    ass = os.path.join(workdir, "cap.ass")
    build_ass(caption_lines, dur, ass)
    subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",lst,"-i",audio,
                    "-vf",f"subtitles={ass}:fontsdir=/usr/share/fonts/truetype/noto",
                    "-map","0:v","-map","1:a","-c:v","libx264","-crf","20","-pix_fmt","yuv420p",
                    "-c:a","aac","-b:a","128k","-shortest","-movflags","+faststart",out],check=True)
    return dur

def dur_of(audio):
    return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",audio],
                                capture_output=True, text=True).stdout.strip())

def seg_one(img, i, seg, workdir="/tmp/pv"):
    os.makedirs(workdir, exist_ok=True)
    p = os.path.join(workdir, f"s{i}.mp4")
    if i % 2 == 0:
        z = "zoompan=z='min(zoom+0.0009,1.18)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
    else:
        z = f"zoompan=z='1.14':x='(iw-iw/zoom)*on/{max(1,int(seg*FPS))}':y='ih/2-(ih/zoom/2)'"
    vf = (f"scale={int(W*1.3)}:-2,{z}:d={int(seg*FPS)}:s={W}x{H}:fps={FPS},"
          f"eq=contrast=1.06:saturation=0.96,vignette=PI/5")
    subprocess.run(["ffmpeg","-y","-v","error","-loop","1","-i",img,"-t",f"{seg:.3f}",
                    "-vf",vf,"-an","-c:v","libx264","-crf","18","-pix_fmt","yuv420p",p],check=True)
    return p

def finalize(cfg, workdir="/tmp/pv"):
    d = dur_of(cfg["audio"]); n = len(cfg["images"])
    parts = [os.path.join(workdir, f"s{i}.mp4") for i in range(n)]
    for p in parts:
        if not os.path.exists(p): raise SystemExit("missing segment " + p)
    lst = os.path.join(workdir, "list.txt")
    open(lst,"w").write("\n".join(f"file '{p}'" for p in parts))
    ass = os.path.join(workdir, "cap.ass")
    build_ass(cfg["captions"], d, ass)
    subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",lst,"-i",cfg["audio"],
                    "-vf",f"subtitles={ass}:fontsdir=/usr/share/fonts/truetype/noto",
                    "-map","0:v","-map","1:a","-c:v","libx264","-crf","20","-pix_fmt","yuv420p",
                    "-c:a","aac","-b:a","128k","-shortest","-movflags","+faststart",cfg["out"]],check=True)
    return d

if __name__ == "__main__":
    cfg = json.load(open(sys.argv[1]))
    if len(sys.argv) > 2 and sys.argv[2] == "final":
        d = finalize(cfg); print(json.dumps({"out": cfg["out"], "seconds": round(d,1)}))
    else:
        idx = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else list(range(len(cfg["images"])))
        d = dur_of(cfg["audio"]); seg = d / len(cfg["images"])
        for i in idx:
            seg_one(cfg["images"][i], i, seg); print("seg", i, "done")
