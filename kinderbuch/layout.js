// Comic-Layout: Erzählerkästen, Sprechblasen mit Spitzen, Figuren weichen dem Text aus.
// Alle Maße im Panel in Millimetern (viewBox der Panel-SVGs).
(function () {
  const NS = 'http://www.w3.org/2000/svg';
  const probleme = [];
  window.__probleme = probleme;

  function rect(el, panel, pxmm) {
    const p = panel.getBoundingClientRect(), r = el.getBoundingClientRect();
    return { x: (r.left - p.left) / pxmm, y: (r.top - p.top) / pxmm, w: r.width / pxmm, h: r.height / pxmm,
      get r() { return this.x + this.w; }, get b() { return this.y + this.h; } };
  }

  function layoutPanel(panel, schrift) {
    const W = +panel.dataset.w, H = +panel.dataset.h;
    const pxmm = panel.getBoundingClientRect().width / W;
    const M = 1.8, GAP = 1.6;
    const erzO = [...panel.querySelectorAll('.erz:not(.unten)')];
    const erzU = [...panel.querySelectorAll('.erz.unten')];
    const blasen = [...panel.querySelectorAll('.blase')];
    const figs = [...panel.querySelectorAll('g.fig')];
    const tails = panel.querySelector('svg.tails');
    tails.innerHTML = '';
    [...erzO, ...erzU, ...blasen].forEach(el => { el.style.fontSize = schrift + '%'; });
    figs.forEach(g => g.removeAttribute('transform'));

    // Erzählerkästen oben
    let y = 0;
    erzO.forEach(el => {
      el.style.left = '0mm'; el.style.top = y + 'mm'; el.style.maxWidth = W + 'mm';
      y = rect(el, panel, pxmm).b;
    });
    let yU = H;
    erzU.reverse().forEach(el => {
      el.style.left = 'auto'; el.style.right = '0mm'; el.style.maxWidth = W + 'mm';
      const h = rect(el, panel, pxmm).h;
      yU -= h; el.style.top = yU + 'mm';
    });

    // Sprechblasen in Lesereihenfolge, zeilenweise gepackt
    let reihe = { top: y + GAP + (erzO.length ? 0 : .4), boden: y, rechts: -1 };
    const boxen = [];
    const figBB = figs.map(g => g.getBBox());
    blasen.forEach((el, i) => {
      el.style.maxWidth = (W * (W < 70 ? .86 : .64)) + 'mm';
      el.style.left = '0mm'; el.style.top = '0mm';
      const r0 = rect(el, panel, pxmm);
      const wer = el.dataset.wer;
      const fig = figs.find(g => g.dataset.name === wer);
      const sx = fig ? +fig.dataset.hx : +el.dataset.sx;
      let left = Math.min(Math.max(M, sx - r0.w / 2), W - M - r0.w);
      let top;
      if (i > 0 && left >= reihe.rechts + GAP) {
        top = reihe.top + 2.5 * (boxen.length % 2);
      } else if (i > 0) {
        top = reihe.boden + GAP;
        reihe = { top, boden: top, rechts: -1 };
      } else top = reihe.top;
      if (fig) { // Blase näher an den Sprecher rücken, ohne andere Köpfe zu verdecken
        let tief = +fig.dataset.hy - r0.h - 9;
        figBB.forEach(bb => {
          if (Math.min(left + r0.w, bb.x + bb.width) - Math.max(left, bb.x) > 1) tief = Math.min(tief, bb.y - r0.h - 3);
        });
        tief = Math.min(tief, yU - r0.h - 2);
        top = Math.max(top, tief);
      }
      el.style.left = left + 'mm'; el.style.top = top + 'mm';
      const r = rect(el, panel, pxmm);
      reihe.boden = Math.max(reihe.boden, r.b); reihe.rechts = Math.max(reihe.rechts, r.r);
      boxen.push({ el, r, fig });
    });

    const textBoden = Math.max(y, ...boxen.map(b => b.r.b));
    if (textBoden > yU - 2) return false; // zu viel Text für das Panel

    // Figuren schrumpfen, wenn Text auf ihnen liegt (um den Fußpunkt)
    const textBoxen = [...erzO.map(e => rect(e, panel, pxmm)), ...boxen.map(b => b.r)];
    let ok = true;
    figs.forEach(g => {
      const bb = g.getBBox();
      const fx = +g.dataset.fx, fy = +g.dataset.fy;
      let k = 1;
      textBoxen.forEach(t => {
        const ueber = Math.min(t.r, bb.x + bb.width) - Math.max(t.x, bb.x);
        if (ueber > Math.min(bb.width, t.w) * .18 && bb.y < t.b + 1) {
          k = Math.min(k, (fy - (t.b + 1)) / (fy - bb.y));
        }
      });
      if (k < 1) {
        if (k < .5) { k = .5; ok = false; }
        g.setAttribute('transform', `translate(${fx} ${fy}) scale(${k}) translate(${-fx} ${-fy})`);
        g.dataset.k = k;
      } else g.dataset.k = 1;
    });
    if (!ok) return false;

    // Spitzen zeichnen
    boxen.forEach(({ el, r, fig }) => {
      let hx, hy;
      if (fig) {
        const k = +fig.dataset.k, fx = +fig.dataset.fx, fy = +fig.dataset.fy;
        hx = fx + (+fig.dataset.hx - fx) * k; hy = fy + (+fig.dataset.hy - fy) * k;
      } else { hx = +el.dataset.sx; hy = H + 6; }
      const denk = el.classList.contains('denk');
      // Ansatzpunkt: Unterkante, Richtung Sprecher
      let bx = Math.min(Math.max(hx, r.x + r.w * .22), r.x + r.w * .78);
      let by = r.b - .9;
      if (hy < r.b) { // Sprecher-Kopf liegt höher als die Blase: seitlich ansetzen
        by = r.y + r.h * .6; bx = hx < r.x ? r.x + .9 : r.r - .9;
      }
      const dx = hx - bx, dy = hy - by, d = Math.hypot(dx, dy);
      const len = Math.max(4, Math.min(d - 2.2, Math.max(9, H * .34)));
      const ex = bx + dx / d * len, ey = by + dy / d * len;
      const nx = -dy / d, ny = dx / d, bw = Math.min(3.4, r.w * .14);
      if (denk) {
        [[.35, 1.5], [.65, 1.05], [.92, .7]].forEach(([t, rad]) => {
          const c = document.createElementNS(NS, 'circle');
          c.setAttribute('cx', bx + (ex - bx) * t); c.setAttribute('cy', by + (ey - by) * t + .8); c.setAttribute('r', rad);
          c.setAttribute('class', 'tail-denk'); tails.appendChild(c);
        });
        return;
      }
      const p1 = [bx + nx * bw / 2, by + ny * bw / 2], p2 = [bx - nx * bw / 2, by - ny * bw / 2];
      const kl = el.classList.contains('ruf') ? 'tail ruf' : el.classList.contains('fluester') ? 'tail fluester' : 'tail';
      const f = document.createElementNS(NS, 'path');
      f.setAttribute('d', `M${p1} L${ex},${ey} L${p2} Z`); f.setAttribute('class', kl + ' fill'); tails.appendChild(f);
      const s = document.createElementNS(NS, 'path');
      s.setAttribute('d', `M${p1} L${ex},${ey} L${p2}`); s.setAttribute('class', kl + ' rand'); tails.appendChild(s);
    });
    return true;
  }

  function fitText(el) {
    const basis = parseFloat(getComputedStyle(el).fontSize);
    let f = 100;
    while (el.scrollHeight > el.clientHeight + 1 && f > 62) { f -= 3; el.style.fontSize = (basis * f / 100) + 'px'; }
    if (f < 100) window.__angepasst = (window.__angepasst || 0) + 1;
  }

  document.fonts.ready.then(() => {
    document.querySelectorAll('.panel, .illu').forEach(panel => {
      let s = 100;
      while (!layoutPanel(panel, s)) {
        s -= 4;
        if (s < 88) { layoutPanel(panel, 88); probleme.push(panel.id); break; }
      }
      if (s < 100) window.__angepasst = (window.__angepasst || 0) + 1;
    });
    document.querySelectorAll('.fit').forEach(fitText);
    document.body.dataset.fertig = '1';
  });
})();
