// O Kite dentro do MacBook: desenha o app com os textos do JSON da página e toca uma cena por recurso.
// Só roda enquanto o MacBook está à vista e a aba do navegador está aberta.
(() => {
  const D = JSON.parse(document.getElementById('kite-demo').textContent);
  const I = D.icons;
  const tour = document.querySelector('.tour');
  const screen = tour.querySelector('.screen');
  const stage = tour.querySelector('.stage');
  const chips = [...tour.querySelectorAll('.chip')];
  const caps = [...tour.querySelectorAll('.cap')];
  const playBtn = tour.querySelector('.playpause');
  const RM = matchMedia('(prefers-reduced-motion: reduce)');
  const N = D.scenes.length;
  const DURS = { profiles: 7000, ai: 11500, groups: 7500, memory: 7500, meet: 13500, dark: 7000, block: 7000, music: 7000, private: 7500 };
  const dur = i => DURS[D.scenes[i]] || 8000;

  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const $ = s => stage.querySelector(s);
  const $$ = s => [...stage.querySelectorAll(s)];

  // A tela tem 1280 x 800 pontos e é escalada para caber no MacBook.
  const fit = () => stage.style.setProperty('--k', screen.clientWidth / 1280);
  new ResizeObserver(fit).observe(screen);
  fit();

  // ---------- Desenho ----------
  const KITE = '<svg viewBox="0 0 70 90"><path d="M35 2L62 32L35 64L8 32Z" fill="#ff6b6b"/><path d="M35 2L35 64M8 32L62 32" stroke="#fff" stroke-width="1.5" fill="none"/><path d="M35 64c-6 8 6 12 0 20" stroke="#ff6b6b" stroke-width="2" fill="none"/></svg>';
  const fav = t => `<i class="k-fav" style="background:${t.c}">${esc(t.l)}</i>`;
  const row = (t, cls = '', extra = '') => `<div class="k-row ${cls}" data-t="${esc(t.t)}" ${extra}>${fav(t)}<span>${esc(t.t)}</span><i class="k-zz">${I.zzz}</i><i class="k-x">${I.x}</i></div>`;
  const grp = (name, n) => `<div class="k-row k-grp"><i class="k-folder">${I.folder}</i><span>${esc(name)}</span><span class="k-count">${n}</span><i class="k-chev">${I['chevron-up']}</i></div>`;
  const newTab = `<div class="k-row k-new">${I.plus}<span>${esc(D.newTab)}</span></div>`;
  const setHTML = p =>
    `<div class="k-label">${esc(D.pinned)}</div>${p.pinned.map(t => row(t)).join('')}` +
    `<div class="k-label">${esc(D.groupsL)}</div>` +
    p.groups.map(g => grp(g.name, g.tabs.length) + g.tabs.map(t => row(t, 'in' + (t.t === p.sel ? ' sel' : ''))).join('')).join('') +
    p.tabs.map(t => row(t, t.t === p.sel ? 'sel' : '')).join('') + newTab;
  const urlOf = p => [...p.groups.flatMap(g => g.tabs), ...p.tabs].find(t => t.t === p.sel).u;
  const pageHTML = (url, ads) => {
    const pg = D.pages[url];
    const ad = `<div class="k-ad${ads ? '' : ' hide'}">${esc(D.ad)}</div>`;
    return `<div class="k-kicker">${esc(pg.kicker)}</div><h1>${esc(pg.h)}</h1><div class="k-hero">${KITE}</div>${ad}` +
      pg.p.map((s, i) => `<p>${esc(s)}</p>` + (i === 0 ? ad : '')).join('');
  };

  function build() {
    const P = D.profiles;
    const m = D.meet;
    stage.innerHTML = `<div class="k">
<div class="k-menubar"><b>Kite</b>${D.menu.map(x => `<span>${esc(x)}</span>`).join('')}<span class="k-clock">9:41</span></div>
<div class="k-win swap">
 <aside class="k-sb"><div class="k-lights"><i></i><i></i><i></i></div>
  <div class="k-sets">${P.map((p, i) => `<div class="k-set${i ? ' out r' : ''}">${setHTML(p)}</div>`).join('')}</div>
  <div class="k-org">${I.sparkles}<span>${esc(D.organize)}</span></div>
  <div class="k-dots">${P.map((p, i) => `<i style="--c:${p.color}" class="${i ? '' : 'on'}"></i>`).join('')}</div>
  <div class="k-ver">Beta</div></aside>
 <section class="k-pane">
  <div class="k-top"><i class="k-ib">${I['layout-sidebar']}</i><i class="k-ib">${I['chevron-left']}</i><i class="k-ib">${I['chevron-right']}</i><i class="k-ib">${I.refresh}</i>
   <div class="k-addr"><i class="k-lk">${I.lock}</i><span class="k-url"></span><span class="k-shield">${I['shield-check']}<b>0</b></span></div>
   <div class="k-sp"></div>
   <div class="k-pill"><i class="k-cv"></i><span class="k-pt">${esc(D.song)}</span><span class="k-eq"><i></i><i></i><i></i><i></i></span></div>
   <i class="k-ib k-nb">${I.notes}</i><i class="k-ib">${I['list-details']}</i><i class="k-ib k-aib">${I.sparkles}</i>
   <div class="k-pop"><div class="k-ph">${esc(D.site.title)}</div>
    <div class="k-opt">${I['zoom-in']}<span>${esc(D.site.zoom)}</span><small>100%</small></div>
    <div class="k-opt">${I.moon}<span>${esc(D.site.dark)}</span><i class="k-sw k-swd"></i></div>
    <div class="k-opt">${I['shield-check']}<span>${esc(D.site.ads)}</span><i class="k-sw on"></i></div></div>
   <div class="k-player"><div class="k-h"><i class="k-art"></i><div><b>${esc(D.song)}</b><small>${esc(D.artist)}</small><small>${esc(D.src)}</small></div><span class="k-eq"><i></i><i></i><i></i><i></i></span></div>
    <div class="k-prog"><i></i></div><div class="k-times"><span>0:45</span><span>-2:34</span></div>
    <div class="k-ctl">${I['player-track-prev']}<span class="k-pp">${I.pause}</span>${I['player-track-next']}</div></div>
  </div>
  <div class="k-body">
   <div class="k-view"><div class="k-page lt"></div><div class="k-page dk"></div>
    <div class="k-meet">${m.people.map(([n, c]) => `<div class="k-tile"><span class="k-av" style="background:${c}">${esc(n[0])}</span><small>${esc(n)}</small></div>`).join('')}<div class="k-captions"></div></div></div>
   <aside class="k-side k-ai"><div><div class="k-sh">${I.sparkles}${esc(D.ai.name)}<small>${esc(D.ai.model)}</small></div><div class="k-msgs"></div>
    <div class="k-input"><div class="k-tx" data-ph="${esc(D.ai.ph)}"></div><div class="k-irow">${I.paperclip}<span class="k-chip k-use">${I.checkbox}${esc(D.ai.usePage)}</span><span style="flex:1"></span>${I.microphone}<span class="k-up">${I['arrow-up']}</span></div></div></div></aside>
   <aside class="k-side k-notes"><div><div class="k-sh">${I.notes}${esc(m.notes)}</div><div class="k-note"></div></div></aside>
  </div>
 </section>
 <div class="k-lock"><div class="k-fp">${I.fingerprint}<span class="k-fpon">${I.fingerprint}</span></div><b>${esc(D.locked)}</b><small>${esc(D.unlock)}</small></div>
</div>
<div class="k-hud"><div class="k-hh">${I.cpu}${esc(D.memory)}</div><div class="k-big">1.9 GB</div><div class="k-meter"><i></i></div><small><span class="k-hn">0</span> ${esc(D.hibernated)}</small></div>
<div class="k-cursor"><svg viewBox="0 0 22 30"><path d="M2 2v22l6-6 4 9 4-2-4-9h8z"/></svg></div>
</div>`;
    setProfile(0, true);
    placeCursor(cx, cy);
    requestAnimationFrame(() => $('.k-cursor').classList.add('show'));
  }

  let prof = 0;
  function setPage(url, instant) {
    const lt = $('.k-page.lt'), dk = $('.k-page.dk');
    const go = () => { lt.innerHTML = pageHTML(url, false); dk.innerHTML = lt.innerHTML; $('.k-url').textContent = url.split('/')[0]; lt.style.opacity = 1; };
    if (instant) return go();
    lt.style.opacity = 0;
    setTimeout(go, 220);
  }
  function setProfile(i, instant) {
    const p = D.profiles[i];
    $$('.k-set').forEach((s, n) => { s.classList.toggle('out', n !== i); s.classList.toggle('r', n > i); });
    $$('.k-dots i').forEach((d, n) => d.classList.toggle('on', n === i));
    $('.k').style.setProperty('--acc', p.color);
    setPage(urlOf(p), instant);
    prof = i;
  }

  // ---------- Cursor e tempo ----------
  class Stop {}
  const timer = g => ms => new Promise((ok, no) => setTimeout(() => (g === gen ? ok() : no(new Stop())), ms));
  let cx = 980, cy = 640;
  function placeCursor(x, y, ms = 0) {
    const c = $('.k-cursor');
    if (!c) return;
    c.style.transitionDuration = ms + 'ms';
    c.style.transform = `translate(${x - 2}px,${y - 2}px)`;
    cx = x; cy = y;
  }
  function at(el, ax = 0.5, ay = 0.5) {
    const r = el.getBoundingClientRect(), s = stage.getBoundingClientRect(), k = s.width / 1280;
    return [(r.left - s.left + r.width * ax) / k, (r.top - s.top + r.height * ay) / k];
  }
  async function move(w, el, ax, ay) {
    const [x, y] = Array.isArray(el) ? el : at(el, ax, ay);
    const ms = RM.matches ? 0 : Math.round(Math.min(900, Math.max(380, Math.hypot(x - cx, y - cy) * 1.1)));
    placeCursor(x, y, ms);
    await w(ms + 80);
  }
  async function click(w) {
    const c = $('.k-cursor');
    c.classList.add('down');
    if (!RM.matches) {
      const r = document.createElement('i');
      r.className = 'k-ripple'; r.style.left = cx + 'px'; r.style.top = cy + 'px';
      $('.k').appendChild(r); setTimeout(() => r.remove(), 600);
    }
    await w(130);
    c.classList.remove('down');
    await w(140);
  }
  async function type(w, el, text, ms = 34) {
    for (let i = 1; i <= text.length; i++) { el.textContent = text.slice(0, i); await w(ms); }
  }
  const add = (parent, html) => { parent.insertAdjacentHTML('beforeend', html); return parent.lastElementChild; };

  // ---------- Cenas ----------
  const SCENES = {
    async profiles(w) {
      await w(500);
      for (const i of [1, 2, 0]) {
        await move(w, $$('.k-dots i')[i]);
        await click(w);
        setProfile(i);
        await w(1500);
      }
    },
    async ai(w) {
      await w(400);
      await move(w, $('.k-aib')); await click(w);
      $('.k-aib').classList.add('hi'); $('.k-ai').classList.add('on');
      await w(700);
      await move(w, $('.k-ai .k-tx'), 0.3); await click(w);
      $('.k-ai .k-input').classList.add('focus');
      await type(w, $('.k-ai .k-tx'), D.ai.q, 26);
      await move(w, $('.k-use')); await click(w);
      $('.k-use').classList.add('on');
      await move(w, $('.k-up')); await click(w);
      const msgs = $('.k-msgs');
      add(msgs, `<div class="k-bub">${esc(D.ai.q)}</div>`);
      $('.k-ai .k-tx').textContent = '';
      const th = add(msgs, '<div class="k-think"><i></i><i></i><i></i></div>');
      await w(1000);
      th.remove();
      const ans = add(msgs, '<div class="k-ans"></div>');
      for (const [n, s] of D.ai.a.entries()) {
        const line = add(ans, `<div><b>${n + 1}</b><span></span></div>`);
        await type(w, line.lastElementChild, s, 14);
        await w(120);
      }
    },
    async groups(w) {
      const set = $('.k-set');
      set.innerHTML = `<div class="k-label">${esc(D.pinned)}</div>${D.profiles[0].pinned.map(t => row(t)).join('')}<div class="k-label">${esc(D.groupsL)}</div>` +
        D.loose.map((t, i) => row(t, i === 0 ? 'sel' : '', `data-i="${i}"`)).join('') + newTab;
      await w(500);
      const org = $('.k-org');
      org.classList.add('show');
      await w(400);
      await move(w, org, 0.3); await click(w);
      org.classList.add('busy'); org.lastElementChild.textContent = D.organizing;
      await w(1300);
      const before = new Map($$('[data-i]').map(r => [r.dataset.i, r.getBoundingClientRect()]));
      const k = stage.getBoundingClientRect().width / 1280;
      set.innerHTML = `<div class="k-label">${esc(D.pinned)}</div>${D.profiles[0].pinned.map(t => row(t)).join('')}<div class="k-label">${esc(D.groupsL)}</div>` +
        D.sorted.map(g => grp(g.name, g.tabs.length) + g.tabs.map(i => row(D.loose[i], 'in' + (i === 0 ? ' sel' : ''), `data-i="${i}"`)).join('')).join('') + newTab;
      org.classList.remove('show', 'busy');
      if (!RM.matches) {
        $$('[data-i]').forEach((r, n) => {
          const a = before.get(r.dataset.i), b = r.getBoundingClientRect();
          r.animate([{ transform: `translate(${(a.left - b.left) / k}px,${(a.top - b.top) / k}px)` }, { transform: 'none' }],
            { duration: 750, delay: n * 45, easing: 'cubic-bezier(.34,1.32,.64,1)', fill: 'backwards' });
        });
        $$('.k-grp').forEach((g, n) => g.animate([{ opacity: 0, transform: 'scale(.8)' }, { opacity: 1, transform: 'none' }],
          { duration: 500, delay: 200 + n * 120, easing: 'cubic-bezier(.34,1.32,.64,1)', fill: 'backwards' }));
      }
      await w(900);
      await move(w, [1000, 600]);
    },
    async memory(w) {
      await w(300);
      const hud = $('.k-hud'), big = $('.k-big'), meter = $('.k-meter'), hn = $('.k-hn');
      hud.style.setProperty('--m', '92%');
      hud.classList.add('show');
      await move(w, [1060, 520]);
      await w(500);
      const rows = $$('.k-set:not(.out) .k-row:not(.sel):not(.k-grp):not(.k-new)');
      let mb = 1900;
      for (const [n, r] of rows.entries()) {
        r.classList.add('zz');
        hn.textContent = n + 1;
        const to = 1900 - (n + 1) * 260;
        for (let s = 1; s <= 8; s++) { mb = Math.round(mb + (to - mb) / (9 - s)); big.textContent = (mb / 1000).toFixed(1) + ' GB'; await w(45); }
        meter.style.setProperty('--m', Math.round(mb / 1900 * 92) + '%');
        await w(240);
      }
    },
    async meet(w) {
      await w(400);
      const r = $$('.k-set:not(.out) .k-row').find(x => x.dataset.t === D.profiles[0].tabs[0].t);
      await move(w, r, 0.3); await click(w);
      $$('.k-set:not(.out) .k-row').forEach(x => x.classList.toggle('sel', x === r));
      $('.k-url').textContent = 'meet.google.com';
      $('.k-meet').classList.add('on');
      await w(600);
      await move(w, $('.k-nb')); await click(w);
      $('.k-nb').classList.add('hi'); $('.k-notes').classList.add('on');
      await move(w, [520, 560]);
      const capEl = $('.k-captions'), tiles = $$('.k-tile');
      for (const [who, text] of D.meet.cap) {
        tiles.forEach(t => t.classList.toggle('talk', t.textContent.includes(who)));
        capEl.innerHTML = `<b>${esc(who)}</b><span></span>`;
        await type(w, capEl.lastElementChild, text, 22);
        await w(250);
      }
      tiles.forEach(t => t.classList.remove('talk'));
      const note = $('.k-note');
      add(note, `<h4>${esc(D.meet.sum)}</h4>`);
      await type(w, add(note, '<p></p>'), D.meet.sumT, 12);
      add(note, `<h4>${esc(D.meet.tasks)}</h4>`);
      const tasks = [];
      for (const t of D.meet.todo) { tasks.push(add(note, `<div class="k-task"><i></i><span>${esc(t)}</span></div>`)); await w(220); }
      for (const t of tasks.slice(0, 2)) { await move(w, t.firstElementChild); await click(w); t.classList.add('done'); }
    },
    async dark(w) {
      await w(500);
      await move(w, $('.k-lk')); await click(w);
      $('.k-pop').classList.add('show');
      await w(500);
      await move(w, $('.k-swd')); await click(w);
      $('.k-swd').classList.add('on');
      await w(350);
      $('.k-pop').classList.remove('show');
      const dk = $('.k-page.dk'), [lx, ly] = at($('.k-lk')), [vx, vy] = at($('.k-view'), 0, 0);
      dk.style.setProperty('--cx', lx - vx + 'px'); dk.style.setProperty('--cy', ly - vy + 'px');
      dk.classList.add('on');
      await move(w, [900, 560]);
    },
    prep_block() { $$('.k-ad').forEach(a => a.classList.remove('hide')); },
    async block(w) {
      await w(1700);
      const sh = $('.k-shield'), b = sh.lastElementChild;
      sh.classList.add('show');
      await w(400);
      let n = 0;
      for (const a of $$('.k-page.lt .k-ad')) {
        a.classList.add('gone');
        for (let s = 0; s < 6; s++) { b.textContent = ++n; sh.classList.remove('bump'); void sh.offsetWidth; sh.classList.add('bump'); await w(90); }
        await w(400);
      }
      for (let s = 0; s < 5; s++) { b.textContent = ++n; await w(140); }
      await move(w, sh);
    },
    async music(w) {
      await w(500);
      $('.k-pill').classList.add('show');
      await w(900);
      await move(w, $('.k-pill'), 0.4); await click(w);
      $('.k-player').classList.add('show');
      await w(600);
      await move(w, $('.k-pp'));
    },
    prep_private() {
      $('.k-win').classList.add('priv');
      $('.k-sets').innerHTML = `<div class="k-set"><div class="k-label">${esc(D.private)}</div>${row({ t: D.privTab, c: '#636366', l: D.privTab[0] }, 'sel')}${newTab}</div>`;
      $('.k').style.setProperty('--acc', '#8e8e93');
      $('.k-dots').style.visibility = 'hidden';
    },
    async private(w) {
      await w(700);
      await move(w, [1210, 790]);
      await w(500);
      $('.k-lock').classList.add('on');
      await w(1500);
      $('.k-lock').classList.add('scan');
      await w(1500);
      $('.k-lock').classList.remove('on');
      await w(400);
      await move(w, [800, 500]);
    },
  };

  // ---------- Autoplay ----------
  let gen = 0, cur = 0, playing = true, shown = false;
  function select(i) {
    chips.forEach((c, n) => c.setAttribute('aria-selected', n === i));
    const c = chips[i];
    c.style.setProperty('--dur', dur(i) + 260 + 'ms');
    const bar = c.querySelector('.bar');
    bar.style.animation = 'none'; void bar.offsetWidth; bar.style.animation = '';
    caps.forEach((p, n) => (p.hidden = n !== i));
    const row = c.parentElement;
    row.scrollTo({ left: c.offsetLeft - (row.clientWidth - c.offsetWidth) / 2, behavior: RM.matches ? 'auto' : 'smooth' });
  }
  async function run(i) {
    const g = ++gen, w = timer(g);
    cur = i;
    select(i);
    try {
      const win = $('.k-win');
      if (win) { win.classList.add('swap'); await w(260); }
      build();
      const name = D.scenes[i];
      SCENES['prep_' + name]?.();
      await w(30);
      $('.k-win').classList.remove('swap');
      const t0 = performance.now();
      await SCENES[name](w);
      await w(Math.max(400, dur(i) - (performance.now() - t0)));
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
  new IntersectionObserver(([e]) => { shown = e.isIntersecting; sync(); }, { threshold: 0.25 }).observe(screen);
  document.addEventListener('visibilitychange', sync);
  if (!playing) tour.classList.add('paused');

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
