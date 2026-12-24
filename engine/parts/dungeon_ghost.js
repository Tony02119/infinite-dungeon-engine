
// =================================================================== INFINITE DUNGEON - Day 19 (19 Dec 2026): the ghost, the wizard's tower and its winged cat, the red key
// Votes of Day 18: Instagram jadddarkazanli (28 likes): "Can I be a wizard and have a mythical creature in my own room" (with a GIF: a cat in a tie, "Greetings twin.").
//   TikTok luutje (4 likes): "make a ghost that scares everyone away".
// Everything happens outside, at the gate (hook dgTopG19 in dgTopG). Positions in the cave frame: s across the avenue (+ = screen right), d along it (toward us), h up.
// ST keys:
//   ghA (0..1 the ghost)  ghS ghD ghH (where it floats)  ghScream (0..1 its mouth, rings of sound)  ghK (size, 1)
//   hdA (0..1 the last dead player, the one with the red key)  hdD (his distance along the avenue)  hdRun (0..1 running)  hdKey (0..1 he holds the key up)  hdFear (0..1)
//   kyG (0..1 the red key lying on the stones, where he dropped it: KYP)
//   wzB (0..1 the wizard's tower rises, left of the gate)  wzA (0..1 the wizard in the window)  wzCast (0..1 his staff glows)
//   ctA (0..1 the winged cat)  ctFly (0..1: 0 on the balcony, 0.5 at the key, 1 at Zero on the wall; it carries the key after 0.5)  zKey (0..1 the key in Zero's hand)
//   gmG (0..1 the red gem of the doors flares: the hidden clue)
const WZT = [-6.0, 4.4];                                                                        // the tower: s, d
const KYP = [-0.6, 12.8];                                                                       // the key on the stones
function gtV(s, d, h) { return ip(...gtW(s, d, h || 0)); }

function dgGhost19(c, k, a, scr, t) {                                                           // screen point c (the middle of its head), size k (px per unit)
  if (a <= 0.01) return; ctx.save(); ctx.globalAlpha = a;
  const sw = Math.sin(t * 2.2), w = 1.6 * k, h = 3.2 * k;
  ctx.beginPath(); ctx.moveTo(c[0] - w, c[1]); ctx.bezierCurveTo(c[0] - w, c[1] - 1.9 * k, c[0] + w, c[1] - 1.9 * k, c[0] + w, c[1]);                                         // the sheet
  ctx.bezierCurveTo(c[0] + w * 1.1, c[1] + h * 0.5, c[0] + w * 0.9 + sw * 0.3 * k, c[1] + h * 0.8, c[0] + w * 0.7 + sw * 0.5 * k, c[1] + h);
  for (let i = 0; i < 5; i++) { const x0 = c[0] + w * 0.7 - i * w * 0.35, x1 = x0 - w * 0.35, y = c[1] + h + (i % 2 ? -0.35 : 0.1) * k + Math.sin(t * 3 + i) * 0.15 * k; ctx.quadraticCurveTo((x0 + x1) / 2, y + 0.5 * k, x1 + sw * 0.4 * k, y); }
  ctx.bezierCurveTo(c[0] - w * 0.9, c[1] + h * 0.7, c[0] - w * 1.1, c[1] + h * 0.4, c[0] - w, c[1]); ctx.closePath();
  const g = ctx.createLinearGradient(0, c[1] - 1.5 * k, 0, c[1] + h); g.addColorStop(0, 'rgba(236,246,255,0.95)'); g.addColorStop(0.6, 'rgba(190,220,255,0.8)'); g.addColorStop(1, 'rgba(150,190,255,0.2)'); ctx.fillStyle = g; ctx.fill();
  ctx.strokeStyle = 'rgba(40,60,110,0.6)'; ctx.lineWidth = Math.max(1, k * 0.06); ctx.stroke();
  for (const s of [-1, 1]) { ctx.beginPath(); ctx.moveTo(c[0] + s * w * 0.9, c[1] + 0.6 * k); ctx.quadraticCurveTo(c[0] + s * w * (1.6 + 0.4 * scr), c[1] + (0.2 - 0.9 * scr) * k, c[0] + s * w * (1.9 + 0.5 * scr), c[1] + (0.6 - 1.6 * scr) * k); ctx.strokeStyle = 'rgba(220,236,255,0.85)'; ctx.lineWidth = k * 0.45; ctx.lineCap = 'round'; ctx.stroke(); }   // the arms
  for (const s of [-1, 1]) { ctx.beginPath(); ctx.ellipse(c[0] + s * 0.58 * k, c[1] - 0.75 * k, 0.24 * k, (0.34 + 0.1 * scr) * k, s * 0.2, 0, 7); ctx.fillStyle = '#121a30'; ctx.fill(); }   // hollow eyes
  ctx.beginPath(); ctx.ellipse(c[0], c[1] + 0.55 * k, (0.25 + 0.3 * scr) * k, (0.18 + 0.6 * scr) * k, 0, 0, 7); ctx.fillStyle = '#121a30'; ctx.fill();
  ctx.restore();
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow16(c, 3.2 * k, '160,200,255', 0.35 * a); for (const s of [-1, 1]) glow16([c[0] + s * 0.58 * k, c[1] - 0.75 * k], 0.5 * k, '120,200,255', 0.6 * a);
  if (scr > 0.05) for (let i = 0; i < 4; i++) { const u = (t * 1.6 + i / 4) % 1; ctx.beginPath(); ctx.ellipse(c[0], c[1] + 0.7 * k, k * (1 + 5 * u), k * (0.6 + 3 * u), 0, -0.6, PI + 0.6); ctx.strokeStyle = `rgba(200,230,255,${0.6 * (1 - u) * scr * a})`; ctx.lineWidth = Math.max(1, k * 0.12); ctx.stroke(); }
  ctx.restore();
}

function dgCat19(c, k, t, o) {                                                                  // the winged black cat in a tie; c = the middle of its body
  const fl = clamp(o.fly || 0), f = o.f || 1, flap = fl > 0.02 ? Math.sin(t * 22) : 0.25 * Math.sin(t * 2);
  ctx.save(); ctx.translate(c[0], c[1]); ctx.scale(k * f, k);
  for (const s of [-1, 1]) { ctx.save(); ctx.translate(s * 0.15, -0.25); ctx.rotate(s * (-0.5 - 0.6 * flap)); ctx.beginPath(); ctx.moveTo(0, 0); ctx.quadraticCurveTo(s * 0.7, -0.6, s * 1.25, -0.25); ctx.quadraticCurveTo(s * 0.95, -0.05, s * 1.05, 0.12); ctx.quadraticCurveTo(s * 0.7, 0.02, s * 0.75, 0.25); ctx.quadraticCurveTo(s * 0.4, 0.1, 0, 0.1); ctx.closePath();
    ctx.fillStyle = '#f2ecff'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.05; ctx.stroke(); ctx.restore(); }                                                       // white feathered wings
  ctx.beginPath(); ctx.moveTo(0.45, 0.2); ctx.quadraticCurveTo(0.95, 0.05, 0.85, -0.45); ctx.strokeStyle = '#141018'; ctx.lineWidth = 0.13; ctx.lineCap = 'round'; ctx.stroke();       // the tail
  ctx.beginPath(); ctx.ellipse(0.1, 0.1, 0.5, 0.36, 0, 0, 7); ctx.fillStyle = '#1a1520'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.05; ctx.stroke();               // the body
  ctx.beginPath(); ctx.ellipse(-0.3, -0.25, 0.36, 0.32, 0, 0, 7); ctx.fill(); ctx.stroke();                                                                                        // the head
  for (const s of [-1, 1]) { ctx.beginPath(); ctx.moveTo(-0.3 + s * 0.12, -0.5); ctx.lineTo(-0.3 + s * 0.3, -0.72); ctx.lineTo(-0.3 + s * 0.32, -0.42); ctx.closePath(); ctx.fillStyle = '#1a1520'; ctx.fill(); ctx.stroke(); }
  for (const s of [-1, 1]) { ctx.beginPath(); ctx.ellipse(-0.3 + s * 0.14, -0.27, 0.08, 0.1, 0, 0, 7); ctx.fillStyle = '#ffe14a'; ctx.fill(); ctx.beginPath(); ctx.ellipse(-0.3 + s * 0.14, -0.27, 0.025, 0.08, 0, 0, 7); ctx.fillStyle = '#120c04'; ctx.fill(); }
  ctx.beginPath(); ctx.moveTo(-0.42, -0.04); ctx.lineTo(-0.18, -0.04); ctx.lineTo(-0.3, 0.04); ctx.closePath(); ctx.fillStyle = '#f4f0f8'; ctx.fill();                            // the white collar
  ctx.beginPath(); ctx.moveTo(-0.3, 0.02); ctx.lineTo(-0.36, 0.08); ctx.lineTo(-0.3, 0.34); ctx.lineTo(-0.24, 0.08); ctx.closePath(); ctx.fillStyle = '#d0283a'; ctx.fill(); ctx.strokeStyle = 'rgba(60,0,10,0.8)'; ctx.lineWidth = 0.025; ctx.stroke();   // the red tie
  const m = ctx.getTransform(), mouth = [(m.a * -0.55 + m.c * -0.12 + m.e) / dpr, (m.b * -0.55 + m.d * -0.12 + m.f) / dpr];
  ctx.restore(); return mouth;
}
function dgKey19(c, s, a, rot) { if (a <= 0.01) return; ctx.save(); ctx.translate(c[0], c[1]); ctx.rotate(rot || 0); ctx.globalAlpha = a; ctx.fillStyle = '#ff3b45'; ctx.strokeStyle = '#4a0408'; ctx.lineWidth = Math.max(0.8, s * 0.06);
  ctx.beginPath(); ctx.arc(-s * 0.55, 0, s * 0.3, 0, 7); ctx.moveTo(-s * 0.4, 0); ctx.arc(-s * 0.55, 0, s * 0.13, 0, 7, true); ctx.fill('evenodd'); ctx.stroke();
  ctx.fillRect(-s * 0.28, -s * 0.07, s * 0.95, s * 0.14); ctx.strokeRect(-s * 0.28, -s * 0.07, s * 0.95, s * 0.14); ctx.fillRect(s * 0.42, s * 0.05, s * 0.12, s * 0.2); ctx.fillRect(s * 0.6, s * 0.05, s * 0.08, s * 0.14); ctx.restore();
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow16(c, s * 2.0, '255,40,50', 0.9 * a); ctx.restore(); }

function dgTower19(t, b, wa, cast) {                                                            // the wizard's tower: a round stone tower, a pointed roof of stars, a window with a balcony
  const [s0, d0] = WZT, R = 1.35, H = 7.2 * fgE3(b), base = gtV(s0, d0, 0), rx = IS * R * 1.22, ry = rx * 0.5, top = gtV(s0, d0, H);
  if (b <= 0.01) return null;
  ctx.save(); ctx.beginPath(); ctx.rect(base[0] - rx * 2, top[1] - IS * 8, rx * 4, base[1] - top[1] + IS * 8 + ry); ctx.clip();
  const g = ctx.createLinearGradient(base[0] - rx, 0, base[0] + rx, 0); g.addColorStop(0, '#5a5870'); g.addColorStop(0.45, '#8a88a4'); g.addColorStop(1, '#3a3850');
  ctx.beginPath(); ctx.moveTo(top[0] - rx, top[1]); ctx.lineTo(base[0] - rx, base[1]); ctx.ellipse(base[0], base[1], rx, ry, 0, PI, 0, true); ctx.lineTo(top[0] + rx, top[1]); ctx.closePath(); ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(1, IS * 0.05); ctx.stroke();
  ctx.strokeStyle = 'rgba(30,28,44,0.35)'; ctx.lineWidth = Math.max(0.6, IS * 0.03);
  for (let r = 1; r < H / 0.6; r++) { const y = base[1] - (base[1] - top[1]) * r * 0.6 / H; ctx.beginPath(); ctx.ellipse(base[0], y, rx, ry, 0, 0.1, PI - 0.1); ctx.stroke(); for (let j = 0; j < 4; j++) { const x = base[0] + rx * Math.cos(0.4 + j * 0.75 + (r % 2) * 0.35); ctx.beginPath(); ctx.moveTo(x, y + ry * 0.4); ctx.lineTo(x, y + ry * 0.4 - IS * 0.6 * 0); ctx.stroke(); } }
  ctx.restore();
  if (H < 5.5) return null;
  const wy = gtV(s0, d0 + R * 0.8, H - 2.2), ww = IS * 0.95, wh = IS * 1.7;                                                                 // the window, facing us
  ctx.beginPath(); ctx.moveTo(wy[0] - ww, wy[1]); ctx.lineTo(wy[0] - ww, wy[1] - wh); ctx.arc(wy[0], wy[1] - wh, ww, PI, 0); ctx.lineTo(wy[0] + ww, wy[1]); ctx.closePath();
  const gw = ctx.createLinearGradient(0, wy[1] - wh - ww, 0, wy[1]); gw.addColorStop(0, '#2a1850'); gw.addColorStop(1, '#5a3890'); ctx.fillStyle = gw; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(1, IS * 0.06); ctx.stroke();
  for (let i = 0; i < 6; i++) { ctx.beginPath(); ctx.arc(wy[0] + (hash(i, 9411) - 0.5) * ww * 1.5, wy[1] - wh * 1.3 * hash(i, 9412), Math.max(0.6, IS * 0.05), 0, 7); ctx.fillStyle = 'rgba(255,240,180,0.8)'; ctx.fill(); }
  let staff = null;
  if (wa > 0.01) { ctx.save(); ctx.globalAlpha = wa; const c = [wy[0] - IS * 0.25, wy[1] - IS * 0.1], k = IS * 0.66;                                          // the wizard, leaning out
    ctx.beginPath(); ctx.moveTo(c[0] - 0.75 * k, c[1]); ctx.quadraticCurveTo(c[0] - 0.7 * k, c[1] - 1.6 * k, c[0], c[1] - 1.75 * k); ctx.quadraticCurveTo(c[0] + 0.7 * k, c[1] - 1.6 * k, c[0] + 0.75 * k, c[1]); ctx.closePath(); ctx.fillStyle = '#7a5ae8'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(1, k * 0.06); ctx.stroke();
    for (let i = 0; i < 5; i++) { ctx.beginPath(); ctx.arc(c[0] + (hash(i, 9421) - 0.5) * k, c[1] - 0.3 * k - hash(i, 9422) * 1.2 * k, k * 0.05, 0, 7); ctx.fillStyle = '#ffd43b'; ctx.fill(); }
    ctx.beginPath(); ctx.arc(c[0], c[1] - 2.0 * k, 0.32 * k, 0, 7); ctx.fillStyle = '#e8c8a8'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(0.8, k * 0.05); ctx.stroke();
    for (const s of [-1, 1]) { ctx.beginPath(); ctx.arc(c[0] + s * 0.11 * k, c[1] - 2.02 * k, k * 0.04, 0, 7); ctx.fillStyle = '#1a1020'; ctx.fill(); }
    ctx.beginPath(); ctx.arc(c[0], c[1] - 1.9 * k, k * 0.1, 0.2, PI - 0.2); ctx.strokeStyle = '#5a2a20'; ctx.lineWidth = Math.max(0.6, k * 0.04); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(c[0] - 0.62 * k, c[1] - 2.15 * k); ctx.lineTo(c[0] + 0.62 * k, c[1] - 2.15 * k); ctx.lineTo(c[0] + 0.2 * k + 0.1 * k * Math.sin(t), c[1] - 3.3 * k); ctx.closePath(); ctx.fillStyle = '#7a5ae8'; ctx.fill(); ctx.stroke();   // the hat
    ctx.beginPath(); ctx.ellipse(c[0], c[1] - 2.15 * k, 0.7 * k, 0.14 * k, 0, 0, 7); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.arc(c[0] + 0.05 * k, c[1] - 2.7 * k, k * 0.07, 0, 7); ctx.fillStyle = '#ffd43b'; ctx.fill();
    const sx = c[0] + 0.95 * k, sy = c[1] - 2.6 * k; line([[c[0] + 0.85 * k, c[1] + 0.2 * k], [sx, sy]], '#6a4a2a', Math.max(1.2, k * 0.12));                 // the staff
    ctx.beginPath(); ctx.arc(c[0] + 0.55 * k, c[1] - 1.0 * k, k * 0.14, 0, 7); ctx.fillStyle = '#e8c8a8'; ctx.fill(); staff = [sx, sy];
    ctx.restore();
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.beginPath(); ctx.arc(staff[0], staff[1], IS * 0.16, 0, 7); ctx.fillStyle = 'rgba(200,140,255,0.95)'; ctx.fill(); glow16(staff, IS * (0.8 + 1.4 * cast), '190,120,255', (0.5 + 0.5 * cast) * wa); ctx.restore(); }
  const bal = gtV(s0, d0 + R * 0.95, H - 2.2); ctx.beginPath(); ctx.ellipse(bal[0], bal[1], IS * 1.4, IS * 0.45, 0, 0, PI); ctx.lineTo(bal[0] - IS * 1.4, bal[1] - IS * 0.1); ctx.ellipse(bal[0], bal[1] - IS * 0.1, IS * 1.4, IS * 0.45, 0, PI, 0, true); ctx.closePath(); ctx.fillStyle = '#6a6880'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(1, IS * 0.05); ctx.stroke();
  for (let i = 0; i < 7; i++) { const x = bal[0] - IS * 1.2 + i * IS * 0.4, y = bal[1] + IS * 0.4 * Math.sin(PI * i / 6); line([[x, y], [x, y - IS * 0.55]], '#4a4860', Math.max(1, IS * 0.07)); } line([[bal[0] - IS * 1.3, bal[1] - IS * 0.55], [bal[0] + IS * 1.3, bal[1] - IS * 0.55]], '#4a4860', Math.max(1, IS * 0.09));
  const rt = gtV(s0, d0, H), rp = gtV(s0, d0, H + 4.0 * fgE3(clamp((b - 0.8) / 0.2) || 0.0001));                                              // the roof
  ctx.beginPath(); ctx.moveTo(rt[0] - rx * 1.25, rt[1]); ctx.quadraticCurveTo(rt[0] - rx * 0.3, rt[1] - (rt[1] - rp[1]) * 0.5, rp[0] + IS * 0.4, rp[1]); ctx.quadraticCurveTo(rt[0] + rx * 0.4, rt[1] - (rt[1] - rp[1]) * 0.4, rt[0] + rx * 1.25, rt[1]); ctx.ellipse(rt[0], rt[1], rx * 1.25, ry * 1.25, 0, 0, PI); ctx.closePath();
  ctx.fillStyle = '#4a2a9a'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(1, IS * 0.05); ctx.stroke();
  for (let i = 0; i < 7; i++) { const u = hash(i, 9431), v = hash(i, 9432); ctx.beginPath(); ctx.arc(lerp(rt[0] - rx * (1 - v), rt[0] + rx * (1 - v), u), lerp(rt[1], rp[1], v * 0.85), Math.max(0.8, IS * 0.07), 0, 7); ctx.fillStyle = '#ffd43b'; ctx.fill(); }
  return { bal: [bal[0] + IS * 1.05, bal[1] - IS * 0.95] };
}

function dgTopG19(t) {
  const out = [];
  const b = clamp(sv('wzB', 0)), wa = clamp(sv('wzA', 0)), ca = clamp(sv('ctA', 0)), fly = clamp(sv('ctFly', 0)), zk = clamp(sv('zKey', 0)), kg = clamp(sv('kyG', 0));
  let bal = null;
  if (b > 0.01) out.push({ k: gtK(WZT[1]) + 0.2, fn: () => { const r = dgTower19(t, b, wa, clamp(sv('wzCast', 0))); if (r) bal = r.bal; if (ca > 0.01) cat(); } });
  const zt = gtV(0, 1.75, 6.8 + 1.35), keyOnGround = gtV(KYP[0], KYP[1], 0.08);
  const cat = () => { const B = bal || gtV(WZT[0] + 0.6, WZT[1] + 1.4, 5.6); let p, f = 1;
    if (fly <= 0.5) { const u = fgE3(fly / 0.5); p = [lerp(B[0], keyOnGround[0], u), lerp(B[1], keyOnGround[1] - IS * 0.4, u) - IS * 2.5 * Math.sin(PI * u)]; f = keyOnGround[0] < B[0] ? 1 : -1; }
    else { const u = fgE3((fly - 0.5) / 0.5); p = [lerp(keyOnGround[0], zt[0] - IS * 1.5, u), lerp(keyOnGround[1] - IS * 0.4, zt[1] - IS * 0.9, u) - IS * 2.0 * Math.sin(PI * u)]; f = 1; }
    const mouth = dgCat19(p, IS * 0.75, t, { fly: fly > 0.01 && fly < 0.99 ? 1 : 0, f }); if (fly > 0.5 && fly < 0.999) dgKey19([mouth[0] - IS * 0.2, mouth[1] + IS * 0.1], IS * 0.5, 1, 0.3); };
  if (b <= 0.01 && ca > 0.01) out.push({ k: 1e4, fn: cat });
  if (kg > 0.01 && fly < 0.5) out.push({ k: gtK(KYP[1]) + 0.05, fn: () => dgKey19(keyOnGround, IS * 0.55, kg, -0.4) });
  if (zk > 0.01) out.push({ k: 1e4 + 1, fn: () => dgKey19([zt[0] + IS * 0.55, zt[1] - IS * 0.6], IS * 0.55, zk, -0.9) });
  const ha = clamp(sv('hdA', 0)); if (ha > 0.01) { const d = sv('hdD', 13.4), W = gtW(-0.6, d), run = clamp(sv('hdRun', 0)), hk = clamp(sv('hdKey', 0));
    out.push({ k: gtK(d), fn: () => { dgStranger14(W, { t: t * (1 + 1.5 * run), a: ha, walk: run, hands: 0.55 * hk + 0.4 * clamp(sv('hdFear', 0)) }); if (hk > 0.01) { const c = ip(W[0], W[1], W[2] + 2.35); dgKey19(c, IS * 0.5, hk, -0.5); dgLight(c, IS * 4, [255, 40, 50], 0.9 * hk); } } }); }
  const ga = clamp(sv('ghA', 0)); if (ga > 0.01) { const d = sv('ghD', 11.5), s = sv('ghS', 1.2), h = sv('ghH', 3.2) + 0.25 * Math.sin(t * 1.8);
    out.push({ k: gtK(d) + 0.4, fn: () => { const c = gtV(s, d, h); dgGhost19(c, IS * 0.9 * sv('ghK', 1), ga, clamp(sv('ghScream', 0)), t); dgLight(c, IS * 8, [170, 210, 255], 0.9 * ga); } }); }
  const gm = clamp(sv('gmG', 0)); if (gm > 0.01) out.push({ k: 1e4 + 2, fn: () => { const c = gtV(0, GT.dd + 0.05, 5.75); ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow16(c, IS * 3.2, '255,30,50', gm); glow16(c, IS * 1.0, '255,200,200', gm); ctx.restore(); } });
  return out;
}
