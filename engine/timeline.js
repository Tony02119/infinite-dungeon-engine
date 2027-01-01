/* Infinite Wood · episode timeline -> per-frame state (rebuilt 2 Nov 2026).
   An episode is a JSON file (see episodes/<name>/episode.json and README). This module turns it into the
   state that the page renders: world camera, night, crowds, effects, labels and screen overlays.
   Everything is a pure function of t, so any frame can be rendered alone (parallel render, stills). */
'use strict';
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, u) => a + (b - a) * u;
const ease = u => { u = clamp(u); return u * u * (3 - 2 * u); };
const EASE = { linear: u => clamp(u), smooth: ease, out: u => 1 - Math.pow(1 - clamp(u), 3), in: u => Math.pow(clamp(u), 3),
  expo: u => { u = clamp(u); return u >= 1 ? 1 : 1 - Math.pow(2, -10 * u); }, back: u => { u = clamp(u); const c = 1.4; return 1 + (c + 1) * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2); },
  inout: u => { u = clamp(u); return u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2; }, sine: u => 0.5 - 0.5 * Math.cos(Math.PI * clamp(u)) };

// keys: [[t, value or {obj}], ...]  -> interpolated value (numbers and flat objects of numbers)
function keyed(keys, t, how = 'smooth') {
  if (!Array.isArray(keys)) return keys;
  if (!keys.length) return undefined;
  if (t <= keys[0][0]) return keys[0][1];
  for (let i = 0; i < keys.length - 1; i++) {
    const [t0, a] = keys[i], [t1, b, e] = keys[i + 1];
    if (t <= t1) {
      const u = (EASE[e || how] || ease)((t - t0) / Math.max(1e-6, t1 - t0));
      if (typeof a === 'number') return lerp(a, b, u);
      if (typeof a === 'object' && !Array.isArray(a)) { const o = {}; for (const k in b) o[k] = typeof a[k] === 'number' && typeof b[k] === 'number' ? lerp(a[k], b[k], u) : (u < 0.5 ? a[k] ?? b[k] : b[k]); for (const k in a) if (!(k in o)) o[k] = a[k]; return o; }
      return u < 1 ? a : b;
    }
  }
  return keys[keys.length - 1][1];
}
const active = (list, t) => (list || []).filter(x => t >= x.t0 && t < (x.t1 ?? 1e9));
// HUD clock: story minutes mapped linearly between keys, e.g. [[0, "4:20 AM"], [120, "10:53 PM"]]
function clockAt(keys, t) {
  const toMin = s => { const m = s.match(/(\d+):(\d+)\s*(AM|PM)/i); let h = +m[1] % 12; if (/PM/i.test(m[3])) h += 12; return h * 60 + +m[2]; };
  const mins = keyed(keys.map(([kt, s]) => [kt, toMin(s)]), t, 'linear');
  const m = Math.floor(mins) % 1440, h24 = Math.floor(m / 60), h12 = h24 % 12 || 12;
  return { clock: `${h12}:${String(m % 60).padStart(2, '0')}`, ampm: h24 < 12 ? 'AM' : 'PM' };
}

// camera keys [t, x, y, z, ease]. With shot.logz the zoom is interpolated in log space and the position so that the target slides on a
// straight screen path while the zoom changes (no swing on big dollies, e.g. from a whole city to one room)
function camAt(shot, lt) {
  const K = shot.cam; if (!shot.logz) return keyed(K.map(([kt, x, y, z, e]) => [kt, { x, y, z }, e]), lt);
  if (lt <= K[0][0]) return { x: K[0][1], y: K[0][2], z: K[0][3] };
  for (let i = 0; i < K.length - 1; i++) { const [t0, x0, y0, z0] = K[i], [t1, x1, y1, z1, e] = K[i + 1];
    if (lt <= t1) { const u = (EASE[e || 'smooth'] || ease)((lt - t0) / Math.max(1e-6, t1 - t0)), z = Math.exp(lerp(Math.log(z0), Math.log(z1), u)), f = z1 >= z0 ? 1 - (1 - u) * z0 / z : u * z1 / z;
      return { x: x0 + (x1 - x0) * f, y: y0 + (y1 - y0) * f, z }; } }
  const L = K[K.length - 1]; return { x: L[1], y: L[2], z: L[3] };
}
function stateAt(ep, t) {
  const shot = active(ep.shots, t)[0] || ep.shots[ep.shots.length - 1];
  const lt = t - shot.t0, d = (shot.t1 ?? ep.duration) - shot.t0;
  // camera: keys in local shot time, plus slow push and drift so no shot is ever static
  let cam = camAt(shot, lt);
  const push = 1 + (shot.push ?? 0.035) * ease(lt / d), px = shot.px ? 1 / Math.max(1e-6, cam.z) : 1, dr = (shot.drift ?? 6) * px;      // shot.px: drift and shakes in screen pixels
  cam = { x: cam.x + dr * Math.sin(t * 0.37 + shot.t0), y: cam.y + dr * 0.6 * Math.cos(t * 0.29 + shot.t0), z: cam.z * push };
  if (shot.shake) { const s = shot.shake * px * Math.exp(-lt / 0.25); cam.x += s * Math.sin(t * 61); cam.y += s * Math.cos(t * 47); }
  for (const [st0, amp] of shot.shakes || []) if (lt >= st0) { const s = amp * px * Math.exp(-(lt - st0) / 0.22); cam.x += s * Math.sin(t * 61); cam.y += s * Math.cos(t * 47); }
  const st = {
    t, cam, night: keyed(shot.night ?? ep.night ?? 0, lt), roll: keyed(shot.roll ?? 0, lt),
    show: Object.assign({}, ep.show || {}, shot.show || {}), windows: shot.windows ?? ep.windows,
    crowds: (shot.crowds || []).map(cr => Object.assign({}, cr, cr.keys ? keyed(cr.keys, lt) : {}, { keys: undefined })).filter(cr => cr.n > 0),
    fx: [], labels: [],
  };
  // free state for the world renderer (Day 5+): ep.set gives defaults, shot.set overrides; values or [[t, v], ...] keys in shot time
  const set = Object.assign({}, ep.set || {}, shot.set || {});
  for (const k in set) { const v = set[k]; st[k] = Array.isArray(v) && Array.isArray(v[0]) ? keyed(v, lt) : v; }
  for (const f of shot.fx || []) {                       // bolts / bursts with their own local timing
    if (f.type === 'volley') { for (let i = 0; i < f.count; i++) { const s0 = f.t0 + i * f.every, u = (lt - s0) / (f.dur || 0.5); if (u >= 0 && u <= 1) { const k = i * 7.13; st.fx.push({ type: 'bolt', x0: f.from[0] + 120 * Math.sin(k), y0: f.from[1] + 40 * Math.cos(k * 1.3), x1: f.to[0] + 50 * Math.sin(k * 2.1), y1: f.to[1] + 30 * Math.cos(k * 1.7), u }); } } }
    else { const u = (lt - f.t0) / (f.dur || 0.6); if (u >= 0 && u <= 1) st.fx.push(Object.assign({}, f, { u })); }
  }
  for (const L of shot.labels || []) if (lt >= (L.t0 ?? 0) && lt < (L.t1 ?? 1e9)) st.labels.push(Object.assign({}, L, { a: clamp((lt - (L.t0 ?? 0)) / 0.15), x: L.x1 != null ? lerp(L.x, L.x1, lt / d) : L.x, y: L.y1 != null ? lerp(L.y, L.y1, lt / d) : L.y }));
  // ---------------- overlays
  const ov = { vignette: ep.vignette ?? 0.55, cards: [] };
  if (ep.hud && t >= (ep.hud.from ?? 0) && t < (ep.hud.to ?? 1e9) && !shot.noHud) {
    const H = ep.hud, ck = clockAt(H.clock, t);
    ov.hud = { day: H.day, ...ck, villagers: keyed(H.villagers, t, 'linear'), houses: keyed(H.houses, t, 'linear'), dragon: keyed(H.dragon, t, 'linear'), rules: keyed(H.rules, t, 'linear'),
      alpha: clamp((t - (H.from ?? 0)) / 0.25), dungeon: H.dungeon, sea: H.sea, place: H.place, boxLabel: H.boxLabel, evoName: Array.isArray(H.evoName) ? H.evoName.filter(q => t >= q[0]).pop()[1] : H.evoName, evoMax: H.evoMax, evoUnit: H.evoUnit, builds: H.builds, labels: H.labels, evo: H.evo != null ? keyed(H.evo, t, 'linear') : 0 };
    if (H.boxWord) ov.hud.dragon = H.boxWord;                                                                    // Day 23: a word in the box instead of the days
    const pulse = (H.dragonPulse || []).filter(p => t >= p).pop(); if (pulse != null) ov.hud.dragonPulse = t - pulse;
    const dl = (H.deltas || []).find(x => t >= x.t0 && t < x.t0 + 1.2); if (dl) ov.hud.delta = { text: dl.text, color: dl.color, at: dl.at, u: (t - dl.t0) / 1.2 };
  }
  if (ep.title && t < (ep.title.out ?? 1.4) + 0.2) ov.title = ep.title;
  const cap = active(ep.captions, t).pop(); if (cap) ov.caption = { text: cap.text, t0: cap.t0, t1: cap.t1, y: cap.y, size: cap.size, kinetic: !!ep.kinetic, col: cap.col, who: cap.who };
  for (const k of active(ep.cards, t)) ov.cards.push(Object.assign({}, k, { out: k.t1 != null ? k.t1 - 0.18 : undefined }));
  const fl = (ep.flashes || []).map(f => Array.isArray(f) ? f : [f, 0.85]).filter(([f]) => t >= f && t < f + 0.09).map(([f, k]) => (1 - (t - f) / 0.09) * k); if (fl.length) ov.flash = Math.max(...fl);
  if (ep.fadeIn && t < ep.fadeIn) ov.fade = 1 - t / ep.fadeIn;
  if (ep.fadeOut && t > ep.duration - ep.fadeOut) ov.fade = (t - (ep.duration - ep.fadeOut)) / ep.fadeOut;
  st.ov = ov;
  return st;
}

// checks from the series grammar: shot length, wide shot before 6 s, spectacle position, total duration
function check(ep) {
  const L = ep.shots.map(s => (s.t1 ?? ep.duration) - s.t0), out = [];
  const mean = L.reduce((a, b) => a + b, 0) / L.length;
  out.push(`shots: ${L.length} · mean ${mean.toFixed(2)} s · max ${Math.max(...L).toFixed(2)} s · min ${Math.min(...L).toFixed(2)} s`);
  for (let i = 1; i < ep.shots.length; i++) if (Math.abs(ep.shots[i].t0 - (ep.shots[i - 1].t1 ?? ep.shots[i].t0)) > 1e-6) out.push(`! gap/overlap before shot ${i}`);
  const wide = ep.shots.find(s => s.wide); out.push(wide ? `wide shot at ${wide.t0.toFixed(2)} s ${wide.t0 < 6 ? 'OK' : '! after 6 s'}` : '! no shot marked wide');
  const sp = ep.shots.find(s => s.spectacle); if (sp) out.push(`spectacle at ${(100 * sp.t0 / ep.duration).toFixed(0)}% of the episode`);
  for (const c of ep.captions || []) { const n = c.text.replace(/[*!]/g, ' ').trim().split(/\s+/).length; if (n > 6) out.push(`! long caption (${n} words) at ${c.t0}: ${c.text}`); }
  out.push(`duration ${ep.duration} s`);
  return out;
}
module.exports = { stateAt, check, keyed, clockAt };
