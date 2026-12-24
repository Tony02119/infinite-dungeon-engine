// =================================================================== INFINITE DUNGEON · Day 8 (2 Dec 2026): Zero becomes the GOBLIN SHAMAN; two knights in full armor
// Vote of Day 7: Instagram @tonijosha (128 likes) picks the shaman (TikTok ED, 10 likes, wanted the hobgoblin).
// ST keys · Zero: zsham (0..1 robe, hood, bone ornament; he grows 15 %) zstaff (0..1 the bone staff) zeyeV (0..1 violet eyes) zcast (0..1 the staff points forward)
//   the change: zTr (0..1: light gathers in a spiral, at 0.5 a burst) zPuf (0..1 a puff of violet shadow where he stands: he steps out of the dark)
//   knights: n1U / n1P (heroes' way, or a point) n1f n1A n1Run n1Atk n1Fear n1Down (0..1 he falls) n1Hit (0..1 the spell hits him) · same with n2
//   sparks (the swords bounce off the steel): sp1 (0..1) sp1P [x, y, z] · sp2 sp2P · spells: zs1 (0..1 the bolt flies from the orb) zs1T [x, y, z] zsB1 (0..1 the burst) · zs2 zs2T zsB2
function dgKnightN(i, zone, t, clipS, lclip, inZ, out) {
  const n = 'n' + i; if (ST[n + 'U'] == null && ST[n + 'P'] == null) return; if (sv(n + 'A', 1) <= 0.01) return;
  const q = ST[n + 'U'] != null ? dgPathAt(sv(n + 'U', 0)) : { P: ST[n + 'P'], f: 1 }, P = q.P; if (!inZ(P)) return;
  const vis = zone === 'tun' ? dgSpVis(P) : 1, dn = clamp(sv(n + 'Down', 0)), hit = clamp(sv(n + 'Hit', 0)), f = ST[n + 'f'] != null ? sv(n + 'f', 1) : q.f;
  out.push({ k: P[0] + P[1] + 0.2 * i, fn: () => { const p = ip(P[0], P[1], P[2]); ctx.save(); if (dn > 0.01) { ctx.translate(p[0], p[1]); ctx.rotate(-1.4 * eo3(dn) * f); ctx.translate(-p[0], -p[1]); }
    dgHero('knight', P, { t: t + i * 0.7, f, run: sv(n + 'Run', 0), ph: sv(n + 'U', t * 2) * 4.4 + i, a: sv(n + 'A', 1) * vis, fear: sv(n + 'Fear', 0), atk: sv(n + 'Atk', 0), glint: 0.6, pal: 0, clip: clipS, lclip }); ctx.restore();
    if (hit > 0.01) dgEmitC(clipS, () => { const c = ip(P[0], P[1], P[2] + 1.0), w = Math.sin(clamp(hit) * PI); glow16(c, IS * 1.8, '170,110,255', 0.8 * w); glow16(c, IS * 1.0, '150,255,170', 0.7 * w);
      for (let j = 0; j < 10; j++) { const u = (hit * 1.4 + hash(j, 9301) * 0.3) % 1, an = hash(j, 9302) * 6.3, r = IS * (0.3 + 1.2 * u); ctx.beginPath(); ctx.arc(c[0] + Math.cos(an) * r, c[1] + Math.sin(an) * r * 0.8 - IS * 0.6 * u, Math.max(0.8, IS * 0.06 * (1 - u)), 0, 7); ctx.fillStyle = `rgba(200,170,255,${w})`; ctx.fill(); } }); } });
}
function dgActorsS(zone, t, clipS, lclip) {
  const out = [], inZ = P => dgZoneOf(P) === zone && (zone !== 'tun' || dgSpVis(P) > 0.3);
  dgKnightN(1, zone, t, clipS, lclip, inZ, out); dgKnightN(2, zone, t, clipS, lclip, inZ, out);
  for (const i of [1, 2]) { const u = clamp(sv('sp' + i, 0)), P = ST['sp' + i + 'P']; if (u <= 0.01 || u >= 0.999 || !P || !inZ(P)) continue;            // the swords bounce off the steel: sparks
    out.push({ k: 99, fn: () => dgEmitC(lclip, () => { const c = ip(P[0], P[1], P[2]), w = 1 - u; ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow16(c, IS * (0.6 + 1.4 * u), '255,240,190', 0.9 * w);
      for (let j = 0; j < 14; j++) { const an = hash(j + i * 31, 9311) * 6.3, sp = 0.6 + 0.8 * hash(j + i * 31, 9312), r = IS * (0.2 + 1.6 * u * sp), x = c[0] + Math.cos(an) * r, y = c[1] + Math.sin(an) * r * 0.7 + IS * 0.9 * u * u; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - Math.cos(an) * IS * 0.18, y - Math.sin(an) * IS * 0.13); ctx.strokeStyle = `rgba(255,${220 + 30 * hash(j, 9313) | 0},150,${w})`; ctx.lineWidth = Math.max(0.8, IS * 0.035); ctx.stroke(); }
      ctx.restore(); }) }); dgLight(ip(P[0], P[1], P[2]), IS * 4, [255, 230, 180], 0.7 * (1 - u), lclip); }
  for (const i of [1, 2]) { const u = clamp(sv('zs' + i, 0)), b = clamp(sv('zsB' + i, 0)), T = ST['zs' + i + 'T']; if ((u <= 0.01 && b <= 0.01) || !T || !inZ(T)) continue;   // Zero's spells: a ball of green and violet fire
    out.push({ k: 99, fn: () => dgEmitC(lclip, () => { const B = ip(T[0], T[1], T[2]), S = ST.__zOrb || [B[0] + IS * 4, B[1] - IS * 2], e = eo3(u), x = lerp(S[0], B[0], e), y = lerp(S[1], B[1], e) - Math.sin(e * PI) * IS * 0.8; ctx.save(); ctx.globalCompositeOperation = 'lighter';
      if (u > 0.01 && u < 0.999) { for (let j = 0; j < 8; j++) { const v = Math.max(0, e - j * 0.03), tx = lerp(S[0], B[0], v), ty = lerp(S[1], B[1], v) - Math.sin(v * PI) * IS * 0.8; glow16([tx, ty], IS * (0.5 - j * 0.04), j % 2 ? '170,110,255' : '140,255,160', 0.5 * (1 - j / 8)); }
        glow16([x, y], IS * 0.9, '160,255,170', 0.95); glow16([x, y], IS * 1.6, '150,100,255', 0.6); ctx.beginPath(); ctx.arc(x, y, IS * 0.18, 0, 7); ctx.fillStyle = '#f4ffe8'; ctx.fill(); }
      if (b > 0.01) { const w = 1 - b; glow16(B, IS * (1.2 + 2.6 * b), '160,110,255', 0.9 * w); glow16(B, IS * (0.8 + 1.4 * b), '150,255,170', 0.8 * w); for (const [r, a] of [[1.0, 1], [1.6, 0.6]]) { ctx.beginPath(); ctx.ellipse(B[0], B[1] + IS * 0.6, IS * r * (0.4 + 2.2 * b), IS * r * (0.2 + 1.1 * b), 0, 0, 2 * PI); ctx.strokeStyle = `rgba(190,150,255,${a * w})`; ctx.lineWidth = Math.max(1, IS * 0.07 * w); ctx.stroke(); } }
      ctx.restore(); }) });
    if (u > 0.01 && u < 0.999) dgLight(ip(T[0], T[1], T[2]), IS * 5, [170, 140, 255], 0.5 * u, lclip); if (b > 0.01) dgLight(ip(T[0], T[1], T[2]), IS * 9, [170, 140, 255], 1.0 * (1 - b), lclip); }
  const tr = clamp(sv('zTr', 0)), pf = clamp(sv('zPuf', 0)); if ((tr > 0.01 && tr < 0.999) || (pf > 0.01 && pf < 0.999)) { const P = ST.zu != null ? dgPathAt(sv('zu', 0)).P : [ST.zx, sv('zy', -0.9), sv('zz', 0)]; if ((ST.zx != null || ST.zu != null) && dgZoneOf(P) === zone) {
    const b = ip(P[0], P[1], P[2]), s = IS;
    if (tr > 0.01 && tr < 0.999) { const g1 = clamp(tr / 0.5), bu = clamp((tr - 0.5) / 0.5); dgLight(ip(P[0], P[1], P[2] + 1), IS * (5 + 6 * g1), [200, 160, 255], 0.9 * (bu > 0 ? 1 - bu : g1), lclip);          // the change: light gathers in a spiral, then bursts
      out.push({ k: 99, fn: () => dgEmitC(clipS, () => { ctx.save(); ctx.globalCompositeOperation = 'lighter';
        if (bu <= 0) for (let j = 0; j < 36; j++) { const ph = hash(j, 9321), u = (ph + g1 * 1.4) % 1, an = ph * 6.3 + t * 5 + u * 9, r = s * (2.2 * (1 - g1 * 0.8)) * (1 - u * 0.6), h = s * (0.2 + 2.0 * ((ph * 3) % 1)) * (1 - 0.5 * g1); ctx.beginPath(); ctx.arc(b[0] + Math.cos(an) * r, b[1] - h + Math.sin(an) * r * 0.35, Math.max(0.8, s * 0.07), 0, 7); ctx.fillStyle = j % 3 ? `rgba(255,220,130,${g1})` : `rgba(190,140,255,${g1})`; ctx.fill(); }
        if (bu <= 0) glow16(ip(P[0], P[1], P[2] + 0.9), s * (0.8 + 1.4 * g1), '255,220,140', 0.7 * g1);
        if (bu > 0) { const w = 1 - bu; glow16(ip(P[0], P[1], P[2] + 0.9), s * (2 + 5 * bu), '230,200,255', 0.95 * w); for (let r = 0; r < 3; r++) { const v = clamp(bu * 1.3 - r * 0.15); ctx.beginPath(); ctx.ellipse(b[0], b[1], s * (0.5 + 4.5 * v), s * (0.25 + 2.25 * v), 0, 0, 2 * PI); ctx.strokeStyle = `rgba(${r === 1 ? '150,255,170' : '200,160,255'},${(1 - v) * w})`; ctx.lineWidth = Math.max(1, s * 0.09 * (1 - v)); ctx.stroke(); }
          for (let j = 0; j < 30; j++) { const an = hash(j, 9331) * 6.3, d = s * (0.4 + 4 * bu * (0.5 + hash(j, 9332))), x = b[0] + Math.cos(an) * d, y = b[1] - s * 0.9 + Math.sin(an) * d * 0.6; ctx.beginPath(); ctx.arc(x, y, Math.max(0.8, s * 0.07 * w), 0, 7); ctx.fillStyle = `rgba(240,220,255,${w})`; ctx.fill(); } }
        ctx.restore(); }) }); }
    if (pf > 0.01 && pf < 0.999) out.push({ k: P[0] + P[1] + 0.6, fn: () => { const w = Math.sin(pf * PI); for (let j = 0; j < 16; j++) { const an = hash(j, 9341) * 6.3, d = s * (0.2 + 1.3 * pf * (0.5 + hash(j, 9342))), x = b[0] + Math.cos(an) * d, y = b[1] - s * (0.3 + 1.2 * hash(j, 9343)) - s * 0.8 * pf; ctx.beginPath(); ctx.arc(x, y, s * (0.25 + 0.35 * pf) * (0.6 + 0.6 * hash(j, 9344)), 0, 7); ctx.fillStyle = `rgba(36,20,60,${0.75 * w})`; ctx.fill(); }   // he steps out of the dark
      dgEmitC(clipS, () => glow16(ip(P[0], P[1], P[2] + 0.8), s * 1.6, '170,110,255', 0.6 * w)); } }); } }
  return out;
}
