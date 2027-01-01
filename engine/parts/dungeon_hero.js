// =================================================================== INFINITE DUNGEON - Day 23 (30 Dec 2026): "Reality". The Legendary Hero arrives, cuts the barrier,
// walks through the whole dungeon, fights Minus, touches the Heart at midnight; Zero gives his red key, Minus rewrites one line of the book: the night starts over.
// The Legendary Hero (dgLegend23: white and gold armor, a winged helm, a red cape, a sword of light; side view, or seen from behind with back: 1):
//   lhA (0..1)  lhRoom (0 = gate frame lhS / lhD / lhH · 1 = a world point lhX / lhY / lhZ, drawn with the actors of its zone · 2 = lhU metres on the heroes' way · 3 = the hydra's room, world point)
//   lhF (facing)  lhBack (1 = from behind)  lhK (size)  lhRun (0..1)  lhPh (walk phase; default from the distance walked)  lhAtk (0..1 one cut)  lhRaise (0..1 sword over his head)
//   lhGuard (0..1 sword in front)  lhPlant (0..1 planted in the ground)  lhGlow (0..1 the blade)  lhKey (0..1 a red keyhole on his chest: the clue)  lhHop (0..1 a jump)  lhAft (0..1 afterimages)
// The 30 dark knights on the avenue (idea by jerv_mojs: 50 shares = 1 dark knight):  k23A (0..1)  k23Rise (0..1 they rise from the flagstones, row after row)
//   k23Cut (0..1 a white line on each of them)  k23Fall (0..1 they fall, in the order of the dash)  k23N (how many, 30)
// The dash:  dsU (0..1 the hero along DASH23, a gold streak behind him)  dsA (0..1 the streak)
// The barrier (dungeon_book.js draws it whole):  brCut (0..1 a line of light across the dome)  brBrk (0..1 it breaks: every hexagon is a shard)
// World effects:  swA (0..1 a crescent of light flies from swP0 to swP1, world points)  swK (size)  spkA (0..1 sparks at spkP)  hsk (0..1 sparks where the sword meets the Heart)
//   hCrk (0..1 a crack of light on the Heart)  kyT (0..1 the red key flies from kyP0 to kyP1)  rkA (0..1 a heap of rubble at rkP: Ginger)
// Minus in the Heart room:  mhA  mhX / mhY / mhZ (height over the floor)  mhF  mhFly  mhGrin  mhInv  mhBook  mhBookO  mhCast  mhPuff  mhDown (0..1 on the floor)  mhK
//   shA (0..1 his shield of hexagons, towards shF)  shHit (0..1)  shBrk (0..1)  mhFire (0..1 a jet of fire towards the hero)
// Cut-ins (cn23; cam.z = zoom, cam.x / cam.y = pan in pixels):  1 the sword on the Heart (hsU 0..1 it comes down, hsCrk 0..1 cracks, hsZero 0..1 Zero under it)
//   2 the hero, close (hfKey 0..1 the keyhole on his chest, hfWalk 0..1, hfBg 0 night / 1 the dungeon)  3 the clash (clU 0..1 the two panels slide in, clHit 0..1)
//   4 the key in the air (kfU 0..1)  5 the page: bkPg 4 = REALITY (rwS 0..1 the old line is struck, rwW 0..1 the new one writes itself)
// Over any picture:  rw23 (0..1 the night rewinds: torn bands, a blue tint, a mark)
const LHC = { cape: '#a3202f', capeD: '#6b1220', capeL: '#c93a48', st: '#f1f3f9', stM: '#c5cbdc', stD: '#8d95b0', gold: '#f0c044', goldD: '#a9781a', navy: '#1b2242', blade: '#fff7d6', skin: '#101426' };
const DASH23 = [[0.2, 13.9], [-2.0, 10.4], [2.0, 9.1], [-2.0, 7.8], [2.0, 6.5], [-2.0, 5.2], [0.0, 3.3]];
function dash23(u) { const L = []; let tot = 0; for (let i = 1; i < DASH23.length; i++) { const l = Math.hypot(DASH23[i][0] - DASH23[i - 1][0], DASH23[i][1] - DASH23[i - 1][1]); L.push(l); tot += l; } let s = clamp(u) * tot;
  for (let i = 0; i < L.length; i++) { if (s <= L[i] || i === L.length - 1) { const f = clamp(s / L[i]); return [lerp(DASH23[i][0], DASH23[i + 1][0], f), lerp(DASH23[i][1], DASH23[i + 1][1], f)]; } s -= L[i]; } return DASH23[DASH23.length - 1]; }
function k23Pos(i) { const r = Math.floor(i / 5), c = i % 5; return [(c - 2) * 0.78 + (r % 2 ? 0.19 : -0.19), 4.35 + r * 1.2]; }      // 6 rows of 5 on the avenue, between the guards

// ---------------------------------------------------------------- the Legendary Hero
function dgLegend23(P, o) {
  o = o || {}; const t = o.t || 0, a = clamp(o.a ?? 1), k = o.k || 1.2, f = o.f || 1, run = clamp(o.run || 0), ph = o.ph ?? t * 8, atk = clamp(o.atk || 0), raise = clamp(o.raise || 0), guard = clamp(o.guard || 0), plant = clamp(o.plant || 0);
  const gl = clamp(o.glow ?? 1), key = clamp(o.key || 0), hop = clamp(o.hop || 0), back = (o.back || 0) > 0.5; if (a <= 0.01) return null;
  const jump = Math.sin(PI * hop) * 0.9, bob = Math.abs(Math.sin(ph)) * 0.05 * run, c = ip(P[0], P[1], P[2]), s = IS * k, INK = DGINK, lw = 0.034;
  if (!o.noShadow) dgShadow(P, 0.5 * k * (1 - 0.4 * Math.sin(PI * hop)), 0.42 * a);
  const w1 = Math.sin(t * 2.6), w2 = Math.sin(t * 3.7 + 1.3), sw = Math.sin(ph) * 0.2 * run;
  // the sword: where the hand is, where the blade points (th: 0 = up, PI / 2 = forward, PI = down)
  let hx = 0.36, hy = -0.86, th = 2.25 + 0.06 * Math.sin(ph) * run;
  const mix = (w, x, y, a_) => { hx = lerp(hx, x, w); hy = lerp(hy, y, w); th = lerp(th, a_, w); };
  mix(guard, 0.46, -1.02, 0.08); mix(plant, 0.42, -1.0, PI); mix(raise, 0.1, -1.86, -0.22);
  const sa = atk > 0.001 && atk < 0.999 ? atk : 0, e_ = sa < 0.3 ? 0 : eOut3((sa - 0.3) / 0.45), wind = sa > 0 ? Math.min(1, sa / 0.3) : 0, thA0 = -0.95, thA1 = 2.75;
  if (sa > 0) { const tha = lerp(thA0, thA1, e_), rr = 0.52; hx = lerp(hx, 0.16 + Math.sin(tha) * rr, wind); hy = lerp(hy, -1.22 - Math.cos(tha) * rr, wind); th = lerp(th, tha, wind); }
  const BL = 1.32, tipL = [hx + Math.sin(th) * BL, hy - Math.cos(th) * BL];
  ctx.save(); ctx.globalAlpha *= a; ctx.translate(c[0], c[1] - (jump + bob) * s); ctx.scale(s * f, s); ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.strokeStyle = INK; ctx.lineWidth = lw;
  ctx.rotate((0.06 * run + 0.12 * Math.sin(PI * sa)) * (back ? 0 : 1)); if (o.tilt) { ctx.translate(0, -0.9); ctx.rotate(o.tilt); ctx.translate(0, 0.9); } if (o.kneel) { ctx.beginPath(); ctx.rect(-4, -5, 8, 5.05); ctx.clip(); ctx.translate(0.04, 0.42 * o.kneel); ctx.rotate(0.16 * o.kneel); }
  const fill = col => { ctx.fillStyle = col; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = lw; ctx.stroke(); };
  const limb = (x0, y0, x1, y1, w, col) => { ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.strokeStyle = INK; ctx.lineWidth = w + 0.06; ctx.stroke(); ctx.strokeStyle = col; ctx.lineWidth = w; ctx.stroke(); ctx.strokeStyle = INK; ctx.lineWidth = lw; };
  const sword = () => { ctx.save(); ctx.translate(hx, hy); ctx.rotate(th);
    const bg = ctx.createLinearGradient(-0.07, 0, 0.07, 0); bg.addColorStop(0, '#ffe9a0'); bg.addColorStop(0.5, '#ffffff'); bg.addColorStop(1, '#ffd878');
    ctx.beginPath(); ctx.moveTo(-0.065, -0.1); ctx.lineTo(-0.058, -BL + 0.2); ctx.lineTo(0, -BL); ctx.lineTo(0.058, -BL + 0.2); ctx.lineTo(0.065, -0.1); ctx.closePath(); ctx.fillStyle = bg; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = lw * 0.9; ctx.stroke();
    ctx.beginPath(); ctx.moveTo(0, -0.14); ctx.lineTo(0, -BL + 0.16); ctx.strokeStyle = 'rgba(214,150,40,0.85)'; ctx.lineWidth = 0.016; ctx.stroke();
    ctx.beginPath(); ctx.moveTo(-0.24, -0.1); ctx.quadraticCurveTo(0, -0.02, 0.24, -0.1); ctx.lineTo(0.2, -0.16); ctx.quadraticCurveTo(0, -0.1, -0.2, -0.16); ctx.closePath(); fill(LHC.gold);
    ctx.beginPath(); ctx.roundRect(-0.038, -0.07, 0.076, 0.25, 0.02); fill(LHC.navy); ctx.beginPath(); ctx.arc(0, 0.2, 0.055, 0, 7); fill(LHC.gold); ctx.beginPath(); ctx.arc(0, -0.1, 0.03, 0, 7); ctx.fillStyle = '#ff5a6a'; ctx.fill(); ctx.restore(); };
  if (back) {                                                                                   // seen from behind: the cape, the helm, the sword at his right
    for (const [x, sg] of [[-0.13, -1], [0.13, 1]]) { const lift = Math.max(0, sg * Math.cos(ph)) * 0.08 * run; limb(x, -0.5, x + sg * 0.02, -0.1 - lift, 0.17, LHC.stM); ctx.beginPath(); ctx.ellipse(x + sg * 0.02, -0.07 - lift, 0.13, 0.08, 0, 0, 2 * PI); fill(LHC.stD); }
    const hw = 0.05 * w1 + 0.1 * run * Math.sin(ph * 0.5), sway = 0.07 * w2;
    ctx.beginPath(); ctx.moveTo(-0.3, -1.36); ctx.bezierCurveTo(-0.42, -1.0, -0.58 + hw, -0.6, -0.6 + hw + sway, -0.16); ctx.quadraticCurveTo(-0.42 + sway, -0.2, -0.3 + sway, -0.1); ctx.quadraticCurveTo(-0.14 + sway, -0.22, 0 + sway, -0.1); ctx.quadraticCurveTo(0.16 + sway, -0.22, 0.3 + sway, -0.1); ctx.quadraticCurveTo(0.44 + sway, -0.2, 0.6 + hw + sway, -0.16);
    ctx.bezierCurveTo(0.58 + hw, -0.6, 0.42, -1.0, 0.3, -1.36); ctx.closePath(); const cg = ctx.createLinearGradient(-0.6, 0, 0.6, 0); cg.addColorStop(0, LHC.capeD); cg.addColorStop(0.45, LHC.cape); cg.addColorStop(0.7, LHC.capeL); cg.addColorStop(1, LHC.cape); fill(cg);
    ctx.strokeStyle = 'rgba(60,8,18,0.55)'; ctx.lineWidth = 0.03; for (const [x0, x1] of [[-0.14, -0.24], [0.02, 0.02], [0.17, 0.27]]) { ctx.beginPath(); ctx.moveTo(x0, -1.22); ctx.quadraticCurveTo((x0 + x1) / 2 + 0.03 * w1, -0.7, x1 + hw * 0.6 + sway, -0.22); ctx.stroke(); }
    ctx.strokeStyle = INK; ctx.lineWidth = lw; ctx.beginPath(); ctx.moveTo(-0.6 + hw + sway, -0.16); ctx.lineTo(-0.56 + hw + sway, -0.3); ctx.moveTo(0.6 + hw + sway, -0.16); ctx.lineTo(0.56 + hw + sway, -0.3); ctx.strokeStyle = LHC.gold; ctx.lineWidth = 0.035; ctx.stroke(); ctx.strokeStyle = INK; ctx.lineWidth = lw;
    for (const sx of [-0.36, 0.36]) { ctx.beginPath(); ctx.ellipse(sx, -1.3, 0.17, 0.14, 0, 0, 2 * PI); fill(LHC.st); ctx.beginPath(); ctx.ellipse(sx, -1.25, 0.17, 0.09, 0, 0, PI); ctx.strokeStyle = LHC.gold; ctx.lineWidth = 0.04; ctx.stroke(); ctx.strokeStyle = INK; ctx.lineWidth = lw; }
    for (const sg of [-1, 1]) { const wy = 0.02 * (sg > 0 ? w1 : w2); ctx.beginPath(); ctx.moveTo(sg * 0.16, -1.86); ctx.quadraticCurveTo(sg * 0.46, -2.02, sg * 0.74, -2.34 + wy); ctx.lineTo(sg * 0.54, -2.08); ctx.lineTo(sg * 0.68, -2.04 + wy); ctx.lineTo(sg * 0.46, -1.88); ctx.lineTo(sg * 0.56, -1.8 + wy); ctx.lineTo(sg * 0.26, -1.58); ctx.closePath(); fill(LHC.gold);
      ctx.beginPath(); ctx.moveTo(sg * 0.24, -1.78); ctx.lineTo(sg * 0.54, -2.08); ctx.moveTo(sg * 0.27, -1.68); ctx.lineTo(sg * 0.46, -1.88); ctx.strokeStyle = LHC.goldD; ctx.lineWidth = 0.022; ctx.stroke(); ctx.strokeStyle = INK; ctx.lineWidth = lw; }
    ctx.beginPath(); ctx.moveTo(-0.29, -1.42); ctx.bezierCurveTo(-0.32, -1.96, 0.32, -1.96, 0.29, -1.42); ctx.quadraticCurveTo(0, -1.34, -0.29, -1.42); ctx.closePath(); const hg = ctx.createLinearGradient(-0.3, 0, 0.3, 0); hg.addColorStop(0, LHC.stD); hg.addColorStop(0.55, LHC.st); hg.addColorStop(1, LHC.stM); fill(hg);
    ctx.beginPath(); ctx.moveTo(0, -1.88); ctx.lineTo(0, -1.4); ctx.strokeStyle = LHC.gold; ctx.lineWidth = 0.05; ctx.stroke(); ctx.strokeStyle = INK; ctx.lineWidth = lw;
    // the sword arm: at his right, the blade low; atk: from up right to down left; raise: over his head
    let bx = 0.52, by = -0.88, bth = 2.5; const m2 = (w, x, y, a_) => { bx = lerp(bx, x, w); by = lerp(by, y, w); bth = lerp(bth, a_, w); };
    m2(plant, 0.02, -1.0, PI); m2(guard, 0.45, -1.1, 0.25); m2(raise, 0.34, -1.82, 0.32);
    if (sa > 0) { const tha = lerp(0.75, -2.5, e_); bx = lerp(bx, 0.1 + Math.sin(tha) * 0.5, wind); by = lerp(by, -1.3 - Math.cos(tha) * 0.5, wind); bth = lerp(bth, tha, wind); }
    hx = bx; hy = by; th = bth; limb(0.34, -1.24, hx, hy, 0.13, LHC.stM); sword(); ctx.beginPath(); ctx.arc(hx, hy, 0.085, 0, 7); fill(LHC.st);
  } else {
    // the cape, behind him
    const rr = 0.3 * run + 0.5 * Math.sin(PI * sa) + 0.15 * raise;
    ctx.beginPath(); ctx.moveTo(-0.2, -1.36); ctx.bezierCurveTo(-0.6 - 0.3 * rr, -1.3 + 0.05 * w1, -0.95 - 0.5 * rr + 0.06 * w2, -0.8 + 0.08 * w1 - 0.3 * rr, -0.86 - 0.6 * rr + 0.08 * w1, -0.2 + 0.06 * w2 - 0.45 * rr);
    ctx.quadraticCurveTo(-0.72 - 0.5 * rr, -0.32 - 0.4 * rr, -0.6 - 0.4 * rr, -0.16 - 0.36 * rr); ctx.quadraticCurveTo(-0.5 - 0.3 * rr, -0.34 - 0.3 * rr, -0.38 - 0.2 * rr, -0.18 - 0.24 * rr); ctx.quadraticCurveTo(-0.2, -0.5, -0.1, -0.62); ctx.lineTo(0.14, -1.34); ctx.closePath();
    const cg = ctx.createLinearGradient(-0.9, -1.3, -0.1, -0.3); cg.addColorStop(0, LHC.capeL); cg.addColorStop(0.5, LHC.cape); cg.addColorStop(1, LHC.capeD); fill(cg);
    ctx.beginPath(); ctx.moveTo(-0.26, -1.2); ctx.quadraticCurveTo(-0.6 - 0.3 * rr, -0.9, -0.62 - 0.45 * rr, -0.36 - 0.36 * rr); ctx.strokeStyle = 'rgba(60,8,18,0.5)'; ctx.lineWidth = 0.03; ctx.stroke(); ctx.strokeStyle = INK; ctx.lineWidth = lw;
    // the far arm
    const two = Math.max(raise, plant, guard * 0.6); limb(-0.14, -1.2, lerp(-0.26 - sw * 0.6, hx - 0.04, two), lerp(-0.76, hy + 0.14, two), 0.12, LHC.stD);
    // legs
    for (const [x, sg] of [[-0.11, -1], [0.11, 1]]) { const fx = x + sg * sw, lift = Math.max(0, sg * Math.cos(ph)) * 0.09 * run; limb(x, -0.62, fx, -0.3 - lift * 0.5, 0.18, LHC.navy); limb(fx, -0.34 - lift * 0.5, fx + 0.02, -0.1 - lift, 0.17, sg > 0 ? LHC.st : LHC.stM);
      ctx.beginPath(); ctx.ellipse(fx + 0.07, -0.065 - lift, 0.16, 0.085, 0, 0, 2 * PI); fill(sg > 0 ? LHC.stM : LHC.stD); ctx.beginPath(); ctx.moveTo(fx - 0.09, -0.33 - lift * 0.5); ctx.lineTo(fx + 0.11, -0.33 - lift * 0.5); ctx.strokeStyle = LHC.gold; ctx.lineWidth = 0.045; ctx.stroke(); ctx.strokeStyle = INK; ctx.lineWidth = lw; }
    // tassets and breastplate
    ctx.beginPath(); ctx.moveTo(-0.27, -0.74); ctx.lineTo(-0.31, -0.46); ctx.quadraticCurveTo(0, -0.38, 0.31, -0.46); ctx.lineTo(0.27, -0.74); ctx.closePath(); fill(LHC.navy);
    ctx.beginPath(); ctx.moveTo(-0.3, -0.5); ctx.quadraticCurveTo(0, -0.42, 0.3, -0.5); ctx.strokeStyle = LHC.gold; ctx.lineWidth = 0.04; ctx.stroke(); ctx.strokeStyle = INK; ctx.lineWidth = lw;
    ctx.beginPath(); ctx.roundRect(-0.27, -1.34, 0.54, 0.64, 0.13); const tg = ctx.createLinearGradient(-0.27, 0, 0.27, 0); tg.addColorStop(0, LHC.stD); tg.addColorStop(0.35, LHC.stM); tg.addColorStop(0.75, LHC.st); tg.addColorStop(1, '#ffffff'); fill(tg);
    ctx.beginPath(); ctx.moveTo(-0.27, -0.98); ctx.quadraticCurveTo(0, -0.88, 0.27, -0.98); ctx.strokeStyle = 'rgba(110,118,150,0.7)'; ctx.lineWidth = 0.02; ctx.stroke(); ctx.fillStyle = LHC.gold; ctx.fillRect(-0.27, -0.78, 0.54, 0.075); ctx.strokeStyle = INK; ctx.lineWidth = lw * 0.8; ctx.strokeRect(-0.27, -0.78, 0.54, 0.075); ctx.lineWidth = lw;
    // the keyhole on his chest (dark; the clue: it glows red)
    const kc = key > 0.01 ? `rgb(${lerp(40, 255, key) | 0},${lerp(46, 30, key) | 0},${lerp(80, 48, key) | 0})` : '#2a3050';
    ctx.fillStyle = kc; ctx.beginPath(); ctx.arc(0.07, -1.13, 0.048, 0, 7); ctx.fill(); ctx.beginPath(); ctx.moveTo(0.047, -1.11); ctx.lineTo(0.093, -1.11); ctx.lineTo(0.112, -0.985); ctx.lineTo(0.028, -0.985); ctx.closePath(); ctx.fill();
    ctx.beginPath(); ctx.arc(0.07, -1.085, 0.105, 0, 7); ctx.strokeStyle = LHC.gold; ctx.lineWidth = 0.022; ctx.stroke(); ctx.strokeStyle = INK; ctx.lineWidth = lw;
    // helm: wings, dome, visor
    const wing = (ox, oy, sc, col, wv) => { ctx.save(); ctx.translate(ox, oy); ctx.scale(sc, sc); ctx.beginPath(); ctx.moveTo(0.1, -0.24); ctx.quadraticCurveTo(-0.26, -0.34, -0.62, -0.7 + wv); ctx.lineTo(-0.4, -0.4); ctx.lineTo(-0.56, -0.36 + wv); ctx.lineTo(-0.32, -0.2); ctx.lineTo(-0.44, -0.12 + wv); ctx.lineTo(-0.08, 0.06); ctx.closePath(); ctx.lineWidth = lw / sc; fill(col); ctx.lineWidth = lw / sc;
      ctx.beginPath(); ctx.moveTo(-0.02, -0.14); ctx.lineTo(-0.4, -0.4); ctx.moveTo(-0.04, -0.04); ctx.lineTo(-0.32, -0.2); ctx.strokeStyle = 'rgba(120,80,10,0.8)'; ctx.lineWidth = 0.022; ctx.stroke(); ctx.restore(); ctx.strokeStyle = INK; ctx.lineWidth = lw; };
    wing(-0.2, -1.6, 0.92, LHC.goldD, 0.02 * w1);
    ctx.beginPath(); ctx.moveTo(-0.27, -1.42); ctx.bezierCurveTo(-0.3, -1.98, 0.34, -1.98, 0.31, -1.5); ctx.lineTo(0.31, -1.4); ctx.quadraticCurveTo(0.02, -1.33, -0.27, -1.42); ctx.closePath(); const hg = ctx.createLinearGradient(-0.3, -1.9, 0.3, -1.4); hg.addColorStop(0, LHC.stM); hg.addColorStop(0.5, LHC.st); hg.addColorStop(1, '#ffffff'); fill(hg);
    ctx.beginPath(); ctx.moveTo(-0.24, -1.6); ctx.quadraticCurveTo(0.02, -2.02, 0.3, -1.66); ctx.strokeStyle = LHC.gold; ctx.lineWidth = 0.05; ctx.stroke(); ctx.strokeStyle = INK; ctx.lineWidth = lw;
    ctx.beginPath(); ctx.moveTo(-0.04, -1.66); ctx.lineTo(0.33, -1.66); ctx.lineTo(0.33, -1.55); ctx.lineTo(0.16, -1.55); ctx.lineTo(0.13, -1.4); ctx.lineTo(0.06, -1.4); ctx.lineTo(0.06, -1.55); ctx.lineTo(-0.04, -1.55); ctx.closePath(); ctx.fillStyle = '#0b0d1a'; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = lw * 0.8; ctx.stroke(); ctx.lineWidth = lw;
    for (const ex of [0.09, 0.24]) { ctx.beginPath(); ctx.ellipse(ex, -1.605, 0.045, 0.026, 0, 0, 2 * PI); ctx.fillStyle = '#ffffff'; ctx.fill(); }
    const ck = clamp(o.crack || 0); if ((o.crack || 0) < 0) { ctx.beginPath(); for (const [x0, y0, x1, y1] of [[0.02, -1.5, -0.06, -1.36], [0.1, -1.68, 0.06, -1.84], [0.2, -1.5, 0.25, -1.38]]) { ctx.moveTo(x0, y0); ctx.lineTo((x0 + x1) / 2 + 0.03, (y0 + y1) / 2); ctx.lineTo(x1, y1); } ctx.lineWidth = lw * 0.6; ctx.stroke(); ctx.lineWidth = lw; } if (ck > 0.01) { ctx.save(); ctx.translate(0.2, -1.6); ctx.scale(ck, ck); ctx.beginPath(); ctx.moveTo(-0.13, -0.05); ctx.lineTo(-0.08, -0.15); ctx.lineTo(-0.01, -0.1); ctx.lineTo(0.05, -0.17); ctx.lineTo(0.09, -0.07); ctx.lineTo(0.125, -0.06); ctx.lineTo(0.12, 0.05); ctx.lineTo(0.06, 0.07); ctx.lineTo(0.02, 0.15); ctx.lineTo(-0.04, 0.08); ctx.lineTo(-0.11, 0.1); ctx.closePath(); ctx.fillStyle = '#5c9440'; ctx.fill(); ctx.lineWidth = lw * 0.9; ctx.stroke(); ctx.beginPath(); ctx.ellipse(0.0, 0.0, 0.085, 0.062, 0, 0, 7); const eg = ctx.createRadialGradient(0, 0, 0.005, 0, 0, 0.085); eg.addColorStop(0, '#fff6a8'); eg.addColorStop(0.6, '#ffd838'); eg.addColorStop(1, '#f0a020'); ctx.fillStyle = eg; ctx.fill(); ctx.lineWidth = lw * 0.6; ctx.stroke(); ctx.beginPath(); ctx.ellipse(0.006, 0, 0.014, 0.05, 0, 0, 7); ctx.fillStyle = '#1a1206'; ctx.fill(); ctx.beginPath(); ctx.moveTo(-0.09, -0.06); ctx.lineTo(0.09, -0.02); ctx.lineTo(0.09, -0.06); ctx.lineTo(-0.06, -0.1); ctx.closePath(); ctx.fillStyle = '#3f6d2a'; ctx.fill(); ctx.beginPath(); for (const [x0, y0, x1, y1] of [[-0.11, 0.1, -0.2, 0.2], [0.05, -0.17, 0.02, -0.28], [0.02, 0.15, 0.06, 0.24], [-0.08, -0.15, -0.2, -0.2]]) { ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); } ctx.lineWidth = lw * 0.7; ctx.stroke(); ctx.restore(); ctx.lineWidth = lw; }      // Day 24, the clue: what looks out of the broken visor
    wing(-0.08, -1.6, 1.0, LHC.gold, 0.02 * w2);
    ctx.beginPath(); ctx.arc(-0.06, -1.6, 0.075, 0, 7); fill(LHC.gold); ctx.beginPath(); ctx.moveTo(0.33, -1.5); ctx.lineTo(0.2, -1.4); ctx.strokeStyle = 'rgba(110,118,150,0.7)'; ctx.lineWidth = 0.02; ctx.stroke(); ctx.strokeStyle = INK; ctx.lineWidth = lw;
    // pauldron, the sword arm, the sword
    limb(0.2, -1.22, hx, hy, 0.14, LHC.stM); sword(); ctx.beginPath(); ctx.arc(hx, hy, 0.09, 0, 7); fill(LHC.st);
    ctx.beginPath(); ctx.ellipse(0.24, -1.28, 0.2, 0.16, -0.2, 0, 2 * PI); fill(LHC.st); ctx.beginPath(); ctx.ellipse(0.24, -1.24, 0.2, 0.1, -0.2, 0.1, PI - 0.1); ctx.strokeStyle = LHC.gold; ctx.lineWidth = 0.045; ctx.stroke(); ctx.strokeStyle = INK; ctx.lineWidth = lw;
    ctx.beginPath(); ctx.ellipse(0.2, -1.34, 0.07, 0.04, -0.4, 0, 2 * PI); ctx.fillStyle = 'rgba(255,255,255,0.9)'; ctx.fill();
  }
  ctx.restore();
  const W = q => [c[0] + q[0] * s * f, c[1] + (q[1] - jump - bob) * s], tip = W([hx + Math.sin(th) * BL, hy - Math.cos(th) * BL]), hand = W([hx, hy]), mid = [(tip[0] + hand[0]) / 2, (tip[1] + hand[1]) / 2], eyeP = W([0.17, -1.605]), chest = W([0.07, -1.07]);
  const fx = fn => (o.direct ? fn() : (o.clip ? dgEmitC(o.clip, fn) : dgEmit(fn)));
  fx(() => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g0 = gl * a * (o.fxk ?? 1);
    if (g0 > 0.01) { glow16(mid, s * 0.95, '255,214,120', 0.5 * g0); glow16(tip, s * 0.45, '255,244,200', 0.6 * g0); ctx.beginPath(); ctx.moveTo(hand[0], hand[1]); ctx.lineTo(tip[0], tip[1]); ctx.strokeStyle = `rgba(255,236,170,${0.55 * g0})`; ctx.lineWidth = Math.max(1, s * 0.07); ctx.lineCap = 'round'; ctx.stroke(); }
    if (!back) glow16(eyeP, s * 0.3, '200,225,255', 0.75 * a * (o.fxk ?? 1));
    if (key > 0.01 && !back) { glow16(chest, s * 0.55, '255,30,50', 0.85 * key * a); glow16(chest, s * 0.2, '255,200,200', 0.7 * key * a); }
    if (sa > 0.3 && sa < 0.96) {                                                                 // the arc of the cut
      const k1 = clamp((sa - 0.3) / 0.45), fade = 1 - clamp((sa - 0.7) / 0.26), A0 = back ? 0.75 : thA0, A1 = back ? -2.5 : thA1, pv = back ? [0.1, -1.3] : [0.16, -1.22], R0 = 0.5 + BL * 0.55, R1 = 0.5 + BL;
      ctx.beginPath(); const n = 18; for (let i = 0; i <= n; i++) { const an = lerp(A0, lerp(A0, A1, eOut3(k1)), i / n), q = W([pv[0] + Math.sin(an) * R1, pv[1] - Math.cos(an) * R1]); i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1]); }
      for (let i = n; i >= 0; i--) { const an = lerp(A0, lerp(A0, A1, eOut3(k1)), i / n), rr2 = lerp(R1, R0, i / n), q = W([pv[0] + Math.sin(an) * rr2, pv[1] - Math.cos(an) * rr2]); ctx.lineTo(q[0], q[1]); }
      ctx.closePath(); ctx.fillStyle = `rgba(255,232,150,${0.75 * fade * a})`; ctx.fill(); ctx.strokeStyle = `rgba(255,255,240,${0.9 * fade * a})`; ctx.lineWidth = Math.max(1, s * 0.03); ctx.stroke(); }
    ctx.restore(); });
  if (!o.direct && gl > 0.01) { dgLight(mid, IS * 5.5 * k, [255, 206, 120], 0.7 * gl * a, o.lclip); dgLight(mid, IS * 2 * k, [255, 244, 210], 0.5 * gl * a, o.lclip); }
  return { c, tip, hand, mid, eye: eyeP, chest, s };
}

// ---------------------------------------------------------------- a dark knight (from the front): black and violet armor, a horned helm, red eyes, a halberd, a kite shield
function dgDarkKnight23(P, o) {
  o = o || {}; const evs = o.ev ?? evOn('evK'), t = o.t || 0, a = clamp(o.a ?? 1), k = (o.k || 1.12) * (evs ? 1 + 0.14 * (o.ev ?? evPop('evK')) : 1), rise = clamp(o.rise ?? 1), fall = clamp(o.fall || 0), cut = clamp(o.cut || 0), sd = o.sd || 0; if (a <= 0.01 || rise <= 0.01 || fall >= 0.999) return;
  const c = ip(P[0], P[1], P[2]), s = IS * k, e = eOutBack(rise, 0.9), lw = 0.036, br = 0.012 * Math.sin(t * 2.2 + sd), fe = eOut3(fall);
  dgShadow(P, 0.48 * k * e, 0.4 * a * (1 - fall));
  if (rise < 0.99) { ctx.save(); ctx.translate(c[0], c[1]); ctx.scale(1, 0.5); const g = ctx.createRadialGradient(0, 0, 0, 0, 0, s * 0.9); g.addColorStop(0, `rgba(20,6,40,${0.9 * Math.sin(PI * rise)})`); g.addColorStop(1, 'rgba(20,6,40,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, s * 0.9, 0, 7); ctx.fill(); ctx.restore(); }
  const body = (part) => {                                                                       // part: 0 whole, 1 upper half (above the cut), 2 lower half
    ctx.save(); ctx.translate(c[0], c[1]); ctx.scale(s, s); ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.strokeStyle = DGINK; ctx.lineWidth = lw; ctx.globalAlpha *= a * (1 - fe * fe);
    if (rise < 0.999) { ctx.beginPath(); ctx.rect(-1.5, -3, 3, 3); ctx.clip(); ctx.translate(0, 2.1 * (1 - e)); }
    if (part) { if (part === 1) { ctx.translate(0.5 * fe, 0.28 * fe + 0.9 * fe * fe); ctx.rotate(0.5 * fe); } else { ctx.translate(-0.08 * fe, 0); ctx.rotate(-0.35 * fe * fe); }
      ctx.beginPath(); if (part === 1) { ctx.moveTo(-1.5, -3); ctx.lineTo(1.5, -3); ctx.lineTo(1.5, -1.32); ctx.lineTo(-1.5, -0.82); } else { ctx.moveTo(-1.5, 0.3); ctx.lineTo(1.5, 0.3); ctx.lineTo(1.5, -1.32); ctx.lineTo(-1.5, -0.82); } ctx.closePath(); ctx.clip(); }
    const fill = col => { ctx.fillStyle = col; ctx.fill(); ctx.stroke(); }; if (evs) kWings24(t, sd);
    ctx.beginPath(); ctx.moveTo(-0.3, -1.3); ctx.quadraticCurveTo(-0.52, -0.7, -0.46, -0.1); ctx.lineTo(0.46, -0.1); ctx.quadraticCurveTo(0.52, -0.7, 0.3, -1.3); ctx.closePath(); fill('#241a3a');                                   // cape
    for (const x of [-0.13, 0.13]) { ctx.beginPath(); ctx.roundRect(x - 0.1, -0.62, 0.2, 0.56, 0.05); fill('#2c2640'); ctx.beginPath(); ctx.ellipse(x, -0.05, 0.14, 0.075, 0, 0, 2 * PI); fill('#1a1626'); }
    ctx.beginPath(); ctx.roundRect(-0.29, -1.32 + br, 0.58, 0.74, 0.13); const g = ctx.createLinearGradient(-0.29, 0, 0.29, 0); g.addColorStop(0, '#221c34'); g.addColorStop(0.55, '#4a3f6a'); g.addColorStop(1, '#2c2444'); fill(g);
    ctx.beginPath(); ctx.moveTo(0, -1.26 + br); ctx.lineTo(0, -0.62); ctx.strokeStyle = '#7a4be0'; ctx.lineWidth = 0.03; ctx.stroke(); ctx.strokeStyle = DGINK; ctx.lineWidth = lw; ctx.fillStyle = '#7a4be0'; ctx.fillRect(-0.29, -0.72, 0.58, 0.06);
    // the halberd, in his right hand (our left), upright
    ctx.beginPath(); ctx.moveTo(-0.5, -0.05); ctx.lineTo(-0.5, -2.2); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.08; ctx.stroke(); ctx.strokeStyle = '#3a3048'; ctx.lineWidth = 0.045; ctx.stroke(); ctx.strokeStyle = DGINK; ctx.lineWidth = lw;
    ctx.beginPath(); ctx.moveTo(-0.5, -2.42); ctx.lineTo(-0.44, -2.16); ctx.lineTo(-0.56, -2.16); ctx.closePath(); fill('#b9b4d0'); ctx.beginPath(); ctx.moveTo(-0.5, -2.12); ctx.quadraticCurveTo(-0.2, -2.16, -0.2, -1.86); ctx.quadraticCurveTo(-0.34, -1.96, -0.5, -1.9); ctx.closePath(); fill('#8e88aa');
    ctx.beginPath(); ctx.arc(-0.5, -1.02 + br, 0.085, 0, 7); fill('#3a3050');
    for (const sx of [-0.33, 0.33]) { ctx.beginPath(); ctx.ellipse(sx, -1.27 + br, 0.17, 0.14, 0, 0, 2 * PI); fill('#3d3358'); ctx.beginPath(); ctx.moveTo(sx, -1.4 + br); ctx.lineTo(sx + Math.sign(sx) * 0.12, -1.56 + br); ctx.lineTo(sx + Math.sign(sx) * 0.1, -1.34 + br); ctx.closePath(); fill('#3d3358'); }
    // the kite shield, on his left arm (our right)
    ctx.beginPath(); ctx.moveTo(0.14, -1.16 + br); ctx.lineTo(0.66, -1.16 + br); ctx.quadraticCurveTo(0.68, -0.6, 0.4, -0.32 + br); ctx.quadraticCurveTo(0.12, -0.6, 0.14, -1.16 + br); ctx.closePath(); fill('#1b1528');
    ctx.beginPath(); ctx.moveTo(0.4, -1.06 + br); ctx.lineTo(0.4, -0.5 + br); ctx.moveTo(0.24, -0.86 + br); ctx.lineTo(0.56, -0.86 + br); ctx.strokeStyle = '#8a5cf0'; ctx.lineWidth = 0.04; ctx.stroke(); ctx.strokeStyle = DGINK; ctx.lineWidth = lw;
    // the helm: two horns, a red slit
    for (const sg of [-1, 1]) { ctx.beginPath(); ctx.moveTo(sg * 0.2, -1.74 + br); ctx.quadraticCurveTo(sg * 0.5, -1.8 + br, sg * 0.46, -2.14 + br); ctx.quadraticCurveTo(sg * 0.34, -1.94 + br, sg * 0.16, -1.9 + br); ctx.closePath(); fill('#cfc8e6'); }
    ctx.beginPath(); ctx.moveTo(-0.27, -1.4 + br); ctx.bezierCurveTo(-0.3, -1.98 + br, 0.3, -1.98 + br, 0.27, -1.4 + br); ctx.quadraticCurveTo(0, -1.3 + br, -0.27, -1.4 + br); ctx.closePath(); const hg = ctx.createLinearGradient(-0.27, 0, 0.27, 0); hg.addColorStop(0, '#221c34'); hg.addColorStop(0.5, '#50456f'); hg.addColorStop(1, '#2a2240'); fill(hg);
    ctx.beginPath(); ctx.moveTo(-0.19, -1.64 + br); ctx.lineTo(0.19, -1.64 + br); ctx.lineTo(0.15, -1.55 + br); ctx.lineTo(0.03, -1.55 + br); ctx.lineTo(0, -1.42 + br); ctx.lineTo(-0.03, -1.55 + br); ctx.lineTo(-0.15, -1.55 + br); ctx.closePath(); ctx.fillStyle = '#07050c'; ctx.fill();
    for (const ex of [-0.1, 0.1]) { ctx.beginPath(); ctx.ellipse(ex, -1.6 + br, evs ? 0.07 : 0.06, evs ? 0.042 : 0.032, 0, 0, 2 * PI); ctx.fillStyle = evs ? '#e9dcff' : '#ff4a58'; ctx.fill(); }
    ctx.beginPath(); ctx.moveTo(-0.2, -1.5 + br); ctx.bezierCurveTo(-0.24, -1.9 + br, 0.0, -1.94 + br, 0.04, -1.9 + br); ctx.strokeStyle = 'rgba(190,170,255,0.55)'; ctx.lineWidth = 0.035; ctx.stroke(); ctx.strokeStyle = DGINK; ctx.lineWidth = lw;
    ctx.restore(); };
  if (fall > 0.001) { body(2); body(1); } else body(0);
  const ey = [c[0], c[1] - (1.6 - 2.1 * (1 - e)) * s];
  dgEmit(() => { ctx.save(); ctx.globalCompositeOperation = 'lighter';
    if (fall < 0.4 && rise > 0.5) { glow16(ey, s * (evs ? 0.5 : 0.32), evs ? '170,110,255' : '255,50,60', (evs ? 0.5 : 0.7) * a * (1 - fall * 2.5)); if (evs) for (const sg of [-1, 1]) fire24([c[0] + sg * 0.62 * s, c[1] - 2.1 * s], s * 0.26, t, 2741 + Math.round(sd * 7) + sg, '200,160,255', '110,50,255', 4, 0.42 * a); }
    if (rise < 0.99) { for (let i = 0; i < 5; i++) { const u = (t * 1.3 + hash(i + sd * 7, 2311)) % 1, x = c[0] + (hash(i + sd * 7, 2312) - 0.5) * s * 1.1, y = c[1] - u * s * 1.6; ctx.beginPath(); ctx.arc(x, y, s * (0.06 + 0.1 * u), 0, 7); ctx.fillStyle = `rgba(130,70,255,${0.5 * (1 - u) * Math.sin(PI * rise)})`; ctx.fill(); } glow16(c, s * 1.1, '120,60,255', 0.5 * Math.sin(PI * rise)); }
    if (cut > 0.01 && fall < 0.6) { const k2 = clamp(cut * 3), al = (1 - clamp((cut - 0.6) / 0.4) * 0.5) * (1 - fall * 1.6); ctx.beginPath(); ctx.moveTo(c[0] - s * 0.75 * k2, c[1] - s * 0.86); ctx.lineTo(c[0] + s * 0.75 * k2, c[1] - s * 1.36); ctx.strokeStyle = `rgba(255,240,190,${clamp(al)})`; ctx.lineWidth = Math.max(1.2, s * 0.05); ctx.lineCap = 'round'; ctx.stroke(); glow16([c[0], c[1] - s * 1.1], s * 0.7, '255,220,140', 0.5 * clamp(al)); }
    if (fall > 0.01 && fall < 0.999) for (let i = 0; i < 7; i++) { const u = clamp(fall * 1.2 - i * 0.03), an = hash(i + sd * 3, 2321) * 2 * PI, r = s * (0.2 + 1.1 * u) * hash(i + sd, 2322), x = c[0] + Math.cos(an) * r, y = c[1] - s * (0.7 + 0.9 * u) + Math.sin(an) * r * 0.5; ctx.beginPath(); ctx.arc(x, y, s * (0.12 + 0.28 * u), 0, 7); ctx.fillStyle = `rgba(110,60,220,${0.4 * (1 - u)})`; ctx.fill(); }
    ctx.restore(); });
}

// ---------------------------------------------------------------- the hero's options, read from the state
function lhOpts23(t, extra) {
  return Object.assign({ t, a: clamp(sv('lhA', 1)), f: sv('lhF', 1) >= 0 ? 1 : -1, back: sv('lhBack', 0), k: sv('lhK', 1.2), run: sv('lhRun', 0), atk: sv('lhAtk', 0), raise: sv('lhRaise', 0), guard: sv('lhGuard', 0), plant: sv('lhPlant', 0),
    glow: sv('lhGlow', 1), key: sv('lhKey', 0), hop: sv('lhHop', 0), tilt: sv('lhTilt', 0), kneel: sv('lhKneel', 0), crack: sv('lhCrk', 0) }, extra || {});
}

// ---------------------------------------------------------------- at the gate (dgTopG hook): the dark knights on the avenue, the hero, the streak of his dash, the cut across the barrier
function dgTopHero23(t) {
  const out = [], ka = clamp(sv('k23A', 0));
  if (ka > 0.01) { const N = Math.round(sv('k23N', 30)), rise = sv('k23Rise', 1), cut = sv('k23Cut', 0), fall = sv('k23Fall', 0), only = ST.k23Only != null ? Math.round(sv('k23Only', -1)) : -1;
    for (let i = 0; i < N; i++) { if (only >= 0 && i !== only) continue; const [s_, d] = k23Pos(i), r = Math.floor(i / 5), far = 5 - r, ri = only >= 0 ? clamp(rise) : clamp((rise * 1.7 - r * 0.11 - 0.05 * hash(i, 2331)) / 0.5), fi = clamp((fall - far * 0.105 - 0.04 * hash(i, 2332)) / 0.4), ci = clamp((cut - far * 0.12) / 0.3);
      if (ri <= 0.01 || fi >= 0.999) continue; out.push({ k: gtK(d) - 0.01, fn: () => dgDarkKnight23(gtW(s_, d, 0), { t, a: ka, rise: ri, fall: fi, cut: ci, sd: i * 1.37 }) }); } }
  const la = clamp(sv('lhA', 0));
  if (la > 0.01 && Math.round(sv('lhRoom', 0)) === 0) { const du = ST.dsU != null ? clamp(sv('dsU', 0)) : 0; let s_ = sv('lhS', 0), d = sv('lhD', 13.6); const h = sv('lhH', 0);
    if (du > 0.0005) { const q = dash23(du); s_ = q[0]; d = q[1]; }
    const fade = clamp((d - 2.3) / 0.8), moving = du > 0.0005 && du < 0.9995;
    out.push({ k: gtK(d) + 0.03, fn: () => {
      if (moving) for (let j = 3; j >= 1; j--) { const q = dash23(Math.max(0, du - j * 0.035)); ctx.save(); ctx.globalAlpha = 0.22 * (4 - j) / 3; dgLegend23(gtW(q[0], q[1], h), lhOpts23(t, { a: la, back: 1, run: 1, ph: du * 40 - j, noShadow: 1, glow: 0 })); ctx.restore(); }
      dgLegend23(gtW(s_, d, h), lhOpts23(t, { a: la * fade, back: sv('lhBack', 1), ph: ST.lhPh != null ? sv('lhPh', 0) : (moving ? du * 40 : d * 4.4 + s_ * 2), run: moving ? 1 : sv('lhRun', 0) })); } }); }
  const dsa = clamp(sv('dsA', 0)), du2 = ST.dsU != null ? clamp(sv('dsU', 0)) : 0;
  if (dsa > 0.01 && du2 > 0.001) dgEmit(() => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; const n = 40, pts = [];
    for (let i = 0; i <= n; i++) { const q = dash23(du2 * i / n), p = gtP(q[0], q[1], 0.95); pts.push(p); }
    for (const [w, col] of [[0.9, `rgba(255,190,70,${0.22 * dsa})`], [0.34, `rgba(255,226,140,${0.6 * dsa})`], [0.1, `rgba(255,255,240,${0.95 * dsa})`]]) { ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.strokeStyle = col; ctx.lineWidth = Math.max(1, IS * w); ctx.stroke(); }
    ctx.restore(); });
  const bc = clamp(sv('brCut', 0)), bk = clamp(sv('brBrk', 0));
  if (bc > 0.01 && bk < 0.5) dgEmit(() => { const C = BR22.c, R = BR22.R * 1.005, be = 0.96, n = 40, pts = [], k = clamp(bc * 1.15), al = 1 - bk * 2; ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    for (let i = 0; i <= n * k; i++) { const ph = PI / 2 - (i / n) * PI * 0.96, nx = Math.cos(ph) * Math.cos(be), ny = Math.sin(ph), nz = Math.cos(ph) * Math.sin(be); if (nz < -0.01) continue; pts.push(gtP(C[0] + R * nx, C[1] + R * ny, R * Math.max(0, nz))); }
    if (pts.length > 1) { for (const [w, col] of [[1.3, `rgba(255,200,90,${0.25 * al})`], [0.45, `rgba(255,232,150,${0.7 * al})`], [0.14, `rgba(255,255,245,${al})`]]) { ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.strokeStyle = col; ctx.lineWidth = Math.max(1.2, IS * w); ctx.stroke(); }
      const e_ = pts[pts.length - 1]; if (k < 0.999) glow16(e_, IS * 3.2, '255,236,170', 0.95 * al); }
    ctx.restore(); });
  return out;
}

// ---------------------------------------------------------------- the barrier breaks: every hexagon becomes a shard, the two halves fall apart (called by dgDome22 when brBrk > 0)
function dgDomeBreak23(t) {
  const bk = clamp(sv('brBrk', 0)); if (bk >= 0.999) return; const C = BR22.c, R = BR22.R, c = gtP(C[0], C[1], 0), Rs = IRS * R * IS, h = 0.125, q3 = 0.8660254, e = eOut3(bk);
  dgEmit(() => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineJoin = 'round'; let n = 0;
    for (let r = -7; r <= 7; r++) for (let q = -7; q <= 7; q++) { const x = h * 2 * q3 * (q + 0.5 * (r & 1)), y = h * 1.5 * r, rho = Math.hypot(x, y); if (rho > 1.04) continue; n++;
      const th = Math.min(1, rho) * PI / 2, phi = Math.atan2(y, x), nx = Math.sin(th) * Math.cos(phi), ny = Math.sin(th) * Math.sin(phi), nz = Math.cos(th), front = ny >= -0.05;
      const side = (nx * 0.28 - nz * 0.96 + 0.42) > 0 ? 1 : -1, h1 = hash(n, 2341), h2 = hash(n, 2342), h3 = hash(n, 2343), push = (1.2 + 4.2 * h1) * e;
      const px = C[0] + R * nx + nx * push + side * 1.6 * e, py = C[1] + R * ny + ny * push, pz = Math.max(0.04, R * nz + nz * push * 0.7 + side * 0.9 * e - 12 * bk * bk * (0.45 + 0.8 * h2));
      const p = gtP(px, py, pz), sz = IS * R * h * 1.05 * (1 - 0.35 * e), rot = (h3 - 0.5) * 10 * e, flat = Math.max(0.15, Math.abs(Math.cos((h1 - 0.5) * 9 * e + 0.4))), al = (1 - bk * bk) * (front ? 1 : 0.45), gl = hash(n, Math.floor(t * 12) + 2344) > 0.8 ? 1 : 0;
      ctx.beginPath(); for (let k = 0; k < 6; k++) { const an = rot + k * PI / 3, vx = p[0] + Math.cos(an) * sz, vy = p[1] + Math.sin(an) * sz * flat * 0.8; k ? ctx.lineTo(vx, vy) : ctx.moveTo(vx, vy); } ctx.closePath();
      ctx.fillStyle = `rgba(190,150,255,${(0.14 + 0.3 * gl) * al})`; ctx.fill(); ctx.strokeStyle = `rgba(236,220,255,${0.75 * al})`; ctx.lineWidth = Math.max(0.6, IS * 0.035); ctx.stroke(); }
    if (bk < 0.3) { const fl = 1 - bk / 0.3; ctx.beginPath(); ctx.arc(c[0], c[1], Rs, PI, 2 * PI); ctx.ellipse(c[0], c[1], Rs, 0.70710678 * R * IS, 0, 0, PI); ctx.closePath(); ctx.fillStyle = `rgba(235,215,255,${0.5 * fl})`; ctx.fill(); }
    ctx.restore(); });
  dgLight([c[0], c[1] - Rs * 0.35], Rs * 1.5, [170, 120, 255], 0.7 * (1 - bk));
}

// ---------------------------------------------------------------- with the actors of a zone (dgActors hook): the hero inside, Minus in the Heart room, his shield, the rubble
function dgActorsZ23(zone, t, clipS, lclip) {
  const out = [], la = clamp(sv('lhA', 0)), room = Math.round(sv('lhRoom', 0));
  if (la > 0.01 && (room === 1 || room === 2)) { let P, f = sv('lhF', 1) >= 0 ? 1 : -1, ph;
    if (room === 2) { const q = dgPathAt(sv('lhU', 0)); P = q.P; if (ST.lhF == null) f = q.f * (sv('lhDir', 1) >= 0 ? 1 : -1); ph = sv('lhU', 0) * 4.4; } else { P = [sv('lhX', 0), sv('lhY', 0), sv('lhZ', 0)]; ph = (P[0] - P[1]) * 4.4; }
    if (dgInZone(P, zone)) { const vis = zone === 'tun' ? dgSpVis(P) : 1; if (vis > 0.02) out.push({ k: P[0] + P[1] + 0.012, fn: () => dgLegend23(P, lhOpts23(t, { a: la * vis, f, ph: ST.lhPh != null ? sv('lhPh', 0) : ph, clip: clipS, lclip })) }); } }
  if (zone !== 'hrt') return out;
  const F = DGHR.zf, ma = clamp(sv('mhA', 0));
  if (ma > 0.01) { const P = [sv('mhX', -47.5), sv('mhY', -2.2), F + sv('mhZ', 0) + 0.1 * Math.sin(t * 4) * clamp(sv('mhFly', 0))], down = clamp(sv('mhDown', 0)), mf = sv('mhF', -1) >= 0 ? 1 : -1, mk = sv('mhK', 1.5);
    out.push({ k: P[0] + P[1] + 0.02, fn: () => { const c = ip(P[0], P[1], P[2]);
      if (down > 0.01) { ctx.save(); ctx.translate(c[0], c[1]); ctx.rotate(-mf * 1.4 * eOut3(down)); ctx.translate(-c[0], -c[1]); }
      dgMinus21(P, { t, a: ma, k: mk, f: mf, fly: sv('mhFly', 0) * (1 - down), grin: sv('mhGrin', 0.3), puff: sv('mhPuff', 0), mark: sv('mhKey', 0), ev: evOn('evMi') ? Math.max(0.001, evPop('evMi')) : 0, clip: clipS, inv: sv('mhInv', 0), book: sv('mhBook', 1), bookOpen: sv('mhBookO', 0), cast: sv('mhCast', 0) });
      if (down > 0.01) ctx.restore();
      dgLight(ip(P[0], P[1], P[2] + 0.8), IS * 4, [255, 170, 80], 0.4 * ma * (1 - clamp(sv('mhInv', 0))), [clipS]);
      const sh = clamp(sv('shA', 0)), sf = sv('shF', -1) >= 0 ? 1 : -1;
      if (sh > 0.01) { const hit = clamp(sv('shHit', 0)), brk = clamp(sv('shBrk', 0)), X = P[0] + sf * 1.05, cy = P[1], cz = P[2] + 1.0, R = 1.45 * eOutBack(sh, 0.8), hh = 0.3;
        dgEmitC(clipS, () => { dgPX(X, () => { ctx.globalCompositeOperation = 'lighter'; ctx.lineJoin = 'round'; let n = 0;
          for (let r = -6; r <= 6; r++) for (let q = -6; q <= 6; q++) { const x = hh * 1.732 * (q + 0.5 * (r & 1)), y = hh * 1.5 * r, d = Math.hypot(x, y); if (d > R) continue; n++; const e2 = eOut3(brk), an0 = Math.atan2(y, x), ox = Math.cos(an0) * e2 * (1 + 2.5 * hash(n, 2351)), oy = Math.sin(an0) * e2 * (1 + 2.5 * hash(n, 2352)) - 2.5 * brk * brk;
            const gl = Math.max(0, 1 - Math.abs(d - hit * 2.2) / 0.5) * (hit > 0.001 && hit < 0.999 ? 1 : 0) + (hash(n, Math.floor(t * 5) + 2353) > 0.9 ? 0.5 : 0), al = sh * (1 - brk);
            ctx.beginPath(); for (let k = 0; k < 6; k++) { const an = PI / 6 + k * PI / 3 + brk * 3 * (hash(n, 2354) - 0.5); const vx = cy + x + ox + hh * 0.96 * Math.cos(an), vz = cz + y + oy + hh * 0.96 * Math.sin(an); k ? ctx.lineTo(vx, vz) : ctx.moveTo(vx, vz); } ctx.closePath();
            ctx.fillStyle = `rgba(190,150,255,${(0.16 + 0.5 * Math.min(1, gl)) * al})`; ctx.fill(); ctx.strokeStyle = `rgba(232,214,255,${0.85 * al})`; ctx.lineWidth = 0.035; ctx.stroke(); } });
          const sc = ip(X, cy, cz); glow16(sc, IS * 2.4, '160,110,255', 0.35 * sh * (1 - brk)); if (hit > 0.001 && hit < 0.999) glow16(sc, IS * (0.8 + 1.6 * hit), '255,244,220', 0.75 * (1 - hit)); });
        dgLight(ip(X, cy, cz), IS * 5, [170, 120, 255], 0.5 * sh * (1 - brk), [clipS]); }
      const fr = clamp(sv('mhFire', 0)), FT = ST.mhFireT;
      if (fr > 0.01 && fr < 0.999 && Array.isArray(FT)) { const m0 = [c[0] + mf * 0.22 * IS * mk, c[1] - 0.72 * IS * mk], m1 = ip(FT[0], FT[1], FT[2]), reach = clamp(fr / 0.35), fade = 1 - clamp((fr - 0.75) / 0.25);
        dgEmitC(clipS, () => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 26; i++) { const u = ((i / 26) + t * 2.2) % 1 * reach, x = lerp(m0[0], m1[0], u) + (hash(i, Math.floor(t * 18) + 2361) - 0.5) * IS * 0.7 * u, y = lerp(m0[1], m1[1], u) + (hash(i, Math.floor(t * 18) + 2362) - 0.5) * IS * 0.7 * u, r = IS * (0.16 + 0.55 * u);
            ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fillStyle = `rgba(255,${(120 + 110 * (1 - u)) | 0},${(30 + 60 * (1 - u)) | 0},${0.42 * fade})`; ctx.fill(); }
          glow16(m0, IS * 1.2, '255,200,90', 0.8 * fade); if (reach > 0.95) glow16(m1, IS * 2.2, '255,180,80', 0.7 * fade); ctx.restore(); });
        dgLight(m1, IS * 7, [255, 160, 70], 0.9 * fade, [clipS]); } } }); }
  const rk = clamp(sv('rkA', 0)), RP = ST.rkP;
  if (rk > 0.01 && Array.isArray(RP)) out.push({ k: RP[0] + RP[1] + 0.01, fn: () => { const e = eOut3(rk); for (let i = 0; i < 13; i++) { const an = hash(i, 2371) * 2 * PI, r = (0.2 + 1.5 * hash(i, 2372)) * e, sz = (0.22 + 0.42 * hash(i, 2373)), z = i < 4 ? 0.55 * (1 - 0.3 * i) : 0, q = ip(RP[0] + Math.cos(an) * r, RP[1] + Math.sin(an) * r * 0.8, RP[2] + z * 0.9 + sz * 0.4);
      ctx.beginPath(); for (let k = 0; k < 6; k++) { const a2 = k * PI / 3 + hash(i, 2374) * 3, rr = IS * sz * (0.75 + 0.35 * hash(i * 7 + k, 2375)); k ? ctx.lineTo(q[0] + Math.cos(a2) * rr, q[1] + Math.sin(a2) * rr * 0.78) : ctx.moveTo(q[0] + Math.cos(a2) * rr, q[1] + Math.sin(a2) * rr * 0.78); } ctx.closePath();
      ctx.fillStyle = i % 3 ? '#8a7f74' : '#a3978a'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(0.6, IS * 0.035); ctx.lineJoin = 'round'; ctx.stroke(); if (i % 4 === 0) { ctx.beginPath(); ctx.ellipse(q[0] - IS * sz * 0.2, q[1] - IS * sz * 0.2, IS * sz * 0.25, IS * sz * 0.12, -0.5, 0, 7); ctx.fillStyle = 'rgba(110,170,90,0.7)'; ctx.fill(); } }
    if (rk < 0.98) dgEmitC(clipS, () => { for (let i = 0; i < 10; i++) { const u = clamp(rk * 1.1 - i * 0.02), q = ip(RP[0] + (hash(i, 2376) - 0.5) * 2.6, RP[1] + (hash(i, 2377) - 0.5) * 1.6, RP[2] + 0.4 + 1.8 * u * hash(i, 2378)); ctx.beginPath(); ctx.arc(q[0], q[1], IS * (0.25 + 0.6 * u), 0, 7); ctx.fillStyle = `rgba(190,180,165,${0.3 * (1 - u)})`; ctx.fill(); } }); } });
  return out;
}
function dgHeroRoom23(room, t, clipS) {                                                         // the rooms that draw their own actors (3: the hydra's)
  const la = clamp(sv('lhA', 0)); if (la <= 0.01 || Math.round(sv('lhRoom', 0)) !== room) return; const P = [sv('lhX', 0), sv('lhY', 0), sv('lhZ', 0)];
  dgLegend23(P, lhOpts23(t, { a: la, ph: ST.lhPh != null ? sv('lhPh', 0) : (P[0] - P[1]) * 4.4, clip: clipS, lclip: [clipS] }));
}

// ---------------------------------------------------------------- world effects, before the light map: a crescent of light, sparks, the red key in the air
function dgWorldFx23(t) {
  const sw = clamp(sv('swA', 0)), S0 = ST.swP0, S1 = ST.swP1;
  if (sw > 0.01 && sw < 0.995 && Array.isArray(S0) && Array.isArray(S1)) { const a = ip(S0[0], S0[1], S0[2]), b = ip(S1[0], S1[1], S1[2]), dir = Math.atan2(b[1] - a[1], b[0] - a[0]), k = sv('swK', 1), al = Math.min(1, sw * 8) * (1 - clamp((sw - 0.8) / 0.2));
    const cres = (u, alpha, sz) => { const p = [lerp(a[0], b[0], u), lerp(a[1], b[1], u)], R = IS * 1.5 * k * sz; ctx.save(); ctx.translate(p[0], p[1]); ctx.rotate(dir); ctx.beginPath(); ctx.arc(-R * 0.55, 0, R, -1.05, 1.05); ctx.arc(-R * 1.0, 0, R * 1.18, 0.8, -0.8, true); ctx.closePath(); ctx.fillStyle = `rgba(255,232,150,${0.8 * alpha})`; ctx.fill(); ctx.strokeStyle = `rgba(255,255,245,${alpha})`; ctx.lineWidth = Math.max(1, IS * 0.05); ctx.stroke(); ctx.restore(); };
    dgEmit(() => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let j = 4; j >= 0; j--) cres(Math.max(0, sw - j * 0.07), al * (1 - j * 0.2), 1 - j * 0.1); const p = [lerp(a[0], b[0], sw), lerp(a[1], b[1], sw)]; glow16(p, IS * 2.6 * k, '255,220,130', 0.7 * al); ctx.restore(); });
    dgLight([lerp(a[0], b[0], sw), lerp(a[1], b[1], sw)], IS * 7 * k, [255, 214, 130], al); }
  const sp = clamp(sv('spkA', 0)), SP = ST.spkP;
  if (sp > 0.01 && sp < 0.995 && Array.isArray(SP)) { const c = ip(SP[0], SP[1], SP[2]), kk = sv('spkK', 1);
    dgEmit(() => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round'; for (let i = 0; i < 22; i++) { const an = hash(i, 2381) * 2 * PI, v = IS * kk * (0.8 + 2.6 * hash(i, 2382)), x = c[0] + Math.cos(an) * v * sp, y = c[1] + Math.sin(an) * v * sp * 0.8 + IS * 2.2 * sp * sp, L = IS * 0.4 * kk * (1 - sp);
        ctx.strokeStyle = `rgba(255,${(215 + 40 * hash(i, 2383)) | 0},${(140 + 80 * hash(i, 2384)) | 0},${1 - sp})`; ctx.lineWidth = Math.max(1, IS * 0.05 * kk); ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - Math.cos(an) * L, y - Math.sin(an) * L * 0.8); ctx.stroke(); }
      glow16(c, IS * (1 + 2.5 * sp) * kk, '255,236,180', 0.9 * (1 - sp)); ctx.restore(); });
    dgLight(c, IS * 6 * kk, [255, 226, 160], 1 - sp); }
  const hs = clamp(sv('hsk', 0));
  if (hs > 0.01 && hs < 0.995) { const H = dgHeartState(t), c = ip(H.c[0], H.c[1], H.c[2] + 0.9);
    dgEmit(() => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round'; for (let i = 0; i < 30; i++) { const an = hash(i, 2391) * 2 * PI, v = IS * (1 + 4 * hash(i, 2392)), x = c[0] + Math.cos(an) * v * hs, y = c[1] + Math.sin(an) * v * hs * 0.8 + IS * 3 * hs * hs, L = IS * 0.6 * (1 - hs);
        ctx.strokeStyle = i % 3 ? `rgba(255,240,220,${1 - hs})` : `rgba(255,90,110,${1 - hs})`; ctx.lineWidth = Math.max(1, IS * 0.06); ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - Math.cos(an) * L, y - Math.sin(an) * L * 0.8); ctx.stroke(); }
      ctx.beginPath(); ctx.ellipse(c[0], c[1], IS * 5 * hs, IS * 2.5 * hs, 0, 0, 7); ctx.strokeStyle = `rgba(255,220,220,${0.9 * (1 - hs)})`; ctx.lineWidth = Math.max(1, IS * 0.14 * (1 - hs)); ctx.stroke(); glow16(c, IS * (2 + 5 * hs), '255,240,230', 1 - hs); ctx.restore(); });
    dgLight(c, IS * 12, [255, 230, 220], 1 - hs); }
  const zk = clamp(sv('zk23', 0));                                                                // the red key in Zero's raised hand (inside)
  if (zk > 0.01 && ST.zx != null) { const zf = sv('zf', 1) >= 0 ? 1 : -1, p = ip(sv('zx', 0), sv('zy', 0), sv('zz', 0) + 2.55 + 0.05 * Math.sin(t * 5)); p[0] += zf * 0.62 * IS;
    dgEmit(() => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow16(p, IS * 1.5, '255,40,70', 0.9 * zk); glow16(p, IS * 0.5, '255,220,225', 0.7 * zk); const r = IS * 0.8 * (0.7 + 0.3 * Math.sin(t * 9)); ctx.strokeStyle = `rgba(255,235,235,${0.8 * zk})`; ctx.lineWidth = Math.max(1, IS * 0.025); ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(p[0] - r, p[1]); ctx.lineTo(p[0] + r, p[1]); ctx.moveTo(p[0], p[1] - r); ctx.lineTo(p[0], p[1] + r); ctx.stroke(); ctx.restore();
      ctx.save(); ctx.globalAlpha = zk; ctx.translate(p[0], p[1]); ctx.rotate(-PI / 2 + 0.12 * Math.sin(t * 3)); cnKeyDraw23(Math.max(2.2, IS * 0.2), 0); ctx.restore(); });
    dgLight(p, IS * 3.5, [255, 60, 80], 0.8 * zk); }
  const ky = clamp(sv('kyT', 0)), K0 = ST.kyP0, K1 = ST.kyP1, kyG = sv('kyG', 0) > 0.5;      // kyG: one of the two gold keys of Day 24
  if (ky > 0.005 && ky < 0.995 && Array.isArray(K0) && Array.isArray(K1)) { const at = u => ip(lerp(K0[0], K1[0], u), lerp(K0[1], K1[1], u), lerp(K0[2], K1[2], u) + (kyG ? 0.9 : 2.4) * Math.sin(PI * u)), p = at(ky);
    dgEmit(() => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round'; ctx.beginPath(); for (let i = 0; i <= 12; i++) { const q = at(Math.max(0, ky - 0.3 * i / 12)); i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1]); } ctx.strokeStyle = 'rgba(255,40,70,0.55)'; ctx.lineWidth = Math.max(1.5, IS * 0.14); ctx.stroke(); glow16(p, IS * 1.3, '255,40,70', 0.9); ctx.restore();
      ctx.save(); ctx.translate(p[0], p[1]); ctx.rotate(t * (kyG ? 9 : 17)); if (kyG) { glow16([0, 0], IS * 0.8, '255,214,90', 0.8); cnKeyDraw23(Math.max(3, IS * 0.26), 1); ctx.restore(); return; } const u = Math.max(3, IS * 0.3); ctx.strokeStyle = '#ffd0d6'; ctx.lineWidth = Math.max(1.5, u * 0.3); ctx.lineCap = 'round'; ctx.beginPath(); ctx.arc(-u, 0, u * 0.45, 0, 7); ctx.moveTo(-u * 0.55, 0); ctx.lineTo(u * 1.1, 0); ctx.moveTo(u * 0.6, 0); ctx.lineTo(u * 0.6, u * 0.5); ctx.moveTo(u * 1.0, 0); ctx.lineTo(u * 1.0, u * 0.5); ctx.stroke(); ctx.restore(); });
    dgLight(p, IS * 4, [255, 60, 80], 0.9); }
}

// ================================================================== the flat cut-ins of Day 23 (cn23)
function cnBig23(fn, x, y, s) { const IS0 = IS, X0 = ICX, Y0 = ICY, Z0 = ICZ; IS = s; ICX = 0; ICY = 0; ICZ = 0; ctx.save(); ctx.translate(x - vw / 2, y - vh / 2); fn(); ctx.restore(); IS = IS0; ICX = X0; ICY = Y0; ICZ = Z0; }   // a world figure drawn big: its feet at (x, y), s pixels per metre
function cnStreaks23(n, seed, t, ang, col, y0, y1, spd) { ctx.save(); ctx.rotate(ang); for (let i = 0; i < n; i++) { const sp = spd * (0.5 + hash(i, seed)), L = 80 + 260 * hash(i, seed + 1), x = vw + 500 - ((t * sp + hash(i, seed + 2) * 1600) % (vw + 1100)), y = y0 + hash(i, seed + 3) * (y1 - y0); ctx.fillStyle = `rgba(${col},${0.08 + 0.26 * hash(i, seed + 4)})`; ctx.fillRect(x, y, L, 1.5 + 4.5 * hash(i, seed + 5)); } ctx.restore(); }
// ---------------------------------------------------------------- 1 · the sword on the Heart
function cnHeart23(t) {
  const z = cam.z, u = clamp(sv('hsU', 0)), crk = clamp(sv('hsCrk', 0)), zr = clamp(sv('hsZero', 0)), bt = dgBeat(dgPhase(t)), INK = '#0a0a12', cx = vw / 2 - cam.x, cy = 560 - cam.y;
  const bg = ctx.createRadialGradient(cx, cy, 30, cx, cy, 700); bg.addColorStop(0, '#5a0d22'); bg.addColorStop(0.45, '#22050f'); bg.addColorStop(1, '#040106'); ctx.fillStyle = bg; ctx.fillRect(0, 0, vw, vh);
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 3; i++) { const r = ((t * 0.55 + i / 3) % 1); ctx.beginPath(); ctx.arc(cx, cy, 120 + 560 * r, 0, 7); ctx.strokeStyle = `rgba(255,60,80,${0.22 * (1 - r)})`; ctx.lineWidth = 10 * (1 - r) + 1; ctx.stroke(); }
  for (let i = 0; i < 40; i++) { const uu = (t * (0.05 + 0.08 * hash(i, 2421)) + hash(i, 2422)) % 1, x = hash(i, 2423) * vw, y = vh * 1.05 - uu * vh * 1.15; ctx.beginPath(); ctx.arc(x, y, 1 + 2.2 * hash(i, 2424), 0, 7); ctx.fillStyle = `rgba(255,110,120,${0.4 * Math.sin(PI * uu)})`; ctx.fill(); } ctx.restore();
  ctx.save(); ctx.translate(cx, cy); ctx.scale(z, z); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  for (const [ax, ay] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { const x0 = ax * 78, y0 = ay * 70, x1 = ax * 460, y1 = ay * 420; for (let k = 0; k < 13; k++) { const f = k / 13, x = lerp(x0, x1, f), y = lerp(y0, y1, f) + 14 * Math.sin(PI * f); ctx.save(); ctx.translate(x, y); ctx.rotate(Math.atan2(y1 - y0, x1 - x0) + (k % 2 ? 0.5 : -0.5)); ctx.beginPath(); ctx.ellipse(0, 0, 17, 9, 0, 0, 7); ctx.strokeStyle = INK; ctx.lineWidth = 9; ctx.stroke(); ctx.strokeStyle = '#4a4656'; ctx.lineWidth = 5; ctx.stroke(); ctx.restore(); } }
  glow16([0, 0], 330 + 60 * bt, '255,40,70', 0.5 + 0.3 * bt); const s = 1 + 0.045 * bt; ctx.save(); ctx.scale(s, s);
  const T = [0, -205], B = [0, 205], U = [[-104, -74], [-36, -96], [42, -94], [106, -70]], L = [[-104, 74], [-36, 96], [42, 94], [106, 70]], cols = [['#7c0c26', '#ff4d6a', '#c4183a'], ['#b01834', '#ff7a8e', '#8e0f2c'], ['#5e081c', '#d82848', '#9a1230']];
  for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.moveTo(T[0], T[1]); ctx.lineTo(U[i][0], U[i][1]); ctx.lineTo(U[i + 1][0], U[i + 1][1]); ctx.closePath(); ctx.fillStyle = cols[0][i]; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 4; ctx.stroke();
    ctx.beginPath(); ctx.moveTo(U[i][0], U[i][1]); ctx.lineTo(U[i + 1][0], U[i + 1][1]); ctx.lineTo(L[i + 1][0], L[i + 1][1]); ctx.lineTo(L[i][0], L[i][1]); ctx.closePath(); ctx.fillStyle = cols[1][i]; ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(B[0], B[1]); ctx.lineTo(L[i][0], L[i][1]); ctx.lineTo(L[i + 1][0], L[i + 1][1]); ctx.closePath(); ctx.fillStyle = cols[2][i]; ctx.fill(); ctx.stroke(); }
  ctx.fillStyle = 'rgba(255,255,255,0.5)'; ctx.beginPath(); ctx.moveTo(-22, -70); ctx.lineTo(-4, -74); ctx.lineTo(-20, 60); ctx.lineTo(-30, 62); ctx.closePath(); ctx.fill(); ctx.beginPath(); ctx.moveTo(-10, -180); ctx.lineTo(-30, -104); ctx.lineTo(-22, -100); ctx.closePath(); ctx.fill();
  if (crk > 0.01) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let j = 0; j < 7; j++) { const an = PI / 2 + (j - 3) * 0.36 + (hash(j, 2431) - 0.5) * 0.2, Lc = (110 + 190 * hash(j, 2432)) * crk; ctx.beginPath(); ctx.moveTo(6, -200); let x = 6, y = -200;
      for (let k = 1; k <= 7; k++) { const d = Lc * k / 7, jg = (hash(j * 9 + k, 2433) - 0.5) * 34; x = 6 + Math.cos(an) * d - Math.sin(an) * jg; y = -200 + Math.sin(an) * d + Math.cos(an) * jg; ctx.lineTo(x, y); }
      ctx.strokeStyle = `rgba(255,120,140,${0.6 * crk})`; ctx.lineWidth = 9; ctx.stroke(); ctx.strokeStyle = `rgba(255,250,245,${crk})`; ctx.lineWidth = 2.8; ctx.stroke(); } ctx.restore(); }
  ctx.restore();
  // the blade comes down from the upper right; its tip stops on the top of the Heart
  const e = u * u * (3 - 2 * u), tip = [8 + 150 * (1 - e), -208 * s - 330 * (1 - e)], an = 0.5, bx = Math.sin(an), by = -Math.cos(an), nx = Math.cos(an), ny = Math.sin(an), Lb = 1100, w = 44;
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow16([tip[0] + bx * 200, tip[1] + by * 200], 360, '255,210,120', 0.4); ctx.restore();
  const bgd = ctx.createLinearGradient(tip[0] - nx * w, tip[1] - ny * w, tip[0] + nx * w, tip[1] + ny * w); bgd.addColorStop(0, '#ffdf8a'); bgd.addColorStop(0.5, '#ffffff'); bgd.addColorStop(1, '#f6c65a');
  ctx.beginPath(); ctx.moveTo(tip[0], tip[1]); ctx.lineTo(tip[0] + bx * 110 - nx * w, tip[1] + by * 110 - ny * w); ctx.lineTo(tip[0] + bx * Lb - nx * w, tip[1] + by * Lb - ny * w); ctx.lineTo(tip[0] + bx * Lb + nx * w, tip[1] + by * Lb + ny * w); ctx.lineTo(tip[0] + bx * 110 + nx * w, tip[1] + by * 110 + ny * w); ctx.closePath(); ctx.fillStyle = bgd; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 5; ctx.stroke();
  ctx.beginPath(); ctx.moveTo(tip[0] + bx * 40, tip[1] + by * 40); ctx.lineTo(tip[0] + bx * Lb, tip[1] + by * Lb); ctx.strokeStyle = 'rgba(214,150,40,0.8)'; ctx.lineWidth = 4; ctx.stroke();
  if (u > 0.985) { const k = 0.6 + 0.4 * Math.sin(t * 40); ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow16(tip, 150, '255,244,220', 0.9); ctx.strokeStyle = `rgba(255,255,255,${k})`; ctx.lineWidth = 4; for (let i = 0; i < 12; i++) { const a2 = hash(i, Math.floor(t * 24) + 2441) * 2 * PI, r0 = 16, r1 = 50 + 120 * hash(i, Math.floor(t * 24) + 2442); ctx.beginPath(); ctx.moveTo(tip[0] + Math.cos(a2) * r0, tip[1] + Math.sin(a2) * r0); ctx.lineTo(tip[0] + Math.cos(a2) * r1, tip[1] + Math.sin(a2) * r1); ctx.stroke(); } ctx.restore(); }
  ctx.restore();
  if (zr > 0.01) { const y = 1235 + 240 * (1 - eOut3(zr)); cnBig23(() => dgZero([0, 0, 0], { t, f: 1, fear: 1, mouth: 3, looky: -1, look: 0, ears: -1, glow: 1, pop: 1, sham: 1, staff: 0, eyeV: 1 }), vw / 2 - 20, y, 300);
    const g = ctx.createLinearGradient(0, 760, 0, vh); g.addColorStop(0, 'rgba(8,2,6,0)'); g.addColorStop(1, 'rgba(8,2,6,0.55)'); ctx.fillStyle = g; ctx.fillRect(0, 760, vw, vh - 760); }
}
// ---------------------------------------------------------------- 2 · the hero, close (the same figure, big)
function cnHero23(t) {
  const z = cam.z, bgm = Math.round(sv('hfBg', 0)), wk = clamp(sv('hfWalk', 0)), x = vw * 0.46 - cam.x, y = 1290 - cam.y + 10 * wk * Math.abs(Math.sin(t * 5.2));
  if (bgm === 0) { const g = ctx.createLinearGradient(0, 0, 0, vh); g.addColorStop(0, '#050824'); g.addColorStop(0.55, '#1b2360'); g.addColorStop(1, '#0a0b1c'); ctx.fillStyle = g; ctx.fillRect(0, 0, vw, vh); glow16([vw * 0.74, 250], 330, '200,214,255', 0.5); ctx.beginPath(); ctx.arc(vw * 0.74, 250, 120, 0, 7); ctx.fillStyle = '#eef1ff'; ctx.fill(); cnStreaks23(40, 2451, t, -0.08, '220,230,255', 0, vh, 700); }
  else if (bgm === 1) { const g = ctx.createLinearGradient(0, 0, 0, vh); g.addColorStop(0, '#0b0a18'); g.addColorStop(0.5, '#1d1a30'); g.addColorStop(1, '#07060e'); ctx.fillStyle = g; ctx.fillRect(0, 0, vw, vh);
    for (let i = 0; i < 4; i++) { const xx = vw + 200 - ((t * 240 * wk + i * 260 + 60) % (vw + 500)), yy = 300 + 30 * (i % 2); glow16([xx, yy], 230, '255,150,70', 0.34); ctx.fillStyle = '#2a2436'; ctx.fillRect(xx - 5, yy, 10, 70); ctx.beginPath(); ctx.ellipse(xx, yy - 8, 9, 15, 0, 0, 7); ctx.fillStyle = '#ffd27a'; ctx.fill(); }
    ctx.fillStyle = 'rgba(0,0,0,0.25)'; for (let i = 0; i < 9; i++) { const xx = vw + 100 - ((t * 240 * wk + i * 90) % (vw + 200)); ctx.fillRect(xx, 0, 3, vh); } }
  else { const g = ctx.createRadialGradient(vw / 2, 480, 40, vw / 2, 480, 700); g.addColorStop(0, '#5a0d22'); g.addColorStop(0.5, '#22050f'); g.addColorStop(1, '#040106'); ctx.fillStyle = g; ctx.fillRect(0, 0, vw, vh); }
  cnBig23(() => dgLegend23([0, 0, 0], lhOpts23(t, { a: 1, k: 1, ph: t * 5.2, run: wk * 0.6, direct: 1, noShadow: 1, fxk: 0.45, key: clamp(sv('hfKey', sv('lhKey', 0))) })), x, y, 520 * z);
  const vg = ctx.createRadialGradient(vw / 2, 470, 220, vw / 2, 470, 640); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,8,0.6)'); ctx.fillStyle = vg; ctx.fillRect(0, 0, vw, vh);
}
// ---------------------------------------------------------------- 3 · the clash: two panels cut by a diagonal, the hero under it, Minus over it
function cnClash23(t) {
  const u = clamp(sv('clU', 1)), e = eOutBack(u, 0.9), hit = clamp(sv('clHit', 0)), INK = '#0a0a12', DL = x => 610 - (x + 20) * 260 / (vw + 40), XA = -1200, XB = vw + 1200, top = () => { ctx.beginPath(); ctx.moveTo(XA, -1500); ctx.lineTo(XB, -1500); ctx.lineTo(XB, DL(XB)); ctx.lineTo(XA, DL(XA)); ctx.closePath(); }, bot = () => { ctx.beginPath(); ctx.moveTo(XA, DL(XA)); ctx.lineTo(XB, DL(XB)); ctx.lineTo(XB, vh + 1500); ctx.lineTo(XA, vh + 1500); ctx.closePath(); },
    cs = sv('clS', 1), cdy = sv('clDy', 0);                                                 // clS / clDy: the whole picture smaller and lower (the cover of Day 23, under its title)
  ctx.fillStyle = '#05040c'; ctx.fillRect(0, 0, vw, vh); ctx.save(); ctx.translate(vw / 2, vh / 2 + cdy); ctx.scale(cs, cs); ctx.translate(-vw / 2, -vh / 2);
  ctx.save(); top(); ctx.clip(); let g = ctx.createLinearGradient(0, 0, vw, 600); g.addColorStop(0, '#2a1470'); g.addColorStop(0.55, '#6a2ad0'); g.addColorStop(1, '#c0307a'); ctx.fillStyle = g; ctx.fillRect(XA, -1500, XB - XA, vh + 3000); cnStreaks23(34, 2461, t, -0.45, '255,255,255', 100, 900, 1300);
  cnBig23(() => dgMinus21([0, 0, 0], { t, a: 1, k: 1, f: -1, fly: 1, grin: 0.2, book: 1, bookOpen: 1, cast: 1, direct: 1, fxk: 0.3 }), lerp(vw + 320, 372, e), 470, 330);
  ctx.restore();
  ctx.save(); bot(); ctx.clip(); g = ctx.createLinearGradient(0, 400, vw, vh); g.addColorStop(0, '#7a4a08'); g.addColorStop(0.5, '#d89a1c'); g.addColorStop(1, '#fff0b0'); ctx.fillStyle = g; ctx.fillRect(XA, -1500, XB - XA, vh + 3000); cnStreaks23(34, 2471, t + 3, -0.45, '255,255,255', 300, 1300, -1300);
  ctx.restore();
  ctx.save(); ctx.lineJoin = 'round'; ctx.beginPath(); ctx.moveTo(XA, DL(XA)); ctx.lineTo(XB, DL(XB)); ctx.strokeStyle = INK; ctx.lineWidth = 16; ctx.stroke(); ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 6; ctx.stroke(); ctx.restore();
  cnBig23(() => dgLegend23([0, 0, 0], { t, a: 1, k: 1, f: 1, guard: 1, glow: 1, direct: 1, noShadow: 1, fxk: 0.5 }), lerp(-380, 96, e) + 6 * Math.sin(t * 31) * (hit > 0.01 && hit < 0.6 ? 1 : 0), 1322, 400);
  // where they meet: the shield of hexagons and the edge of the blade
  const m = [296, 462]; ctx.save(); ctx.globalCompositeOperation = 'lighter'; const k = clamp(u * 2 - 1);
  if (k > 0.01) { ctx.translate(m[0] + 30, m[1] - 34); ctx.rotate(-0.45); ctx.scale(0.55, 1); const hh = 26; let n = 0; for (let r = -5; r <= 5; r++) for (let q = -5; q <= 5; q++) { const x = hh * 1.732 * (q + 0.5 * (r & 1)), y = hh * 1.5 * r, d = Math.hypot(x, y); if (d > 128) continue; n++; const gl = Math.max(0, 1 - Math.abs(d - hit * 190) / 40) + (hash(n, Math.floor(t * 6) + 2481) > 0.9 ? 0.4 : 0);
      ctx.beginPath(); for (let j = 0; j < 6; j++) { const an = PI / 6 + j * PI / 3; j ? ctx.lineTo(x + hh * 0.95 * Math.cos(an), y + hh * 0.95 * Math.sin(an)) : ctx.moveTo(x + hh * 0.95 * Math.cos(an), y + hh * 0.95 * Math.sin(an)); } ctx.closePath(); ctx.fillStyle = `rgba(200,165,255,${(0.14 + 0.5 * Math.min(1, gl)) * k})`; ctx.fill(); ctx.strokeStyle = `rgba(240,228,255,${0.9 * k})`; ctx.lineWidth = 2.4; ctx.stroke(); } }
  ctx.restore();
  if (hit > 0.01 && hit < 0.99) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow16(m, 120 + 260 * hit, '255,244,220', 1 - hit); ctx.strokeStyle = `rgba(255,255,255,${1 - hit})`; ctx.lineCap = 'round'; for (let i = 0; i < 18; i++) { const an = hash(i, 2491) * 2 * PI, r0 = 20 + 160 * hit, r1 = r0 + 30 + 110 * hash(i, 2492); ctx.lineWidth = 2 + 4 * hash(i, 2493); ctx.beginPath(); ctx.moveTo(m[0] + Math.cos(an) * r0, m[1] + Math.sin(an) * r0); ctx.lineTo(m[0] + Math.cos(an) * r1, m[1] + Math.sin(an) * r1); ctx.stroke(); } ctx.restore(); }
  ctx.restore();
}
// ---------------------------------------------------------------- 4 · the red key, thrown
function cnKeyDraw23(s, lit) { const INK = '#0a0a12'; ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  ctx.strokeStyle = INK; ctx.lineWidth = 0.32 * s; ctx.beginPath(); ctx.arc(-1.2 * s, 0, 0.62 * s, 0, 7); ctx.moveTo(-0.55 * s, 0); ctx.lineTo(1.75 * s, 0); ctx.moveTo(1.05 * s, 0); ctx.lineTo(1.05 * s, 0.62 * s); ctx.moveTo(1.6 * s, 0); ctx.lineTo(1.6 * s, 0.5 * s); ctx.stroke();
  ctx.strokeStyle = '#e8c15a'; ctx.lineWidth = 0.19 * s; ctx.beginPath(); ctx.arc(-1.2 * s, 0, 0.62 * s, 0, 7); ctx.moveTo(-0.55 * s, 0); ctx.lineTo(1.75 * s, 0); ctx.moveTo(1.05 * s, 0); ctx.lineTo(1.05 * s, 0.62 * s); ctx.moveTo(1.6 * s, 0); ctx.lineTo(1.6 * s, 0.5 * s); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(-1.2 * s, -0.4 * s); ctx.lineTo(-0.86 * s, 0); ctx.lineTo(-1.2 * s, 0.4 * s); ctx.lineTo(-1.54 * s, 0); ctx.closePath(); const g = ctx.createLinearGradient(-1.5 * s, -0.4 * s, -0.9 * s, 0.4 * s); g.addColorStop(0, '#ff9aa6'); g.addColorStop(0.5, '#ff2a40'); g.addColorStop(1, '#a00018'); ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 0.07 * s; ctx.stroke();
  if (lit > 0.01) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow16([-1.2 * s, 0], 1.6 * s, '255,40,70', 0.8 * lit); ctx.restore(); } }
function cnKey23(t) {
  const u = clamp(sv('kfU', 0)), z = cam.z, bg = ctx.createRadialGradient(vw * 0.7, 300, 30, vw / 2, 480, 760); bg.addColorStop(0, '#4a1038'); bg.addColorStop(0.5, '#1a0822'); bg.addColorStop(1, '#040208'); ctx.fillStyle = bg; ctx.fillRect(0, 0, vw, vh);
  cnStreaks23(46, 2501, t, -0.62, '255,150,170', 200, 1300, 1500);
  const p = [lerp(70, 400, u) - cam.x, lerp(800, 330, u) - 150 * Math.sin(PI * u) - cam.y], s = 78 * z * lerp(0.8, 1.15, u);
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let j = 1; j <= 6; j++) { const uu = Math.max(0, u - j * 0.035), q = [lerp(70, 400, uu) - cam.x, lerp(800, 330, uu) - 150 * Math.sin(PI * uu) - cam.y]; glow16(q, 150 - j * 12, '255,40,70', 0.34 * (1 - j / 7)); } ctx.restore();
  ctx.save(); ctx.translate(p[0], p[1]); ctx.rotate(-0.6 + u * 4 * PI); cnKeyDraw23(s, 1); ctx.restore();
}
// ---------------------------------------------------------------- the pages of Day 23 (called by cnBookOpen22): 4 = REALITY, one line rewritten · 5 = the chapters: REALITY opens with the key, CHAOS cracks alone
function cnPage23(pg, t, BRN, INK, scrib) {
  if (pg === 4 || pg === 6) { const st = clamp(sv('rwS', 0)), wr = clamp(sv('rwW', 0)), GOLD = '#b07a00';
    ctx.fillStyle = GOLD; ctx.textAlign = 'center'; ctx.font = '400 112px Anton'; ctx.fillText('III', -118, -6); ctx.font = '400 40px Anton'; ctx.fillText('REALITY', -118, 50); ctx.strokeStyle = BRN; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-196, 68); ctx.lineTo(-40, 68); ctx.stroke(); scrib(-204, 92, 176, 3, 2511, 0.5); scrib(-204, -140, 176, 1, 2512, 0.5);
    const OLD = pg === 6 ? ['THE KEY', 'IS', 'LOST.'] : ['THE HERO', 'REACHED', 'THE HEART.'], NEW = pg === 6 ? ['THERE ARE', '2 MORE', 'KEYS.'] : ['THE HERO', 'NEVER', 'GOT IN.']; ctx.font = '400 31px Anton';
    OLD.forEach((s, i) => { const y = -98 + i * 37, w = ctx.measureText(s).width; ctx.fillStyle = `rgba(43,28,18,${0.92 - 0.5 * st})`; ctx.fillText(s, 118, y); const k = clamp(st * 3.4 - i * 0.8); if (k > 0.01) { ctx.beginPath(); ctx.moveTo(118 - w / 2 - 8, y - 11 + (i % 2 ? 2 : -2)); ctx.lineTo(118 - w / 2 - 8 + (w + 16) * k, y - 11 + (i % 2 ? -3 : 3)); ctx.strokeStyle = '#d21a2e'; ctx.lineWidth = 5; ctx.stroke(); } });
    const tot = NEW.join('').length; let done = Math.floor(wr * tot + 0.001), penX = null, penY = null;
    NEW.forEach((s, i) => { const y = 36 + i * 40, n = Math.max(0, Math.min(s.length, done)); done -= s.length; if (n <= 0) return; const part = s.slice(0, n), w = ctx.measureText(s).width, x0 = 118 - w / 2; ctx.textAlign = 'left'; ctx.font = '400 34px Anton'; const w2 = ctx.measureText(s).width, x1 = 118 - w2 / 2;
      ctx.lineWidth = 6; ctx.strokeStyle = '#2b1c12'; ctx.strokeText(part, x1, y); ctx.fillStyle = '#ffc928'; ctx.fillText(part, x1, y); if (n < s.length || (done <= 0 && wr < 0.999)) { penX = x1 + ctx.measureText(part).width; penY = y - 12; } ctx.textAlign = 'center'; ctx.font = '400 31px Anton'; });
    if (penX != null) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow16([penX, penY], 46, '255,220,120', 0.9); ctx.restore(); }
    if (wr > 0.5) { const k2 = (wr - 0.5) * 2, gg = ctx.createRadialGradient(118, 70, 10, 118, 70, 150); gg.addColorStop(0, `rgba(255,214,90,${0.3 * k2})`); gg.addColorStop(1, 'rgba(255,214,90,0)'); ctx.fillStyle = gg; ctx.beginPath(); ctx.arc(118, 70, 150, 0, 7); ctx.fill(); }
    return; }
  // 5 · the chapters
  const un1 = clamp(sv('bkUn1', 0)), un2 = clamp(sv('bkUn2', 0)), un3 = clamp(sv('bkUn3', 0));
  ctx.fillStyle = BRN; ctx.textAlign = 'center'; ctx.font = '400 22px Anton'; ctx.fillText('CHAPTERS', -118, -116); ctx.strokeStyle = BRN; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-184, -104); ctx.lineTo(-52, -104); ctx.stroke();
  ctx.font = '400 88px Anton'; ctx.fillStyle = '#5a2fe0'; ctx.fillText('I', -118, -8); ctx.font = '400 34px Anton'; ctx.fillText('BARRIERS', -118, 34);
  ctx.strokeStyle = '#6a3cff'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(-118, 108, 46, PI, 2 * PI); ctx.closePath(); ctx.fillStyle = 'rgba(106,60,255,0.18)'; ctx.fill(); ctx.stroke(); ctx.save(); ctx.translate(-118, 136); ctx.rotate(-0.08); ctx.font = '400 20px Anton'; ctx.fillStyle = '#5a2fe0'; ctx.fillText('OPEN', 0, 0); ctx.restore();
  for (let i = 0; i < 3; i++) { const y = -98 + i * 98, [num, name, col] = CH22[i], un = i === 1 ? un2 : i === 2 ? un3 : un1, lit = i === 1 ? clamp(Math.max(sv('bkL2', 0), un2 * 4)) : i === 2 ? clamp(Math.max(sv('bkL3', 0), un3 * 4)) : clamp(Math.max(sv('bkL1', 0), un1 * 4));
    const turn = i < 2 ? eInOut3(clamp((un - 0.36) / 0.22)) : 0, brk = i < 2 ? clamp((un - 0.58) / 0.3) : clamp((un - 0.45) / 0.4), open = i < 2 ? clamp((un - 0.62) / 0.2) : 0, shk = un > 0.01 && brk < 0.99 ? Math.sin(t * 60) * (i === 2 ? 5 * Math.min(1, un * 2.5) : 2.5 * (un > 0.3 ? 1 : 0)) * (1 - brk) : 0;
    ctx.save(); ctx.translate(shk, y);
    if (lit > 0.01) { const hg = ctx.createRadialGradient(52, 0, 4, 52, 0, 70 + 40 * brk); hg.addColorStop(0, `rgba(${col},${0.55 * lit})`); hg.addColorStop(1, `rgba(${col},0)`); ctx.fillStyle = hg; ctx.beginPath(); ctx.arc(52, 0, 70 + 40 * brk, 0, 7); ctx.fill(); }
    if (brk < 0.999) { ctx.save(); ctx.globalAlpha *= 1 - brk; ctx.setLineDash([9, 5]); for (const s of [-1, 1]) { const dy = s * 46 * brk * brk; ctx.strokeStyle = INK; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(12, s * 30 + dy); ctx.lineTo(224, -s * 30 + dy - s * 30 * brk); ctx.stroke(); ctx.strokeStyle = '#9a9aa6'; ctx.lineWidth = 3.4; ctx.stroke(); } ctx.setLineDash([]); ctx.restore(); }
    ctx.textAlign = 'left'; ctx.font = '400 34px Anton'; ctx.lineWidth = 8; ctx.strokeStyle = lit > 0.01 ? INK : '#f3ead0'; ctx.strokeText(name, 92, 14); ctx.fillStyle = lit > 0.01 ? `rgb(${col})` : BRN; ctx.fillText(name, 92, 14);
    ctx.font = '400 15px Anton'; ctx.lineWidth = 5; ctx.strokeStyle = '#f3ead0'; ctx.strokeText(num, 93, -22); ctx.fillStyle = 'rgba(43,28,18,0.8)'; ctx.fillText(num, 93, -22);
    if (open > 0.01) { ctx.save(); ctx.translate(196, -24); ctx.rotate(-0.1); ctx.scale(0.6 + 0.4 * eOutBack(open, 1.6), 0.6 + 0.4 * eOutBack(open, 1.6)); ctx.globalAlpha *= open; ctx.font = '400 17px Anton'; ctx.textAlign = 'center'; ctx.lineWidth = 5; ctx.strokeStyle = INK; ctx.strokeText('OPEN', 0, 0); ctx.fillStyle = `rgb(${col})`; ctx.fillText('OPEN', 0, 0); ctx.restore(); }
    if (i === 2 && brk > 0.01) { for (let k = 0; k < 4; k++) { const an = k * PI / 2 + 0.6, d = 54 * eOut3(brk); ctx.save(); ctx.translate(52 + Math.cos(an) * d, Math.sin(an) * d + 30 * brk * brk); ctx.rotate(an + brk * 3); ctx.globalAlpha *= 1 - brk * brk; ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, 29, -0.75, 0.75); ctx.closePath(); ctx.fillStyle = `rgb(${col})`; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 3; ctx.stroke(); ctx.restore(); } }
    else { ctx.save(); ctx.translate(52, 0); ctx.rotate(turn * PI / 2); ctx.beginPath(); for (let k = 0; k < 24; k++) { const an = k * PI / 12, r = k % 2 ? 31 : 27; k ? ctx.lineTo(Math.cos(an) * r, Math.sin(an) * r) : ctx.moveTo(r, 0); } ctx.closePath(); ctx.fillStyle = lit > 0.01 ? `rgb(${col})` : '#7a1a22'; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 3; ctx.stroke();
      ctx.beginPath(); ctx.arc(0, 0, 19, 0, 7); ctx.strokeStyle = 'rgba(10,10,18,0.4)'; ctx.lineWidth = 2; ctx.stroke(); ctx.fillStyle = (i < 2 && un > 0.3) ? (i ? '#ff2038' : '#eaf6ff') : INK; ctx.beginPath(); ctx.arc(0, -4, 7, 0, 7); ctx.fill(); ctx.beginPath(); ctx.moveTo(-3.5, -1); ctx.lineTo(3.5, -1); ctx.lineTo(6.5, 12); ctx.lineTo(-6.5, 12); ctx.closePath(); ctx.fill(); ctx.restore(); }
    if (i === 2 && un > 0.01) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; const kc = Math.min(1, un * 2.2); for (let j = 0; j < 8; j++) { const an = j * PI / 4 + 0.3 + (hash(j, 2521) - 0.5) * 0.5, Lc = (50 + 120 * hash(j, 2522)) * kc; ctx.beginPath(); ctx.moveTo(52, 0); for (let k = 1; k <= 5; k++) { const d = Lc * k / 5, jg = (hash(j * 7 + k, 2523) - 0.5) * 20; ctx.lineTo(52 + Math.cos(an) * d - Math.sin(an) * jg, Math.sin(an) * d + Math.cos(an) * jg); }
        ctx.strokeStyle = `rgba(${col},${0.6 * kc})`; ctx.lineWidth = 6; ctx.stroke(); ctx.strokeStyle = `rgba(255,240,245,${0.95 * kc})`; ctx.lineWidth = 2; ctx.stroke(); }
      if (brk > 0.01) { glow16([52, 0], 60 + 220 * brk, col, 0.8 * (1 - 0.5 * brk)); for (let j = 0; j < 12; j++) { const uu = (t * 0.9 + hash(j, 2531)) % 1, an = -PI / 2 + (hash(j, 2532) - 0.5) * 2.6, r = 30 + 240 * uu; ctx.beginPath(); ctx.arc(52 + Math.cos(an) * r + 14 * Math.sin(t * 5 + j), Math.sin(an) * r, 3 + 7 * (1 - uu), 0, 7); ctx.fillStyle = `rgba(${col},${0.7 * brk * (1 - uu)})`; ctx.fill(); } }
      ctx.restore(); }
    if (i < 2 && un > 0.005 && un < 0.62) { const kin = eOut3(clamp(un / 0.32)), kx = lerp(-250, 30, kin), sc = un > 0.36 ? lerp(1, 0.55, clamp((un - 0.36) / 0.22)) : 1; ctx.save(); ctx.translate(kx, -4); ctx.rotate(turn * PI / 2 * 0); ctx.scale(sc, sc); ctx.globalAlpha *= 1 - clamp((un - 0.52) / 0.1); cnKeyDraw23(13, 1); ctx.restore(); }
    ctx.restore(); }
}
function dgCine23(t) {
  const m = Math.round(sv('cn23', 0)); ctx.save(); ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
  if (m === 1) cnHeart23(t); else if (m === 2) cnHero23(t); else if (m === 3) cnClash23(t); else if (m === 4) cnKey23(t);
  ctx.restore();
}
// ---------------------------------------------------------------- over any picture: the night rewinds (torn bands, a blue tint, scan lines, a mark)
function dgFx23(t) {
  const rw = clamp(sv('rw23', 0)); if (rw <= 0.01) return; const W = vw * dpr, H = vh * dpr, fr = Math.floor(t * 30);
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
  for (let i = 0; i < 10; i++) { const y = Math.floor(hash(i, fr + 2541) * H), h = Math.max(2, Math.floor((6 + 60 * hash(i, fr + 2542)) * dpr * rw)), dx = Math.round((hash(i, fr + 2543) - 0.5) * 150 * dpr * rw); if (y + h > H) continue; ctx.drawImage(ctx.canvas, 0, y, W, h, dx, y, W, h); }
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.fillStyle = `rgba(70,110,255,${0.17 * rw})`; ctx.fillRect(0, 0, vw, vh);
  ctx.fillStyle = `rgba(0,0,12,${0.2 * rw})`; for (let y = (fr * 3) % 6; y < vh; y += 6) ctx.fillRect(0, y, vw, 2);
  for (let i = 0; i < 4; i++) { const y = hash(i, fr + 2551) * vh; ctx.fillStyle = `rgba(255,255,255,${0.45 * rw * hash(i, fr + 2552)})`; ctx.fillRect(0, y, vw, 1.5 + 4 * hash(i, fr + 2553)); }
  const mk = clamp(sv('rwMark', 1)) * rw, bl = (t * 3) % 1 < 0.7 ? 1 : 0.35; if (mk > 0.01) { ctx.globalAlpha = 0.6 * mk * bl; ctx.fillStyle = '#ffffff'; ctx.strokeStyle = '#0a0a12'; ctx.lineWidth = 5; ctx.lineJoin = 'round'; for (const ox of [-46, 34]) { ctx.beginPath(); ctx.moveTo(vw / 2 + ox + 40, 372); ctx.lineTo(vw / 2 + ox - 34, 420); ctx.lineTo(vw / 2 + ox + 40, 468); ctx.closePath(); ctx.stroke(); ctx.fill(); } }
  ctx.restore();
}
