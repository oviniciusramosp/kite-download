// O roteiro do filme: uma função do tempo por ato. As janelas tocam os roteiros das cenas pelo cenas/motor.js, e aqui
// ficam a câmera, os títulos, a faixa dos perfis e as passagens. Os tempos são segundos desde o começo do ato.
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const lim = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), mix = (a, b, k) => a + (b - a) * k;
  // Curvas. `chega` é uma mola sem volta, `mola` é a do SwiftUI (duration, bounce), `viaja` é a da câmera.
  const chega = (t, d = .8) => { const w = 6.6 / d; return t <= 0 ? 0 : 1 - (1 + w * t) * Math.exp(-w * t); };
  const mola = (t, d = .5, b = .2) => { if (t <= 0) return 0; const z = 1 - b, w = 2 * Math.PI / d, q = w * Math.sqrt(1 - z * z); return 1 - Math.exp(-z * w * t) * (Math.cos(q * t) + z * w / q * Math.sin(q * t)); };
  const viaja = x => { x = lim(x); return x < .42 ? .5 * Math.pow(x / .42, 3.2) : 1 - .5 * Math.pow((1 - x) / .58, 3.4); };
  const some = (t, d = .35) => { const x = lim(t / d); return x * x * (3 - 2 * x); };

  const eventos = window.eventos = []; let agora = 0;
  const toca = (tipo, x = {}) => eventos.push({ t: agora, tipo, ...x });
  const uma = new Set(), quando = (cond, nome, f) => { if (cond && !uma.has(nome)) { uma.add(nome); f(); } };

  // O cursor das cenas mede a janela na tela: com a câmera, a escala é a que ela tem agora.
  const M = SavannaCenas.Cena.prototype;
  M.center = function (el) { const a = el.getBoundingClientRect(), b = this.inn.getBoundingClientRect(), k = b.width / this.inn.offsetWidth; return [(a.left + a.width / 2 - b.left) / k, (a.top + a.height / 2 - b.top) / k]; };
  const on = M.on, click = M.click, write = M.write;
  M.on = function (l) { on.call(this, l); [].concat(l).forEach(m => { (this.marca = this.marca || {})[m] = agora; toca('marca', { m, cena: this.fig.dataset.cena }); }); };
  M.click = async function (n) { const p = this.rest; this.rest = function (ms) { if (this.cur.classList.contains('down')) toca('clique'); return p.call(this, ms); }; try { return await click.call(this, n); } finally { this.rest = p; } };
  M.write = function (el, n) { if (n > 0 && n < 1e5 && el.dataset.n === 'pergunta') toca('tecla'); return write.call(this, el, n); };
  const cena = n => { const f = $(`.sv[data-cena=${n}]`); return f._cena || (f._cena = new SavannaCenas.Cena(f)); };
  const roda = (n, passos) => { const c = cena(n); c.passos = passos; c.size(); c.play(); };

  // Câmera: o ponto (x, y) da janela fica em (sx, sy) do palco, com z pixels por ponto. O caminho entre dois quadros
  // é o de um zoom de verdade, em linha reta para onde a câmera vai.
  const POSE = { x: 0, y: 0, z: 1, sx: 960, sy: 540, rx: 0, ry: 0 };
  const caminho = (t, p0, trechos) => {
    let p = { ...POSE, ...p0 };
    for (const [ini, dur, alvo, curva = viaja, arco = 0] of trechos) {
      if (t <= ini) break;
      const q = { ...p, ...alvo }, k = curva((t - ini) / dur), r = {};
      r.z = Math.exp(mix(Math.log(p.z), Math.log(q.z), k));
      const u = Math.abs(q.z / p.z - 1) > .02 ? (1 / r.z - 1 / p.z) / (1 / q.z - 1 / p.z) : k;
      for (const c of ['x', 'y']) r[c] = mix(p[c], q[c], u);
      for (const c of ['sx', 'sy', 'rx', 'ry']) r[c] = mix(p[c], q[c], k);
      if (arco) r.z *= 1 - arco * Math.pow(Math.sin(Math.PI * lim(k)), 2);
      p = r;
    }
    return p;
  };
  const filma = (fig, p, o = 1, dy = 0, b = 0) => {
    // Depois de um quadro em perspectiva, o Chromium guarda a janela desenhada em 1x. De volta ao plano, ela entra de novo
    // na página, para ser redesenhada nítida em qualquer zoom.
    const tres = !!(Math.abs(p.rx) > .01 || p.ry); if (fig._tres && !tres) fig.parentNode.insertBefore(fig, fig.nextSibling); fig._tres = tres;
    fig.style.transform = `translate(${p.sx}px,${p.sy + dy}px) ${tres ? `perspective(2600px) rotateX(${p.rx}deg) rotateY(${p.ry}deg) ` : ''}scale(${p.z}) translate(${-p.x}px,${-p.y}px)`;
    fig.style.opacity = o; fig.style.filter = b > .05 ? `blur(${b / p.z}px)` : '';
  };
  // Título: as palavras chegam uma a uma, saindo do desfoque, e vão embora juntas.
  const titulo = (id, t, y, ini, fim, x = 0) => {
    const el = $('#' + id), vis = t > ini && t < fim + .5; el.style.visibility = vis ? '' : 'hidden'; if (!vis) return;
    el.style.transform = `translate(${x}px,${y}px)`;
    const s = some(t - fim, .38);
    $$('.pl', el).forEach((w, i) => {
      const k = chega(t - ini - i * .055, .75);
      w.style.opacity = lim(k * 1.15) * (1 - s); w.style.transform = `translateY(${(1 - k) * 46 - s * 26}px)`;
      const b = (1 - k) * 14 + s * 10; w.style.filter = b > .1 ? `blur(${b}px)` : '';
    });
  };

  // ---------- A faixa dos perfis (UI/ProfileDock.swift, as mesmas contas) ----------
  const LARG = 240, N = 6;
  const faixa = (cursor, atual) => {
    const poe = (ts, x) => ts.map(s => { const r = [x + s / 2, s]; x += s + 8; return r; }), total = ts => ts.reduce((a, b) => a + b, 0) + 8 * (N - 1);
    if (cursor == null) { const ts = Array.from({ length: N }, (_, i) => i === atual ? 8 : 6); return poe(ts, (LARG - total(ts)) / 2); }
    const base = Math.min(22, (LARG - 8 * (N - 1)) / N * .85), rep = poe(Array(N).fill(base), (LARG - total(Array(N).fill(base))) / 2);
    let ts = rep.map(([c]) => base + base * (Math.cos(Math.min(Math.abs(cursor - c) / 60, 1) * Math.PI) + 1) / 2);
    const sala = LARG - 8 * (N - 1), usa = ts.reduce((a, b) => a + b, 0); if (usa > sala) ts = ts.map(s => s * sala / usa);
    const g = poe(ts, 0); let anc;
    if (cursor <= rep[0][0]) anc = g[0][0] + cursor - rep[0][0];
    else if (cursor >= rep[N - 1][0]) anc = g[N - 1][0] + cursor - rep[N - 1][0];
    else { let i = N - 1; while (rep[i][0] > cursor) i--; anc = g[i][0] + (cursor - rep[i][0]) / (rep[i + 1][0] - rep[i][0]) * (g[i + 1][0] - g[i][0]); }
    return poe(ts, Math.max(0, Math.min(cursor - anc, LARG - total(ts))));
  };
  const dock = { x: null, v: null, aberto: 0, dica: Array(N).fill(0), atual: 0, ultimo: -1 };
  const andaDock = (cursor, dt) => {
    const alvo = faixa(cursor, dock.atual), W = 2 * Math.PI / .24, Z = .88;
    if (!dock.x) { dock.x = alvo.map(a => [...a]); dock.v = alvo.map(() => [0, 0]); }
    for (let n = 0; n < 8; n++) dock.x.forEach((p, i) => { for (const c of [0, 1]) { const a = W * W * (alvo[i][c] - p[c]) - 2 * Z * W * dock.v[i][c]; dock.v[i][c] += a * dt / 8; p[c] += dock.v[i][c] * dt / 8; } });
    dock.aberto += ((cursor == null ? 0 : 1) - dock.aberto) * (1 - Math.exp(-dt / .055));
    let perto = -1; if (cursor != null) { let m = 1e9; dock.x.forEach((p, i) => { const d = Math.abs(p[0] - cursor); if (d < m) { m = d; perto = i; } }); if (m > dock.x[perto][1] / 2 + 5) perto = -1; }
    if (perto !== dock.ultimo) { if (perto >= 0) toca('perfil', { i: perto }); dock.ultimo = perto; }
    $$('.faixa .pf').forEach((el, i) => {
      const [c, s] = dock.x[i]; el.style.transform = `translate(${c}px,${44 - s / 2}px) scale(${s / 44})`;
      el.firstElementChild.style.opacity = dock.aberto;
      if (i === N - 1) el.style.background = `rgba(0,0,0,${mix(.16, .1, dock.aberto)})`;
    });
    const at = $('.faixa .atual'); at.style.transform = `translate(${dock.x[dock.atual][0]}px,50px) scale(${mix(.01, 1, dock.aberto)})`; at.style.opacity = dock.aberto;
    $$('.faixa .dica').forEach((el, i) => {
      const k = dock.dica[i] += ((i === perto ? 1 : 0) - dock.dica[i]) * (1 - Math.exp(-dt / (i === perto ? .06 : .035))), [c, s] = dock.x[i];
      el.style.opacity = k; el.style.transform = `translate(${c}px,${44 - s - 8 + (1 - k) * 4}px) translate(-50%,-100%) scale(${mix(.96, 1, k)})`;
    });
  };

  // ---------- Atos ----------
  const ATOS = {
    marca: [0, 4.5, t => {
      const ic = $('#marca .icone'), p = mola(t - .35, .62, .32), sobe = viaja((t - 1.25) / .95), s = some(t - 4, .4);
      ic.style.transform = `translate(${960 - 210}px,${mix(330, 118, sobe) - s * 30}px) scale(${lim(p, 0, 2) * mix(1, .72, sobe)})`; ic.style.opacity = lim((t - .35) * 8) * (1 - s);
      ic.style.filter = `drop-shadow(0 30px 50px rgba(20,24,40,${.12 * lim(p)}))` + (s ? ` blur(${s * 10}px)` : '');
      quando(t > .35, 'pop', () => toca('icone')); quando(t > 1.75, 'tm', () => toca('titulo'));
      titulo('t-marca', t, 540, 1.75, 3.95);
    }],

    abertura: [4.2, 15.3, (t, dt) => {
      const fig = $('#abertura .sv'), c = cena('abertura');
      quando(true, 'ab', () => { c.size(); c.reset(); c.inn.classList.add('corte'); toca('janela'); });
      // A janela levanta do fundo enquanto a interface se monta.
      const pecas = fig._pecas || (fig._pecas = [...$$('.p1 .list > li', fig).map((e, i) => [e, .35 + i * .035, -22, 0]), ...$$('.tbar .ib', fig).map((e, i) => [e, .45 + i * .04, 0, 10]), [$('.addr', fig), .55, 0, 10], [$('.pg', fig), .5, 0, 26], [$('.faixa', fig), .95, 0, 8]]);
      if (t < 2.4) pecas.forEach(([e, i, dx, dy]) => { const k = chega(t - i, .7); e.style.opacity = lim(k); e.style.transform = k > .999 ? '' : `translate(${dx * (1 - k)}px,${dy * (1 - k)}px)`; });
      quando(t >= 2.4, 'solta', () => { pecas.forEach(([e]) => { e.style.opacity = e.style.transform = ''; }); c.inn.classList.remove('corte'); });
      const e = chega(t, 1.5), z0 = 1.08;
      const p = caminho(t, { x: 720, y: 450, z: z0, rx: 26, sy: 560 }, [
        [0, 1.9, { rx: 0, sy: 540, z: 1.1 }, x => x >= 1 ? 1 : chega(x * 1.9, 1.5)],
        [2.7, 1.45, { x: 141, y: 826, z: 6.3, sy: 590 }],
        [8.55, 1.5, { x: 720, y: 450, z: 1.13, sy: 540 }]]);
      const s = some(t - 10.55, .45);
      filma(fig, { ...p, z: p.z * (1 + .004 * t) * (1 - .05 * s) }, lim(t * 3.2) * (1 - s), (1 - e) * 620 - s * 60, s * 10);
      // O mouse atravessa a faixa da esquerda para a direita, volta e escolhe o Trabalho.
      const T0 = 4.35, T1 = 6.95, vai = lim((t - T0) / (T1 - T0)), volta = viaja((t - 7.05) / 1.0), reta = .45 * (vai * vai * (3 - 2 * vai)) + .55 * vai;
      const alvoX = 74; let mx = mix(-34, 206, reta); if (t > 7.05) mx = mix(206, alvoX, volta);
      const sai = viaja((t - 8.9) / 1.1), my = mix(32, 36, vai) + sai * -250, mxx = mx + sai * 330;
      const cur = $('.cur', fig), dentro = mxx >= 0 && mxx <= LARG && my >= 0;
      cur.style.transition = 'none'; cur.style.opacity = lim((t - T0 + .35) * 4) * (1 - lim((t - 9.7) * 4)); cur.style.transform = `translate(${12 + mxx}px,${805 + my}px)`;
      quando(t > 8.25, 'esc', () => { toca('clique'); cur.classList.add('down'); });
      quando(t > 8.39, 'esc2', () => { cur.classList.remove('down'); dock.atual = 1; c.on(['trabalho']); });
      andaDock(t > T0 - .1 && dentro ? mxx : null, dt);
    }],

    links: [14.9, 20.8, t => {
      const fig = $('#links .sv');
      quando(t > .25, 'lk', () => { toca('janela'); roda('profiles', [['wait', .75], ['click', 'link'], ['on', ['trabalho']], ['hideCursor'], ['wait', .5], ['on', ['aba']]]); });
      const c = cena('profiles'), m = c.marca && c.marca.trabalho ? agora - c.marca.trabalho : -1, e = chega(t - .15, 1.1), s = some(t - 5.45, .4);
      const p = caminho(t, { x: 520, y: 215, z: 2.75 }, [[2.05, 1.35, { x: 432, y: 270, z: 1.42, sy: 640 }]]);
      filma(fig, { ...p, z: p.z * (1 + .006 * t) * (1 - .05 * s) }, lim((t - .15) * 4) * (1 - s), (1 - e) * 420 - s * 60, s * 10);
      quando(t > 2.75, 'tl', () => toca('titulo'));
      titulo('t-links', t, 110, 2.75, 5.45);
    }],

    ia: [20.6, 31.9, t => {
      quando(t > .1, 'ti', () => toca('titulo')); titulo('t-ia', t, 421, .1, 1.95);
      const fig = $('#ia .sv');
      quando(t > 2, 'ia', () => { toca('janela'); roda('ai', [['wait', .55], ['click', 'ia'], ['on', ['painel']], ['wait', .25], ['click', 'campo'], ['on', ['foco']], ['wait', .1], ['type', 'pergunta', .042], ['on', ['pronto']], ['wait', .05],
        ['click', 'enviar'], ['on', ['enviou']], ['off', ['pronto']], ['wait', .25], ['hideCursor'], ['wait', .75], ['on', ['resposta']]]); });
      const e = chega(t - 2, 1.2), s = some(t - 10.85, .42);
      const p = caminho(t, { x: 720, y: 450, z: 1.12, rx: 14 }, [[2, 1.15, { rx: 0 }, x => x >= 1 ? 1 : chega(x * 1.15, .85)],
        [3.65, 1.3, { x: 1200, y: 776, z: 2.85 }], [7.2, 1.45, { x: 1200, y: 212, z: 2.5 }, viaja, .42]]);
      filma(fig, { ...p, z: p.z * (1 + .005 * Math.max(0, t - 2)) * (1 - .05 * s) }, lim((t - 2) * 4) * (1 - s), (1 - e) * 560 - s * 60, s * 10);
    }],

    pedido: [31.5, 37.4, t => {
      titulo('t-pedido', t, 430, .15, 5.15, 150); quando(t > .15, 'tp', () => toca('titulo'));
      const cx = $('.conversa'), s = some(t - 5.2, .4), b = $$('.bubble'), ini = [.95, 1.55, 2.15, 3.15];
      // A conversa sobe conforme os balões entram, como num app de mensagens.
      let alt = 0; b.forEach((el, i) => { const k = chega(t - ini[i], .55); alt += k * (el.offsetHeight + (i === 3 ? 28 : i ? 10 : 0)); });
      cx.style.transform = `translate(900px,${540 + 268 - alt * .5 - 268}px)`; cx.style.opacity = 1 - s; cx.style.filter = s ? `blur(${s * 10}px)` : '';
      b.forEach((el, i) => { const k = mola(t - ini[i], .5, .22), a = lim((t - ini[i]) * 7); el.style.opacity = a; el.style.transform = `translateY(${(1 - k) * 60}px) scale(${mix(.8, 1, k)})`; quando(t > ini[i], 'b' + i, () => toca(i < 3 ? 'balao' : 'resposta')); });
    }],

    memoria: [37.1, 44.85, t => {
      quando(t > .1, 'tmem', () => toca('titulo')); titulo('t-memoria', t, 421, .1, 1.95);
      const fig = $('#memoria .sv');
      quando(t > 2, 'mem', () => { toca('janela'); roda('memory', [['wait', .75], ['click', 'liberar'], ['on', ['livre']], ['count', 'numeros', 1.7], ['wait', .4], ['hideCursor']]); });
      const e = chega(t - 2, 1.2), s = some(t - 7.25, .42);
      const p = caminho(t, { x: 828, y: 352, z: 2.95 }, [[5.0, 1.5, { x: 720, y: 450, z: 1.13 }]]);
      filma(fig, { ...p, z: p.z * (1 + .008 * Math.max(0, t - 2)) * (1 - .05 * s) }, lim((t - 2) * 4) * (1 - s), (1 - e) * 520 - s * 60, s * 10);
    }],

    meet: [44.55, 52.5, t => {
      const fig = $('#meet .sv');
      quando(t > .15, 'tme', () => toca('titulo')); titulo('t-meet', t, 96, .15, 3.05);
      quando(t > .5, 'mt', () => { toca('janela'); roda('meet', [['wait', .55], ['on', ['fala0', 'vivo0']], ['wait', .2], ['type', 'texto0', .1], ['wait', .25], ['off', ['vivo0']], ['wait', .15], ['on', ['fala1', 'vivo1']], ['wait', .2], ['type', 'texto1', .1],
        ['click', 'print'], ['on', ['flash', 'foto']], ['wait', .5], ['hideCursor'], ['off', ['flash', 'vivo1']], ['wait', .3], ['on', ['fala2', 'vivo2']], ['wait', .2], ['type', 'texto2', .1], ['wait', .3], ['off', ['vivo2']]]); });
      const e = chega(t - .4, 1.2), s = some(t - 7.45, .42);
      const p = caminho(t, { x: 680, y: 320, z: 1.24, sy: 640 }, [[3.1, 1.4, { x: 1010, y: 232, z: 2.32, sy: 540 }]]);
      filma(fig, { ...p, z: p.z * (1 + .004 * t) * (1 - .05 * s) }, lim((t - .4) * 4) * (1 - s), (1 - e) * 520 - s * 60, s * 10);
    }],

    // Três janelas lado a lado: a câmera anda para a direita e cada uma toca quando chega ao meio.
    trio: [52.1, 62.3, t => {
      const passa = [3.1, 6.6], D = 1500, k = [viaja((t - passa[0] + .1) / 1.05), viaja((t - passa[1] + .1) / 1.05)], cam = D * (k[0] + k[1]), e = chega(t - .1, 1.1), s = some(t - 9.7, .42);
      quando(t > .1, 'r1', () => { toca('janela'); roda('later', [['wait', .45], ['on', ['aberta']], ['wait', .1], ['click', 'mais'], ['on', ['guardou']]]); });
      quando(t > passa[0], 'r2', () => { toca('passa'); roda('ads', [['wait', .1], ['click', 'cadeado'], ['on', ['sobre', 'menu']], ['wait', .05], ['click', 'chave'], ['on', ['ligado']], ['wait', .15], ['on', ['limpa']], ['wait', .3], ['off', ['menu', 'sobre']], ['hideCursor']]); });
      quando(t > passa[1], 'r3', () => { toca('passa'); const c = cena('lock'); c.size(); c.reset(); c.inn.classList.add('corte'); c.on(['tranca']); void c.inn.offsetWidth; roda3(); });
      const tam = { later: [864, 580, 1.36], ads: [760, 522, 1.5], lock: [760, 522, 1.5] };
      ['later', 'ads', 'lock'].forEach((n, i) => { const [w, h, z] = tam[n], x = 960 + i * D - cam, ido = lim(Math.abs(x - 960) / D);
        filma($(`.sv[data-cena=${n}]`), { ...POSE, x: w / 2, y: h / 2, z: z * mix(1, .92, ido) * (1 + .004 * t) * (1 - .05 * s), sx: x, sy: 645 }, lim((t - .1) * 4) * (1 - s), i ? -s * 60 : (1 - e) * 420 - s * 60, s * 10); });
      titulo('t-later', t, 110, .35, passa[0] - .15); titulo('t-ads', t, 110, passa[0] + .4, passa[1] - .15); titulo('t-lock', t, 110, passa[1] + .4, 9.7);
    }],

    motor: [62, 65.8, t => {
      const s = some(t - 3.3, .4);
      ['chrome', 'safari'].forEach((n, i) => { const p = mola(t - .15 - i * .12, .6, .28), el = $('#' + n); el.style.transform = `translate(${960 - 115 + (i ? 135 : -135)}px,${210 - s * 30}px) scale(${Math.max(0, p)})`; el.style.opacity = lim((t - .15 - i * .12) * 8) * (1 - s); el.style.filter = s ? `blur(${s * 10}px)` : ''; });
      quando(t > .15, 'ap', () => toca('balao')); quando(t > .27, 'ap2', () => toca('balao')); quando(t > .55, 'tmo', () => toca('titulo'));
      titulo('t-motor', t, 520, .55, 3.25);
    }],

    fim: [65.6, 70.7, t => {
      const p = mola(t - .1, .62, .3), ic = $('#fim .icone');
      ic.style.transform = `translate(750px,120px) scale(${Math.max(0, p) * .84})`; ic.style.opacity = lim((t - .1) * 8); ic.style.filter = 'drop-shadow(0 30px 50px rgba(20,24,40,.12))';
      quando(t > .1, 'fi', () => toca('final'));
      titulo('t-nome', t, 520, .5, 99); titulo('t-fim', t, 682, .85, 99); titulo('t-url', t, 762, 1.15, 99);
    }],
  };
  // A janela privada já começa trancada, e o Touch ID abre.
  const roda3 = () => { const c = cena('lock'), r = c.reset; c.reset = () => { c.flags.delete('abriu'); c.inn.classList.remove('corte'); }; roda('lock', [['wait', .35], ['click', 'desbloquear'], ['on', ['abriu']], ['wait', .45], ['hideCursor'], ['off', ['tranca']]]); c.reset = r; };

  // Fundo: os dois brilhos do site, que andam devagar e pegam a cor do assunto.
  const COR = [[0, '#f5a524', '#0071e3'], [4, '#7fb0ff', '#4f82ee'], [12.7, '#f5a524', '#ec8a3c'], [15, '#7fb0ff', '#f5a524'], [20.6, '#f7a27c', '#8fb4ff'], [31.6, '#6db3ff', '#0071e3'], [37, '#7fd6c2', '#4f82ee'], [44.4, '#8ab4f8', '#f5a524'],
    [52.3, '#f5a524', '#4f82ee'], [58.9, '#a594ff', '#7C5CFF'], [62.1, '#f5a524', '#0071e3']].map(([t, a, b]) => [t, ...[a, b].map(h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)))]);
  const fundo = t => {
    let i = COR.length - 1; while (COR[i][0] > t) i--;
    const a = COR[Math.max(0, i - 1)], b = COR[i], k = i ? some(t - b[0], 1.3) : 1;
    [['#g1', 1, -420 + 90 * Math.sin(t * .13), -470 + 60 * Math.cos(t * .17), .2], ['#g2', 2, 760 + 80 * Math.cos(t * .11), 330 + 70 * Math.sin(t * .15), .17]].forEach(([s, n, x, y, o]) => {
      const c = [0, 1, 2].map(j => Math.round(mix(a[n][j], b[n][j], k))).join(','), el = $(s);
      el.style.transform = `translate(${x}px,${y}px)`; el.style.background = `radial-gradient(closest-side, rgba(${c},${o}), rgba(${c},${o * .55}) 38%, rgba(${c},${o * .16}) 72%, rgba(${c},0))`;
    });
  };

  window.DURACAO = Math.max(...Object.values(ATOS).map(a => a[1]));
  let ultimo = 0;
  window.desenha = t => {
    const dt = lim(t - ultimo, .0001, .05); ultimo = t; agora = t; fundo(t);
    for (const [n, [ini, fim, f]] of Object.entries(ATOS)) { const s = document.getElementById(n), vis = t >= ini && t < fim; s.hidden = !vis; if (vis) f(t - ini, dt); }
  };
  document.querySelectorAll('.ato').forEach(s => { s.hidden = true; });
})();
