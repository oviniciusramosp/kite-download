// O filme: tudo é função do tempo. O render.js chama render(t) quadro a quadro, sempre para a frente.
//  - __T: os tempos (tempos.js), com o começo e o fim de cada cena e de cada fala.
//  - __J: as janelas do Savanna, os textos delas e as camadas do ícone (janelas.py).
// Os cliques viram eventos no tempo, e as transições do cenas.css andam pelo relógio do filme.
const { cenas: C, falas: F, dur } = window.__T, J = window.__J, lang = window.__T.lang, pt = lang === 'pt';
const L = (en, p) => (pt ? p : en);
const palco = document.getElementById('palco');
const el = (h, onde = palco) => { const d = document.createElement('div'); d.innerHTML = h.trim(); const e = d.firstElementChild; onde.appendChild(e); return e; };
const cl = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const pr = (t, a, d) => cl((t - a) / d);
const sai = p => 1 - Math.pow(1 - p, 3), sai5 = p => 1 - Math.pow(1 - p, 5);
const vem = p => (p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2);
const mola = p => (p >= 1 ? 1 : 1 - Math.exp(-6.5 * p) * Math.cos(7.2 * p) * (1 - p));
const mix = (a, b, p) => a + (b - a) * p;

// ---- Eventos e contas ----
const eventos = [], contas = [];
const em = (t, fn) => eventos.push({ t, fn });
const conta = (t, d, fn) => contas.push({ t, d, fn });
window.__sons = [];
const som = (t, tipo) => window.__sons.push({ t: +t.toFixed(3), tipo });

// ---- Céu: a manhã vira noite ao longo do filme ----
const hora = (id, d = 0) => C[id].a + d;
// tempo, céu em cima, céu embaixo, chão, título, sol x, y, tamanho, cor do sol, força do halo
const HORAS = [
  [0, '#f3efe9', '#fbe9cf', '#e9d2ab', '#1d1d1f', 960, 1130, .5, '#f6c877', .5],
  [hora('marca', -.4), '#f6efe4', '#fde2b6', '#e2bf86', '#1d1d1f', 960, 960, .6, '#f3c06a', .8],
  [hora('marca', 1), '#fbf1df', '#fcdca6', '#ddb473', '#1d1d1f', 960, 396, 1, '#e9bf78', 1],
  [hora('janela', -.35), '#fbf1df', '#fcdca6', '#ddb473', '#1d1d1f', 960, 396, 1, '#e9bf78', 1],
  [hora('janela', .8), '#eaf3fb', '#fdf1da', '#e6cf9c', '#1d1d1f', 130, 250, .62, '#ffd98a', .8],
  [hora('ia'), '#e6f1fb', '#fcf2df', '#e5d0a0', '#1d1d1f', 110, 110, .62, '#ffdc93', .8],
  [hora('memoria'), '#dfeefb', '#f8f3e6', '#e3d2a4', '#1d1d1f', 420, -260, .6, '#ffe3a0', .8],
  [hora('reuniao', .5), '#e2eefa', '#fbf0da', '#e2cb97', '#1d1d1f', 1560, -220, .62, '#ffdc93', .85],
  [hora('perfis', .6), '#f7e9cf', '#fbd9a0', '#d9ae6d', '#1d1d1f', 1770, 230, .72, '#ffcf77', 1],
  [hora('anuncios', .6), '#fbd7a4', '#f3a35f', '#a9683a', '#2a1607', 1770, 560, .86, '#ffb858', 1],
  [C.anuncios.b - .5, '#fbcf98', '#f09a57', '#a26238', '#2a1607', 1780, 640, .88, '#ffb050', 1],
  [hora('privada', .8), '#4a2c2a', '#c8673a', '#3b2119', '#fff4e4', 1700, 900, .95, '#ff9a4a', .9],
  [hora('pedido', .8), '#17120f', '#4a2c1d', '#120c09', '#fff4e4', 1640, 1250, .95, '#ff8a3c', .45],
  [hora('fim', .9), '#0d0b0a', '#2c1c12', '#0a0706', '#fff4e4', 960, 1300, .95, '#ff9a4a', .35],
  [dur, '#0d0b0a', '#2c1c12', '#0a0706', '#fff4e4', 960, 1300, .95, '#ff9a4a', .35]
];
const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
const corMix = (a, b, p) => { const x = rgb(a), y = rgb(b); return `rgb(${x.map((v, i) => Math.round(mix(v, y[i], p))).join(',')})`; };
const ceu = el('<div id="ceu"></div>'), estrelas = el('<svg id="estrelas" viewBox="0 0 1920 1080"></svg>');
const halo = el('<div id="halo"></div>'), sol = el('<div id="sol"></div>');
let semente = 11; const sorte = () => (semente = (semente * 16807) % 2147483647) / 2147483647;
estrelas.innerHTML = Array.from({ length: 90 }, () => `<circle cx="${(sorte() * 1920).toFixed(0)}" cy="${(sorte() * 760).toFixed(0)}" r="${(.7 + sorte() * 1.5).toFixed(1)}" fill="#ffe9c9" opacity="${(.2 + sorte() * .6).toFixed(2)}"/>`).join('');
// Uma acácia: tronco que abre em galhos e a copa chata.
const acacia = (x, y, s) => `<g transform="translate(${x} ${y}) scale(${s})"><path d="M-5 2C-3 -40 -6 -62 -34 -104L-29 -107C-8 -78 -1 -66 1 -58C6 -78 18 -92 40 -112L45 -108C20 -80 9 -60 7 2Z"/><path d="M-122 -112C-104 -134 -66 -132 -52 -142C-30 -156 6 -154 24 -148C52 -154 88 -142 104 -128C124 -126 134 -116 128 -110C96 -100 60 -106 30 -103C-10 -99 -70 -98 -122 -112Z"/></g>`;
const chao = el(`<svg id="chao" viewBox="0 0 1920 420" preserveAspectRatio="none"><path class="c1" d="M0 262C260 214 520 236 800 262C1120 292 1420 232 1920 246V420H0Z"/><g class="c2"><path d="M0 330C300 296 640 322 980 336C1340 350 1640 304 1920 318V420H0Z"/>${acacia(148, 322, 1.05)}${acacia(1786, 320, .74)}</g></svg>`);
function pintaCeu(t) {
  let i = 0; while (i < HORAS.length - 2 && t >= HORAS[i + 1][0]) i++;
  const a = HORAS[i], b = HORAS[i + 1], p = vem(pr(t, a[0], b[0] - a[0]));
  const m = n => corMix(a[n], b[n], p), n_ = n => mix(a[n], b[n], p);
  ceu.style.background = `linear-gradient(180deg, ${m(1)} 0%, ${m(2)} 88%)`;
  chao.querySelector('.c1').setAttribute('fill', m(3)); chao.querySelector('.c1').setAttribute('opacity', '.45');
  chao.querySelector('.c2').setAttribute('fill', m(3));
  const s = n_(7), cor = m(8);
  sol.style.transform = `translate(${n_(5)}px,${n_(6)}px) scale(${s})`; sol.style.background = cor;
  halo.style.transform = `translate(${n_(5)}px,${n_(6)}px)`; halo.style.opacity = n_(9);
  halo.style.background = `radial-gradient(closest-side, color-mix(in srgb, ${cor} 62%, transparent), color-mix(in srgb, ${cor} 22%, transparent) 42%, transparent)`;
  // O sol vira o mostrador da bússola quando o ícone entra.
  sol.style.opacity = 1 - pr(t, C.marca.a + 1, .25) + pr(t, C.janela.a - .1, .2);
  estrelas.style.opacity = pr(t, C.privada.a + 1.5, 4);
  palco.style.color = m(4);
}

// ---- Títulos ----
const palavras = s => s.split(' ').map(w => `<span class="r">${w}</span>`).join(' ');
function surge(e, t, a, d = .8, y = 34) {
  const p = sai(pr(t, a, d));
  e.style.opacity = p; e.style.transform = `translateY(${(1 - p) * y}px)`; e.style.filter = p < 1 ? `blur(${((1 - p) * 12).toFixed(2)}px)` : 'none';
}
const titulos = [];
function titulo(texto, a, b, cls = 'titulo') {
  const e = el(`<div class="${cls}">${palavras(texto)}</div>`);
  e.style.zIndex = 5;
  titulos.push({ e, a, b, r: [...e.querySelectorAll('.r')] });
}
function pintaTitulos(t) {
  for (const { e, a, b, r } of titulos) {
    const on = t >= a && t < b + .4;
    e.style.visibility = on ? 'visible' : 'hidden';
    if (!on) continue;
    r.forEach((w, i) => surge(w, t, a + i * .055));
    const s = vem(pr(t, b, .4));
    e.style.opacity = 1 - s; e.style.transform = `translateY(${-s * 26}px)`;
  }
}

// ---- Janela com câmera e cursor ----
class Janela {
  constructor(html, W, a, b) {
    this.W = W; this.H = Math.round(W * 810 / 1560); this.a = a; this.b = b; this.cam = [];
    this.cx = el('<div class="cena"></div>');
    this.sombra = el('<div class="sombra"></div>', this.cx);
    this.mold = el('<div class="moldura"></div>', this.cx);
    this.m = el(`<div class="mundo sv sv-in" style="width:${W}px;height:${this.H}px">${html}${J.cur}</div>`, this.mold);
    this.win = this.m.querySelector('.win'); this.win.style.width = W + 'px';
    this.cur = this.m.querySelector('.cur');
  }
  q(s) { return this.m.querySelector(s); }
  qa(s) { return [...this.m.querySelectorAll(s)]; }
  // Um ponto do elemento, em pontos da janela.
  em(e, fx = .5, fy = .5) {
    if (typeof e === 'string') e = this.q(e);
    const A = e.getBoundingClientRect(), B = this.m.getBoundingClientRect(), k = B.width / this.W;
    return [(A.left + A.width * fx - B.left) / k, (A.top + A.height * fy - B.top) / k];
  }
  move(t, s, fx, fy) { em(t, () => { const p = this.em(s, fx, fy); this.cur.classList.add('on'); this.cur.style.transform = `translate(${p[0] - 5}px,${p[1] - 3}px)`; }); }
  clica(t, s, fx, fy) {
    som(t, 'clique');
    em(t, () => { const p = this.em(s, fx, fy); this.cur.classList.add('down'); const r = document.createElement('i'); r.className = 'ring'; r.style.left = p[0] + 'px'; r.style.top = p[1] + 'px'; this.m.appendChild(r); });
    em(t + .15, () => this.cur.classList.remove('down'));
    em(t + .5, () => this.q('.ring')?.remove());
  }
  some(t) { em(t, () => this.cur.classList.remove('on')); }
  põe(t, s, ...c) { em(t, () => (s ? this.q(s) : this.m).classList.add(...c)); }
  tira(t, s, ...c) { em(t, () => (s ? this.q(s) : this.m).classList.remove(...c)); }
  // A câmera vai, em d segundos, para o recorte de largura w com centro em (x, y).
  camera(t, d, w, x, y) { this.cam.push({ t, d, w, x, y }); }
  pinta(t) {
    const on = t >= this.a && t < this.b + .55;
    this.cx.style.visibility = on ? 'visible' : 'hidden';
    if (!on) return;
    const e = sai5(pr(t, this.a, 1.15)), s = vem(pr(t, this.b - .1, .6));
    this.cx.style.transform = `translateY(${(1 - e) * 960 - s * 90}px) scale(${mix(.94, 1, e) - s * .05})`;
    this.cx.style.opacity = 1 - s;
    let c = { w: this.W, x: this.W / 2, y: this.H / 2 };
    for (const k of this.cam) { if (t < k.t) break; const p = vem(pr(t, k.t, k.d)); c = { w: Math.exp(mix(Math.log(c.w), Math.log(k.w), p)), x: mix(c.x, k.x, p), y: mix(c.y, k.y, p) }; }
    const k = 1560 / c.w, h = 810 / k, x = cl(c.x - c.w / 2, 0, this.W - c.w), y = cl(c.y - h / 2, 0, Math.max(0, this.H - h));
    this.m.style.transform = `scale(${k}) translate(${-x}px,${-y}px)`;
  }
}
const janelas = [];
const janela = (...a) => { const j = new Janela(...a); janelas.push(j); som(a[2] + .1, 'sobe'); return j; };
const escreve = (t, d, texto, fn, porPalavra) => {
  const p = porPalavra ? texto.split(' ') : [...texto], sep = porPalavra ? ' ' : '';
  conta(t, d, q => fn(p.slice(0, Math.round(q * p.length)).join(sep)));
};
const T = J.t, pinturas = [];

// ==== 1. O dia de hoje: abas demais, e o vai e volta com o chat ====
{
  const a = 0, b = C.dia.b, cx = el('<div class="cena"></div>');
  const favs = ['news', 'gmail', 'docs', 'youtube', 'notion', 'github', 'calendar', 'maps', 'medium', 'verge', 'nyt', 'wikipedia', 'booking', 'whatsapp', 'timeout', 'meet', 'tripadvisor', 'apple', 'docs', 'github', 'medium', 'gmail', 'notion', 'youtube'];
  const nomes = { news: T.news, gmail: 'Inbox', docs: T.doc, youtube: 'YouTube', notion: 'Notion', github: 'GitHub', calendar: 'Calendar', maps: 'Google Maps' };
  const nav = el(`<div class="velho" style="left:280px;top:210px;width:1360px;height:780px"><div class="abas"><span class="lz"><i></i><i></i><i></i></span>${favs.map((f, i) => `<span class="aba${i ? '' : ' on'}"><img src="../../cenas/fav/${f}.png"><em>${nomes[f] || ''}</em></span>`).join('')}</div>
    <div class="barra"><b>morningledger.com</b></div><div class="artigo"><h1>${T.headline}</h1><small>${T.by}</small><p>${T.dek}</p><p><mark>${T.body[0]}</mark></p><p>${T.body[1]}</p></div></div>`, cx);
  const chat = el(`<div class="velho chat" style="left:1210px;top:260px;width:560px;height:700px"><header>${J.sf.sparkle}<span>Chat</span></header><div class="msgs"></div><div class="campo">${T.ask}</div></div>`, cx);
  const msgs = chat.querySelector('.msgs'), mark = nav.querySelector('mark'), abas = [...nav.querySelectorAll('.aba')];
  const voa = el(`<div class="trecho">${T.body[0].split(' ').slice(0, 8).join(' ')}…</div>`, cx);
  const kc = el('<div class="tecla" style="left:560px;top:820px"><kbd>⌘</kbd><kbd>C</kbd></div>', cx), kv = el('<div class="tecla" style="left:1410px;top:760px"><kbd>⌘</kbd><kbd>V</kbd></div>', cx);
  const seta = el(J.cur.replace('class="cur"', 'class="seta"'), cx);
  const h2 = F.h2.a - .15, i0 = F.h3.a - .25, voltas = [];
  const total = b - .5 - i0; let v = i0;
  [.42, .31, .27].forEach(f => { voltas.push([v, total * f]); v += total * f; });
  abas.forEach((_, i) => { if (i > 1 && i % 2) som(.7 + i * .115, 'tique'); });
  voltas.forEach(([s, d], n) => {
    som(s + d * .2, 'tecla'); som(s + d * .55, 'tecla');
    em(s + d * .6, () => { msgs.insertAdjacentHTML('beforeend', `<div class="u" data-t="${s + d * .6}">${T.body[n % 2].split(' ').slice(0, 9).join(' ')}…</div>`); });
    em(s + d * .74, () => { msgs.insertAdjacentHTML('beforeend', `<div class="g" data-t="${s + d * .74}"><i></i><i></i><i></i></div>`); });
  });
  const pop = (e, t, a, z) => { const p = mola(pr(t, a, .55)), q = pr(t, z, .2); e.style.opacity = cl(p * 1.6) * (1 - q); e.style.transform = `scale(${mix(.6, 1, p)})`; };
  titulo(L('Your Whole Day in the Browser', 'O Dia Inteiro no Navegador'), .35, h2 - .1);
  titulo(L('And an AI on the Side', 'E uma IA do Lado'), h2 + .2, i0 - .1);
  titulo(L('Copy. Paste. Go Back.', 'Copia. Cola. Volta.'), i0 + .2, b - .35);
  pinturas.push(t => {
    const on = t < b + .3; cx.style.visibility = on ? 'visible' : 'hidden'; if (!on) return;
    const e = sai5(pr(t, .15, 1.1)), lado = vem(pr(t, h2, .9)), fim = vem(pr(t, b - .45, .6));
    cx.style.opacity = 1 - fim; cx.style.transform = `scale(${1 - fim * .06}) translateY(${fim * 60}px)`;
    nav.style.transform = `translate(${-lado * 150}px,${(1 - e) * 900}px) scale(${1 - lado * .1})`;
    abas.forEach((x, i) => { const p = i < 2 ? 1 : sai(pr(t, .7 + i * .115, .4)); x.style.flexBasis = 210 * p + 'px'; x.style.padding = `0 ${13 * p}px`; x.style.opacity = p; x.style.marginRight = p ? 0 : '-3px'; });
    abas.forEach((x, i) => { x.querySelector('em').style.opacity = i ? 1 - pr(t, 1.1 + i * .02, .5) : 1; });
    const c = mola(pr(t, h2 + .15, .9)); chat.style.opacity = cl(c * 1.5); chat.style.transform = `translateX(${(1 - c) * 260}px)`;
    msgs.querySelectorAll('[data-t]').forEach(m => { const p = mola(pr(t, +m.dataset.t, .5)); m.style.opacity = cl(p * 1.5); m.style.transform = `scale(${mix(.86, 1, p)})`; });
    let atual = voltas.findIndex(([s, d]) => t < s + d); if (atual < 0) atual = 2;
    const [s, d] = voltas[atual], q = cl((t - s) / d);
    mark.style.setProperty('--m', (t < s ? 0 : vem(pr(q, .02, .16)) * 100 * (1 - pr(q, .9, .1))) + '%');
    pop(kc, t, s + d * .18, s + d * .42); pop(kv, t, s + d * .53, s + d * .8);
    const f = vem(pr(q, .28, .27)), A = [560, 690], B = [1470, 800];
    voa.style.opacity = t < s ? 0 : pr(q, .24, .05) * (1 - pr(q, .56, .05));
    voa.style.transform = `translate(${mix(A[0], B[0], f)}px,${mix(A[1], B[1], f) - Math.sin(f * Math.PI) * 150}px) rotate(${Math.sin(f * Math.PI) * 5}deg) scale(${1 - pr(q, .5, .1) * .2})`;
    const ida = vem(pr(q, .3, .25)), volta = vem(pr(q, .74, .24));
    const X = t < s ? 960 : mix(mix(660 + pr(q, .02, .16) * 140, 1540, ida), 660, volta), Y = t < s ? 900 : mix(mix(745, 880, ida), 745, volta);
    seta.style.opacity = pr(t, h2 + .5, .3); seta.style.transform = `translate(${t < s ? mix(960, 660, vem(pr(t, h2 + .5, i0 - h2 - .5))) : X}px,${t < s ? mix(900, 745, vem(pr(t, h2 + .5, i0 - h2 - .5))) : Y}px)`;
  });
}

// ==== O ícone montado das camadas do Icon Composer, trocado no fim pelo desenho do macOS ====
function icone(noite, onde) {
  const g = noite ? ['#2b2b2b', '#1c1c1c', '#7d6350', '#604c3c', '#2a2624', '#e7bd72', '#d8d2ca'] : ['#efefef', '#eaeaea', '#e0bd83', '#d6b277', '#f5e6bd', '#6a5243', '#e9e5df'];
  const cor = (n, c) => J.icone[n].replace(/fill="#[0-9A-Fa-f]{6}"/g, `fill="${c}"`), id = noite ? 'n' : 'd';
  const e = el(`<div class="icone"><svg viewBox="0 0 1024 1024"><defs><linearGradient id="b${id}" x2="0" y2="1"><stop stop-color="${g[0]}"/><stop offset="1" stop-color="${g[1]}"/></linearGradient><linearGradient id="s${id}" x2="0" y2="1"><stop stop-color="${g[2]}"/><stop offset="1" stop-color="${g[3]}"/></linearGradient></defs>
    <rect class="placa" x="100" y="100" width="824" height="824" rx="190" fill="url(#b${id})"/><g transform="translate(100 100) scale(1.609375)"><g class="disco">${cor('back3', `url(#s${id})`)}</g><g class="marcas">${cor('mid2', g[4])}</g><g class="agulha">${cor('pin2', g[5])}</g><g class="pino" transform="translate(256 256) scale(1.6) translate(-256 -256)">${cor('pin-dot', g[6])}</g></g></svg><img src="../../${noite ? 'icon-dark' : 'icon'}.png"></div>`, onde);
  const q = s => e.querySelector(s);
  return (t, a, y, esc) => {
    const placa = mola(pr(t, a + .15, .9)), giro = pr(t, a + .2, 2.1), m = pr(t, a + .35, .5);
    e.style.top = y + 'px'; e.style.transform = `scale(${esc})`;
    q('.placa').style.opacity = cl(placa * 1.6); q('.placa').style.transformOrigin = '512px 512px'; q('.placa').style.transform = `scale(${mix(.6, 1, placa)})`;
    q('.disco').style.opacity = pr(t, a, .25); q('.marcas').style.opacity = m;
    q('.agulha').style.opacity = pr(t, a + .2, .3); q('.agulha').style.transformOrigin = '256px 256px';
    q('.agulha').style.transform = `rotate(${(giro >= 1 ? 0 : -500 * Math.exp(-4.4 * giro) * Math.cos(giro * 9) * (1 - giro)).toFixed(2)}deg)`;
    q('.pino').style.opacity = pr(t, a + .3, .3);
    q('img').style.opacity = pr(t, a + 2.3, .5);
  };
}

// ==== 2. Conheça o Savanna ====
{
  const a = C.marca.a, b = C.marca.b - .35, cx = el('<div class="cena"></div>'), ic = icone(false, cx);
  const n = el(`<div class="nome">${palavras('Savanna')}</div>`, cx), l = el(`<div class="linha">${palavras(L('The Mac Browser for People Who Live With AI', 'O Navegador de Mac para Quem Vive com IA'))}</div>`, cx);
  som(a + 1.15, 'brilho');
  pinturas.push(t => {
    const on = t >= a + .7 && t < b + .6; cx.style.visibility = on ? 'visible' : 'hidden'; if (!on) return;
    const s = vem(pr(t, b, .55));
    cx.style.opacity = 1 - s; cx.style.transform = `scale(${1 + s * .06})`;
    ic(t, a + 1, 396 - 256, 1);
    n.style.top = '622px'; l.style.top = '818px';
    n.querySelectorAll('.r').forEach(w => surge(w, t, F.i1.a - .1, .9, 50));
    l.querySelectorAll('.r').forEach((w, i) => surge(w, t, F.i2.a - .1 + i * .06, .8, 26));
  });
}

// ==== 3 e 4. A janela, e a IA ao lado da página ====
{
  const a = C.janela.a - .1, i = C.ia.a, j = janela(J.win.ai, 1440, a, C.ia.b - .35), w2 = F.w2, d = w2.b - w2.a;
  titulo(L('Chrome’s Habits on Safari’s Engine', 'Os Hábitos do Chrome no Motor do Safari'), a + .35, i - .3);
  titulo(L('Claude and Codex Next to the Page', 'Claude e Codex ao Lado da Página'), i + .1, C.ia.b - .5);
  j.camera(w2.a - .5, 1.2, 860, 0, 330);
  j.camera(i - .5, 1.1, 1440, 720, 374);
  const etq = [[`<span class="bolas"><i style="background:#5b86e5"></i><i style="background:#ec8a3c"></i><i style="background:#8a5cd0"></i></span>`, L('Profiles', 'Perfis')], [J.pasta, L('Tab Groups', 'Grupos de Abas')], ['<img src="../../apps/chrome.png">', L('Chrome Extensions', 'Extensões do Chrome')]]
    .map(([ic, n], k) => { const e = el(`<div class="etq" style="top:${330 + k * 148}px">${ic}<span>${n}</span></div>`, j.cx); return { e, t: w2.a + d * [.18, .42, .72][k] }; });
  etq.forEach(x => som(x.t, 'pop'));
  pinturas.push(t => etq.forEach(({ e, t: q }, k) => { const p = mola(pr(t, q - .1, .8)), s = vem(pr(t, i - .55 + k * .06, .4)); e.style.opacity = cl(p * 1.6) * (1 - s); e.style.transform = `translateX(${(1 - p) * -70 + s * 60}px) scale(${mix(.8, 1, p)})`; }));
  // IA
  const c0 = F.a1.a + .5, p0 = F.a2.a, bt = '.ib[data-b="sparkle"]', cp = '.composer';
  j.move(c0 - .85, bt); j.clica(c0, bt); j.põe(c0 + .1, bt, 'on', 'bounce'); j.põe(c0 + .12, '.win', 'panel-on');
  j.camera(c0 + .7, 1.4, 900, 1100, 560);
  j.move(p0 - 1.15, cp + ' .in', .3); j.clica(p0 - .25, cp + ' .in', .3); j.põe(p0 - .2, cp, 'focus', 'typing', 'ready');
  escreve(p0, .95, T.prompt, s => { j.q('.typed').textContent = s; });
  for (let k = 0; k < 7; k++) som(p0 + .06 + k * .13, 'tique');
  const env = p0 + 1.75;
  j.move(env - .7, cp + ' .send'); j.clica(env, cp + ' .send');
  em(env + .1, () => { j.q('.typed').textContent = ''; j.q(cp).classList.remove('typing', 'ready'); j.m.classList.add('s-sent'); }); som(env + .1, 'pop');
  j.some(env + .35); j.camera(env + .2, 1.1, 900, 1100, 234);
  j.põe(env + 1.05, null, 's-ans');
  em(env + 1.1, () => j.qa('.md > *').forEach((x, k) => { x.style.transitionDelay = k * .2 + 's'; x.classList.add('in'); }));
}

// ==== 5. Memória ====
{
  const a = C.memoria.a - .15, b = C.memoria.b - .35, j = janela(J.win.memory, 1440, a, b), k = F.m1.a + (F.m1.b - F.m1.a) * .3;
  titulo(L('Idle Tabs Hand Their Memory to Your AI', 'Aba Parada Devolve Memória para a Sua IA'), a + .35, b);
  j.camera(k - 1.2, 1.5, 1180, 590, 330);
  j.move(k - .85, '.sets .fr'); j.põe(k - .1, '.sets .fr', 'hot'); j.clica(k, '.sets .fr'); j.tira(k + .25, '.sets .fr', 'hot'); j.some(k + .5);
  em(k + .15, () => { j.q('.mbar i').style.transitionDuration = '1.6s'; j.q('.mbar i').style.setProperty('--m', 12); j.q('.hb').classList.add('on'); });
  som(k + .2, 'desce');
  const de = j.q('.lt').textContent.split(' ')[1], n1 = x => x.toLocaleString(pt ? 'pt-BR' : 'en-US', { minimumFractionDigits: 1, maximumFractionDigits: 1 }) + ' GB';
  j.q('.gb').textContent = n1(2.4); j.q('.wk').textContent = n1(1.9);
  conta(k + .15, 1.7, p => { p = sai(p); j.q('.gb').textContent = n1(mix(2.4, .7, p)); j.q('.wk').textContent = n1(mix(1.9, .4, p)); j.q('.lt').textContent = `${Math.round(mix(13, 1, p))} ${de} 13`; j.q('.hb i').textContent = Math.round(12 * p); });
  j.qa('.sb .tab:not(.sel)').forEach((x, n) => em(k + .2 + n * .11, () => x.classList.add('sleep')));
}

// ==== 6. Reunião ====
{
  const a = C.reuniao.a - .15, b = C.reuniao.b - .35, j = janela(J.win.meet, 1360, a, b);
  titulo(L('Meet Notes With No Bot in the Call', 'Notas do Meet sem Robô na Reunião'), a + .35, b);
  j.camera(a + 1, 1.8, 1096, 1360 - 548, 284);
  const linhas = j.qa('.mrow'), ini = a + .95, passo = (b - ini - 1.9) / 3;
  linhas.forEach((r, n) => {
    const t = ini + n * passo + (n === 2 ? .9 : 0), fala = r.dataset.text;
    em(t, () => {
      j.qa('.mtile.speak').forEach(x => x.classList.remove('speak')); j.q(`.mtile[data-p="${r.dataset.n}"]`).classList.add('speak');
      const b_ = r.querySelector('.mav'), av = j.q('.cav');
      av.textContent = b_.textContent; av.style.setProperty('--bg', b_.style.getPropertyValue('--bg')); av.style.setProperty('--fg', b_.style.getPropertyValue('--fg'));
      j.q('.cn').textContent = r.querySelector('.mh span').textContent; j.q('.cap').classList.add('on');
      j.qa('.mrow.live').forEach(x => x.classList.remove('live')); r.classList.add('in', 'live');
    });
    som(t, 'pop');
    escreve(t + .15, passo * .72, fala, s => { j.q('.ctx').textContent = s; r.querySelector('p').textContent = s || '\u00a0'; }, true);
  });
  const f = ini + 2 * passo + .1, cam = '.meetp .snap';
  j.move(f - .85, cam); j.clica(f, cam); j.põe(f + .1, '.flash', 'on'); j.põe(f + .35, '.mshot', 'in'); j.tira(f + .5, '.flash', 'on'); j.some(f + .5); som(f + .1, 'foto');
}

// ==== 7. Perfis ====
{
  const a = C.perfis.a - .15, b = C.perfis.b - .35, j = janela(J.win.profiles, 1080, a, b), k = F.p2.a - .1, lk = '.lnk';
  titulo(L('The Right Profile, Every Time', 'O Perfil Certo, Sempre'), a + .35, b);
  j.camera(a + .9, 1.4, 900, 620, 200);
  j.move(k - 1, lk, .3); j.põe(k - .2, lk, 'hot'); j.clica(k, lk, .3); j.some(k + .4);
  j.camera(k + .2, 1.2, 960, 0, 200);
  em(k + .15, () => { j.m.classList.add('s-work'); j.win.style.setProperty('--tint', '#ec8a3c'); j.q('.addr .url').textContent = 'docs.google.com'; });
  j.tira(k + .5, '.tab[data-t="novo"]', 'out'); som(k + .2, 'passa');
}

// ==== 8. Anúncios ====
{
  const a = C.anuncios.a - .15, b = C.anuncios.b - .35, j = janela(J.win.ads, 1060, a, b), k = F.v1.a + .75, l = '.addr .lk', tg = '.smenu .ads .tg';
  titulo(L('Ads and Trackers, Blocked', 'Anúncios e Rastreadores Bloqueados'), a + .35, b);
  j.move(a + .75, l); em(k - 1.05, () => { const p = j.em(l, 0, 0); j.q('.smenu').style.left = p[0] - 18 + 'px'; });
  j.põe(k - 1, '.addr', 'hov'); j.clica(k - .8, l); j.põe(k - .7, l, 'hot'); j.põe(k - .7, '.smenu', 'on');
  j.camera(k - .9, 1.2, 900, 610, 240);
  j.move(k - .62, tg); j.põe(k, '.smenu .ads', 'hot'); j.clica(k + .15, tg); j.põe(k + .2, '.smenu .ads', 'on');
  j.põe(k + .55, '.win', 'blocked'); som(k + .55, 'desce');
  j.tira(k + 1.3, '.smenu', 'on'); j.tira(k + 1.3, l, 'hot'); j.tira(k + 1.3, '.addr', 'hov'); j.some(k + 1.3);
  j.camera(k + 1.2, 1.3, 1060, 530, 275);
}

// ==== 9. Janela privada ====
{
  const a = C.privada.a - .15, b = C.privada.b - .35, j = janela(J.win.lock, 1000, a, b), k = F.v2.a - .05, d = F.v2.b - F.v2.a, u = '.unl', ab = F.v2.a + d * .78;
  titulo(L('Touch ID for Private Windows', 'Touch ID nas Janelas Privadas'), a + .35, b);
  j.move(k - .75, '.lockb'); j.clica(k + .15, '.lockb'); j.põe(k + .25, null, 's-lock'); som(k + .3, 'tranca');
  j.camera(k + .3, 1.3, 700, 500, 262);
  j.move(ab - .95, u); j.põe(ab - .12, u, 'hot'); j.clica(ab, u); j.põe(ab + .15, null, 's-open'); som(ab + .2, 'brilho');
  j.tira(ab + .8, null, 's-lock'); j.tira(ab + .8, u, 'hot'); j.some(ab + .5);
  j.camera(ab + .75, 1.3, 1000, 500, 260);
}

// ==== 10. Peça para configurar ====
{
  const a = C.pedido.a - .1, b = C.pedido.b - .35, cx = el('<div class="cena"></div>'), s2 = F.s2.a;
  titulo(L('Set Up by Asking', 'Configurado com um Pedido'), a + .35, b);
  const ps = [L('Create a Work profile in blue and a Personal one in green', 'Crie um perfil Trabalho em azul e um Pessoal em verde'), L('Bring my Chrome bookmarks into Work', 'Traga os favoritos do Chrome para o Trabalho')];
  const fs = [[ps[0], 256, F.s1.a], [ps[1], pt ? 430 : 430, F.s1.a + (F.s1.b - F.s1.a) * .62]].map(([s, y, t]) => ({ e: el(`<div class="fala eu" style="top:${y}px">${s}</div>`, cx), t }));
  const r = el(`<div class="fala ela" style="top:600px"><div class="cl">${J.claude}<span>Claude</span></div><span class="resp">${L('Done. Two profiles, and your Chrome bookmarks in Work.', 'Pronto. Dois perfis, e os favoritos do Chrome no Trabalho.')}</span><span class="pontos"><i></i><i></i><i></i></span></div>`, cx);
  const card = (x, c, n, l, t) => ({ e: el(`<div class="perfil" style="left:${x}px;--c:${c}"><h4><b>${n[0]}</b>${n}</h4>${l.map(([f, s]) => `<div><img src="../../cenas/fav/${f}.png">${s}</div>`).join('')}</div>`, cx), t });
  const cs = [card(1030, '#3f7df0', T.work, [['gmail', 'Inbox'], ['calendar', 'Calendar'], ['notion', 'Notion'], ['github', 'GitHub'], ['meet', 'Google Meet'], ['docs', T.doc]], s2 + .1), card(1430, '#2fa866', T.personal, [['whatsapp', 'WhatsApp'], ['youtube', 'YouTube'], ['maps', 'Google Maps'], ['nyt', 'New York Times'], ['timeout', 'Time Out'], ['medium', 'Medium']], s2 + .4)];
  fs.forEach(f => som(f.t, 'pop')); cs.forEach(c => som(c.t, 'pop')); som(s2 + .2, 'brilho');
  pinturas.push(t => {
    const on = t >= a && t < b + .6; cx.style.visibility = on ? 'visible' : 'hidden'; if (!on) return;
    const s = vem(pr(t, b, .55)); cx.style.opacity = 1 - s; cx.style.transform = `translateY(${-s * 50}px)`;
    fs.forEach(f => { const p = mola(pr(t, f.t - .1, .75)); f.e.style.opacity = cl(p * 1.6); f.e.style.transform = `translateY(${(1 - p) * 40}px) scale(${mix(.86, 1, p)})`; });
    const q = mola(pr(t, F.s1.b - .1, .7)), ok = pr(t, s2 + .25, .4);
    r.style.opacity = cl(q * 1.6); r.style.transform = `translateY(${(1 - q) * 40}px) scale(${mix(.88, 1, q)})`;
    r.querySelector('.resp').style.opacity = ok; r.querySelector('.pontos').style.opacity = 1 - ok;
    r.querySelectorAll('.pontos i').forEach((x, i) => { x.style.opacity = .35 + .65 * Math.max(0, Math.sin(t * 7 - i * .8)); });
    cs.forEach(c => {
      const p = mola(pr(t, c.t, .9)); c.e.style.opacity = cl(p * 1.6); c.e.style.transform = `translateY(${(1 - p) * 120}px) scale(${mix(.9, 1, p)})`;
      c.e.querySelectorAll('div').forEach((x, i) => { const v = sai(pr(t, c.t + .35 + i * .13, .5)); x.style.opacity = v; x.style.transform = `translateX(${(1 - v) * -24}px)`; });
    });
  });
}

// ==== 11. Fim ====
{
  const a = C.fim.a, cx = el('<div class="cena"></div>'), ic = icone(true, cx);
  const n = el(`<div class="nome">${palavras('Savanna')}</div>`, cx), l = el(`<div class="linha">${palavras(L('Free in Beta', 'Grátis no Beta'))}</div>`, cx), u = el(`<div class="linha">${palavras('savannabrowser.com')}</div>`, cx);
  u.style.color = '#f2c37a'; l.style.fontWeight = 500; som(a + .45, 'brilho');
  pinturas.push(t => {
    const on = t >= a + .2; cx.style.visibility = on ? 'visible' : 'hidden'; if (!on) return;
    const e = sai5(pr(t, a + .2, 1)); cx.style.transform = `translateY(${(1 - e) * 60}px)`;
    ic(t, a + .3, 110, 1); n.style.top = '592px'; l.style.top = '790px'; u.style.top = '862px';
    n.querySelectorAll('.r').forEach(w => surge(w, t, F.e1.a - .1, .9, 50));
    l.querySelectorAll('.r').forEach((w, i) => surge(w, t, F.e2.a - .1 + i * .07, .8, 26));
    u.querySelectorAll('.r').forEach(w => surge(w, t, F.e2.a + (F.e2.b - F.e2.a) * .35, .8, 26));
  });
}

// ---- Relógio ----
eventos.sort((a, b) => a.t - b.t);
let ev = 0; const feitas = new Set(), nasc = new WeakMap();
window.DURACAO = dur;
window.render = t => {
  while (ev < eventos.length && eventos[ev].t <= t) eventos[ev++].fn();
  contas.forEach((c, i) => { if (t < c.t || feitas.has(i)) return; const p = pr(t, c.t, c.d); c.fn(p); if (p >= 1) feitas.add(i); });
  pintaCeu(t); pintaTitulos(t); janelas.forEach(j => j.pinta(t)); pinturas.forEach(f => f(t));
  // As transições e animações do CSS andam com o tempo do filme.
  for (const a of document.getAnimations()) {
    if (!nasc.has(a)) { nasc.set(a, t); a.pause(); }
    const x = (t - nasc.get(a)) * 1000, fim = a.effect.getComputedTiming().endTime;
    if (x >= fim) a.finish(); else a.currentTime = x;
  }
};
