// =================================================================== Day 17 additions (15 Nov 2026)
// THE CHOSEN ONE (top comment, @sasecrete): a girl found at dawn in the swamp by the wolves. She remembers nothing. The stag of light kneels before her.
// She touches a hurt wolf and her hands glow, for a second. In the oldest book about the dragon: her face, and four words, ONE OF THE KEYS.
// ST keys: built17 · bloom17 (0..1 white flowers round her) · bx16/by16 (where the beasts of the Black Forest stand, see day16.js)
// Unit: girl (k face sit kneel reach glow mark moving look)
let D17 = null;
function day17Data() {
  if (!D17) return;
  const d16 = C3.day16_count || 0;
  for (const h of H3) if (d16 && h.n - 5000 >= d16) { h.day = 17; h.k17 = h.n - 5000 - d16; }
  if (D16) D16.clear = (D16.clear || []).concat(D17.clear || []);
}
function drawGround17(t, box) {
  if (!D17) return;
  const [x, y] = D17.girl; if (!inBox(x, y, box, 400)) return;
  ell(x, y + 10, 230, 140); fs('rgba(84,104,62,0.85)'); ell(x + 20, y + 20, 160, 92); fs('rgba(110,132,80,0.8)');
  ell(x - 90, y + 60, 70, 34); fs('#5f7d78', 'rgba(40,60,50,0.8)', 2); ell(x - 96, y + 56, 40, 14); fs('rgba(190,220,215,0.45)');
  ell(x + 110, y - 40, 52, 24); fs('#5f7d78', 'rgba(40,60,50,0.8)', 2);
  for (let k = 0; k < 70; k++) { const a = hash(k, 1701) * 6.28, r = 120 + 110 * Math.sqrt(hash(k, 1702)), px = x + Math.cos(a) * r, py = y + 10 + Math.sin(a) * r * 0.6, h = 8 + 10 * hash(k, 1703);
    line([[px, py], [px + 2 * Math.sin(t + k), py - h]], k % 3 ? '#6d8a46' : '#8aa45a', 1.4); if (k % 4 === 0) { ell(px + 2 * Math.sin(t + k), py - h, 1.4, 3); fs('#7a5a2a'); } }
  ell(x, y + 4, 26, 12); fs('rgba(70,96,52,0.9)', 'rgba(40,60,30,0.7)', 1);                                       // the mossy hummock where she sits
  const b = sv('bloom17', 0);
  if (b > 0) for (let k = 0; k < 26; k++) { const a = hash(k, 1704) * 6.28, r = (10 + 50 * hash(k, 1705)) * clamp(b * 1.4), u = clamp(b * 1.6 - hash(k, 1706) * 0.6), px = x + Math.cos(a) * r, py = y + 6 + Math.sin(a) * r * 0.55;
    if (u <= 0) continue; for (let j = 0; j < 5; j++) { const q = j / 5 * 6.28; ell(px + Math.cos(q) * 1.6 * u, py + Math.sin(q) * 1.1 * u, 1.3 * u, 1 * u); fs('rgba(255,255,250,0.95)'); } ell(px, py, 0.8 * u, 0.7 * u); fs('#ffd84a'); }
}
function girl17(x, y, t, i, e) {                                                         // the lost girl: long pale-gold hair, a torn white dress, a faded blue shawl, bare feet
  const K = e.k || 1.7, f = face16(e), sit = e.sit ? 1 : 0, kn = e.kneel ? 1 : 0, gl = clamp(e.glow || 0), mk = clamp(e.mark || 0), rc = clamp(e.reach || 0), look = clamp(e.look || 0);
  const mv = e.moving ? 1 : 0, bob = mv ? Math.abs(Math.sin(t * 7 + i)) * 0.5 : 0.12 * Math.sin(t * 1.8 + i), Q = F16(x, y, K, f, e.z || 0), wv = Math.sin(t * 1.6 + i);
  const SKIN = '#f3d9c4', DRESS = [0.93, 0.92, 0.88], SHAWL = [0.42, 0.55, 0.72], HAIR = [0.96, 0.84, 0.56], EDGE = 'rgba(60,46,36,0.85)';
  ell(x + 0.5, y + 0.6, (sit ? 5.2 : 3.8) * K, 2 * K); fs('rgba(0,0,0,0.32)');
  let sh, hd, hip;
  if (sit) {                                                                              // sitting, hugging her knees, head on them
    hip = Q(-1.4, 1.2); const knee = Q(2.4, 4.4), ft = Q(4, 0.4); sh = Q(-0.6, 6.2); hd = Q(1.3 - 0.6 * look, 7.4 + 1.6 * look);
    poly([Q(-3.6, 0.2), ft, knee, Q(-0.8, 4.4)]); fs(css(DRESS), EDGE, 0.5 * K); ell(ft[0] + f * 0.6 * K, ft[1], 1.2 * K, 0.6 * K); fs(SKIN);
    const hb = Q(-0.4, 7.2); poly([hb, [hb[0] - f * 3 * K, hb[1] + 1 * K], Q(-3.6, 2 + wv * 0.2), Q(-1.6, 1.6)]); fs(css(HAIR), 'rgba(140,100,40,0.7)', 0.4 * K);
    poly([hip, sh, Q(1.4, 5.8), knee]); fs(css(DRESS.map(v => v * 0.92)), EDGE, 0.5 * K);
    poly([Q(-1.8, 6.6), Q(1.4, 6.6), Q(1.8, 4.2), Q(-1.6, 3.6)]); fs(css(SHAWL), css(SHAWL.map(v => v * 0.5)), 0.4 * K);
    line([Q(0, 6), Q(2.6, 5), Q(3, 3.2)], SKIN, 1.1 * K);
  } else {
    const top = kn ? 5.4 : 8;
    hip = Q(0, kn ? 2.4 : 4.6 + bob); sh = Q(kn ? 1.4 : 0, top + bob); hd = Q((kn ? 2.4 : 0.6) + 0.2 * f, top + 2.8 + bob - (kn ? 0.6 : 0) + 0.8 * look);
    const hb = [hd[0] - f * 0.6 * K, hd[1] - 0.4 * K];                                                                                    // hair at the back, long, moving
    poly([[hb[0] - f * 1.6 * K, hb[1] - 1.6 * K], [hb[0] + f * 1.2 * K, hb[1] - 1.8 * K], [hb[0] - f * (1 + 0.4 * wv) * K, hb[1] + 7.6 * K], [hb[0] - f * (3.4 + 0.6 * wv) * K, hb[1] + 6.4 * K]]); fs(css(HAIR), 'rgba(140,100,40,0.7)', 0.4 * K);
    if (kn) { const k0 = Q(-1.6, 0.6), k1 = Q(2.6, 2.2), ft = Q(3.4, 0); poly([Q(-3.4, 0.2), k0, hip, k1, ft, Q(1, 0)]); fs(css(DRESS), EDGE, 0.5 * K); }
    else { const s = mv ? Math.sin(t * 7 + i) : 0; poly([[hip[0] - 1.8 * K, hip[1]], [hip[0] + 1.8 * K, hip[1]], Q(2.6 + s * 0.4, 0.4), Q(0.8, -0.2), Q(-0.6, 0.5), Q(-2.6 - s * 0.4, 0.2)]); fs(css(DRESS), 'rgba(120,110,96,0.6)', 0.35 * K);
      for (let k = 0; k < 4; k++) { const p = Q(-2 + k * 1.4, 0.3 + (k % 2) * 0.4); line([p, [p[0] + 0.5 * K, p[1] + 1 * K]], 'rgba(150,140,120,0.7)', 0.4 * K); }
      ell(Q(-0.6 + s, 0)[0], Q(0, 0)[1], 0.9 * K, 0.45 * K); fs(SKIN); ell(Q(1.2 - s, 0)[0], Q(0, 0)[1], 0.9 * K, 0.45 * K); fs(SKIN); }
    poly([[hip[0] - 1.8 * K, hip[1]], [hip[0] + 1.8 * K, hip[1]], [sh[0] + 1.7 * K, sh[1]], [sh[0] - 1.7 * K, sh[1]]]); fs(css(DRESS), EDGE, 0.5 * K);
    poly([[sh[0] - 2.3 * K, sh[1] - 0.2 * K], [sh[0] + 2.3 * K, sh[1] - 0.2 * K], [sh[0] + 1.9 * K, sh[1] + 1.5 * K], [sh[0] - f * 0.3 * K, sh[1] + 2 * K], [sh[0] - 2.1 * K, sh[1] + 1.4 * K]]); fs(css(SHAWL), css(SHAWL.map(v => v * 0.5)), 0.4 * K);
    const hand = rc > 0 ? [lerp(sh[0] + f * 1.6 * K, sh[0] + f * 6.8 * K, rc), lerp(sh[1] + 3.6 * K, sh[1] + (kn ? 1.2 : 2.6) * K, rc)] : [sh[0] + f * 1.4 * K, sh[1] + 4.2 * K];
    line([[sh[0] + f * 1.6 * K, sh[1] + 0.6 * K], hand], SKIN, 1.05 * K); ell(hand[0], hand[1], 0.75 * K, 0.7 * K); fs(SKIN);
    line([[sh[0] - f * 1.6 * K, sh[1] + 0.6 * K], [sh[0] - f * 1.9 * K, sh[1] + 4 * K]], SKIN, 1 * K);
    e._hand = hand;
    if (e.apple) { ell(hand[0] + f * 0.5 * K, hand[1] - 0.4 * K, 0.95 * K, 0.95 * K); fs('#d8302a', '#5a1410', 0.3 * K); line([[hand[0] + f * 0.5 * K, hand[1] - 1.3 * K], [hand[0] + f * 0.8 * K, hand[1] - 2 * K]], '#4a3018', 0.3 * K); ell(hand[0] + f * 0.2 * K, hand[1] - 0.7 * K, 0.3 * K, 0.2 * K); fs('rgba(255,255,255,0.5)'); }
  }
  ell(hd[0], hd[1], 2.3 * K, 2.5 * K); fs(SKIN, 'rgba(110,70,50,0.8)', 0.45 * K);                                                         // the face
  ctx.beginPath(); ctx.ellipse(hd[0] - f * 0.2 * K, hd[1] - 0.5 * K, 2.6 * K, 2.4 * K, 0, PI, 2 * PI); ctx.closePath(); fs(css(HAIR), 'rgba(140,100,40,0.7)', 0.4 * K);
  poly([[hd[0] + f * 1.9 * K, hd[1] - 1.6 * K], [hd[0] + f * 2.4 * K, hd[1] + 2.4 * K], [hd[0] + f * 1.4 * K, hd[1] + 1 * K]]); fs(css(HAIR));
  if (!sit || look > 0.3) { const ey = [hd[0] + f * 1.0 * K, hd[1] + 0.1 * K]; ell(ey[0], ey[1], 0.36 * K, 0.42 * K); fs('#3a4a7a'); }
  if (mk > 0.02) { const m = [hd[0] + f * 0.5 * K, hd[1] - 1.1 * K]; poly([[m[0], m[1] - 0.8 * K], [m[0] + 0.45 * K, m[1]], [m[0], m[1] + 0.8 * K], [m[0] - 0.45 * K, m[1]]]); fs(`rgba(255,226,120,${mk})`); glow16(m, 6 * K, '255,220,120', 0.6 * mk); addLightP(m, 20, [1, 0.9, 0.6], 0.6 * mk); }
  if (gl > 0.02) { const p = e._hand || Q(3, 4), fl = 0.85 + 0.15 * Math.sin(t * 17);
    glow16(p, 18 * K * gl, '255,226,140', 0.6 * gl * fl); glow16(p, 5 * K, '255,250,220', 0.8 * gl); addLightP(p, 80 * gl, [1, 0.88, 0.55], 1.2 * gl);
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let k = 0; k < 10; k++) { const a = k / 10 * 2 * PI + t * 0.6, l = (8 + 6 * Math.sin(t * 5 + k)) * K * gl; line([p, [p[0] + Math.cos(a) * l, p[1] + Math.sin(a) * l * 0.8]], `rgba(255,236,170,${0.55 * gl})`, 0.7 * K); } ctx.restore();
    for (let k = 0; k < 8; k++) { const u = (t * 0.7 + hash(k, 1707)) % 1, a = hash(k, 1708) * 6.28; ell(p[0] + Math.cos(a) * 6 * K * u, p[1] - 12 * K * u, 0.6 * K, 0.6 * K); fs(`rgba(255,240,190,${gl * (1 - u)})`); } }
  return true;
}
function unit17(kind, x, y, t, i, extra) {
  extra = extra || {}; i = Math.abs(Math.round(i));
  if (kind === 'girl') return girl17(x, y, t, i, extra);
  return false;
}
