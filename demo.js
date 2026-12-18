// O tour do site: prints reais do Kite dentro do MacBook (telas/*.webp). Cada cena troca os prints
// e aproxima a câmera do recurso. Só roda com o MacBook à vista e a aba do navegador aberta.
(() => {
  const D = JSON.parse(document.getElementById('kite-demo').textContent);
  const tour = document.querySelector('.tour');
  const mac = tour.querySelector('.mac');
  const cam = tour.querySelector('.cam');
  const imgs = new Map([...cam.querySelectorAll('.shot')].map(i => [(i.getAttribute('src') || i.dataset.src).split('/').pop().replace('.webp', ''), i]));
  const chips = [...tour.querySelectorAll('.chip')];
  const caps = [...tour.querySelectorAll('.cap')];
  const playBtn = tour.querySelector('.playpause');
  const RM = matchMedia('(prefers-reduced-motion: reduce)');
  const N = D.scenes.length;
  // A tela dentro da moldura (frações da imagem inteira), medida no macbook-pro.png da Apple.
  const SCR = { l: 394 / 4260, t: 367 / 2840, w: 3472 / 4260, h: 2186 / 2840 };
  const PER = 2600, ZOOM_IN = 1700, ZOOM_OUT = 1100;
  const dur = sc => ZOOM_IN + 600 + PER * sc.shots.length + ZOOM_OUT + 300;

  class Stop {}
  let gen = 0, cur = 0, playing = true, shown = false;
  const timer = g => ms => new Promise((ok, no) => setTimeout(() => (g === gen ? ok() : no(new Stop())), ms));

  const load = name => { const i = imgs.get(name); if (i && !i.src) i.src = i.dataset.src; return i; };
  const ready = i => (i.complete && i.naturalWidth ? Promise.resolve() : new Promise(r => { i.addEventListener('load', r, { once: true }); i.addEventListener('error', r, { once: true }); }));
  function show(name) {
    const i = load(name);
    imgs.forEach(x => x.classList.toggle('on', x === i));
  }
  function zoom(f, ms) {
    cam.style.setProperty('--zt', (RM.matches ? 0 : ms) + 'ms');
    cam.style.transform = f && !RM.matches ? `scale(${f[2]})` : 'none';
  }
  function aim(f) {
    cam.style.setProperty('--ox', (SCR.l + SCR.w * f[0]) * 100 + '%');
    cam.style.setProperty('--oy', (SCR.t + SCR.h * f[1]) * 100 + '%');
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
      // Afasta a câmera, se ainda estiver perto, antes de trocar de cena.
      if (cam.style.transform && cam.style.transform !== 'none') { zoom(null, 700); await w(700); }
      const first = load(sc.shots[0]);
      sc.shots.forEach(load);
      await ready(first);
      if (g !== gen) return;
      show(sc.shots[0]);
      aim(sc.f);
      await w(600);
      zoom(sc.f, ZOOM_IN);
      await w(ZOOM_IN);
      for (const [n, name] of sc.shots.entries()) {
        if (n) show(name);
        await w(PER);
      }
      zoom(null, ZOOM_OUT);
      await w(ZOOM_OUT + 300);
      // Já pede as imagens da próxima cena.
      D.scenes[(i + 1) % N].shots.forEach(load);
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
  const track = document.querySelector('.track');
  const arrows = [...document.querySelectorAll('.arrow')];
  const ends = () => {
    arrows[0].disabled = track.scrollLeft < 8;
    arrows[1].disabled = track.scrollLeft > track.scrollWidth - track.clientWidth - 8;
  };
  arrows.forEach(a => a.addEventListener('click', () => {
    const card = track.firstElementChild.getBoundingClientRect().width + 24;
    track.scrollBy({ left: card * +a.dataset.dir, behavior: RM.matches ? 'auto' : 'smooth' });
  }));
  track.addEventListener('scroll', ends, { passive: true });
  ends();
  const io = new IntersectionObserver(es => es.forEach(e => e.target.classList.toggle('on', e.isIntersecting)), { threshold: 0.6 });
  track.querySelectorAll('.card').forEach(c => io.observe(c));
})();
