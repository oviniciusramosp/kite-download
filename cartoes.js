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
  const anim = (el, kf, o = BOUNCE) => M.animate(el, kf, RM.matches && (kf.x !== undefined || kf.y !== undefined || kf.scale !== undefined) ? { duration: 0 } : o).finished;
  const fade = (el, kf, o = BOUNCE) => M.animate(el, kf, o).finished;
  const set = (el, kf) => M.animate(el, kf, { duration: 0 });
  class Stop {}

  const cards = [...track.querySelectorAll('.card')];
  const fit = c => {
    const st = c.querySelector('.st');
    st.style.setProperty('--s', Math.min(1, (c.querySelector('.stage').clientWidth - 32) / 408));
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
      bounce: el => RM.matches ? Promise.resolve() : M.animate(el, { scale: [1, 0.82, 1.1, 1] }, { duration: 0.45, ease: 'easeOut' }).finished,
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

  const SCENES = {
    async opcoes(k) {
      const menu = k.$('.kmenu'), lock = k.$('.lock'), page = k.$('.kpage'), pz = k.$('.pz'), zv = k.$('.zv');
      const plus = k.$('[data-z="+"]'), dark = k.$('[data-sw=dark]'), ri = k.$('[data-row=dark] .ri'), moon = k.$('.addr .moon');
      set(menu, { opacity: 0, scale: 0.96, y: 8 }); set(pz, { scale: 1 }); zv.textContent = '100%'; zv.classList.remove('t');
      dark.classList.remove('on'); ri.classList.remove('f'); page.classList.remove('dark'); moon.classList.remove('act');
      k.swap(lock, '.sw:not(.alt)');
      await k.show(330, 330);
      await k.w(300);
      await k.to(k.$('.addr .host'), 0.4);
      k.swap(lock, '.alt');
      await k.to(lock, 0.5, 0.5, 0.4);
      k.hover(lock);
      await k.tip(lock, PT ? 'Detalhes de apple.com' : 'Details of apple.com');
      await k.w(500);
      k.untip();
      await k.click(lock);
      lock.classList.add('act'); lock.style.background = 'var(--kh)';
      await k.pop(menu);
      await k.w(300);
      await k.to(plus, 0.5, 0.5, 0.6);
      k.hover(plus);
      await k.w(200);
      await k.click(plus);
      k.bounce(plus.querySelector('svg'));
      await Promise.all([fade(zv, { y: [0, -10], opacity: [1, 0] }, QUICK)]);
      zv.textContent = '110%'; zv.classList.add('t');
      fade(zv, { y: [10, 0], opacity: [0, 1] }, BOUNCE);
      anim(pz, { scale: 1.1 });
      await k.w(500);
      k.hover(plus, false);
      await k.to(dark, 0.5, 0.5, 0.6);
      await k.w(150);
      await k.click(dark);
      dark.classList.add('on'); ri.classList.add('f'); k.bounce(ri);
      page.classList.add('dark'); moon.classList.add('act');
      await k.w(1500);
      await k.to([200, 330], 0, 0, 0.6);
      await k.click();
      lock.style.background = ''; k.hover(lock, false);
      await Promise.all([fade(menu, { opacity: 0 }, COLOR), anim(menu, { scale: 0.96 })]);
      await k.w(1400);
      await k.hide();
      page.classList.remove('dark'); moon.classList.remove('act');
      anim(pz, { scale: 1 });
      await k.w(500);
    },

    async player(k) {
      const win = k.$('.mpill').closest('.kwin'), pill = k.$('.mpill'), isl = k.$('.island'), play = k.$('.play');
      const next = k.$('[data-k=next]'), bar = k.$('.pt i'), t0 = k.$('.t0'), t1 = k.$('.t1'), meta = k.$('.meta');
      const clock = s => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`;
      let dur = 213, prog;
      const run = from => {
        prog && prog.stop();
        prog = M.animate(from, dur, { duration: dur - from, ease: 'linear', onUpdate: v => {
          bar.style.width = (v / dur * 100) + '%'; t0.textContent = clock(v); t1.textContent = '-' + clock(dur - v);
        } });
      };
      win.classList.remove('paused'); k.swap(play, '.sw:first-child');
      k.$$('.cover').forEach(c => c.classList.replace('c2', 'c1'));
      meta.querySelector('.tt').textContent = 'Golden Hour'; meta.querySelector('.ar').textContent = 'Lumen Drive · Night Roads';
      set(isl, { opacity: 0, scale: 0.12 }); set(pill, { opacity: 1 });
      run(74);
      try {
        await k.show(200, 320);
        await k.w(400);
        await k.to(pill, 0.5, 0.6);
        k.hover(pill);
        await k.w(350);
        // O player sai da pílula: cresce em volta do centro dela.
        const [px, py] = at(win, pill);
        isl.style.transformOrigin = `${px - 32}px ${py - 8}px`;
        fade(pill, { opacity: 0 }, QUICK);
        await Promise.all([fade(isl, { opacity: 1 }, COLOR), anim(isl, { scale: [0.12, 1] })]);
        k.hover(pill, false);
        await k.w(500);
        await k.to(play, 0.55, 0.6, 0.6);
        k.hover(play);
        await k.w(250);
        await k.click(play);
        k.swap(play); win.classList.add('paused'); prog.pause();
        await k.w(1300);
        await k.click(play);
        k.swap(play); win.classList.remove('paused'); prog.play();
        await k.w(900);
        k.hover(play, false);
        await k.to(next, 0.5, 0.5, 0.4);
        k.hover(next);
        await k.w(150);
        await k.click(next);
        k.bounce(next.querySelector('svg'));
        await fade(meta, { opacity: 0 }, QUICK);
        meta.querySelector('.tt').textContent = 'Night Swim'; meta.querySelector('.ar').textContent = 'Paper Tides · Coastline';
        k.$$('.cover').forEach(c => c.classList.replace('c1', 'c2'));
        dur = 187; run(0);
        await fade(meta, { opacity: 1 }, COLOR);
        await k.w(1200);
        k.hover(next, false);
        await k.to([220, 340], 0, 0, 0.7);
        await k.w(500);
        fade(isl, { opacity: 0 }, COLOR);
        await anim(isl, { scale: 0.12 });
        await fade(pill, { opacity: 1 }, QUICK);
        await k.hide();
        await k.w(900);
      } finally { prog && prog.stop(); }
    },

    async ia(k) {
      const quick = k.$('.quick'), qa = k.$('[data-qa="0"]'), bubble = k.$('.bubble'), who = k.$('.who'), think = k.$('.think');
      const ws = k.$$('.ans .w'), acts = k.$('.acts'), copy = k.$('.copy'), msgs = k.$('.msgs'), comp = k.$('.comp'), send = k.$('.send');
      set(quick, { opacity: 1, scale: 1, y: 0 }); set(msgs, { y: 0 }); set(bubble, { opacity: 0 }); set(who, { opacity: 0 });
      set(think, { opacity: 0, height: 0 }); ws.forEach(x => set(x, { opacity: 0 })); set(acts, { opacity: 0 }); k.swap(copy, '.sw:first-child');
      await k.show(300, 330);
      await k.w(300);
      await k.to(qa, 0.3, 0.5);
      k.hover(qa);
      await k.w(250);
      await k.click(qa);
      comp.classList.add('focus'); send.style.opacity = 1;
      await k.w(120);
      comp.classList.remove('focus'); send.style.opacity = '';
      k.hover(qa, false);
      await k.pop(quick, false);
      await k.pop(bubble);
      fade(who, { opacity: 1 }, COLOR);
      await Promise.all([fade(think, { opacity: 1 }, COLOR), anim(think, { height: 32 })]);
      k.to([360, 330], 0, 0, 0.8);
      await k.w(1300);
      await Promise.all([fade(think, { opacity: 0 }, QUICK), anim(think, { height: 0 })]);
      const body = k.$('.body');
      for (const x of ws) {
        fade(x, { opacity: 1 }, QUICK);
        const over = msgs.offsetHeight - body.clientHeight;
        if (over > 0) anim(msgs, { y: -over });
        await k.w(40);
      }
      await fade(acts, { opacity: 1 }, COLOR);
      await k.to(copy, 0.5, 0.5, 0.6);
      k.hover(copy);
      await k.w(200);
      await k.click(copy);
      k.swap(copy);
      await k.w(1500);
      k.swap(copy); k.hover(copy, false);
      await k.hide();
      await fade(msgs, { opacity: 0 }, COLOR);
      set(msgs, { opacity: 1, y: 0 }); set(bubble, { opacity: 0 }); set(who, { opacity: 0 }); ws.forEach(x => set(x, { opacity: 0 })); set(acts, { opacity: 0 });
      await k.pop(quick);
      await k.w(400);
    },

    async meet(k) {
      const rows = k.$$('.mrow'), feed = k.$('.feed'), notes = k.$('.notes'), body = k.$('.mbody'), knob = k.$('.knob');
      const [s0, s1] = k.$$('[data-seg]');
      const seg = async (to, from) => {
        await k.to(to, 0.5, 0.5, 0.6);
        k.hover(to);
        await k.w(150);
        await k.click();
        from.classList.remove('on'); to.classList.add('on');
        anim(knob, { x: to.offsetLeft - 2, width: to.offsetWidth });
      };
      rows.forEach(r => { set(r, { opacity: 0, scale: 0.96, y: 8 }); r.classList.remove('on'); r.querySelectorAll('.w').forEach(x => set(x, { opacity: 0 })); });
      set(feed, { y: 0, x: 0, opacity: 1 }); set(notes, { opacity: 0, x: 16 });
      s0.classList.add('on'); s1.classList.remove('on');
      set(knob, { x: 0, width: s0.offsetWidth });
      await k.w(500);
      for (const r of rows) {
        r.classList.add('on');
        k.pop(r);
        await k.w(80);
        const over = feed.offsetHeight - body.clientHeight;
        if (over > 0) anim(feed, { y: -over });
        await k.stream(r.querySelectorAll('.w'), 90);
        await k.w(250);
        r.classList.remove('on');
        await k.w(350);
      }
      await k.show(300, 340);
      await seg(s1, s0);
      await Promise.all([fade(feed, { opacity: 0 }, COLOR), anim(feed, { x: -16 }), fade(notes, { opacity: 1 }, COLOR), anim(notes, { x: [16, 0] })]);
      await k.w(2200);
      await seg(s0, s1);
      await Promise.all([fade(notes, { opacity: 0 }, COLOR), anim(notes, { x: 16 }), fade(feed, { opacity: 1 }, COLOR), anim(feed, { x: 0 })]);
      await k.w(900);
      await k.hide();
      await fade(rows, { opacity: 0 }, COLOR);
      await k.w(300);
    },

    async privada(k) {
      const ls = k.$('.lockscreen'), lk = k.$('.lk'), lockb = k.$('.lockb'), ub = k.$('.ubtn');
      set(ls, { opacity: 0 }); ls.style.pointerEvents = 'none'; k.swap(lk, '.sw:first-child');
      await k.show(300, 330);
      await k.w(300);
      await k.to(lockb, 0.5, 0.5, 0.7);
      k.hover(lockb);
      await k.tip(lockb, lockb.dataset.tip);
      await k.w(500);
      k.untip();
      await k.click(lockb);
      k.hover(lockb, false);
      await fade(ls, { opacity: 1 }, COLOR);
      await k.bounce(lk);
      await k.w(700);
      await k.to(ub, 0.5, 0.55, 0.7);
      k.hover(ub);
      await k.w(300);
      const s = 1 - Math.min(0.04, 8 / ub.offsetWidth);
      anim(ub, { scale: s }, QUICK);
      await k.click(ub);
      anim(ub, { scale: 1 });
      k.hover(ub, false);
      await k.swap(lk);
      await k.w(600);
      await fade(ls, { opacity: 0 }, COLOR);
      await k.w(900);
      await k.hide();
      await k.w(300);
    },

    async memoria(k) {
      const n = s => k.$(`[data-n=${s}]`), bar = k.$('.mbarw i'), btn = k.$('.mbtn');
      const gb = v => v >= 1 ? `${num(v, 2)} GB` : `${Math.round(v * 1000)} MB`;
      n('mem').textContent = gb(1.42); n('web').textContent = '980 MB'; n('tabs').textContent = '8'; n('hib').textContent = '2';
      set(bar, { width: '23.7%' });
      await k.show(260, 340);
      await k.w(700);
      // Mede de 2 em 2 segundos, como a seção de Ajustes.
      k.count(n('mem'), 1.42, 1.47, gb); anim(bar, { width: '24.5%' });
      await k.w(600);
      await k.to(btn, 0.5, 0.6, 0.8);
      await k.w(250);
      await k.click(btn);
      await k.w(200);
      await Promise.all([
        k.count(n('mem'), 1.47, 0.61, gb, 1.1),
        k.count(n('web'), 980, 310, v => `${Math.round(v)} MB`, 1.1),
        k.count(n('tabs'), 8, 1, v => `${Math.round(v)}`, 1.1),
        k.count(n('hib'), 2, 9, v => `${Math.round(v)}`, 1.1),
        anim(bar, { width: '10.2%' }, { type: 'spring', duration: 0.8, bounce: 0.2 }),
      ]);
      await k.w(500);
      await k.to([250, 345], 0, 0, 0.7);
      await k.w(1400);
      await k.hide();
      await Promise.all([k.count(n('mem'), 0.61, 1.42, gb, 1), k.count(n('web'), 310, 980, v => `${Math.round(v)} MB`, 1),
        k.count(n('tabs'), 1, 8, v => `${Math.round(v)}`, 1), k.count(n('hib'), 9, 2, v => `${Math.round(v)}`, 1), anim(bar, { width: '23.7%' }, COLOR)]);
      await k.w(500);
    },
  };

  // Só anima o cartão que está inteiro na tela, e no máximo dois por vez (os primeiros da esquerda).
  const MAX = 2;
  const gen = new Map(), seen = new Set();
  const start = c => {
    const play = SCENES[c.dataset.kind], win = c.querySelector('.kwin');
    if (!play || !win) return;
    const me = (gen.get(c) || 0) + 1;
    gen.set(c, me);
    const w = ms => new Promise((ok, no) => setTimeout(() => (gen.get(c) === me ? ok() : no(new Stop())), ms));
    fit(c);
    (async () => { try { for (;;) await play(kit(win, w)); } catch (e) { if (!(e instanceof Stop)) throw e; } })();
  };
  const stop = c => gen.set(c, (gen.get(c) || 0) + 1);
  const running = new Set();
  const sync = () => {
    const want = cards.filter(c => seen.has(c)).slice(0, MAX);
    running.forEach(c => { if (!want.includes(c)) { stop(c); running.delete(c); } });
    want.forEach(c => { if (!running.has(c)) { running.add(c); start(c); } });
  };
  const io = new IntersectionObserver(es => {
    es.forEach(e => e.intersectionRatio >= 0.9 ? seen.add(e.target) : seen.delete(e.target));
    sync();
  }, { threshold: [0, 0.9, 1] });
  cards.forEach(c => io.observe(c));
})();
