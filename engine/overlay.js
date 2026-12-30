/* Infinite Wood · screen overlays (rebuilt 2 Nov 2026 from the Day 4 video).
   Logical canvas 540x960, drawn at x2. Everything is a pure function of (ov, t).
   ov = { hud, caption, title, cards:[...], flash, fade }  -- see README for every field. */
(function () {
'use strict';
const W = 540, H = 960;
const YEL = '#ffd43b', RED = '#ef5a4a', GRN = '#4cd964', BLU = '#3fa9f5', INK = '#0a0a0a';
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const eout = u => 1 - Math.pow(1 - clamp(u), 3);
const back = u => { u = clamp(u); const c = 1.7; return 1 + (c + 1) * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2); };
let c = null;

const PI = Math.PI;
function rr(x, y, w, h, r) { c.beginPath(); c.roundRect(x, y, w, h, Math.min(r, w / 2, h / 2)); }
function font(px, fam = 'Anton', wt = 400) { c.font = `${wt} ${px}px ${fam}`; }
// outlined Anton text, like the episode captions
function otext(s, x, y, px, fill = '#fff', stroke = INK, lw = 0, align = 'center', fam = 'Anton', wt = 400) {
  font(px, fam, wt); c.textAlign = align; c.textBaseline = 'alphabetic'; c.lineJoin = 'round';
  if (lw > 0) { c.fillStyle = 'rgba(0,0,0,0.55)'; c.fillText(s, x + px * 0.04, y + px * 0.07); c.strokeStyle = stroke; c.lineWidth = lw; c.strokeText(s, x, y); }
  c.fillStyle = fill; c.fillText(s, x, y);
}
// rich line: "*yellow*" and "!red!" markup, measured and centred
function parseRich(s, base = '#fff') {
  const out = []; let col = null, buf = '';
  const push = () => { if (buf) out.push([buf, col]); buf = ''; };
  for (let i = 0; i < s.length; i++) {
    const ch = s[i], prev = i ? s[i - 1] : ' ', next = s[i + 1] || ' ';
    if (col === null && (ch === '*' || ch === '!') && /[\s"(]/.test(prev) && /\S/.test(next)) { push(); col = ch; continue; }
    if (col === ch && /\S/.test(prev)) { push(); col = null; continue; }
    buf += ch;
  }
  push(); return out.map(([t, k]) => [t, k === '*' ? YEL : k === '!' ? RED : base]);
}
function richLine(s, x, y, px, lw) {
  const parts = parseRich(s); font(px); let w = 0; for (const [t] of parts) w += c.measureText(t).width;
  let cx = x - w / 2;
  for (const [t, col] of parts) { otext(t, cx, y, px, col, INK, lw, 'left'); font(px); cx += c.measureText(t).width; }
  return w;
}
function fitPx(lines, px, maxW) { for (; px > 18; px -= 2) { font(px); if (lines.every(l => parseRich(l).reduce((a, [t]) => a + c.measureText(t).width, 0) <= maxW)) break; } return px; }

// ------------------------------------------------------------------ icons
function anchorIcon(x, y, s, col) {                              // Infinite Sea: the sailors
  c.save(); c.translate(x, y - s * 0.55); c.strokeStyle = INK; c.lineCap = 'round'; c.lineJoin = 'round';
  for (const [w, cl] of [[s * 0.34, INK], [s * 0.18, col]]) { c.strokeStyle = cl; c.lineWidth = w; c.beginPath(); c.moveTo(0, -s * 0.32); c.lineTo(0, s * 0.42); c.moveTo(-s * 0.38, s * 0.12); c.quadraticCurveTo(0, s * 0.62, s * 0.38, s * 0.12); c.moveTo(-s * 0.24, -s * 0.12); c.lineTo(s * 0.24, -s * 0.12); c.stroke(); c.beginPath(); c.arc(0, -s * 0.42, s * 0.12, 0, 7); c.stroke(); }
  c.restore();
}
function personIcon(x, y, s, col) { c.fillStyle = col; c.beginPath(); c.arc(x, y - s * 0.62, s * 0.26, 0, 7); c.fill(); rr(x - s * 0.36, y - s * 0.32, s * 0.72, s * 0.42, s * 0.18); c.fill(); }
function houseIcon(x, y, s, col) { c.fillStyle = col; c.beginPath(); c.moveTo(x - s * 0.42, y - s * 0.38); c.lineTo(x, y - s * 0.78); c.lineTo(x + s * 0.42, y - s * 0.38); c.closePath(); c.fill(); c.fillRect(x - s * 0.3, y - s * 0.4, s * 0.6, s * 0.4); c.fillStyle = INK; c.fillRect(x - s * 0.08, y - s * 0.22, s * 0.16, s * 0.22); }

// ------------------------------------------------------------------ 7-segment digits (Dragon King countdown)
const SEG = { 0: 'abcdef', 1: 'bc', 2: 'abged', 3: 'abgcd', 4: 'fgbc', 5: 'afgcd', 6: 'afgedc', 7: 'abc', 8: 'abcdefg', 9: 'abcfgd' };
function seg7(d, x, y, w, h, col) {
  const pts = { a: [[0, 0], [1, 0]], b: [[1, 0], [1, 0.5]], c: [[1, 0.5], [1, 1]], d: [[0, 1], [1, 1]], e: [[0, 0.5], [0, 1]], f: [[0, 0], [0, 0.5]], g: [[0, 0.5], [1, 0.5]] };
  c.lineCap = 'round'; c.lineWidth = w * 0.2;
  for (const k of 'abcdefg') { const on = SEG[d].includes(k), [[x0, y0], [x1, y1]] = pts[k];
    c.strokeStyle = on ? col : 'rgba(239,90,74,0.12)'; c.beginPath(); c.moveTo(x + x0 * w, y + y0 * h); c.lineTo(x + x1 * w, y + y1 * h); c.stroke(); }
}
function roomIcon(x, y, s, col) { c.fillStyle = col; c.beginPath(); c.moveTo(x - s * 0.38, y); c.lineTo(x - s * 0.38, y - s * 0.46); c.arc(x, y - s * 0.46, s * 0.38, PI, 0); c.lineTo(x + s * 0.38, y); c.closePath(); c.fill(); c.fillStyle = INK; c.beginPath(); c.moveTo(x - s * 0.17, y); c.lineTo(x - s * 0.17, y - s * 0.4); c.arc(x, y - s * 0.4, s * 0.17, PI, 0); c.lineTo(x + s * 0.17, y); c.closePath(); c.fill(); }
function buildIcon(x, y, s, col) { c.save(); c.translate(x, y - s * 0.42); c.rotate(-0.62); c.fillStyle = col; c.fillRect(-s * 0.075, -s * 0.16, s * 0.15, s * 0.66); c.fillRect(-s * 0.32, -s * 0.44, s * 0.64, s * 0.3); c.restore(); }
function monsterIcon(x, y, s, col) { c.fillStyle = col; c.beginPath(); c.ellipse(x, y - s * 0.4, s * 0.34, s * 0.3, 0, 0, 7); c.fill(); for (const d of [-1, 1]) { c.beginPath(); c.moveTo(x + d * s * 0.22, y - s * 0.52); c.lineTo(x + d * s * 0.74, y - s * 0.74); c.lineTo(x + d * s * 0.3, y - s * 0.28); c.closePath(); c.fill(); } c.fillStyle = INK; for (const d of [-1, 1]) { c.beginPath(); c.ellipse(x + d * s * 0.13, y - s * 0.43, s * 0.065, s * 0.09, 0, 0, 7); c.fill(); } }
function dragonBox(x, y, n, a, t, pulse, label) {
  c.save(); c.globalAlpha = a;
  const w = 66, h = 50, k = pulse ? 1 + 0.12 * Math.exp(-pulse * 6) : 1;
  c.translate(x + w / 2, y + h / 2); c.scale(k, k); c.translate(-w / 2, -h / 2);
  c.shadowColor = 'rgba(239,90,74,0.7)'; c.shadowBlur = 12; rr(0, 0, w, h, 6); c.fillStyle = 'rgba(24,6,6,0.82)'; c.fill(); c.shadowBlur = 0;
  c.strokeStyle = RED; c.lineWidth = 2; c.stroke();
  otext(label || 'DRAGON KING', w / 2, 9, label && label.length > 12 ? 4.6 : 5.5, RED, INK, 0, 'center', 'Inter', 800);
  if (typeof n === 'string') { const bl = (t * 2) % 1 < 0.6 ? 1 : 0.45; c.globalAlpha = a * bl; otext(n, w / 2, 37, 19, RED, INK, 0, 'center'); c.globalAlpha = a; c.restore(); return; }            // Day 23: a word instead of the days (HERE)
  const s = String(Math.round(n)).padStart(2, '0'); s.split('').forEach((d, i) => seg7(+d, 14 + i * 22, 14, 14, 24, RED));
  otext(Math.round(n) === 1 ? 'DAY' : 'DAYS', w / 2, h - 3, 5, RED, INK, 0, 'center', 'Inter', 800);
  c.restore();
}

// ------------------------------------------------------------------ HUD
function hud(o, t) {
  const a = o.alpha ?? 1; if (a <= 0) return; c.save(); c.globalAlpha = a;
  const x = 30, y = 72;
  if ((t % 1) < 0.55) { c.fillStyle = RED; c.beginPath(); c.arc(x + 4, y - 5, 3.6, 0, 7); c.fill(); }
  otext(`DAY ${o.day}`, x + 12, y, 15, '#fff', INK, 3, 'left');
  otext(o.clock, x, y + 44, 44, '#fff', INK, 5, 'left'); font(44); const cw = c.measureText(o.clock).width;
  otext(o.ampm || 'AM', x + cw + 3, y + 44, 16, '#fff', INK, 3, 'left');
  otext(o.place || 'FOREST OF INFINITE WOOD', x, y + 66, 13, '#fff', INK, 3, 'left');
  rr(x, y + 72, 52, 15, 7.5); c.fillStyle = 'rgba(10,10,10,0.75)'; c.fill(); c.strokeStyle = RED; c.lineWidth = 1.3; c.stroke();
  c.fillStyle = RED; c.beginPath(); c.arc(x + 8, y + 79.5, 2.4, 0, 7); c.fill();
  otext(`${Math.round(o.rules)} RULES`, x + 14, y + 84, 9.5, '#fff', INK, 0, 'left');
  // counters, top right
  const fmt = n => Math.round(n).toLocaleString('en-US');
  font(21); const s2 = fmt(o.houses), w2 = c.measureText(s2).width, s1 = fmt(o.villagers), w1 = c.measureText(s1).width;
  const rx = W - 30, gp = o.labels ? 40 : 22; otext(s2, rx, y + 2, 21, '#fff', INK, 4, 'right'); (o.builds ? buildIcon : o.dungeon ? roomIcon : houseIcon)(rx - w2 - 10, y + 1, 13, o.builds ? '#ffd43b' : o.dungeon ? '#c9b6ff' : '#ff9f6b');
  otext(s1, rx - w2 - gp, y + 2, 21, '#fff', INK, 4, 'right'); (o.sea ? anchorIcon : o.dungeon ? monsterIcon : personIcon)(rx - w2 - gp - w1 - (o.dungeon ? 12 : 9), y + 1, 14, o.sea ? '#5ec8ff' : o.dungeon ? '#8fd45a' : RED);
  if (o.labels) { otext(o.labels[1], rx, y + 12, 6.2, '#fff', INK, 2.2, 'right', 'Inter', 800); otext(o.labels[0], rx - w2 - gp, y + 12, 6.2, '#fff', INK, 2.2, 'right', 'Inter', 800); }                      // what the two counters count
  if (o.dungeon && o.evoName) {                                  // Zero's evolution: his class and the followers gained on the way to the next one
    const ev = Math.round(o.evo || 0), mx = o.evoMax || 1000, bw = 104; otext(`ZERO \u00b7 ${o.evoName}`, x, y + 104, 11, '#8fd45a', INK, 3, 'left');
    rr(x, y + 109, bw, 8, 4); c.fillStyle = 'rgba(10,10,10,0.78)'; c.fill(); c.strokeStyle = '#8fd45a'; c.lineWidth = 1.2; c.stroke(); const fw = (bw - 3) * clamp(ev / mx); if (fw > 0.5) { rr(x + 1.5, y + 110.5, Math.max(3, fw), 5, 2.5); c.fillStyle = '#8fd45a'; c.fill(); }
    otext(`${ev.toLocaleString('en-US')} / ${mx.toLocaleString('en-US')}${o.evoUnit ? ' ' + o.evoUnit : ''}`, x + bw + 6, y + 117, 9.5, '#fff', INK, 3, 'left'); }
  if (o.delta) { const u = clamp(o.delta.u); c.globalAlpha = a * (1 - u); if (o.delta.at === 'xp') otext(o.delta.text, x + 104 + 86, y + 117 - 8 * u, 13, o.delta.color || YEL, INK, 3, 'left'); else if (o.delta.at === 'builds') otext(o.delta.text, rx, y - 17 - 8 * u, 14, o.delta.color || YEL, INK, 3, 'right'); else if (o.labels) otext(o.delta.text, rx - w2 - gp - w1 - 30, y + 1 - 8 * u, 14, o.delta.color || YEL, INK, 3, 'right'); else otext(o.delta.text, rx - 30, y + 24 + 14 * u, 14, o.delta.color || YEL, INK, 3, 'right'); c.globalAlpha = a; }      // with labels under the counters, the change is written to their left
  dragonBox(W - 30 - 66, y + 30, o.dragon, 1, t, o.dragonPulse, o.boxLabel);
  c.restore();
}

// ------------------------------------------------------------------ captions (1-4 words, centre ~62% height)
function caption(o, t) {
  if (!o || !o.text) return; const lines = o.text.split('\n'), age = t - (o.t0 ?? t);
  const u = clamp(age / 0.12), k = 0.8 + 0.2 * back(u), a = clamp(age / 0.06) * (o.alpha ?? 1);
  const px = fitPx(lines, o.size || 44, 400), lh = px * 1.02, y0 = (o.y || 600) - (lines.length - 1) * lh / 2;
  c.save(); c.globalAlpha = a; c.translate(W / 2, y0); c.scale(k, k);
  lines.forEach((l, i) => richLine(l, 0, i * lh, px, px * 0.16)); c.restore();
}

// kinetic captions (21 Nov 2026, skill kinetic-typography): each word rises out of a mask (translateY 110% -> 0, ease-out expo, 0.26 s),
// words staggered along the caption's spoken time (50-140 ms apart), yellow/red words pop once they land, red words shake.
const eoutExpo = u => { u = clamp(u); return u >= 1 ? 1 : 1 - Math.pow(2, -10 * u); };
function captionK(o, t) {
  if (!o || !o.text) return; const lines = o.text.split('\n'), age = t - (o.t0 ?? t), dur = Math.max(0.3, (o.t1 ?? ((o.t0 ?? t) + 1.2)) - (o.t0 ?? t));
  const px = fitPx(lines, o.size || 44, 400), lh = px * 1.02, y0 = (o.y || 600) - (lines.length - 1) * lh / 2, lw = px * 0.16;
  const base = o.col || '#fff', L = lines.map(l => { const toks = []; for (const [txt, col] of parseRich(l, base)) for (const p of txt.split(/(\s+)/)) if (p) toks.push([p, col, /^\s+$/.test(p)]); font(px); let w = 0; for (const tk of toks) { tk.push(c.measureText(tk[0]).width); w += tk[3]; } return { toks, w }; });
  const nW = L.reduce((a, l) => a + l.toks.filter(x => !x[2]).length, 0), st = clamp(dur * 0.4 / Math.max(1, nW), 0.05, 0.14);
  let wi = 0; c.save(); c.globalAlpha = o.alpha ?? 1;
  if (o.who) { const tp = 15, ta = clamp(age / 0.15); font(tp, 'Inter', 800); const tw = c.measureText(o.who).width + 22, ty = y0 - px * 1.32 - 18;
    c.save(); c.globalAlpha *= ta; rr(W / 2 - tw / 2, ty - 12, tw, 24, 12); c.fillStyle = 'rgba(10,10,14,0.85)'; c.fill(); c.strokeStyle = base; c.lineWidth = 2; c.stroke(); otext(o.who, W / 2, ty + 5.5, tp, base, INK, 0, 'center', 'Inter', 800); c.restore(); }
  L.forEach((l, li) => { let x = W / 2 - l.w / 2; const y = y0 + li * lh;
    for (const [txt, col, sp, w] of l.toks) {
      if (sp) { x += w; continue; } const s0 = wi++ * st; if (age < s0) { x += w; continue; }
      const u = clamp((age - s0) / 0.26), e = eoutExpo(u), dy = (1 - e) * lh * 1.1, hot = col !== base, bump = hot ? Math.sin(PI * clamp((age - s0 - 0.16) / 0.24)) : 0, pk = 1 + 0.14 * bump;
      const dx = col === RED ? 2.4 * Math.sin(age * 75) * Math.exp(-Math.max(0, age - s0 - 0.1) / 0.3) : 0;
      c.save(); if (u < 1) { c.beginPath(); c.rect(x - 12, y - px * 1.02, w + 24, px * 1.36); c.clip(); }
      c.translate(x + w / 2 + dx, y + dy); c.scale(pk, pk); otext(txt, -w / 2, 0, px, col, INK, lw, 'left'); c.restore(); x += w;
    }
  });
  c.restore();
}
// letters rising out of a mask, one by one (title cards and the vote card)
function letters(s, x, y, px, col, age, stag, lw) {
  font(px); const w = c.measureText(s).width;
  for (let i = 0; i < s.length; i++) { const ch = s[i]; if (ch === ' ') continue; const x0 = x - w / 2 + c.measureText(s.slice(0, i)).width, cw = c.measureText(ch).width, u = clamp((age - i * stag) / 0.3); if (u <= 0) continue;
    const dy = (1 - eoutExpo(u)) * px * 1.1; c.save(); if (u < 1) { c.beginPath(); c.rect(x0 - 8, y - px * 1.02, cw + 16, px * 1.34); c.clip(); } otext(ch, x0, y + dy, px, col, INK, lw, 'left'); c.restore(); font(px); }
  return w;
}
function voteCard(o, t) {                                       // RESTART / OR / NEW GAME, letter by letter, then the rule pill
  const age = t - (o.t0 ?? 0), out = o.out != null ? clamp((t - o.out) / 0.18) : 0; if (out >= 1 || age < 0) return;
  const br = 1 + 0.012 * Math.sin(age * 3.2) * clamp(age - 0.8);
  c.save(); c.globalAlpha = 1 - out; c.translate(W / 2, o.y || 330); c.scale(br, br);
  const sh = c.createRadialGradient(0, 0, 20, 0, 0, 260); sh.addColorStop(0, `rgba(0,0,0,${0.45 * clamp(age / 0.2)})`); sh.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = sh; c.fillRect(-270, -260, 540, 520);
  letters(o.head || 'YOU DECIDE', 0, -122, 26, '#fff', age, 0.02, 4);
  letters(o.a || 'RESTART', 0, -30, 92, YEL, age - 0.12, 0.035, 10);
  letters('OR', 0, 18, 32, '#fff', age - 0.42, 0.04, 5);
  letters(o.b || 'NEW GAME', 0, 112, 92, o.bcol || '#6ed2ff', age - 0.5, 0.035, 10);
  const pu = eoutExpo((age - 0.95) / 0.35); if (pu > 0) { c.save(); c.globalAlpha *= clamp((age - 0.95) / 0.12); c.translate(0, 18 * (1 - pu)); font(15); const pw = c.measureText(o.pill || '').width + 40; rr(-pw / 2, 136, pw, 30, 15); c.fillStyle = RED; c.fill(); c.strokeStyle = INK; c.lineWidth = 2; c.stroke(); otext(o.pill || '', 0, 157, 15, '#fff', INK, 0); c.restore(); }
  c.restore();
}

// ------------------------------------------------------------------ title card ("INFINITE WOOD / DAY 4")
function title(o, t) {
  const age = t - (o.t0 ?? 0), out = o.out != null ? clamp((t - o.out) / 0.15) : 0; if (out >= 1) return;
  const k = (1 + 0.10 * Math.exp(-age / 0.10)) * (1 + 0.25 * out), sh = Math.exp(-age / 0.12) * 4 * Math.sin(age * 90);
  c.save(); c.globalAlpha = 1 - out; c.translate(W / 2 + sh, (o.y || 300)); c.scale(k, k);
  font(40); const wd = o.word || 'WOOD', w1 = c.measureText('INFINITE ').width, w2 = c.measureText(wd).width, x0 = -(w1 + w2) / 2;
  otext('INFINITE', x0, -78, 40, YEL, INK, 6, 'left'); otext(wd, x0 + w1, -78, 40, '#fff', INK, 6, 'left');
  otext(o.text || 'DAY 4', 0, 62, 128, o.color || '#fff', INK, 14);
  c.restore();
}

// ------------------------------------------------------------------ cards
function eInOutS(u) { u = clamp(u); return u * u * (3 - 2 * u); }
function pop(o, t) { const age = t - (o.t0 ?? 0), out = o.out != null ? clamp((t - o.out) / 0.18) : 0; return { a: clamp(age / 0.1) * (1 - out), k: (0.85 + 0.15 * back(age / 0.25)) * (1 - 0.08 * out), age }; }
function card(o, t) {
  if (o.type === 'vote' && o.a) { voteCard(o, t); return; }
  const { a, k, age } = pop(o, t); if (a <= 0) return;
  c.save(); c.globalAlpha = a; c.translate(o.x ?? W / 2, o.y || 330); c.scale(k * (o.s || 1), k * (o.s || 1));
  if (o.type === 'stats') {                                     // NEW SUBSCRIBERS 5,360 / villagers / houses / top comment
    const w = 330, h = o.pill ? 196 : 168; rr(-w / 2, -h / 2, w, h, 16); c.fillStyle = 'rgba(14,16,12,0.9)'; c.fill(); c.strokeStyle = YEL; c.lineWidth = 3; c.stroke();
    otext(o.head || 'NEW SUBSCRIBERS', 0, -h / 2 + 30, 20, '#fff', INK, 0);
    const n = Math.round((o.count || 0) * eout(clamp(age / (o.roll || 1.0))));
    otext(n.toLocaleString('en-US'), 0, -h / 2 + 88, 58, YEL, INK, 7);
    personIcon(-104, -h / 2 + 122, 16, RED); otext(o.line1 || '', -90, -h / 2 + 124, 21, '#fff', INK, 3, 'left');
    houseIcon(-104, -h / 2 + 152, 15, '#ff9f6b'); otext(o.line2 || '', -90, -h / 2 + 154, 21, '#fff', INK, 3, 'left');
    if (o.pill) { rr(-130, h / 2 - 34, 260, 24, 12); c.fillStyle = GRN; c.fill(); c.strokeStyle = INK; c.lineWidth = 1.5; c.stroke(); otext(o.pill, 0, h / 2 - 17, 13, INK, INK, 0); }
  } else if (o.type === 'comment') {                            // Instagram-like comment with likes
    const w = 352, ts = o.tsize || 15, lh = Math.round(ts * 1.4); font(ts, 'Inter', o.tsize ? 700 : 400); const words = o.text.split(' '), lines = []; let cur = '';   // tsize: bigger comment text (a one-word answer)
    for (const wd of words) { const tr = cur ? cur + ' ' + wd : wd; if (c.measureText(tr).width > w - 64) { lines.push(cur); cur = wd; } else cur = tr; } if (cur) lines.push(cur);
    const ta = o.typeAt != null ? t - o.typeAt : age, shown = o.typing ? Math.floor(clamp(ta / o.typing) * o.text.length) : 1e9;
    const h = 52 + lines.length * lh; rr(-w / 2, -h / 2, w, h, 14); c.fillStyle = 'rgba(16,16,18,0.93)'; c.fill(); c.strokeStyle = 'rgba(255,255,255,0.12)'; c.lineWidth = 1; c.stroke();
    c.fillStyle = YEL; c.beginPath(); c.arc(-w / 2 + 26, -h / 2 + 24, 12, 0, 7); c.fill(); otext(((o.user || '?').match(/[a-z0-9]/i) || ['?'])[0].toUpperCase(), -w / 2 + 26, -h / 2 + 30, 15, INK, INK, 0, 'center', 'Inter', 800);
    otext((o.noAt ? '' : '@') + o.user, -w / 2 + 46, -h / 2 + 29, 13.5, 'rgba(255,255,255,0.8)', INK, 0, 'left', 'Inter', 400);
    if (o.badge) { font(13.5, 'Inter', 400); const uw = c.measureText((o.noAt ? '' : '@') + o.user).width; font(8.5, 'Inter', 800); const bw2 = c.measureText(o.badge).width + 12; rr(-w / 2 + 52 + uw, -h / 2 + 17, bw2, 15, 7.5); c.fillStyle = YEL; c.fill(); otext(o.badge, -w / 2 + 52 + uw + bw2 / 2, -h / 2 + 27.6, 8.5, INK, INK, 0, 'center', 'Inter', 800); }
    if (o.likes != null) { const likes = Math.round((o.likes || 0) * eout(clamp(age / 0.8))); otext(String(likes), w / 2 - 16, -h / 2 + 29, 13.5, '#fff', INK, 0, 'right', 'Inter', 700);
    font(13.5, 'Inter', 700); const lw = c.measureText(String(likes)).width; c.fillStyle = RED; const hx = w / 2 - 22 - lw - 8, hy = -h / 2 + 24;
    c.beginPath(); c.moveTo(hx, hy + 5); c.bezierCurveTo(hx - 9, hy - 2, hx - 4, hy - 9, hx, hy - 3); c.bezierCurveTo(hx + 4, hy - 9, hx + 9, hy - 2, hx, hy + 5); c.fill(); }
    let left = shown; lines.forEach((l, i) => { const s = l.slice(0, Math.max(0, left)); left -= l.length + 1; otext(s, -w / 2 + 46, -h / 2 + 54 + (ts - 15) * 0.8 + i * lh, ts, '#fff', INK, 0, 'left', 'Inter', o.tsize ? 700 : 400); });
    if (o.plat) { font(11, 'Inter', 800); const pw = c.measureText(o.plat).width + 22; rr(-pw / 2, -h / 2 - 12, pw, 22, 11); c.fillStyle = o.platCol || YEL; c.fill(); c.strokeStyle = INK; c.lineWidth = 1.5; c.stroke(); otext(o.plat, 0, -h / 2 + 3, 11, INK, INK, 0, 'center', 'Inter', 800); }
  } else if (o.type === 'intro') {                              // Day 12: the character card on a freeze frame: NAME / one line
    const age = t - (o.t0 ?? 0), u = eoutExpo(clamp(age / 0.35)), dir = o.side === 'right' ? 1 : -1, col = o.col || YEL, px = o.size || 62;
    c.save(); c.translate(dir * (1 - u) * 300, 0); c.rotate(-0.06);
    font(px); const nw = c.measureText(o.name).width; font(17, 'Inter', 800); const sw = c.measureText(o.sub || '').width, bw = Math.max(nw, sw) + 50, x0 = -bw / 2;
    rr(x0, -px * 0.95, bw, px * 1.05, 10); c.fillStyle = 'rgba(10,10,14,0.88)'; c.fill(); c.fillStyle = col; c.fillRect(x0, -px * 0.95, 8, px * 1.05);
    otext(o.name, x0 + 24, -px * 0.12, px, col, INK, 0, 'left');
    if (o.sub) { rr(x0 + 14, 6, sw + 24, 30, 6); c.fillStyle = col; c.fill(); otext(o.sub, x0 + 26, 27, 17, '#0a0a0e', INK, 0, 'left', 'Inter', 800); }
    c.restore();
  } else if (o.type === 'credits') {                            // Day 14: BUILT BY STRANGERS: the credits of every build, scrolling up (rows: [left, right, colour])
    const rows = o.rows || [], lh = o.lh || 33, vis = o.vis || 7, dur = o.dur || 4, top = -vis * lh / 2, sc = eInOutS(clamp((age - (o.hold ?? 0.4)) / dur)) * Math.max(0, rows.length - vis) * lh;
    rr(-236, top - 74, 472, vis * lh + 88, 14); c.fillStyle = 'rgba(10,10,14,0.86)'; c.fill(); c.strokeStyle = YEL; c.lineWidth = 2.5; c.stroke();
    otext(o.head || 'BUILT BY STRANGERS', 0, top - 36, 30, YEL, INK, 0); if (o.sub) otext(o.sub, 0, top - 12, 12, '#fff', INK, 0, 'center', 'Inter', 800);
    c.save(); c.beginPath(); c.rect(-236, top, 472, vis * lh + 6); c.clip();
    rows.forEach((r, i) => { const y = top + i * lh + lh * 0.72 - sc; if (y < top - lh || y > top + vis * lh + lh) return; const f = clamp(Math.min(y - top + lh * 0.3, top + vis * lh + lh * 0.2 - y) / (lh * 0.9));
      c.globalAlpha = a * f; otext(r[0], -214, y, 16, '#fff', INK, 0, 'left', 'Inter', 800); otext(r[1], 214, y, 18, r[2] || GRN, INK, 0, 'right', 'Inter', 800); });
    c.restore();
  } else if (o.type === 'pill') {                               // "NEW GUILD FOUNDED / STONE SHIELDS"
    font(24); const w = Math.max(200, c.measureText(o.text).width + 70), h = o.sub ? 56 : 40;
    rr(-w / 2, -h / 2, w, h, 12); c.fillStyle = o.bg || 'rgba(20,20,22,0.92)'; c.fill(); c.strokeStyle = o.border || 'rgba(255,255,255,0.85)'; c.lineWidth = 2; c.stroke();
    if (o.sub) otext(o.sub, 0, -h / 2 + 15, 9.5, 'rgba(255,255,255,0.85)', INK, 0, 'center', 'Inter', 800);
    if (o.icon) { c.fillStyle = '#9aa0a6'; c.beginPath(); c.arc(-w / 2 + 26, o.sub ? 6 : 0, 11, 0, 7); c.fill(); c.strokeStyle = '#e8e8e8'; c.lineWidth = 2; c.stroke(); }
    otext(o.text, o.icon ? 14 : 0, o.sub ? 17 : 9, 24, o.color || '#fff', INK, 0);
  } else if (o.type === 'rule') {                               // RULE #5 | WE NEVER FORGET OUR DEAD
    font(17); const tw = c.measureText(o.text).width, w = tw + 92, h = 30;
    rr(-w / 2, -h / 2, w, h, 15); c.fillStyle = 'rgba(14,14,16,0.92)'; c.fill(); c.strokeStyle = 'rgba(255,255,255,0.25)'; c.lineWidth = 1; c.stroke();
    rr(-w / 2, -h / 2, 74, h, 15); c.fillStyle = RED; c.fill(); otext(`RULE #${o.n}`, -w / 2 + 37, 6.5, 17, '#fff', INK, 0);
    otext(o.text, -w / 2 + 82, 6.5, 17, '#fff', INK, 0, 'left');
  } else if (o.type === 'vote') {                               // end card: WHAT DO WE BUILD NEXT? / YOU DECIDE
    richLine(o.l1 || 'WHAT DO WE', 0, -40, 54, 8); richLine(o.l2 || '*BUILD NEXT?*', 0, 14, 54, 8);
    const pk = 1 + 0.04 * Math.sin(age * 6); c.save(); c.scale(pk, pk); rr(-150, 34, 300, 44, 22); c.fillStyle = RED; c.fill(); c.strokeStyle = INK; c.lineWidth = 3; c.stroke(); otext(o.pill || 'YOU DECIDE', 0, 66, 25, '#fff', INK, 0); c.restore();
  } else if (o.type === 'rules') {                              // SAME RULES + two pills
    otext(o.head || 'SAME RULES', 0, -56, 34, YEL, INK, 6);
    [[o.r1 || '1 NEW SUB = 1 NEW HOUSE', o.s1 || 'YOUR HOUSE IS BUILT IN THE NEXT EPISODE', GRN], [o.r2 || 'TOP COMMENT = WHAT WE BUILD', o.s2 || 'MOST-LIKED COMMENT WINS · DAY 5', BLU]].concat(o.r3 ? [[o.r3, o.s3 || '', '#ff8a5c']] : [], o.r4 ? [[o.r4, o.s4 || '', '#c9a6ff']] : []).forEach(([a1, s1, col], i) => {
      const yy = -30 + i * (o.r4 ? 47 : o.r3 ? 50 : 54), ki = clamp((age - (i === 3 ? (o.at4 ?? 0.45) : i === 2 ? (o.at3 ?? 0.3) : i ? (o.at2 ?? 0.15) : 0)) / 0.2); if (ki <= 0) return; c.save(); c.globalAlpha *= ki; c.translate(0, yy + (1 - ki) * 10);
      rr(-140, 0, 280, 42, 21); c.fillStyle = col; c.fill(); c.strokeStyle = '#fff'; c.lineWidth = 2.5; c.stroke();
      otext(a1, 0, 20, 17, INK, INK, 0); otext(s1, 0, 34, 7.5, 'rgba(0,0,0,0.75)', INK, 0, 'center', 'Inter', 800);
      if ((i === 3 && o.new4) || (i === 0 && o.new1) || (i === 1 && o.new2)) { const pk = 1 + 0.08 * Math.sin(age * 7); c.save(); c.translate(128, 2); c.rotate(0.18); c.scale(pk, pk); rr(-24, -11, 48, 22, 11); c.fillStyle = RED; c.fill(); c.strokeStyle = '#fff'; c.lineWidth = 2; c.stroke(); otext('NEW', 0, 6, 13, '#fff', INK, 0); c.restore(); }
      c.restore(); });
  } else if (o.type === 'mlc') {                               // MOST LIKED COMMENT  /  A BAR ✓  (green outlined pill, slightly tilted)
    c.rotate(-0.06); c.scale(1.45, 1.45); font(19); const tw = c.measureText(o.text).width, w = Math.max(150, tw + 62), h = 44;
    rr(-w / 2, -h / 2, w, h, 8); c.fillStyle = 'rgba(10,40,20,0.88)'; c.fill(); c.strokeStyle = GRN; c.lineWidth = 2.5; c.stroke();
    otext(o.head || 'MOST LIKED COMMENT', 0, -h / 2 + 12, 6.5, '#fff', INK, 0, 'center', 'Inter', 800);
    otext(o.text, -10, h / 2 - 9, 19, GRN, INK, 0);
    c.strokeStyle = GRN; c.lineWidth = 2.6; c.lineCap = 'round'; c.beginPath(); c.moveTo(tw / 2 - 2, 5); c.lineTo(tw / 2 + 3, 10); c.lineTo(tw / 2 + 13, -2); c.stroke();
  } else if (o.type === 'book') {                              // the old book of the dwarves: pages flip, the last page shows our village
    const BW = 236, BH = 300, ink = 'rgba(52,34,20,', at = (k) => clamp((t - k) / 0.9);
    c.fillStyle = 'rgba(0,0,0,0.55)'; rr(-BW - 14, -BH / 2 - 10, 2 * BW + 28, BH + 26, 14); c.fill();
    c.fillStyle = '#4a120c'; rr(-BW - 8, -BH / 2 - 6, 2 * BW + 16, BH + 14, 10); c.fill();                                   // leather cover
    const page = (sx) => { const g = c.createLinearGradient(sx > 0 ? 0 : -BW, 0, sx > 0 ? BW : 0, 0);
      g.addColorStop(sx > 0 ? 0 : 1, '#c9b48a'); g.addColorStop(sx > 0 ? 0.12 : 0.88, '#eadcb8'); g.addColorStop(sx > 0 ? 1 : 0, '#dcc89c');
      c.fillStyle = g; c.fillRect(sx > 0 ? 0 : -BW, -BH / 2, BW, BH); };
    page(-1); page(1);
    for (let k = 0; k < 7; k++) { c.fillStyle = `rgba(120,80,40,${0.08 + 0.06 * (k % 3)})`; c.beginPath(); c.arc(-BW + 30 + k * 63 % 460, -100 + (k * 97) % 220, 14 + (k * 13) % 20, 0, 7); c.fill(); }   // stains
    // left page: runes and a dragon eye study
    c.strokeStyle = ink + '0.75)'; c.lineWidth = 1.2;
    for (let l = 0; l < 13; l++) { c.beginPath(); let x = -BW + 22; const y = -BH / 2 + 26 + l * 14; c.moveTo(x, y); while (x < -30 - (l % 4) * 18) { x += 6 + ((l * 7 + x) % 5); c.lineTo(x, y + ((x * 3) % 4) - 2); } c.stroke(); }
    c.beginPath(); c.ellipse(-BW / 2, 92, 46, 24, 0, 0, 7); c.stroke(); c.beginPath(); c.ellipse(-BW / 2, 92, 9, 22, 0, 0, 7); c.fillStyle = ink + '0.85)'; c.fill();
    for (let k = 0; k < 10; k++) { const a = k / 10 * PI * 2; c.beginPath(); c.moveTo(-BW / 2 + Math.cos(a) * 50, 92 + Math.sin(a) * 27); c.lineTo(-BW / 2 + Math.cos(a) * 60, 92 + Math.sin(a) * 33); c.stroke(); }
    // right page: the last page, the drawing appears stroke by stroke
    const cx = BW / 2, cy = 18, wall = at(o.wallAt ?? o.t0 + 1.4), trees = at(o.treesAt ?? o.t0 + 0.6), us = at(o.usAt ?? o.t0 + 3), drg = at(o.dragonAt ?? o.t0 + 4);
    c.save(); c.globalAlpha = trees;
    for (let k = 0; k < 70; k++) { const a = (k * 2.399) % (PI * 2), r = 92 + (k * 37) % 40, x = cx + Math.cos(a) * r * 1.0, y = cy + Math.sin(a) * r * 0.62; if (x < 12 || x > BW - 10 || y < -BH / 2 + 60 || y > BH / 2 - 14) continue;
      c.beginPath(); c.moveTo(x - 5, y + 4); c.lineTo(x, y - 8); c.lineTo(x + 5, y + 4); c.closePath(); c.strokeStyle = ink + '0.8)'; c.lineWidth = 1; c.stroke(); }
    c.restore();
    if (wall > 0) { c.strokeStyle = ink + '0.95)'; c.lineWidth = 3; c.beginPath(); c.ellipse(cx, cy, 70, 44, 0, -PI / 2, -PI / 2 + wall * 2 * PI); c.stroke();
      c.lineWidth = 1.2; for (let k = 0; k < 8; k++) { if (k / 8 > wall) break; const a = -PI / 2 + k / 8 * 2 * PI; c.strokeRect(cx + Math.cos(a) * 70 - 3, cy + Math.sin(a) * 44 - 5, 6, 8); }
      c.globalAlpha = clamp(wall * 2 - 1); for (let k = 0; k < 26; k++) { const a = k * 2.4, r = 10 + (k * 23) % 52; c.strokeRect(cx + Math.cos(a) * r - 2.5, cy + Math.sin(a) * r * 0.6 - 2, 5, 4); }
      c.beginPath(); c.moveTo(cx + 16, cy - 44); c.bezierCurveTo(cx + 4, cy - 10, cx + 26, cy + 10, cx + 12, cy + 44); c.lineWidth = 2; c.stroke(); c.globalAlpha = 1; }
    if (drg > 0) { c.save(); c.globalAlpha = drg; c.fillStyle = ink + '0.92)'; const dy = -BH / 2 + 50, s = 0.9;      // the dragon over the drawing
      c.beginPath(); c.moveTo(cx, dy + 10); c.lineTo(cx - 70 * s, dy - 14); c.lineTo(cx - 44 * s, dy + 6); c.lineTo(cx - 60 * s, dy + 8); c.lineTo(cx - 20 * s, dy + 14);
      c.lineTo(cx + 20 * s, dy + 14); c.lineTo(cx + 60 * s, dy + 8); c.lineTo(cx + 44 * s, dy + 6); c.lineTo(cx + 70 * s, dy - 14); c.closePath(); c.fill();
      c.beginPath(); c.ellipse(cx, dy + 18, 8, 14, 0, 0, 7); c.fill(); c.beginPath(); c.moveTo(cx - 4, dy + 30); c.lineTo(cx, dy + 42); c.lineTo(cx + 4, dy + 30); c.fill(); c.restore(); }
    if (us > 0) { c.save(); c.strokeStyle = `rgba(170,20,15,${0.9 * us})`; c.lineWidth = 3.4; c.beginPath(); c.ellipse(cx, cy, 92, 62, -0.08, 0, us * 2 * PI); c.stroke(); c.restore(); }
    const fold = c.createLinearGradient(-18, 0, 18, 0); fold.addColorStop(0, 'rgba(0,0,0,0)'); fold.addColorStop(0.5, 'rgba(60,35,15,0.45)'); fold.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = fold; c.fillRect(-18, -BH / 2, 36, BH);
    // pages flipping before the last one
    const fe = o.flipEnd ?? o.t0 + 0.9, fs_ = o.t0 + 0.15;
    if (t < fe) { const n = 4, u = clamp((t - fs_) / (fe - fs_)) * n, k = Math.floor(u), f = u - k; if (k < n) { const w = BW * Math.cos(f * PI);
      c.fillStyle = f < 0.5 ? '#e6d6b0' : '#d8c494'; c.fillRect(Math.min(0, w), -BH / 2, Math.abs(w), BH); c.strokeStyle = 'rgba(80,50,20,0.5)'; c.lineWidth = 1; c.strokeRect(Math.min(0, w), -BH / 2, Math.abs(w), BH);
      if (f < 0.5) { c.fillStyle = 'rgba(0,0,0,0.25)'; c.fillRect(Math.min(0, w) - 4, -BH / 2, 4, BH); } } }
  } else if (o.type === 'tornpage') {                          // the last page, torn out of the dwarves' book (Day 14): ragged left edge, our village circled in red, the dragon above
    const PW = 250, PH = 330, ink = 'rgba(52,34,20,', ap = clamp((t - o.t0) / 0.22), us = clamp((t - (o.usAt ?? o.t0 + 0.8)) / 0.8), sh = t - o.t0 < 0.35 ? Math.sin((t - o.t0) * 60) * 5 * (1 - (t - o.t0) / 0.35) : 0;
    c.save(); c.translate(sh, 0); c.rotate(-0.07 + 0.015 * Math.sin(t * 1.4)); c.scale(0.7 + 0.3 * ap, 0.7 + 0.3 * ap); c.globalAlpha = ap;
    c.shadowColor = 'rgba(255,200,110,0.85)'; c.shadowBlur = 46;
    c.beginPath(); c.moveTo(-PW / 2 + 8, -PH / 2);
    c.lineTo(PW / 2, -PH / 2 + 4); c.lineTo(PW / 2 - 3, PH / 2 - 2); c.lineTo(-PW / 2 + 12, PH / 2);
    for (let k = 0; k <= 22; k++) { const y = PH / 2 - k / 22 * PH; c.lineTo(-PW / 2 + (k % 2 ? 14 : 2) + ((k * 37) % 9), y); }
    c.closePath(); const g = c.createLinearGradient(-PW / 2, 0, PW / 2, 0); g.addColorStop(0, '#d2bd8e'); g.addColorStop(0.2, '#eadcb8'); g.addColorStop(1, '#d9c597'); c.fillStyle = g; c.fill();
    c.shadowBlur = 0; c.strokeStyle = 'rgba(90,60,25,0.8)'; c.lineWidth = 1.5; c.stroke();
    for (let k = 0; k < 6; k++) { c.fillStyle = `rgba(120,80,40,${0.07 + 0.05 * (k % 3)})`; c.beginPath(); c.arc(-PW / 2 + 40 + (k * 71) % 180, -110 + (k * 97) % 240, 14 + (k * 13) % 20, 0, 7); c.fill(); }
    const cx = 6, cy = 40;
    for (let k = 0; k < 80; k++) { const a = (k * 2.399) % (PI * 2), r = 96 + (k * 37) % 42, x = cx + Math.cos(a) * r, y = cy + Math.sin(a) * r * 0.66; if (x < -PW / 2 + 26 || x > PW / 2 - 12 || y < -PH / 2 + 86 || y > PH / 2 - 14) continue;
      c.beginPath(); c.moveTo(x - 5, y + 4); c.lineTo(x, y - 8); c.lineTo(x + 5, y + 4); c.closePath(); c.strokeStyle = ink + '0.8)'; c.lineWidth = 1; c.stroke(); }
    c.strokeStyle = ink + '0.95)'; c.lineWidth = 3; c.beginPath(); c.ellipse(cx, cy, 72, 46, 0, 0, 2 * PI); c.stroke();
    c.lineWidth = 1.2; for (let k = 0; k < 8; k++) { const a = -PI / 2 + k / 8 * 2 * PI; c.strokeRect(cx + Math.cos(a) * 72 - 3, cy + Math.sin(a) * 46 - 5, 6, 8); }
    for (let k = 0; k < 28; k++) { const a = k * 2.4, r = 10 + (k * 23) % 54; c.strokeRect(cx + Math.cos(a) * r - 2.5, cy + Math.sin(a) * r * 0.6 - 2, 5, 4); }
    c.beginPath(); c.moveTo(cx + 16, cy - 46); c.bezierCurveTo(cx + 4, cy - 10, cx + 26, cy + 10, cx + 12, cy + 46); c.lineWidth = 2; c.stroke();
    c.fillStyle = ink + '0.92)'; const dy = -PH / 2 + 62, sc_ = 1.05;
    c.beginPath(); c.moveTo(cx, dy + 10); c.lineTo(cx - 70 * sc_, dy - 14); c.lineTo(cx - 44 * sc_, dy + 6); c.lineTo(cx - 60 * sc_, dy + 8); c.lineTo(cx - 20 * sc_, dy + 14);
    c.lineTo(cx + 20 * sc_, dy + 14); c.lineTo(cx + 60 * sc_, dy + 8); c.lineTo(cx + 44 * sc_, dy + 6); c.lineTo(cx + 70 * sc_, dy - 14); c.closePath(); c.fill();
    c.beginPath(); c.ellipse(cx, dy + 18, 8, 14, 0, 0, 7); c.fill(); c.beginPath(); c.moveTo(cx - 4, dy + 30); c.lineTo(cx, dy + 42); c.lineTo(cx + 4, dy + 30); c.fill();
    if (us > 0) { c.strokeStyle = 'rgba(170,20,15,0.92)'; c.lineWidth = 3.6; c.beginPath(); c.ellipse(cx, cy, 96, 66, -0.08, 0, us * 2 * PI); c.stroke(); }
    c.restore();
  } else if (o.type === 'keypage') {                           // Day 17: a page of the oldest book about the dragon: her face, and four words (ONE OF THE KEYS); a second figure shows for a moment (clueAt)
    const PW = 270, PH = 360, ink = 'rgba(52,34,20,', ap = clamp((t - o.t0) / 0.3), face = clamp((t - (o.faceAt ?? o.t0 + 0.3)) / 1.4), mk = clamp((t - (o.markAt ?? o.t0 + 1.6)) / 0.5), wd = clamp((t - (o.wordsAt ?? o.t0 + 2.2)) / 1.2);
    c.save(); c.rotate(0.04 + 0.012 * Math.sin(t * 1.2)); c.scale(0.85 + 0.15 * ap, 0.85 + 0.15 * ap); c.globalAlpha = ap;
    c.shadowColor = 'rgba(255,200,110,0.8)'; c.shadowBlur = 44; rr(-PW / 2, -PH / 2, PW, PH, 6);
    const g = c.createLinearGradient(-PW / 2, 0, PW / 2, 0); g.addColorStop(0, '#d2bd8e'); g.addColorStop(0.15, '#eadcb8'); g.addColorStop(1, '#d9c597'); c.fillStyle = g; c.fill();
    c.shadowBlur = 0; c.strokeStyle = 'rgba(90,60,25,0.8)'; c.lineWidth = 1.5; c.stroke();
    for (let k = 0; k < 7; k++) { c.fillStyle = `rgba(120,80,40,${0.07 + 0.05 * (k % 3)})`; c.beginPath(); c.arc(-PW / 2 + 40 + (k * 71) % 200, -130 + (k * 97) % 270, 14 + (k * 13) % 22, 0, 7); c.fill(); }
    c.strokeStyle = ink + '0.55)'; c.lineWidth = 1; for (let l = 0; l < 3; l++) { c.beginPath(); let x = -PW / 2 + 24; const y = -PH / 2 + 22 + l * 11; c.moveTo(x, y); while (x < PW / 2 - 26 - l * 30) { x += 6 + ((l * 7 + x) % 5); c.lineTo(x, y + ((x * 3) % 4) - 2); } c.stroke(); }
    const dy = -PH / 2 + 70, sc_ = 0.75; c.fillStyle = ink + '0.85)';                                                       // the dragon, small, above her
    c.beginPath(); c.moveTo(0, dy + 10); c.lineTo(-70 * sc_, dy - 14); c.lineTo(-44 * sc_, dy + 6); c.lineTo(-60 * sc_, dy + 8); c.lineTo(-20 * sc_, dy + 14); c.lineTo(20 * sc_, dy + 14); c.lineTo(60 * sc_, dy + 8); c.lineTo(44 * sc_, dy + 6); c.lineTo(70 * sc_, dy - 14); c.closePath(); c.fill();
    c.beginPath(); c.ellipse(0, dy + 16, 6, 11, 0, 0, 7); c.fill();
    const fx = 0, fy = 24, seg = (u0, u1) => clamp((face - u0) / (u1 - u0));                                                // her face, stroke by stroke
    c.strokeStyle = ink + '0.92)'; c.lineWidth = 2.2; c.lineCap = 'round';
    if (seg(0, 0.3) > 0) { c.beginPath(); c.ellipse(fx, fy, 34, 44, 0, -PI / 2, -PI / 2 + seg(0, 0.3) * 2 * PI); c.stroke(); }
    if (seg(0.25, 0.6) > 0) { const u = seg(0.25, 0.6); c.lineWidth = 1.5; for (const sd of [-1, 1]) { c.beginPath(); c.moveTo(fx + sd * 6, fy - 46); c.bezierCurveTo(fx + sd * 50, fy - 50, fx + sd * 50 * u, fy + 20 * u, fx + sd * (44 + 6 * u), fy + 90 * u); c.stroke(); c.beginPath(); c.moveTo(fx + sd * 18, fy - 42); c.bezierCurveTo(fx + sd * 44, fy - 30, fx + sd * 40, fy + 30 * u, fx + sd * 36, fy + 80 * u); c.stroke(); } }
    if (seg(0.55, 0.85) > 0) { c.globalAlpha = ap * seg(0.55, 0.85); c.lineWidth = 1.6; for (const sd of [-1, 1]) { c.beginPath(); c.arc(fx + sd * 13, fy - 2, 7, 0.25 * PI, 0.75 * PI); c.stroke(); c.beginPath(); c.moveTo(fx + sd * 7, fy - 12); c.quadraticCurveTo(fx + sd * 13, fy - 15, fx + sd * 19, fy - 12); c.stroke(); }
      c.beginPath(); c.moveTo(fx, fy + 2); c.lineTo(fx - 3, fy + 14); c.lineTo(fx + 2, fy + 15); c.stroke(); c.beginPath(); c.moveTo(fx - 8, fy + 25); c.quadraticCurveTo(fx, fy + 29, fx + 8, fy + 25); c.stroke(); c.globalAlpha = ap; }
    if (seg(0.8, 1) > 0) { c.globalAlpha = ap * seg(0.8, 1); c.beginPath(); c.moveTo(fx - 34, fy + 40); c.quadraticCurveTo(fx - 50, fy + 70, fx - 70, fy + 90); c.moveTo(fx + 34, fy + 40); c.quadraticCurveTo(fx + 50, fy + 70, fx + 70, fy + 90); c.stroke(); c.globalAlpha = ap; }
    if (mk > 0) { const m = [fx, fy - 26]; c.save(); c.shadowColor = 'rgba(255,210,90,1)'; c.shadowBlur = 18 * mk; c.fillStyle = `rgba(220,160,30,${mk})`; c.beginPath(); c.moveTo(m[0], m[1] - 6); c.lineTo(m[0] + 4, m[1]); c.lineTo(m[0], m[1] + 6); c.lineTo(m[0] - 4, m[1]); c.closePath(); c.fill(); c.restore(); }
    if (o.clueAt != null && t > o.clueAt && t < o.clueAt + 0.5) { const a = Math.sin((t - o.clueAt) / 0.5 * PI) * 0.55; c.save(); c.globalAlpha = ap * a; c.fillStyle = ink + '1)';           // the hidden clue: another figure, at the corner of the page
      const cx = PW / 2 - 40, cy = PH / 2 - 92; c.beginPath(); c.arc(cx, cy - 18, 6, 0, 7); c.fill(); c.beginPath(); c.moveTo(cx - 9, cy - 10); c.lineTo(cx + 9, cy - 10); c.lineTo(cx + 7, cy + 16); c.lineTo(cx - 7, cy + 16); c.closePath(); c.fill();
      c.strokeStyle = ink + '1)'; c.lineWidth = 2; c.beginPath(); c.moveTo(cx + 11, cy + 14); c.lineTo(cx + 11, cy - 30); c.stroke(); c.beginPath(); c.moveTo(cx + 6, cy - 6); c.lineTo(cx + 16, cy - 6); c.stroke(); c.restore(); }
    if (wd > 0) { const txt = 'ONE OF THE KEYS', n = Math.ceil(wd * txt.length); c.save(); font(26); c.textAlign = 'center'; c.fillStyle = 'rgba(150,24,16,0.95)'; c.fillText(txt.slice(0, n), 0, PH / 2 - 34); c.restore(); }
    c.restore();
  } else if (o.type === 'endcard') {                            // INFINITE WOOD / DAY 6 / FOLLOW FOR DAY 6
    font(40); const wd = o.word || 'WOOD', w1 = c.measureText('INFINITE ').width, w2 = c.measureText(wd).width, x0 = -(w1 + w2) / 2;
    otext('INFINITE', x0, -78, 40, YEL, INK, 6, 'left'); otext(wd, x0 + w1, -78, 40, '#fff', INK, 6, 'left');
    otext(o.text || 'DAY 6', 0, 40, 112, RED, INK, 12);
    rr(-120, 70, 240, 30, 15); c.fillStyle = RED; c.fill(); c.strokeStyle = INK; c.lineWidth = 2; c.stroke(); otext(o.pill || 'FOLLOW FOR DAY 6', 0, 91, 15, '#fff', INK, 0);
  } else if (o.type === 'evo') {                                // Infinite Dungeon: ZERO EVOLVES · every 1,000 new followers · two forms, you pick one
    const w = 344, h = 156, G2 = '#8fd45a'; rr(-w / 2, -h / 2, w, h, 16); c.fillStyle = 'rgba(10,16,10,0.9)'; c.fill(); c.strokeStyle = G2; c.lineWidth = 3; c.stroke();
    otext(o.head || 'NEXT EVOLUTION', 0, -h / 2 + 26, 15, '#fff', INK, 0);
    const st = o.at1 != null ? age - o.at1 : -1, sk = st >= 0 ? 1 + 0.5 * Math.exp(-st / 0.09) : 0; if (st >= 0) { c.save(); c.translate(0, -h / 2 + 62); c.scale(sk, sk); otext(o.stamp || 'ZERO EVOLVES', 0, 12, 36, G2, INK, 7); c.restore(); }
    else otext(o.sub || 'EVERY 1,000 NEW FOLLOWERS', 0, -h / 2 + 70, 26, YEL, INK, 6);
    const bw = 250, by = -h / 2 + 90; rr(-bw / 2, by, bw, 13, 6.5); c.fillStyle = 'rgba(0,0,0,0.8)'; c.fill(); c.strokeStyle = G2; c.lineWidth = 1.6; c.stroke(); if (o.frac) { rr(-bw / 2 + 2, by + 2, Math.max(9, (bw - 4) * o.frac * eout(clamp(age / 0.9))), 9, 4.5); c.fillStyle = G2; c.fill(); } const ps = 0.5 + 0.5 * Math.sin(age * 5); rr(-bw / 2 + 2, by + 2, 9, 9, 4.5); c.fillStyle = `rgba(143,212,90,${0.5 + 0.5 * ps})`; c.fill();
    otext(o.count || '0 / 1,000', 0, by + 32, 15, '#fff', INK, 3);
    for (const [k, dx] of [[0, -62], [1, 62]]) { const a2 = o.at2 != null ? clamp((age - o.at2 - 0.12 * k) / 0.22) : 0; if (a2 <= 0) continue; c.save(); c.translate(dx, h / 2 + 34); c.scale(0.6 + 0.4 * back(a2), 0.6 + 0.4 * back(a2)); c.globalAlpha *= a2; rr(-46, -30, 92, 60, 10); c.fillStyle = 'rgba(10,16,10,0.92)'; c.fill(); c.strokeStyle = k ? '#b48cff' : '#ff8a5a'; c.lineWidth = 2.5; c.stroke(); otext('?', 0, 14, 42, k ? '#b48cff' : '#ff8a5a', INK, 5); otext(k ? 'FORM B' : 'FORM A', 0, -36, 9, '#fff', INK, 3, 'center', 'Inter', 800); c.restore(); }
    if (o.at3 != null && age >= o.at3) { const a3 = clamp((age - o.at3) / 0.2); c.save(); c.globalAlpha *= a3; c.translate(0, h / 2 + 34); c.scale(0.7 + 0.3 * back(a3), 0.7 + 0.3 * back(a3)); rr(-24, -13, 48, 26, 13); c.fillStyle = RED; c.fill(); c.strokeStyle = INK; c.lineWidth = 2; c.stroke(); otext('OR', 0, 7, 16, '#fff', INK, 0); c.restore();
      c.save(); c.globalAlpha *= a3; rr(-70, h / 2 + 74, 140, 26, 13); c.fillStyle = YEL; c.fill(); c.strokeStyle = INK; c.lineWidth = 2; c.stroke(); otext(o.pill || 'YOU PICK ONE', 0, h / 2 + 93, 15, INK, INK, 0); c.restore(); }
  } else if (o.type === 'count') {                              // a big number that counts up (Day 2 of the dungeon: 22,990 COINS)
    const d = o.dur ?? 1.2, f0 = o.from ?? 0, v = Math.round(f0 + ((o.n ?? 0) - f0) * eout(clamp(age / d))), s2 = v.toLocaleString('en-US') + (o.suffix || ''), pk = age >= d ? 1 + 0.14 * Math.exp(-(age - d) / 0.1) : 1;
    c.save(); c.scale(pk, pk); otext(s2, 0, 0, o.size || 70, o.color || YEL, INK, 9); c.restore(); if (o.sub) otext(o.sub, 0, 34, 22, '#fff', INK, 5);
  } else if (o.type === 'herobox') {                            // Infinite Dungeon: the countdown of the Legendary Hero, big
    const flip = o.flipAt != null ? age - o.flipAt : -1, n = flip >= 0 ? (o.to ?? 99) : (o.from ?? 100), s2 = String(n), w = 96 + 58 * s2.length, h = 168, pk = flip >= 0 ? 1 + 0.16 * Math.exp(-flip / 0.12) : 1;
    c.scale(pk, pk); c.shadowColor = 'rgba(239,90,74,0.8)'; c.shadowBlur = 26; rr(-w / 2, -h / 2, w, h, 16); c.fillStyle = 'rgba(24,6,6,0.9)'; c.fill(); c.shadowBlur = 0; c.strokeStyle = RED; c.lineWidth = 4; c.stroke();
    otext(flip >= 0 ? (o.label || 'THE LEGENDARY HERO') : (o.label0 || 'HE ARRIVES ON DAY'), 0, -h / 2 + 28, 17, RED, INK, 0, 'center', 'Inter', 800);
    s2.split('').forEach((d, i) => seg7(+d, -(s2.length * 58 - 16) / 2 + i * 58, -h / 2 + 46, 42, 72, RED));
    otext(flip >= 0 ? (o.unit || 'DAYS LEFT') : (o.unit0 || 'OF THE DUNGEON'), 0, h / 2 - 14, 17, RED, INK, 0, 'center', 'Inter', 800);
  } else if (o.type === 'slam') {                               // Day 23: a title that slams in (l1 small, l2 huge), tilted
    const e2 = 1 + 1.6 * Math.exp(-age / 0.07), sh = age < 0.3 ? Math.sin(age * 90) * 5 * (1 - age / 0.3) : 0; c.translate(sh, 0); c.rotate(o.rot ?? -0.05); c.scale(e2, e2);
    if (o.l1) { font(26); const w1 = c.measureText(o.l1).width + 30; rr(-w1 / 2, -86, w1, 36, 6); c.fillStyle = o.col1 || YEL; c.fill(); c.strokeStyle = INK; c.lineWidth = 3; c.stroke(); otext(o.l1, 0, -59, 26, INK, INK, 0); }
    otext(o.l2 || '', 0, 28, o.size || 92, o.col2 || '#fff', INK, 14); if (o.l3) otext(o.l3, 0, 66, 24, o.col3 || RED, INK, 6);
  } else if (o.type === 'label') {                              // small screen label (e.g. "GOBLINS 127")
    font(12); const w = c.measureText(o.text).width + 22; rr(-w / 2, -11, w, 22, 6); c.fillStyle = o.bg || 'rgba(70,10,10,0.9)'; c.fill(); c.strokeStyle = o.border || RED; c.lineWidth = 1.2; c.stroke();
    otext(o.text, 0, 5, 12, '#fff', INK, 0);
  }
  c.restore();
}

window.OV = {
  // draws on the world canvas, after IW.frame()
  draw(ctx, ov, t) {
    c = ctx; c.save(); c.setTransform(2, 0, 0, 2, 0, 0); c.globalCompositeOperation = 'source-over';
    // cinematic vignette + slight darkening (the episodes average ~55/255 brightness)
    const g = c.createRadialGradient(W / 2, H * 0.48, H * 0.25, W / 2, H / 2, H * 0.75); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${ov.vignette ?? 0.55})`); c.fillStyle = g; c.fillRect(0, 0, W, H);
    if (ov.hud) hud(ov.hud, t);
    for (const k of ov.cards || []) card(k, t);
    if (ov.title) title(ov.title, t);
    if (ov.caption) (ov.caption.kinetic ? captionK : caption)(ov.caption, t);
    if (ov.flash) { c.fillStyle = `rgba(255,255,255,${clamp(ov.flash)})`; c.fillRect(0, 0, W, H); }
    if (ov.fade) { c.fillStyle = `rgba(0,0,0,${clamp(ov.fade)})`; c.fillRect(0, 0, W, H); }
    c.restore();
  },
};
})();
