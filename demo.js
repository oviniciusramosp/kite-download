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

})();

// O MacBook fica preso na tela: começa embaixo do texto e cresce com a rolagem até ocupar a tela, sempre no centro.
(() => {
  const tour = document.querySelector('.tour'), pin = tour && tour.querySelector('.pin');
  if (!pin) return;
  const mac = pin.querySelector('.mac'), intro = pin.querySelector('.intro'), dock = pin.querySelector('.dock');
  const head = document.querySelector('header');
  const RM = matchMedia('(prefers-reduced-motion: reduce)');
  const A = 2840 / 1893;
  let g = {};
  const ease = p => 1 - Math.pow(1 - p, 3);
  function measure() {
    const vw = document.documentElement.clientWidth, vh = pin.clientHeight, hh = head.offsetHeight;
    pin.style.setProperty('--head', hh + 'px');
    document.documentElement.style.setProperty('--hh', hh + 'px');
    // A parte visível da mesa (o MacBook, sem a sobra transparente): 98,6% da largura e 89,6% da altura, começando em 8,35%.
    const VW = 0.9859, VH = 0.896, VT = 0.0835;
    const pad = parseFloat(getComputedStyle(document.querySelector('main')).paddingLeft) || 24;
    const maxW = (vw - 2 * pad) / VW;
    const db = dock.offsetHeight + 12 + 16;
    // Cheio: o MacBook cabe entre o topo e o seletor, sem passar da largura da tela menos o respiro do conteúdo.
    const top1 = hh + 16, bot = vh - db;
    const W1 = Math.min(maxW, ((bot - top1) / VH) * A);
    const H1 = W1 / A;
    const top0 = intro.offsetTop + intro.offsetHeight + 12;
    const W0 = Math.min(W1, (Math.max(120, bot - top0) / VH) * A);
    const H0 = W0 / A;
    const center = (top, h, room) => top + (room - h * VH) / 2 - h * VT + h / 2;
    g = { W1, s0: W0 / W1, y0: center(top0, H0, bot - top0), y1: center(top1, H1, bot - top1), vh, hh };
    mac.style.setProperty('--mw', W1 + 'px');
    update();
  }
  function update() {
    const r = tour.getBoundingClientRect();
    const travel = tour.offsetHeight - g.vh;
    const raw = Math.min(1, Math.max(0, -r.top / (travel * 0.7)));
    const p = RM.matches ? 0 : ease(raw);
    mac.style.setProperty('--s', g.s0 + (1 - g.s0) * p);
    mac.style.setProperty('--y', (g.y0 + (g.y1 - g.y0) * p) + 'px');
    intro.style.opacity = Math.max(0, 1 - raw * 4);
    intro.style.transform = RM.matches ? '' : `translateY(${-raw * 80}px)`;
    intro.style.visibility = raw > 0.3 ? 'hidden' : '';
  }
  addEventListener('scroll', update, { passive: true });
  addEventListener('resize', measure);
  RM.addEventListener('change', measure);
  if (document.fonts) document.fonts.ready.then(measure);
  measure();
})();

// Tema claro ou escuro: segue o Mac até a pessoa escolher, e a escolha fica guardada.
(() => {
  const b = document.querySelector('.theme');
  if (!b) return;
  const root = document.documentElement, sys = matchMedia('(prefers-color-scheme: dark)');
  const dark = () => root.dataset.theme ? root.dataset.theme === 'dark' : sys.matches;
  const paint = (d = dark()) => root.classList.toggle('dark-on', d);
  const apply = next => {
    if (next === (sys.matches ? 'dark' : 'light')) delete root.dataset.theme;
    else root.dataset.theme = next;
    try { root.dataset.theme ? localStorage.setItem('kite-theme', next) : localStorage.removeItem('kite-theme'); } catch (e) {}
  };
  // A troca de tema é um fade de 240 ms (VR.color). Sem View Transitions, as cores de cada elemento fazem a transição.
  let tm;
  b.addEventListener('click', () => {
    const next = dark() ? 'light' : 'dark';
    paint(next === 'dark');
    if (document.startViewTransition) { document.startViewTransition(() => apply(next)); return; }
    root.classList.add('theming');
    apply(next);
    clearTimeout(tm);
    tm = setTimeout(() => root.classList.remove('theming'), 300);
  });
  sys.addEventListener('change', () => paint());
  paint();
})();
