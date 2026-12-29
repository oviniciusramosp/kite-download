// Fotografa o filme quadro a quadro. Uso:
//   node gravar.js <filme.html> <saida.mp4> <início> <fim> [quadros por segundo] [escala]   grava um trecho
//   node gravar.js <filme.html> <pasta> fotos 1.5,3,8.2 [escala]                            só alguns quadros, em png
//   node gravar.js <filme.html> <eventos.json> eventos                                      os tempos dos efeitos, para a trilha
const { chromium } = require('playwright'), { spawn } = require('child_process'), fs = require('fs'), path = require('path');
(async () => {
  const [, , pag, saida, a, b, c, d] = process.argv, modo = a === 'fotos' || a === 'eventos' ? a : 'video';
  const Q = modo === 'video' ? +(c || 60) : 60, esc = +(modo === 'fotos' ? c || 1 : d || 2);
  const nav = await chromium.launch(), p = await nav.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: esc });
  p.on('pageerror', e => { console.error('erro na página:', e.message); process.exitCode = 1; }); p.on('console', m => m.type() === 'error' && console.error(m.text()));
  await p.goto('file://' + path.resolve(pag)); await p.evaluate(() => Promise.all([document.fonts.ready, ...[...document.images].map(i => i.decode().catch(() => {}))]));
  const D = await p.evaluate(() => window.DURACAO), anda = (i, j) => p.evaluate(async ([i, j, Q]) => { for (let n = i; n < j; n++) await window.passo(n * 1000 / Q); }, [i, j, Q]);
  if (modo === 'eventos') { await anda(0, Math.round(D * Q)); fs.writeFileSync(saida, JSON.stringify({ duracao: D, eventos: await p.evaluate(() => window.eventos) })); }
  else if (modo === 'fotos') {
    fs.mkdirSync(saida, { recursive: true }); let n = 0;
    for (const t of b.split(',').map(Number).sort((x, y) => x - y)) { const m = Math.round(t * Q) + 1; await anda(n, m); n = m; await p.screenshot({ path: `${saida}/${t.toFixed(2).padStart(5, '0')}.png` }); }
  } else {
    const i0 = Math.round(+a * Q), i1 = Math.round(Math.min(+b, D) * Q);
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', Q, '-c:v', 'mjpeg', '-i', '-', '-vf', 'scale=1920:1080:flags=lanczos+accurate_rnd+full_chroma_int:out_color_matrix=bt709:out_range=tv,format=yuv444p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '8', saida], { stdio: ['pipe', 'inherit', 'inherit'] });
    await anda(0, i0);
    for (let i = i0; i < i1; i++) { await anda(i, i + 1); const f = await p.screenshot({ type: 'jpeg', quality: 97 }); if (!ff.stdin.write(f)) await new Promise(ok => ff.stdin.once('drain', ok)); }
    ff.stdin.end(); await new Promise(ok => ff.on('close', ok));
  }
  await nav.close();
})();
