// A barra do topo: tema claro ou escuro (com a troca em círculo a partir do botão) e a linha depois de rolar.
(() => {
  const root = document.documentElement;
  const sys = matchMedia('(prefers-color-scheme: dark)');
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const dark = () => root.dataset.theme ? root.dataset.theme === 'dark' : sys.matches;

  // A escolha fica guardada. Escolher o mesmo do Mac volta a seguir o Mac.
  const apply = next => {
    if (next === (sys.matches ? 'dark' : 'light')) delete root.dataset.theme;
    else root.dataset.theme = next;
    root.classList.toggle('dark-on', next === 'dark');
    try { root.dataset.theme ? localStorage.setItem('kite-theme', next) : localStorage.removeItem('kite-theme'); } catch (e) {}
  };

  const btn = document.querySelector('.tp-theme');
  btn?.addEventListener('click', () => {
    const next = dark() ? 'light' : 'dark';
    if (!document.startViewTransition || calm.matches) return apply(next);
    const b = btn.getBoundingClientRect();
    const x = b.left + b.width / 2, y = b.top + b.height / 2;
    const r = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y));
    root.classList.add('vt');
    const t = document.startViewTransition(() => apply(next));
    t.ready.then(() => root.animate(
      { clipPath: [`circle(0px at ${x}px ${y}px)`, `circle(${r}px at ${x}px ${y}px)`] },
      { duration: 700, easing: 'cubic-bezier(.3, .8, .25, 1)', pseudoElement: '::view-transition-new(root)' }));
    t.finished.finally(() => root.classList.remove('vt'));
  });

  // Idioma: abre e fecha o menu. Fecha com Esc, com clique fora e ao escolher.
  const lb = document.querySelector('.tp-langbtn'), menu = document.querySelector('.tp-menu');
  const setOpen = open => { if (!lb) return; lb.setAttribute('aria-expanded', open); menu.hidden = !open; if (open) menu.querySelector('a')?.focus({ preventScroll: true }); };
  lb?.addEventListener('click', e => { e.stopPropagation(); setOpen(menu.hidden); });
  menu?.querySelector('[aria-current]')?.addEventListener('click', e => { e.preventDefault(); setOpen(false); lb.focus({ preventScroll: true }); });
  document.addEventListener('click', e => { if (menu && !menu.hidden && !e.target.closest('.tp-lang')) setOpen(false); });
  document.addEventListener('keydown', e => {
    if (!menu || menu.hidden) return;
    if (e.key === 'Escape') { setOpen(false); lb.focus({ preventScroll: true }); }
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
      const it = [...menu.querySelectorAll('a')], i = it.indexOf(document.activeElement);
      it[(i + (e.key === 'ArrowDown' ? 1 : it.length - 1)) % it.length].focus({ preventScroll: true }); e.preventDefault();
    }
  });

  const top = document.querySelector('.top');
  let ticking = false;
  const onScroll = () => { ticking = false; top?.classList.toggle('scrolled', scrollY > 8); };
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();
})();
