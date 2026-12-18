// O tour do site: prints reais do Kite dentro do MacBook (telas/*.webp). Cada cena troca os prints
// e aproxima a câmera do recurso. Só roda com o MacBook à vista e a aba do navegador aberta.
(() => {
  const D = JSON.parse(document.getElementById('kite-demo').textContent);
  const tour = document.querySelector('.tour');
  const mac = tour.querySelector('.mac');
  const win = mac.querySelector('.win');
  const cursor = mac.querySelector('.cursor');
  const imgs = new Map([...win.querySelectorAll('.shot')].map(i => [(i.getAttribute('src') || i.dataset.src).split('/').pop().replace('.webp', ''), i]));
  const chips = [...tour.querySelectorAll('.chip')];
  const caps = [...tour.querySelectorAll('.cap')];
  const playBtn = tour.querySelector('.playpause');
  const RM = matchMedia('(prefers-reduced-motion: reduce)');
  const N = D.scenes.length;
  const STEP = 2600;
  const dur = sc => 400 + STEP * sc.steps.length + 400;

  class Stop {}
  let gen = 0, cur = 0, playing = true, shown = false;
  const timer = g => ms => new Promise((ok, no) => setTimeout(() => (g === gen ? ok() : no(new Stop())), ms));

  const load = name => { const i = imgs.get(name); if (i && !i.src) i.src = i.dataset.src; return i; };
  const ready = i => (i.complete && i.naturalWidth ? Promise.resolve() : new Promise(r => { i.addEventListener('load', r, { once: true }); i.addEventListener('error', r, { once: true }); }));
  const show = name => { const i = load(name); imgs.forEach(x => x.classList.toggle('on', x === i)); };

  // O cursor anda em % da mesa. Um ponto da janela (0 a 1) vira % da mesa pela posição da janela.
  let cx = 70, cy = 80;
  const W = () => ({ l: win.offsetLeft / mac.clientWidth * 100, t: win.offsetTop / mac.clientHeight * 100, w: win.offsetWidth / mac.clientWidth * 100, h: win.offsetHeight / mac.clientHeight * 100 });
  async function moveTo(w, x, y) {
    const ms = RM.matches ? 0 : Math.round(Math.min(1000, Math.max(450, Math.hypot(x - cx, y - cy) * 22)));
    cursor.style.transition = `left ${ms}ms cubic-bezier(.45,0,.25,1), top ${ms}ms cubic-bezier(.45,0,.25,1), opacity 300ms`;
    cursor.style.left = x + '%'; cursor.style.top = y + '%';
    cx = x; cy = y;
    await w(ms + 60);
  }
  async function click(w) {
    if (!RM.matches) {
      const h = document.createElement('i');
      h.className = 'halo'; h.style.left = cx + '%'; h.style.top = cy + '%';
      mac.appendChild(h);
      h.animate([{ transform: 'scale(.2)', opacity: 1 }, { transform: 'scale(1.3)', opacity: 0 }], { duration: 500, easing: 'ease-out' }).onfinish = () => h.remove();
      cursor.animate([{ scale: 1 }, { scale: .82 }, { scale: 1 }], { duration: 260 });
    }
    await w(280);
  }

  function select(i) {
    chips.forEach((c, n) => c.setAttribute('aria-selected', n === i));
    const c = chips[i];
    c.style.setProperty('--dur', dur(D.scenes[i]) + 'ms');
    const bar = c.querySelector('.bar');
    bar.style.animation = 'none'; void bar.offsetWidth; bar.style.animation = '';
    caps.forEach((p, n) => (p.hidden = n !== i));
    const row = c.parentElement;
    row.scrollTo({ left: c.offsetLeft - (row.clientWidth - c.offsetWidth) / 2, behavior: RM.matches ? 'auto' : 'smooth' });
  }

  async function run(i) {
    const g = ++gen, w = timer(g), sc = D.scenes[i];
    cur = i;
    select(i);
    try {
      sc.steps.forEach(([name]) => load(name));
      await ready(imgs.get(sc.steps[0][0]));
      if (g !== gen) return;
      show(sc.steps[0][0]);
      cursor.style.opacity = 1;
      await w(400);
      for (const [n, [name, at]] of sc.steps.entries()) {
        if (n) {
          if (at) {
            const r = W();
            await moveTo(w, r.l + r.w * at[0], r.t + r.h * at[1]);
            await click(w);
          }
          await ready(imgs.get(name));
          show(name);
          if (at) await moveTo(w, cx + 3, cy + 5);
        } else {
          const r = W();
          await moveTo(w, r.l + r.w * 0.62, r.t + r.h * 0.6);
        }
        await w(STEP - 700);
      }
      await w(400);
      D.scenes[(i + 1) % N].steps.forEach(([name]) => load(name));
      if (playing) run((i + 1) % N);
    } catch (e) {
      if (!(e instanceof Stop)) throw e;
    }
  }
  const stop = () => { gen++; };

  chips.forEach((c, i) => c.addEventListener('click', () => run(i)));
  tour.querySelector('.chiprow').addEventListener('keydown', e => {
    const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
    if (!d) return;
    const i = (cur + d + N) % N;
    chips[i].focus();
    run(i);
  });
  playBtn.addEventListener('click', () => {
    playing = !playing;
    tour.classList.toggle('paused', !playing);
    playBtn.setAttribute('aria-label', playing ? D.pause : D.play);
    if (playing) run(cur); else stop();
  });
  const sync = () => {
    const should = shown && !document.hidden;
    if (should && !tour.classList.contains('live')) { tour.classList.add('live'); run(cur); }
    else if (!should && tour.classList.contains('live')) { tour.classList.remove('live'); stop(); }
  };
  new IntersectionObserver(([e]) => { shown = e.isIntersecting; sync(); }, { threshold: 0.35 }).observe(mac);
  document.addEventListener('visibilitychange', sync);

  // ---------- Cartões numerados ----------
  // Cada cartão repete uma cena curta com as peças reais do Kite, animadas pela Motion, só enquanto aparece.
  const track = document.querySelector('.track');
  const arrows = [...document.querySelectorAll('.arrow')];
  const ends = () => {
    arrows[0].disabled = track.scrollLeft < 8;
    arrows[1].disabled = track.scrollLeft > track.scrollWidth - track.clientWidth - 8;
  };
  arrows.forEach(a => a.addEventListener('click', () => {
    const card = track.querySelector('.card').getBoundingClientRect().width + 20;
    track.scrollBy({ left: card * +a.dataset.dir, behavior: RM.matches ? 'auto' : 'smooth' });
  }));
  track.addEventListener('scroll', ends, { passive: true });
  ends();

  const cards = [...track.querySelectorAll('.card')];
  const fitStage = c => {
    const st = c.querySelector('.st');
    st.style.setProperty('--s', Math.min(1, (c.querySelector('.stage').clientWidth - 32) / st.offsetWidth));
  };
  const ro = new ResizeObserver(es => es.forEach(e => fitStage(e.target.closest('.card'))));
  cards.forEach(c => ro.observe(c.querySelector('.stage')));

  const M = window.Motion;
  const SPRING = { type: 'spring', bounce: 0.28, duration: 0.6 };
  const EASE = { duration: 0.45, ease: [0.22, 1, 0.36, 1] };
  const anim = (el, kf, o = EASE) => (RM.matches ? M.animate(el, kf, { duration: 0 }) : M.animate(el, kf, o)).finished;
  const set = (el, kf) => M.animate(el, kf, { duration: 0 });

  // Cursor do Mac: vai até o ponto e clica, com um halo azul.
  async function cursorTo(c, w, x, y) {
    const cur = c.querySelector('.cur');
    await anim(cur, { opacity: 1, x, y }, { duration: RM.matches ? 0 : 0.7, ease: [0.45, 0, 0.25, 1] });
  }
  async function press(c, w) {
    const cur = c.querySelector('.cur');
    const st = c.querySelector('.st');
    const { x, y } = { x: +cur.dataset.x || 0, y: +cur.dataset.y || 0 };
    const h = document.createElement('i');
    h.className = 'halo';
    const m = new DOMMatrixReadOnly(getComputedStyle(cur).transform);
    h.style.left = m.m41 + 'px'; h.style.top = m.m42 + 'px';
    st.appendChild(h);
    anim(h, { scale: [0.2, 1.4], opacity: [1, 0] }, { duration: 0.5 }).then(() => h.remove());
    await anim(cur, { scale: [1, 0.82, 1] }, { duration: 0.25 });
  }
  const hideCursor = c => anim(c.querySelector('.cur'), { opacity: 0 }, { duration: 0.3 });

  const SCENES = {
    async opcoes(c, w) {
      const pop = c.querySelector('.pop'), on = c.querySelector('.chave');
      set(pop, { opacity: 0, scale: 0.92, y: -6 }); set(on, { opacity: 0 });
      set(c.querySelector('.cur'), { x: 300, y: 330, opacity: 0 });
      await w(500);
      await cursorTo(c, w, 42, 26); await press(c, w);
      await anim(pop, { opacity: 1, scale: 1, y: 0 }, SPRING);
      await w(400);
      await cursorTo(c, w, 306, 192); await press(c, w);
      await anim(on, { opacity: 1 }, { duration: 0.25 });
      await w(1400);
      hideCursor(c);
      await anim(pop, { opacity: 0, scale: 0.96 }, { duration: 0.25 });
      await w(700);
    },
    async player(c, w) {
      const pop = c.querySelector('.pop');
      set(pop, { opacity: 0, scale: 0.3 });
      set(c.querySelector('.cur'), { x: 140, y: 300, opacity: 0 });
      await w(500);
      await cursorTo(c, w, 262, 26); await press(c, w);
      await anim(pop, { opacity: 1, scale: 1 }, { type: 'spring', bounce: 0.3, duration: 0.7 });
      await cursorTo(c, w, 262, 160);
      await w(1800);
      hideCursor(c);
      await anim(pop, { opacity: 0, scale: 0.3 }, { duration: 0.35, ease: [0.4, 0, 0.2, 1] });
      await w(800);
    },
    async ia(c, w) {
      const scroll = c.querySelector('.scroll'), ask = c.querySelector('.ask'), dots = c.querySelector('.dots');
      const lines = [...c.querySelectorAll('.ln')];
      set(scroll, { y: 0 }); set(ask, { opacity: 0, x: 30 }); lines.forEach(l => set(l, { opacity: 0, y: 8 }));
      await w(400);
      await anim(ask, { opacity: 1, x: 0 }, SPRING);
      set(dots, { opacity: 1 });
      await w(1100);
      set(dots, { opacity: 0 });
      for (const l of lines) {
        anim(l, { opacity: 1, y: 0 }, { duration: 0.35 });
        const bottom = l.offsetTop + l.offsetHeight + 60;
        if (bottom > 400) anim(scroll, { y: 400 - bottom - 12 }, { duration: 0.4 });
        await w(170);
      }
      await w(1600);
      await anim(lines.concat(ask), { opacity: 0 }, { duration: 0.3 });
      set(scroll, { y: 0 });
      await w(300);
    },
    async meet(c, w) {
      const lines = [...c.querySelectorAll('.ln')];
      lines.forEach(l => set(l, { opacity: 0, y: 24, scale: 0.98 }));
      await w(500);
      for (const l of lines) { anim(l, { opacity: 1, y: 0, scale: 1 }, SPRING); await w(900); }
      await w(1600);
      await anim(lines, { opacity: 0 }, { duration: 0.3 });
      await w(300);
    },
    async privada(c, w) {
      const lk = c.querySelector('.lk'), ln = [...c.querySelectorAll('.ln')], btn = c.querySelector('.btn');
      set(lk, { opacity: 0, scale: 0.5 }); ln.forEach(l => set(l, { opacity: 0, y: 8 })); set(btn, { opacity: 0, scale: 0.8 });
      set(c.querySelector('.cur'), { x: 330, y: 380, opacity: 0 });
      await w(500);
      await anim(lk, { opacity: 1, scale: 1 }, { type: 'spring', bounce: 0.45, duration: 0.7 });
      for (const l of ln) { anim(l, { opacity: 1, y: 0 }); await w(120); }
      await anim(btn, { opacity: 1, scale: 1 }, SPRING);
      await w(500);
      await cursorTo(c, w, 210, 278); await press(c, w);
      await anim(btn, { scale: [1, 0.94, 1] }, { duration: 0.3 });
      await w(300);
      hideCursor(c);
      await anim([lk, ...ln, btn], { opacity: 0, scale: 0.96 }, { duration: 0.35 });
      await w(500);
    },
    async memoria(c, w) {
      const ln = [...c.querySelectorAll('.ln')], btn = c.querySelector('.btn'), fill = c.querySelector('.bar i');
      ln.forEach(l => set(l, { opacity: 0, y: 20 })); set(btn, { opacity: 0 }); set(fill, { width: '0px' });
      set(c.querySelector('.bar'), { opacity: 0 });
      set(c.querySelector('.cur'), { x: 300, y: 380, opacity: 0 });
      await w(400);
      anim(ln[0], { opacity: 1, y: 0 }, SPRING);
      set(btn, { opacity: 1 }); set(c.querySelector('.bar'), { opacity: 1 });
      await anim(fill, { width: '300px' }, { duration: 0.9, ease: [0.22, 1, 0.36, 1] });
      await cursorTo(c, w, 452, 188); await press(c, w);
      await anim(btn, { filter: ['brightness(1)', 'brightness(0.92)', 'brightness(1)'] }, { duration: 0.3 });
      await anim(fill, { width: '13px' }, { duration: 1, ease: [0.22, 1, 0.36, 1] });
      anim(ln[1], { opacity: 1, y: 0 }, SPRING);
      await w(1800);
      hideCursor(c);
      await anim([...ln, btn, c.querySelector('.bar')], { opacity: 0 }, { duration: 0.3 });
      await w(300);
    },
  };

  if (M) cards.forEach(c => {
    const play = SCENES[c.dataset.kind];
    let g = 0;
    M.inView(c, () => {
      const me = ++g;
      const w = ms => new Promise((ok, no) => setTimeout(() => (me === g ? ok() : no(new Stop())), ms));
      fitStage(c);
      (async () => { try { for (;;) await play(c, w); } catch (e) { if (!(e instanceof Stop)) throw e; } })();
      return () => { g++; };
    }, { amount: 0.5 });
  });
})();
