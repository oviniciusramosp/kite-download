// Comportamento da página inicial: tema, topo, entradas ao rolar, o filme do topo e as abas dos capítulos.
(() => {
  const root = document.documentElement;
  root.classList.add('js');
  const calm = matchMedia('(prefers-reduced-motion: reduce)');

  // Tema: segue o Mac até a pessoa escolher. Escolher o mesmo do Mac volta a seguir o Mac.
  const sys = matchMedia('(prefers-color-scheme: dark)');
  const dark = () => root.dataset.theme ? root.dataset.theme === 'dark' : sys.matches;
  document.querySelector('.theme')?.addEventListener('click', () => {
    const next = dark() ? 'light' : 'dark';
    if (next === (sys.matches ? 'dark' : 'light')) delete root.dataset.theme;
    else root.dataset.theme = next;
    try { root.dataset.theme ? localStorage.setItem('kite-theme', next) : localStorage.removeItem('kite-theme'); } catch (e) {}
  });

  // Entradas ao rolar: cada bloco aparece uma vez.
  const seen = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); seen.unobserve(e.target); }
  }), { rootMargin: '0px 0px -10% 0px' });
  document.querySelectorAll('.reveal').forEach(el => seen.observe(el));

  // O filme toca sem som enquanto está na tela (sem "Reduzir movimento"). Ver com Som volta ao começo com som e controles.
  const film = document.querySelector('.film');
  const video = film?.querySelector('video');
  let withSound = false;
  if (video) {
    new IntersectionObserver(([e]) => {
      if (e.isIntersecting && (withSound || !calm.matches)) video.play().catch(() => {});
      else if (!e.isIntersecting) video.pause();
    }, { threshold: .25 }).observe(video);
    film.querySelector('.sound').addEventListener('click', () => {
      withSound = true;
      video.muted = false; video.loop = false; video.controls = true; video.currentTime = 0;
      video.play().catch(() => {});
      film.classList.add('playing');
    });
  }

  // O topo ganha a linha depois de rolar, e o filme cresce até o tamanho inteiro ao subir na tela.
  const top = document.querySelector('.top');
  let ticking = false;
  const onScroll = () => {
    ticking = false;
    top.classList.toggle('scrolled', scrollY > 8);
    if (film && !calm.matches) {
      const r = film.getBoundingClientRect();
      const t = Math.min(1, Math.max(0, 1 - (r.top - innerHeight * .2) / (innerHeight * .6)));
      film.style.setProperty('--s', (.94 + .06 * t).toFixed(4));
    }
  };
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();

  // Animações ligadas à rolagem: cada [data-p] ganha --p de 0 (entrando por baixo) a 1 (perto do meio da tela).
  // Os prints começam mostrando a janela inteira e aproximam até a parte que importa. Os balões do pedido à IA
  // aparecem um a um conforme a conversa sobe. Com "Reduzir movimento", tudo fica no estado final.
  const parts = [...document.querySelectorAll('[data-p]')];
  let busy = false;
  const progress = () => {
    busy = false;
    const vh = innerHeight;
    for (const el of parts) {
      const r = el.getBoundingClientRect();
      if (r.bottom < -vh || r.top > vh * 2) continue;
      const p = calm.matches ? 1 : Math.min(1, Math.max(0, (vh - r.top) / (vh * .6)));
      el.style.setProperty('--p', p.toFixed(3));
      if (el.classList.contains('asks')) {
        const bs = el.querySelectorAll('.bubble');
        bs.forEach((b, n) => b.classList.toggle('on', p >= (n + 1) / (bs.length + .5)));
      }
    }
  };
  addEventListener('scroll', () => { if (!busy) { busy = true; requestAnimationFrame(progress); } }, { passive: true });
  addEventListener('resize', progress);
  calm.addEventListener?.('change', progress);
  progress();

  // Aba do capítulo que está na tela.
  const tabs = [...document.querySelectorAll('.tab')];
  const byId = new Map(tabs.map(t => [t.hash.slice(1), t]));
  const spy = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) tabs.forEach(t => t.classList.toggle('on', t === byId.get(e.target.id)));
  }), { rootMargin: '-45% 0px -50% 0px' });
  byId.forEach((_, id) => { const el = document.getElementById(id); if (el) spy.observe(el); });
  const f = document.getElementById('features'); if (f) spy.observe(f);
})();
