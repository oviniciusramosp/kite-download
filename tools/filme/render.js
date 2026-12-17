// Uso: node render.js <en|pt> <saida.mp4> [fps] [inicio] [fim] [quadros-png]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const [lang = 'en', out = `kite-${lang}.mp4`, fpsArg = '30', fromArg, toArg, pngDir] = process.argv.slice(2);
const fps = +fpsArg;
const dir = __dirname;
const iconDir = path.join(dir, 'node_modules/@tabler/icons/icons/outline');
const ICONS = {};
for (const n of ['sparkles','message-chatbot','notes','language','folders','microphone','lock-password','puzzle','shield-check','fingerprint'])
  ICONS[n] = fs.readFileSync(path.join(iconDir, n + '.svg'), 'utf8').replace(/<!--[\s\S]*?-->/g, '');

// Os nomes do "e muito mais" vêm do Novidades.md do Kite
const nov = fs.readFileSync(process.env.KITE_NOVIDADES || path.join(dir, '../../../kite-browser/Resources/Novidades.md'), 'utf8');
const skip = /Report a Bug|Reportar Bug|Tidier Sidebar|Barra Lateral|Smoother|Mais Fluido|Click Outside|Clique Fora|Double-Click|Duplo Clique|Who Sees|Quem Vê|Like for|Curtida|Kite in Browser|Kite nas Ações|Connect the AIs|Conectar as IAs|More Claude|Mais Contas|Summaries in|Resumos da|Blank New Tab|Nova Aba em Branco|Automatic Picture|Automática|Decoy|Fachada|Vault|Cofre|Chrome|Dark Mode|Modo Escuro|Music|Música|Player|Notification Settings|Ajustes de Notificações|Your Telegram|Sua Conta do Telegram/;
const key = lang === 'pt' ? 'pt: ' : 'en: ';
const seen = new Set();
const FEATURES = nov.split('\n').filter(l => l.startsWith(key)).map(l => l.slice(4).split('|')[0].trim())
  .filter(t => !skip.test(t) && !seen.has(t) && seen.add(t));

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  await page.addInitScript(([l, i, f]) => { window.__LANG = l; window.__ICONS = i; window.__FEATURES = f; }, [lang, ICONS, FEATURES]);
  await page.goto('file://' + path.join(dir, 'reveal.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);
  const dur = await page.evaluate(() => window.DURATION);
  const from = fromArg ? +fromArg : 0, to = toArg ? +toArg : dur;
  const frames = Math.round((to - from) * fps);
  let ff;
  if (!pngDir) {
    ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'png', '-i', '-',
      '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  } else fs.mkdirSync(pngDir, { recursive: true });
  for (let i = 0; i < frames; i++) {
    const t = from + i / fps;
    await page.evaluate(t => window.render(t), t);
    const buf = await page.screenshot({ type: 'png' });
    if (pngDir) fs.writeFileSync(path.join(pngDir, `${t.toFixed(2)}.png`), buf);
    else if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 150 === 0) console.error(`${lang} ${i}/${frames}`);
  }
  await browser.close();
  if (ff) { ff.stdin.end(); await new Promise(r => ff.on('close', r)); }
  console.error('pronto', FEATURES.length, 'recursos');
})();
