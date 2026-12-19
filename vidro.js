// Ícones de vidro em 3D dos cartões de leveza, desenhados num canvas 2D: cada peça do ícone é um sólido extrudado,
// com as paredes ordenadas por profundidade, tampas translúcidas e arestas finas. As peças entram uma a uma,
// o ícone gira devagar e acende em azul. Só roda com o cartão na tela. Com "Reduzir movimento", fica parado e aceso.
(() => {
  const canvases = [...document.querySelectorAll('canvas[data-vidro]')];
  if (!canvases.length) return;
  const RM = matchMedia('(prefers-reduced-motion: reduce)');
  const NS = 'http://www.w3.org/2000/svg';

  // Amostra um caminho SVG em pontos (um contorno fechado por subcaminho).
  function sample(d, step = 0.25) {
    const svg = document.createElementNS(NS, 'svg'), out = [];
    svg.style.cssText = 'position:absolute;width:0;height:0;visibility:hidden';
    document.body.appendChild(svg);
    for (const sub of d.split(/(?=M)/).map(s => s.trim()).filter(Boolean)) {
      const p = document.createElementNS(NS, 'path');
      p.setAttribute('d', sub);
      svg.appendChild(p);
      const L = p.getTotalLength(), n = Math.max(8, Math.ceil(L / step)), pts = [];
      for (let i = 0; i < n; i++) { const q = p.getPointAtLength((i / n) * L); pts.push([q.x, q.y]); }
      out.push(pts);
    }
    svg.remove();
    return out;
  }
  // Faixa em volta de uma linha (o tique do escudo), com cantos em esquadria.
  function ribbon(line, w) {
    const L = [], R = [], h = w / 2;
    const nrm = (a, b) => { const dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy); return [-dy / l, dx / l]; };
    for (let i = 0; i < line.length; i++) {
      const a = nrm(line[Math.max(0, i - 1)], line[Math.max(1, i)]), b = nrm(line[Math.min(i, line.length - 2)], line[Math.min(i + 1, line.length - 1)]);
      let nx = a[0] + b[0], ny = a[1] + b[1]; const l = Math.hypot(nx, ny); nx /= l; ny /= l;
      const m = h / Math.max(0.5, nx * b[0] + ny * b[1]);
      L.push([line[i][0] + nx * m, line[i][1] + ny * m]); R.push([line[i][0] - nx * m, line[i][1] - ny * m]);
    }
    return [L.concat(R.reverse())];
  }
  const scaleAbout = (cs, k, cx = 12, cy = 12) => cs.map(c => c.map(([x, y]) => [cx + (x - cx) * k, cy + (y - cy) * k]));
  const rrect = (x, y, w, h, r) => `M${x + r} ${y}h${w - 2 * r}a${r} ${r} 0 0 1 ${r} ${r}v${h - 2 * r}a${r} ${r} 0 0 1 -${r} ${r}h-${w - 2 * r}a${r} ${r} 0 0 1 -${r} -${r}v-${h - 2 * r}a${r} ${r} 0 0 1 ${r} -${r}z`;

  // Peças de cada ícone, num quadro de 24. Cada peça: contornos (o primeiro é o de fora, os outros são furos).
  const SHAPES = {
    chip() {
      const ring = sample(rrect(5.5, 5.5, 13, 13, 2)).concat(sample(rrect(8.6, 8.6, 6.8, 6.8, 1)));
      const pins = [];
      for (const k of [8.8, 12, 15.2]) {
        pins.push(sample(rrect(k - 0.7, 2.2, 1.4, 2.4, 0.5)), sample(rrect(19.4, k - 0.7, 2.4, 1.4, 0.5)),
                  sample(rrect(k - 0.7, 19.4, 1.4, 2.4, 0.5)), sample(rrect(2.2, k - 0.7, 2.4, 1.4, 0.5)));
      }
      return { depth: 3, parts: [ring, ...pins] };
    },
    shield() {
      const out = sample('M12 2.6c2.6 2 5.3 2.9 8.4 2.9c.9 6.9 -1.9 13.2 -8.4 15.9c-6.5 -2.7 -9.3 -9 -8.4 -15.9c3.1 0 5.8 -.9 8.4 -2.9z', 0.2);
      const ring = out.concat(scaleAbout(out, 0.76, 12, 12.4).map(c => c.slice().reverse()));
      const tick = ribbon([[8.7, 12.2], [11.1, 14.6], [15.5, 9.9]], 1.9);
      return { depth: 3, parts: [ring, tick] };
    },
    swift() {
      const bird = sample('M20.547 15.828c1.33 -4.126 -1.384 -9.521 -6.047 -12.828c-.135 -.096 2.39 6.704 1.308 9.124c-2.153 -1.454 -4.756 -3.494 -7.808 -6.124l-.5 2l-3.5 -1c4.36 4.748 7.213 7.695 8.56 8.841c-4.658 2.089 -10.65 -.978 -10.56 -.841c1.016 1.545 6 6 11 6c2 0 3.788 -.502 4.742 -1.389c.005 -.005 .432 -.446 1.378 -.17c.504 .148 1.463 .667 2.88 1.559v-1.507c0 -1.377 -.515 -2.67 -1.453 -3.665z', 0.2);
      return { depth: 3, parts: [bird] };
    },
  };

  // Cantos vivos de um contorno: viram as arestas entre a frente e o fundo.
  function corners(c) {
    const n = c.length, out = [];
    for (let i = 0; i < n; i++) {
      const a = c[(i - 2 + n) % n], b = c[i], d = c[(i + 2) % n];
      const v1 = [b[0] - a[0], b[1] - a[1]], v2 = [d[0] - b[0], d[1] - b[1]];
      const cos = (v1[0] * v2[0] + v1[1] * v2[1]) / (Math.hypot(...v1) * Math.hypot(...v2) || 1);
      if (cos < 0.75) out.push(i);
    }
    // um por vizinhança
    return out.filter((i, k) => k === 0 || i - out[k - 1] > 3);
  }

  const theme = () => {
    const r = document.documentElement, dark = r.dataset.theme ? r.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
    return dark
      ? { face: [255, 255, 255, 0.035], wall: [255, 255, 255, 0.05], edge: [255, 255, 255, 0.2], on: [0, 122, 255], onEdge: [120, 185, 255] }
      : { face: [0, 0, 0, 0.025], wall: [0, 0, 0, 0.045], edge: [0, 0, 0, 0.22], on: [0, 113, 227], onEdge: [0, 95, 200] };
  };
  const rgba = (c, a) => `rgba(${c[0]},${c[1]},${c[2]},${a})`;
  const mix = (a, b, t) => a.map((x, i) => x + (b[i] - x) * t);
  const ease = t => t < 0 ? 0 : t > 1 ? 1 : 1 - Math.pow(1 - t, 3);

  function icon(cv) {
    const kind = cv.dataset.vidro, sh = SHAPES[kind]();
    const parts = sh.parts.map(cs => ({ cs, ribs: cs.map(corners) }));
    const ctx = cv.getContext('2d');
    let W = 0, H = 0;
    const size = () => {
      const r = cv.getBoundingClientRect(), dpr = Math.min(2, devicePixelRatio || 1);
      W = r.width; H = r.height; cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };
    // Quanto cada peça está acesa no tempo t (ciclo de 7 s), e quanto já entrou.
    const CYCLE = 7;
    function state(i, t) {
      const n = parts.length, tt = t % CYCLE;
      const enter = RM.matches ? 1 : ease((t - i * (kind === 'chip' ? 0.08 : 0.35)) / 0.8);
      let glow;
      if (RM.matches) glow = 0.6;
      else if (kind === 'chip') {
        // os pinos acendem em volta, um atrás do outro, e o anel acende no meio do ciclo
        const k = i === 0 ? 0 : (i - 1) / (n - 1);
        glow = i === 0 ? Math.max(0, Math.sin(Math.PI * Math.min(1, Math.max(0, (tt - 2.6) / 2.6)))) : Math.max(0, 1 - Math.abs(((tt - 1.2) / 3) - k) * 6);
      } else if (kind === 'shield') {
        glow = i === 1 ? ease((tt - 1.6) / 0.6) * (1 - ease((tt - 5) / 0.9)) : ease((tt - 2.2) / 0.8) * (1 - ease((tt - 5.2) / 0.9)) * 0.85;
      } else glow = 0.5 - 0.5 * Math.cos(Math.max(0, tt - 1.2) / (CYCLE - 1.2) * Math.PI * 2);
      return { enter, glow: Math.max(0, Math.min(1, glow)) };
    }

    function draw(t) {
      const T = theme();
      ctx.clearRect(0, 0, W, H);
      const unit = Math.min(W, H) / 24 * 0.7, cx = W / 2, cy = H / 2, f = 70;
      const ay = RM.matches ? -0.5 : -0.35 + Math.sin(t * 0.5) * 0.95, ax = -0.28;
      const sy = Math.sin(ay), cyA = Math.cos(ay), sx = Math.sin(ax), cxA = Math.cos(ax);
      const P = (x, y, z) => {
        // x, y no quadro de 24, z em unidades
        let X = x - 12, Y = y - 12, Z = z;
        const x1 = X * cyA + Z * sy, z1 = -X * sy + Z * cyA;
        const y2 = Y * cxA - z1 * sx, z2 = Y * sx + z1 * cxA;
        const s = f / (f + z2);
        return [cx + x1 * s * unit, cy + y2 * s * unit, z2];
      };
      const polys = [];
      parts.forEach((p, i) => {
        const { enter, glow } = state(i, t);
        if (enter <= 0) return;
        const d = sh.depth / 2 * enter, pop = 0.7 + 0.3 * enter, lift = (1 - enter) * 6;
        const tr = ([x, y]) => [12 + (x - 12) * pop, 12 + (y - 12) * pop];
        const front = p.cs.map(c => c.map(q => { const [x, y] = tr(q); return P(x, y, -d - lift); }));
        const back = p.cs.map(c => c.map(q => { const [x, y] = tr(q); return P(x, y, d - lift); }));
        const col = { a: enter, glow };
        const avg = pts => pts.reduce((s, q) => s + q[2], 0) / pts.length;
        polys.push({ z: avg(back[0]) + 0.01, kind: 'cap', rings: back, col });
        front.forEach((c, k) => {
          const b = back[k];
          for (let j = 0; j < c.length; j++) {
            const j2 = (j + 1) % c.length;
            const q = [c[j], c[j2], b[j2], b[j]];
            polys.push({ z: avg(q), kind: 'wall', q, col });
          }
          p.ribs[k].forEach(j => polys.push({ z: (c[j][2] + b[j][2]) / 2 - 0.02, kind: 'rib', a: c[j], b: b[j], col }));
        });
        polys.push({ z: avg(front[0]) - 0.01, kind: 'cap', rings: front, col, front: true });
      });
      polys.sort((a, b) => b.z - a.z);
      for (const o of polys) {
        const g = o.col.glow, A = o.col.a;
        if (o.kind === 'wall') {
          const fill = rgba(mix(T.wall.slice(0, 3), T.on, g), (T.wall[3] + g * 0.14) * A);
          ctx.beginPath(); ctx.moveTo(o.q[0][0], o.q[0][1]); for (let k = 1; k < 4; k++) ctx.lineTo(o.q[k][0], o.q[k][1]); ctx.closePath();
          ctx.fillStyle = fill; ctx.fill(); ctx.strokeStyle = fill; ctx.lineWidth = 0.4; ctx.stroke();
        } else if (o.kind === 'rib') {
          ctx.beginPath(); ctx.moveTo(o.a[0], o.a[1]); ctx.lineTo(o.b[0], o.b[1]);
          ctx.strokeStyle = rgba(mix(T.edge.slice(0, 3), T.onEdge, g), (T.edge[3] * 0.9 + g * 0.6) * A); ctx.lineWidth = 0.8; ctx.stroke();
        } else {
          ctx.beginPath();
          o.rings.forEach(r => { ctx.moveTo(r[0][0], r[0][1]); for (let k = 1; k < r.length; k++) ctx.lineTo(r[k][0], r[k][1]); ctx.closePath(); });
          ctx.fillStyle = rgba(mix(T.face.slice(0, 3), T.on, g), (T.face[3] + g * (o.front ? 0.32 : 0.14)) * A);
          ctx.fill('evenodd');
          ctx.strokeStyle = rgba(mix(T.edge.slice(0, 3), T.onEdge, g), (T.edge[3] + g * 0.6) * A * (o.front ? 1 : 0.6));
          ctx.lineWidth = o.front ? 1 : 0.8; ctx.stroke();
          if (o.front && g > 0.05) { ctx.save(); ctx.shadowColor = rgba(T.on, 0.6 * g); ctx.shadowBlur = 24 * g; ctx.fillStyle = rgba(T.on, 0.12 * g * A); ctx.fill('evenodd'); ctx.restore(); }
        }
      }
    }

    let raf = 0, t0 = 0, on = false;
    const loop = now => { if (!t0) t0 = now; draw((now - t0) / 1000); raf = on && !RM.matches ? requestAnimationFrame(loop) : 0; };
    const play = v => {
      on = v;
      if (v && !raf) { t0 = 0; raf = requestAnimationFrame(loop); }
      if (!v && raf) { cancelAnimationFrame(raf); raf = 0; }
    };
    size();
    draw(RM.matches ? 99 : 0);
    new ResizeObserver(() => { size(); draw(RM.matches ? 99 : 0); }).observe(cv);
    new IntersectionObserver(es => play(es[0].isIntersecting), { threshold: 0.35 }).observe(cv);
    new MutationObserver(() => { if (!raf) draw(99); }).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  }
  canvases.forEach(icon);
})();
