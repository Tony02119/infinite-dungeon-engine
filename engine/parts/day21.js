// =================================================================== Day 21 additions (19 Nov 2026)
// THE ICE SPIRIT (top comment, @mattteyoooo, "day 4 of asking"): at the south edge of the Forest of Ice, beyond the dragon's valley, a spirit of ice
// wakes under a frozen lake. Near it, a hidden village of ice huts, crystal mines and soldiers made of frost. The spirit walks to the north gate of the
// Second Wall and makes a contract: a blessing for every soldier on the wall (blue arrows, frost on the armour).
// ST keys: built21 · lake21 (0..1 the cracks in the frozen lake glow) · isx21 isy21 isz21 (the spirit: where, and how high he floats; isx21 absent = not drawn)
//          isk21 (size, default 1) · iswake21 (0..1 eyes open) · isrise21 (0..1 he rises out of the ice) · isbless21 (0..1 arms raised, blessing light)
//          beam21 (0..1 light from the spirit to each archer) · bless21 (0..1 frost aura on the archers of the north wall) · vil21 (0..1 the village lights)
//          watch21 (0..1 the eyes far in the north at night) · snow21 (0..1 snowfall round the spirit)
let D21 = null;
const ICE = '170,225,255', ICEW = '225,245,255';
function day21Data() {
  if (!D21) return;
  const d20 = C3.day20_count || 0;
  for (const h of H3) if (d20 && h.n - 5000 >= d20) { h.day = 21; h.k21 = h.n - 5000 - d20; }
  if (D16) D16.clear = (D16.clear || []).concat(D21.clear || []);
}
// ---------------------------------------------------------------- the frozen lake where he slept
function drawGround21(t, box) {
  if (!D21) return; const [lx, ly] = D21.lake, g = clamp(sv('lake21', 0));
  if (inBox(lx, ly, box, 700)) {
    ell(lx, ly + 8, 430, 250); fs('rgba(120,150,175,0.6)');
    const lg = ctx.createRadialGradient(lx - 80, ly - 50, 20, lx, ly, 430); lg.addColorStop(0, 'rgba(225,245,255,1)'); lg.addColorStop(0.6, 'rgba(160,210,235,1)'); lg.addColorStop(1, 'rgba(110,165,200,1)');
    ctx.fillStyle = lg; ctx.beginPath(); ctx.ellipse(lx, ly, 420, 240, 0, 0, 2 * PI); ctx.fill(); ctx.strokeStyle = 'rgba(250,253,255,0.95)'; ctx.lineWidth = 5; ctx.stroke();
    for (let k = 0; k < 9; k++) { const a = hash(k, 2101) * 6.28, r = 60 + 200 * hash(k, 2102); ell(lx + Math.cos(a) * r, ly + Math.sin(a) * r * 0.55, 40 + 50 * hash(k, 2103), 6 + 6 * hash(k, 2104)); fs('rgba(255,255,255,0.35)'); }   // wind-polished streaks
    for (let k = 0; k < 14; k++) { const a = k / 14 * 6.28 + hash(k, 2105) * 0.3, pts = [[lx, ly]]; let x = lx, y = ly;                                                                                              // cracks running out from the centre
      for (let j = 0; j < 5; j++) { const r = (35 + 45 * hash(k * 7 + j, 2106)); x += Math.cos(a + (hash(k * 7 + j, 2107) - 0.5) * 0.9) * r; y += Math.sin(a + (hash(k * 7 + j, 2108) - 0.5) * 0.9) * r * 0.57; pts.push([x, y]); if (Math.hypot((x - lx) / 420, (y - ly) / 240) > 0.92) break; }
      line(pts, 'rgba(70,110,140,0.75)', 2.2);
      if (g > 0.02) { line(pts, `rgba(120,220,255,${0.45 * g})`, 7); line(pts, `rgba(${ICEW},${0.95 * g})`, 2.2); } }
    if (g > 0.02) { glow16([lx, ly], 260 * g, '140,220,255', 0.55 * g); glow16([lx, ly], 70, ICEW, 0.8 * g); addLightP([lx, ly], 500, [0.6, 0.85, 1], 1.3 * g); }
  }
  const [vx, vy] = D21.village;
  if (inBox(vx, vy, box, 800)) { ell(vx, vy + 40, 520, 330); fs('rgba(240,248,255,0.85)'); ell(vx, vy + 40, 360, 220); fs('rgba(250,253,255,0.9)');
    const paths = [[[vx - 180, vy - 60], [vx, vy + 60], [vx + 200, vy - 20]], [[vx, vy + 60], [vx, vy + 300]], [[vx, vy + 60], [vx - 430, vy - 180]], [[vx + 200, vy - 20], [vx + 420, vy - 140]], [[vx, vy + 60], [vx + 150, vy - 300]]];
    for (const p of paths) line(p, 'rgba(170,195,215,0.7)', 16);
    for (let k = 0; k < 24; k++) { const a = hash(k, 2111) * 6.28, r = 380 + 120 * hash(k, 2112), px = vx + Math.cos(a) * r, py = vy + 40 + Math.sin(a) * r * 0.62; poly([[px - 3, py], [px + 3, py], [px, py - 30]]); fs('rgba(210,240,255,0.95)', 'rgba(80,140,180,0.8)', 1); }   // a ring of ice spikes round the village
  }
}
// ---------------------------------------------------------------- the village: ice huts and crystal mines
function hut21(x, y, k, t) {
  const R = 30 + 6 * hash(k, 2121), lit = clamp(sv('vil21', 1)), f = 0.85 + 0.15 * Math.sin(t * 3 + k);
  ell(x + 6, y + 6, R * 1.15, R * 0.55); fs('rgba(40,70,100,0.3)');
  const b = P(x, y, 0); ctx.beginPath(); ctx.ellipse(b[0], b[1], R, R * 1.05, 0, PI, 2 * PI); ctx.closePath();
  const gr = ctx.createLinearGradient(b[0] - R, b[1] - R, b[0] + R, b[1]); gr.addColorStop(0, 'rgba(250,253,255,1)'); gr.addColorStop(1, 'rgba(160,205,230,1)'); ctx.fillStyle = gr; ctx.fill(); ctx.strokeStyle = 'rgba(70,120,160,0.9)'; ctx.lineWidth = 1.4; ctx.stroke();
  for (let r = 1; r <= 3; r++) { const yy = b[1] - R * 1.05 * r / 4; const hw = R * Math.sqrt(1 - (r / 4) ** 2); line([[b[0] - hw, yy], [b[0] + hw, yy]], 'rgba(110,160,195,0.6)', 1); for (let j = -2; j <= 2; j++) line([[b[0] + j * hw * 0.4 + (r % 2) * hw * 0.2, yy], [b[0] + j * hw * 0.4 + (r % 2) * hw * 0.2, yy + R * 0.26]], 'rgba(110,160,195,0.45)', 0.8); }
  ctx.beginPath(); ctx.ellipse(b[0], b[1], R * 0.32, R * 0.48, 0, PI, 2 * PI); ctx.closePath(); fs(`rgba(${lit > 0.3 ? '120,210,255' : '40,70,95'},1)`, 'rgba(50,90,120,0.9)', 1);
  if (lit > 0.02) { glow16([b[0], b[1] - R * 0.2], R * 1.3, '120,210,255', 0.5 * lit * f); addLightP([b[0], b[1] - R * 0.2], 120, [0.55, 0.85, 1], 0.9 * lit * f); }
  for (let j = 0; j < 6; j++) { const u = (j + 0.5) / 6, ix = b[0] - R + 2 * R * u, iy = b[1] - Math.sqrt(Math.max(0, 1 - (2 * u - 1) ** 2)) * R * 1.05 * 0.15; poly([[ix - 2, iy], [ix + 2, iy], [ix, iy + 6 + 5 * hash(k * 9 + j, 2122)]]); fs('rgba(235,250,255,0.95)'); }
}
function mine21(x, y, k, t) {                                                             // a mine: a rock mound with a dark mouth and crystals growing out of it, a cart of crystals
  rock16(x, y - 30, 120, 70, 2130 + k, [0.62, 0.68, 0.76], 1.2); rock16(x - 70, y - 10, 60, 40, 2131 + k, [0.54, 0.60, 0.70], 1);
  ell(x - 70, y - 60, 125, 32); fs('rgba(250,253,255,0.95)');                                                             // snow on top
  ctx.beginPath(); ctx.ellipse(x, y - 4, 34, 40, 0, PI, 2 * PI); ctx.closePath(); fs('#121a24', 'rgba(60,70,90,1)', 2);
  line([[x - 34, y - 4], [x - 30, y - 44], [x + 30, y - 44], [x + 34, y - 4]], '#5a4028', 5);
  const CR = [['120,230,255', '210,250,255'], ['190,140,255', '235,215,255'], ['120,230,255', '210,250,255']];
  for (let j = 0; j < 7; j++) { const cx = x - 110 + 220 * hash(k * 13 + j, 2132), cy = y - 30 - 50 * hash(k * 13 + j, 2133), h = 26 + 30 * hash(k * 13 + j, 2134), w = 7 + 5 * hash(k * 13 + j, 2135), a = (hash(k * 13 + j, 2136) - 0.5) * 0.7, c = CR[j % 3];
    const tip = [cx + Math.sin(a) * h, cy - Math.cos(a) * h]; poly([[cx - w, cy], [tip[0] - w * 0.4, tip[1] + w], tip, [tip[0] + w * 0.4, tip[1] + w], [cx + w, cy]]); fs(`rgba(${c[0]},0.95)`, `rgba(${c[1]},1)`, 1);
    line([[cx, cy], tip], `rgba(${c[1]},0.9)`, 1.2); glow16([cx, cy - h * 0.5], h * 0.9, c[0], 0.35); }
  const cx = x + 70, cy = y + 20; poly([[cx - 22, cy - 18], [cx + 22, cy - 18], [cx + 18, cy], [cx - 18, cy]]); fs('#6a4a2c', '#2a1a0c', 1); ell(cx - 12, cy + 2, 5, 5); fs('#2a2a2a'); ell(cx + 12, cy + 2, 5, 5); fs('#2a2a2a');
  for (let j = 0; j < 5; j++) { const px = cx - 15 + 7.5 * j; poly([[px - 4, cy - 18], [px, cy - 30 - 4 * hash(j, k + 2137)], [px + 4, cy - 18]]); fs(`rgba(${CR[j % 2][0]},1)`, `rgba(${CR[j % 2][1]},1)`, 0.6); }
}
// ---------------------------------------------------------------- soldiers made of frost
function frost21(x, y, t, i, e) {
  const K = e.k || 1.6, f = face16(e), bob = 0.25 * Math.sin(t * 2 + i), mv = e.moving ? Math.abs(Math.sin(t * 6 + i)) : 0, Q = F16(x, y, K, f, e.z || 0), bl = clamp(e.glow ?? 1);
  ell(x + 1, y + 1, 4.4 * K, 2.4 * K); fs('rgba(30,60,90,0.35)');
  const B = 'rgba(200,235,255,0.92)', BD = 'rgba(120,180,220,0.95)', ED = 'rgba(40,80,120,0.95)';
  for (const sd of [-1, 1]) poly([Q(sd * 1.6 - 0.8, 0), Q(sd * 1.6 + 0.8, 0), Q(sd * 1.2 + 0.8, 6 + bob), Q(sd * 1.2 - 0.8, 6 + bob)]), fs(BD, ED, 0.4 * K);                // legs
  poly([Q(-3, 6 + bob), Q(3, 6 + bob), Q(3.6, 13 + bob), Q(-3.6, 13 + bob)]); fs(B, ED, 0.5 * K);                                                                              // the body, faceted
  line([Q(0, 6.5 + bob), Q(0, 12.6 + bob)], 'rgba(255,255,255,0.8)', 0.4 * K); line([Q(-3.2, 9.5 + bob), Q(3.2, 10.5 + bob)], 'rgba(120,180,220,0.8)', 0.4 * K);
  for (const sd of [-1, 1]) { poly([Q(sd * 3, 13.6 + bob), Q(sd * 5.2, 12.6 + bob), Q(sd * 4.6, 10.4 + bob), Q(sd * 2.8, 11.2 + bob)]); fs(BD, ED, 0.4 * K); }                     // shoulder plates
  const hd = Q(0.2, 15.6 + bob); poly([[hd[0] - 2.4 * K, hd[1] + 2 * K], [hd[0] + 2.4 * K, hd[1] + 2 * K], [hd[0] + 2.2 * K, hd[1] - 1.8 * K], [hd[0], hd[1] - 2.8 * K], [hd[0] - 2.2 * K, hd[1] - 1.8 * K]]); fs(B, ED, 0.5 * K);   // helm
  for (let j = -1; j <= 1; j++) { poly([[hd[0] + j * 1.2 * K - 0.5 * K, hd[1] - 2 * K], [hd[0] + j * 1.6 * K, hd[1] - (4.6 - Math.abs(j)) * K], [hd[0] + j * 1.2 * K + 0.5 * K, hd[1] - 2 * K]]); fs('rgba(235,250,255,1)', ED, 0.3 * K); }   // crest of ice
  line([[hd[0] - 1.6 * K + f * 0.6 * K, hd[1] + 0.2 * K], [hd[0] + 1.6 * K + f * 0.6 * K, hd[1] + 0.2 * K]], `rgba(140,230,255,${0.6 + 0.4 * bl})`, 0.7 * K);                    // the eye slit glows
  glow16([hd[0] + f * 0.6 * K, hd[1]], 4 * K, '140,230,255', 0.4 * bl);
  const sp0 = Q(4.4, 1), sp1 = Q(4.4 + mv * 0.4, 26 + bob); line([sp0, sp1], 'rgba(150,200,230,1)', 0.7 * K); poly([[sp1[0] - 1 * K, sp1[1] + 1.4 * K], [sp1[0], sp1[1] - 3.2 * K], [sp1[0] + 1 * K, sp1[1] + 1.4 * K]]); fs('rgba(230,250,255,1)', ED, 0.3 * K); glow16(sp1, 4 * K, ICE, 0.5 * bl);
  const sh = Q(-3.6, 9.6 + bob); ell(sh[0], sh[1], 2.6 * K, 3.6 * K); fs('rgba(170,215,240,0.95)', ED, 0.5 * K); poly([[sh[0], sh[1] - 2.4 * K], [sh[0] + 1 * K, sh[1]], [sh[0], sh[1] + 2.4 * K], [sh[0] - 1 * K, sh[1]]]); fs('rgba(255,255,255,0.9)');
  return true;
}
function unit21(kind, x, y, t, i, extra) { extra = extra || {}; i = Math.abs(Math.round(i)); if (kind === 'frost') return frost21(x, y, t, i, extra); return false; }
// ---------------------------------------------------------------- the Ice Spirit
function spirit21(t) {
  const x = sv('isx21', 0), y = sv('isy21', 0), z = sv('isz21', 20) + 4 * Math.sin(t * 1.3), K = 4.2 * sv('isk21', 1), rise = clamp(sv('isrise21', 1)), wake = clamp(sv('iswake21', 1)), bl = clamp(sv('isbless21', 0));
  if (rise <= 0.01) return;
  const Q = (dx, up) => [x + dx * K, y - z * 0.7 - up * K * rise - (1 - rise) * 0], A = 0.35 + 0.65 * rise;
  ctx.save(); ctx.globalAlpha = A;
  ell(x, y + 4, 14 * K, 4.5 * K); fs(`rgba(60,110,150,${0.35 * rise})`); glow16([x, y], 30 * K, '140,220,255', 0.25 * rise);
  // the long trailing robe of mist and ice, tapering to wisps (no legs: he floats)
  const sw = Math.sin(t * 1.4), hem = [];
  for (let k = 0; k <= 8; k++) { const u = k / 8; hem.push(Q(-7.5 + 15 * u + Math.sin(t * 2 + k) * 0.8, -1 + 2.8 * Math.sin(u * PI * 4 + t * 2.5))); }
  ctx.beginPath(); const s0 = Q(-3.4, 15), s1 = Q(3.4, 15); ctx.moveTo(s0[0], s0[1]); ctx.quadraticCurveTo(Q(-6.5 + sw * 0.4, 8)[0], Q(0, 8)[1], hem[0][0], hem[0][1]); for (const p of hem) ctx.lineTo(p[0], p[1]); ctx.quadraticCurveTo(Q(6.5 + sw * 0.4, 8)[0], Q(0, 8)[1], s1[0], s1[1]); ctx.closePath();
  const rg = ctx.createLinearGradient(0, Q(0, 16)[1], 0, Q(0, -2)[1]); rg.addColorStop(0, 'rgba(235,248,255,0.98)'); rg.addColorStop(0.55, 'rgba(160,215,245,0.85)'); rg.addColorStop(1, 'rgba(120,190,235,0.15)'); ctx.fillStyle = rg; ctx.fill(); ctx.strokeStyle = 'rgba(70,130,180,0.7)'; ctx.lineWidth = 0.35 * K; ctx.stroke();
  for (let k = 0; k < 5; k++) { const u = (k + 1) / 6; line([Q(-3 + 6 * u, 14), Q(-6.5 + 13 * u + sw * 0.5, 1)], 'rgba(255,255,255,0.45)', 0.25 * K); }                         // folds
  // the chest: faceted crystal plates
  poly([Q(-3.6, 15), Q(3.6, 15), Q(4.2, 21), Q(0, 22.4), Q(-4.2, 21)]); fs('rgba(205,238,255,0.97)', 'rgba(60,120,170,0.9)', 0.35 * K);
  poly([Q(0, 22), Q(-3.6, 20.6), Q(-2.6, 16), Q(0, 15.4)]); fs('rgba(240,252,255,0.9)'); line([Q(0, 22), Q(0, 15.4)], 'rgba(90,150,200,0.7)', 0.2 * K);
  const core = Q(0, 18.6), pf = 0.8 + 0.2 * Math.sin(t * 3); poly([[core[0], core[1] - 1.4 * K], [core[0] + 0.9 * K, core[1]], [core[0], core[1] + 1.4 * K], [core[0] - 0.9 * K, core[1]]]); fs(`rgba(${ICEW},1)`); glow16(core, 6 * K, '120,220,255', 0.7 * pf * wake); addLightP(core, 26 * K, [0.55, 0.85, 1], 1.0 * wake);
  // shoulders: shards of ice
  for (const sd of [-1, 1]) { for (let j = 0; j < 3; j++) { const b0 = Q(sd * (3.4 + j * 0.9), 21 - j * 0.6), tip = Q(sd * (5 + j * 1.6), 24.5 - j * 0.4 + (j === 1 ? 1.2 : 0)); poly([[b0[0] - 0.6 * K, b0[1]], tip, [b0[0] + 0.6 * K, b0[1] + 0.4 * K]]); fs('rgba(225,248,255,1)', 'rgba(60,120,170,0.9)', 0.25 * K); } }
  // arms: down by his sides, or raised to bless
  for (const sd of [-1, 1]) { const sh = Q(sd * 4, 20.6), el = Q(sd * lerp(5.8, 7.4, bl), lerp(15.5, 23, bl)), hd = Q(sd * lerp(6.4, 9.6, bl), lerp(11, 28, bl));
    line([sh, el, hd], 'rgba(190,230,252,0.98)', 1.3 * K); line([sh, el, hd], 'rgba(255,255,255,0.6)', 0.4 * K);
    for (let j = 0; j < 4; j++) { const a = -PI / 2 + (j - 1.5) * 0.35 * sd + (bl > 0.5 ? 0 : PI); line([hd, [hd[0] + Math.cos(a) * 1.6 * K, hd[1] + Math.sin(a) * 1.6 * K]], 'rgba(230,250,255,1)', 0.35 * K); }
    if (bl > 0.02) { glow16(hd, 7 * K * bl, '160,230,255', 0.75 * bl); addLightP(hd, 40 * K * bl, [0.6, 0.88, 1], 1.1 * bl); } }
  // the long icy hair, flowing back
  const hc = Q(0, 26.6); for (let k = 0; k < 7; k++) { const u = (k - 3) / 3, a = hc[0] + u * 2.2 * K, w = Math.sin(t * 1.7 + k) * 1.2 * K; ctx.beginPath(); ctx.moveTo(a, hc[1] - 1.5 * K); ctx.quadraticCurveTo(a + u * 3 * K + w, hc[1] + 4 * K, a + u * 4.6 * K + w * 1.6, hc[1] + 10 * K); ctx.strokeStyle = 'rgba(215,240,255,0.85)'; ctx.lineWidth = 0.9 * K; ctx.lineCap = 'round'; ctx.stroke(); }
  // the face: pale, calm, sharp
  poly([[hc[0] - 2.6 * K, hc[1] - 2.2 * K], [hc[0] + 2.6 * K, hc[1] - 2.2 * K], [hc[0] + 2.4 * K, hc[1] + 1.2 * K], [hc[0], hc[1] + 3.6 * K], [hc[0] - 2.4 * K, hc[1] + 1.2 * K]]); fs('rgba(235,248,255,1)', 'rgba(70,130,180,0.9)', 0.3 * K);
  line([[hc[0] - 0.2 * K, hc[1] - 0.2 * K], [hc[0] - 0.5 * K, hc[1] + 1.4 * K], [hc[0] + 0.2 * K, hc[1] + 1.5 * K]], 'rgba(120,170,210,0.8)', 0.18 * K);
  line([[hc[0] - 0.8 * K, hc[1] + 2.4 * K], [hc[0] + 0.8 * K, hc[1] + 2.4 * K]], 'rgba(100,150,200,0.8)', 0.2 * K);
  for (const sd of [-1, 1]) { const e = [hc[0] + sd * 1.15 * K, hc[1] - 0.4 * K]; if (wake > 0.02) { ell(e[0], e[1], 0.8 * K, 0.38 * K * wake); fs(`rgba(${ICEW},1)`); glow16(e, 3.2 * K, '120,225,255', 0.85 * wake); } else line([[e[0] - 0.8 * K, e[1]], [e[0] + 0.8 * K, e[1]]], 'rgba(80,130,170,0.9)', 0.2 * K);
    line([[e[0] - sd * 0.1 * K, e[1] - 0.9 * K], [e[0] + sd * 1.1 * K, e[1] - 1.3 * K]], 'rgba(150,200,230,0.9)', 0.25 * K); }
  // the crown of ice spikes
  for (let j = -3; j <= 3; j++) { const b0 = [hc[0] + j * 0.8 * K, hc[1] - 2.1 * K], h = (4.6 - Math.abs(j) * 0.9) * K, tip = [b0[0] + j * 0.35 * K, b0[1] - h]; poly([[b0[0] - 0.45 * K, b0[1]], tip, [b0[0] + 0.45 * K, b0[1]]]); fs('rgba(235,252,255,1)', 'rgba(70,140,190,0.9)', 0.22 * K); if (j === 0) glow16(tip, 2.4 * K, ICEW, 0.6 * wake); }
  ctx.restore();
  // snow and frost motes swirling round him
  const sn = clamp(sv('snow21', 0.6)); if (sn > 0.01) for (let k = 0; k < 40; k++) { const a = hash(k, 2141) * 6.28 + t * (0.4 + 0.5 * hash(k, 2142)), r = (6 + 14 * hash(k, 2143)) * K, h = ((t * 0.25 + hash(k, 2144)) % 1) * 34 * K; const p = [x + Math.cos(a) * r, y - z * 0.7 + Math.sin(a) * r * 0.35 - h]; ell(p[0], p[1], 0.35 * K, 0.35 * K); fs(`rgba(240,250,255,${sn * 0.85 * (1 - Math.abs(h / (34 * K) - 0.5) * 1.6)})`); }
}
// ---------------------------------------------------------------- the blessing on the archers of the north wall
function bless21(t) {
  const b = clamp(sv('bless21', 0)), bm = clamp(sv('beam21', 0)); if (b <= 0.01 && bm <= 0.01) return;
  const AZ = sv('archz21', 112), sx = sv('isx21', 0), sy = sv('isy21', 0), sz = sv('isz21', 20), K = 4.2 * sv('isk21', 1), hand = [sx, sy - sz * 0.7 - 28 * K];
  for (const [k, a] of D21.archers.entries()) { const p = P(a[0], a[1], AZ + 8), d = clamp(b * 1.6 - k * 0.05);
    if (bm > 0.01) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; const u = clamp(bm * 1.3 - k * 0.03); line([hand, [lerp(hand[0], p[0], u), lerp(hand[1], p[1], u)]], `rgba(150,225,255,${0.55 * bm})`, 4); line([hand, [lerp(hand[0], p[0], u), lerp(hand[1], p[1], u)]], `rgba(${ICEW},${0.9 * bm})`, 1.4); ctx.restore(); }
    if (d > 0.01) { glow16(p, 26 * d, '140,220,255', 0.55 * d); addLightP(p, 70, [0.55, 0.85, 1], 0.9 * d);
      for (let j = 0; j < 6; j++) { const u = (t * 0.6 + hash(k * 7 + j, 2151)) % 1, an = hash(k * 7 + j, 2152) * 6.28; ell(p[0] + Math.cos(an) * 9 * (1 - u), p[1] + 6 - 22 * u, 1.1, 1.1); fs(`rgba(${ICEW},${d * (1 - u)})`); }
      for (let j = 0; j < 4; j++) { const an = j / 4 * 6.28 + t * 0.8; poly([[p[0] + Math.cos(an) * 6, p[1] + 4 + Math.sin(an) * 3], [p[0] + Math.cos(an) * 8, p[1] - 4], [p[0] + Math.cos(an + 0.3) * 6, p[1] + 4]]); fs(`rgba(225,248,255,${0.8 * d})`); } } }
}
function watch21(t) {                                                                     // two pale eyes, far in the dark of the north
  const w = clamp(sv('watch21', 0)); if (w <= 0.01) return; const x = sv('wx21', 0), y = sv('wy21', -9800), bl = Math.sin(t * 0.7) > 0.96 ? 0.2 : 1;
  for (const sd of [-1, 1]) { const e = [x + sd * 70, y]; glow16(e, 120 * w, '120,200,255', 0.5 * w); ell(e[0], e[1], 26, 9 * bl); fs(`rgba(${ICEW},${w})`); addLightP(e, 260, [0.55, 0.8, 1], 1.2 * w); }
}
function archer21(x, y, t, i) {                                                          // an archer on the north wall walk; blue frost armour and arrow once blessed
  const z = sv('archz21', 112), K = sv('archk21', 1.7), aim = sv('archaim21', 1), fr = clamp(sv('bless21', 0)), el = sv('archel21', 0), f = i % 2 ? 1 : -1, bob = 0.15 * Math.sin(t * 2 + i);
  const b = P(x, y, z), s = [b[0], b[1] - 10 * K + bob], hd = [b[0], b[1] - 13.4 * K + bob];
  const base = [[0.50, 0.30, 0.18], [0.24, 0.34, 0.52], [0.52, 0.44, 0.24]][i % 3], cl = base.map((v, j) => lerp(v, [0.62, 0.84, 0.98][j], fr * 0.85));
  poly([[b[0] - 3.4 * K, b[1]], [b[0] + 3.4 * K, b[1]], [s[0] + 2.4 * K, s[1]], [s[0] - 2.4 * K, s[1]]]); fs(css(cl), css(cl.map(v => v * 0.45)), 0.5 * K);
  if (fr > 0.02) { line([[b[0] - 2.6 * K, b[1] - 3 * K], [b[0] + 2.6 * K, b[1] - 3.4 * K]], `rgba(${ICEW},${fr})`, 0.5 * K); for (const sd of [-1, 1]) { poly([[s[0] + sd * 1.6 * K, s[1] + 0.4 * K], [s[0] + sd * 3.6 * K, s[1] - 1 * K], [s[0] + sd * 3 * K, s[1] + 1.6 * K]]); fs(`rgba(220,245,255,${fr})`, 'rgba(70,130,180,0.9)', 0.25 * K); } }
  ell(hd[0], hd[1], 2.4 * K, 2.6 * K); fs(css([[0.92, 0.80, 0.68], [0.70, 0.52, 0.38]][i % 2]), 'rgba(60,40,30,0.7)', 0.3 * K);
  poly([[hd[0] - 2.7 * K, hd[1] - 0.2 * K], [hd[0], hd[1] - 4.2 * K], [hd[0] + 2.7 * K, hd[1] - 0.2 * K]]); fs(fr > 0.3 ? 'rgba(200,235,255,1)' : css(base.map(v => v * 0.75)), 'rgba(40,60,80,0.7)', 0.3 * K);
  const bw = [s[0] + f * 4.4 * K, s[1] + 1.5 * K]; ctx.beginPath(); ctx.ellipse(bw[0], bw[1], 2.2 * K, 6.4 * K, 0, f > 0 ? -PI / 2 : PI / 2, f > 0 ? PI / 2 : PI * 1.5); ctx.strokeStyle = fr > 0.3 ? '#9fd8f5' : '#5a3c20'; ctx.lineWidth = 1.1 * K; ctx.stroke();
  if (aim) { const a0 = [bw[0] - f * 4 * K, bw[1]], a1 = [bw[0] + f * 5 * K, bw[1] - 0.6 * K]; line([[bw[0], bw[1] - 6.4 * K], a0, [bw[0], bw[1] + 6.4 * K]], 'rgba(230,230,220,0.8)', 0.35 * K); line([a0, a1], fr > 0.3 ? '#cfefff' : '#d8c8a0', 0.8 * K);
    const COL = el ? '140,215,255' : '255,150,60', fl = 0.8 + 0.2 * Math.sin(t * 12 + i); ell(a1[0], a1[1], 1.6 * K * fl, 1.6 * K * fl); fs(`rgba(${COL},1)`); glow16(a1, 6 * K, COL, 0.6); addLightP(a1, 40, el ? [0.6, 0.85, 1] : [1, 0.6, 0.25], 0.6); }
  else { const sw0 = [s[0] - f * 1 * K, s[1] + 4 * K], sw1 = [s[0] - f * 2.6 * K, b[1] - 1 * K]; line([sw0, sw1], fr > 0.3 ? '#dff4ff' : '#c8c8c8', 0.7 * K); if (fr > 0.02) glow16(sw1, 5 * K, ICE, 0.5 * fr); }
}
function draws21(box, draw) {
  if (!D21) return;
  D21.huts.forEach((h, k) => { if (inBox(h[0], h[1], box, 80)) draw.push([h[1], 47, { h: 'hut', x: h[0], y: h[1], k }]); });
  D21.mines.forEach((m, k) => { if (inBox(m[0], m[1], box, 200)) draw.push([m[1] - 30, 47, { h: 'mine', x: m[0], y: m[1], k }]); });
  if (ST.isx21 != null) { const x = sv('isx21', 0), y = sv('isy21', 0); if (inBox(x, y, box, 400)) draw.push([y + 2, 47, { h: 'spirit' }]); }
  if (sv('arch21', 0) > 0.5) draw.push([1e6 - 1, 47, { h: 'archers' }]);
  if (sv('bless21', 0) > 0.01 || sv('beam21', 0) > 0.01) draw.push([1e6, 47, { h: 'bless' }]);
  if (sv('watch21', 0) > 0.01) draw.push([1e6 + 1, 47, { h: 'watch' }]);
}
function drawPart21(o, t) {
  if (o.h === 'hut') hut21(o.x, o.y, o.k, t); else if (o.h === 'mine') mine21(o.x, o.y, o.k, t); else if (o.h === 'spirit') spirit21(t); else if (o.h === 'bless') bless21(t); else if (o.h === 'archers') D21.archers.forEach((a, k) => archer21(a[0], a[1], t, k)); else if (o.h === 'watch') watch21(t);
}
