// Cartões numerados: a interface do Kite em vetor (tools/cartoes.py), animada com a Motion como no app.
// Mola de 0,32 s com 0,2 de quique (VR.bounce), cor em 0,24 s (VR.color), resposta ao mouse em 0,16 s (VR.quick).
(() => {
  const M = window.Motion;
  const track = document.querySelector('.track');
  if (!M || !track) return;
  const RM = matchMedia('(prefers-reduced-motion: reduce)');
  const PT = document.documentElement.lang.startsWith('pt');
  const BOUNCE = { type: 'spring', duration: 0.32, bounce: 0.2 };
  const COLOR = { duration: 0.24, ease: 'easeInOut' };
  const QUICK = { duration: 0.16, ease: 'easeOut' };
  const SOFT = { duration: 0.6, ease: 'easeInOut' };
  const anim = (el, kf, o = BOUNCE) => M.animate(el, kf, RM.matches && (kf.x !== undefined || kf.y !== undefined || kf.scale !== undefined) ? { duration: 0 } : o).finished;
  const fade = (el, kf, o = BOUNCE) => M.animate(el, kf, o).finished;
  const set = (el, kf) => M.animate(el, kf, { duration: 0 });
  class Stop {}

  const cards = [...track.querySelectorAll('.card')];
  const fit = c => {
    const st = c.querySelector('.st');
    const sg = c.querySelector('.stage');
    st.style.setProperty('--s', Math.min(1, (sg.clientWidth - 32) / 408, (sg.clientHeight - 40) / 420));
  };
  const ro = new ResizeObserver(es => es.forEach(e => fit(e.target.closest('.card'))));
  cards.forEach(c => ro.observe(c.querySelector('.stage')));

  // Posição de um elemento dentro da janela, sem a escala do cartão.
  function at(win, el, fx = 0.5, fy = 0.5) {
    const k = win.getBoundingClientRect(), r = el.getBoundingClientRect(), s = k.width / win.offsetWidth || 1;
    return [(r.left + r.width * fx - k.left) / s, (r.top + r.height * fy - k.top) / s];
  }

  function kit(win, w) {
    const cur = win.querySelector('.cur'), tip = win.querySelector('.tip');
    let pos = [300, 340];
    const k = {
      $: s => win.querySelector(s),
      $$: s => [...win.querySelectorAll(s)],
      w,
      async show(x = 300, y = 340) { pos = [x, y]; set(cur, { x: x - 3, y: y - 2, opacity: 0 }); await fade(cur, { opacity: 1 }, COLOR); },
      hide: () => fade(cur, { opacity: 0 }, COLOR),
      async to(t, fx, fy, d = 0.7) {
        const [x, y] = Array.isArray(t) ? t : at(win, t, fx, fy);
        pos = [x, y];
        await M.animate(cur, { x: x - 3, y: y - 2 }, { duration: RM.matches ? 0.01 : d, ease: [0.45, 0, 0.2, 1] }).finished;
      },
      // Clique: afunda o cursor e marca o ponto com um anel na cor do perfil.
      async click(el) {
        el && el.classList.add('prs');
        const r = document.createElement('i');
        r.className = 'ring';
        r.style.left = pos[0] + 'px'; r.style.top = pos[1] + 'px';
        win.appendChild(r);
        fade(r, { scale: [0.4, 1.3], opacity: [0.9, 0] }, { duration: 0.45, ease: 'easeOut' }).then(() => r.remove());
        await M.animate(cur, { scale: [1, 0.86] }, QUICK).finished;
        await w(90);
        el && el.classList.remove('prs');
        await M.animate(cur, { scale: 1 }, BOUNCE).finished;
      },
      hover(el, on = true) { el && el.classList.toggle('hov', on); },
      // Dica com atraso de 0,4 s, embaixo do botão, como o .tooltip do Kite.
      async tip(el, text) {
        await w(400);
        tip.textContent = text;
        const [x, y] = at(win, el, 0.5, 1);
        const tw = tip.offsetWidth;
        set(tip, { x: Math.max(8, Math.min(408 - tw - 8, x - tw / 2)), y: y + 8 });
        await fade(tip, { opacity: [0, 1], scale: [0.96, 1] }, RM.matches ? COLOR : BOUNCE);
      },
      untip: () => fade(tip, { opacity: 0 }, QUICK),
      // Troca de símbolo (.contentTransition(.symbolEffect(.replace))): o de agora encolhe e o outro cresce.
      swap(box, to) {
        const now = box.querySelector('.sw.on'), next = to ? box.querySelector(to) : [...box.querySelectorAll('.sw')].find(s => s !== now);
        if (!now || !next || now === next) return;
        now.classList.remove('on'); next.classList.add('on');
        set(next, { opacity: 0 });
        fade(now, { opacity: 0, scale: 0.5, filter: 'blur(2px)' }, QUICK);
        return fade(next, { opacity: 1, scale: [0.5, 1], filter: ['blur(2px)', 'blur(0px)'] }, RM.matches ? COLOR : BOUNCE);
      },
      bounce: el => RM.matches ? Promise.resolve() : M.animate(el, { scale: [1, 0.92, 1.04, 1] }, { duration: 0.5, ease: 'easeInOut' }).finished,
      // Entrada .vrPop: escala 0,96 e 8 para baixo, com fade.
      pop: (el, on = true) => on
        ? Promise.all([fade(el, { opacity: 1 }, COLOR), anim(el, { scale: [0.96, 1], y: [8, 0] })])
        : Promise.all([fade(el, { opacity: 0 }, COLOR), anim(el, { scale: 0.96, y: 8 })]),
      count(el, a, b, fmt, d = 0.6) { return M.animate(a, b, { duration: RM.matches ? 0 : d, ease: [0.22, 1, 0.36, 1], onUpdate: v => { el.textContent = fmt(v); } }).finished; },
      async stream(words, gap = 45) { for (const x of words) { fade(x, { opacity: 1 }, QUICK); await w(gap); } },
    };
    return k;
  }

  const num = (v, d) => v.toFixed(d).replace('.', PT ? ',' : '.');

  // Palco de 408 x 420. A janela pequena (720 x 450) começa inteira, aproxima no elemento principal,
  // e some enquanto o elemento aparece grande no centro.
  const SW = 408, SH = 420;
  const S0 = (SW - 24) / 720;
  const ZOOM = { duration: 1.5, ease: [0.45, 0, 0.15, 1] };
  function miniReset(k) {
    const m = k.$('.mini'), f = k.$('.focus');
    set(m, { x: (SW - 720 * S0) / 2, y: (SH - 450 * S0) / 2, scale: S0, opacity: 1 });
    set(f, { opacity: 0 });
  }
  async function zoomTo(k, target, z) {
    const m = k.$('.mini'), mr = m.getBoundingClientRect(), r = target.getBoundingClientRect(), sc = mr.width / 720;
    const tx = (r.left + r.width / 2 - mr.left) / sc, ty = (r.top + r.height / 2 - mr.top) / sc;
    await M.animate(m, { x: SW / 2 - tx * z, y: SH / 2 - ty * z, scale: z }, RM.matches ? { duration: 0 } : ZOOM).finished;
    return { tx, ty, z };
  }
  async function toFocus(k, zz) {
    const m = k.$('.mini'), f = k.$('.focus'), el = f.firstElementChild;
    const fs = Math.min(1.15, (SW - 24) / el.offsetWidth, (SH - 16) / el.offsetHeight);
    set(f, { opacity: 0, scale: fs * 0.94 });
    const z2 = zz.z * 1.06;
    await Promise.all([
      fade(m, { opacity: 0 }, { duration: 0.7, ease: 'easeInOut' }),
      RM.matches ? null : M.animate(m, { x: SW / 2 - zz.tx * z2, y: SH / 2 - zz.ty * z2, scale: z2 }, { duration: 0.9, ease: [0.22, 1, 0.36, 1] }).finished,
      fade(f, { opacity: 1 }, { duration: 0.6, ease: 'easeInOut' }),
      anim(f, { scale: fs }, { type: 'spring', duration: 0.9, bounce: 0 }),
    ]);
    return fs;
  }
  async function back(k, fs) {
    const m = k.$('.mini'), f = k.$('.focus');
    await Promise.all([fade(f, { opacity: 0 }, SOFT), anim(f, { scale: fs * 0.96 }, SOFT)]);
    set(m, { x: (SW - 720 * S0) / 2, y: (SH - 450 * S0) / 2, scale: S0 * 0.96, opacity: 0 });
    await Promise.all([fade(m, { opacity: 1 }, SOFT), anim(m, { scale: S0 }, SOFT)]);
  }

  const SCENES = {
    async opcoes(k) {
      const lock = k.$('.mini .lock'), host = k.$('.mini .host'), zv = k.$('.zv'), plus = k.$('[data-z="+"]');
      const dark = k.$('[data-sw=dark]'), dri = k.$('[data-row=dark] .ri'), prot = k.$('[data-sw=prot]'), pri = k.$('[data-row=prot] .ri');
      zv.textContent = '100%'; zv.classList.remove('t');
      [dark, prot].forEach(x => x.classList.remove('on')); [dri, pri].forEach(x => x.classList.remove('f'));
      k.swap(lock, '.sw:not(.alt)'); k.hover(lock, false);
      miniReset(k);
      await k.w(900);
      const zz = await zoomTo(k, lock, 1);
      await k.show(300, 330);
      await k.to(host, 0.3, 0.5, 0.6);
      k.swap(lock, '.alt');
      await k.to(lock, 0.5, 0.5, 0.35);
      k.hover(lock);
      await k.tip(lock, PT ? 'Detalhes de apple.com' : 'Details of apple.com');
      await k.w(400);
      k.untip();
      await k.click(lock);
      const fs = await toFocus(k, zz);
      await k.w(400);
      for (const [el, ri] of [[dark, dri], [prot, pri]]) {
        await k.to(el, 0.5, 0.5, 0.6);
        await k.w(150);
        await k.click();
        el.classList.add('on'); ri.classList.add('f'); k.bounce(ri);
        await k.w(500);
      }
      await k.to(plus, 0.5, 0.5, 0.6);
      k.hover(plus);
      await k.w(150);
      await k.click(plus);
      k.bounce(plus.querySelector('svg'));
      await fade(zv, { y: [0, -10], opacity: [1, 0] }, QUICK);
      zv.textContent = '110%'; zv.classList.add('t');
      fade(zv, { y: [10, 0], opacity: [0, 1] }, BOUNCE);
      await k.w(1400);
      k.hover(plus, false);
      await k.hide();
      await back(k, fs);
      await k.w(300);
    },

    async player(k) {
      const st = k.$('.island').closest('.st'), pill = k.$('.mpill'), play = k.$('.play'), pip = k.$('[data-k=pip]');
      const bar = k.$('.pt i'), t0 = k.$('.t0'), t1 = k.$('.t1');
      const clock = s => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`;
      const dur = 763;
      let prog;
      st.classList.remove('paused'); k.swap(play, '.sw:first-child'); k.hover(pill, false);
      miniReset(k);
      try {
        await k.w(900);
        const zz = await zoomTo(k, pill, 1);
        await k.show(250, 330);
        await k.to(pill, 0.5, 0.6, 0.7);
        k.hover(pill);
        await k.w(250);
        await k.click(pill);
        prog = M.animate(252, dur, { duration: dur - 252, ease: 'linear', onUpdate: v => {
          bar.style.width = (v / dur * 100) + '%'; t0.textContent = clock(v); t1.textContent = '-' + clock(dur - v);
        } });
        const fs = await toFocus(k, zz);
        await k.w(500);
        await k.to(play, 0.55, 0.6, 0.6);
        k.hover(play);
        await k.w(200);
        await k.click(play);
        k.swap(play); st.classList.add('paused'); prog.pause();
        await k.w(1200);
        await k.click(play);
        k.swap(play); st.classList.remove('paused'); prog.play();
        await k.w(500);
        k.hover(play, false);
        await k.to(pip, 0.5, 0.5, 0.5);
        k.hover(pip);
        await k.tip(pip, PT ? 'Imagem Sobre Imagem' : 'Picture in Picture');
        await k.w(1200);
        k.untip(); k.hover(pip, false);
        await k.hide();
        await back(k, fs);
        await k.w(300);
      } finally { prog && prog.stop(); }
    },

    async ia(k) {
      const btn = k.$('[data-ai]'), quick = k.$('.quick'), qa = k.$('[data-qa="0"]'), bubble = k.$('.bubble'), who = k.$('.who'), think = k.$('.think');
      const ws = k.$$('.ans .w'), acts = k.$('.acts'), copy = k.$('.copy'), msgs = k.$('.msgs'), body = k.$('.fpanel .body');
      set(quick, { opacity: 1, scale: 1, y: 0 }); set(msgs, { y: 0, opacity: 1 }); set(bubble, { opacity: 0 }); set(who, { opacity: 0 });
      set(think, { opacity: 0, height: 0 }); ws.forEach(x => set(x, { opacity: 0 })); set(acts, { opacity: 0 });
      k.hover(btn, false);
      miniReset(k);
      await k.w(900);
      const zz = await zoomTo(k, btn, 1);
      await k.show(240, 330);
      await k.to(btn, 0.5, 0.5, 0.7);
      k.hover(btn);
      await k.tip(btn, PT ? 'Painel da IA (⇧⌘E)' : 'AI Panel (⇧⌘E)');
      await k.w(300);
      k.untip();
      await k.click(btn);
      const fs = await toFocus(k, zz);
      await k.w(300);
      await k.to(qa, 0.3, 0.5, 0.6);
      k.hover(qa);
      await k.w(200);
      await k.click(qa);
      k.hover(qa, false);
      await k.pop(quick, false);
      await k.pop(bubble);
      fade(who, { opacity: 1 }, COLOR);
      await Promise.all([fade(think, { opacity: 1 }, COLOR), anim(think, { height: 32 })]);
      await k.w(1100);
      await Promise.all([fade(think, { opacity: 0 }, QUICK), anim(think, { height: 0 })]);
      for (const x of ws) {
        fade(x, { opacity: 1 }, QUICK);
        const over = msgs.offsetHeight - body.clientHeight;
        if (over > 0) anim(msgs, { y: -over });
        await k.w(40);
      }
      await fade(acts, { opacity: 1 }, COLOR);
      await k.to(copy, 0.5, 0.5, 0.6);
      k.hover(copy);
      await k.tip(copy, PT ? 'Responder' : 'Reply');
      await k.w(1300);
      k.untip(); k.hover(copy, false);
      await k.hide();
      await back(k, fs);
      await k.w(300);
    },

    async meet(k) {
      const btn = k.$('[data-notes]'), rows = k.$$('.mrow'), feed = k.$('.feed'), notes = k.$('.notes'), body = k.$('.mbody'), knob = k.$('.knob');
      const [s0, s1] = k.$$('[data-seg]');
      rows.forEach(r => { set(r, { opacity: 0, scale: 0.96, y: 8 }); r.classList.remove('on'); r.querySelectorAll('.w').forEach(x => set(x, { opacity: 0 })); });
      set(feed, { y: 0, x: 0, opacity: 1 }); set(notes, { opacity: 0, x: 16 });
      s0.classList.add('on'); s1.classList.remove('on'); k.hover(btn, false);
      miniReset(k);
      set(knob, { x: 0, width: s0.offsetWidth });
      // Na reunião: quem fala ganha a borda, e a legenda troca junto.
      const tiles = k.$$('.tile'), cap = k.$('.mcap'), ca = cap.querySelector('.ca'), ct = cap.querySelector('.ct');
      const say = async (n, who, text) => {
        tiles.forEach((t, j) => t.classList.toggle('talk', j === n));
        await fade(cap, { opacity: 0 }, QUICK);
        ca.textContent = who; ca.style.background = getComputedStyle(tiles[n].querySelector('.ta')).backgroundColor; ct.textContent = text;
        await fade(cap, { opacity: 1 }, COLOR);
      };
      tiles.forEach(t => t.classList.remove('talk')); set(cap, { opacity: 0 });
      await k.w(500);
      await say(0, 'AS', rows[0].querySelector('p').textContent.trim());
      await k.w(1400);
      await say(1, 'BB', rows[1].querySelector('p').textContent.trim());
      await k.w(1000);
      const zz = await zoomTo(k, btn, 1);
      await k.show(240, 330);
      await k.to(btn, 0.5, 0.5, 0.7);
      k.hover(btn);
      await k.tip(btn, PT ? 'Notas da Reunião' : 'Meeting Notes');
      await k.w(300);
      k.untip();
      await k.click(btn);
      const fs = await toFocus(k, zz);
      k.hide();
      for (const r of rows) {
        r.classList.add('on');
        k.pop(r);
        await k.w(80);
        const over = feed.offsetHeight - body.clientHeight;
        if (over > 0) anim(feed, { y: -over });
        await k.stream(r.querySelectorAll('.w'), 80);
        await k.w(200);
        r.classList.remove('on');
        await k.w(250);
      }
      await k.show(300, 360);
      await k.to(s1, 0.5, 0.5, 0.6);
      await k.w(150);
      await k.click();
      s0.classList.remove('on'); s1.classList.add('on');
      anim(knob, { x: s1.offsetLeft - 2, width: s1.offsetWidth });
      await Promise.all([fade(feed, { opacity: 0 }, COLOR), anim(feed, { x: -16 }), fade(notes, { opacity: 1 }, COLOR), anim(notes, { x: [16, 0] })]);
      await k.w(2000);
      await k.hide();
      await back(k, fs);
      await k.w(300);
    },

    async privada(k) {
      const lockb = k.$('.lockb'), lk = k.$('.lk'), ub = k.$('.ubtn');
      k.swap(lk, '.sw:first-child'); k.hover(lockb, false);
      miniReset(k);
      await k.w(900);
      const zz = await zoomTo(k, lockb, 1);
      await k.show(240, 330);
      await k.to(lockb, 0.5, 0.5, 0.7);
      k.hover(lockb);
      await k.tip(lockb, lockb.dataset.tip);
      await k.w(400);
      k.untip();
      await k.click(lockb);
      const fs = await toFocus(k, zz);
      k.bounce(lk);
      await k.w(800);
      await k.to(ub, 0.5, 0.55, 0.7);
      k.hover(ub);
      await k.w(300);
      anim(ub, { scale: 1 - Math.min(0.04, 8 / ub.offsetWidth) }, QUICK);
      await k.click(ub);
      anim(ub, { scale: 1 });
      k.hover(ub, false);
      await k.swap(lk);
      await k.w(900);
      await k.hide();
      await back(k, fs);
      await k.w(300);
    },

    async memoria(k) {
      const box = k.$('.inmini .box'), grp = k.$('.sg.on');
      const n = s => k.$(`.fset [data-n=${s}]`), bar = k.$('.fset .mbarw i'), btn = k.$('.fset .mbtn');
      const gb = v => v >= 1 ? `${num(v, 2)} GB` : `${Math.round(v * 1000)} MB`;
      n('mem').textContent = gb(1.42); n('web').textContent = '980 MB'; n('tabs').textContent = '8'; n('hib').textContent = '2';
      set(bar, { width: '23.7%' });
      miniReset(k);
      await k.w(700);
      await k.show(260, 360);
      await k.to(grp, 0.4, 0.5, 0.8);
      await k.click(grp);
      await k.hide();
      const zz = await zoomTo(k, box, 0.82);
      await k.w(300);
      const fs = await toFocus(k, zz);
      await k.w(400);
      k.count(n('mem'), 1.42, 1.47, gb); anim(bar, { width: '24.5%' });
      await k.show(260, 380);
      await k.to(btn, 0.5, 0.6, 0.8);
      await k.w(200);
      await k.click(btn);
      await k.w(150);
      await Promise.all([
        k.count(n('mem'), 1.47, 0.61, gb, 1.1),
        k.count(n('web'), 980, 310, v => `${Math.round(v)} MB`, 1.1),
        k.count(n('tabs'), 8, 1, v => `${Math.round(v)}`, 1.1),
        k.count(n('hib'), 2, 9, v => `${Math.round(v)}`, 1.1),
        anim(bar, { width: '10.2%' }, { type: 'spring', duration: 0.8, bounce: 0.2 }),
      ]);
      await k.w(1500);
      await k.hide();
      await back(k, fs);
      await k.w(300);
    },
  };

  // Só anima o cartão que está inteiro na tela, e no máximo dois por vez (os primeiros da esquerda), em cascata.
  const MAX = 2;
  const gen = new Map(), seen = new Set();
  const start = (c, delay = 0) => {
    const play = SCENES[c.dataset.kind], win = c.querySelector('.st');
    if (!play || !win) return;
    const me = (gen.get(c) || 0) + 1;
    gen.set(c, me);
    const w = ms => new Promise((ok, no) => setTimeout(() => (gen.get(c) === me ? ok() : no(new Stop())), ms));
    fit(c);
    (async () => { try { await w(delay); for (;;) await play(kit(win, w)); } catch (e) { if (!(e instanceof Stop)) throw e; } })();
  };
  const stop = c => gen.set(c, (gen.get(c) || 0) + 1);
  const running = new Set();
  const sync = () => {
    const want = cards.filter(c => seen.has(c)).slice(0, MAX);
    running.forEach(c => { if (!want.includes(c)) { stop(c); running.delete(c); } });
    // Em cascata: cada cartão que entra começa 0,9 s depois do anterior.
    let i = 0;
    want.forEach(c => { if (!running.has(c)) { running.add(c); start(c, RM.matches ? 0 : 200 + 900 * i++); } });
  };
  const io = new IntersectionObserver(es => {
    es.forEach(e => e.intersectionRatio >= 0.9 ? seen.add(e.target) : seen.delete(e.target));
    sync();
  }, { threshold: [0, 0.9, 1] });
  cards.forEach(c => io.observe(c));
})();
