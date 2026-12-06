# Own explainer videos: render pipeline

Goal: one 1080p30 H.264 explainer per lesson that has no usable real video, rendered from the
site's own 3D scene, narrated with our mp3, with burned Arabic captions.

## Pipeline (built and measured)
- render/capture.js - node + puppeteer-core driving the installed Chrome
  (--use-gl=angle --use-angle=swiftshader, software WebGL), serving the repo over a local http
  server (file:// blocks ES modules by CORS). For each frame it calls window.__frame(t) on the
  page and screenshots a JPEG.
- A scene page exposes window.__frame(t) and sets window.__ready = true when loaded; all motion is
  a pure function of t, so frames are deterministic and re-renderable.
- Frames -> ffmpeg: libx264 -crf 18 -pix_fmt yuv420p -r 30, audio from audio/<slug>.mp3.
- Captions: ffmpeg has libass (subtitles/ass filters) and Noto Sans Arabic is installed, so the
  Arabic lines are burned with proper shaping. One .ass file per lesson from the narration script.

## Measured throughput (this machine, software WebGL)
- 1280x720, 24 fps: 205 ms/frame
- 1920x1080, 30 fps: 270 ms/frame -> about 8.1 s of render per 1 s of finished video
- 45 s video at 30 fps = 1350 frames = about 6 min render, plus 30-60 s encode and burn-in.
- Full set of 18 lessons at ~45 s each: roughly 2-2.5 hours of machine time, one at a time.

## Quality bar
Parts are modelled procedurally in three.js with PBR metal materials, studio HDRI, contact shadows
and shallow depth of field; a component that cannot read as a physical part does not ship.
