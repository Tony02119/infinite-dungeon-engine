// =================================================================== Day 23 additions (21 Nov 2026)
// THE LAST GOBLIN (top comment, @digby_ker25, "day 1 of asking"): a goblin who survived (a child in the caves on the day of the Day 4 hunt) knocks
// at the south gate of the Second Wall. The archers aim; the dome of time lets him through (it only stops those who want to hurt us). He puts down his
// blade; more goblins come out of the forest behind him, led by the strongest (@ediii_oddsockes, commander of the new division, the Goblin Rangers).
// At night he leaves a flower at the memorial of the 214 dead of Day 4.
// ST keys: built23 · pass23 (0..1 golden ripple where he crosses the dome) · px23 py23 (where) · arch23 (archers on the south wall) · flower23 (0..1)
let D23 = null;
function day23Data() {
  if (!D23) return;
  const d22 = C3.day22_count || 0;
  for (const h of H3) if (d22 && h.n - 5000 >= d22) { h.day = 23; h.k23 = h.n - 5000 - d22; }
  if (D16) D16.clear = (D16.clear || []).concat(D23.clear || []);
}
// ---------------------------------------------------------------- goblins, drawn in detail
function gob23(x, y, t, i, e) {
  const K = e.k || 1.3, f = face16(e), mv = e.moving ? Math.sin(t * 9 + i) : 0, bob = 0.25 * Math.abs(mv), Q = F16(x, y, K, f, e.z || 0), big = e.cmd ? 1 : 0, rg = e.ranger ? 1 : 0;
  const skin = big ? [0.36, 0.52, 0.28] : [0.46, 0.60, 0.32], skinD = skin.map(v => v * 0.55);
  ell(x + 1, y + 1, (4 + 2 * big) * K, 2.2 * K); fs('rgba(0,0,0,0.35)');
  for (const sd of [-1, 1]) { const st = sd * mv * 1.2; poly([Q(sd * 1.4 - 0.7 + st, 0), Q(sd * 1.4 + 0.9 + st, 0), Q(sd * 1.1 + 0.7, 4.5 + bob), Q(sd * 1.1 - 0.7, 4.5 + bob)]); fs(css(skinD), 'rgba(20,20,10,0.8)', 0.3 * K); ell(Q(sd * 1.4 + st + f * 0.4, 0)[0], Q(0, 0)[1], 1.3 * K, 0.6 * K); fs('#3a2a1a'); }   // legs and bare feet
  const W = big ? 4.6 : 3.2;
  poly([Q(-W, 4.5 + bob), Q(W, 4.5 + bob), Q(W * 0.9, 10.5 + bob), Q(-W * 0.9, 10.5 + bob)]); fs(rg ? '#3d5a2a' : big ? '#4a3a2a' : '#5a4630', 'rgba(20,14,8,0.9)', 0.4 * K);   // tunic / leather
  if (big) { poly([Q(-W, 8.6 + bob), Q(W, 8.6 + bob), Q(W * 1.25, 11.5 + bob), Q(-W * 1.25, 11.5 + bob)]); fs('#7a7a80', '#2a2a30', 0.4 * K); for (const sd of [-1, 1]) { const sp = Q(sd * W * 1.25, 11.2 + bob); ell(sp[0], sp[1], 1.6 * K, 1.3 * K); fs('#8a8a90', '#2a2a30', 0.3 * K); poly([[sp[0], sp[1] - 1 * K], [sp[0] + sd * 1.4 * K, sp[1] - 3 * K], [sp[0] + sd * 0.4 * K, sp[1] - 0.6 * K]]); fs('#ddd'); } }   // commander's iron pauldrons with spikes
  line([Q(-W * 0.9, 6 + bob), Q(W * 0.9, 6.4 + bob)], '#2a1a0c', 0.6 * K);                                                                          // belt
  if (rg || e.cloak) { poly([Q(-W - 0.4, 10.8 + bob), Q(W + 0.4, 10.8 + bob), Q(W + 1.2 - mv * 0.5, 3 + bob), Q(-W - 1.2 - mv * 0.5, 3 + bob)]); fs(rg ? 'rgba(52,80,40,0.92)' : 'rgba(70,58,46,0.92)', 'rgba(20,20,10,0.8)', 0.35 * K); }
  for (const sd of [-1, 1]) line([Q(sd * W * 0.95, 10 + bob), Q(sd * (W + 1.4), 6.5 + bob), Q(sd * (W + 1.6), 4.2 + bob)], css(skin), (big ? 1.4 : 1.0) * K);           // long arms
  const hd = Q(0.3, 13.2 + bob), HR = (big ? 2.9 : 2.5) * K;
  for (const sd of [-1, 1]) { const tipE = [hd[0] + sd * HR * 2.3, hd[1] - HR * 0.9], torn = e.torn && sd < 0; poly([[hd[0] + sd * HR * 0.7, hd[1] - HR * 0.4], torn ? [hd[0] + sd * HR * 1.6, hd[1] - HR * 0.5] : tipE, [hd[0] + sd * HR * 0.8, hd[1] + HR * 0.3]]); fs(css(skin), css(skinD), 0.3 * K); }   // long pointed ears (one torn)
  ell(hd[0], hd[1], HR, HR * 0.95); fs(css(skin), css(skinD), 0.4 * K);
  if (rg || e.hood) { ctx.beginPath(); ctx.ellipse(hd[0], hd[1] - HR * 0.15, HR * 1.12, HR * 1.05, 0, PI * 1.05, PI * 1.95); ctx.closePath(); fs(rg ? '#3d5a2a' : '#4a3a2c', 'rgba(20,20,10,0.8)', 0.3 * K); }
  for (const sd of [-1, 1]) { const ey = [hd[0] + sd * HR * 0.4 + f * HR * 0.25, hd[1] - HR * 0.05]; ell(ey[0], ey[1], HR * 0.24, HR * 0.17); fs('#ffd84a'); ell(ey[0] + f * HR * 0.06, ey[1], HR * 0.08, HR * 0.14); fs('#1a1a0a'); }   // yellow eyes
  poly([[hd[0] + f * HR * 0.25, hd[1] + HR * 0.05], [hd[0] + f * HR * 0.95, hd[1] + HR * 0.4], [hd[0] + f * HR * 0.2, hd[1] + HR * 0.45]]); fs(css(skin.map(v => v * 0.85)), css(skinD), 0.25 * K);   // long nose
  line([[hd[0] - HR * 0.35 + f * HR * 0.2, hd[1] + HR * 0.62], [hd[0] + HR * 0.35 + f * HR * 0.2, hd[1] + HR * 0.6]], '#2a1a0a', 0.35 * K);
  if (big) for (const sd of [-1, 1]) poly([[hd[0] + sd * HR * 0.25 + f * HR * 0.2, hd[1] + HR * 0.6], [hd[0] + sd * HR * 0.32 + f * HR * 0.2, hd[1] + HR * 0.2], [hd[0] + sd * HR * 0.12 + f * HR * 0.2, hd[1] + HR * 0.6]]), fs('#f2ecd8');   // tusks
  if (e.scar) line([[hd[0] - HR * 0.6, hd[1] - HR * 0.6], [hd[0] - HR * 0.1, hd[1] + HR * 0.3]], 'rgba(120,40,30,0.9)', 0.35 * K);
  const hand = Q(W + 1.6, 4.2 + bob);
  if (e.blade) { const tip = e.down ? [hand[0] + f * 3 * K, hand[1] + 1 * K] : [hand[0] + f * 2 * K, hand[1] - 6 * K]; line([hand, tip], '#c8ccd4', 0.8 * K); line([[hand[0] - 0.9 * K, hand[1] - 0.3 * K], [hand[0] + 0.9 * K, hand[1] + 0.3 * K]], '#5a3a1a', 0.6 * K); }
  if (rg) { const bw = Q(-W - 1.6, 6.5 + bob); ctx.beginPath(); ctx.ellipse(bw[0], bw[1], 1.2 * K, 4 * K, 0, -PI / 2, PI / 2); ctx.strokeStyle = '#5a3c20'; ctx.lineWidth = 0.6 * K; ctx.stroke(); }
  if (big) { const ax = Q(W + 1.8, 4 + bob), at = [ax[0], ax[1] - 9 * K]; line([ax, at], '#5a3a1a', 0.8 * K); poly([[at[0], at[1]], [at[0] + f * 3.4 * K, at[1] - 1 * K], [at[0] + f * 3.8 * K, at[1] + 2.6 * K], [at[0], at[1] + 2 * K]]); fs('#9a9aa2', '#2a2a30', 0.3 * K); }
  if (e.flower) { const fl = Q(W + 1.6, 4.4 + bob); line([fl, [fl[0], fl[1] - 3 * K]], '#3a7a3a', 0.35 * K); for (let k = 0; k < 5; k++) { const a = k / 5 * 2 * PI; ell(fl[0] + Math.cos(a) * 0.7 * K, fl[1] - 3 * K + Math.sin(a) * 0.7 * K, 0.5 * K, 0.5 * K); fs('#f4f0ff'); } ell(fl[0], fl[1] - 3 * K, 0.35 * K, 0.35 * K); fs('#ffd84a'); }
  if (e.lantern) { const ln = Q(-W - 1.6, 4 + bob); line([ln, [ln[0], ln[1] + 1.4 * K]], '#2a1a0a', 0.3 * K); ell(ln[0], ln[1] + 2.2 * K, 0.9 * K, 1.1 * K); fs('rgba(255,190,90,1)'); glow16([ln[0], ln[1] + 2.2 * K], 6 * K, '255,170,70', 0.6); addLightP([ln[0], ln[1] + 2.2 * K], 50, [1, 0.65, 0.3], 0.8); }
  return true;
}
function unit23(kind, x, y, t, i, extra) { extra = extra || {}; i = Math.abs(Math.round(i)); if (kind === 'gob') return gob23(x, y, t, i, extra); if (kind === 'founder') return founder23(x, y, t, i, extra); return false; }
// ---------------------------------------------------------------- the dome lets him through · archers on the south wall · the flower at the memorial
function pass23(t) {
  const a = clamp(sv('pass23', 0)); if (a <= 0.01) return; const x = sv('px23', 0), y = sv('py23', 3500);
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let k = 0; k < 3; k++) { const r = (a * 1.1 - k * 0.15) * 160; if (r <= 0) continue; ctx.beginPath(); ctx.ellipse(x, y - 30, r * 0.7, r, 0, 0, 2 * PI); ctx.strokeStyle = `rgba(${TGOLDW},${0.8 * (1 - a) + 0.1})`; ctx.lineWidth = 6 - k * 1.5; ctx.stroke(); }
  ctx.beginPath(); ctx.ellipse(x, y - 30, 26, 46, 0, 0, 2 * PI); const g = ctx.createRadialGradient(x, y - 30, 4, x, y - 30, 46); g.addColorStop(0, `rgba(255,240,190,${0.5 * (1 - Math.abs(a - 0.5) * 2)})`); g.addColorStop(1, 'rgba(255,200,90,0)'); ctx.fillStyle = g; ctx.fill();
  ctx.restore(); glow16([x, y - 30], 90, TGOLD, 0.4 * (1 - Math.abs(a - 0.5) * 2));
}
function wallSouth23(t) {                                                                 // a golden band: the edge of the dome where it meets the ground (seen up close)
  const d = clamp(sv('dome22', 0)); if (d <= 0.01) return; const R = D22.dome.r;
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.beginPath(); ctx.arc(0, 0, R, 0.2, PI - 0.2); ctx.strokeStyle = `rgba(${TGOLD},0.35)`; ctx.lineWidth = 30; ctx.stroke(); ctx.strokeStyle = `rgba(${TGOLDW},0.6)`; ctx.lineWidth = 6; ctx.stroke(); ctx.restore();
}
function flower23(t) {
  const a = clamp(sv('flower23', 0)); if (a <= 0.01) return; const [mx, my] = D23.flower, p = P(mx, my, 0);
  ctx.save(); ctx.globalAlpha = a; line([p, [p[0] + 2, p[1] - 9]], '#3a7a3a', 1.2); line([[p[0] + 1, p[1] - 4], [p[0] + 4, p[1] - 6]], '#3a7a3a', 1);
  for (let k = 0; k < 5; k++) { const ang = k / 5 * 2 * PI + 0.3; ell(p[0] + 2 + Math.cos(ang) * 2.2, p[1] - 9 + Math.sin(ang) * 2.2, 1.6, 1.6); fs('#f6f2ff', 'rgba(120,110,150,0.6)', 0.3); } ell(p[0] + 2, p[1] - 9, 1.1, 1.1); fs('#ffd84a');
  ctx.restore();
}
function draws23(box, draw) {
  if (!D23) return;
  if (inBox(D23.hourglass[0], D23.hourglass[1], box, 80) && sv('hgshow23', 1) > 0.5) draw.push([D23.hourglass[1], 49, { h: 'hourglass' }]);
  if (sv('raze23', 0) > 0) draw.push([1e6 + 1, 49, { h: 'burn', box }]);
  if (sv('crack23', 0) > 0.01 || sv('fall23', 0) > 0.01) draw.push([1e6 + 4, 49, { h: 'crack' }]);
  if (ST.dkx23 != null) draw.push([1e6 + 6, 49, { h: 'dragon' }]);
  if (sv('cabin23', 0) > 0.01 && inBox(D23.newhouse[0], D23.newhouse[1], box, 120)) draw.push([D23.newhouse[1], 49, { h: 'cabin' }]);
  if (sv('horizon23', 0) > 0.01) draw.push([1e6 + 5, 49, { h: 'horizon' }]);
  if (sv('arch23', 0) > 0.5) draw.push([1e6 - 3, 49, { h: 'archers' }]);
  if (sv('pass23', 0) > 0.01) draw.push([1e6 - 2, 49, { h: 'pass' }]);
  if (sv('flower23', 0) > 0.01 && inBox(D23.flower[0], D23.flower[1], box, 80)) draw.push([D23.flower[1] + 0.5, 49, { h: 'flower' }]);
}
function drawPart23(o, t) {
  if (o.h === 'archers') D23.archers.forEach((a, k) => archer21(a[0], a[1], t, k)); else if (o.h === 'pass') pass23(t); else if (o.h === 'flower') flower23(t); else if (o.h === 'hourglass') hourglass23(t); else if (o.h === 'crack') domeCrack23(t); else if (o.h === 'dragon') dragonKing23(t); else if (o.h === 'cabin') cabin23(t); else if (o.h === 'horizon') horizon23(t); else if (o.h === 'burn') burn23(t, o.box);
}
// =================================================================== Day 23, new story (the producer's choice): THE FALL
// The goblin was a traitor: he broke the sorcerer's hourglass, the dome fell, the countdown went to zero and the Dragon King burned the whole village.
// One survivor, the founder, rode the golem north into the ice and built the very first house of a new world.
// ST keys: hg23 (0 intact .. 1 broken hourglass) · crack23 (0..1 the dome cracks) · fall23 (0..1 the dome falls apart in shards)
//          dkx23 dky23 dkz23 dka23 (the Dragon King: position, height, heading in radians) dks23 (size, default 1) · dkfire23 (0..1 breath) dkflap23
//          raze23 (radius burned, from rzx23 rzy23) · fire23 (0..1 flames on the burned area) · ash23 (0..1 the ash at dawn) · smoke23 (0..1 smoke columns)
//          cabin23 (0..1 the first house of the new world being built) · horizon23 (0..1 red smoke far away on the horizon)
const DK = [0.10, 0.08, 0.09], DKL = [0.24, 0.16, 0.16], DKE = '255,90,30';
function hourglass23(t) {
  const [x, y] = D23.hourglass, b = clamp(sv('hg23', 0)), p = P(x, y, 0), H = 46;
  ell(x + 3, y + 3, 20, 9); fs('rgba(0,0,0,0.3)');
  poly([[p[0] - 16, p[1]], [p[0] + 16, p[1]], [p[0] + 13, p[1] - 8], [p[0] - 13, p[1] - 8]]); fs('#6a5a4a', '#2a2018', 1);      // pedestal
  const top = p[1] - 8 - H;
  if (b < 0.5) { poly([[p[0] - 11, top], [p[0] + 11, top], [p[0] + 1.5, top + H / 2], [p[0] + 11, p[1] - 8], [p[0] - 11, p[1] - 8], [p[0] - 1.5, top + H / 2]]); fs(`rgba(255,236,170,0.55)`, `rgba(${TGOLD},1)`, 1.6);
    poly([[p[0] - 7, p[1] - 8], [p[0] + 7, p[1] - 8], [p[0], p[1] - 8 - H * 0.28]]); fs('#e8c060'); line([[p[0], top + H / 2], [p[0], p[1] - 8]], '#e8c060', 1); glow16([p[0], top + H / 2], 40, TGOLD, 0.6); addLightP([p[0], top + H / 2], 140, [1, 0.85, 0.5], 1); }
  else { const u = clamp((b - 0.5) * 2); for (let k = 0; k < 14; k++) { const a = hash(k, 2301) * 6.28, r = 6 + 40 * u * hash(k, 2302), sx = p[0] + Math.cos(a) * r, sy = p[1] - 10 + Math.sin(a) * r * 0.5 - (1 - u) * 20; poly([[sx, sy], [sx + 5, sy - 3], [sx + 2, sy + 4]]); fs('rgba(255,240,200,0.8)', `rgba(${TGOLD},0.9)`, 0.6); }
    ell(p[0], p[1] - 4, 18 * u + 4, 6 * u + 2); fs('#d8b050'); if (u < 0.7) glow16([p[0], p[1] - 20], 90 * (1 - u), TGOLD, 0.8 * (1 - u)); }
  ctx.fillStyle = '#2a2018'; line([[p[0] - 12, top], [p[0] + 12, top]], '#4a3a28', 3);
}
function domeCrack23(t) {
  const c = clamp(sv('crack23', 0)), f = clamp(sv('fall23', 0)); if (c <= 0.01 && f <= 0.01) return; const R = D22.dome.r, H = D22.dome.h * 0.7;
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let k = 0; k < 18; k++) { const a0 = hash(k, 2311) * 2 * PI, ph0 = 0.2 + 1.2 * hash(k, 2312), pts = []; let a = a0, ph = ph0; const n = Math.max(2, Math.round(9 * c));
    for (let j = 0; j < n; j++) { const r = R * Math.cos(Math.min(ph, 1.55)); pts.push([Math.cos(a) * r, Math.sin(a) * r - H * Math.sin(Math.min(ph, 1.55))]); a += (hash(k * 13 + j, 2313) - 0.5) * 0.25; ph -= 0.16 + 0.05 * hash(k * 13 + j, 2314); if (ph < 0) break; }
    if (pts.length > 1) { line(pts, `rgba(255,250,220,${0.9 * (1 - f)})`, 18); line(pts, `rgba(${TGOLD},${0.4 * (1 - f)})`, 60); } }
  if (f > 0.01) for (let k = 0; k < 120; k++) { const a = hash(k, 2321) * 2 * PI, ph = hash(k, 2322) * 1.5, r = R * Math.cos(ph) * (0.2 + 0.8 * hash(k, 2323)), x = Math.cos(a) * r, y0 = Math.sin(a) * r - H * Math.sin(ph), y = y0 + f * f * (H * Math.sin(ph) + 400 * hash(k, 2324)), s = 40 + 120 * hash(k, 2325);   // shards falling
    if (f > 0.95) continue; poly([[x, y], [x + s, y + s * 0.3], [x + s * 0.4, y + s * 0.9]]); fs(`rgba(255,220,140,${0.45 * (1 - f)})`, `rgba(255,245,210,${0.7 * (1 - f)})`, 4); }
  ctx.restore();
}
function dragonKing23(t) {                                                                // the Dragon King, seen from above: black scales, ember veins, wings that cover the moon
  if (ST.dkx23 == null) return; const x = sv('dkx23', 0), y = sv('dky23', 0), z = sv('dkz23', 800), a = sv('dka23', PI / 2), S = 90 * sv('dks23', 1), fl = Math.sin(sv('dkflap23', t * 2.2)), fire = clamp(sv('dkfire23', 0));
  const ca = Math.cos(a), sa = Math.sin(a), W = (dx, dy) => [x + dx * ca - dy * sa, y + dx * sa + dy * ca];       // local: dx forward, dy to the right
  const shadow = W(0, 0); ctx.save(); ctx.globalAlpha = 0.45; ctx.translate(shadow[0] + 60, shadow[1] + z * 0.25); ctx.rotate(a); ctx.beginPath(); ctx.ellipse(0, 0, 9 * S, (14 + 6 * fl) * S, 0, 0, 2 * PI); ctx.fillStyle = 'rgba(0,0,0,0.6)'; ctx.fill(); ctx.restore();
  ctx.save(); ctx.translate(0, -z * 0.7);
  if (fire > 0.01) { const m = W(9.5 * S, 0), tgt = [sv('dfx23', m[0] + ca * 1200), sv('dfy23', m[1] + sa * 1200) + z * 0.7];                       // the breath, down to the ground
    const g = ctx.createLinearGradient(m[0], m[1], tgt[0], tgt[1]); g.addColorStop(0, `rgba(255,250,210,${fire})`); g.addColorStop(0.3, `rgba(255,170,40,${0.95 * fire})`); g.addColorStop(1, `rgba(220,50,10,${0.6 * fire})`);
    const nx = -(tgt[1] - m[1]), ny = tgt[0] - m[0], nl = Math.hypot(nx, ny) || 1, wd = 1.2 * S; ctx.beginPath(); ctx.moveTo(m[0] + nx / nl * wd * 0.4, m[1] + ny / nl * wd * 0.4); ctx.lineTo(tgt[0] + nx / nl * wd * 4, tgt[1] + ny / nl * wd * 4); ctx.lineTo(tgt[0] - nx / nl * wd * 4, tgt[1] - ny / nl * wd * 4); ctx.lineTo(m[0] - nx / nl * wd * 0.4, m[1] - ny / nl * wd * 0.4); ctx.closePath(); ctx.fillStyle = g; ctx.fill();
    glow16(tgt, 8 * S, '255,140,30', 0.8 * fire); addLightP(tgt, 25 * S, [1, 0.5, 0.15], 2 * fire); addLightP(m, 12 * S, [1, 0.6, 0.2], 1.5 * fire); }
  for (const sd of [-1, 1]) {                                                              // wings: bones, membrane, torn edges
    const sh = W(2.5 * S, sd * 2 * S), el = W((1 + fl * 0.5) * S, sd * (9 + 2 * fl) * S), tip = W((-1 + fl) * S, sd * (19 + 3 * fl) * S), tr = W(-8 * S, sd * 4 * S);
    const fingers = [tip, W((-4 + fl) * S, sd * (17 + 2 * fl) * S), W((-7 + fl * 0.6) * S, sd * (13 + fl) * S), W(-8.5 * S, sd * 8 * S)];
    ctx.beginPath(); ctx.moveTo(sh[0], sh[1]); ctx.lineTo(el[0], el[1]); for (const f2 of fingers) { const mid = [(f2[0] + el[0]) / 2, (f2[1] + el[1]) / 2]; ctx.lineTo(f2[0], f2[1]); ctx.lineTo(lerp(f2[0], mid[0], 0.3) + (hash(fingers.indexOf(f2), sd + 5) - 0.5) * S, lerp(f2[1], mid[1], 0.3)); }
    ctx.lineTo(tr[0], tr[1]); ctx.closePath(); const wg = ctx.createLinearGradient(sh[0], sh[1], tip[0], tip[1]); wg.addColorStop(0, css(DKL)); wg.addColorStop(1, css(DK)); ctx.fillStyle = wg; ctx.fill(); ctx.strokeStyle = 'rgba(0,0,0,0.9)'; ctx.lineWidth = 0.25 * S; ctx.stroke();
    for (const f2 of fingers) line([el, f2], css([0.18, 0.12, 0.12]), 0.35 * S); line([sh, el], css([0.2, 0.13, 0.13]), 0.6 * S);
    for (let k = 0; k < 5; k++) { const u = (k + 1) / 6, p1 = [lerp(el[0], fingers[k % 4][0], u), lerp(el[1], fingers[k % 4][1], u)]; line([p1, [p1[0] + (hash(k, sd + 9) - 0.5) * S * 2, p1[1] + (hash(k, sd + 11) - 0.5) * S * 2]], `rgba(${DKE},0.5)`, 0.12 * S); } }   // ember veins
  const tail = []; for (let k = 0; k <= 12; k++) { const u = k / 12; tail.push(W((-6 - 16 * u) * S, Math.sin(t * 1.6 + u * 4) * 3 * u * S)); }
  for (let k = 0; k < 12; k++) line([tail[k], tail[k + 1]], css(DK), (2.6 - 2 * k / 12) * S);
  const tt = tail[12]; poly([[tt[0], tt[1]], W(-23 * S, -1.6 * S), W(-24.5 * S, 0), W(-23 * S, 1.6 * S)].map((p2, i) => i ? p2 : tt)); fs(css(DKL));
  const body = [W(4 * S, -2.4 * S), W(1 * S, -3.6 * S), W(-3 * S, -3.2 * S), W(-7 * S, -1.6 * S), W(-7 * S, 1.6 * S), W(-3 * S, 3.2 * S), W(1 * S, 3.6 * S), W(4 * S, 2.4 * S)];
  poly(body); fs(css(DK), 'rgba(0,0,0,1)', 0.25 * S);
  for (let k = 0; k < 7; k++) { const p2 = W((3 - k * 1.5) * S, 0); poly([[p2[0], p2[1]], W((3.6 - k * 1.5) * S, -0.6 * S), W((4.2 - k * 1.5) * S, 0)].map((q, i) => i ? q : W((3 - k * 1.5) * S, 0.6 * S))); fs(css([0.3, 0.2, 0.18])); }     // spine plates
  for (let k = 0; k < 10; k++) { const p2 = W((2 - 9 * hash(k, 2331)) * S, (hash(k, 2332) - 0.5) * 5 * S); ell(p2[0], p2[1], 0.5 * S, 0.3 * S); fs(`rgba(${DKE},${0.35 + 0.3 * Math.sin(t * 3 + k)})`); }
  const nk = [W(4 * S, 0), W(6 * S, Math.sin(t) * 0.4 * S), W(8 * S, 0)]; line(nk, css(DK), 2.6 * S);
  const hd = W(9.3 * S, 0); ctx.save(); ctx.translate(hd[0], hd[1]); ctx.rotate(a); ctx.beginPath(); ctx.moveTo(2.4 * S, 0); ctx.lineTo(0.4 * S, -1.4 * S); ctx.lineTo(-1.4 * S, -1.2 * S); ctx.lineTo(-1.4 * S, 1.2 * S); ctx.lineTo(0.4 * S, 1.4 * S); ctx.closePath(); ctx.fillStyle = css(DK); ctx.fill();
  for (const sd of [-1, 1]) { ctx.beginPath(); ctx.moveTo(-0.8 * S, sd * 1 * S); ctx.quadraticCurveTo(-2.6 * S, sd * 2.6 * S, -4.2 * S, sd * 2.2 * S); ctx.lineWidth = 0.35 * S; ctx.strokeStyle = '#d8cdb0'; ctx.stroke(); ell(0.6 * S, sd * 0.7 * S, 0.35 * S, 0.18 * S); fs('rgba(255,120,40,1)'); }   // horns, burning eyes
  for (let k = 0; k < 3; k++) { ctx.beginPath(); ctx.moveTo(-1.4 * S, (k - 1) * 0.6 * S); ctx.lineTo(-3.4 * S, (k - 1) * 1.2 * S); ctx.lineWidth = 0.25 * S; ctx.strokeStyle = '#3a2a28'; ctx.stroke(); }
  ctx.restore(); glow16(hd, 2.4 * S, '255,100,30', 0.6); addLightP(hd, 6 * S, [1, 0.45, 0.15], 1.2);
  ctx.restore();
}
function burn23(t, box) {                                                                  // flames over the burned city, then ash and smoke at dawn
  const R = sv('raze23', 0), fi = clamp(sv('fire23', 0)), as = clamp(sv('ash23', 0)), smk = clamp(sv('smoke23', 0)); if (R <= 0) return; const cx = sv('rzx23', 0), cy = sv('rzy23', 0);
  ctx.save(); ctx.beginPath(); ctx.arc(cx, cy, R, 0, 2 * PI); ctx.fillStyle = `rgba(30,22,18,${0.45 + 0.25 * as})`; ctx.fill();
  const g = ctx.createRadialGradient(cx, cy, R * 0.85, cx, cy, R * 1.05); g.addColorStop(0, `rgba(255,90,20,${0.25 * fi})`); g.addColorStop(1, 'rgba(255,90,20,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(cx, cy, R * 1.05, 0, 2 * PI); ctx.fill(); ctx.restore();
  const N = sc < 0.15 ? 260 : 520, x0 = Math.max(box[0], cx - R), x1 = Math.min(box[1], cx + R), y0 = Math.max(box[2], cy - R), y1 = Math.min(box[3], cy + R); if (x1 <= x0 || y1 <= y0) return;
  const step = Math.max(14, Math.sqrt((x1 - x0) * (y1 - y0) / N));
  for (let gx = Math.floor(x0 / step) * step; gx < x1; gx += step) for (let gy = Math.floor(y0 / step) * step; gy < y1; gy += step) {
    const k = Math.round(gx / step) * 7919 + Math.round(gy / step), x = gx + hash(k, 2341) * step, y = gy + hash(k, 2342) * step; if (Math.hypot(x - cx, y - cy) > R) continue;
    if (fi > 0.02 && hash(k, 2343) < 0.55) { const s = step * (0.25 + 0.3 * hash(k, 2344)) * (0.8 + 0.3 * Math.sin(t * 9 + k)), p = [x, y];
      ctx.beginPath(); ctx.moveTo(p[0] - s * 0.6, p[1]); ctx.quadraticCurveTo(p[0] - s * 0.3, p[1] - s * 1.6, p[0] + Math.sin(t * 7 + k) * s * 0.2, p[1] - s * 2.4); ctx.quadraticCurveTo(p[0] + s * 0.4, p[1] - s * 1.4, p[0] + s * 0.6, p[1]); ctx.closePath(); ctx.fillStyle = `rgba(255,${120 + 80 * hash(k, 2345) | 0},30,${0.85 * fi})`; ctx.fill();
      ell(p[0], p[1] - s * 0.5, s * 0.25, s * 0.5); fs(`rgba(255,235,150,${0.8 * fi})`); if (hash(k, 2346) < 0.12) addLightP(p, step * 3, [1, 0.5, 0.15], 0.9 * fi); }
    if (as > 0.02 && hash(k, 2347) < 0.3) { ell(x, y, step * 0.3, step * 0.12); fs(`rgba(${hash(k, 2348) < 0.2 ? '255,120,40' : '90,84,78'},${0.6 * as})`); } }
  if (smk > 0.01) for (let k = 0; k < 40; k++) { const a = hash(k, 2351) * 6.28, r = R * Math.sqrt(hash(k, 2352)), bx = cx + Math.cos(a) * r, by = cy + Math.sin(a) * r; if (!inBox(bx, by, box, R * 0.3)) continue;
    for (let j = 0; j < 6; j++) { const u = ((t * 0.08 + j / 6 + hash(k, 2353)) % 1), s = R * 0.04 * (1 + 3 * u); ell(bx + u * R * 0.15, by - u * R * 0.5, s, s * 0.8); fs(`rgba(${fi > 0.3 ? '70,50,40' : '110,104,100'},${0.35 * smk * (1 - u)})`); } }
}
function founder23(x, y, t, i, e) {                                                         // the founder: grey hood and cloak, beard, a walking staff
  const K = e.k || 1.5, f = face16(e), mv = e.moving ? Math.sin(t * 7 + i) : 0, Q = F16(x, y, K, f, e.z || 0), bob = 0.2 * Math.abs(mv);
  if (!e.z) { ell(x + 1, y + 1, 4 * K, 2 * K); fs('rgba(0,0,0,0.35)'); }
  for (const sd of [-1, 1]) line([Q(sd * 1.2 + sd * mv * 0.8, 0), Q(sd * 1, 5 + bob)], '#3a3028', 1.1 * K);
  poly([Q(-3.6, 2 + bob), Q(3.6, 2 + bob), Q(2.8, 12 + bob), Q(-2.8, 12 + bob)]); fs('#6a6458', '#2a2620', 0.4 * K);
  line([Q(-2.8, 7 + bob), Q(2.8, 7.2 + bob)], '#3a2a1a', 0.5 * K);
  const hd = Q(0.2, 14.2 + bob); ell(hd[0], hd[1], 2.3 * K, 2.5 * K); fs(css([0.86, 0.68, 0.52]), 'rgba(60,40,30,0.7)', 0.3 * K);
  poly([[hd[0] - 1.8 * K + f * 0.4 * K, hd[1] + 0.8 * K], [hd[0] + 1.8 * K + f * 0.4 * K, hd[1] + 0.8 * K], [hd[0] + f * 0.6 * K, hd[1] + 3.6 * K]]); fs('#d8d4cc', '#8a8478', 0.25 * K);   // grey beard
  ctx.beginPath(); ctx.ellipse(hd[0], hd[1] - 0.3 * K, 2.7 * K, 2.8 * K, 0, PI * 1.02, PI * 1.98); ctx.closePath(); fs('#5a554a', '#2a2620', 0.3 * K);
  for (const sd of [-1, 1]) { ell(hd[0] + sd * 0.8 * K + f * 0.5 * K, hd[1] + 0.1 * K, 0.3 * K, 0.3 * K); fs('#1a1a1a'); }
  const s0 = Q(4, 0), s1 = Q(4.4, 17 + bob); line([s0, s1], '#5a3a1a', 0.6 * K);
  if (e.hammer) { const hm = Q(4.4, 10 + Math.max(0, Math.sin(t * 6)) * 3); poly([[hm[0] - 1.4 * K, hm[1] - 1 * K], [hm[0] + 1.4 * K, hm[1] - 1 * K], [hm[0] + 1.4 * K, hm[1] + 0.6 * K], [hm[0] - 1.4 * K, hm[1] + 0.6 * K]]); fs('#777', '#222', 0.3 * K); }
  return true;
}
function cabin23(t) {                                                                       // the first house of the new world: logs and a snowy roof, built in stages
  const [x, y] = D23.newhouse, b = clamp(sv('cabin23', 0)); if (b <= 0.01) return; const W = 34, D = 26, Hw = 22;
  ell(x + 4, y + 4, W * 1.2, D * 0.9); fs('rgba(40,60,80,0.3)');
  const logs = Math.round(8 * clamp(b * 1.6)); for (let k = 0; k < logs; k++) { const z = k * Hw / 8, a = P(x - W, y + D * 0.5, z), c = P(x + W, y + D * 0.5, z); line([[a[0], a[1] - 1.4], [c[0], c[1] - 1.4]], k % 2 ? '#7a5434' : '#8a6040', 3.2); for (const e2 of [a, c]) { ell(e2[0], e2[1] - 1.4, 1.8, 1.8); fs('#c8a070', '#5a3a1a', 0.5); } }
  if (b > 0.62) { const u = clamp((b - 0.62) / 0.3), z0 = Hw, ridge = Hw + 16 * u, A = P(x - W - 4, y + D * 0.6, z0), B = P(x + W + 4, y + D * 0.6, z0), C = P(x + W + 4, y - D * 0.3, ridge), E = P(x - W - 4, y - D * 0.3, ridge);
    poly([A, B, C, E]); fs('#5a3a22', '#2a180c', 1); poly([[A[0], A[1] - 1], [B[0], B[1] - 1], [lerp(B[0], C[0], 0.6), lerp(B[1], C[1], 0.6)], [lerp(A[0], E[0], 0.6), lerp(A[1], E[1], 0.6)]]); fs('rgba(245,250,255,0.95)'); }
  if (b > 0.85) { const d = P(x - 6, y + D * 0.5, 0); poly([[d[0], d[1]], [d[0] + 10, d[1]], [d[0] + 10, d[1] - 15], [d[0], d[1] - 15]]); fs('#3a2414', '#1a0c04', 0.6); const w = P(x + 16, y + D * 0.5, 10); poly([[w[0] - 5, w[1]], [w[0] + 5, w[1]], [w[0] + 5, w[1] - 6], [w[0] - 5, w[1] - 6]]); fs('rgba(255,200,110,1)'); addLightP(w, 60, [1, 0.7, 0.35], 1.0); glow16([w[0], w[1] - 3], 14, '255,190,100', 0.6); }
  if (b > 0.95) { const ch = P(x + 18, y - 4, 40); for (let k = 0; k < 6; k++) { const u = (t * 0.3 + k / 6) % 1; ell(ch[0] + u * 14, ch[1] - u * 40, 3 + 6 * u, 3 + 5 * u); fs(`rgba(220,225,230,${0.5 * (1 - u)})`); } }
}
function horizon23(t) {                                                                     // a red glow and smoke on the southern horizon (drawn in screen space near the top of the frame)
  const h = clamp(sv('horizon23', 0)); if (h <= 0.01) return; const x = sv('hzx23', cam.x), y = sv('hzy23', cam.y - 600);
  const g = ctx.createRadialGradient(x, y, 10, x, y, 900); g.addColorStop(0, `rgba(255,80,30,${0.45 * h})`); g.addColorStop(1, 'rgba(255,80,30,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(x, y, 900, 300, 0, 0, 2 * PI); ctx.fill();
  for (let k = 0; k < 7; k++) { const bx = x + (k - 3) * 160; for (let j = 0; j < 6; j++) { const u = (t * 0.06 + j / 6 + hash(k, 2361)) % 1; ell(bx + u * 60, y - u * 500, 60 + 120 * u, 50 + 90 * u); fs(`rgba(60,40,36,${0.4 * h * (1 - u)})`); } }
}
