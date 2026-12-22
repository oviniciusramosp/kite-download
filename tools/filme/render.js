// Desenha o filme quadro a quadro e grava o vídeo mudo.
// Uso: node render.js <en|pt> <saida.mp4> [fps] [processos]      o vídeo
//      node render.js <en|pt> --quadros <pasta> <t1,t2,...>      só esses segundos, em JPEG, para conferir
//      node render.js <en|pt> --sons <saida.json>                os efeitos sonoros e a hora de cada um
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { spawn, execFileSync } = require('child_process');
const tempos = require('./tempos');
const [lang, out, ...resto] = process.argv.slice(2), dir = __dirname;
const T = tempos(lang);
const J = JSON.parse(execFileSync('python3', [path.join(dir, 'janelas.py'), lang], { maxBuffer: 1 << 28 }));

async function abre() {
  const browser = await chromium.launch({ // Um ladrilho só por quadro: com os pequenos, as sombras grandes saem com emendas.
    args: ['--allow-file-access-from-files', '--run-all-compositor-stages-before-draw', '--disable-checker-imaging', '--disable-partial-raster', '--force-gpu-mem-available-mb=2048', '--default-tile-width=4096', '--default-tile-height=4096', '--max-untiled-layer-width=4096', '--max-untiled-layer-height=4096'] });
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  page.on('pageerror', e => { console.error('erro na página:', e.message); process.exitCode = 1; });
  await page.addInitScript(([t, j]) => { window.__T = t; window.__J = j; }, [T, J]);
  await page.goto('file://' + path.join(dir, 'filme.html'));
  await page.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.decode().catch(() => {}))); });
  return { browser, page };
}
// Anda sem fotografar até o quadro n: os cliques e as transições dependem de tudo que veio antes.
const anda = (page, de, ate, fps) => page.evaluate(([a, b, f]) => { for (let i = a; i < b; i++) window.render(i / f); }, [de, ate, fps]);
const foto = (page, i, fps) => page.evaluate(t => window.render(t), i / fps).then(() => page.screenshot({ type: 'jpeg', quality: 95 }));

(async () => {
  if (out === '--sons') {
    const { browser, page } = await abre();
    fs.writeFileSync(resto[0], JSON.stringify(await page.evaluate(() => window.__sons)));
    return browser.close();
  }
  if (out === '--quadros') {
    const fps = 30, { browser, page } = await abre(); let n = 0;
    fs.mkdirSync(resto[0], { recursive: true });
    for (const t of resto[1].split(',').map(Number).sort((a, b) => a - b)) {
      const i = Math.round(t * fps); await anda(page, n, i, fps); n = i;
      fs.writeFileSync(path.join(resto[0], `${lang}-${t.toFixed(2).padStart(6, '0')}.jpg`), await foto(page, i, fps));
    }
    return browser.close();
  }
  const fps = +(resto[0] || 30), procs = +(resto[1] || 4), total = Math.round(T.dur * fps), partes = [];
  await Promise.all(Array.from({ length: procs }, async (_, k) => {
    const de = Math.round(total * k / procs), ate = Math.round(total * (k + 1) / procs), arq = `${out}.${k}.mp4`;
    partes[k] = arq;
    const { browser, page } = await abre();
    await anda(page, 0, de, fps);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
      '-vf', 'scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int+full_chroma_inp+bicubic', '-c:v', 'libx264', '-preset', 'slow', '-crf', '23', '-pix_fmt', 'yuv420p',
      '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-threads', '1', arq], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let i = de; i < ate; i++) if (!ff.stdin.write(await foto(page, i, fps))) await new Promise(r => ff.stdin.once('drain', r));
    ff.stdin.end(); await new Promise(r => ff.on('close', r)); await browser.close();
  }));
  fs.writeFileSync(out + '.txt', partes.map(p => `file '${path.resolve(p)}'`).join('\n'));
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', out + '.txt', '-c', 'copy', '-movflags', '+faststart', out]);
  [...partes, out + '.txt'].forEach(p => fs.unlinkSync(p));
  console.error(lang, total, 'quadros,', T.dur.toFixed(1), 's');
})();
