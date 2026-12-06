const puppeteer = require('puppeteer-core');
const fs = require('fs'), path = require('path'), http = require('http'), url = require('url');
const ROOT = '/downloads/mechanics';
const MIME = { '.html':'text/html', '.js':'text/javascript', '.json':'application/json', '.hdr':'application/octet-stream', '.png':'image/png', '.css':'text/css', '.jpg':'image/jpeg' };

function serve() {
  return new Promise(res => {
    const s = http.createServer((req, rq) => {
      const p = path.join(ROOT, decodeURIComponent(url.parse(req.url).pathname));
      fs.readFile(p, (e, d) => {
        if (e) { rq.writeHead(404); return rq.end('nf'); }
        rq.writeHead(200, { 'Content-Type': MIME[path.extname(p)] || 'application/octet-stream' });
        rq.end(d);
      });
    });
    s.listen(0, '127.0.0.1', () => res(s));
  });
}

(async () => {
  const [,, pagePath, outDir, frames, w, h, fps, fromSec, toSec] = process.argv;
  const N = parseInt(frames, 10), W = parseInt(w, 10), H = parseInt(h, 10), FPS = parseInt(fps, 10);
  const t0s = parseFloat(fromSec || '0'), t1s = parseFloat(toSec || String(N / FPS));
  fs.mkdirSync(outDir, { recursive: true });
  const srv = await serve();
  const port = srv.address().port;
  const browser = await puppeteer.launch({
    executablePath: '/usr/bin/google-chrome',
    headless: 'new',
    args: ['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
           '--hide-scrollbars', `--window-size=${W},${H}`],
  });
  const page = await browser.newPage();
  await page.setViewport({ width: W, height: H, deviceScaleFactor: 1 });
  page.on('pageerror', e => console.error('PAGEERROR:', e.message));
  await page.goto(`http://127.0.0.1:${port}${pagePath}`, { waitUntil: 'load' });
  await page.waitForFunction('window.__ready === true', { timeout: 45000 });
  const t0 = Date.now();
  for (let i = 0; i < N; i++) {
    const t = t0s + (t1s - t0s) * (i / Math.max(1, N - 1));
    await page.evaluate((tt) => window.__frame(tt), t);
    await page.screenshot({ path: path.join(outDir, `f${String(i).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 94 });
  }
  const ms = Date.now() - t0;
  await browser.close(); srv.close();
  console.log(JSON.stringify({ frames: N, seconds: +(ms / 1000).toFixed(1), msPerFrame: Math.round(ms / N), w: W, h: H, fps: FPS }));
})();
