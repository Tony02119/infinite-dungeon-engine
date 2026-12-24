
// =================================================================== INFINITE DUNGEON - Day 16 (14 Dec 2026): the dark golem, the test of loyalty, the scrying orb
// Votes of Day 15: Instagram chanceinpantss (46 likes): "Hear him out, he must be another player. Perhaps a test of loyalty? Also should get a scrying orb for the
//   dungeon to see other places". TikTok Jim the juggler (4 likes, first comment): "add a dark magic golem protecting at the acid trap entrance".
// ST keys (cavern, drawn from dgAcidRoom):
//   dkA (0..1 the dark golem, on the left ledge where the bridge starts)  dkRune (0..1 its rune circle)  dkRise (0..1 it rises out of the floor)  dkAwake (0..1 violet eyes)
//   dkFire (0..1 violet cracks)  dkZap (0..1 violet sparks)  dkF (facing, default 1)  dkLook  dkPunch (as gPunch)
//   azA (0..1 Zero in the cavern, on the trap door)  azH (his height: falling out of the portal)  azF azFear azMouth azLook azLookY  (dungeon_acid.js)
// ST keys (Heart room, dgActorsR):
//   ahA (0..1 the stranger in the Heart room)  ahX ahY (default AHP, behind the lever)  ahF  ahRk (0..1 his hand goes to the knob of the lever)  ahHands
//   lvShake (0..1 the lever trembles)  lvLock (0..1 a chain and a padlock on the lever)  lvLockG (0..1 a glint on the padlock)
//   orA (0..1 the scrying orb: the pedestal rises, the glass fills)  orGlow (0..1)  orFlash (0..1 a burst when it wakes)  orV (the vision: 0 mist, 1 snowy peaks,
//     2 a castle with a red banner, 3 a village in a forest; between two integers it fades from one to the next)  orClue (0..1 the hidden clue: the gate from afar,
//     white figures walking toward it, their visors white)
//   blk16 (a flat list x, y, z, t0, x, y, z, t0...: a blink of violet light, 0.75 s: someone leaves or arrives through a portal)
const DKP = [-58.2, -3.15];                                                                     // the dark golem, on the left ledge, at the start of the bridge
const AHP = [-50.9, -1.75];                                                                    // the stranger at the lever
const ORB = [-46.35, -0.55];                                                                     // the scrying orb, in the Heart room, between Zero's place and the lever
const DKCOL = { st: '#3d3752', stD: '#272238', stL: '#524a6c', moss: '#7b3fe0', mossL: '#b37bff', mossD: '#3e1a7a', cry: '#c58cff', eye: '#efc4ff', eyeG: '205,120,255', fireG: '170,90,255', fireRGB: [196, 130, 255] };

function dgDarkGolem16(P, o) { const keep = Object.assign({}, GCOL); Object.assign(GCOL, DKCOL); try { return dgGolem(P, o); } finally { for (const k in DKCOL) if (!(k in keep)) delete GCOL[k]; Object.assign(GCOL, keep); } }

function dgRune16(c, R, a, t, rgb) {                                                             // a rune circle lying on the floor (screen centre c, radius R in px)
  if (a <= 0.01) return; ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round';
  const el = (r, a0, a1) => { ctx.beginPath(); ctx.ellipse(c[0], c[1], r, r * 0.5, 0, a0, a1); };
  el(R, 0, 7); ctx.strokeStyle = `rgba(${rgb},${0.9 * a})`; ctx.lineWidth = Math.max(1, R * 0.045); ctx.stroke();
  el(R * 0.78, 0, 7); ctx.lineWidth = Math.max(0.8, R * 0.025); ctx.stroke();
  const n = 8; for (let i = 0; i < n; i++) { const an = i / n * 2 * PI + t * 0.6, x = c[0] + Math.cos(an) * R * 0.89, y = c[1] + Math.sin(an) * R * 0.445; ctx.beginPath(); ctx.moveTo(x - R * 0.05, y - R * 0.05); ctx.lineTo(x, y + R * 0.03); ctx.lineTo(x + R * 0.05, y - R * 0.05); ctx.strokeStyle = `rgba(${rgb},${a})`; ctx.lineWidth = Math.max(0.8, R * 0.03); ctx.stroke(); }
  for (let i = 0; i < 5; i++) { const a0 = i / 5 * 2 * PI - t * 0.4, a1 = a0 + 4 * PI / 5; const p0 = [c[0] + Math.cos(a0) * R * 0.78, c[1] + Math.sin(a0) * R * 0.39], p1 = [c[0] + Math.cos(a1) * R * 0.78, c[1] + Math.sin(a1) * R * 0.39]; line([p0, p1], `rgba(${rgb},${0.55 * a})`, Math.max(0.7, R * 0.02)); }
  const g = ctx.createRadialGradient(c[0], c[1], 0, c[0], c[1], R); g.addColorStop(0, `rgba(${rgb},${0.35 * a})`); g.addColorStop(1, `rgba(${rgb},0)`); ctx.fillStyle = g; el(R, 0, 7); ctx.fill();
  ctx.restore();
}

function dgSparks16(c, R, a, t, rgb, sd) {                                                       // little violet lightning, jumping around a point
  if (a <= 0.01) return; ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineJoin = 'round'; const fr = Math.floor(t * 18);
  for (let j = 0; j < 4; j++) { const an = hash(j + fr * 7, sd) * 2 * PI, r0 = R * 0.3, r1 = R * (0.7 + 0.5 * hash(j + fr * 5, sd + 1)); ctx.beginPath();
    for (let i = 0; i <= 5; i++) { const u = i / 5, r = lerp(r0, r1, u), aa = an + (hash(i + j * 9 + fr * 3, sd + 2) - 0.5) * 0.6; const x = c[0] + Math.cos(aa) * r, y = c[1] + Math.sin(aa) * r * 0.8; i ? ctx.lineTo(x, y) : ctx.moveTo(x, y); }
    ctx.strokeStyle = `rgba(${rgb},${a * (0.6 + 0.4 * hash(j + fr, sd + 3))})`; ctx.lineWidth = Math.max(0.8, R * 0.025); ctx.stroke(); }
  ctx.restore();
}

// ---------------------------------------------------------------- in the cavern: the dark golem ('back'), the blinks ('fx')
function dgAcid16(t, clipS, stage) {
  const A = DGAC;
  if (stage === 'back') {
    const a = clamp(sv('dkA', 0)); if (a <= 0.01) return;
    const rn = clamp(sv('dkRune', 1)), rise = clamp(sv('dkRise', 1)), aw = clamp(sv('dkAwake', 1)), zap = clamp(sv('dkZap', 0)), c = ip(DKP[0], DKP[1], A.zf + 0.02), R = IS * 1.25;
    dgRune16(c, R, rn * a * (0.55 + 0.45 * (1 - aw * 0.5)), t, '190,110,255');
    dgLight(c, IS * 4.5, [170, 90, 255], (0.5 * rn + 0.5 * aw) * a, [clipS]);
    if (rise > 0.01) {
      const dz = (1 - fgE3(rise)) * 2.9, P = [DKP[0], DKP[1], A.zf - dz], fl = ip(DKP[0], DKP[1], A.zf);
      ctx.save(); if (dz > 0.01) { ctx.beginPath(); ctx.rect(fl[0] - IS * 4, fl[1] - IS * 8, IS * 8, IS * 8 + IS * 0.45); ctx.clip(); }
      dgDarkGolem16(P, { t, f: sv('dkF', 1), k: 1.22, a, carve: 1, awake: aw, fire: clamp(sv('dkFire', aw)), up: 1, look: sv('dkLook', 0), punch: sv('dkPunch', 0), clip: clipS });
      ctx.restore();
      if (rise < 0.98) { for (let i = 0; i < 16; i++) { const an = hash(i, 9701) * 2 * PI, u = (t * 0.9 + hash(i, 9702)) % 1, q = ip(DKP[0] + Math.cos(an) * (0.6 + 0.8 * u), DKP[1] + Math.sin(an) * (0.6 + 0.8 * u), A.zf + 0.2 + 0.9 * u);
        ctx.beginPath(); ctx.arc(q[0], q[1], IS * (0.08 + 0.12 * hash(i, 9703)), 0, 7); ctx.fillStyle = `rgba(150,140,170,${0.6 * (1 - u) * Math.sin(PI * rise)})`; ctx.fill(); } }
    }
    const zc = ip(DKP[0], DKP[1], A.zf + 1.6); if (zap > 0.01) dgEmitC(clipS, () => dgSparks16(zc, IS * 1.9, zap * a, t, '210,150,255', 9711));
    for (let i = 0; i < 7; i++) { const u = (t * 0.22 + hash(i, 9721)) % 1, q = ip(DKP[0] + 0.9 * Math.sin(i * 2.3 + u * 3), DKP[1] + 0.9 * Math.cos(i * 1.7), A.zf + 0.3 + 2.6 * u);   // dark smoke around him
      dgEmitC(clipS, () => { ctx.beginPath(); ctx.ellipse(q[0], q[1], IS * (0.25 + 0.35 * u), IS * (0.15 + 0.2 * u), 0, 0, 7); ctx.fillStyle = `rgba(120,60,200,${0.16 * Math.sin(PI * u) * a * aw})`; ctx.fill(); }); }
    return;
  }
  if (stage === 'fx') {
    const L = ST.blk16; if (!Array.isArray(L)) return;
    for (let i = 0; i + 3 < L.length; i += 4) { const x = L[i], y = L[i + 1], z = L[i + 2], t0 = L[i + 3], u = (t - t0) / 0.75; if (u < 0 || u > 1) continue; const p0 = ip(x, y, z), p1 = ip(x, y, z + 3.2), w = IS * (0.55 + 0.25 * Math.sin(PI * u)), al = Math.sin(PI * Math.min(1, u * 1.6));
      dgEmit(() => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createLinearGradient(p0[0], p0[1], p1[0], p1[1]); g.addColorStop(0, `rgba(235,215,255,${0.85 * al})`); g.addColorStop(1, 'rgba(170,90,255,0)');
        ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(p0[0] - w, p0[1]); ctx.lineTo(p1[0] - w * 0.3, p1[1]); ctx.lineTo(p1[0] + w * 0.3, p1[1]); ctx.lineTo(p0[0] + w, p0[1]); ctx.closePath(); ctx.fill();
        ctx.beginPath(); ctx.ellipse(p0[0], p0[1], IS * (0.4 + 1.4 * u), IS * (0.2 + 0.7 * u), 0, 0, 7); ctx.strokeStyle = `rgba(210,160,255,${0.9 * (1 - u)})`; ctx.lineWidth = Math.max(1, IS * 0.08); ctx.stroke();
        for (let i = 0; i < 14; i++) { const v = (u * 1.3 + hash(i, 9731) * 0.4) % 1, q = ip(x + 0.7 * Math.cos(i * 2.1), y + 0.7 * Math.sin(i * 2.1), z + 0.2 + 3 * v); ctx.beginPath(); ctx.arc(q[0], q[1], Math.max(0.8, IS * 0.06), 0, 7); ctx.fillStyle = `rgba(240,225,255,${al * (1 - v)})`; ctx.fill(); }
        ctx.restore(); });
      dgLight(ip(x, y, z + 1), IS * 4, [190, 120, 255], 0.9 * al); }
  }
}

// ---------------------------------------------------------------- the lock on the lever (called from the lever's drawing in dungeon_acid.js)
function dgLock16(x, y, z, an, L, t, clipS) {
  const lk = clamp(sv('lvLock', 0)); if (lk <= 0.01) return; const g = clamp(sv('lvLockG', 0));
  ctx.save(); ctx.globalAlpha = lk;
  const sh = [x + Math.sin(an) * 0.32, y, z + 0.36 + Math.cos(an) * 0.32], ring = [x + 0.0, y + 0.3, z + 0.22];           // the chain: from the shaft to a ring on the box
  const n = 7; for (let i = 0; i <= n; i++) { const u = i / n, q = ip(lerp(sh[0], ring[0], u), lerp(sh[1], ring[1], u), lerp(sh[2], ring[2], u) - 0.08 * Math.sin(PI * u)); ctx.beginPath(); ctx.ellipse(q[0], q[1], IS * 0.06, IS * 0.035, (i % 2 ? 0.9 : -0.4), 0, 7); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(1, IS * 0.035); ctx.stroke(); ctx.strokeStyle = '#a7abb8'; ctx.lineWidth = Math.max(0.6, IS * 0.018); ctx.stroke(); }
  const c = ip(ring[0] + 0.05, ring[1] + 0.06, ring[2] - 0.16), s = IS * 0.2;                                           // the padlock
  ctx.beginPath(); ctx.arc(c[0], c[1] - s * 0.55, s * 0.38, PI, 0); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(1.4, s * 0.24); ctx.stroke(); ctx.strokeStyle = '#c8ccd6'; ctx.lineWidth = Math.max(0.8, s * 0.13); ctx.stroke();
  ctx.beginPath(); ctx.roundRect(c[0] - s * 0.55, c[1] - s * 0.55, s * 1.1, s * 0.95, s * 0.18); const gg = ctx.createLinearGradient(c[0], c[1] - s * 0.55, c[0], c[1] + s * 0.4); gg.addColorStop(0, '#ffd86a'); gg.addColorStop(1, '#c98a1c'); ctx.fillStyle = gg; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(1, s * 0.09); ctx.stroke();
  ctx.beginPath(); ctx.arc(c[0], c[1] - s * 0.15, s * 0.11, 0, 7); ctx.fillStyle = '#3a2810'; ctx.fill(); ctx.fillRect(c[0] - s * 0.04, c[1] - s * 0.12, s * 0.08, s * 0.22);
  ctx.restore();
  if (g > 0.01) dgEmitC(clipS, () => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; const r = IS * (0.25 + 0.5 * g); ctx.translate(c[0] + s * 0.3, c[1] - s * 0.4); ctx.rotate(t * 2);
    for (const [w, h] of [[r, r * 0.12], [r * 0.12, r]]) { ctx.beginPath(); ctx.ellipse(0, 0, w, h, 0, 0, 7); ctx.fillStyle = `rgba(255,245,200,${0.95 * Math.sin(PI * g)})`; ctx.fill(); } ctx.restore(); glow16([c[0], c[1]], IS * 0.8, '255,220,120', 0.6 * Math.sin(PI * g)); });
}

// ---------------------------------------------------------------- the visions in the orb, in screen space (centre c, radius R)
function dgVision16(k, c, R, t, a) {
  if (a <= 0.01) return; ctx.save(); ctx.globalAlpha = a; const X = u => c[0] + u * R, Y = v => c[1] + v * R;
  const sky = (top, bot) => { const g = ctx.createLinearGradient(0, Y(-1), 0, Y(1)); g.addColorStop(0, top); g.addColorStop(1, bot); ctx.fillStyle = g; ctx.fillRect(X(-1), Y(-1), 2 * R, 2 * R); };
  const poly = (pts, fill, st) => { ctx.beginPath(); pts.forEach(([u, v], i) => i ? ctx.lineTo(X(u), Y(v)) : ctx.moveTo(X(u), Y(v))); ctx.closePath(); ctx.fillStyle = fill; ctx.fill(); if (st) { ctx.strokeStyle = st; ctx.lineWidth = Math.max(0.6, R * 0.015); ctx.stroke(); } };
  const stars = n => { for (let i = 0; i < n; i++) { ctx.beginPath(); ctx.arc(X(hash(i, 9801) * 2 - 1), Y(-1 + 1.1 * hash(i, 9802)), Math.max(0.5, R * 0.012), 0, 7); ctx.fillStyle = `rgba(255,255,255,${0.5 + 0.5 * Math.sin(t * 3 + i)})`; ctx.fill(); } };
  if (k === 0 || k === 4) { sky('#2a1450', '#120826'); for (let i = 0; i < 6; i++) { const r = R * (0.25 + 0.12 * i), ph = t * (0.8 + 0.2 * i) * (i % 2 ? -1 : 1); ctx.beginPath(); ctx.arc(c[0], c[1], r, ph, ph + 3.6); ctx.strokeStyle = `rgba(200,150,255,${0.35 - 0.04 * i})`; ctx.lineWidth = R * 0.06; ctx.stroke(); } }
  else if (k === 1) { sky('#1c2a5a', '#6a86c0'); stars(18); ctx.beginPath(); ctx.arc(X(0.45), Y(-0.5), R * 0.14, 0, 7); ctx.fillStyle = '#fff4d0'; ctx.fill();               // snowy peaks under the moon
    poly([[-1, 0.7], [-0.55, -0.25], [-0.15, 0.4], [0.2, -0.45], [0.7, 0.3], [1, 0.05], [1, 1], [-1, 1]], '#3a4a78', 'rgba(10,10,30,0.7)');
    poly([[-0.55, -0.25], [-0.42, -0.02], [-0.55, 0.05], [-0.68, -0.02]], '#eef4ff'); poly([[0.2, -0.45], [0.36, -0.15], [0.2, -0.08], [0.06, -0.18]], '#eef4ff');
    poly([[-1, 0.9], [-0.3, 0.5], [0.4, 0.75], [1, 0.55], [1, 1], [-1, 1]], '#24305a'); }
  else if (k === 2) { sky('#3a1a2a', '#c8603a'); stars(8);                                                                                                        // a castle on a hill, a red banner
    poly([[-1, 0.55], [-0.4, 0.3], [0.3, 0.35], [1, 0.6], [1, 1], [-1, 1]], '#2a1a22');
    const ca = '#3c2c3a'; poly([[-0.42, 0.32], [-0.42, -0.1], [0.38, -0.1], [0.38, 0.34]], ca, 'rgba(10,5,10,0.8)');
    for (const [u, h] of [[-0.42, -0.42], [0.3, -0.48], [-0.05, -0.62]]) { poly([[u, 0.0], [u, h], [u + 0.14, h], [u + 0.14, 0.0]], ca, 'rgba(10,5,10,0.8)'); poly([[u - 0.02, h], [u + 0.07, h - 0.16], [u + 0.16, h]], '#5a2030'); }
    const fx = -0.05 + 0.07, fy = -0.78; line([[X(fx), Y(-0.62 - 0.16)], [X(fx), Y(fy - 0.12)]], '#1a1010', Math.max(0.8, R * 0.02));
    ctx.beginPath(); ctx.moveTo(X(fx), Y(fy - 0.12)); for (let i = 0; i <= 6; i++) { const u = i / 6; ctx.lineTo(X(fx + 0.3 * u), Y(fy - 0.12 + 0.04 * Math.sin(t * 6 + u * 5))); } for (let i = 6; i >= 0; i--) { const u = i / 6; ctx.lineTo(X(fx + 0.3 * u), Y(fy + 0.02 + 0.04 * Math.sin(t * 6 + u * 5))); } ctx.closePath(); ctx.fillStyle = '#e03040'; ctx.fill();
    for (const [u, v] of [[-0.25, 0.1], [0.0, 0.05], [0.2, 0.12], [-0.01, -0.35]]) { ctx.fillStyle = '#ffd070'; ctx.fillRect(X(u), Y(v), R * 0.05, R * 0.07); } }
  else if (k === 3) { sky('#0e2030', '#244a40'); stars(14);                                                                                                       // a village of houses in a forest
    poly([[-1, 0.4], [1, 0.3], [1, 1], [-1, 1]], '#1c3a2a');
    for (let i = 0; i < 9; i++) { const u = -0.95 + i * 0.24, v = 0.35 + 0.05 * Math.sin(i * 2.3), h = 0.35 + 0.12 * hash(i, 9811); poly([[u - 0.1, v], [u, v - h], [u + 0.1, v]], i % 2 ? '#1e4a34' : '#2a5a3e', 'rgba(5,15,10,0.7)'); }
    for (const [u, v] of [[-0.5, 0.6], [-0.15, 0.55], [0.2, 0.62], [0.5, 0.52], [-0.32, 0.8], [0.05, 0.82], [0.38, 0.8]]) { poly([[u - 0.09, v], [u - 0.09, v - 0.09], [u, v - 0.18], [u + 0.09, v - 0.09], [u + 0.09, v]], '#6a4a34', 'rgba(10,5,5,0.7)'); ctx.fillStyle = '#ffcc66'; ctx.fillRect(X(u - 0.03), Y(v - 0.07), R * 0.05, R * 0.05); } }
  else if (k === 9) { sky('#101830', '#1a2a38'); stars(10);                                                                                                       // the clue: my gate from afar, white figures walking to it
    poly([[-1, 0.35], [1, 0.25], [1, 1], [-1, 1]], '#1a2a24');
    poly([[0.35, 0.3], [0.35, -0.2], [0.75, -0.2], [0.75, 0.32]], '#3a3c50', 'rgba(5,5,10,0.8)'); for (const u of [0.28, 0.7]) poly([[u, 0.32], [u, -0.32], [u + 0.13, -0.32], [u + 0.13, 0.32]], '#454860', 'rgba(5,5,10,0.8)');
    for (const u of [0.345, 0.765]) { ctx.beginPath(); ctx.arc(X(u), Y(-0.36), R * 0.04, 0, 7); ctx.fillStyle = '#7ad0ff'; ctx.fill(); }
    poly([[0.48, 0.31], [0.48, 0.08], [0.62, 0.08], [0.62, 0.31]], '#5a3a26');
    for (let i = 0; i < 7; i++) { const u = -0.85 + i * 0.17 + 0.02 * Math.sin(t * 5 + i), v = 0.55 - i * 0.03, bob = 0.012 * Math.sin(t * 9 + i * 1.3);
      poly([[u - 0.04, v + bob], [u - 0.035, v - 0.14 + bob], [u + 0.035, v - 0.14 + bob], [u + 0.04, v + bob]], '#cfd3e0'); ctx.beginPath(); ctx.arc(X(u), Y(v - 0.17 + bob), R * 0.035, 0, 7); ctx.fillStyle = '#e6e8f0'; ctx.fill();
      ctx.fillStyle = '#ffffff'; ctx.fillRect(X(u - 0.025), Y(v - 0.18 + bob), R * 0.05, R * 0.015); ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.beginPath(); ctx.arc(X(u), Y(v - 0.175 + bob), R * 0.05, 0, 7); ctx.fillStyle = 'rgba(255,255,255,0.5)'; ctx.fill(); ctx.restore(); } }
  ctx.restore();
}

// ---------------------------------------------------------------- the Heart room: the stranger at the lever, the scrying orb
function dgActorsR(zone, t, clipS) {
  const out = []; if (zone !== 'hrt') return out; const z = DGHR.zf;
  const ah = clamp(sv('ahA', 0));
  if (ah > 0.01) { const P = [sv('ahX', AHP[0]), sv('ahY', AHP[1]), z];
    out.push({ k: P[0] + P[1], fn: () => { let reach = null; const rk = clamp(sv('ahRk', 0));
      if (rk > 0.01 && sv('lvOn', 0) > 0.5) { const [x, y] = ACLV, pl = eInOut3(clamp(sv('lvPull', 0))), an = lerp(-0.62, 0.62, pl), L = 1.05, q = ip(x + Math.sin(an) * L, y, z + 0.36 + Math.cos(an) * L), p = ip(P[0], P[1], P[2]); reach = [(q[0] - p[0]) / IS, (q[1] - p[1]) / IS]; }
      dgStranger14(P, { t, a: ah, hands: sv('ahHands', 0), reach, rk }); } }); }
  const oa = clamp(sv('orA', 0));
  if (oa > 0.01) { const [x, y] = ORB, gl = clamp(sv('orGlow', 0)), fl = clamp(sv('orFlash', 0)), ph = clamp(oa / 0.55), sp = clamp((oa - 0.45) / 0.55);
    out.push({ k: x + y, fn: () => { const lw = Math.max(0.4, IS * 0.022), H = 1.05 * fgE3(ph);
      if (H > 0.02) { ibox(x - 0.42, y - 0.42, z, x + 0.42, y + 0.42, z + 0.16, [70, 66, 84], { lw }); ibox(x - 0.22, y - 0.22, z + 0.16, x + 0.22, y + 0.22, z + Math.max(0.17, H - 0.12), [84, 78, 102], { lw });
        if (H > 0.3) ibox(x - 0.36, y - 0.36, z + H - 0.12, x + 0.36, y + 0.36, z + H, [70, 66, 84], { lw }); }
      if (sp > 0.01) { const c = ip(x, y, z + H + 0.5), R = IS * 0.5 * eOutBack(sp, 1.4);
        ctx.save(); ctx.beginPath(); ctx.arc(c[0], c[1], R, 0, 7); ctx.clip();
        ctx.fillStyle = '#140a26'; ctx.fillRect(c[0] - R, c[1] - R, 2 * R, 2 * R);
        const v = Math.max(0, sv('orV', 0)), i0 = Math.floor(v), fr = v - i0, cl = clamp(sv('orClue', 0));
        if (gl > 0.01) { dgVision16(i0, c, R, t, gl * (1 - fr) * (1 - cl)); if (fr > 0.01) dgVision16(i0 + 1, c, R, t, gl * fr * (1 - cl)); if (cl > 0.01) dgVision16(9, c, R, t, gl * cl); }
        const g = ctx.createRadialGradient(c[0] - R * 0.3, c[1] - R * 0.35, R * 0.05, c[0], c[1], R); g.addColorStop(0, 'rgba(255,255,255,0.35)'); g.addColorStop(0.35, 'rgba(200,170,255,0.08)'); g.addColorStop(1, `rgba(90,40,180,${0.55 - 0.25 * gl})`); ctx.fillStyle = g; ctx.fillRect(c[0] - R, c[1] - R, 2 * R, 2 * R);
        ctx.restore();
        ctx.beginPath(); ctx.arc(c[0], c[1], R, 0, 7); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(1, IS * 0.045); ctx.stroke(); ctx.strokeStyle = `rgba(210,180,255,${0.6 + 0.4 * gl})`; ctx.lineWidth = Math.max(0.6, IS * 0.02); ctx.stroke();
        ctx.beginPath(); ctx.ellipse(c[0] - R * 0.35, c[1] - R * 0.42, R * 0.22, R * 0.11, -0.6, 0, 7); ctx.fillStyle = 'rgba(255,255,255,0.55)'; ctx.fill();
        for (let i = 0; i < 3; i++) { const an = PI * (0.15 + 0.35 * i); const q0 = [c[0] + Math.cos(an) * R * 0.98, c[1] + Math.sin(an) * R * 0.98]; ctx.beginPath(); ctx.moveTo(q0[0], q0[1]); ctx.lineTo(q0[0] + Math.cos(an) * IS * 0.12, q0[1] + IS * 0.16); ctx.strokeStyle = '#c9a44a'; ctx.lineWidth = Math.max(1, IS * 0.06); ctx.stroke(); }   // three golden claws hold it
        if (gl > 0.01 || fl > 0.01) { dgEmitC(clipS, () => glow16(c, R * (2.2 + 2 * fl), '190,120,255', 0.35 * gl + 0.6 * fl)); dgLight(c, IS * (4 + 6 * fl), [180, 110, 255], 0.7 * gl + 0.9 * fl, [clipS]); }
        if (fl > 0.01) dgEmitC(clipS, () => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 16; i++) { const an = i / 16 * 2 * PI + 0.2, r0 = R * 1.1, r1 = R * (1.5 + 3.5 * fl) * (0.7 + 0.6 * hash(i, 9841));
          line([[c[0] + Math.cos(an) * r0, c[1] + Math.sin(an) * r0], [c[0] + Math.cos(an) * r1, c[1] + Math.sin(an) * r1]], `rgba(230,200,255,${0.8 * (1 - fl)})`, Math.max(1, IS * 0.05)); }
          ctx.beginPath(); ctx.arc(c[0], c[1], R * (1 + 3 * fl), 0, 7); ctx.strokeStyle = `rgba(220,180,255,${0.9 * (1 - fl)})`; ctx.lineWidth = Math.max(1, IS * 0.1); ctx.stroke(); ctx.restore(); }); }
    } }); }
  return out;
}
