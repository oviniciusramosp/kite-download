// Grava os módulos das cenas do site (cenas/) quadro a quadro, para entrarem nas janelas do filme.
// O relógio da página anda 8 vezes mais devagar, e cada foto guarda o tempo da cena em que saiu.
// Uso: node telas.js <pasta>   (sai <pasta>/<cena>-<idioma>/<ms>.jpg, <pasta>/<cena>.png e <pasta>/fav/*.png)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const raiz = path.join(__dirname, '../..'), out = process.argv[2] || '/tmp/filme-ui', S = 8;
const CENAS = { ai: [1646, 756, 11.5], meet: [1644, 810, 12] };

async function cena(b, nome, lang) {
  const [w, h, dur] = CENAS[nome], dir = path.join(out, `${nome}-${lang}`); fs.mkdirSync(dir, { recursive: true });
  const p = await b.newPage({ viewport: { width: w, height: h } });
  await p.addInitScript(S => {
    const st = setTimeout.bind(window), pn = performance.now.bind(performance), raf = requestAnimationFrame.bind(window);
    window.setTimeout = (f, ms, ...a) => st(f, (ms || 0) * S, ...a); performance.now = () => pn() / S; window.requestAnimationFrame = f => raf(() => f(performance.now()));
    window.IntersectionObserver = class { observe() {} unobserve() {} disconnect() {} };
  }, S);
  // O módulo da cena (cenas/<nome>.<idioma>.html), sem o motor até a página estar pronta para o filme.
  await p.route('**/motor.js', r => r.abort()); await p.goto('file://' + path.join(raiz, 'cenas', `${nome}.${lang}.html`));
  const cdp = await p.context().newCDPSession(p); await cdp.send('Animation.enable'); await cdp.send('Animation.setPlaybackRate', { playbackRate: 1 / S });
  const ads = fs.readFileSync(path.join(raiz, 'cenas', `ads.${lang}.html`), 'utf8');
  await p.evaluate(([nome, w, h, lang, ads]) => {
    const f = window.__fig = document.querySelector('.sv');
    // No filme a IA lê a notícia da cena de Anúncios (um jornal inventado), e não a página de uma marca.
    if (nome === 'ai') {
      const n = new DOMParser().parseFromString(ads, 'text/html').querySelector('.news'), L = (en, pt) => lang === 'pt' ? pt : en;
      n.querySelectorAll('.ad').forEach(x => x.remove()); const pg = f.querySelector('.pgimg'); pg.innerHTML = ''; pg.appendChild(n);
      f.querySelectorAll('img[src*="fav/apple"]').forEach(i => i.src = i.src.replace('apple.png', 'news.png')); f.querySelector('.addr .url').textContent = 'morningledger.com';
      f.querySelector('.chip .ct b').textContent = n.querySelector('.nh b').textContent; f.querySelector('.chip .ct small').textContent = 'morningledger.com';
      f.querySelector('.md').innerHTML = `<h3 style="--i:0">${L('Car-Free Waterfront by 2028', 'Orla sem Carros até 2028')}</h3><p style="--i:1">${L('The council approved the first phase of a four-kilometer park along the river.', 'A câmara aprovou a primeira fase de um parque de quatro quilômetros à beira do rio.')}</p><h4 style="--i:2">${L('What Changes', 'O que Muda')}</h4><ul style="--i:3"><li>${L('<b>Trams</b> every six minutes.', '<b>Bondes</b> a cada seis minutos.')}</li><li>${L('<b>Deliveries</b> only until 10 a.m.', '<b>Entregas</b> só até as dez da manhã.')}</li></ul>`;
      // A janela inteira, menos a barra lateral.
      f.style.setProperty('--cw', 1176); f.querySelector('.sv-in').style.width = '1176px'; f.querySelector('.camv').style.transform = 'translate(-264px,0)';
    }
    document.documentElement.dataset.theme = 'light';
    f.style.cssText += `;position:fixed;left:0;top:0;margin:0;width:${w}px;height:${h}px;max-width:none;aspect-ratio:auto;border:0;border-radius:0;box-shadow:none`; document.body.style.cssText = 'margin:0;overflow:hidden;display:block';
  }, [nome, w, h, lang, ads]);
  await p.unroute('**/motor.js'); await p.addScriptTag({ path: path.join(raiz, 'cenas/motor.js') });
  await p.evaluate(() => document.fonts.ready); await new Promise(r => setTimeout(r, 600));
  await p.evaluate(() => { window.__t0 = performance.now(); window.__fig._cena.play(); });
  for (;;) {
    const a = await p.evaluate(() => performance.now() - window.__t0); if (a > dur * 1000) break;
    const buf = await p.screenshot({ type: 'jpeg', quality: 95 }); const z = await p.evaluate(() => performance.now() - window.__t0);
    fs.writeFileSync(path.join(dir, String(Math.round((a + z) / 2)).padStart(5, '0') + '.jpg'), buf);
  }
  await p.close();
}

(async () => {
  const b = await chromium.launch(); fs.mkdirSync(path.join(out, 'fav'), { recursive: true });
  const si = require('simple-icons'), p = await b.newPage({ viewport: { width: 256, height: 256 } });
  const fav = { gmail: 'siGmail', youtube: 'siYoutube', maps: 'siGooglemaps', reddit: 'siReddit', notion: 'siNotion', nyt: 'siNewyorktimes', booking: 'siBookingdotcom', github: 'siGithub' };
  for (const [n, k] of Object.entries(fav)) {
    const i = si[k]; if (!i) { console.error('sem ícone', n); continue; }
    await p.setContent(`<body style="margin:0"><svg viewBox="-1 -1 26 26" width="256" height="256" fill="#${i.hex}"><path d="${i.path}"/></svg>`);
    await p.screenshot({ path: path.join(out, 'fav', n + '.png'), omitBackground: true });
  }
  // O navegador cheio de firula do começo, que é só um desenho.
  await p.setViewportSize({ width: 1600, height: 1000 }); await p.goto('file://' + path.join(__dirname, 'velho.html')); await p.screenshot({ path: path.join(out, 'velho.png') });
  await Promise.all(['en', 'pt'].flatMap(l => (process.env.SO ? process.env.SO.split(',') : Object.keys(CENAS)).map(c => cena(b, c, l)))); await b.close();
  for (const c of Object.keys(CENAS)) {
    const fs_ = fs.readdirSync(path.join(out, c + '-en')); console.log(c, fs_.length, 'fotos');
  }
})();
