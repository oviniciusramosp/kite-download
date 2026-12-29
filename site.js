// Comportamento da página inicial: tema, topo, entradas ao rolar, o filme do topo e as abas dos capítulos.
(() => {
  const root = document.documentElement;
  root.classList.add('js');
  const calm = matchMedia('(prefers-reduced-motion: reduce)');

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

  // O filme cresce até o tamanho inteiro ao subir na tela.
  let ticking = false;
  const onScroll = () => {
    ticking = false;
    if (film && !calm.matches) {
      const r = film.getBoundingClientRect();
      const t = Math.min(1, Math.max(0, 1 - (r.top - innerHeight * .2) / (innerHeight * .6)));
      film.style.setProperty('--s', (.94 + .06 * t).toFixed(4));
    }
  };
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();

  // Animações ligadas à rolagem: cada [data-p] ganha --p de 0 (entrando por baixo) a 1 (perto do meio da tela).
  // Os prints começam mostrando a janela inteira e aproximam até a parte que importa. Com "Reduzir
  // movimento", tudo fica no estado final.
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
    }
  };
  addEventListener('scroll', () => { if (!busy) { busy = true; requestAnimationFrame(progress); } }, { passive: true });
  addEventListener('resize', progress);
  calm.addEventListener?.('change', progress);
  progress();

  // Os balões do pedido à IA entram um a um quando a conversa inteira está na tela, cada um depois do tempo de ler o
  // anterior, e não no ritmo da rolagem. Uma vez só. Com "Reduzir movimento", já estão todos lá.
  document.querySelectorAll('.asks').forEach(el => {
    const bs = [...el.querySelectorAll('.bubble')], entra = b => b.classList.add('on');
    if (calm.matches) return bs.forEach(entra);
    const vez = new IntersectionObserver(([e]) => {
      if (!e.isIntersecting) return;
      vez.disconnect();
      let t = 200;
      bs.forEach(b => { setTimeout(entra, t, b); t += 700 + b.textContent.split(' ').length * 130; });
    }, { threshold: .8 });
    vez.observe(el);
  });

  // Aba do capítulo que está na tela.
  const tabs = [...document.querySelectorAll('nav.tabs .tab')];
  const byId = new Map(tabs.map(t => [t.hash.slice(1), t]));
  const spy = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) tabs.forEach(t => t.classList.toggle('on', t === byId.get(e.target.id)));
  }), { rootMargin: '-30% 0px -69% 0px' });
  byId.forEach((_, id) => { const el = document.getElementById(id); if (el) spy.observe(el); });
  const f = document.getElementById('features'); if (f) spy.observe(f);
})();
