// Monta o filme: a interface real nas janelas, o render 3D por cima e os títulos no idioma.
// Uso: node compor.js <en|pt> <pasta dos quadros 3D> <pasta das telas> <saida.mp4> [de] [ate]   ou   ... --foto <t,t,t> <pasta>
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const [lang, pasta, ui, saida, a1, a2] = process.argv.slice(2), R = JSON.parse(fs.readFileSync(path.join(__dirname, 'roteiro.json')));
const U = f => 'file://' + path.resolve(f), telas = {}, filmes = {};
for (const c of R.cenas) if (c.ui) {
  telas[c.id] = JSON.parse(fs.readFileSync(path.join(pasta, c.id, 'telas.json')));
  for (const u of Object.values(c.ui)) if (u.filme) filmes[u.filme] = fs.readdirSync(path.join(ui, `${u.filme}-${lang}`)).map(f => parseInt(f)).sort((a, b) => a - b);
}
function arqs(l) {
  const o = {};
  for (const { id, t } of l) {
    const c = R.cenas.find(c => c.id === id), n = Math.round(c.dur * R.fps); let f = Math.min(n - 1, Math.round(t * R.fps)), q;
    q = path.join(pasta, id, String(f).padStart(4, '0') + '.png'); o[id] = { q: U(q) };
    for (const u of Object.values(c.ui || {})) {
      if (u.filme) { const ms = (u.de + t * u.vel) * 1000, L = filmes[u.filme]; const k = L.reduce((m, x) => Math.abs(x - ms) < Math.abs(m - ms) ? x : m, L[0]); o[id].ui = U(path.join(ui, `${u.filme}-${lang}`, String(k).padStart(5, '0') + '.jpg')); }
    }
  }
  return o;
}
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto(U(path.join(__dirname, 'compor.html'))); const dur = await p.evaluate(([r, l, t]) => monta(r, l, t), [R, lang, telas]); await p.evaluate(() => document.fonts.ready);
  const pinta = async t => { const l = await p.evaluate(t => cenas(t), t); await p.evaluate(([t, a]) => pinta(t, a), [t, arqs(l)]); };
  if (saida === '--foto') {
    fs.mkdirSync(a2, { recursive: true });
    for (const t of a1.split(',').map(Number)) { await pinta(t); await p.screenshot({ path: path.join(a2, `${lang}-${t.toFixed(2).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 92 }); }
  } else {
    const de = Math.round((+a1 || 0) * R.fps), ate = Math.round((a2 ? +a2 : dur) * R.fps);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(R.fps), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '14', '-threads', '1', '-pix_fmt', 'yuv420p', saida], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let i = de; i < ate; i++) { await pinta(i / R.fps); const buf = await p.screenshot({ type: 'jpeg', quality: 97 }); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }
  console.log('pronto', lang, dur); await b.close();
})();
