// =================================================================== Day 10 additions (7 Nov 2026)
// THE PURPLE GUARD: a hidden hall under the central square (interior set at x 40,000), tunnels under the streets, three trapdoors
// in the square; Zemo, Jscoredd (horned helmet, great sword), Helgikort (golden armour); the elf caught at midnight; a runner on the roofs.
let D10 = null;
const PURP = [0.46, 0.22, 0.72], PURPD = [0.22, 0.09, 0.38], PURPL = [0.72, 0.48, 0.98], SILV = [0.80, 0.82, 0.90], SILVD = [0.36, 0.38, 0.46], GOLD10 = [0.92, 0.72, 0.26];
const FLAG10 = [0.40, 0.41, 0.47];                                                      // cool grey flagstones of the hidden hall
const TUN_W = 54, TUN_L = 1100, LADDER_H = 120;
function day10Data() {
  if (!D10) return;
  const d9 = C3.day9_count || 0;
  for (const h of H3) if (d9 && h.n - 5000 >= d9) { h.day = 10; h.k10 = h.n - 5000 - d9; }
  const Hh = D10.hall;                                                                // four tunnel mouths in the side walls; three of them end at a ladder (the three trapdoors)
  Hh.mouths = [[-1, -90, -1, 0, true], [-1, 70, -1, 0.3, true], [1, -90, 1, 0, true], [1, 70, 1, 0.3, false]].map(([sx, oy, dx, dy, lad], i) => {
    const L = Math.hypot(dx, dy); dx /= L; dy /= L; const x = Hh.x + sx * Hh.w, y = Hh.y + oy;
    return { x, y, dx, dy, i, ladder: lad ? [x + dx * TUN_L, y + dy * TUN_L] : null };
  });
}
// ---------------------------------------------------------------- shared bits
function fir10(x, y, s, col, edge) {                                                // the Infinite Wood fir, screen space
  poly([[x, y - 2.3 * s], [x + 1.1 * s, y - 1.0 * s], [x + 0.5 * s, y - 1.0 * s], [x + 1.6 * s, y + 0.2 * s], [x + 0.8 * s, y + 0.2 * s], [x + 2.1 * s, y + 1.5 * s], [x + 0.35 * s, y + 1.5 * s], [x + 0.35 * s, y + 2.3 * s], [x - 0.35 * s, y + 2.3 * s], [x - 0.35 * s, y + 1.5 * s], [x - 2.1 * s, y + 1.5 * s], [x - 0.8 * s, y + 0.2 * s], [x - 1.6 * s, y + 0.2 * s], [x - 0.5 * s, y - 1.0 * s], [x - 1.1 * s, y - 1.0 * s]]);
  fs(col, edge, edge ? 0.8 : 0);
}
function ptorch(x, y, h, t, k, big) {                                               // a purple torch flame (world x,y, height h)
  const p = P(x, y, h), f = 1 + 0.18 * Math.sin(t * 11 + k * 1.7), s = big ? 1.5 : 1;
  ell(p[0], p[1] - 3 * f * s, 2.6 * f * s, 4.6 * f * s); fs('rgba(150,70,255,0.9)'); ell(p[0], p[1] - 2.5 * f * s, 1.3 * s, 2.4 * s); fs('rgba(235,215,255,0.95)');
  addLight(x, y, h, big ? 72 : 52, [0.66, 0.42, 1], big ? 0.6 : 0.55);
}
function hall10Near(box) { return D10 && inBox(D10.hall.x, D10.hall.y, box, 3400); }
// ---------------------------------------------------------------- the ground: rock, the hall floor, the tunnels, the trapdoors in the square
function drawGround10(t, box) {
  if (!D10) return;
  if (hall10Near(box)) drawHallFloor10(t, box);
  else drawTraps10(t, box);
}
function drawHallFloor10(t, box) {
  const Hh = D10.hall, X = Hh.x, Y = Hh.y, w = Hh.w, N = Y - Hh.n, S = Y + Hh.s;
  // solid rock everywhere (we are under the village)
  ctx.fillStyle = '#0b0a0d'; ctx.fillRect(box[0] - 400, box[2] - 400, box[1] - box[0] + 800, box[3] - box[2] + 800);
  for (let k = 0; k < 320; k++) { const x = X + (hash(k, 1) - 0.5) * 4200, y = Y + (hash(k, 2) - 0.5) * 3600, r = 30 + 90 * hash(k, 3); if (!inBox(x, y, box, r)) continue;
    ell(x, y, r, r * 0.65); fs(`rgba(${22 + 16 * hash(k, 4)},${19 + 13 * hash(k, 4)},${26 + 14 * hash(k, 4)},1)`); }
  // the tunnels: dark cut corridors with a worn centre line and purple torches
  for (const m of Hh.mouths) {
    const L = m.ladder ? TUN_L : 700, ex = m.x + m.dx * L, ey = m.y + m.dy * L, nx = -m.dy, ny = m.dx;
    if (!inBox((m.x + ex) / 2, (m.y + ey) / 2, box, L)) continue;
    poly([[m.x + nx * TUN_W / 2, m.y + ny * TUN_W / 2], [ex + nx * TUN_W / 2, ey + ny * TUN_W / 2], [ex - nx * TUN_W / 2, ey - ny * TUN_W / 2], [m.x - nx * TUN_W / 2, m.y - ny * TUN_W / 2]]); fs('#4a4454', '#15131a', 8);
    for (let k = 0; k < 90; k++) { const s = hash(k, 7 + m.i) * L, x = m.x + m.dx * s + nx * (hash(k, 8) - 0.5) * (TUN_W - 10), y = m.y + m.dy * s + ny * (hash(k, 8) - 0.5) * (TUN_W - 10), r = 5 + 10 * hash(k, 9); ell(x, y, r, r * 0.6); fs(`rgba(${62 + 16 * hash(k, 5)},${56 + 12 * hash(k, 5)},${70 + 16 * hash(k, 5)},0.9)`); }
    line([[m.x, m.y], [ex, ey]], 'rgba(90,84,100,0.4)', 9);
    for (let s = 70; s < L - 20; s += 90) {                                                                   // timber props: two posts and a lintel, like a mine gallery
      const px = m.x + m.dx * s, py = m.y + m.dy * s; if (!inBox(px, py, box, 100)) continue;
      const a = [px + nx * (TUN_W / 2 + 2), py + ny * (TUN_W / 2 + 2)], b = [px - nx * (TUN_W / 2 + 2), py - ny * (TUN_W / 2 + 2)], H = 44;
      line([L8(a[0], a[1], 0), L8(a[0], a[1], H)], '#4a3826', 3.2); line([L8(b[0], b[1], 0), L8(b[0], b[1], H)], '#4a3826', 3.2); line([L8(a[0], a[1], H), L8(b[0], b[1], H)], '#5a4630', 3.6);
      if (((s / 90) | 0) % 2 === 0) ptorch(a[0] - m.dx * 10, a[1] - m.dy * 10 + 2, 30, t, s + m.i * 7, false); }
    if (m.ladder) drawLadderBottom10(m.ladder[0], m.ladder[1], t, m.i);
  }
  // the hall floor: flagstones with a thin silver border, a dark apron where the walls stand
  rect8(X - w - 26, N - 26, 2 * w + 52, S - N + 52, '#17151c');
  for (let gx = -w; gx < w; gx += 40) for (let gy = N; gy < S; gy += 40) { const k = hash(Math.round(gx), Math.round(gy)); rect8(X + gx, gy, 40, 40, css(FLAG10.map(v => v * (0.80 + 0.26 * k)))); }
  for (let gx = -w; gx <= w; gx += 40) line([[X + gx, N], [X + gx, S]], 'rgba(18,16,22,0.6)', 1);
  for (let gy = N; gy <= S; gy += 40) line([[X - w, gy], [X + w, gy]], 'rgba(18,16,22,0.6)', 1);
  const vig = ctx.createRadialGradient(X, Y, 120, X, Y, 460); vig.addColorStop(0, 'rgba(0,0,0,0)'); vig.addColorStop(1, 'rgba(0,0,0,0.55)'); ctx.fillStyle = vig; ctx.fillRect(X - w, N, 2 * w, S - N);
  // the processional carpet: purple, silver borders, from the ladder to the dais
  rect8(X - 30, N + 70, 60, S - N - 70, css(PURPD.map(v => v * 1.15)));
  rect8(X - 21, N + 70, 42, S - N - 70, css(PURP.map(v => v * 0.75)));
  for (const sd of [-1, 1]) line([[X + sd * 30, N + 70], [X + sd * 30, S]], css(SILV), 2);
  // the great emblem: a silver ring and the fir, purple
  const [mx, my, mr] = [X, Y + 30, 64];
  ell(mx, my, mr + 10, mr + 10); fs(css(PURPD.map(v => v * 0.9)), css(SILV), 5);
  ell(mx, my, mr - 6, mr - 6); fs(null, css(SILV.map(v => v * 0.8)), 1.6);
  for (let k = 0; k < 16; k++) { const a = k / 16 * 2 * PI; const p1 = [mx + Math.cos(a) * (mr - 2), my + Math.sin(a) * (mr - 2)], p2 = [mx + Math.cos(a) * (mr + 6), my + Math.sin(a) * (mr + 6)]; line([p1, p2], css(SILV), 1.6); }
  fir10(mx, my + 3, 17, css(PURPL), css(SILV));
  const gl = 0.5 + 0.2 * Math.sin(t * 1.6); addLight(mx, my, 0, 110, [0.6, 0.35, 1], 0.25 * gl);
  // the mouths of the tunnels in the floor edge: stone thresholds
  for (const m of Hh.mouths) { const nx = -m.dy, ny = m.dx; poly([[m.x + nx * (TUN_W / 2 + 6), m.y + ny * (TUN_W / 2 + 6)], [m.x - nx * (TUN_W / 2 + 6), m.y - ny * (TUN_W / 2 + 6)], [m.x - nx * (TUN_W / 2 + 6) + m.dx * 12, m.y - ny * (TUN_W / 2 + 6) + m.dy * 12], [m.x + nx * (TUN_W / 2 + 6) + m.dx * 12, m.y + ny * (TUN_W / 2 + 6) + m.dy * 12]]); fs('#2a2733'); }
  // the light shaft under the main ladder (a square of moonlight on the floor, dust in the air)
  const [lx, ly] = Hh.ladder, sh = sv('shaft10', 1);
  if (sh > 0) { const g = ctx.createRadialGradient(lx, ly, 0, lx, ly, 70); g.addColorStop(0, `rgba(170,190,255,${0.35 * sh})`); g.addColorStop(1, 'rgba(170,190,255,0)'); ctx.fillStyle = g; ctx.fillRect(lx - 70, ly - 70, 140, 140); }
}
function drawLadderBottom10(x, y, t, i) {                                           // the foot of a tunnel ladder, a ring of purple light
  ell(x, y, 30, 20); fs('#1c1a22', '#2e2b38', 3);
  ptorch(x - 26, y - 6, 22, t, 50 + i, false); ptorch(x + 26, y - 6, 22, t, 60 + i, false);
}
// the three trapdoors in the square (surface). ST.trap = [open0, open1, open2] 0 shut .. 1 open
function drawTraps10(t, box) {
  const op = [sv('trap0', 0), sv('trap1', 0), sv('trap2', 0)];
  D10.traps.forEach(([x, y], i) => {
    if (!inBox(x, y, box, 60)) return;
    const o = clamp(op[i] || 0), p = P(x, y, 0);
    // the frame, flush with the ground: a stone kerb and two oak leaves with iron rings
    rrect(p[0] - 15, p[1] - 10, 30, 20, 3); fs('rgba(70,62,52,1)', 'rgba(30,26,22,0.9)', 1.2);
    if (o > 0.02) { rrect(p[0] - 13, p[1] - 8, 26, 16, 2); fs('#07060a'); const g = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], 20); g.addColorStop(0, `rgba(150,80,255,${0.35 * o})`); g.addColorStop(1, 'rgba(150,80,255,0)'); ctx.fillStyle = g; ctx.fillRect(p[0] - 20, p[1] - 20, 40, 40); addLight(x, y, 0, 32 * o + 6, [0.62, 0.36, 1], 0.55 * o); }
    if (o > 0.3) { for (let k = 0; k < 3; k++) line([[p[0] - 4, p[1] - 5 + k * 4.5], [p[0] + 4, p[1] - 5 + k * 4.5]], 'rgba(120,96,60,0.9)', 1); }      // the ladder rungs down the hole
    for (const sd of [-1, 1]) {                                                        // each leaf hinges on its outer edge and swings up and open
      const hx = p[0] + sd * 13, ang = o * 1.75, wx = 12 * Math.cos(ang), wy = 12 * Math.sin(ang) * 1.3;
      const q = [[hx, p[1] - 8], [hx, p[1] + 8], [hx - sd * wx, p[1] + 8 - wy], [hx - sd * wx, p[1] - 8 - wy]];
      poly(q); fs(css(o > 0.5 ? [0.36, 0.26, 0.16] : [0.50, 0.37, 0.22]), 'rgba(20,14,8,0.9)', 1);
      for (let k = -1; k <= 1; k++) line([[hx, p[1] + k * 5.3], [hx - sd * wx, p[1] + k * 5.3 - wy]], 'rgba(20,14,8,0.35)', 0.7);
      line([[hx, p[1] - 8], [hx, p[1] + 8]], 'rgba(40,40,46,1)', 1.4);
      if (o < 0.5) { const rc = [hx - sd * 7, p[1]]; ell(rc[0], rc[1], 2, 1.5); fs(null, 'rgba(40,40,46,1)', 1.1); }
    }
  });
}
// ---------------------------------------------------------------- tall things of the hall (sorted draws, kind 27)
function hall10Draws(box, draw) {
  if (!hall10Near(box)) return;
  const Hh = D10.hall, X = Hh.x, Y = Hh.y;
  draw.push([Y - Hh.n - 1, 27, 'wall']);
  for (const c of Hh.pillars) draw.push([c[1], 27, { col: c }]);
  draw.push([Hh.table[1], 27, 'table']);
  draw.push([Hh.armoury[1], 27, 'armoury']);
  draw.push([Hh.forge[1], 27, 'forge']);
  draw.push([Hh.ladder[1] + 2, 27, 'ladder']);
  draw.push([Y - Hh.n + 40, 27, 'dais']);
  for (const m of Hh.mouths) { if (m.ladder) draw.push([m.ladder[1] + 2, 27, { tl: m }]); draw.push([m.y + (m.dy < -0.5 ? -1 : 1), 27, { arch: m }]); }
}
function drawHallPart10(o, t) {
  const Hh = D10.hall, X = Hh.x, Y = Hh.y, w = Hh.w, N = Y - Hh.n;
  if (o === 'wall') return drawHallWall10(t);
  if (o === 'table') return drawTable10(t);
  if (o === 'armoury') return drawArmoury10(t);
  if (o === 'forge') return drawForge10(t);
  if (o === 'ladder') return drawLadder10(Hh.ladder[0], Hh.ladder[1], t, true);
  if (o === 'dais') return drawDais10(t);
  if (o.tl) return drawLadder10(o.tl.ladder[0], o.tl.ladder[1], t, false);
  if (o.arch) { const m = o.arch; if (m.dy > 0.5) return;                             // arches over the tunnel mouths in the side walls
    const nx = -m.dy, ny = m.dx, a = [m.x + nx * (TUN_W / 2 + 10), m.y + ny * (TUN_W / 2 + 10)], b = [m.x - nx * (TUN_W / 2 + 10), m.y - ny * (TUN_W / 2 + 10)], H = 70;
    q8([L8(a[0], a[1], 0), L8(b[0], b[1], 0), L8(b[0], b[1], H), L8(a[0], a[1], H)], '#1d1a24', '#0a090d', 1);
    const l1 = L8(a[0], a[1], H), l2 = L8(b[0], b[1], H), mid = L8(m.x, m.y, H + 22);
    ctx.beginPath(); ctx.moveTo(l1[0], l1[1] + 14); ctx.quadraticCurveTo(mid[0], mid[1] - 16, l2[0], l2[1] + 14); ctx.lineTo(l2[0], l2[1] + 26); ctx.quadraticCurveTo(mid[0], mid[1] + 2, l1[0], l1[1] + 26); ctx.closePath(); fs(css(FLAG10.map(v => v * 1.2)), '#0a090d', 1);
    const ks = L8(m.x, m.y, H + 6); rect8(ks[0] - 4, ks[1] - 8, 8, 10, css(SILV.map(v => v * 0.8)));
    return; }
  // a pillar: square stone shaft, silver bands, a purple torch in an iron sconce
  const [x, y] = o.col, r = 12, h = 190;
  ell(x + 5, y + 5, r * 1.5, r * 0.9); fs('rgba(0,0,0,0.5)');
  q8([L8(x - r - 5, y, 0), L8(x + r + 5, y, 0), L8(x + r + 5, y, 12), L8(x - r - 5, y, 12)], css(FLAG10.map(v => v * 1.25)), '#0a090d', 0.8);
  const b1 = L8(x - r, y, 12), b2 = L8(x + r, y, 12), t1 = L8(x - r, y, h), t2 = L8(x + r, y, h);
  const g = ctx.createLinearGradient(b1[0], 0, b2[0], 0); g.addColorStop(0, '#2a2733'); g.addColorStop(0.45, '#7a7488'); g.addColorStop(1, '#201d27');
  q8([b1, b2, t2, t1], null); ctx.fillStyle = g; ctx.fill();
  for (const z of [50, 56, 150, 156]) line([L8(x - r, y, z), L8(x + r, y, z)], css(SILV.map(v => v * 0.85)), 1.6);
  const cap = L8(x, y, h), fade = ctx.createLinearGradient(0, cap[1], 0, L8(x, y, h * 0.5)[1]); fade.addColorStop(0, 'rgba(6,5,8,1)'); fade.addColorStop(1, 'rgba(6,5,8,0)'); q8([b1, b2, t2, t1], null); ctx.fillStyle = fade; ctx.fill();
  const inner = x < X ? 1 : -1, sx = x + inner * (r + 4);
  line([L8(x + inner * r, y, 96), L8(sx, y + 1, 104)], '#2a2630', 2.2); const sc0 = L8(sx, y + 1, 104); ell(sc0[0], sc0[1], 3.2, 1.6); fs('#2a2630');
  ptorch(sx, y + 1, 104, t, x * 0.01 + y * 0.03, true);
}
function drawHallWall10(t) {                                                         // the north wall, vaulted; above it the cut-away: earth, roots, and the sleeping village
  const Hh = D10.hall, X = Hh.x, Y = Hh.y, w = Hh.w, N = Y - Hh.n, H = 190;
  const a = L8(X - w - 26, N - 10, 0), b = L8(X + w + 26, N - 10, 0), c = L8(X + w + 26, N - 10, H), d = L8(X - w - 26, N - 10, H);
  const g = ctx.createLinearGradient(0, a[1], 0, d[1]); g.addColorStop(0, '#4a4556'); g.addColorStop(0.55, '#2b2833'); g.addColorStop(1, '#141219'); q8([a, b, c, d], null); ctx.fillStyle = g; ctx.fill();
  for (let gy = 0; gy < H; gy += 26) { const o = (gy / 26 | 0) % 2 ? 22 : 0; for (let gx = -w - 26 + o; gx < w + 26; gx += 44) { const p = L8(X + gx, N - 10, gy); ctx.strokeStyle = 'rgba(10,9,14,0.5)'; ctx.lineWidth = 0.8; ctx.strokeRect(p[0], L8(0, N - 10, gy + 26)[1], 44, p[1] - L8(0, N - 10, gy + 26)[1]); } }
  for (let k = -2; k <= 2; k++) {                                                      // vault ribs
    const x = X + k * 100; const p0 = L8(x - 40, N - 10, H * 0.45), p1 = L8(x, N - 10, H * 0.98), p2 = L8(x + 40, N - 10, H * 0.45);
    ctx.beginPath(); ctx.moveTo(p0[0], p0[1]); ctx.quadraticCurveTo(p1[0], p1[1] - 20, p2[0], p2[1]); ctx.strokeStyle = 'rgba(120,112,135,0.55)'; ctx.lineWidth = 5; ctx.stroke(); }
  // the great banner behind the dais
  const bx = Hh.banner[0], by = N - 9, sw = Math.sin(t * 1.1) * 2, top = H - 8, bot = 40;
  q8([L8(bx - 34, by, top), L8(bx + 34, by, top), L8(bx + 34 + sw, by, bot + 20), L8(bx + sw, by, bot), L8(bx - 34 + sw, by, bot + 20)], css(PURP.map(v => v * 0.9)), '#120820', 1);
  line([L8(bx - 38, by, top + 4), L8(bx + 38, by, top + 4)], css(SILV), 3);
  const em = L8(bx + sw * 0.5, by, top - 64); fir10(em[0], em[1], 12, css(SILV), css(SILVD));
  // the cut-away above the wall: earth and roots, then the street with the houses asleep (so you know where you are)
  const e0 = d[1], E = 70, s0 = e0 - E;
  ctx.fillStyle = '#2a1d14'; ctx.fillRect(a[0] - 300, s0, b[0] - a[0] + 600, E);
  for (let k = 0; k < 90; k++) { const x = a[0] - 300 + hash(k, 12) * (b[0] - a[0] + 600), y = s0 + hash(k, 13) * E, r = 2 + 6 * hash(k, 14); ell(x, y, r, r * 0.7); fs(`rgba(${60 + 30 * hash(k, 15)},${44 + 20 * hash(k, 15)},${30 + 12 * hash(k, 15)},1)`); }
  for (let k = 0; k < 26; k++) { const x = a[0] - 280 + hash(k, 16) * (b[0] - a[0] + 560), L = 30 + 60 * hash(k, 17); ctx.beginPath(); ctx.moveTo(x, s0 + 4); ctx.quadraticCurveTo(x + 14 * (hash(k, 18) - 0.5) * 2, s0 + L * 0.6, x + 24 * (hash(k, 19) - 0.5), s0 + L + (L > E - 4 ? 30 : 0)); ctx.strokeStyle = 'rgba(70,48,30,0.9)'; ctx.lineWidth = 1.6 + 1.6 * hash(k, 20); ctx.stroke(); }
  ctx.fillStyle = '#2d3a22'; ctx.fillRect(a[0] - 300, s0 - 8, b[0] - a[0] + 600, 9);                                                 // the grass line
  const sky = ctx.createLinearGradient(0, s0 - 170, 0, s0 - 8); sky.addColorStop(0, '#06070f'); sky.addColorStop(1, '#1a2040'); ctx.fillStyle = sky; ctx.fillRect(a[0] - 300, s0 - 170, b[0] - a[0] + 600, 162);
  for (let k = 0; k < 18; k++) { const x = a[0] - 260 + k * ((b[0] - a[0] + 520) / 17) + (hash(k, 21) - 0.5) * 20, hw = 12 + 8 * hash(k, 22), hh = 16 + 8 * hash(k, 23);   // sleeping houses in silhouette
    poly([[x - hw, s0 - 8], [x - hw, s0 - 8 - hh], [x, s0 - 8 - hh - hw * 0.9], [x + hw, s0 - 8 - hh], [x + hw, s0 - 8]]); fs('#0d1020', '#2a3050', 0.8);
    if (hash(k, 24) > 0.45) { ctx.fillStyle = 'rgba(255,200,110,0.85)'; ctx.fillRect(x - 3, s0 - 8 - hh * 0.55, 5, 5); } }
  const mn = [b[0] - 80, s0 - 120]; ell(mn[0], mn[1], 11, 11); fs('rgba(235,238,255,0.95)');
  // the ceiling dark over the hall edge
  const cl = ctx.createLinearGradient(0, e0, 0, e0 + 40); cl.addColorStop(0, 'rgba(0,0,0,0.75)'); cl.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = cl; ctx.fillRect(a[0], e0, b[0] - a[0], 40);
}
function drawDais10(t) {                                                              // Zemo's place: two steps, a plain iron seat, two purple braziers
  const Hh = D10.hall, X = Hh.x, y = Hh.y - Hh.n + 30;
  q8([L8(X - 80, y + 22, 0), L8(X + 80, y + 22, 0), L8(X + 80, y + 22, 8), L8(X - 80, y + 22, 8)], css(FLAG10.map(v => v * 1.1)), '#0a090d', 0.8); rect8(X - 80, y - 22, 160, 44, css(FLAG10.map(v => v * 1.15)));
  q8([L8(X - 58, y + 10, 8), L8(X + 58, y + 10, 8), L8(X + 58, y + 10, 16), L8(X - 58, y + 10, 16)], css(FLAG10.map(v => v * 1.25)), '#0a090d', 0.8); rect8(X - 58, y - 18, 116, 28, css(FLAG10.map(v => v * 1.3)));
  const sx = X, sy = y - 9; q8([L8(sx - 9, sy, 16), L8(sx + 9, sy, 16), L8(sx + 9, sy, 27), L8(sx - 9, sy, 27)], '#2a2733', '#0a090d', 0.8); q8([L8(sx - 9, sy - 5, 27), L8(sx + 9, sy - 5, 27), L8(sx + 8, sy - 5, 48), L8(sx - 8, sy - 5, 48)], '#34303f', '#0a090d', 0.8);
  for (const sd of [-1, 1]) { const x2 = X + sd * 52, y2 = y - 8; q8([L8(x2 - 6, y2, 20), L8(x2 + 6, y2, 20), L8(x2 + 4, y2, 50), L8(x2 - 4, y2, 50)], '#2a2630', '#0a090d', 0.8); const b = L8(x2, y2, 50); ell(b[0], b[1], 9, 3.4); fs('#2a2630'); ptorch(x2, y2, 52, t, sd * 4, true); }
}
function drawTable10(t) {                                                             // the war table: the map of the village (rings, river, walls) under four candles
  const [x, y] = D10.hall.table, W = 96, Dp = 46, H = 18;
  ell(x + 8, y + 10, W * 0.55, Dp * 0.45); fs('rgba(0,0,0,0.45)');
  for (const sd of [-1, 1]) for (const sd2 of [-1, 1]) q8([L8(x + sd * (W / 2 - 8) - 4, y + sd2 * (Dp / 2 - 6), 0), L8(x + sd * (W / 2 - 8) + 4, y + sd2 * (Dp / 2 - 6), 0), L8(x + sd * (W / 2 - 8) + 4, y + sd2 * (Dp / 2 - 6), H), L8(x + sd * (W / 2 - 8) - 4, y + sd2 * (Dp / 2 - 6), H)], '#2a2024');
  q8([L8(x - W / 2, y - Dp / 2, H), L8(x + W / 2, y - Dp / 2, H), L8(x + W / 2, y + Dp / 2, H), L8(x - W / 2, y + Dp / 2, H)], css([0.30, 0.20, 0.14]), '#120c08', 1.2);
  q8([L8(x - W / 2 + 10, y - Dp / 2 + 7, H), L8(x + W / 2 - 10, y - Dp / 2 + 7, H), L8(x + W / 2 - 10, y + Dp / 2 - 7, H), L8(x - W / 2 + 10, y + Dp / 2 - 7, H)], '#d9c9a0', '#8a7250', 0.8);
  const c = L8(x, y, H); for (const r of [6, 12, 18]) { ctx.beginPath(); ctx.ellipse(c[0], c[1], r, r * 0.62, 0, 0, 2 * PI); ctx.strokeStyle = 'rgba(80,60,40,0.9)'; ctx.lineWidth = 0.9; ctx.stroke(); }
  ctx.beginPath(); ctx.ellipse(c[0], c[1], 21, 21 * 0.62, 0, 0, 2 * PI); ctx.strokeStyle = 'rgba(70,50,36,1)'; ctx.lineWidth = 1.6; ctx.stroke();
  line([[c[0] - 40, c[1] + 9], [c[0] - 14, c[1] + 3], [c[0] + 14, c[1] - 4], [c[0] + 40, c[1] - 7]], 'rgba(60,100,150,0.9)', 1.2);
  for (let k = 0; k < 60; k++) { const a = hash(k, 31) * 2 * PI, r = 3 + 17 * Math.sqrt(hash(k, 32)); ctx.fillStyle = 'rgba(90,60,40,0.9)'; ctx.fillRect(c[0] + Math.cos(a) * r - 0.6, c[1] + Math.sin(a) * r * 0.62 - 0.6, 1.3, 1.3); }
  for (const [tx, ty] of D10.traps) { const q = [c[0] + tx * 0.08, c[1] + ty * 0.08 * 0.62]; ell(q[0], q[1], 1.5, 1.2); fs('rgba(150,70,255,1)'); }       // the three trapdoors marked in purple
  for (const [tx, ty] of [[-W / 2 + 18, -Dp / 2 + 12], [W / 2 - 18, -Dp / 2 + 12], [-W / 2 + 18, Dp / 2 - 12], [W / 2 - 18, Dp / 2 - 12]]) { const p = L8(x + tx, y + ty, H); rect8(p[0] - 1.4, p[1] - 7, 2.8, 7, '#e8e2c8'); const f = 1 + 0.2 * Math.sin(t * 12 + tx + ty); ell(p[0], p[1] - 9 * f, 1.4 * f, 2.6 * f); fs('rgba(255,210,120,0.95)'); addLight(x + tx, y + ty, H + 10, 26, [1, 0.8, 0.5], 0.5); }
}
function drawArmoury10(t) {                                                           // racks of swords, crossbows and purple shields along the west wall
  const [x, y] = D10.hall.armoury, H = 44;
  for (let row = 0; row < 3; row++) {
    const yy = y - 64 + row * 64;
    q8([L8(x - 36, yy, 0), L8(x + 36, yy, 0), L8(x + 36, yy, H), L8(x - 36, yy, H)], '#201c24', '#0a090d', 1);
    line([L8(x - 36, yy, 5), L8(x + 36, yy, 5)], '#3a3440', 2.2); line([L8(x - 36, yy, H - 5), L8(x + 36, yy, H - 5)], '#3a3440', 2.2);
    for (let k = 0; k < 7; k++) { const xx = x - 30 + k * 10; if (row === 0) { line([L8(xx, yy, 8), L8(xx, yy, H - 10)], css(SILV), 1.6); line([L8(xx - 3, yy, 16), L8(xx + 3, yy, 16)], css(GOLD10), 1.4); }
      else if (row === 1) { const p = L8(xx, yy, H / 2); ell(p[0], p[1], 4.4, 4.4); fs(css(PURP), css(SILV), 1); fir10(p[0], p[1], 1.3, css(SILV)); }
      else { line([L8(xx, yy, 10), L8(xx, yy, H - 12)], '#5a4630', 1.8); line([L8(xx - 5, yy, H - 16), L8(xx + 5, yy, H - 16)], css(SILV), 1.4); } }
  }
}
function drawForge10(t) {                                                             // a small forge: brick hearth, anvil, coals
  const [x, y] = D10.hall.forge, H = 32;
  q8([L8(x - 26, y + 13, 0), L8(x + 26, y + 13, 0), L8(x + 26, y + 13, H), L8(x - 26, y + 13, H)], '#3a2a24', '#120a08', 1); rect8(x - 26, y - 13, 52, 26, '#2e2420');
  const cl = L8(x, y + 3, H + 1), f = 0.8 + 0.2 * Math.sin(t * 9); ell(cl[0], cl[1], 14, 5); fs('#1a0c08'); ell(cl[0], cl[1], 10 * f, 3.6 * f); fs('rgba(255,110,30,0.95)'); ell(cl[0], cl[1], 7, 2.6); fs('rgba(255,230,160,0.95)');
  addLight(x, y, H, 80, [1, 0.5, 0.15], 0.8);
  const ax = x + 38, ay = y + 8; q8([L8(ax - 6, ay, 0), L8(ax + 6, ay, 0), L8(ax + 5, ay, 14), L8(ax - 5, ay, 14)], '#2a2228'); q8([L8(ax - 12, ay, 14), L8(ax + 14, ay, 14), L8(ax + 10, ay, 20), L8(ax - 8, ay, 20)], css(SILVD), '#0a090d', 0.8);
}
function drawLadder10(x, y, t, main) {                                               // a ladder up a square shaft to a trapdoor, moonlight falling down it
  const H = main ? LADDER_H : LADDER_H * 0.8, sh = main ? sv('shaft10', 1) : 0.5;
  if (sh > 0) { const b0 = L8(x - 22, y, 0), b1 = L8(x + 22, y, 0), t0 = L8(x - 16, y, H), t1 = L8(x + 16, y, H); const g = ctx.createLinearGradient(0, t0[1], 0, b0[1]); g.addColorStop(0, `rgba(180,200,255,${0.42 * sh})`); g.addColorStop(1, 'rgba(180,200,255,0)'); q8([b0, b1, t1, t0], null); ctx.fillStyle = g; ctx.fill();
    for (let k = 0; k < 14; k++) { const u = (hash(k, 41) + t * 0.03) % 1, p = L8(x + (hash(k, 42) - 0.5) * 30, y, H * u); ell(p[0], p[1], 0.8, 0.8); fs(`rgba(220,230,255,${0.6 * sh * (1 - u)})`); } }
  for (const sd of [-1, 1]) line([L8(x + sd * 7, y, 0), L8(x + sd * 7, y, H)], '#5a4630', 2.4);
  for (let z = 10; z < H; z += 14) line([L8(x - 7, y, z), L8(x + 7, y, z)], '#6a5438', 1.8);
  const tp = L8(x, y, H); rrect(tp[0] - 14, tp[1] - 6, 28, 8, 2); fs(sv('hatch10', 0) > 0.5 ? '#07060a' : css([0.42, 0.30, 0.18]), '#1a1208', 1);   // the hatch at the top (open or shut)
  if (main && sh > 0) addLight(x, y, 10, 70, [0.6, 0.7, 1], 0.5 * sh);
}
// ---------------------------------------------------------------- units: the purple guard, the three names, the elf
function unit10(kind, x, y, t, i, extra) {
  const ph = hash(i, 51) * 6.28, bob = Math.abs(Math.sin(t * 8 + ph)) * (extra.moving ? 1.5 : 0.2), rot = extra.rot ?? 0, fx_ = Math.cos(rot), fy = Math.sin(rot);
  const z = extra.z || 0, k = extra.k || 1;
  const B = (dx, dy, h) => P(x + dx, y + dy, h * k + z), sh = () => { if (z < 1) { ell(x + 1.5, y + 1.5, 4.6 * k, 3 * k); fs('rgba(0,0,0,0.45)'); } };
  if (kind === 'pguard') {                                                             // a guard of the Purple Guard: purple cowl and cape, silver breastplate, short spear
    if (z < -0.5) { const p0 = P(x, y, 0); ctx.save(); ctx.beginPath(); ctx.rect(p0[0] - 40, p0[1] - 400, 80, 400 - 1); ctx.clip(); }
    sh(); const b = B(0, 0, 0), s = B(0, 0, 10 + bob), hd = B(0, 0, 13 + bob);
    poly([[b[0] - 4.4 * k, b[1]], [b[0] + 4.4 * k, b[1]], [s[0] + 2.6 * k, s[1]], [s[0] - 2.6 * k, s[1]]]); fs(css(PURP.map(v => v * 0.8)), css(PURPL), 0.7);
    const ch = B(0, 0, 7 + bob); ell(ch[0], ch[1], 2.4 * k, 2.6 * k); fs(css(SILV), css(SILVD), 0.5);
    ell(hd[0], hd[1], 2.8 * k, 3 * k); fs(css(PURP), css(PURPD), 0.6); ell(hd[0], hd[1] + 0.6 * k, 1.8 * k, 1.1 * k); fs(css([0.03, 0.02, 0.05]));
    if (extra.spear !== false) { const g0 = B(3.2, 0, 0), g1 = B(3.2, 0, 19 + bob); line([g0, g1], '#4a3a2a', 0.9); poly([[g1[0] - 1.2, g1[1] + 1], [g1[0] + 1.2, g1[1] + 1], [g1[0], g1[1] - 3.5]]); fs(css(SILV)); }
    if (extra.torch && (!extra.fewTorches || i % 3 === 0)) { const tp = B(-3.2, 0, 15 + bob); line([B(-3.2, 0, 5), tp], '#3a2a1a', 0.9); const f = 1 + 0.2 * Math.sin(t * 12 + ph); ell(tp[0], tp[1] - 2 * f, 1.6 * f, 2.8 * f); fs('rgba(150,70,255,0.95)'); ell(tp[0], tp[1] - 1.8, 0.8, 1.4); fs('rgba(235,215,255,1)'); addLight(x - 3, y, 15, 24, [0.62, 0.36, 1], 0.5); }
    if (z < -0.5) ctx.restore();
    return true;
  }
  if (kind === 'zemo') {                                                               // Zemo: taller, silver helm with a purple plume, long purple cape with the silver fir, long sword
    const K = 1.3; sh();
    const b = B(0, 0, 0), s = B(0, 0, 12 * K + bob), hd = B(0, 0, 15 * K + bob);
    poly([[b[0] - 5.4 * K, b[1] + 1], [b[0] + 5.4 * K, b[1] + 1], [s[0] + 2.8 * K, s[1]], [s[0] - 2.8 * K, s[1]]]); fs(css(PURP), css(PURPD), 0.8);
    fir10(b[0], b[1] - 6 * K, 1.5 * K, css(SILV));
    const ch = B(0, 0, 8 * K + bob); ell(ch[0], ch[1], 3.2 * K, 3.2 * K); fs(css(SILV), css(SILVD), 0.6); ell(ch[0], ch[1], 1.2 * K); fs(css(PURPL));
    ell(hd[0], hd[1], 3.2 * K, 3.4 * K); fs(css(SILV), css(SILVD), 0.6); rect8(hd[0] - 2.6 * K, hd[1] - 0.2 * K, 5.2 * K, 1.3 * K, '#0b0810');
    line([[hd[0], hd[1] - 3 * K], [hd[0] - 1.5 * K, hd[1] - 9 * K], [hd[0] - 4 * K, hd[1] - 11 * K]], css(PURPL), 2.2);                                 // the plume
    const up = extra.sword === 'up'; const g0 = B(4.5 * K, 0, 8 * K + bob), g1 = up ? B(5.5 * K, 0, 30 * K + bob) : B(7 * K, 0, 1); line([g0, g1], css([0.95, 0.96, 1]), 1.6); line([B(2.5 * K, 0, 8.5 * K + bob), B(6.5 * K, 0, 7.5 * K + bob)], css(GOLD10), 1.6);
    if (up) addLight(x + 5, y, 30, 26, [0.8, 0.8, 1], 0.5);
    return true;
  }
  if (kind === 'jscoredd') {                                                           // Jscoredd: horned helmet, a great two-handed sword over the shoulder, purple tabard
    const K = 1.3; sh();
    const b = B(0, 0, 0), s = B(0, 0, 12 * K + bob), hd = B(0, 0, 15 * K + bob);
    poly([[b[0] - 5.6 * K, b[1] + 1], [b[0] + 5.6 * K, b[1] + 1], [s[0] + 3.2 * K, s[1]], [s[0] - 3.2 * K, s[1]]]); fs(css([0.30, 0.28, 0.34]), css([0.12, 0.1, 0.14]), 0.8);
    rect8(b[0] - 2 * K, s[1], 4 * K, b[1] - s[1], css(PURP)); fir10(b[0], b[1] - 5 * K, 1.3 * K, css(SILV));
    ell(hd[0], hd[1], 3.4 * K, 3.4 * K); fs(css([0.55, 0.56, 0.62]), css([0.2, 0.2, 0.24]), 0.7); rect8(hd[0] - 2.8 * K, hd[1] - 0.2 * K, 5.6 * K, 1.4 * K, '#0b0810');
    for (const sd of [-1, 1]) { ctx.beginPath(); ctx.moveTo(hd[0] + sd * 2.6 * K, hd[1] - 1.5 * K); ctx.quadraticCurveTo(hd[0] + sd * 7 * K, hd[1] - 4 * K, hd[0] + sd * 5.5 * K, hd[1] - 10 * K); ctx.quadraticCurveTo(hd[0] + sd * 4.5 * K, hd[1] - 5 * K, hd[0] + sd * 1.8 * K, hd[1] - 3 * K); ctx.closePath(); fs(css([0.90, 0.86, 0.74]), css([0.4, 0.36, 0.28]), 0.7); }   // the horns
    const g0 = B(3 * K, 1, 9 * K + bob), g1 = B(-6 * K, -2, 34 * K + bob); line([g0, g1], css([0.92, 0.93, 0.98]), 3.2); line([g0, g1], css([0.55, 0.56, 0.62]), 1); line([B(1.5 * K, 1, 8 * K + bob), B(4.5 * K, 1, 10 * K + bob)], css(GOLD10), 2);   // the great sword
    return true;
  }
  if (kind === 'helgikort') {                                                          // Helgikort: golden armour head to toe, purple cape, round golden shield
    const K = 1.25; sh();
    const b = B(0, 0, 0), s = B(0, 0, 12 * K + bob), hd = B(0, 0, 15 * K + bob);
    poly([[b[0] - 5 * K, b[1] + 1], [b[0] + 5 * K, b[1] + 1], [s[0] + 2.6 * K, s[1]], [s[0] - 2.6 * K, s[1]]]); fs(css(PURP), css(PURPD), 0.8);
    const ch = B(0, 0, 7.5 * K + bob); ell(ch[0], ch[1], 3.6 * K, 4 * K); fs(css(GOLD10), css([0.5, 0.36, 0.1]), 0.7); line([[ch[0] - 1.5 * K, ch[1] - 2 * K], [ch[0] - 0.5 * K, ch[1] + 2 * K]], 'rgba(255,245,200,0.8)', 0.8);
    ell(hd[0], hd[1], 3.1 * K, 3.3 * K); fs(css(GOLD10), css([0.5, 0.36, 0.1]), 0.7); rect8(hd[0] - 2.4 * K, hd[1] - 0.2 * K, 4.8 * K, 1.2 * K, '#0b0810'); line([[hd[0], hd[1] - 3.2 * K], [hd[0], hd[1] - 6 * K]], css(GOLD10), 1.8);
    const shl = B(-4.5 * K, 1, 7 * K + bob); ell(shl[0], shl[1], 4.4 * K, 4.6 * K); fs(css(GOLD10), css([0.5, 0.36, 0.1]), 0.9); fir10(shl[0], shl[1], 1.4 * K, css(PURP));
    addLight(x, y, 8, 22, [1, 0.8, 0.4], 0.35);
    return true;
  }
  if (kind === 'elf') {                                                                // the elf: dark cloak lined pale green; extra.hood 1 up .. 0 fallen; long blond hair, very light skin, pointed ears, green eyes
    const K = 1.15, hood = clamp(extra.hood ?? 1), kneel = extra.kneel || 0; sh();
    const SKIN = css([0.98, 0.93, 0.86]), SKIND = css([0.80, 0.68, 0.58]), HAIR = css([0.96, 0.84, 0.50]), HAIRD = css([0.78, 0.60, 0.26]), HAIRL = css([1.0, 0.95, 0.72]);
    const hb = -4 * K * kneel, b = B(0, 0, 0), s = B(0, 0, 11 * K + bob + hb), hd = B(0, 0, 14 * K + bob + hb);
    poly([[b[0] - 4.6 * K, b[1] + 1], [b[0] + 4.6 * K, b[1] + 1], [s[0] + 2.4 * K, s[1]], [s[0] - 2.4 * K, s[1]]]); fs(css([0.10, 0.12, 0.15]), css([0.36, 0.48, 0.44]), 0.7);
    poly([[b[0] - 1.6 * K, b[1]], [b[0] + 1.6 * K, b[1]], [s[0] + 1.2 * K, s[1] + 1.5 * K], [s[0] - 1.2 * K, s[1] + 1.5 * K]]); fs(css([0.42, 0.62, 0.50]));   // the pale-green lining
    const em = B(0, 0, 9.5 * K + bob + hb); ell(em[0], em[1], 0.9 * K, 0.9 * K); fs(css(SILV));                                                                      // a small silver clasp
    const fall = 1 - hood;
    // hair behind the head: long, over the shoulders (shows as the hood comes off)
    if (fall > 0.05) { ctx.save(); ctx.globalAlpha = Math.min(1, fall * 1.6);
      poly([[hd[0] - 3.4 * K, hd[1] - 1.5 * K], [hd[0] + 3.4 * K, hd[1] - 1.5 * K], [hd[0] + 4.2 * K, hd[1] + 7 * K], [hd[0] + 2.2 * K, hd[1] + 8 * K], [hd[0], hd[1] + 4 * K], [hd[0] - 2.2 * K, hd[1] + 8 * K], [hd[0] - 4.2 * K, hd[1] + 7 * K]]); fs(HAIR, HAIRD, 0.5); ctx.restore(); }
    // the face
    poly([[hd[0] - 2.6 * K, hd[1] - 1.6 * K], [hd[0] + 2.6 * K, hd[1] - 1.6 * K], [hd[0] + 2.4 * K, hd[1] + 1.2 * K], [hd[0], hd[1] + 3.3 * K], [hd[0] - 2.4 * K, hd[1] + 1.2 * K]]); fs(SKIN, SKIND, 0.45);
    for (const sd of [-1, 1]) { poly([[hd[0] + sd * 2.3 * K, hd[1] - 0.4 * K], [hd[0] + sd * 5.4 * K, hd[1] - 2.6 * K], [hd[0] + sd * 2.6 * K, hd[1] + 0.9 * K]]); fs(SKIN, SKIND, 0.45); }   // pointed ears
    for (const sd of [-1, 1]) { ell(hd[0] + sd * 1.05 * K, hd[1] + 0.1 * K, 0.62 * K, 0.5 * K); fs('rgba(255,255,255,1)'); ell(hd[0] + sd * 1.05 * K, hd[1] + 0.15 * K, 0.38 * K, 0.4 * K); fs('rgba(60,200,130,1)'); ell(hd[0] + sd * 1.05 * K, hd[1] + 0.15 * K, 0.16 * K, 0.18 * K); fs('#0a1410'); }
    for (const sd of [-1, 1]) line([[hd[0] + sd * 0.5 * K, hd[1] - 0.55 * K], [hd[0] + sd * 1.7 * K, hd[1] - 0.85 * K]], HAIRD, 0.35 * K);                                  // brows
    line([[hd[0] - 0.55 * K, hd[1] + 1.9 * K], [hd[0], hd[1] + 2.15 * K], [hd[0] + 0.55 * K, hd[1] + 1.9 * K]], 'rgba(200,110,120,0.9)', 0.4 * K);                          // mouth
    // hair over the forehead and a thin silver circlet (only when the hood is off)
    if (fall > 0.05) { ctx.save(); ctx.globalAlpha = Math.min(1, fall * 1.6);
      ell(hd[0], hd[1] - 2.0 * K, 3.1 * K, 1.5 * K); fs(HAIR); poly([[hd[0] - 3.0 * K, hd[1] - 1.8 * K], [hd[0] - 0.4 * K, hd[1] - 1.0 * K], [hd[0] + 1.2 * K, hd[1] - 2.6 * K], [hd[0] + 3.0 * K, hd[1] - 1.8 * K], [hd[0] + 3.0 * K, hd[1] - 2.6 * K], [hd[0], hd[1] - 3.6 * K], [hd[0] - 3.0 * K, hd[1] - 2.6 * K]]); fs(HAIR, HAIRD, 0.4);
      line([[hd[0] - 1.6 * K, hd[1] - 2.9 * K], [hd[0] + 0.6 * K, hd[1] - 3.1 * K]], HAIRL, 0.5 * K);
      line([[hd[0] - 2.8 * K, hd[1] - 1.4 * K], [hd[0], hd[1] - 2.2 * K], [hd[0] + 2.8 * K, hd[1] - 1.4 * K]], css(SILV), 0.45 * K); ell(hd[0], hd[1] - 2.2 * K, 0.45 * K, 0.45 * K); fs('rgba(120,240,170,1)'); ctx.restore(); }
    if (hood > 0.02) {                                                                 // the hood: slides back and down as it falls
      const cy = hd[1] - 0.5 * K + fall * 7 * K, cx = hd[0] - fall * 1.5 * K;
      ctx.save(); ctx.globalAlpha = 0.6 + 0.4 * hood; poly([[cx - 4 * K, cy + 3.5 * K], [cx - 3.6 * K, cy - 2 * K], [cx, cy - 4.5 * K + fall * 2], [cx + 3.6 * K, cy - 2 * K], [cx + 4 * K, cy + 3.5 * K]]); fs(css([0.10, 0.12, 0.15]), css([0.36, 0.48, 0.44]), 0.6);
      if (hood > 0.6) { ell(cx, cy + 0.9 * K, 2.1 * K, 1.6 * K); fs(`rgba(1,1,2,${(hood - 0.6) / 0.4})`); } ctx.restore();
    }
    if (hood < 0.6) addLight(x, y, 14, 30, [0.7, 0.9, 0.8], 0.45 * (0.6 - hood) / 0.6);
    return true;
  }
  return false;
}
// ---------------------------------------------------------------- the runner on the roofs (ST.roof10 = {u}) : the spy's dark shape leaping from roof to roof towards the square
function roofPos10(u) {
  const Cc = D10.chase, n = Cc.length - 1, s = clamp(u) * n, i = Math.min(n - 1, Math.floor(s)), v = s - i;
  const a = Cc[i], b = Cc[i + 1], leap = Math.sin(PI * v);
  return [lerp(a[0], b[0], v), lerp(a[1], b[1], v), 30 + 14 * leap, Math.atan2(b[1] - a[1], b[0] - a[0]), v];
}
function drawRoofRunner10(t) {
  const [x, y, h, rot, v] = roofPos10(ST.roof10u), al = sv('roof10a', 1); if (al <= 0) return;
  ctx.save(); ctx.globalAlpha = al;
  const pool = P(x, y, 30); const pg = ctx.createRadialGradient(pool[0], pool[1], 0, pool[0], pool[1], 16); pg.addColorStop(0, `rgba(190,205,255,${0.35 * al})`); pg.addColorStop(1, 'rgba(190,205,255,0)'); ctx.fillStyle = pg; ctx.fillRect(pool[0] - 16, pool[1] - 16, 32, 32);   // a pool of moonlight follows the runner
  const b = P(x, y, h), SK = 1.15; ctx.translate(b[0], b[1]); ctx.scale(SK, SK); ctx.translate(-b[0], -b[1]);
  const lean = 2.5 * Math.cos(rot), stretch = 1 + 0.4 * Math.sin(PI * v);
  poly([[b[0] - 3.8, b[1]], [b[0] + 3.8, b[1]], [b[0] + 2.2 + lean, b[1] - 9.5 * stretch], [b[0] - 2.2 + lean, b[1] - 9.5 * stretch]]); fs(css([0.13, 0.14, 0.19]), css([0.55, 0.62, 0.8]), 0.8);
  const hd = [b[0] + lean, b[1] - 11.5 * stretch]; ell(hd[0], hd[1], 3, 3.2); fs(css([0.12, 0.13, 0.18]), css([0.55, 0.62, 0.8]), 0.8); ell(hd[0], hd[1] + 0.8, 1.8, 1.5); fs('#010102');
  const tail = [b[0] - 6 * Math.cos(rot) - 2, b[1] - 6 * stretch]; line([[b[0] - 2.2 + lean, b[1] - 8 * stretch], tail, [tail[0] - 3, tail[1] + 3]], css([0.12, 0.13, 0.17]), 1.8);   // the cloak flying
  ctx.restore();
  addLight(x, y, h + 8, 30, [0.6, 0.7, 1], 0.7 * al);
  if (h < 31) { const p = P(x, y, 30); dustAt(p[0], p[1], 6, 0.5, (x * 7) | 0); }
}
