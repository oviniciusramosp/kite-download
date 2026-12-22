// O filme: tudo é função do tempo. O render.js chama render(t) quadro a quadro, sempre para a frente.
//  - __T: os tempos (tempos.js), com o começo e o fim de cada cena e de cada fala.
//  - __J: as janelas do Savanna e os textos delas (janelas.py).
// Os cliques viram eventos no tempo, e as transições do CSS andam pelo relógio do filme.
const { cenas: C, falas: F, dur } = window.__T, J = window.__J, pt = window.__T.lang === 'pt';
const L = (en, p) => (pt ? p : en);
const palco = document.getElementById('palco');
const el = (h, onde = palco) => { const d = document.createElement('div'); d.innerHTML = h.trim(); const e = d.firstElementChild; onde.appendChild(e); return e; };
const cl = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const pr = (t, a, d) => cl((t - a) / d);
const sai = p => 1 - Math.pow(1 - p, 3), sai5 = p => 1 - Math.pow(1 - p, 5), entra = p => p * p * p;
const vem = p => (p < .5 ? 16 * p ** 5 : 1 - Math.pow(-2 * p + 2, 5) / 2);          // câmera: parte e chega bem devagar
const suave = p => (p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2);
const mola = p => (p >= 1 ? 1 : 1 - Math.exp(-6.5 * p) * Math.cos(7.2 * p) * (1 - p));
const mix = (a, b, p) => a + (b - a) * p;

// ---- Eventos, contas e sons ----
const eventos = [], contas = [], pinturas = [];
const em = (t, fn) => eventos.push({ t, fn });
const conta = (t, d, fn) => contas.push({ t, d, fn });
window.__sons = [];
const som = (t, tipo) => window.__sons.push({ t: +t.toFixed(3), tipo });
const escreve = (t, d, texto, fn, porPalavra) => {
  const p = porPalavra ? texto.split(' ') : [...texto], sep = porPalavra ? ' ' : '';
  conta(t, d, q => fn(p.slice(0, Math.round(q * p.length)).join(sep)));
  if (!porPalavra) for (let k = 0; k < d / .11; k++) som(t + k * .11, 'tique');
};
const cena = (a, b, pinta) => { const cx = el('<div class="cena"></div>'); pinturas.push(t => { const on = t >= a && t < b; cx.style.visibility = on ? 'visible' : 'hidden'; if (on) pinta(t); }); return cx; };

// ---- Letreiros: as palavras sobem do desfoque, e a frase sai crescendo para a câmera ----
const palavras = s => s.split(' ').map(w => `<span class="r${w[0] === '*' ? ' q' : ''}">${w.replace(/\*/g, '')}</span>`).join(' ');
function surge(e, t, a, d = .9, y = 60) {
  const p = sai5(pr(t, a, d));
  e.style.opacity = sai(pr(t, a, d * .5)); e.style.transform = p < 1 ? `translateY(${(1 - p) * y}px) scale(${mix(.94, 1, p)})` : 'none'; e.style.filter = p < .98 ? `blur(${((1 - p) * 18).toFixed(2)}px)` : 'none';
}
// partes: [[texto, começo], ...]. Cada parte troca a anterior no mesmo lugar.
function letreiro(partes, fim, tam = 176, passo = .07) {
  const cx = cena(partes[0][1], fim + .5, t => ds.forEach(({ e, a, z, r }) => {
    e.style.visibility = t >= a && t < z + .5 ? 'inherit' : 'hidden';
    r.forEach((w, i) => surge(w, t, a + i * passo));
    const s = pr(t, z, .45), k = entra(s);
    e.style.transform = `scale(${1 + (t - a) * .012 + k * .5})`; e.style.opacity = 1 - suave(s); e.style.filter = s ? `blur(${k * 22}px)` : 'none';
  }));
  const l = el(`<div class="letra" style="font-size:${tam}px;line-height:${tam * 1.04}px"></div>`, cx);
  const ds = partes.map(([s, a], i) => { const e = el(`<div>${s.split('|').map(x => palavras(x)).join('<br>')}</div>`, l); return { e, a, z: i < partes.length - 1 ? partes[i + 1][1] - .3 : fim, r: [...e.querySelectorAll('.r')] }; });
}

// ---- Janela com câmera. O recorte (largura w, centro x e y, em pontos da janela) sempre ocupa o quadro inteiro. ----
class Janela {
  constructor(html, W, H, a, b) {
    this.W = W; this.H = H; this.a = a; this.b = b; this.cam = [];
    this.cx = cena(a, b + .5, t => this.pinta(t));
    this.plano = el('<div class="plano"></div>', el('<div class="fundo3d"></div>', this.cx));
    this.m = el(`<div class="mundo sv sv-in" style="width:${W}px;height:${H}px">${html}${J.cur}<div class="ia">${J.cur.replace('class="cur"', '')}<span></span></div></div>`, this.plano);
    this.cur = this.m.querySelector(':scope > .cur'); this.ia = this.m.querySelector('.ia'); this.passos = [];
  }
  q(s) { return this.m.querySelector(s); }
  qa(s) { return [...this.m.querySelectorAll(s)]; }
  // A caixa do elemento, em pontos da janela.
  caixa(e) { if (typeof e === 'string') e = this.q(e); const A = e.getBoundingClientRect(), B = this.q('.win').getBoundingClientRect(), k = B.width / this.W; return { x: (A.left - B.left) / k, y: (A.top - B.top) / k, w: A.width / k, h: A.height / k }; }
  em(e, fx = .5, fy = .5) { const c = this.caixa(e); return [c.x + c.w * fx, c.y + c.h * fy]; }
  move(t, s, fx, fy) { em(t, () => { const p = this.em(s, fx, fy); this.cur.classList.add('on'); this.cur.style.transform = `translate(${p[0] - 3}px,${p[1] - 2}px)`; }); }
  anel(t, s, fx, fy) { em(t, () => { const p = this.em(s, fx, fy), r = document.createElement('i'); r.className = 'ring'; r.style.left = p[0] + 'px'; r.style.top = p[1] + 'px'; this.m.appendChild(r); }); em(t + .5, () => this.q('.ring')?.remove()); }
  clica(t, s, fx, fy) { som(t, 'clique'); this.anel(t, s, fx, fy); em(t, () => this.cur.classList.add('down')); em(t + .15, () => this.cur.classList.remove('down')); }
  some(t) { em(t, () => this.cur.classList.remove('on')); }
  põe(t, s, ...c) { em(t, () => (s ? this.q(s) : this.m).classList.add(...c)); }
  tira(t, s, ...c) { em(t, () => (s ? this.q(s) : this.m).classList.remove(...c)); }
  // O cursor do Claude vai até o elemento em d segundos e diz o que faz.
  claude(t, s, verbo, { d = .55, fx = .5, fy = .5, clica = true } = {}) {
    em(t, () => { const p = this.em(s, fx, fy); this.passos.push({ t, d, p }); this.ia.querySelector('span').textContent = 'Claude · ' + verbo; });
    if (clica) { this.anel(t + d + .08, s, fx, fy); som(t + d + .08, 'toque'); }
  }
  // A câmera vai, em d segundos, para o recorte. rx e ry inclinam a janela no espaço.
  camera(t, d, w, x, y, rx = 0, ry = 0, curva = vem) { this.cam.push({ t, d, w, x, y, rx, ry, curva }); if (this.cam.length > 1 && d < 1.6 && Math.abs(Math.log(w / this.cam[this.cam.length - 2].w)) > .3) som(t + d * .25, 'passa'); }
  pinta(t) {
    const e = sai5(pr(t, this.a, 1.3)), s = pr(t, this.b - .05, .45), k_ = entra(s);
    let c = this.cam[0];
    for (const k of this.cam.slice(1)) { if (t < k.t) break; const p = k.curva(pr(t, k.t, k.d)); c = { w: Math.exp(mix(Math.log(c.w), Math.log(k.w), p)), x: mix(c.x, k.x, p), y: mix(c.y, k.y, p), rx: mix(c.rx, k.rx, p), ry: mix(c.ry, k.ry, p) }; }
    const rx = c.rx + (1 - e) * 26, ry = c.ry, k = 1920 / c.w;
    this.cx.style.opacity = sai(pr(t, this.a, .35)) * (1 - suave(s)); this.cx.style.filter = s ? `blur(${k_ * 20}px)` : 'none';
    this.plano.style.transform = e < 1 || s || Math.abs(rx) > .01 || Math.abs(ry) > .01 ? `translateY(${(1 - e) * 900}px) rotateX(${rx}deg) rotateY(${ry}deg) scale(${1 + k_ * .25})` : 'none';
    this.m.style.transform = `translate(${960 - c.x * k}px,${540 - c.y * k}px) scale(${k})`;
    let x = null; for (const { t: q, d, p } of this.passos) { const m = suave(pr(t, q, d)); x = x ? [mix(x[0], p[0], m), mix(x[1], p[1], m)] : p; }
    if (x) { this.ia.style.transform = `translate(${x[0]}px,${x[1]}px)`; this.ia.style.opacity = pr(t, this.passos[0].t, .25) * (1 - pr(t, this.iaFim ?? 1e9, .25)); }
  }
}
const janela = (...a) => { som(a[3] + .05, 'sobe'); return new Janela(...a); };
const inteira = j => [j.W * 1.24, j.W / 2, j.H / 2];

// ---- O ícone de verdade, o mesmo que o macOS mostra ----
function icone(onde, tam) {
  const e = el(`<div class="icone"><div style="width:${tam}px;height:${tam}px;margin-left:${-tam / 2}px"><img src="../icone/macos-claro.png"><i class="luz"></i></div></div>`, onde), d = e.firstElementChild, luz = e.querySelector('.luz');
  return (t, a, y, esc = 1, gira = true) => {
    const p = mola(pr(t, a, 1.5)), g = 1 - sai5(pr(t, a, 1.7)), l = pr(t, a + .75, 1.1);
    e.style.top = y + 'px'; e.style.opacity = gira ? pr(t, a, .18) : 1;
    d.style.transform = `scale(${esc * (gira ? mix(.25, 1, p) : 1)}) rotateY(${gira ? g * -70 : 0}deg) rotateX(${gira ? g * 24 : 0}deg)`;
    luz.style.background = l > 0 && l < 1 ? `linear-gradient(112deg, transparent ${l * 150 - 42}%, rgba(255,255,255,.75) ${l * 150 - 24}%, transparent ${l * 150 - 6}%)` : 'none';
  };
}

// ==== 1. Gancho ====
{
  const b = C.gancho.b, h = F.h1;
  letreiro([[L('Your AI Can Do', 'A Sua IA Sabe Fazer'), h.a - .1], [L('*More *Than *Chat', 'Mais Que *Conversar'), h.a + (h.b - h.a) * .5]], b - .3, pt ? 184 : 210);
  som(h.a - .1, 'sub'); som(h.a + (h.b - h.a) * .5, 'sub');
}

// ==== 2. Conheça o Savanna ====
{
  const a = C.marca.a, b = C.marca.b, i = F.i1, d = i.b - i.a;
  const cx = cena(a - .1, b + .4, t => {
    const s = pr(t, b - .35, .5), k = entra(s); cx.style.opacity = 1 - suave(s); cx.style.transform = `scale(${1 + (t - a) * .006 + k * .4})`; cx.style.filter = s ? `blur(${k * 20}px)` : 'none';
    ic(t, a, 118); n.querySelectorAll('.r').forEach(w => surge(w, t, i.a + d * .1, 1, 70)); l.querySelectorAll('.r').forEach((w, q) => surge(w, t, i.a + d * .36 + q * .07, .9, 34));
  }), ic = icone(cx, 480);
  const n = el(`<div class="nome" style="top:624px">${palavras('Savanna')}</div>`, cx), l = el(`<div class="linha" style="top:842px">${palavras(L('The Mac Browser for People Who Live With AI', 'O Navegador de Mac para Quem Vive com IA'))}</div>`, cx);
  som(a, 'impacto'); som(a + .75, 'brilho');
}

// ==== 3. A IA age na página ====
{
  const a = C.agir.a, b = C.agir.b, V = F.a2.a;
  letreiro([[L('Just Ask', 'É Só Pedir'), a + .15]], a + 1.35);
  const j = janela(J.win.reserva, 1440, 900, a + 1.35, b - .4), cp = '.composer', g = L(['Choosing', 'Typing', 'Waiting for Your OK'], ['Escolhendo', 'Digitando', 'Esperando Seu OK']);
  j.camera(0, 1, ...inteira(j), 8, -14);
  // O pedido, em tela cheia
  const p = a + 3.1;
  j.camera(p - 1.05, 1.25, 432, 1224, 778);
  j.põe(p - .1, cp, 'focus', 'typing', 'ready'); escreve(p, 1.45, J.pedido, s => { j.q('.typed').textContent = s; });
  const env = p + 1.95; j.move(p + 1, cp + ' .send'); j.clica(env, cp + ' .send'); j.some(env + .3);
  em(env + .08, () => { j.q('.typed').textContent = ''; j.q(cp).classList.remove('typing', 'ready', 'focus'); j.m.classList.add('s-sent'); });
  em(env + .1, () => { j.q('.passo span').textContent = L('Choose', 'Escolher'); });
  // A página, em tela cheia
  const v = env + .3; j.camera(v, 1.15, 736, 632, 470);
  const o = v + 1.15, pega = (t, s, vb, fn, x) => { j.claude(t, s, vb, x); if (fn) em(t + .66, fn); }, on = s => () => j.q(s).classList.add('on');
  pega(o, '.gente i:nth-child(4)', g[0], on('.gente i:nth-child(4)'));
  j.camera(o + .1, 1.4, 640, 592, 496);
  pega(o + .95, '.dias i:nth-child(5)', g[0], on('.dias i:nth-child(5)')); pega(o + 1.9, '.horas i:nth-child(4)', g[0], on('.horas i:nth-child(4)'));
  j.camera(o + 2.65, 1.1, 640, 676, 496);
  const campo = (t, s, x) => { j.claude(t, s, g[1], { fx: .2 }); em(t + .6, () => { j.qa('.campo').forEach(c => c.classList.remove('foco')); j.q(s).classList.add('foco'); j.q('.passo span').textContent = L('Fill In', 'Preencher'); }); escreve(t + .7, .55, x, y => { j.q(s + ' span').textContent = y; }); };
  campo(o + 2.8, '.nm', 'Lia Prado'); campo(o + 4, '.em', 'lia@halo.co');
  em(o + 4.2, () => { j.q('.campo.foco'); }); em(o + 5.2, () => { j.qa('.campo').forEach(c => c.classList.remove('foco')); });
  j.claude(o + 5.2, '.reservar', g[2], { clica: false }); em(o + 5.75, () => { j.q('.passo span').textContent = g[2]; });
  const ok = Math.max(o + 5.95, V + (F.a2.b - F.a2.a) * .72);
  // O OK, em tela cheia
  j.põe(ok, null, 's-ok'); som(ok, 'pop'); j.camera(ok - .1, 1.1, 530, 722, 450);
  j.move(ok + .5, '.okm .ok'); j.põe(ok + 1.2, '.okm .ok', 'hot'); j.clica(ok + 1.35, '.okm .ok'); j.tira(ok + 1.5, null, 's-ok'); j.some(ok + 1.55); em(ok + 1.4, () => { j.iaFim = ok + 1.4; });
  j.põe(ok + 1.6, null, 's-feito'); j.camera(ok + 1.45, 1.1, 736, 632, 430); som(ok + 2.1, 'sucesso');
}

// ==== 4. Aponte e mude o código ====
{
  const a = C.apontar.a, b = C.apontar.b;
  letreiro([[L('Just Point', 'É Só Apontar'), a + .15]], a + 1.35);
  const j = janela(J.win.apontar, 1440, 900, a + 1.35, b - .4), alvo = j.q('.alvo'), pg = 264, tp = 52;
  j.camera(0, 1, ...inteira(j), 8, 14);
  const p = a + 2.7; j.camera(p - .5, 1.3, 1100, 852, 400);
  // O destaque anda com o mouse, de elemento em elemento
  const foca = (t, s, tag) => em(t, () => { const c = j.caixa(s); alvo.style.transition = 'transform .28s cubic-bezier(.3,.9,.3,1), width .28s, height .28s, opacity .2s'; alvo.style.opacity = 1; alvo.style.transform = `translate(${c.x - pg - 4}px,${c.y - tp - 4}px)`; alvo.style.width = c.w + 8 + 'px'; alvo.style.height = c.h + 8 + 'px'; alvo.querySelector('span').textContent = tag; });
  j.move(p + .1, '.anel', .8, .7); foca(p + .35, '.anel', 'div.ring'); j.move(p + .8, '.cta', .7, .6); foca(p + 1.2, '.cta', 'span.cta');
  const k = p + 1.85; j.camera(k - .6, 1.2, 600, 852, 688);
  j.clica(k, '.cta', .7, .6);
  em(k + .05, () => { const c = j.caixa('.cta'); j.q('.pino').style.transform = `translate(${c.x + c.w - pg + 4}px,${c.y - tp - 4}px)`; j.q('.pino').classList.add('on'); j.q('.coment').style.transform = `translate(${c.x + c.w / 2 - 160 - pg}px,${c.y + c.h + 14 - tp}px)`; j.q('.coment').classList.add('on'); });
  som(k + .08, 'pop');
  j.põe(k + .45, '.coment', 'escreve'); escreve(k + .45, 1.2, J.nota, s => { j.q('.coment .tx').textContent = s; });
  const ad = k + 2.1; j.move(ad - .6, '.coment .ok'); j.clica(ad, '.coment .ok'); j.tira(ad + .1, '.coment', 'on'); em(ad + .1, () => { alvo.style.opacity = 0; }); j.some(ad + .3);
  // O painel responde com a mudança, em tela cheia
  j.põe(ad + .15, '.win', 'panel-on'); j.põe(ad + .3, null, 's-sent'); j.camera(ad + .1, 1.1, 436, 1221, 176); j.camera(ad + 1.25, 1.1, 436, 1221, 296, 0, 0, suave);
  j.qa('.cod code').forEach((x, n) => em(ad + 1 + n * .11, () => x.classList.add('in'))); for (let n = 0; n < 9; n++) som(ad + 1 + n * .11, 'tique');
  // E o botão muda
  const m = Math.max(ad + 2.35, F.c2.a + (F.c2.b - F.c2.a) * .45); j.camera(m, 1.05, 560, 632, 640); em(m + .5, () => j.q('.pino').classList.remove('on'));
  j.põe(m + .85, null, 's-novo'); som(m + .85, 'sucesso');
  j.camera(m + 1.7, 1.8, 736, 632, 540);
}

// ==== 5. Abas soltas viram grupos ====
{
  const a = C.organizar.a, b = C.organizar.b, o = F.o1, d = o.b - o.a;
  const gs = [['#4f82ee', L('Trip to Lisbon', 'Lisboa'), [['booking', L('Hotels', 'Hotéis')], ['maps', 'Google Maps'], ['timeout', 'Time Out'], ['tripadvisor', 'Tripadvisor'], ['calendar', 'Calendar']]],
    ['#ec8a3c', L('Launch', 'Lançamento'), [['docs', L('Launch Plan', 'Plano')], ['github', 'GitHub'], ['notion', 'Notion'], ['meet', 'Google Meet'], ['gmail', 'Inbox']]],
    ['#8a5cd0', L('Reading', 'Leitura'), [['nyt', 'New York Times'], ['verge', 'The Verge'], ['medium', 'Medium'], ['wikipedia', 'Wikipedia'], ['news', L('Morning Ledger', 'Diário da Manhã')]]],
    ['#2fa866', L('Weekend', 'Fim de Semana'), [['youtube', 'YouTube'], ['whatsapp', 'WhatsApp'], ['apple', 'Apple'], ['timeout', L('Restaurants', 'Restaurantes')], ['maps', L('Beaches', 'Praias')]]]];
  let semente = 5; const sorte = () => (semente = (semente * 16807) % 2147483647) / 2147483647;
  const k = o.a + d * .52, abas = [];
  const cx = cena(a - .05, b + .3, t => {
    const s = pr(t, b - .35, .5); cx.style.opacity = 1 - suave(s); cx.style.transform = `scale(${1 + sai(pr(t, k + .4, b - k)) * .06 + entra(s) * .3})`; cx.style.filter = s ? `blur(${entra(s) * 18}px)` : 'none';
    abas.forEach(({ e, x0, y0, r, x1, y1, n }) => {
      const p = mola(pr(t, a + n * .03, .9)), q = mola(pr(t, k + .12 + (n % 5) * .05 + Math.floor(n / 5) * .06, 1.25)), v = Math.sin(t * .9 + n) * 7 * (1 - q);
      e.style.opacity = cl(p * 2); e.style.transform = `translate(${mix(x0, x1, q)}px,${mix(y0, y1, q) + v - Math.sin(cl(q) * Math.PI) * 60}px) rotate(${r * (1 - q)}deg) scale(${mix(.5, 1, p) * mix(1.04, 1, q)})`;
    });
    grupos.forEach((g, i) => surge(g, t, k + .55 + i * .08, .8, 40));
    const m = mola(pr(t, a + .75, .8)), z = pr(t, k + .1, .3), ap = 1 - Math.sin(pr(t, k - .04, .22) * Math.PI) * .06;
    bot.style.opacity = cl(m * 2) * (1 - z); bot.style.transform = `scale(${mix(.7, 1, m) * ap * (1 - z * .25)})`; bot.style.filter = z ? `blur(${z * 14}px)` : 'none';
    const c = suave(pr(t, a + .95, k - a - 1.1)); seta.style.opacity = pr(t, a + .95, .2) * (1 - pr(t, k + .2, .2)); seta.style.transform = `translate(${mix(1540, 1090, c)}px,${mix(980, 570, c)}px) scale(${1 - Math.sin(pr(t, k - .04, .22) * Math.PI) * .14})`;
  });
  gs.forEach(([c, , l], gi) => l.forEach(([f, s], i) => {
    const n = gi * 5 + i, cel = (n * 7) % 20, x0 = 190 + (cel % 5) * 385 + (sorte() - .5) * 170, y0 = 130 + Math.floor(cel / 5) * 270 + (sorte() - .5) * 150;
    abas.push({ e: el(`<div class="aba"><img src="../../cenas/fav/${f}.png"><span>${s}</span></div>`, cx), x0, y0, r: (sorte() - .5) * 22, x1: 285 + gi * 450, y1: 420 + i * 88, n });
  }));
  const grupos = gs.map(([c, n], i) => el(`<div class="grupo" style="left:${285 + i * 450}px;top:290px;--c:${c}">${J.pasta}<span>${n}</span></div>`, cx));
  const bot = el(`<div class="botao">${J.sf['sparkles.rectangle.stack']}<span>${L('Organize Tabs', 'Organizar Abas')}</span></div>`, cx), seta = el(J.cur.replace('class="cur"', 'class="seta"'), cx);
  som(a, 'sobe'); som(k, 'clique'); som(k + .12, 'passa'); for (let i = 0; i < 4; i++) som(k + .55 + i * .08, 'pop');
}

// ==== 6. Reunião ====
{
  const a = C.reuniao.a, b = C.reuniao.b;
  letreiro([[L('Who Said What', 'Quem Disse o Quê'), a + .15]], a + 1.35);
  const j = janela(J.win.reuniao, 1440, 900, a + 1.35, b - .4), linhas = j.qa('.mrow'), ini = a + 2.5;
  j.camera(0, 1, ...inteira(j), 8, -14);
  j.camera(ini - .1, 1.4, 900, 990, 253); j.camera(ini + 1.6, 1.2, 436, 1221, 180);
  linhas.forEach((r, n) => {
    const t = ini + .2 + n * 1.5, x = r.dataset.text;
    em(t, () => {
      j.qa('.mtile.speak').forEach(q => q.classList.remove('speak')); j.q(`.mtile[data-p="${r.dataset.n}"]`).classList.add('speak');
      const v = r.querySelector('.mav'), av = j.q('.cav'); av.textContent = v.textContent; ['--bg', '--fg'].forEach(p => av.style.setProperty(p, v.style.getPropertyValue(p)));
      j.q('.cn').textContent = r.querySelector('.mh span').textContent; j.q('.cap').classList.add('on');
      j.qa('.mrow.live').forEach(q => q.classList.remove('live')); r.classList.add('in', 'live');
    });
    som(t, 'pop'); escreve(t + .1, .95, x, s => { j.q('.ctx').textContent = s; r.querySelector('p').textContent = s || '\u00a0'; }, true);
  });
  // Resumir › Minhas Tarefas
  const k = Math.max(ini + 5.35, F.r2.a - .75), dd = '.mact .dd';
  j.camera(k - .95, 1.05, 436, 1221, 774); j.move(k - .75, dd); j.clica(k, dd); j.põe(k + .06, '.mres', 'on');
  j.move(k + .25, '.mres .mt', .4); j.põe(k + .6, '.mres .mt', 'hot'); j.clica(k + .75, '.mres .mt', .4); j.tira(k + .9, '.mres', 'on'); j.some(k + .95);
  j.põe(k + .95, null, 's-tar'); j.camera(k + .9, 1.05, 436, 1221, 160); som(k + 1.5, 'brilho');
  j.qa('.tar').forEach((x, n) => { em(k + 1.65 + n * .16, () => x.classList.add('in')); som(k + 1.65 + n * .16, 'pop'); });
  j.camera(k + 2.15, 1.2, 436, 1221, 222, 0, 0, suave); const c = k + 3.4; j.move(c - .6, '.tar i'); j.clica(c, '.tar i'); j.põe(c + .05, '.tar', 'ok'); som(c + .08, 'sucesso');
}

// ==== 7. Tudo junto, 8. Fim: o ícone é o centro do mosaico, e a câmera volta para ele ====
{
  const a = C.tudo.a, b = C.tudo.b, f = C.fim.a, e = F.e1, d = e.b - e.a, fv = n => `<img src="../../cenas/fav/${n}.png">`;
  // colunas de 432 com 24 de vão; a do meio é a do ícone
  const X = [60, 516, 972, 1428], Y = [60, 388, 716], w1 = 432, h1 = 304, w2 = 888, h2 = 632;
  const T = [
    [X[0], Y[0], w1, h1, '', `<img src="../../apps/chrome.png" width="124" height="124">${L('Chrome Extensions', 'Extensões do Chrome')}`],
    [X[1], Y[0], w2, h1, 'esc', `<span class="g">WebKit</span>${L('Safari’s Engine', 'O Motor do Safari')}`],
    [X[3], Y[0], w1, h1, '', `<div class="par"><img src="../../apps/claude.png"><img src="../../apps/codex.png"></div>Claude ${L('and', 'e')} Codex`],
    [X[0], Y[1], w1, h1, '', `<div class="bol"><i style="background:#4f82ee">P</i><i style="background:#ec8a3c">${L('W', 'T')}</i><i style="background:#8a5cd0">H</i></div>${L('Profiles', 'Perfis')}`],
    [X[1], Y[1], w2, h2, 'centro', ''],
    [X[3], Y[1], w1, h1, '', `<div class="dorme"><i></i><i></i><i></i><i></i></div>${L('Idle Tabs Sleep', 'Aba Parada Hiberna')}`],
    [X[0], Y[2], w1, h1, '', `<span style="color:#e5484d">${J.sf['hand.raised.fill']}</span>${L('No Ads', 'Sem Anúncios')}`],
    [X[3], Y[2], w1, h1, '', `<span style="color:#7c5cff">${J.sf.touchid}</span>${L('Touch ID Privacy', 'Privada com Touch ID')}`]
  ];
  const cx = cena(a - .1, 1e9, t => {
    // Abre no ícone, recua para o mosaico e, no fim, volta: os cartões saem do quadro.
    const p = vem(pr(t, a + .5, 1.6)), q = vem(pr(t, f - .55, 1.3)), z = mix(mix(1.75, 1, p) - (1 - p) * 0 + pr(t, a + 2, b - a - 2) * .02, 1.9, q);
    const ex = 960, ey = mix(704, 704, p);
    mos.style.transform = `translate(960px,540px) scale(${z}) translate(${-ex}px,${-mix(mix(ey, 540, p), ey, q)}px)`;
    ts.forEach((x, i) => { const c = i === 4, m = mola(pr(t, a + .75 + [0, .12, .24, .1, 0, .3, .2, .36][i], 1.1)); x.style.opacity = c ? 1 : cl(m * 1.6) * (1 - pr(q, .55, .4)); if (!c) x.style.transform = `scale(${mix(.8, 1, m)})`; });
    centro.style.background = `rgba(255,255,255,${(p * (1 - q)).toFixed(3)})`; centro.style.boxShadow = p * (1 - q) > .02 ? `0 0 0 1px rgba(0,0,0,${.04 * p * (1 - q)}), 0 18px 50px rgba(20,20,40,${.07 * p * (1 - q)})` : 'none';
    [...dorme].forEach((x, i) => { x.style.opacity = 1 - .72 * pr(t, a + 2.6 + i * .3, .5); });
    const sobe = vem(pr(t, f - .2, 1.3)); ic(t, a, mix(540, 292, sobe) - 240, mix(mix(1.1, 1.02, p), .82, sobe));
    n.querySelectorAll('.r').forEach(w => surge(w, t, Math.max(f + .55, e.a - .1), 1, 70)); l.querySelectorAll('.r').forEach((w, i) => surge(w, t, Math.max(f + 1, e.a + d * .34) + i * .07, .9, 34)); u.querySelectorAll('.r').forEach(w => surge(w, t, e.b + .1, .9, 26));
    const cy = mix(mix(540, 704, p), 540, q); palcoIc.style.transform = `translateY(${(cy - 540) * (1 - sobe)}px)`;
  });
  const mos = el('<div style="position:absolute;left:0;top:0;transform-origin:0 0;width:1920px;height:1080px"></div>', cx);
  const ts = T.map(([x, y, w, h, c, html]) => el(`<div class="tile ${c}" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px">${html}</div>`, mos)), centro = ts[4], dorme = ts[5].querySelectorAll('.dorme i');
  ts.forEach(x => x.querySelectorAll('span > .sf').forEach(s => { const k = 118 / parseFloat(s.style.height); s.style.width = parseFloat(s.style.width) * k + 'px'; s.style.height = '118px'; }));
  const palcoIc = el('<div style="position:absolute;inset:0"></div>', cx), ic = icone(palcoIc, 480);
  const n = el(`<div class="nome" style="top:500px">${palavras('Savanna')}</div>`, cx), l = el(`<div class="linha" style="top:728px;font-size:76px;line-height:88px;color:#1d1d1f">${palavras(L('Put Your AI to Work', 'Ponha a Sua IA para Trabalhar'))}</div>`, cx), u = el(`<div class="linha" style="top:858px;font-size:44px">${palavras('savannabrowser.com')}</div>`, cx);
  som(a, 'impacto'); som(a + .6, 'passa'); som(f - .3, 'passa'); som(f + .55, 'impacto'); som(e.b + .1, 'brilho');
}

// ---- Relógio ----
eventos.sort((a, b) => a.t - b.t);
let ev = 0; const feitas = new Set(), nasc = new WeakMap();
window.DURACAO = dur;
window.render = t => {
  while (ev < eventos.length && eventos[ev].t <= t) eventos[ev++].fn();
  contas.forEach((c, i) => { if (t < c.t || feitas.has(i)) return; const p = pr(t, c.t, c.d); c.fn(p); if (p >= 1) feitas.add(i); });
  pinturas.forEach(f => f(t));
  // As transições e animações do CSS andam com o tempo do filme.
  for (const a of document.getAnimations()) {
    if (!nasc.has(a)) { nasc.set(a, t); a.pause(); }
    const x = (t - nasc.get(a)) * 1000, fim = a.effect.getComputedTiming().endTime;
    if (x >= fim) a.finish(); else a.currentTime = x;
  }
};
