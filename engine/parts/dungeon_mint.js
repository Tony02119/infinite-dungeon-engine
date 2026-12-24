// =================================================================== INFINITE DUNGEON - Day 11 (7 Dec 2026): the mint, next to the forge
// Vote of Day 10: Instagram @xad_insta (43 likes): "Nothing start investing and watch your money grow while still being hidden".
// Out there his money works while he sleeps; down here the two undead smiths strike new coins every night.
// The mint (DGMT): the left end of coil 3, left of the forge: a screw press (two posts, a crosshead, the screw and its swinging bar with iron balls),
//   a small furnace with a crucible and a ladle, ingot moulds, shelves of coin stacks, a chest and a heap of new coins that grows.
// ST keys: mtB (0..1 dug and built: 0..0.35 dig, 0.35..0.7 walls, 0.7..1 the furniture) mtFire (0..1 the crucible) mtDw (0..1 the smiths at work)
//   mtPress (press phase, one strike per unit; default t * 0.9) mtPile (0..1 the heap of new coins) mtGhost (0..1 a blue plan and a "?" before it is built)
//   mtKey (0..1 the red key hangs in the air in front of the press, glowing, a "no" shake: mtNo 0..1)
const DGMT = { x0: -33.2, x1: -27.0, y0: -2.8, zf: DGLZ(3) }; DGMT.zc = DGMT.zf + 4.8;
function dgMintClip() { return dgArchClip(DGMT, 1.0); }
function dgMintIn(P) { const A = DGMT; return P[0] >= A.x0 && P[0] <= A.x1 && P[1] >= A.y0 && P[1] <= 0.05 && P[2] > A.zf - 0.6 && P[2] < A.zc; }
const MTPR = { x: -30.4, y: -1.5 };                                                                    // the press
const MTCR = { x: -32.3, y: -0.75 };                                                                    // the crucible furnace
const MTHP = { x: -28.5, y: -0.5 };                                                                    // the heap of new coins
function dgMintGhost(t) {
  const a = clamp(sv('mtGhost', 0)); if (a <= 0.01 || typeof dgBlueprint !== 'function') return; const A = DGMT, cx = (A.x0 + A.x1) / 2;
  dgBlueprint(dgMintClip(), e => { const c = ip(cx, -1.3, A.zf); ctx.beginPath(); ctx.ellipse(c[0], c[1], IS * 1.2 * e, IS * 0.6 * e, 0, 0, 2 * PI); ctx.stroke(); }, a, t);
  const c = ip(cx, -1.4, A.zf + 2.2), px = Math.max(16, IS * 2.0);
  dgEmit(() => { ctx.save(); ctx.globalAlpha = clamp(a * 1.5 - 0.5); ctx.font = `400 ${px}px Anton`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = 'rgba(150,230,255,0.95)'; ctx.fillText('?', c[0], c[1] + Math.sin(t * 4) * IS * 0.08); ctx.restore(); });
}
function dgCoinStack(x, y, z, n, sd) { for (let i = 0; i < n; i++) icyl(x + (hash(i, sd) - 0.5) * 0.03, y, z + i * 0.045, 0.13, 0.045, i % 3 ? [236, 184, 52] : [250, 214, 96], { lw: Math.max(0.25, IS * 0.01) }); }
function dgMintRoom(t) {
  const b = clamp(sv('mtB', 0)); if (b <= 0.001) { dgMintGhost(t); return; }
  const A = DGMT, cx = (A.x0 + A.x1) / 2, clipW = dgMintClip(), clipS = dgScreen(clipW), dig = clamp(b / 0.35), bld = clamp((b - 0.35) / 0.35), prop = clamp((b - 0.7) / 0.3),
    fire = clamp(sv('mtFire', prop)), dw = clamp(sv('mtDw', 0)), pr = sv('mtPress', t * 0.9), pile = clamp(sv('mtPile', 0.3)), fl = 0.85 + 0.15 * Math.sin(t * 11) * Math.sin(t * 7.3);
  const ph = ((pr % 1) + 1) % 1, down = ph < 0.6 ? 0.5 - 0.5 * Math.cos(ph / 0.6 * PI) : 1 - clamp((ph - 0.6) / 0.4), hit = ph >= 0.6 && ph < 0.78 ? 1 - (ph - 0.6) / 0.18 : 0;   // the screw comes down, strikes at 0.6, rises
  ctx.save(); ipath(clipS); ctx.clip();
  if (dig < 0.999) { const c = ip(cx, A.y0 * 0.6, A.zf + 1.6), R = IS * 8 * fgE3(dig) + 2; ctx.beginPath(); ctx.arc(c[0], c[1], R, 0, 7); ctx.clip(); }
  ctx.fillStyle = '#100c08'; ctx.fillRect(0, 0, vw, vh); const bw = fgE3(bld);
  dgPY(A.y0, () => { dgRaw(A.x0, A.x1, A.zf, A.zc, 9901); if (bld > 0) dgBricks(A.x0, A.x1, A.zf, lerp(A.zf, A.zc, bw), 0.8, 0.4, 9911, [128, 100, 70], 0.84);
    if (prop > 0.01) { const e = eOutBack(prop, 1.3);
      ctx.save(); ctx.translate(A.x0 + 1.5, A.zf + 3.3); ctx.scale(e, e); ctx.beginPath(); ctx.arc(0, 0, 0.62, 0, 7); ctx.fillStyle = '#c99a32'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.05; ctx.stroke();   // a giant coin on the wall
      ctx.beginPath(); ctx.arc(0, 0, 0.5, 0, 7); ctx.strokeStyle = '#8a6418'; ctx.lineWidth = 0.04; ctx.stroke(); ctx.scale(1, -1); ctx.font = '400 0.62px Anton'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#7a5410'; ctx.fillText('Z', 0, 0.03); ctx.restore(); }
    const g = ctx.createLinearGradient(0, A.zf + 2, 0, A.zc); g.addColorStop(0, 'rgba(6,4,2,0)'); g.addColorStop(1, 'rgba(6,4,2,0.5)'); ctx.fillStyle = g; ctx.fillRect(A.x0, A.zf + 2, A.x1 - A.x0, A.zc - A.zf - 2); });
  dgPX(A.x0, () => { dgRaw(A.y0, 0, A.zf, A.zc, 9921); if (bld > 0) dgBricks(A.y0, 0, A.zf, lerp(A.zf, A.zc, bw), 0.8, 0.4, 9931, [116, 90, 64], 0.68); if (prop > 0.01) for (const z of [A.zf + 1.7, A.zf + 2.6]) { ctx.fillStyle = '#5a4030'; ctx.fillRect(A.y0 + 0.3, z, 2.2, 0.1); } });
  dgPZ(A.zf, () => { ctx.fillStyle = '#2a2018'; ctx.fillRect(A.x0, A.y0, A.x1 - A.x0, -A.y0); if (bld > 0.2) for (let j = 0, y = A.y0; y < -0.05; j++, y += 0.9) for (let i = 0, x = A.x0 - (j % 2) * 0.45; x < A.x1; i++, x += 0.9) { const a = Math.max(x, A.x0), c = Math.min(x + 0.9, A.x1); if (c - a < 0.1) continue; ctx.fillStyle = rgbk([116, 92, 70], 0.8 + 0.2 * hash(i * 31 + j, 9941)); ctx.fillRect(a + 0.04, y + 0.04, c - a - 0.08, 0.82); } });
  const items = [], add = (k, fn) => items.push({ k, fn }); let die = null, mouth = null;
  if (prop > 0.01) { const e = eOutBack(prop, 1.3);
    for (const [i, z] of [[0, A.zf + 1.8], [1, A.zf + 2.7]]) add(A.x0 + A.y0 + 0.6, () => { for (let k = 0; k < 4; k++) dgCoinStack(A.x0 + 0.18, A.y0 + 0.55 + k * 0.5, z, Math.round((3 + 4 * hash(k + i * 7, 9951)) * e), 9952 + k + i * 9); });
    add(MTPR.x + MTPR.y, () => { const { x, y } = MTPR, z = A.zf, H = 2.2 * e, bar = 1.3;                                                                       // the screw press
      ibox(x - 0.8, y - 0.55, z, x + 0.8, y + 0.55, z + 0.45, [92, 70, 52], { lw: Math.max(0.3, IS * 0.025) });                                                    // the base
      for (const dx of [-0.62, 0.48]) ibox(x + dx, y - 0.2, z + 0.45, x + dx + 0.18, y + 0.2, z + H, [110, 80, 54], { lw: Math.max(0.3, IS * 0.025) });          // the posts
      ibox(x - 0.75, y - 0.28, z + H, x + 0.75, y + 0.28, z + H + 0.35, [70, 70, 78], { lw: Math.max(0.3, IS * 0.025) });                                         // the iron crosshead
      ibox(x - 0.22, y - 0.22, z + 0.45, x + 0.22, y + 0.22, z + 0.62, [180, 150, 70], { lw: Math.max(0.3, IS * 0.02) }); die = ip(x, y, z + 0.64);                // the die, a blank on it
      const sz = z + 0.64 + 0.05 + 0.7 * (1 - down) * e, top = z + H + 0.35;                                                                                       // the screw and its ram
      const s0 = ip(x, y, top + 0.5), s1 = ip(x, y, sz + 0.2); line([s0, s1], '#3a3a44', Math.max(1, IS * 0.16)); for (let k = 0; k < 9; k++) { const q = ip(x, y, lerp(sz + 0.2, top + 0.5, k / 9) + 0.04 * Math.sin(pr * 2 * PI)); line([[q[0] - IS * 0.08, q[1] + IS * 0.03], [q[0] + IS * 0.08, q[1] - IS * 0.03]], '#8a8a96', Math.max(0.4, IS * 0.03)); }
      ibox(x - 0.16, y - 0.16, sz, x + 0.16, y + 0.16, sz + 0.22, [96, 96, 108], { lw: Math.max(0.3, IS * 0.02) });
      const an = 0.9 * Math.sin(ph * 2 * PI) - 0.3, c = [x, y, top + 0.42], e0 = [x + Math.cos(an) * bar, y + Math.sin(an) * bar * 0.55, top + 0.42], e1 = [x - Math.cos(an) * bar, y - Math.sin(an) * bar * 0.55, top + 0.42];   // the swinging bar
      line([ip(...e1), ip(...e0)], '#4a4a54', Math.max(1, IS * 0.1)); for (const q of [e0, e1]) isph(q, 0.24, [64, 64, 72], { lw: Math.max(0.3, IS * 0.02) }); isph(c, 0.16, [90, 90, 100], { lw: 0.3 }); });
    add(MTCR.x + MTCR.y - 0.2, () => { const { x, y } = MTCR, z = A.zf;                                                                                           // the crucible furnace
      ibox(x - 0.75, y - 0.6, z, x + 0.75, y + 0.6, z + 1.0 * e, [124, 86, 66], { lw: Math.max(0.3, IS * 0.025) }); icyl(x, y, z + 1.0 * e, 0.42, 0.42, [70, 64, 66], { lw: Math.max(0.3, IS * 0.02) });
      const p = ip(x, y, z + 1.0 * e + 0.42); mouth = p; ctx.beginPath(); ctx.ellipse(p[0], p[1], IS * 0.42 * IRS * C30 * 1.1, IS * 0.42 * IRS * C30 * 1.1 * 0.577, 0, 0, 7);
      const g = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], IS * 0.4); g.addColorStop(0, `rgba(255,${(235 + 20 * fl) | 0},150,${0.5 + 0.5 * fire})`); g.addColorStop(1, `rgba(240,140,20,${0.4 + 0.6 * fire})`); ctx.fillStyle = fire > 0.02 ? g : '#2a2220'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(0.4, IS * 0.025); ctx.stroke();
      const m0 = ip(x - 0.45, y + 0.61, z + 0.15), m1 = ip(x + 0.45, y + 0.61, z + 0.15), mt = ip(x, y + 0.61, z + 0.7 * e); ctx.beginPath(); ctx.moveTo(m0[0], m0[1]); ctx.lineTo(m1[0], m1[1]); ctx.quadraticCurveTo(m1[0], mt[1], mt[0], mt[1]); ctx.quadraticCurveTo(m0[0], mt[1], m0[0], m0[1]); ctx.closePath(); ctx.fillStyle = fire > 0.02 ? `rgba(255,${(130 + 70 * fl) | 0},40,${0.5 + 0.5 * fire})` : '#1a1210'; ctx.fill(); ctx.stroke(); });
    add(MTCR.x + 1.1 + MTCR.y + 0.45, () => { const x = MTCR.x + 1.1, y = MTCR.y + 0.45, z = A.zf; ibox(x - 0.5, y - 0.22, z, x + 0.5, y + 0.22, z + 0.12, [60, 56, 60], { lw: 0.3 });     // the ingot mould, gold in it
      for (let k = 0; k < 3; k++) { const q = [[x - 0.4 + k * 0.29, y - 0.16, z + 0.125], [x - 0.18 + k * 0.29, y - 0.16, z + 0.125], [x - 0.18 + k * 0.29, y + 0.16, z + 0.125], [x - 0.4 + k * 0.29, y + 0.16, z + 0.125]]; ipath(q.map(v => ip(...v))); ctx.fillStyle = k === 2 ? `rgba(255,${(190 + 50 * fl) | 0},70,${0.6 + 0.4 * fire})` : '#e8b83a'; ctx.fill(); } });
    add(A.x0 + 0.9 - 2.1, () => dgChest(A.x0 + 0.9, -2.1, A.zf, e, 9961, 1));
    add(MTHP.x + MTHP.y, () => dgHeap(MTHP.x, MTHP.y, A.zf, 0.55 + 0.55 * pile, (0.2 + 0.75 * pile) * e, 9971, t, 1));
  }
  if (dw > 0.01) { const a = clamp(dw * 1.5);                                                                                                                      // the smiths: one swings the bar, one pours
    add(MTPR.x + 1.0 + MTPR.y + 0.6, () => { const e = dgDwarfU([MTPR.x + 1.0, MTPR.y + 0.6, A.zf], { f: -1, sw: 0.35 + 0.25 * Math.sin(ph * 2 * PI), a, k: 1.05, ham: 0 }); if (e) dgEmitC(clipS, () => glow16(e, IS * 0.45, '120,255,140', 0.8 * a)); });
    add(MTCR.x + 0.9 + MTCR.y - 0.45, () => { const e = dgDwarfU([MTCR.x + 0.95, MTCR.y - 0.5, A.zf], { f: -1, sw: 0.12 + 0.06 * Math.sin(t * 2.2), a, k: 1.0, ham: 0 }); if (e) dgEmitC(clipS, () => glow16(e, IS * 0.45, '120,255,140', 0.8 * a)); }); }
  if (typeof dgActors === 'function') for (const a of dgActors('mint', t)) items.push(a);
  items.sort((a, c) => a.k - c.k); for (const it of items) it.fn();
  if (dw > 0.01 && die && hit > 0.01) dgEmit(() => { glow16(die, IS * 1.5 * hit, '255,220,120', 0.75 * hit); for (let i = 0; i < 14; i++) { const an = -PI * hash(i, 9991 + Math.floor(pr)), r = IS * (0.3 + 1.2 * (1 - hit)) * (0.5 + hash(i, 9992)); ctx.beginPath(); ctx.arc(die[0] + Math.cos(an) * r, die[1] + Math.sin(an) * r * 0.7, Math.max(0.6, IS * 0.045), 0, 7); ctx.fillStyle = `rgba(255,${(210 + 40 * hash(i, 9993)) | 0},110,${hit})`; ctx.fill(); } });
  if (dw > 0.01 && prop > 0.5) { const P = [MTPR.x + 0.2, MTPR.y + 0.3, A.zf + 0.7]; dgEmitC(clipS, () => { for (let i = 0; i < 3; i++) { const u = ((pr - 0.6 + i) % 3 + 3) % 3; if (u > 1) continue;      // a fresh coin flies from the die to the heap
      const q = [lerp(P[0], MTHP.x, u), lerp(P[1], MTHP.y, u), P[2] + 1.6 * Math.sin(u * PI) - 0.3 * u], s = ip(...q), fl2 = Math.abs(Math.sin(t * 16 + i)); ctx.beginPath(); ctx.ellipse(s[0], s[1], IS * 0.11, IS * 0.11 * (0.25 + 0.75 * fl2), 0, 0, 7); ctx.fillStyle = fl2 > 0.7 ? '#fff1a6' : '#f2b827'; ctx.fill(); ctx.strokeStyle = 'rgba(90,50,0,0.8)'; ctx.lineWidth = Math.max(0.4, IS * 0.015); ctx.stroke(); } }); }
  const ky = clamp(sv('mtKey', 0)); if (ky > 0.01) { const no = clamp(sv('mtNo', 0)), c = ip(cx + 0.2, -0.6, A.zf + 1.9 + 0.1 * Math.sin(t * 2)), dx = IS * 0.25 * Math.sin(no * PI * 6) * (1 - no);   // the red key, and a "no" shake
    dgEmit(() => { glow16(c, IS * (1.3 + 0.4 * Math.sin(t * 5)), '255,40,60', 0.75 * ky); dgKeyS(c[0] + dx, c[1], IS * 1.25 * ky, ky, 0.25 * Math.sin(t * 1.7)); }); }
  if (dig < 0.999 || (bld > 0 && bld < 0.999)) for (let i = 0; i < 26; i++) { const u = (t * 0.6 + hash(i, 9995)) % 1, q = ip(A.x0 + (A.x1 - A.x0) * hash(i, 9996), A.y0 * hash(i, 9997), A.zf + 0.6 + 3 * hash(i, 9998) + 1.2 * u); ctx.beginPath(); ctx.arc(q[0], q[1], IS * (0.05 + 0.08 * u), 0, 7); ctx.fillStyle = `rgba(180,170,160,${0.35 * (1 - u)})`; ctx.fill(); }
  ctx.restore();
  if (dig > 0.05) dgLight(ip(cx - 0.8, -1.4, A.zf + 1.8), IS * 7.5, [255, 200, 120], 0.5 * dig, [clipS]);
  if (prop > 0.05) { dgLight(ip(A.x0 + 0.3, -1.4, A.zf + 2.6), IS * 4, [255, 190, 120], 0.45 * prop, [clipS]); dgLight(ip(MTPR.x, MTPR.y + 0.4, A.zf + 1.0), IS * 3.5, [255, 210, 150], 0.5 * prop, [clipS]); }
  if (prop > 0.05) dgLight(ip(MTHP.x, MTHP.y, A.zf + 0.8), IS * 4.5, [255, 210, 110], 0.55 * prop, [clipS]);
  if (fire > 0.01 && mouth) { dgLight([mouth[0], mouth[1]], IS * 7, [255, 170, 60], 0.9 * fire * fl, [clipS]); dgEmitC(clipS, () => glow16(mouth, IS * 1.6, '255,190,80', 0.55 * fire * fl)); }
  ipath(clipS); ctx.strokeStyle = 'rgba(8,8,20,0.85)'; ctx.lineWidth = Math.max(0.5, IS * 0.032); ctx.lineJoin = 'round'; ctx.stroke();
}
