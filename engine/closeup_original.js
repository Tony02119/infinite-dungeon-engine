/* Infinite Wood close-up renderer: the hand-drawn village of the first site, with everything built on Day 3.
   Drawn live on a canvas over the map when you zoom in on the village. */
(function () {
'use strict';
// ------------------------------------------------------------------ constants
const JOBS = [
  { id: 'lumberjack', name: 'Lumberjack', desc: 'Cuts the wood for every building.', roof: [0.62, 0.36, 0.24], hat: null, tool: 'axe' },
  { id: 'farmer', name: 'Farmer', desc: 'Feeds the village.', roof: [0.72, 0.58, 0.30], hat: 'straw', tool: 'fork' },
  { id: 'builder', name: 'Builder', desc: 'Speeds up the buildings you vote for.', roof: [0.42, 0.45, 0.50], hat: 'helmet', tool: 'hammer' },
  { id: 'scout', name: 'Scout', desc: 'Explores the forest and finds hidden clues.', roof: [0.28, 0.42, 0.30], hat: 'hood', tool: 'lantern' },
  { id: 'healer', name: 'Healer', desc: 'Heals the village after attacks.', roof: [0.30, 0.50, 0.52], hat: 'whitehood', tool: 'bag' },
  { id: 'blacksmith', name: 'Blacksmith', desc: 'Works at the Forge: weapons and armour.', roof: [0.35, 0.30, 0.30], hat: null, tool: 'hammer' },
  { id: 'archer', name: 'Archer', desc: 'Watches from the Tower and the Wall.', roof: [0.40, 0.48, 0.28], hat: 'hood', tool: 'bow' },
  { id: 'soldier', name: 'Soldier', desc: 'Trained at the camp. Pushed the goblins back.', roof: [0.42, 0.06, 0.12], hat: 'steel', tool: 'spear' },
  { id: 'cook', name: 'Cook', desc: 'Helps the chef feed the village.', roof: [0.85, 0.80, 0.70], hat: 'chef', tool: 'ladle' },
  { id: 'mage', name: 'Mage', desc: 'Reserved for a special event.', locked: 'Special event', roof: [0.40, 0.30, 0.55], hat: 'mage', tool: 'staff' },
];
const JOB = Object.fromEntries(JOBS.map(j => [j.id, j]));
const COLORS = [[0.66, 0.19, 0.15], [0.20, 0.38, 0.70], [0.24, 0.52, 0.28], [0.85, 0.65, 0.18], [0.48, 0.28, 0.62], [0.88, 0.86, 0.80]];
const COLOR_NAMES = ['Red', 'Blue', 'Green', 'Gold', 'Purple', 'White'];
const BAD = ['fuck', 'shit', 'bitch', 'nazi', 'hitler', 'pute', 'salope', 'connard', 'encule', 'enculé', 'nique', 'merde', 'negro', 'nigg', 'fdp', 'pd'];
const PI = Math.PI;
const HS = 0.38, BORDEAUX = [0.42, 0.06, 0.12];
const hash = (i, k = 0) => { const x = Math.sin(i * 12.9898 + k * 78.233) * 43758.5453; return x - Math.floor(x); };
const css = c => `rgb(${Math.round(c[0] * 255)},${Math.round(c[1] * 255)},${Math.round(c[2] * 255)})`;
const rgba = (c, a) => `rgba(${Math.round(c[0] * 255)},${Math.round(c[1] * 255)},${Math.round(c[2] * 255)},${a})`;
const clamp = (x, a = 0, b = 1) => x < a ? a : x > b ? b : x;
const lerp = (a, b, t) => a + (b - a) * t;
const ease = t => { t = clamp(t); return t * t * (3 - 2 * t); };
const $ = id => document.getElementById(id);
let WD = null, D2 = null, C3 = null, IMG = {}, PAT = {};
const NIGHT = false;
const cam = { x: 0, y: 0, z: 1 };
let vw = 0, vh = 0, dpr = 1, base = 1;
let canvas = null, ctx = null;
// ------------------------------------------------------------------ projection
const COS = 0.86, KT = 0.60;
let A = 560, sc = 1, eye = [0, 0];
function setup() { A = 560 / Math.pow(Math.min(cam.z, 2.6), 0.8); sc = base * cam.z; eye = [cam.x, cam.y + A * KT * 1.4]; }
const S = h => A / (A - h);
function P(x, y, h) { const s = A / (A - h); return [cam.x + (x - cam.x) * s, cam.y + (y - cam.y) * s - h * KT / COS]; }
function toScreen(x, y) { return [vw / 2 + (x - cam.x) * sc, vh / 2 + (y - cam.y) * sc * COS]; }
function toWorld(sx, sy) { return [cam.x + (sx - vw / 2) / sc, cam.y + (sy - vh / 2) / (sc * COS)]; }

// ------------------------------------------------------------------ drawing primitives
function poly(pts) { ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]); ctx.closePath(); }
function line(pts, color, w) { ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]); ctx.strokeStyle = color; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.stroke(); }
function ell(x, y, rx, ry, rot = 0) { ctx.beginPath(); ctx.ellipse(x, y, Math.max(rx, 1e-3), Math.max(ry ?? rx, 1e-3), rot, 0, 2 * PI); }
function fs(fill, stroke, lw = 1) { if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = lw; ctx.lineJoin = 'round'; ctx.stroke(); } }
function smoothPath(P0, close) {
  const n = P0.length;
  const Pp = close ? [P0[n - 1], ...P0, P0[0], P0[1]] : [P0[0], ...P0, P0[n - 1]];
  ctx.beginPath(); ctx.moveTo(Pp[1][0], Pp[1][1]);
  for (let i = 1; i < Pp.length - 2; i++) {
    const p0 = Pp[i - 1], p1 = Pp[i], p2 = Pp[i + 1], p3 = Pp[i + 2];
    ctx.bezierCurveTo(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1]);
  }
  if (close) ctx.closePath();
}
function rrect(x, y, w, h, r) { ctx.beginPath(); ctx.roundRect(x, y, w, h, Math.min(r, w / 2, h / 2)); }
function glow(x, y, r, c, a) {
  const g = ctx.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, rgba(c, a)); g.addColorStop(0.35, rgba(c, a * 0.45)); g.addColorStop(1, rgba(c, 0));
  ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, 2 * PI); ctx.fill();
}
function pattern(name, scale) { const p = PAT[name]; p.setTransform(new DOMMatrix().scale(1 / scale)); return p; }
function drawDockBridge() {
  const [dx0, dy, dx1] = D2.dock;
  rrect(dx0, dy - 9, dx1 - dx0, 18, 1.5); fs(css([0.48, 0.33, 0.19]), css([0.2, 0.12, 0.06]), 0.8);
  for (let k = 0; k < Math.floor((dx1 - dx0) / 4); k++) line([[dx0 + k * 4, dy - 9], [dx0 + k * 4, dy + 9]], 'rgba(77,51,26,0.7)', 0.5);
  for (let xx = dx0 + 4; xx < dx1; xx += 10) for (const yy of [dy - 10, dy + 10]) { ell(xx, yy, 1.6); fs(css([0.3, 0.2, 0.12])); }
  const [bx0, by, bx1] = D2.bridge, L = bx1 - bx0, h = 7;
  rrect(bx0 + 6, by, L, 16, 2); fs('rgba(0,0,0,0.35)');
  const p0 = P(bx0, by - 8, h), p1 = P(bx1, by - 8, h), p2 = P(bx1, by + 8, h), p3 = P(bx0, by + 8, h);
  poly([p3, p2, P(bx1, by + 8, 0), P(bx0, by + 8, 0)]); fs(css([0.30, 0.19, 0.10]));
  poly([p0, p1, p2, p3]); fs(css([0.58, 0.40, 0.22]), css([0.22, 0.13, 0.06]), 0.7);
  for (let k = 0; k <= L / 4; k++) line([P(bx0 + k * 4, by - 8, h), P(bx0 + k * 4, by + 8, h)], 'rgba(82,51,26,0.6)', 0.5);
  for (const yy of [by - 8, by + 8]) {
    line([P(bx0, yy, h + 5), P(bx1, yy, h + 5)], css([0.36, 0.22, 0.11]), 1.4);
    for (let xx = bx0; xx <= bx1 + 0.1; xx += 8) line([P(xx, yy, h), P(xx, yy, h + 5)], css([0.3, 0.18, 0.09]), 1.1);
  }
}

function drawProps(t) {
  // log pile
  const px = -78, py = 4;
  for (let k = 0; k < Math.min(WD.pile, 24); k++) {
    const row = Math.floor(k / 6), col = k % 6;
    const lx = px + row * 3.2 - 6, ly = py - 15 + col * 5.2 + (row % 2) * 2.6;
    rrect(lx - 9, ly - 2.3, 18, 4.6, 2.3); fs(css([0.44, 0.29, 0.16]), css([0.2, 0.12, 0.06]), 0.6);
    ell(lx + 9, ly, 2.0, 2.3); fs(css([0.85, 0.68, 0.44]));
    ell(lx + 9, ly, 0.9); fs(css([0.6, 0.44, 0.26]));
  }
  // chopping block
  const bx = 46, by = 44;
  ell(bx + 1.5, by + 2, 6.2); fs('rgba(0,0,0,0.35)');
  ell(bx, by, 5.6); fs(css([0.42, 0.27, 0.15]));
  ell(bx, by, 4.6); fs(css([0.84, 0.66, 0.42]));
  ell(bx, by, 2.4); fs(null, css([0.6, 0.44, 0.26]), 0.4);
  // campfire
  const fx = -14, fy = 60;
  for (let k = 0; k < 9; k++) { const a = 2 * PI * k / 9; ell(fx + Math.cos(a) * 7.5, fy + Math.sin(a) * 7.5, 2.4, 2.0, a); fs(css([0.45, 0.45, 0.44]), css([0.2, 0.2, 0.2]), 0.5); }
  ell(fx, fy, 6); fs(css([0.12, 0.09, 0.07]));
  for (let k = 0; k < 4; k++) { const a = k * PI / 4 + 0.3; line([[fx - Math.cos(a) * 5, fy - Math.sin(a) * 5], [fx + Math.cos(a) * 5, fy + Math.sin(a) * 5]], css([0.3, 0.18, 0.1]), 2.2); }
  const fl = 1 + 0.15 * Math.sin(t * 17) + 0.1 * Math.sin(t * 29 + 1);
  for (const [rr, c] of [[5.5, [1, 0.35, 0.05]], [3.8, [1, 0.65, 0.15]], [2.0, [1, 0.95, 0.6]]]) { ell(fx + 0.6 * Math.sin(t * 11), fy + 0.6 * Math.cos(t * 13), rr * fl); fs(rgba(c, 0.95)); }
  // bedroll
  rrect(fx + 14, fy - 4, 12, 7, 3); fs(css([0.55, 0.33, 0.2]), css([0.25, 0.14, 0.08]), 0.6);
  rrect(fx + 15, fy - 3.4, 4, 5.8, 2); fs(css([0.7, 0.2, 0.18]));
}

// ------------------------------------------------------------------ trees
function drawTreeShadow(tr, sun) {
  const L = sun[2] * WD.TREE_H * tr.h * 0.75, s = tr.r / WD.RS * (tr.burnt ? 0.7 : 1.08), half = WD.SZ / 2;
  ctx.save(); ctx.translate(tr.x + sun[0] * L, tr.y + sun[1] * L); ctx.rotate(Math.atan2(sun[1], sun[0])); ctx.scale(s * (1 + 0.35 * sun[2]), s);
  ctx.drawImage(IMG.s[tr.v], -half, -half); ctx.restore();
}
function drawTree(tr, t, lower) {
  if (tr.burnt) return drawCharred(tr, lower);
  const ht = WD.TREE_H * tr.h, half = WD.SZ / 2;
  const ox = 1.3 * Math.sin(t * 1.3 + tr.ph + tr.x * 0.01), oy = 0.7 * Math.cos(t * 1.1 + tr.ph);
  if (lower) {
    const hl = ht * 0.55, p1 = P(tr.x + ox * 0.5, tr.y + oy * 0.5, hl);
    line([[tr.x, tr.y], p1], css([0.20, 0.13, 0.08]), tr.r * 0.18);
    line([[tr.x - tr.r * 0.03, tr.y], [p1[0] - tr.r * 0.03, p1[1]]], css([0.36, 0.25, 0.15]), tr.r * 0.06);
    const s = tr.r / WD.RS * 1.08 * S(hl);
    ctx.save(); ctx.translate(p1[0], p1[1]); ctx.scale(s, s * 0.95); ctx.rotate(tr.ph + 0.7); ctx.drawImage(IMG.d[tr.v], -half, -half); ctx.restore();
  }
  const p2 = P(tr.x + ox, tr.y + oy, ht), s = tr.r / WD.RS * S(ht) * 0.95;
  ctx.save(); ctx.translate(p2[0], p2[1]); ctx.scale(s, s); ctx.rotate(tr.ph); ctx.drawImage(IMG.c[tr.v], -half, -half); ctx.restore();
}

function drawCrownOnly(tr) {
  const ht = WD.TREE_H * tr.h, p2 = P(tr.x, tr.y, ht), half = WD.SZ / 2;
  const s = tr.r / WD.RS * S(ht) * (tr.burnt ? 0.62 : 0.95);
  ctx.save(); if (tr.burnt) ctx.globalAlpha = 0.8; ctx.translate(p2[0], p2[1]); ctx.scale(s, s); ctx.rotate(tr.ph); ctx.drawImage((tr.burnt ? IMG.ch : IMG.c)[tr.v], -half, -half); ctx.restore();
}
const GLOW = document.createElement('canvas');
{ GLOW.width = GLOW.height = 64; const g = GLOW.getContext('2d'), gr = g.createRadialGradient(32, 32, 0, 32, 32, 32);
  gr.addColorStop(0, 'rgba(255,160,64,0.55)'); gr.addColorStop(0.35, 'rgba(255,150,60,0.25)'); gr.addColorStop(1, 'rgba(255,140,50,0)'); g.fillStyle = gr; g.fillRect(0, 0, 64, 64); }
// ------------------------------------------------------------------ houses
function houseShadow(h, sun) {
  if (sun[2] <= 0.01) return;
  const k = h.sc, HW = 28 * k + 5 * k, HH = 21 * k + 5 * k, L = sun[2] * 33 * k * 0.8 * 0.9;
  for (let i = 0; i < 5; i++) { const e = 3 - i * 1.3; rrect(h.x - HW + sun[0] * L - e, h.y - HH + sun[1] * L - e, 2 * HW + 2 * e, 2 * HH + 2 * e, 3 + e); fs('rgba(0,0,0,0.09)'); }
}
function drawHouse(h, sun) {
  const k = h.sc, ox = h.x, oy = h.y;
  const HW = 28 * k, HH = 21 * k, T = 3.4 * k, He = 17 * k, Hr = 33 * k, RW = 33 * k, RH = 27 * k;
  const Q = (x, y, z) => P(ox + x, oy + y, z);
  const ev = [eye[0] - ox, eye[1] - oy];
  const light = [-sun[0], -sun[1]];
  const segs = [[[-HW, -HH], [HW, -HH], [0, -1]], [[HW, -HH], [HW, HH], [1, 0]], [[HW, HH], [6 * k, HH], [0, 1]], [[-6 * k, HH], [-HW, HH], [0, 1]], [[-HW, HH], [-HW, -HH], [-1, 0]]];
  const faces = [];
  for (const [a, b, n] of segs) for (const side of [1, -1]) {
    const nf = [n[0] * side, n[1] * side], off = T * side;
    const pa = [a[0] + n[0] * off, a[1] + n[1] * off], pb = [b[0] + n[0] * off, b[1] + n[1] * off];
    const fc = [(pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2];
    if (nf[0] * (ev[0] - fc[0]) + nf[1] * (ev[1] - fc[1]) <= 0) continue;
    faces.push([Math.hypot(ev[0] - fc[0], ev[1] - fc[1]), pa, pb, nf, side]);
  }
  faces.sort((a, b) => b[0] - a[0]);
  const logs = 8;
  for (const [, pa, pb, nf, side] of faces) {
    const lit = clamp(nf[0] * light[0] + nf[1] * light[1], -1, 1);
    const kk = side > 0 ? 0.62 + 0.30 * lit : 0.42;
    const base3 = [0.56 * kk, 0.37 * kk, 0.21 * kk];
    poly([Q(...pa, 0), Q(...pb, 0), Q(...pb, He), Q(...pa, He)]); fs(css(base3), css([0.12, 0.07, 0.04]), 0.6);
    for (let j = 1; j <= logs; j++) {
      const hj = He * j / logs;
      line([Q(...pa, hj - 0.3), Q(...pb, hj - 0.3)], 'rgba(36,20,10,0.8)', 0.7);
      line([Q(...pa, hj - He / logs * 0.55), Q(...pb, hj - He / logs * 0.55)], rgba(base3.map(v => Math.min(1, v * 1.5)), 0.6), 0.6);
    }
    if (side > 0) {
      let wins = [];
      if (nf[1] === -1) wins = [-12 * k, 12 * k]; else if (nf[0] === 1) wins = [0]; else if (nf[1] === 1) wins = [-17 * k, 17 * k];
      const L = Math.hypot(pb[0] - pa[0], pb[1] - pa[1]), ux = (pb[0] - pa[0]) / L, uy = (pb[1] - pa[1]) / L;
      for (const w of wins) {
        const tp = nf[1] !== 0 ? (ux ? (w - pa[0]) / ux : 0) : (uy ? (w - pa[1]) / uy : 0);
        if (!(tp > 0 && tp < L)) continue;
        const cx = pa[0] + ux * tp, cy = pa[1] + uy * tp, hw = 4 * k;
        poly([Q(cx - ux * hw, cy - uy * hw, 7 * k), Q(cx + ux * hw, cy + uy * hw, 7 * k), Q(cx + ux * hw, cy + uy * hw, 12.5 * k), Q(cx - ux * hw, cy - uy * hw, 12.5 * k)]);
        fs(NIGHT ? 'rgba(255,190,90,0.95)' : css([0.10, 0.09, 0.12]), css([0.2, 0.12, 0.06]), 1.2);
        line([Q(cx, cy, 7 * k), Q(cx, cy, 12.5 * k)], css([0.3, 0.18, 0.09]), 0.6);
      }
    }
  }
  for (const [a, b, n] of segs) {
    const qa = [a[0] + n[0] * T, a[1] + n[1] * T], qb = [b[0] + n[0] * T, b[1] + n[1] * T], ia = [a[0] - n[0] * T, a[1] - n[1] * T], ib = [b[0] - n[0] * T, b[1] - n[1] * T];
    poly([Q(...qa, He), Q(...qb, He), Q(...ib, He), Q(...ia, He)]); fs(css([0.66, 0.46, 0.27]), css([0.25, 0.15, 0.08]), 0.5);
  }
  for (const [x, y] of [[-HW, -HH], [HW, -HH], [HW, HH], [-HW, HH]]) {
    const sx = x > 0 ? 1 : -1, sy = y > 0 ? 1 : -1;
    for (let j = 0; j < logs; j++) {
      const hj = He * (j + 0.5) / logs;
      for (const [ex, ey] of [[x + sx * 5.5 * k, y], [x, y + sy * 5.5 * k]]) { const p = Q(ex, ey, hj); ell(p[0], p[1], 2.4 * k * S(hj)); fs(css([0.82, 0.64, 0.42]), css([0.3, 0.18, 0.09]), 0.5); }
    }
  }
  const ds = Q(0, HH + 6 * k, 1); ell(ds[0], ds[1], 6.5 * k, 3.2 * k); fs(css([0.52, 0.52, 0.5]), css([0.25, 0.25, 0.24]), 0.5);
  // door
  if (ev[1] > HH - 5) {
    poly([Q(-6 * k, HH, 0), Q(6 * k, HH, 0), Q(6 * k, HH, 13 * k), Q(-6 * k, HH, 13 * k)]); fs(css([0.36, 0.21, 0.11]), css([0.14, 0.08, 0.04]), 0.8);
    for (let i = 1; i < 4; i++) line([Q(-6 * k + 3 * k * i, HH, 0.5), Q(-6 * k + 3 * k * i, HH, 12.5 * k)], 'rgba(51,31,15,0.8)', 0.5);
    const kn = Q(3.5 * k, HH + 0.5, 6.5 * k); ell(kn[0], kn[1], 0.8); fs(css([0.85, 0.7, 0.3]));
  }
  // gables
  for (const sx of [-1, 1]) {
    if (sx * (ev[0] - sx * HW) > 0) {
      poly([Q(sx * (HW + 3 * k), -HH - 3 * k, He), Q(sx * (HW + 3 * k), HH + 3 * k, He), Q(sx * (HW + 3 * k), 0, Hr - 1.5 * k)]); fs(css([0.5, 0.33, 0.19]), css([0.14, 0.08, 0.04]), 0.6);
    }
  }
  // shingles
  const RP = (x, side, u) => Q(x, side * RH * (1 - u), He + (Hr - He) * u);
  const tint = h.founder ? [0.82, 0.46, 0.27] : h.tint ?? JOB[h.job]?.roof ?? [0.82, 0.46, 0.27];
  const dark = tint.map(v => v * 0.42);
  const rows = 10;
  for (const side of [-1, 1]) {
    const lit = clamp(0.5 + 0.9 * (side * -sun[1]) * (sun[2] > 0.01 ? 1 : 0.3));
    const baseC = mix(dark, tint, 0.25 + 0.7 * lit);
    for (let i = 0; i < rows; i++) {
      const u0 = i / rows, u1 = (i + 1) / rows + 0.02, shade = 0.92 + 0.08 * ((i % 2) * 2 - 1);
      poly([RP(-RW, side, u0), RP(RW, side, u0), RP(RW, side, u1), RP(-RW, side, u1)]); fs(css(baseC.map(v => v * shade)), 'rgba(36,20,15,0.9)', 0.45);
      const off = i % 2 ? 2.6 * k : 0;
      for (let xk = -RW + off + 5.2 * k; xk < RW - 0.5; xk += 5.2 * k) line([RP(xk, side, u0 + 0.01), RP(xk, side, u1 - 0.01)], 'rgba(31,18,13,0.55)', 0.4);
      line([RP(-RW, side, u0 + 0.005), RP(RW, side, u0 + 0.005)], `rgba(255,230,200,${0.10 + 0.18 * lit})`, 0.6);
    }
    for (const [mx, mu, a, b] of (side < 0 ? [[-20, 0.2, 2.5, 1.6], [6, 0.45, 2, 1.3], [22, 0.1, 2.8, 1.8]] : [[-12, 0.3, 2.2, 1.5], [14, 0.15, 2.9, 1.9]])) {
      const p = RP(mx * k, side, mu); ell(p[0], p[1], a * k, b * k); fs('rgba(82,115,51,0.55)');
    }
  }
  line([RP(-RW - 1, 1, 1), RP(RW + 1, 1, 1)], css([0.16, 0.09, 0.06]), 4.2 * k);
  line([RP(-RW - 1, 1, 1), RP(RW + 1, 1, 1)], css(tint.map(v => v * 0.56)), 2.0 * k);
  // chimney
  const cx0 = 13 * k, cx1 = 22 * k, cy0 = -19 * k, cy1 = -10 * k, top = Hr + 6 * k;
  for (const [a, b, n] of [[[cx0, cy1], [cx1, cy1], [0, 1]], [[cx1, cy0], [cx1, cy1], [1, 0]], [[cx0, cy0], [cx1, cy0], [0, -1]], [[cx0, cy0], [cx0, cy1], [-1, 0]]]) {
    const fc = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
    if (n[0] * (ev[0] - fc[0]) + n[1] * (ev[1] - fc[1]) > 0) {
      const lit = n[0] * -sun[0] + n[1] * -sun[1], g = 0.5 + 0.25 * lit;
      poly([Q(...a, He + 6 * k), Q(...b, He + 6 * k), Q(...b, top), Q(...a, top)]); fs(css([g, g * 0.97, g * 0.93]), css([0.15, 0.15, 0.15]), 0.6);
      for (let j = 1; j < 5; j++) { const hj = He + 6 * k + (top - He - 6 * k) * j / 5; line([Q(...a, hj), Q(...b, hj)], 'rgba(64,64,61,0.6)', 0.4); }
    }
  }
  poly([Q(cx0, cy0, top), Q(cx1, cy0, top), Q(cx1, cy1, top), Q(cx0, cy1, top)]); fs(css([0.62, 0.6, 0.58]), css([0.2, 0.2, 0.2]), 0.6);
  poly([Q(cx0 + 2 * k, cy0 + 2 * k, top), Q(cx1 - 2 * k, cy0 + 2 * k, top), Q(cx1 - 2 * k, cy1 - 2 * k, top), Q(cx0 + 2 * k, cy1 - 2 * k, top)]); fs(css([0.07, 0.05, 0.04]));
  h._chim = [ox + 17.5 * k, oy - 14.5 * k, top];
  h._top = Q(0, 0, Hr + 4 * k);
  if (!h.founder && h.status !== 'built') drawScaffold(h, Q, HW, HH, Hr);
}
function drawScaffold(h, Q, HW, HH, Hr) {
  const k = h.sc;
  for (const [x, y] of [[-HW - 6 * k, -HH - 5 * k], [HW + 6 * k, -HH - 5 * k], [HW + 6 * k, HH + 5 * k], [-HW - 6 * k, HH + 5 * k]]) line([Q(x, y, 0), Q(x, y, Hr * 0.9)], css([0.78, 0.62, 0.38]), 1.6);
  for (const hh of [Hr * 0.35, Hr * 0.7]) line([Q(-HW - 6 * k, HH + 5 * k, hh), Q(HW + 6 * k, HH + 5 * k, hh)], css([0.78, 0.62, 0.38]), 1.3);
}
function smoke(h, t) {
  if (!h._chim) return;
  for (let k = 0; k < 14; k++) {
    const age = (t * 0.3 + k / 14 + h.n * 0.13) % 1, hh = h._chim[2] + age * 40;
    const p = P(h._chim[0] + age * 60 + 5 * Math.sin(age * 6 + k), h._chim[1] - age * 30, hh);
    const r = (3 + age * 20) * S(hh) * (h.founder ? 1 : 0.8);
    const g = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], r);
    const a = 0.38 * (1 - age) * Math.min(1, age * 6);
    g.addColorStop(0, `rgba(225,225,225,${a})`); g.addColorStop(1, 'rgba(225,225,225,0)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(p[0], p[1], r, 0, 2 * PI); ctx.fill();
  }
}

// ------------------------------------------------------------------ villagers
function villagerPos(h) { return h.founder ? [14, -58] : h.sc < 0.5 ? [h.x + 7, h.y + 13] : [h.x + 10 * h.sc, h.y + 21 * h.sc + 12]; }
function drawVillager(h, t, sun) {
  const [x, y] = villagerPos(h), job = JOB[h.job] || JOB.builder, tunic = COLORS[h.color] || COLORS[0];
  const ang = PI / 2;
  ell(x + sun[0] * sun[2] * 5, y + sun[1] * sun[2] * 5, 4.5, 3.2); fs('rgba(0,0,0,0.38)');
  for (const sd of [-1, 1]) line([P(x + sd * 1.4, y, 0), P(x + sd * 1.3, y, 5)], css([0.25, 0.18, 0.13]), 2.0);
  const tb = P(x, y, 5), tt = P(x, y, 10.5);
  line([tb, tt], css(tunic.map(v => v * 0.38)), 6.2); line([tb, tt], css(tunic), 5.2);
  line([[tb[0] - 1.2, tb[1]], [tt[0] - 1.2, tt[1]]], rgba(tunic.map(v => Math.min(1, v + 0.15)), 0.6), 1.2);
  const bp = P(x, y, 6.2); line([[bp[0] - 2.6, bp[1]], [bp[0] + 2.6, bp[1]]], css([0.3, 0.2, 0.1]), 0.9);
  const sh = P(x, y, 10), skin = css([0.88, 0.68, 0.52]);
  const bob = Math.sin(t * 2 + h.n) * 0.4;
  // arms
  line([[sh[0] - 2.4, sh[1]], P(x - 3, y, 5.5 + bob)], skin, 1.5);
  const hand = P(x + 3.2, y, 6 + bob);
  line([[sh[0] + 2.4, sh[1]], hand], skin, 1.5);
  // tool in right hand
  drawTool(job.tool, hand, x, y, bob);
  // head
  const hp = P(x, y, 13);
  ell(hp[0], hp[1], 2.5); fs(css([0.9, 0.7, 0.54]), css([0.3, 0.18, 0.1]), 0.5);
  ell(hp[0], hp[1] - 1.0, 2.5, 1.7); fs(css([0.34, 0.2, 0.1]));
  drawHat(job.hat, hp);
}
function drawTool(tool, hand, x, y, bob) {
  if (tool === 'axe') { const tp = P(x + 4.5, y, 14 + bob); line([hand, tp], css([0.45, 0.3, 0.17]), 1.2); ell(tp[0] + 1.2, tp[1] + 1, 2.0, 1.4); fs(css([0.78, 0.8, 0.84]), css([0.25, 0.25, 0.28]), 0.4); }
  else if (tool === 'fork') { const tp = P(x + 4.5, y, 17 + bob); line([P(x + 4.5, y, 0.5), tp], css([0.55, 0.4, 0.22]), 1.1); for (const d of [-1.2, 0, 1.2]) line([[tp[0] + d, tp[1]], [tp[0] + d, tp[1] - 3]], css([0.7, 0.72, 0.75]), 0.7); }
  else if (tool === 'hammer') { const tp = P(x + 4, y, 10 + bob); line([hand, tp], css([0.45, 0.3, 0.17]), 1.1); rrect(tp[0] - 2, tp[1] - 1.2, 4, 2.4, 0.6); fs(css([0.55, 0.57, 0.6]), css([0.2, 0.2, 0.22]), 0.4); }
  else if (tool === 'lantern') { const lp = P(x + 3.6, y, 4 + bob); line([hand, lp], css([0.2, 0.2, 0.2]), 0.5); rrect(lp[0] - 1.4, lp[1] - 1.2, 2.8, 3.2, 0.8); fs('rgba(255,210,120,0.95)', css([0.2, 0.18, 0.15]), 0.5); }
  else if (tool === 'bag') { const lp = P(x + 3.4, y, 5 + bob); rrect(lp[0] - 1.8, lp[1] - 1.6, 3.6, 3.2, 1); fs(css([0.92, 0.9, 0.86]), css([0.5, 0.45, 0.4]), 0.5); line([[lp[0] - 0.8, lp[1]], [lp[0] + 0.8, lp[1]]], css([0.85, 0.2, 0.2]), 0.6); line([[lp[0], lp[1] - 0.8], [lp[0], lp[1] + 0.8]], css([0.85, 0.2, 0.2]), 0.6); }
  else if (tool === 'bow') { const tp = P(x + 4.2, y, 13); ctx.beginPath(); ctx.arc(tp[0] - 3, tp[1] + 4, 5, -0.9, 0.9); ctx.strokeStyle = css([0.5, 0.33, 0.18]); ctx.lineWidth = 1; ctx.stroke(); }
  else if (tool === 'spear') { const tp = P(x + 4.2, y, 19); line([P(x + 4.2, y, 1), tp], css([0.45, 0.32, 0.18]), 1.0); poly([[tp[0] - 1, tp[1] + 1.5], [tp[0] + 1, tp[1] + 1.5], [tp[0], tp[1] - 2.5]]); fs(css([0.82, 0.84, 0.88])); }
  else if (tool === 'ladle') { const tp = P(x + 4.5, y, 13); line([hand, tp], css([0.6, 0.6, 0.62]), 1.0); ell(tp[0], tp[1], 1.3); fs(css([0.6, 0.6, 0.62])); }
  else if (tool === 'staff') { const tp = P(x + 4.5, y, 18 + bob); line([P(x + 4.5, y, 0.5), tp], css([0.4, 0.28, 0.2]), 1.1); ell(tp[0], tp[1], 1.4); fs('rgba(170,140,255,0.95)'); }
}
function drawHat(hat, hp) {
  if (hat === 'straw') { ell(hp[0], hp[1] - 1.2, 4.2, 2.6); fs(css([0.88, 0.76, 0.42]), css([0.55, 0.45, 0.2]), 0.5); ell(hp[0], hp[1] - 1.8, 2.2, 1.5); fs(css([0.8, 0.66, 0.32])); }
  else if (hat === 'helmet') { ell(hp[0], hp[1] - 1.4, 2.9, 2.2); fs(css([0.98, 0.78, 0.15]), css([0.5, 0.38, 0.05]), 0.5); }
  else if (hat === 'hood') { ell(hp[0], hp[1] - 0.6, 3.1, 2.9); fs(css([0.18, 0.26, 0.2]), css([0.08, 0.12, 0.09]), 0.5); ell(hp[0], hp[1] + 0.6, 1.6, 1.3); fs(css([0.9, 0.7, 0.54])); }
  else if (hat === 'whitehood') { ell(hp[0], hp[1] - 0.6, 3.1, 2.9); fs(css([0.92, 0.92, 0.88]), css([0.5, 0.5, 0.46]), 0.5); ell(hp[0], hp[1] + 0.6, 1.6, 1.3); fs(css([0.9, 0.7, 0.54])); }
  else if (hat === 'steel') { ell(hp[0], hp[1] - 0.8, 2.8, 2.3); fs(css([0.70, 0.72, 0.78]), css([0.3, 0.3, 0.35]), 0.5); }
  else if (hat === 'chef') { ell(hp[0], hp[1] - 2.4, 2.6, 3.0); fs(css([0.97, 0.97, 0.95]), css([0.6, 0.6, 0.6]), 0.5); }
  else if (hat === 'mage') { poly([[hp[0] - 3.2, hp[1] - 0.8], [hp[0] + 3.2, hp[1] - 0.8], [hp[0] + 0.6, hp[1] - 8]]); fs(css([0.36, 0.22, 0.55]), css([0.15, 0.08, 0.25]), 0.5); }
}

// ------------------------------------------------------------------ the watchtower (far clearing)
// ------------------------------------------------------------------ Day 2: burned trees, small cabins, ruins
function drawCharred(tr, lower) {
  const ht = WD.TREE_H * tr.h, r = tr.r, half = WD.SZ / 2, top = P(tr.x, tr.y, ht * 0.85);
  ell(tr.x, tr.y, r * 0.55, r * 0.45); fs('rgba(20,18,15,0.55)');
  line([[tr.x, tr.y], top], css([0.06, 0.05, 0.04]), Math.max(1, r * 0.16));
  if (lower) for (let k = 0; k < 5; k++) {
    const a = tr.ph + k * 1.26, h0 = ht * (0.45 + 0.08 * k);
    line([P(tr.x, tr.y, h0), P(tr.x + Math.cos(a) * r * 0.55, tr.y + Math.sin(a) * r * 0.45, h0 + ht * 0.18)], css([0.07, 0.06, 0.05]), Math.max(0.6, r * 0.05));
  }
  const s = r / WD.RS * S(ht) * 0.62;
  ctx.save(); ctx.globalAlpha = 0.8; ctx.translate(top[0], top[1]); ctx.scale(s, s); ctx.rotate(tr.ph); ctx.drawImage(IMG.ch[tr.v], -half, -half); ctx.restore();
}
function drawHouseSimple(h, sun) {
  const k = HS, x = h.x, y = h.y, HW = 30 * k, HH = 24 * k, Hr = 33 * k, roof = h.tint;
  if (sun[2] > 0.01) { const L = sun[2] * 10; rrect(x - HW + sun[0] * L, y - HH + sun[1] * L, 2 * HW, 2 * HH, 1.5); fs('rgba(0,0,0,0.32)'); }
  const lit = sun[2] > 0.01 ? 0.5 - 0.5 * sun[1] : 0.5;
  const a = P(x - HW, y - HH, 17 * k), b = P(x + HW, y - HH, 17 * k), m0 = P(x - HW, y, Hr), m1 = P(x + HW, y, Hr);
  const d0 = P(x - HW, y + HH, 17 * k), d1 = P(x + HW, y + HH, 17 * k), g0 = P(x - HW, y + HH, 0), g1 = P(x + HW, y + HH, 0);
  poly([d0, d1, g1, g0]); fs(css([0.42, 0.28, 0.16]));
  if (NIGHT && !h.dark) { const w = P(x, y + HH, 8 * k); rrect(w[0] - 1.6, w[1] - 1.4, 3.2, 2.8, 0.5); fs('rgba(255,190,90,0.95)'); }
  const dark = roof.map(v => v * 0.55);
  poly([a, b, m1, m0]); fs(css(mix(dark, roof, 0.3 + 0.6 * lit)));
  poly([m0, m1, d1, d0]); fs(css(mix(dark, roof, 0.3 + 0.6 * (1 - lit))));
  line([m0, m1], css(roof.map(v => v * 0.5)), 0.8);
  h._top = P(x, y, Hr + 2);
}
function drawRuin(h) {
  const HW = 30 * HS, HH = 24 * HS, x = h.x, y = h.y, k = h.n - 1;
  ell(x, y + 2, HW * 1.35, HH * 1.3); fs('rgba(26,23,20,0.8)');
  rrect(x - HW, y - HH, 2 * HW, 2 * HH, 1); fs(css([0.24, 0.20, 0.17]), css([0.08, 0.06, 0.05]), 0.6);
  for (let j = 0; j < 3; j++) {
    const a = hash(k, j) * 3.14, bx = x + (hash(k, j + 4) - 0.5) * HW * 1.4, by = y + (hash(k, j + 9) - 0.5) * HH * 1.4;
    line([P(bx - Math.cos(a) * 6, by - Math.sin(a) * 4, 0), P(bx + Math.cos(a) * 6, by + Math.sin(a) * 4, 3 + 5 * hash(k, j + 2))], css([0.05, 0.04, 0.03]), 1.6);
  }
  h._top = P(x, y, 6);
}

function drawBigTower(sun, t) {
  const [x0, y0] = D2.tower, R = 20, H = 150, n = 14;
  const pts = []; for (let k = 0; k < n; k++) pts.push([x0 + R * Math.cos(2 * PI * k / n), y0 + R * Math.sin(2 * PI * k / n)]);
  if (sun[2] > 0.01) { const L = sun[2] * H * 0.7; poly([...pts.map(p => [p[0] + sun[0] * L, p[1] + sun[1] * L]), ...pts.slice().reverse()]); fs('rgba(0,0,0,0.32)'); }
  for (let k = 0; k < n; k++) {
    const a = pts[k], b = pts[(k + 1) % n], nx = Math.cos(2 * PI * (k + 0.5) / n), ny = Math.sin(2 * PI * (k + 0.5) / n);
    if (nx * (eye[0] - x0) + ny * (eye[1] - y0) <= 0) continue;
    const g = 0.52 + 0.2 * (nx * -sun[0] + ny * -sun[1]);
    poly([P(...a, 0), P(...b, 0), P(...b, H), P(...a, H)]); fs(css([g, g * 0.97, g * 0.92]), css([0.15, 0.15, 0.15]), 0.5);
    for (let j = 1; j <= H / 10; j++) line([P(...a, j * 10), P(...b, j * 10)], 'rgba(77,77,71,0.5)', 0.4);
    if (k % 4 === 1) { const m = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; for (const hh of [H * 0.45, H * 0.75]) line([P(...m, hh), P(...m, hh + 8)], NIGHT ? 'rgba(255,190,90,0.95)' : css([0.1, 0.08, 0.07]), 2.2); }
  }
  poly(pts.map(p => P(...p, H))); fs(css([0.64, 0.62, 0.58]), css([0.2, 0.2, 0.2]), 0.6);
  for (let k = 0; k < n; k += 2) { const a = pts[k], b = pts[(k + 1) % n]; poly([P(...a, H), P(...b, H), P(...b, H + 7), P(...a, H + 7)]); fs(css([0.58, 0.56, 0.52]), css([0.2, 0.2, 0.2]), 0.4); }
  const top = P(x0, y0, H + 2); ell(top[0], top[1], 6 * S(H), 4 * S(H)); fs(css([0.25, 0.2, 0.18]));
  if (NIGHT) { ell(top[0], top[1] - 1, 3.6 * S(H), 4.4 * S(H)); fs('rgba(255,170,60,0.95)'); }
  const pole0 = P(x0 + 8, y0 - 6, H), pole1 = P(x0 + 8, y0 - 6, H + 34), wave = 3 * Math.sin(t * 4);
  line([pole0, pole1], css([0.3, 0.22, 0.14]), 1.4);
  poly([pole1, P(x0 + 30, y0 - 6 + wave, H + 32), P(x0 + 30, y0 - 6 + wave, H + 20), P(x0 + 8, y0 - 6, H + 20)]); fs(css(BORDEAUX), css([0.15, 0.02, 0.04]), 0.6);
}
function drawCamp() {
  const [cx, cy, w, h] = D2.camp, posts = [], per = 2 * (w + h);
  for (let k = 0; k < 28; k++) {
    const d = k / 28 * per;
    if (d < w) posts.push([cx - w / 2 + d, cy - h / 2]); else if (d < w + h) posts.push([cx + w / 2, cy - h / 2 + d - w]);
    else if (d < 2 * w + h) posts.push([cx + w / 2 - (d - w - h), cy + h / 2]); else posts.push([cx - w / 2, cy + h / 2 - (d - 2 * w - h)]);
  }
  posts.forEach((p, k) => { line([P(...p, 0), P(...p, 8)], css([0.42, 0.28, 0.15]), 1.6); if (k > 0) line([P(...posts[k - 1], 6), P(...p, 6)], css([0.55, 0.38, 0.2]), 1.0); });
  for (let k = 0; k < 6; k++) {
    const dx = cx - w / 2 + 20 + (k % 3) * 22, dy = cy - 18 + Math.floor(k / 3) * 30;
    line([P(dx, dy, 0), P(dx, dy, 12)], css([0.45, 0.32, 0.18]), 1.4);
    const p = P(dx, dy, 11); ell(p[0], p[1], 3.4, 4.2); fs(css([0.86, 0.74, 0.38]), css([0.5, 0.4, 0.15]), 0.5);
    line([P(dx - 5, dy, 9), P(dx + 5, dy, 9)], css([0.45, 0.32, 0.18]), 1.2);
  }
  [BORDEAUX, [0.88, 0.86, 0.8], BORDEAUX].forEach((col, k) => {
    const tx = cx + 20 + k * 20, ty = cy - 26 + (k % 2) * 8, r1 = P(tx, ty + 8, 12), r2 = P(tx, ty - 8, 12);
    poly([P(tx - 8, ty - 8, 0), r2, r1, P(tx - 8, ty + 8, 0)]); fs(css(col.map(v => v * 0.7)));
    poly([P(tx + 8, ty - 8, 0), r2, r1, P(tx + 8, ty + 8, 0)]); fs(css(col));
  });
  for (let k = 0; k < 3; k++) { const p = P(cx + 30 + k * 16, cy + 28, 6); ell(p[0], p[1], 5); fs(css([0.9, 0.9, 0.85]), css([0.6, 0.1, 0.1]), 1.6); ell(p[0], p[1], 2); fs(css([0.75, 0.12, 0.12])); }
}
function drawKitchen(t) {
  const [x0, y0] = D2.kitchen, W = 30, D = 18, Hp = 14;
  const corners = [[x0 - W, y0 - D], [x0 + W, y0 - D], [x0 + W, y0 + D], [x0 - W, y0 + D]];
  for (const c of corners) line([P(...c, 0), P(...c, Hp)], css([0.40, 0.26, 0.14]), 2.0);
  rrect(x0 - 22, y0 - 4, 44, 8, 2); fs(css([0.6, 0.42, 0.24]), css([0.3, 0.18, 0.08]), 0.6);
  const p = P(x0 - 14, y0 + 26, 0);
  ell(p[0], p[1], 9, 7); fs(css([0.12, 0.11, 0.1]), css([0.3, 0.3, 0.3]), 0.8);
  ell(p[0], p[1] - 0.5, 7, 5); fs(css([0.55, 0.42, 0.18]));
  for (let k = 0; k < 8; k++) {
    const age = (t * 0.5 + k / 8) % 1, q = P(x0 - 14 + 6 * Math.sin(age * 5 + k), y0 + 26 - age * 20, age * 40), r = 4 + age * 12;
    const g = ctx.createRadialGradient(q[0], q[1], 0, q[0], q[1], r); g.addColorStop(0, `rgba(255,255,255,${0.35 * (1 - age)})`); g.addColorStop(1, 'rgba(255,255,255,0)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(q[0], q[1], r, 0, 2 * PI); ctx.fill();
  }
  const [a, b, c2, d] = corners.map(c => P(...c, Hp)), m0 = P(x0 - W, y0, Hp + 10), m1 = P(x0 + W, y0, Hp + 10), th = [0.70, 0.56, 0.30];
  poly([a, b, m1, m0]); fs(css(th.map(v => v * 0.8)), css([0.35, 0.26, 0.12]), 0.6);
  poly([m0, m1, c2, d]); fs(css(th), css([0.35, 0.26, 0.12]), 0.6);
}
function drawForge(sun, t) {
  const [x0, y0] = D2.forge, W = 22, D = 16, Hh = 16, Q = (x, y, z) => P(x0 + x, y0 + y, z);
  for (const [a, b, n] of [[[-W, D], [W, D], [0, 1]], [[W, -D], [W, D], [1, 0]], [[-W, -D], [-W, D], [-1, 0]]]) {
    if (n[0] * (eye[0] - x0 - (a[0] + b[0]) / 2) + n[1] * (eye[1] - y0 - (a[1] + b[1]) / 2) <= 0) continue;
    const g = 0.45 + 0.15 * (n[0] * -sun[0] + n[1] * -sun[1]);
    poly([Q(...a, 0), Q(...b, 0), Q(...b, Hh), Q(...a, Hh)]); fs(css([g, g * 0.96, g * 0.9]), css([0.15, 0.15, 0.15]), 0.6);
  }
  poly([Q(-6, D, 0), Q(6, D, 0), Q(6, D, 10), Q(-6, D, 10)]); fs(css([1, 0.45, 0.12]));
  const m0 = Q(-W - 2, 0, Hh + 12), m1 = Q(W + 2, 0, Hh + 12);
  poly([Q(-W - 2, -D - 2, Hh), Q(W + 2, -D - 2, Hh), m1, m0]); fs(css([0.30, 0.32, 0.36]), css([0.15, 0.15, 0.17]), 0.6);
  poly([m0, m1, Q(W + 2, D + 2, Hh), Q(-W - 2, D + 2, Hh)]); fs(css([0.40, 0.42, 0.46]), css([0.15, 0.15, 0.17]), 0.6);
  line([Q(12, -6, Hh + 8), Q(12, -6, Hh + 24)], css([0.38, 0.36, 0.34]), 5);
  for (let k = 0; k < 6; k++) { const age = (t * 1.3 + k / 6) % 1, q = P(x0 + 12 + 4 * Math.sin(k * 3 + t * 5), y0 - 6 - age * 10, Hh + 24 + age * 26); ell(q[0], q[1], 1.2); fs(`rgba(255,153,51,${1 - age})`); }
  const an = Q(-14, D + 12, 4); rrect(an[0] - 4, an[1] - 2, 8, 4, 1); fs(css([0.25, 0.26, 0.28]));
}
function drawTotem(o, t) {
  const [x, y] = o, H = 34;
  ell(x, y + 1, 4, 2.6); fs('rgba(0,0,0,0.35)');
  line([P(x, y, 0), P(x, y, H)], css([0.20, 0.13, 0.07]), 3.2);
  line([P(x - 0.6, y, 0), P(x - 0.6, y, H)], css([0.42, 0.29, 0.16]), 1.4);
  for (let k = 0; k < 3; k++) { const hk = H * (0.35 + 0.18 * k); line([P(x - 2.4, y, hk), P(x + 2.4, y, hk)], css([0.15, 0.10, 0.05]), 1.0); }
  const w = 2.5 * Math.sin(t * 3 + x);
  poly([P(x + 1.5, y, H * 0.82), P(x + 9, y + w * 0.3, H * 0.80), P(x + 8, y + w * 0.3, H * 0.62), P(x + 1.5, y, H * 0.66)]); fs(css([0.62, 0.08, 0.08]), css([0.3, 0.03, 0.03]), 0.5);
  const sk = P(x, y, H + 2.5); ell(sk[0], sk[1], 3.2, 2.8); fs(css([0.86, 0.84, 0.76]), css([0.35, 0.33, 0.28]), 0.6);
  for (const sd of [-1, 1]) { ell(sk[0] + sd * 1.1, sk[1] + 0.2, 0.7); fs(NIGHT ? 'rgba(255,40,20,1)' : css([0.12, 0.08, 0.06])); }
  for (const sd of [-1, 1]) line([P(x + sd * 1.5, y, H + 3.5), P(x + sd * 4.5, y, H + 8)], css([0.80, 0.77, 0.68]), 1.0);
}
// the people of Day 2 (same outfits as the episode)
function drawFigure(f, sun) {
  const { x, y } = f, Pq = (dx, h) => P(x + dx, y, h);
  ell(x + sun[0] * sun[2] * 5, y + sun[1] * sun[2] * 5, 4.5, 3.2); fs('rgba(0,0,0,0.38)');
  for (const sd of [-1, 1]) line([Pq(sd * 1.4, 0), Pq(sd * 1.3, 5)], css([0.22, 0.16, 0.12]), 2.0);
  if (f.cape) { poly([Pq(-3.4, 10.5), Pq(3.4, 10.5), Pq(4.2, 2.5), Pq(-4.2, 2.5)]); fs(css(f.cape)); }
  const tb = Pq(0, 5), tt = Pq(0, 10.5);
  line([tb, tt], css(f.outfit.map(v => v * 0.4)), 6.2); line([tb, tt], css(f.outfit), 5.2);
  if (f.armor) line([Pq(-1, 6), Pq(-1, 10)], 'rgba(242,245,255,0.7)', 1.2);
  const bp = Pq(0, 6.2); line([[bp[0] - 2.6, bp[1]], [bp[0] + 2.6, bp[1]]], css([0.25, 0.16, 0.08]), 0.9);
  const sh = Pq(0, 10), arm = css(f.arm || [0.88, 0.68, 0.52]), hand = Pq(3.2, 6);
  line([[sh[0] - 2.4, sh[1]], Pq(-3, 5.5)], arm, 1.5); line([[sh[0] + 2.4, sh[1]], hand], arm, 1.5);
  if (f.tool === 'sword') { line([hand, Pq(4.6, 16)], css([0.85, 0.88, 0.92]), 1.2); line([Pq(2.4, 7.5), Pq(4.6, 7.5)], css([0.6, 0.5, 0.2]), 1); const sp = Pq(-4, 7.5); ell(sp[0], sp[1], 2.6, 3.2); fs(css([0.20, 0.38, 0.70]), css([0.8, 0.8, 0.85]), 0.6); }
  else if (f.tool === 'hammer') { const tp = Pq(4, 10); line([hand, tp], css([0.45, 0.3, 0.17]), 1.1); rrect(tp[0] - 2, tp[1] - 1.2, 4, 2.4, 0.6); fs(css([0.55, 0.57, 0.6])); }
  else if (f.tool === 'ladle') { const tp = Pq(4.5, 13); line([hand, tp], css([0.6, 0.6, 0.62]), 1.0); ell(tp[0], tp[1], 1.3); fs(css([0.6, 0.6, 0.62])); }
  else if (f.tool === 'staff') line([Pq(4.5, 0.5), Pq(4.5, 17)], css([0.45, 0.32, 0.18]), 1.2);
  const hp = Pq(0, 13);
  ell(hp[0], hp[1], 2.5); fs(css(f.helmet ? [0.75, 0.77, 0.82] : [0.9, 0.7, 0.54]), css([0.3, 0.18, 0.1]), 0.5);
  if (f.hat === 'bordeaux') {
    ell(hp[0], hp[1] - 1.0, 4.6, 2.8); fs(css([0.36, 0.05, 0.10]), css([0.16, 0.02, 0.04]), 0.6);
    ell(hp[0], hp[1] - 2.2, 2.6, 2.0); fs(css([0.48, 0.07, 0.14]), css([0.16, 0.02, 0.04]), 0.5);
    line([[hp[0] - 2.4, hp[1] - 1.4], [hp[0] + 2.4, hp[1] - 1.4]], css([0.85, 0.7, 0.3]), 0.7);
  } else if (f.hat === 'knight') { ell(hp[0], hp[1] - 0.6, 2.9); fs(css([0.78, 0.8, 0.86]), css([0.35, 0.36, 0.4]), 0.6); line([[hp[0], hp[1] - 3.4], [hp[0], hp[1] - 5.6]], css([0.20, 0.38, 0.70]), 1.4); }
  else if (f.hat === 'chef') { ell(hp[0], hp[1] - 2.4, 2.6, 3.0); fs(css([0.97, 0.97, 0.95]), css([0.6, 0.6, 0.6]), 0.5); }
  else if (f.hat === 'mentor') { ell(hp[0], hp[1] - 1.0, 3.2, 2.4); fs(css([0.2, 0.32, 0.22]), css([0.08, 0.12, 0.09]), 0.5); }
  else { ell(hp[0], hp[1] - 1.0, 2.5, 1.7); fs(css([0.34, 0.2, 0.1])); }
  f._top = Pq(0, 18);
}


// =================================================================== Day 3 additions
const mix = (a, b, t) => a.map((v, i) => lerp(v, b[i], t));
const clearR = (th, b) => b + 0.12 * b * Math.sin(3 * th + 1.1) + 0.07 * b * Math.sin(5 * th + 2.3);
const inBox = (x, y, box, m) => x > box[0] - m && x < box[1] + m && y > box[2] - m && y < box[3] + m;
let TREES = [], H2 = [], H3 = [], ALLH = [], FIGS = [];
const JOBLIST = JOBS.filter(j => !j.locked);
function drawHouseSimpleK(h, sun) {
  const k = h.sc, x = h.x, y = h.y, HW = 30 * k, HH = 24 * k, Hr = 33 * k, roof = h.tint;
  if (sun[2] > 0.01) { const L = sun[2] * 26 * k; rrect(x - HW + sun[0] * L, y - HH + sun[1] * L, 2 * HW, 2 * HH, 1.5); fs('rgba(0,0,0,0.32)'); }
  const lit = sun[2] > 0.01 ? 0.5 - 0.5 * sun[1] : 0.5;
  const a = P(x - HW, y - HH, 17 * k), b = P(x + HW, y - HH, 17 * k), m0 = P(x - HW, y, Hr), m1 = P(x + HW, y, Hr);
  const d0 = P(x - HW, y + HH, 17 * k), d1 = P(x + HW, y + HH, 17 * k), g0 = P(x - HW, y + HH, 0), g1 = P(x + HW, y + HH, 0);
  poly([d0, d1, g1, g0]); fs(css([0.42, 0.28, 0.16]));
  const dk = roof.map(v => v * 0.55);
  poly([a, b, m1, m0]); fs(css(mix(dk, roof, 0.3 + 0.6 * lit)));
  poly([m0, m1, d1, d0]); fs(css(mix(dk, roof, 0.3 + 0.6 * (1 - lit))));
  line([m0, m1], css(roof.map(v => v * 0.5)), 0.8);
}

// ---------------------------------------------------------------- ground
const WALLR = () => C3.wall.r;
function annulus(r0, r1) { ctx.beginPath(); ctx.arc(0, 0, r1, 0, 2 * PI); ctx.moveTo(r0, 0); ctx.arc(0, 0, r0, 0, 2 * PI, true); }
function road(pts, w0, w1) {
  ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]);
  ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  ctx.strokeStyle = 'rgba(77,56,33,0.9)'; ctx.lineWidth = w0; ctx.stroke();
  ctx.strokeStyle = pattern('dirt', 1.5); ctx.lineWidth = w1; ctx.stroke();
}
let riverXs = null;
function riverX(y) {
  const R = C3.river; let best = R[0], bd = 1e9;
  for (const p of R) { const d = Math.abs(p[1] - y); if (d < bd) { bd = d; best = p; } }
  return best[0];
}
function field(f) {
  const [r0, r1, a0, a1, crop, rot] = f;
  const [base3, row] = C3.crops[crop];
  const pts = [];
  for (let i = 0; i <= 4; i++) { const a = lerp(a0, a1, i / 4); pts.push([Math.cos(a) * r0, Math.sin(a) * r0]); }
  for (let i = 4; i >= 0; i--) { const a = lerp(a0, a1, i / 4); pts.push([Math.cos(a) * r1, Math.sin(a) * r1]); }
  poly(pts); fs(css(base3), 'rgba(77,61,36,0.6)', 0.8);
  ctx.save(); poly(pts); ctx.clip();
  const am = (a0 + a1) / 2, rm = (r0 + r1) / 2, cx = Math.cos(am) * rm, cy = Math.sin(am) * rm;
  const a = am + (rot ? PI / 2 : 0), ux = Math.cos(a), uy = Math.sin(a), ext = Math.max(r1 - r0, rm * (a1 - a0)) * 0.75;
  for (let k = -12; k <= 12; k++) { const o = k * ext / 12, px = cx - uy * o, py = cy + ux * o; line([[px - ux * ext, py - uy * ext], [px + ux * ext, py + uy * ext]], rgba(row, 0.75), 1.3); }
  ctx.restore();
}
function drawGround3(t, box) {
  const [x0, x1, y0, y1] = box;
  ctx.fillStyle = pattern('floor', 1.6); ctx.fillRect(x0, y0, x1 - x0, y1 - y0);
  const wr = WALLR();
  // outside the wall: cleared ground, fields, roads
  annulus(wr + 30, C3.r_out + 20); ctx.fillStyle = pattern('grass', 1.5); ctx.fill();
  for (const f of C3.fields) { const am = (f[2] + f[3]) / 2, rm = (f[0] + f[1]) / 2, fx = Math.cos(am) * rm, fy = Math.sin(am) * rm; if (inBox(fx, fy, box, 80)) field(f); }
  for (let gi = 0; gi < C3.wall.gates.length; gi++) {
    const g = C3.wall.gates[gi], pts = [];
    for (let k = 0; k <= 12; k++) { const r = lerp(wr - 10, C3.r_out + 20, k / 12); pts.push([Math.cos(g) * r, Math.sin(g) * r]); }
    road(pts, 13, 10);
  }
  { let run = []; const n = 180;
    for (let k = 0; k <= n; k++) { const a = 2 * PI * k / n, q = [Math.cos(a) * (wr + 44), Math.sin(a) * (wr + 44)];
      if (Math.abs(q[0] - riverX(q[1])) < 40) { if (run.length > 1) road(run, 10, 7.5); run = []; } else run.push(q); }
    if (run.length > 1) road(run, 10, 7.5); }
  // the glade of Day 1 and the districts of Day 2
  const ring = rr => { const pts = []; for (let k = 0; k < 90; k++) { const a = 2 * PI * k / 90; const r = clearR(a, rr); pts.push([Math.cos(a) * r, Math.sin(a) * r]); } return pts; };
  smoothPath(ring(WD.FINAL + 10), true); ctx.fillStyle = pattern('grass', 1.5); ctx.fill();
  ctx.beginPath();
  for (const h of H2) if (inBox(h.x, h.y, box, 30)) { ctx.moveTo(h.x + 19, h.y + 3); ctx.ellipse(h.x, h.y + 3, 19, 16, 0, 0, 2 * PI); }
  ctx.fillStyle = pattern('grass', 1.5); ctx.fill();
  ctx.beginPath();
  for (const h of H2) if (h.burned && inBox(h.x, h.y, box, 40)) { ctx.moveTo(h.x + 30, h.y + 3); ctx.ellipse(h.x, h.y + 3, 30, 25, 0, 0, 2 * PI); }
  ctx.fillStyle = 'rgba(33,28,26,0.72)'; ctx.fill();
  const [tx, ty] = D2.tower, [kx, ky] = D2.kitchen, [fx, fy] = D2.forge;
  ell(tx, ty + 4, 44, 39.6); ctx.fillStyle = pattern('dirt', 1.5); ctx.fill();
  ell(kx, ky + 4, 42, 37.8); ctx.fillStyle = pattern('grass', 1.5); ctx.fill();
  ell(fx, fy + 4, 38, 34.2); ctx.fillStyle = pattern('dirt', 1.5); ctx.fill();
  const [cx, cy, w, h] = D2.camp;
  rrect(cx - w / 2 - 10, cy - h / 2 - 10, w + 20, h + 20, 14); ctx.fillStyle = pattern('grass', 1.5); ctx.fill();
  rrect(cx - w / 2, cy - h / 2, w, h, 6); ctx.fillStyle = pattern('dirt', 1.5); ctx.fill();
  for (const pts of D2.spokes) road(pts, 13, 10);
  for (const pts of D2.rings) road(pts, 10, 7.5);
  ell(D2.plaza[0], D2.plaza[1], 30, 22); ctx.fillStyle = pattern('dirt', 1.5); ctx.fill();
  for (const [ex, ey, rx, ry, al] of [[0, 2, 50, 40, 1.0], [-8, 50, 26, 20, 0.85], [-64, 4, 26, 22, 0.8]]) for (let k = 0; k < 4; k++) {
    ctx.save(); ctx.globalAlpha = al * 0.28; ell(ex, ey, rx * (1 - k * 0.15), ry * (1 - k * 0.15)); ctx.fillStyle = pattern('dirt', 1.5); ctx.fill(); ctx.restore();
  }
  for (const r of [C3.market, C3.hospital]) { rrect(r[0] - r[2] / 2 - 12, r[1] - r[3] / 2 - 12, r[2] + 24, r[3] + 24, 10); ctx.fillStyle = pattern('dirt', 1.5); ctx.fill(); }
  // the endless river
  for (const [lw, c] of [[60, [0.20, 0.16, 0.10, 1]], [50, [0.36, 0.30, 0.20, 1]], [42, [0.10, 0.22, 0.26, 1]], [34, [0.12, 0.30, 0.36, 1]], [20, [0.17, 0.40, 0.46, 1]], [8, [0.28, 0.55, 0.60, 0.7]]]) {
    smoothPath(C3.river, false); ctx.strokeStyle = rgba(c, c[3]); ctx.lineWidth = lw; ctx.lineCap = 'round'; ctx.stroke();
  }
  ctx.save();
  ctx.setLineDash([3, 17]); ctx.lineDashOffset = -t * 22;
  smoothPath(C3.river.map(p => [p[0] - 6, p[1]]), false); ctx.strokeStyle = 'rgba(191,235,242,0.55)'; ctx.lineWidth = 1.4; ctx.stroke();
  ctx.setLineDash([2, 23]); ctx.lineDashOffset = -(t * 26 - 7);
  smoothPath(C3.river.map(p => [p[0] + 7, p[1]]), false); ctx.strokeStyle = 'rgba(217,247,255,0.45)'; ctx.lineWidth = 1.1; ctx.stroke();
  ctx.restore();
  drawDockBridge();
  for (const b of C3.boats) if (inBox(b[0], b[1], box, 120)) drawBoat(b, t);
  for (const [x, y, r] of WD.ROCKS) {
    if (!inBox(x, y, box, 30)) continue;
    ell(x + 2, y + 3, r * 1.1, r * 0.9); fs('rgba(0,0,0,0.35)');
    ell(x, y, r, r * 0.82, 0.4); fs(css([0.42, 0.43, 0.42]));
    ell(x - r * 0.25, y - r * 0.25, r * 0.6, r * 0.45, 0.4); fs(css([0.58, 0.59, 0.56]));
  }
  if (inBox(0, 0, box, 200)) drawProps(t);
}
const OUTFITS = [[0.66, 0.19, 0.15], [0.20, 0.38, 0.70], [0.24, 0.52, 0.28], [0.85, 0.65, 0.18], [0.48, 0.28, 0.62], [0.88, 0.86, 0.80]];
function drawBoat(b, t) {
  const [x, y, a, load] = b, Lh = 150, Wh = 26;
  ctx.save(); ctx.translate(x, y); ctx.rotate(a);
  const hull = [[-Lh / 2, -Wh / 2 + 4], [Lh / 2 - 26, -Wh / 2], [Lh / 2, 0], [Lh / 2 - 26, Wh / 2], [-Lh / 2, Wh / 2 - 4], [-Lh / 2 - 6, 0]];
  poly(hull.map(([px, py]) => [px + 4, py + 6])); fs('rgba(0,0,0,0.35)');
  poly(hull); fs(css([0.36, 0.22, 0.12]), css([0.14, 0.08, 0.04]), 1.2);
  poly(hull.map(([px, py]) => [px * 0.9, py * 0.75])); fs(css([0.62, 0.45, 0.27]));
  for (let k = -6; k < 6; k++) line([[k * 11, -Wh / 2 * 0.7], [k * 11, Wh / 2 * 0.7]], 'rgba(107,74,41,0.6)', 0.6);
  const n = Math.floor(260 * load);
  for (let k = 0; k < n; k++) {
    const px = (-0.44 + 0.84 * hash(k, 3)) * Lh * 0.9, py = (-0.5 + hash(k, 10)) * Wh * 0.62 * (1 - Math.abs(px) / (Lh * 0.55)) * 1.4;
    ell(px, py, 1.7); fs(css(OUTFITS[Math.floor(hash(k, 6) * 6)]));
  }
  rrect(-10, -Wh / 2 - 8, 14, Wh + 16, 3); fs(rgba(BORDEAUX, 0.92), css([0.2, 0.02, 0.05]), 1);
  line([[-3, -Wh / 2 - 8], [-3, Wh / 2 + 8]], 'rgba(242,217,153,0.6)', 0.8);
  ell(-3, 0, 2.4); fs(css([0.3, 0.2, 0.1]));
  ctx.restore();
}

// ---------------------------------------------------------------- the great wall
const normA = a => ((a + PI) % (2 * PI) + 2 * PI) % (2 * PI) - PI;
let WALL_PIECES = [];
function buildWall() {
  const W = C3.wall, R = W.r, gaps = W.gates.map((g, i) => [g, (W.gate_half[i] + 6) / R]).concat(W.water.map(w => [w, 34 / R]));
  const n = Math.round(2 * PI * R / 7);
  WALL_PIECES = [];
  for (let q = 0; q < n; q++) {
    const a0 = -PI + 2 * PI * q / n, a1 = a0 + 2 * PI / n, am = (a0 + a1) / 2;
    if (gaps.some(([g, hw]) => Math.abs(normA(am - g)) < hw)) continue;
    WALL_PIECES.push({ a0, a1, am, x: Math.cos(am) * R, y: Math.sin(am) * R, hq: W.h * (0.92 + 0.08 * hash(q, 4)), k: 0.06 * (hash(q, 1) - 0.5) });
  }
}
function drawWallPiece(p, sun) {
  const Rin = WALLR() - 6, { a0, a1, am, hq } = p;
  const pi0 = [Math.cos(a0) * Rin, Math.sin(a0) * Rin], pi1 = [Math.cos(a1) * Rin, Math.sin(a1) * Rin];
  const po0 = [Math.cos(a0) * (Rin + 10), Math.sin(a0) * (Rin + 10)], po1 = [Math.cos(a1) * (Rin + 10), Math.sin(a1) * (Rin + 10)];
  if (sun[2] > 0.01) { const L = sun[2] * hq * 0.6; poly([po0, po1, [po1[0] + sun[0] * L, po1[1] + sun[1] * L], [po0[0] + sun[0] * L, po0[1] + sun[1] * L]]); fs('rgba(0,0,0,0.28)'); }
  const mx = Math.cos(am) * Rin, my = Math.sin(am) * Rin;
  const outward = Math.cos(am) * (eye[0] - mx) + Math.sin(am) * (eye[1] - my) > 0;
  const [fa, fb] = outward ? [po0, po1] : [pi0, pi1];
  const nx = outward ? Math.cos(am) : -Math.cos(am), ny = outward ? Math.sin(am) : -Math.sin(am);
  const lit = clamp(nx * -sun[0] + ny * -sun[1], -1, 1), k = 0.62 + 0.22 * lit + p.k;
  poly([P(...fa, 0), P(...fb, 0), P(...fb, hq), P(...fa, hq)]); fs(css([0.55 * k, 0.37 * k, 0.21 * k]), css([0.16, 0.10, 0.05]), 0.6);
  const m2 = [(fa[0] + fb[0]) / 2, (fa[1] + fb[1]) / 2];
  line([P(...m2, 1), P(...m2, hq - 1)], rgba([0.55 * k * 1.4, 0.37 * k * 1.4, 0.21 * k * 1.4].map(v => Math.min(1, v)), 0.5), 0.6);
  poly([P(...pi0, hq), P(...pi1, hq), P(...po1, hq), P(...po0, hq)]); fs(css([0.62 * k, 0.45 * k, 0.28 * k]), css([0.16, 0.10, 0.05]), 0.5);
  const tip = [Math.cos(am) * (Rin + 10), Math.sin(am) * (Rin + 10)];
  poly([P(...po0, hq), P(...po1, hq), P(...tip, hq + 8)]); fs(css([0.66 * k, 0.48 * k, 0.30 * k]), css([0.16, 0.10, 0.05]), 0.5);
  for (const hh of [hq * 0.3, hq * 0.7]) line([P(...pi0, hh), P(...pi1, hh)], css([0.30, 0.22, 0.12]), 0.9);
}
function gatehouse(g, hw, H, DH, water, main, sun, inner) {
  const nx = Math.cos(g), ny = Math.sin(g), ux = -ny, uy = nx, R = WALLR(), Ri = R - 12, Ro = R + 12, W = hw + 6;
  DH = Math.min(DH, H - 8);
  const pt = (r, s) => [nx * r + ux * s, ny * r + uy * s];
  const cxg = nx * R, cyg = ny * R, outVis = nx * (eye[0] - cxg) + ny * (eye[1] - cyg) > 0;
  const wood = k => css([0.50 * k, 0.33 * k, 0.19 * k]), hb = water ? -6 : 0;
  if (sun[2] > 0.01) { const L = sun[2] * H * 0.6, q = [pt(Ri, -W), pt(Ri, W), pt(Ro, W), pt(Ro, -W)]; poly(q.concat(q.slice().reverse().map(([x, y]) => [x + sun[0] * L, y + sun[1] * L]))); fs('rgba(0,0,0,0.22)'); }
  if (!water) { poly([pt(Ri - 2, -hw), pt(Ri - 2, hw), pt(Ro + 2, hw), pt(Ro + 2, -hw)]); fs(css([0.33, 0.26, 0.18])); }
  for (const sd of [-1, 1]) { poly([P(...pt(Ri, sd * hw), hb), P(...pt(Ro, sd * hw), hb), P(...pt(Ro, sd * hw), DH), P(...pt(Ri, sd * hw), DH)]); fs(css([0.20, 0.13, 0.07]), css([0.10, 0.06, 0.03]), 0.5); }
  poly([P(...pt(Ri, -hw), DH), P(...pt(Ri, hw), DH), P(...pt(Ro, hw), DH), P(...pt(Ro, -hw), DH)]); fs(css([0.15, 0.10, 0.05]));
  const G = { nx, ny, ux, uy, Ri, Ro, W, H, DH, pt, outVis };
  if (outVis) inner(G);
  for (const sd of [-1, 1]) {
    const sx = ux * sd, sy = uy * sd, cc = pt(R, sd * W);
    if (sx * (eye[0] - cc[0]) + sy * (eye[1] - cc[1]) > 0) {
      const k = 0.58 + 0.2 * clamp(sx * -sun[0] + sy * -sun[1], -1, 1);
      poly([P(...pt(Ri, sd * W), 0), P(...pt(Ro, sd * W), 0), P(...pt(Ro, sd * W), H), P(...pt(Ri, sd * W), H)]); fs(wood(k), css([0.14, 0.08, 0.04]), 0.7);
    }
  }
  const rf = outVis ? Ro : Ri, fnx = outVis ? nx : -nx, fny = outVis ? ny : -ny, k = 0.66 + 0.22 * clamp(fnx * -sun[0] + fny * -sun[1], -1, 1);
  ctx.beginPath();
  for (const q of [[P(...pt(rf, -W), 0), P(...pt(rf, W), 0), P(...pt(rf, W), H), P(...pt(rf, -W), H)], [P(...pt(rf, -hw), hb), P(...pt(rf, hw), hb), P(...pt(rf, hw), DH), P(...pt(rf, -hw), DH)]]) {
    ctx.moveTo(q[0][0], q[0][1]); for (let i = 1; i < 4; i++) ctx.lineTo(q[i][0], q[i][1]); ctx.closePath();
  }
  ctx.fillStyle = wood(k); ctx.fill('evenodd'); ctx.strokeStyle = css([0.14, 0.08, 0.04]); ctx.lineWidth = 0.8; ctx.stroke();
  const nlog = Math.floor(2 * W / 4.5);
  for (let i = 1; i < nlog; i++) { const s = -W + 2 * W * i / nlog, h0 = Math.abs(s) < hw ? DH : 0; line([P(...pt(rf, s), h0), P(...pt(rf, s), H)], 'rgba(77,51,26,0.7)', 0.7); }
  poly([P(...pt(rf, -hw - 4), DH), P(...pt(rf, hw + 4), DH), P(...pt(rf, hw + 4), DH + 6), P(...pt(rf, -hw - 4), DH + 6)]); fs(css([0.36, 0.23, 0.12]), css([0.12, 0.07, 0.03]), 0.7);
  for (const sd of [-1, 1]) { poly([P(...pt(rf, sd * hw), hb), P(...pt(rf, sd * (hw + 4)), hb), P(...pt(rf, sd * (hw + 4)), DH + 6), P(...pt(rf, sd * hw), DH + 6)]); fs(css([0.34, 0.22, 0.11]), css([0.12, 0.07, 0.03]), 0.6); }
  if (!outVis) inner(G);
  poly([P(...pt(Ri, -W), H), P(...pt(Ri, W), H), P(...pt(Ro, W), H), P(...pt(Ro, -W), H)]); fs(css([0.60, 0.44, 0.27]), css([0.16, 0.10, 0.05]), 0.6);
  for (let i = 0; i < Math.floor(2 * W / 6); i++) { const s0 = -W + 6 * i, s1 = s0 + 6; poly([P(...pt(Ro, s0), H), P(...pt(Ro, s1), H), P(...pt(Ro + 1, (s0 + s1) / 2), H + 7)]); fs(css([0.62, 0.45, 0.28]), css([0.15, 0.09, 0.04]), 0.4); }
  const rr0 = R - 11, rr1 = R + 9, Wr = W - 4, RH = main ? 13 : 10;
  for (const sd of [-1, 1]) { poly([P(...pt(rr0, sd * Wr), H), P(...pt(rr1, sd * Wr), H), P(...pt(rr1, sd * Wr), H + RH), P(...pt(rr0, sd * Wr), H + RH)]); fs(css([0.40, 0.26, 0.14]), css([0.12, 0.07, 0.03]), 0.5); }
  const rfr = outVis ? rr1 : rr0;
  poly([P(...pt(rfr, -Wr), H), P(...pt(rfr, Wr), H), P(...pt(rfr, Wr), H + RH), P(...pt(rfr, -Wr), H + RH)]); fs(css([0.52, 0.35, 0.20]), css([0.12, 0.07, 0.03]), 0.6);
  for (let i = 0; i < 3; i++) { const s = -Wr + 2 * Wr * (i + 0.5) / 3; poly([P(...pt(rfr, s - 2), H + RH * 0.35), P(...pt(rfr, s + 2), H + RH * 0.35), P(...pt(rfr, s + 2), H + RH * 0.75), P(...pt(rfr, s - 2), H + RH * 0.75)]); fs(css([0.12, 0.08, 0.05])); }
  const rm = (rr0 + rr1) / 2, rh = H + RH + (main ? 16 : 11);
  for (const [side, sh] of [[outVis ? rr0 : rr1, 0.36], [outVis ? rr1 : rr0, 0.50]]) {
    const e = side > rm ? 2 : -2;
    poly([P(...pt(side + e, -Wr - 3), H + RH), P(...pt(side + e, Wr + 3), H + RH), P(...pt(rm, Wr + 3), rh), P(...pt(rm, -Wr - 3), rh)]); fs(css([sh, sh * 0.55, sh * 0.34]), css([0.14, 0.07, 0.04]), 0.6);
  }
  return G;
}
function drawGate(gi, sun) {
  const W = C3.wall, g = W.gates[gi], hw = W.gate_half[gi], main = Math.abs(normA(g - W.main)) < 1e-6;
  const H = main ? W.h + 26 : W.h + 12, DH = main ? W.h * 0.78 : W.h * 0.62, ang = 1.38;
  const G = gatehouse(g, hw, H, DH, false, main, sun, G => {
    const Rd = G.outVis ? G.Ro - 3 : G.Ri + 3, dh = G.DH - 1;
    for (const sd of [-1, 1]) {
      const hinge = G.pt(Rd, sd * hw);
      const dx = -G.ux * sd * Math.cos(ang) - G.nx * Math.sin(ang), dy = -G.uy * sd * Math.cos(ang) - G.ny * Math.sin(ang);
      const tip = [hinge[0] + dx * hw, hinge[1] + dy * hw];
      poly([P(...hinge, 0), P(...tip, 0), P(...tip, dh), P(...hinge, dh)]); fs(css([0.47, 0.30, 0.15]), css([0.12, 0.07, 0.03]), 0.8);
      for (const f of [0.2, 0.4, 0.6, 0.8]) { const a = [lerp(hinge[0], tip[0], f), lerp(hinge[1], tip[1], f)]; line([P(...a, 0), P(...a, dh)], css([0.28, 0.17, 0.08]), 0.6); }
      for (const f of [0.22, 0.78]) line([P(...hinge, dh * f), P(...tip, dh * f)], css([0.18, 0.18, 0.20]), 2.0);
    }
  });
  if (main) {
    const rf = G.outVis ? G.Ro + 1 : G.Ri - 1;
    for (const sd of [-1, 1]) {
      const q = G.pt(rf, sd * (hw + 6)), q2 = G.pt(rf, sd * (hw + 13));
      poly([P(...q, G.H - 2), P(...q2, G.H - 2), P(...q2, G.H - 30), P(...q, G.H - 26)]); fs(css(BORDEAUX), css([0.15, 0.02, 0.04]), 0.5);
    }
  }
}
function drawWaterGate(wi, sun) {
  const w = C3.wall.water[wi], hw = 28, H = C3.wall.h + 22, DH = C3.wall.h + 2;
  const G = gatehouse(w, hw, H, DH, true, false, sun, G => {
    const Rd = G.outVis ? G.Ro - 5 : G.Ri + 5, dh = G.DH;
    ctx.save();
    const q = [P(...G.pt(Rd, -hw), -6), P(...G.pt(Rd, hw), -6), P(...G.pt(Rd, hw), dh), P(...G.pt(Rd, -hw), dh)];
    poly(q); ctx.clip();
    for (let i = 0; i <= 11; i++) { const s = -hw + 2 * hw * i / 11, a = G.pt(Rd, s); line([P(...a, -6), P(...a, dh + 20)], css([0.20, 0.13, 0.07]), 2.4); }
    for (let hh = -2; hh < dh + 20; hh += 7.5) line([P(...G.pt(Rd, -hw), hh), P(...G.pt(Rd, hw), hh)], css([0.26, 0.17, 0.09]), 1.8);
    ctx.restore();
  });
  for (const sd of [-1, 1]) {
    const c = G.pt(G.Ro - 3, sd * (hw - 4)), cen = P(...c, G.H + 8);
    line([P(...c, G.H), cen], css([0.25, 0.16, 0.08]), 1.4);
    ctx.beginPath(); ctx.arc(cen[0], cen[1], 6.5, 0, 2 * PI); ctx.strokeStyle = css([0.42, 0.28, 0.15]); ctx.lineWidth = 1.6; ctx.stroke();
    for (let k = 0; k < 4; k++) { const a = k * PI / 4; line([[cen[0] - 6 * Math.cos(a), cen[1] - 6 * Math.sin(a)], [cen[0] + 6 * Math.cos(a), cen[1] + 6 * Math.sin(a)]], css([0.42, 0.28, 0.15]), 0.9); }
  }
}
function drawArcherTower(a, sun, t) {
  const R = WALLR(), tx = Math.cos(a) * R, ty = Math.sin(a) * R, H = C3.wall.tower_h, s = 9.5, p = 12.5;
  if (sun[2] > 0.01) { const L = sun[2] * H * 0.6; poly([[tx - s, ty + s], [tx + s, ty + s], [tx + s + sun[0] * L, ty + s + sun[1] * L], [tx - s + sun[0] * L, ty - s + sun[1] * L]]); fs('rgba(0,0,0,0.3)'); }
  for (const [p0, p1, n] of [[[-s, s], [s, s], [0, 1]], [[s, -s], [s, s], [1, 0]], [[-s, -s], [-s, s], [-1, 0]], [[-s, -s], [s, -s], [0, -1]]]) {
    if (n[0] * (eye[0] - tx) + n[1] * (eye[1] - ty) <= 0) continue;
    const k = 0.6 + 0.22 * clamp(n[0] * -sun[0] + n[1] * -sun[1], -1, 1), A0 = [tx + p0[0], ty + p0[1]], A1 = [tx + p1[0], ty + p1[1]];
    poly([P(...A0, 0), P(...A1, 0), P(...A1, H), P(...A0, H)]); fs(css([0.52 * k, 0.35 * k, 0.20 * k]), css([0.15, 0.09, 0.04]), 0.7);
    for (const f of [0.33, 0.66]) line([P(...A0, H * f), P(...A1, H * f)], css([0.25, 0.16, 0.08]), 0.8);
    line([P(...A0, 0), P(...A1, H)], 'rgba(77,51,26,0.7)', 0.8);
  }
  poly([P(tx - p, ty - p, H), P(tx + p, ty - p, H), P(tx + p, ty + p, H), P(tx - p, ty + p, H)]); fs(css([0.60, 0.43, 0.26]), css([0.18, 0.11, 0.05]), 0.7);
  for (let k = 0; k < 2; k++) { const q = P(tx - 5 + 10 * k, ty + 3, H + 4); ell(q[0], q[1], 1.8); fs(css([0.30, 0.42, 0.22])); ell(q[0], q[1] - 1.8, 1.2); fs(css([0.88, 0.68, 0.52])); }
  for (const [dx, dy] of [[-p, -p], [p, -p], [p, p], [-p, p]]) line([P(tx + dx, ty + dy, H), P(tx + dx, ty + dy, H + 14)], css([0.30, 0.20, 0.10]), 1.3);
  const top = P(tx, ty, H + 30), rc = [P(tx - p - 2, ty - p - 2, H + 14), P(tx + p + 2, ty - p - 2, H + 14), P(tx + p + 2, ty + p + 2, H + 14), P(tx - p - 2, ty + p + 2, H + 14)];
  for (let k = 0; k < 4; k++) { poly([rc[k], rc[(k + 1) % 4], top]); fs(css(k === 0 || k === 3 ? [0.42, 0.24, 0.15] : [0.55, 0.32, 0.20]), css([0.15, 0.08, 0.04]), 0.5); }
}
function drawMarket() {
  const [mx, my, w, h] = C3.market, cols = [[0.78, 0.18, 0.16], [0.95, 0.80, 0.30], [0.20, 0.42, 0.72], [0.30, 0.58, 0.32], [0.88, 0.86, 0.80], [0.55, 0.30, 0.62]];
  for (let k = 0; k < 14; k++) {
    const row = Math.floor(k / 5), col = k % 5, sx = mx - w / 2 + 18 + col * (w - 36) / 4, sy = my - h / 2 + 18 + row * (h - 36) / 2, c1 = cols[k % 6];
    rrect(sx - 9, sy + 2, 18, 6, 1); fs(css([0.48, 0.32, 0.18]), css([0.2, 0.12, 0.06]), 0.5);
    for (let j = 0; j < 3; j++) { ell(sx - 5 + 5 * j, sy + 4, 1.6, 1.2); fs(css([[0.85, 0.3, 0.2], [0.95, 0.75, 0.2], [0.4, 0.65, 0.3]][(j + k) % 3])); }
    const Hh = 14;
    for (const [dx, dy] of [[-10, -6], [10, -6], [10, 8], [-10, 8]]) line([P(sx + dx, sy + dy, 0), P(sx + dx, sy + dy, Hh)], css([0.35, 0.24, 0.13]), 0.9);
    for (let j = 0; j < 4; j++) { const a0 = -11 + j * 5.5, a1 = a0 + 5.5; poly([P(sx + a0, sy - 7, Hh), P(sx + a1, sy - 7, Hh), P(sx + a1, sy + 9, Hh - 3), P(sx + a0, sy + 9, Hh - 3)]); fs(css(j % 2 === 0 ? c1 : [0.95, 0.93, 0.88]), css([0.2, 0.12, 0.08]), 0.4); }
  }
  ell(mx, my, 8, 7); fs(css([0.5, 0.5, 0.5]), css([0.25, 0.25, 0.25]), 0.8); ell(mx, my, 5, 4.4); fs(css([0.10, 0.20, 0.25]));
}
function drawHospital(sun) {
  const [hx, hy, w, h] = C3.hospital, W = w / 2 - 14, D = h / 2 - 10, He = 26, Q = (x, y, z) => P(hx + x, hy + y, z);
  if (sun[2] > 0.01) { const L = sun[2] * He * 0.8; poly([[hx - W, hy + D], [hx + W, hy + D], [hx + W + sun[0] * L, hy + D + sun[1] * L], [hx - W + sun[0] * L, hy - D + sun[1] * L]]); fs('rgba(0,0,0,0.3)'); }
  for (const [a, b, n] of [[[-W, D], [W, D], [0, 1]], [[W, -D], [W, D], [1, 0]], [[-W, -D], [-W, D], [-1, 0]]]) {
    if (n[0] * (eye[0] - hx - (a[0] + b[0]) / 2) + n[1] * (eye[1] - hy - (a[1] + b[1]) / 2) <= 0) continue;
    const g = 0.82 + 0.12 * (n[0] * -sun[0] + n[1] * -sun[1]);
    poly([Q(...a, 0), Q(...b, 0), Q(...b, He), Q(...a, He)]); fs(css([g, g * 0.97, g * 0.92]), css([0.4, 0.38, 0.34]), 0.7);
    if (n[1] === 1) {
      for (let k = 0; k < 7; k++) { const wx = -W + 8 + k * (2 * W - 16) / 6; poly([Q(wx - 3, D, 9), Q(wx + 3, D, 9), Q(wx + 3, D, 18), Q(wx - 3, D, 18)]); fs(css([0.30, 0.42, 0.50])); }
      poly([Q(-7, D, 0), Q(7, D, 0), Q(7, D, 15), Q(-7, D, 15)]); fs(css([0.36, 0.24, 0.14]));
    }
  }
  const m0 = Q(-W - 3, 0, He + 14), m1 = Q(W + 3, 0, He + 14);
  poly([Q(-W - 3, -D - 3, He), Q(W + 3, -D - 3, He), m1, m0]); fs(css([0.36, 0.40, 0.46]), css([0.15, 0.15, 0.17]), 0.6);
  poly([m0, m1, Q(W + 3, D + 3, He), Q(-W - 3, D + 3, He)]); fs(css([0.48, 0.52, 0.58]), css([0.15, 0.15, 0.17]), 0.6);
  const cq = Q(0, D * 0.45, He + 7);
  rrect(cq[0] - 7, cq[1] - 2.2, 14, 4.4, 0.8); fs(css([0.25, 0.75, 0.40]), '#fff', 0.8);
  rrect(cq[0] - 2.2, cq[1] - 7, 4.4, 14, 0.8); fs(css([0.25, 0.75, 0.40]), '#fff', 0.8);
  for (let k = 0; k < 6; k++) { rrect(hx - W + k * (2 * W) / 6 + 2, hy + D + 14, (2 * W) / 6 - 4, 10, 2); fs(css([0.30, 0.52, 0.28]), css([0.2, 0.3, 0.15]), 0.5); }
}

// ---------------------------------------------------------------- data
function buildData() {
  D2 = WD.day2;
  const roofs = C3.roofs;
  TREES = C3.trees.map(([x, y, r, h, v, ph, b]) => ({ x, y, r, h, v, ph, burnt: !!b }));
  H2 = C3.houses2.map(([x, y, burned, ri], k) => {
    const job = JOBLIST[Math.floor(hash(k, 3) * JOBLIST.length)].id;
    return { n: k + 1, x, y, sc: HS, burned: !!burned, tint: roofs[ri], job, color: Math.floor(hash(k, 5) * 6), status: 'built', smoke: hash(k, 8) < 0.25 };
  });
  H3 = C3.houses3.map(([x, y, ri], k) => ({ n: 5000 + k, x, y, sc: C3.hs3, small: true, tint: roofs[ri], status: 'built' }));
  ALLH = [{ n: 0, x: 0, y: 0, sc: 1, founder: true, status: 'built' }, ...H2, ...H3];
  FIGS = [
    { x: 14, y: -58, outfit: BORDEAUX, hat: 'bordeaux', founder: true },
    { x: 23, y: -55, outfit: [0.72, 0.74, 0.80], cape: [0.20, 0.38, 0.70], hat: 'knight', helmet: true, armor: true, tool: 'sword', arm: [0.75, 0.77, 0.82] },
    { x: -300, y: 88, outfit: [0.25, 0.40, 0.28], hat: 'mentor', tool: 'staff' },
    { x: -98, y: 224, outfit: [0.92, 0.92, 0.9], hat: 'chef', tool: 'ladle' },
    { x: 136, y: 202, outfit: [0.35, 0.28, 0.22], tool: 'hammer' },
  ];
  buildWall();
}

// ---------------------------------------------------------------- frame
function render(t) {
  setup();
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  ctx.clearRect(0, 0, vw, vh);
  ctx.save();
  ctx.translate(vw / 2, vh / 2); ctx.scale(sc, sc * COS); ctx.translate(-cam.x, -cam.y);
  const hw = vw / 2 / sc + 40, hh = vh / 2 / (sc * COS);
  const box = [cam.x - hw, cam.x + hw, cam.y - hh - 30, cam.y + hh + 120];
  const sun = [-0.55, 0.42, 1.0];
  drawGround3(t, box);
  const trees = TREES.filter(tr => inBox(tr.x, tr.y, box, 40));
  const far = sc < 0.55;
  if (!far) { ctx.globalAlpha = 0.55; for (const tr of trees) if (!tr.burnt) drawTreeShadow(tr, sun); ctx.globalAlpha = 1; }
  const vis = ALLH.filter(h => inBox(h.x, h.y, box, 60));
  const detailBig = 2 * 28 * HS * sc >= 30, detailSmall = 2 * 28 * C3.hs3 * sc >= 26;
  for (const h of vis) if (h.founder || (!h.burned && (h.small ? detailSmall : detailBig))) houseShadow(h, sun);
  const draw = trees.map(tr => [tr.y, 0, tr]);
  for (const h of vis) draw.push([h.y, 1, h]);
  if (inBox(D2.tower[0], D2.tower[1], box, 200)) draw.push([D2.tower[1], 4, 'tower']);
  if (inBox(D2.camp[0], D2.camp[1], box, 200)) draw.push([D2.camp[1] - D2.camp[3] / 2, 4, 'camp']);
  if (inBox(D2.kitchen[0], D2.kitchen[1], box, 120)) draw.push([D2.kitchen[1], 4, 'kitchen']);
  if (inBox(D2.forge[0], D2.forge[1], box, 120)) draw.push([D2.forge[1], 4, 'forge']);
  for (const p of WALL_PIECES) if (inBox(p.x, p.y, box, 60)) draw.push([p.y, 5, p]);
  C3.wall.gates.forEach((g, i) => { const x = Math.cos(g) * WALLR(), y = Math.sin(g) * WALLR(); if (inBox(x, y, box, 120)) draw.push([y + 1, 8, i]); });
  C3.wall.water.forEach((w, i) => { const x = Math.cos(w) * WALLR(), y = Math.sin(w) * WALLR(); if (inBox(x, y, box, 120)) draw.push([y + 1.5, 9, i]); });
  for (const [a] of C3.wall.towers) { const x = Math.cos(a) * WALLR(), y = Math.sin(a) * WALLR(); if (inBox(x, y, box, 80)) draw.push([y + 2, 10, a]); }
  if (inBox(C3.market[0], C3.market[1], box, 120)) draw.push([C3.market[1] - C3.market[3] / 2, 11, 'market']);
  if (inBox(C3.hospital[0], C3.hospital[1], box, 120)) draw.push([C3.hospital[1] - C3.hospital[3] / 2, 11, 'hospital']);
  for (const f of FIGS) if (inBox(f.x, f.y, box, 30)) draw.push([f.y + 0.5, 6, f]);
  for (const o of [...D2.totems, D2.planted]) if (inBox(o[0], o[1], box, 40)) draw.push([o[1] + 0.3, 7, o]);
  draw.sort((a, b) => a[0] - b[0]);
  const lower = cam.z > 0.75 && !far;
  for (const [, kind, o] of draw) {
    if (kind === 0) { if (far) drawCrownOnly(o); else drawTree(o, t, lower); }
    else if (kind === 1) {
      if (o.founder) drawHouse(o, sun);
      else if (o.burned) drawRuin(o);
      else if (o.small ? detailSmall : detailBig) drawHouse(o, sun);
      else drawHouseSimpleK(o, sun);
    }
    else if (kind === 2) drawVillager(o, t, sun);
    else if (kind === 4) { if (o === 'tower') drawBigTower(sun, t); else if (o === 'camp') drawCamp(); else if (o === 'kitchen') drawKitchen(t); else drawForge(sun, t); }
    else if (kind === 5) drawWallPiece(o, sun);
    else if (kind === 6) drawFigure(o, sun);
    else if (kind === 7) drawTotem(o, t);
    else if (kind === 8) drawGate(o, sun);
    else if (kind === 9) drawWaterGate(o, sun);
    else if (kind === 10) drawArcherTower(o, sun, t);
    else if (kind === 11) { if (o === 'market') drawMarket(); else drawHospital(sun); }
  }
  if (cam.z > 0.9) for (const h of vis) if (h.founder || (h.smoke && !h.burned && detailBig)) smoke(h, t);
  ctx.restore();
}

// ---------------------------------------------------------------- public API
let ready = null, raf = 0, cost = 0, active = false, animate = true;
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
function frame(now) {
  raf = 0;
  if (!active || !WD) return;
  const t0 = performance.now();
  render(now / 1000);
  cost = cost * 0.7 + (performance.now() - t0) * 0.3;
  if (animate && !reduced && cost < 28) setTimeout(() => { if (!raf) raf = requestAnimationFrame(frame); }, 40);
}
window.IWClose = {
  load(paths) {
    if (ready) return ready;
    const load = src => new Promise((res, rej) => { const im = new Image(); im.onload = () => res(im); im.onerror = rej; im.src = src; });
    ready = (async () => {
      const [w, c] = await Promise.all([fetch(paths.world).then(r => r.json()), fetch(paths.close).then(r => r.json())]);
      WD = w; C3 = c;
      IMG.c = await Promise.all(WD.sprites.map(s => load(s.c)));
      IMG.d = await Promise.all(WD.sprites.map(s => load(s.d)));
      IMG.s = await Promise.all(WD.sprites.map(s => load(s.s)));
      IMG.ch = await Promise.all(WD.day2.char.map(load));
      for (const n of ['floor', 'grass', 'dirt']) PAT[n] = ctx.createPattern(await load(WD.tiles[n]), 'repeat');
      buildData();
      return true;
    })();
    return ready;
  },
  attach(cnv) { canvas = cnv; ctx = cnv.getContext('2d'); },
  // x, y: world point at the centre of the canvas; pxPerUnit: CSS pixels per world unit
  view(x, y, pxPerUnit, w, h) {
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    if (canvas.width !== Math.round(w * dpr) || canvas.height !== Math.round(h * dpr)) { canvas.width = Math.round(w * dpr); canvas.height = Math.round(h * dpr); }
    vw = w; vh = h; base = Math.min(vw, vh) / 540;
    cam.x = x; cam.y = y; sc = pxPerUnit; cam.z = pxPerUnit / base;
    if (WD && active) { if (raf) cancelAnimationFrame(raf); raf = 0; const t0 = performance.now(); render(t0 / 1000); cost = cost * 0.7 + (performance.now() - t0) * 0.3; if (animate && !reduced && cost < 28) setTimeout(() => { if (!raf) raf = requestAnimationFrame(frame); }, 40); }
  },
  setActive(on) { active = on; if (!on && raf) { cancelAnimationFrame(raf); raf = 0; } },
  get ready() { return !!WD; },
};
})();
