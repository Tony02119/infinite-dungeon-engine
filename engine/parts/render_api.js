// ---------------------------------------------------------------- frame (video engine)
function render(t) {
  if (ST.tfz != null) t = ST.tfz;                                                  // Day 12: a freeze frame holds the scene's clock
  setup();
  LIGHTS = [];
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 1;
  ctx.fillStyle = '#0d140b'; ctx.fillRect(0, 0, vw, vh);
  ctx.save();
  ctx.translate(vw / 2, vh / 2); ctx.rotate(ST.roll || 0); ctx.scale(sc, sc * COS); ctx.translate(-cam.x, -cam.y);
  const hw = (Math.hypot(vw, vh) / 2) / sc + 40, hh = (Math.hypot(vw, vh) / 2) / (sc * COS);
  const box = [cam.x - hw, cam.x + hw, cam.y - hh - 30, cam.y + hh + 120];
  const sun = ST.sun || [-0.55, 0.42, ST.night > 0.5 ? 0.35 : 1.0];
  if (ST.sky) { ctx.restore(); renderSky(t); return; }
  if (ST.sea != null && sv('sea', 0) > 0.5 && typeof renderSea === 'function') { ctx.restore(); renderSea(t); return; }
  if (ST.dg != null && sv('dg', 0) > 0.5) { ctx.restore(); renderDungeon(t); if (typeof post9 === 'function') post9(t); return; }
  if (ST.real9 != null && sv('real9', 0) > 0.5) { ctx.restore(); renderReal9(t); post9(t); return; }
  if (ST.real23 != null && sv('real23', 0) > 0.5) { ctx.restore(); renderReal23(t); return; }
  if (ST.solo) { renderSolo(t, box, sun); ctx.restore(); nightPass(t); return; }
  drawGround3(t, box);
  const trees = TREES.filter(tr => inBox(tr.x, tr.y, box, 40));
  const far = sc < 0.55;
  if (!far) { ctx.globalAlpha = 0.55; for (const tr of trees) if (!tr.burnt) drawTreeShadow(tr, sun); ctx.globalAlpha = 1; }
  const vis = ALLH.filter(h => inBox(h.x, h.y, box, 60) && (h.day !== 4 || h.k4 < (ST.built4 ?? 1e9)) && (h.day !== 5 || h.k5 < (ST.built5 ?? 1e9)) && (h.day !== 6 || h.k6 < (ST.built6 ?? 1e9)) && (h.day !== 7 || h.k7 < (ST.built7 ?? 1e9)) && (h.day !== 8 || h.k8 < (ST.built8 ?? 1e9)) && (h.day !== 9 || h.k9 < (ST.built9 ?? 1e9)) && (h.day !== 10 || h.k10 < (ST.built10 ?? 1e9)) && (h.day !== 11 || h.k11 < (ST.built11 ?? 1e9)) && (h.day !== 12 || h.k12 < (ST.built12 ?? 1e9)) && (h.day !== 13 || h.k13 < (ST.built13 ?? 1e9)) && (h.day !== 14 || h.k14 < (ST.built14 ?? 1e9)) && (h.day !== 15 || h.k15 < (ST.built15 ?? 1e9)) && (h.day !== 16 || h.k16 < (ST.built16 ?? 1e9)) && (h.day !== 17 || h.k17 < (ST.built17 ?? 1e9)) && (h.day !== 18 || h.k18 < (ST.built18 ?? 1e9)) && (h.day !== 19 || h.k19 < (ST.built19 ?? 1e9)) && (h.day !== 20 || h.k20 < (ST.built20 ?? 1e9)) && (h.day !== 21 || h.k21 < (ST.built21 ?? 1e9)) && (h.day !== 22 || h.k22 < (ST.built22 ?? 1e9)) && (h.day !== 23 || h.k23 < (ST.built23 ?? 1e9)));
  if (ST.raze23 != null || ALLH._rz) { const R = ST.raze23 != null ? sv('raze23', 0) : -1, rx = sv('rzx23', 0), ry = sv('rzy23', 0); ALLH._rz = R >= 0;
    for (const h of vis) { if (h._b0 === undefined) h._b0 = !!h.burned; h.burned = h._b0 || (R > 0 && !h.founder23keep && Math.hypot(h.x - rx, h.y - ry) < R); }
    for (const tr of trees) { if (tr._b0 === undefined) tr._b0 = tr.burnt; tr.burnt = tr._b0 || (R > 0 && Math.hypot(tr.x - rx, tr.y - ry) < R); } }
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
  if (ST.figs !== false) for (const f of FIGS) if (inBox(f.x, f.y, box, 30)) draw.push([f.y + 0.5, 6, f]);
  for (const o of [...D2.totems, ...(D4 && on('hall') ? [] : [D2.planted])]) if (inBox(o[0], o[1], box, 40)) draw.push([o[1] + 0.3, 7, o]);
  if (D4) {
    if (on('hall') && inBox(D4.hall.x, D4.hall.y, box, 200)) { draw.push([D4.hall.y - D4.hall.d / 2, 13, 'hall']); draw.push([D4.square.y0, 13, 'lamps']); }
    if (on('goblin') && inBox(D4.goblin.hill[0], D4.goblin.hill[1], box, 700)) draw.push([D4.goblin.caves[0][1] - 10, 13, 'goblin']);
    if (on('memorial') && inBox(D4.memorial.center[0], D4.memorial.center[1], box, 120)) draw.push([D4.memorial.center[1] - D4.memorial.r, 13, 'memorial']);
    for (const d of crowdDraws(box)) draw.push(d);
  }
  if (D5) for (const b of D5.bars) if (inBox(b.x, b.y, box, 200)) draw.push([b.y - b.d / 2, 14, b]);
  if (D6 && inBox(D6.cathedral.x, D6.cathedral.y, box, 400)) draw.push([D6.cathedral.y - D6.cathedral.len / 2 - 40, 16, 'cathedral']);
  wall2Draws(box, draw);
  if (D11) { arena11Draws(box, draw); cage11Draws(box, draw); }
  if (D12) draws12(box, draw);
  if (D13) draws13(box, draw);
  if (D14) draws14(box, draw);
  if (D15) draws15(box, draw);
  if (D16) draws16(box, draw);
  if (D18) draws18(box, draw);
  if (D19) draws19(box, draw);
  if (D20) draws20(box, draw);
  if (D21) draws21(box, draw);
  if (D22) draws22(box, draw);
  if (D23) draws23(box, draw);
  if (D10) { hall10Draws(box, draw); if (ST.roof10u != null) { const q = roofPos10(ST.roof10u); draw.push([q[1] + 20, 28, 'roof']); } }
  if (D8) { const Lb = D8.library; if (inBox((Lb.A[0] + Lb.B[0]) / 2, Lb.A[1] + 120, box, 400)) draw.push([Lb.A[1], 21, 'library']); hallDraws(box, draw); }
  if (D7) { const M = D7.mountain; D7.peaks.forEach((q, k) => { if (inBox(q[0], q[1], box, q[2] + q[3])) draw.push([q[1], 19, { p: q, k }]); }); for (const hl of D7.hills) if (inBox(hl[0], hl[1], box, hl[2] + 200)) draw.push([hl[1] - hl[2] * 0.4, 17, hl]); const C = D7.cliff; if (inBox((C.x0 + C.x1) / 2, C.y, box, 700)) draw.push([C.y, 18, 'cliff']); }
  if (ST.spy) { const q = spyPos(ST.spy.a, ST.spy.u); draw.push([q[1] + (q[3] === 'run' || q[3] === 'climb' || q[3] === 'over' ? 14 : 2), 15, ST.spy]); }
  draw.sort((a, b) => a[0] - b[0]);
  const lower = cam.z > 0.75 && !far;
  for (const [, kind, o] of draw) {
    if (kind === 0) { if (far) drawCrownOnly(o); else drawTree(o, t, lower); }
    else if (kind === 1) {
      if (o.founder) { const b0 = P(0, 32, 0), b1 = P(0, -28, 46), dO = () => upgrade('founderStone', -44, 44, b0[1], b1[1], () => drawHouse(o, sun), () => asStoneHouse(() => drawHouse(o, sun)), 5); if (D19) founder19(o, sun, t, dO); else dO(); }
      else if (o.burned) { if (!o.cleared || ST.ruins) drawRuin(o); }
      else if (D15 && rot15h(o)) { drawRubble(o, t); slime15(o, t); }
      else if (isCrushed(o)) { drawRubble(o, t); if (o.crushIdx >= sv('crushN', 0) - 5) { const p = P(o.x, o.y, 0); dustAt(p[0], p[1], 10, clamp((sv('crushN', 0) - o.crushIdx) / 5), o.n); } }
      else {
        const g = o.day === 5 && ST.built5 != null ? clamp((ST.built5 - o.k5) / 70) : o.day === 6 && ST.built6 != null ? clamp((ST.built6 - o.k6) / 60) : o.day === 7 && ST.built7 != null ? clamp((ST.built7 - o.k7) / 60) : o.day === 8 && ST.built8 != null ? clamp((ST.built8 - o.k8) / 60) : o.day === 9 && ST.built9 != null ? clamp((ST.built9 - o.k9) / 60) : o.day === 10 && ST.built10 != null ? clamp((ST.built10 - o.k10) / 60) : o.day === 11 && ST.built11 != null ? clamp((ST.built11 - o.k11) / 60) : o.day === 12 && ST.built12 != null ? clamp((ST.built12 - o.k12) / 30) : o.day === 13 && ST.built13 != null ? clamp((ST.built13 - o.k13) / 30) : o.day === 14 && ST.built14 != null ? clamp((ST.built14 - o.k14) / 20) : o.day === 15 && ST.built15 != null ? clamp((ST.built15 - o.k15) / 20) : o.day === 16 && ST.built16 != null ? clamp((ST.built16 - o.k16) / 16) : o.day === 17 && ST.built17 != null ? clamp((ST.built17 - o.k17) / 16) : o.day === 18 && ST.built18 != null ? clamp((ST.built18 - o.k18) / 16) : o.day === 19 && ST.built19 != null ? clamp((ST.built19 - o.k19) / 16) : o.day === 20 && ST.built20 != null ? clamp((ST.built20 - o.k20) / 8) : o.day === 21 && ST.built21 != null ? clamp((ST.built21 - o.k21) / 4) : 1, s0 = o.sc;
        if (g < 1) o.sc = s0 * Math.max(0.05, backE(g));
        { const dO = () => { if (o.small ? detailSmall : detailBig) drawHouse(o, sun); else drawHouseSimpleK(o, sun); }; if (D19 && !(o.day >= 12) && Math.hypot(o.x, o.y) < (C3.wall2 ? C3.wall2.r - 20 : WALLR() - 20)) house19(o, sun, t, dO, o.small ? detailSmall : detailBig); else dO(); }
        o.sc = s0;
        if (g < 0.7 && (o.k5 ?? o.k6 ?? o.k7 ?? o.k8 ?? o.k9 ?? o.k10 ?? o.k11 ?? o.k12 ?? o.k13 ?? o.k14 ?? o.k15 ?? o.k16 ?? o.k17 ?? o.k18 ?? o.k19 ?? o.k20 ?? o.k21) % 4 === 0 && !far) { const p = P(o.x, o.y, 0); dustAt(p[0], p[1], 8, g / 0.7, o.n); }
      }
    }
    else if (kind === 4) {
      if (o === 'tower') drawBigTower(sun, t);
      else if (o === 'camp') { const [cx, cy, w, h] = D2.camp, b0 = P(cx, cy + h / 2 + 6, 0), b1 = P(cx, cy - h / 2, 40); upgrade('campStone', cx - w / 2 - 12, cx + w / 2 + 12, b0[1], b1[1], () => drawCamp(), () => drawCampStone(sun, t), 6); }
      else if (o === 'kitchen') { const [x, y] = D2.kitchen, b0 = P(x, y + 38, 0), b1 = P(x, y - 22, 50); upgrade('kitchenStone', x - 46, x + 46, b0[1], b1[1], () => drawKitchen(t), () => drawKitchenStone(t, sun), 7); }
      else { const [x, y] = D2.forge, b0 = P(x, y + 30, 0), b1 = P(x, y - 22, 64); upgrade('forgeStone', x - 36, x + 36, b0[1], b1[1], () => drawForge(sun, t), () => drawForgeStone(sun, t), 8); }
    }
    else if (kind === 5) { const g19 = D19 ? wallG19(o.am) : 0; if (g19 <= 0) drawWallPiece5(o, sun); else if (g19 >= 1) asWall19(() => drawStoneWallPiece(o, sun)); else { const b = P(o.x, o.y, 0), tp = P(o.x, o.y, o.hq + 12); wipe(g19, b[0] - 7, b[0] + 7, b[1] + 3, tp[1], () => drawWallPiece5(o, sun), () => asWall19(() => drawStoneWallPiece(o, sun)), o.i); } }
    else if (kind === 6) drawFigure(o, sun);
    else if (kind === 7) drawTotem(o, t);
    else if (kind === 8) { const g = C3.wall.gates[o]; stoneWrap(g, Math.cos(g) * WALLR(), Math.sin(g) * WALLR(), C3.wall.h + 60, 44, () => drawGate(o, sun)); }
    else if (kind === 9) { const g = C3.wall.water[o]; stoneWrap(g, Math.cos(g) * WALLR(), Math.sin(g) * WALLR(), C3.wall.h + 50, 44, () => drawWaterGate(o, sun)); }
    else if (kind === 10) stoneWrap(o, Math.cos(o) * WALLR(), Math.sin(o) * WALLR(), C3.wall.tower_h + 34, 18, () => drawArcherTower(o, sun, t));
    else if (kind === 14) drawBar(o, t, sun);
    else if (kind === 15) drawSpy(o, t);
    else if (kind === 16) drawCathedral(t, sun);
    else if (kind === 17) { if (o === 'mountain') drawMountain7(t); else dome7(o[0], o[1], o[2], o[3], hillTexture()); }
    else if (kind === 18) drawCliff7(t, sun);
    else if (kind === 19) drawPeak7(o, t);
    else if (kind === 20) drawHallPart(o, t);
    else if (kind === 21) drawLibrary8(t, sun);
    else if (kind === 27) drawHallPart10(o, t);
    else if (kind === 28) drawRoofRunner10(t);
    else if (kind === 29) drawArenaPart11(o, t);
    else if (kind === 30) drawCage11(t);
    else if (kind >= 31 && kind <= 36) drawPart12(o, t, sun);
    else if (kind === 38 || kind === 39) drawPart13(o, t);
    else if (kind === 40 || kind === 41) drawPart14(o, t);
    else if (kind === 42) drawPart15(o, t);
    else if (kind === 43) drawPart16(o, t);
    else if (kind === 44) drawPart18(o, t);
    else if (kind === 45) drawPart19(o, t);
    else if (kind === 46) drawPart20(o, t);
    else if (kind === 47) drawPart21(o, t);
    else if (kind === 48) drawPart22(o, t);
    else if (kind === 49) drawPart23(o, t);
    else if (kind >= 22 && kind <= 26) drawWall2Part(kind, o, t, sun);
    else if (kind === 11) { if (o === 'market') drawMarket(); else drawHospital(sun); }
    else if (kind === 12) { if (!unit6(o.kind, o.x, o.y, t, o.i, o.extra) && !unit7(o.kind, o.x, o.y, t, o.i, o.extra) && !unit8(o.kind, o.x, o.y, t, o.i, o.extra) && !unit10(o.kind, o.x, o.y, t, o.i, o.extra) && !unit12(o.kind, o.x, o.y, t, o.i, o.extra) && !unit13(o.kind, o.x, o.y, t, o.i, o.extra) && !unit14(o.kind, o.x, o.y, t, o.i, o.extra) && !unit15(o.kind, o.x, o.y, t, o.i, o.extra) && !unit16(o.kind, o.x, o.y, t, o.i, o.extra) && !unit17(o.kind, o.x, o.y, t, o.i, o.extra) && !unit18(o.kind, o.x, o.y, t, o.i, o.extra) && !unit19(o.kind, o.x, o.y, t, o.i, o.extra) && !unit21(o.kind, o.x, o.y, t, o.i, o.extra) && !unit22(o.kind, o.x, o.y, t, o.i, o.extra) && !unit23(o.kind, o.x, o.y, t, o.i, o.extra) && !unit11(o.kind, o.x, o.y, t, o.i, o.extra)) unit(o.kind, o.x, o.y, t, o.i, o.extra); }
    else if (kind === 13) { if (o === 'hall') drawHall(sun); else if (o === 'lamps') drawSquareLamps(t); else if (o === 'goblin') drawGoblinLand(t); else drawMemorial(t); }
  }
  if (cam.z > 0.9) for (const h of vis) if (h.founder || (h.smoke && !h.burned && detailBig)) smoke(h, t);
  worldLights(vis, t);
  drawCloudShadows(t, box);
  drawWallFronts(t); drawWall2Fronts(t);
  if (ST.fx) for (const e of ST.fx) fxDraw(e, t);
  drawLabels();
  ctx.restore();
  nightPass(t);
  if (typeof post23 === 'function') post23(t);
}
// short-lived effects: magic bolts, flashes, sparks. e = {type, x0,y0,x1,y1,u (0..1)}
function fxDraw(e, t) {
  if (fxDraw5(e, t) || fxDraw6(e, t) || fxDraw9(e, t)) return;
  if (e.type === 'bolt') {
    const u = clamp(e.u), x = lerp(e.x0, e.x1, u), y = lerp(e.y0, e.y1, u), h = 18 + 30 * Math.sin(PI * u);
    const a = P(lerp(e.x0, e.x1, Math.max(0, u - 0.25)), lerp(e.y0, e.y1, Math.max(0, u - 0.25)), 18 + 30 * Math.sin(PI * Math.max(0, u - 0.25))), b = P(x, y, h);
    line([a, b], 'rgba(220,150,255,0.9)', 2.2); ell(b[0], b[1], 2.6); fs('rgba(250,220,255,1)');
    addLight(x, y, h, 40, [0.85, 0.45, 1], 1.0);
  } else if (e.type === 'burst') {
    const r = 10 + 60 * e.u; ell(...P(e.x0, e.y0, 2), r, r * 0.8); fs(null, `rgba(230,170,255,${0.8 * (1 - e.u)})`, 2);
    addLight(e.x0, e.y0, 6, 70 * (1 - e.u) + 10, [0.9, 0.5, 1], 1 - e.u);
  } else if (e.type === 'fire') {
    addLight(e.x0, e.y0, 10, e.r || 60, [1, 0.45, 0.12], 0.9 * (e.a ?? 1));
  }
}

// ---------------------------------------------------------------- Day 1 look for recaps: the lone cabin in a glade, deep forest all around
let SOLO = null;
function renderSolo(t, box, sun) {
  if (!SOLO) { SOLO = TREES.filter(tr => Math.hypot(tr.x - 10000, tr.y + 1500) < 900).map(tr => Object.assign({}, tr, { x: tr.x - 10000, y: tr.y + 1500 })).filter(tr => Math.hypot(tr.x, (tr.y - 10) * 1.15) > 62 + tr.r * 0.4); }
  ctx.fillStyle = pattern('grass', 1.5); ctx.fillRect(box[0], box[2], box[1] - box[0], box[3] - box[2]);
  ell(0, 8, 70, 58); ctx.fillStyle = pattern('dirt', 1.5); ctx.globalAlpha = 0.35; ctx.fill(); ctx.globalAlpha = 1;
  const trees = SOLO.filter(tr => inBox(tr.x, tr.y, box, 40));
  ctx.globalAlpha = 0.55; for (const tr of trees) drawTreeShadow(tr, sun); ctx.globalAlpha = 1;
  const fnd = ALLH.find(h => h.founder); houseShadow(fnd, sun);
  const draw = trees.map(tr => [tr.y, 0, tr]); draw.push([fnd.y, 1, fnd]);
  for (const d of crowdDraws(box)) draw.push(d);
  draw.sort((a, b) => a[0] - b[0]);
  for (const [, kind, o] of draw) {
    if (kind === 0) drawTree(o, t, cam.z > 0.75);
    else if (kind === 1) drawHouse(o, sun);
    else if (!unit6(o.kind, o.x, o.y, t, o.i, o.extra) && !unit7(o.kind, o.x, o.y, t, o.i, o.extra) && !unit8(o.kind, o.x, o.y, t, o.i, o.extra)) unit(o.kind, o.x, o.y, t, o.i, o.extra);
  }
  if (sv('eyes', 0) > 0) for (let k = 0; k < 14; k++) { const a = k * 0.449 + 0.3, r = 74 + 30 * hash(k, 3), x = Math.cos(a) * r, y = Math.sin(a) * r * 0.85 + 10, bl = Math.sin(t * 1.3 + k * 2.1) > -0.85 ? 1 : 0;
    if (!bl) continue; const p = P(x, y, 6); for (const sd of [-1, 1]) { ell(p[0] + sd * 2.2, p[1], 1.5, 1.1); fs(`rgba(255,40,30,${sv('eyes', 0)})`); } addLight(x, y, 6, 16, [1, 0.15, 0.1], 0.9 * sv('eyes', 0)); }
  if (sv('campfire', 1) > 0) { const p = P(14, 34, 0), f = 1 + 0.2 * Math.sin(t * 13); ell(p[0], p[1], 7, 4); fs('#3a2a1a'); ell(p[0], p[1] - 4 * f, 4 * f, 6 * f); fs('rgba(255,150,50,0.95)'); ell(p[0], p[1] - 3 * f, 2, 3); fs('rgba(255,235,160,0.95)'); addLight(14, 34, 4, 60, [1, 0.55, 0.2], 1); }
  if (ST.fx) for (const e of ST.fx) fxDraw(e, t);
  drawLabels();
}

// ---------------------------------------------------------------- public API (headless video renderer)
window.IW = {
  async load(paths, cnv, w = 540, h = 960, scale = 2) {
    canvas = cnv; ctx = cnv.getContext('2d');
    const load = src => new Promise((res, rej) => { const im = new Image(); im.onload = () => res(im); im.onerror = rej; im.src = src; });
    const [a, b, c, d, e, f7, f8, f9, f10, f11, f12, f13, f14, f15, f16, f17, f18, f19, f20, f21, f22, f23] = await Promise.all([paths.world, paths.close, paths.day4, paths.day5, paths.day6, paths.day7, paths.day8, paths.day9, paths.day10, paths.day11, paths.day12, paths.day13, paths.day14, paths.day15, paths.day16, paths.day17, paths.day18, paths.day19, paths.day20, paths.day21, paths.day22, paths.day23].map(p => p ? fetch(p).then(r => r.json()) : null));
    WD = a; C3 = b; D4 = c; D5 = d; D6 = e; D7 = f7; D8 = f8; D9 = f9; D10 = f10; D11 = f11; D12 = f12; D13 = f13; D14 = f14; D15 = f15; D16 = f16; D17 = f17; D18 = f18; D19 = f19; D20 = f20; D21 = f21; D22 = f22; D23 = f23;
    if (paths.queen14) QIMG14 = await load(paths.queen14);
    IMG.c = await Promise.all(WD.sprites.map(s => load(s.c)));
    IMG.d = await Promise.all(WD.sprites.map(s => load(s.d)));
    IMG.s = await Promise.all(WD.sprites.map(s => load(s.s)));
    IMG.ch = await Promise.all(WD.day2.char.map(load));
    for (const n of ['floor', 'grass', 'dirt']) PAT[n] = ctx.createPattern(await load(WD.tiles[n]), 'repeat');
    buildData(); day4Data(); day5Data(); day6Data(); day7Data(); day8Data(); day9Data(); day10Data(); day11Data(); day12Data(); day13Data(); day14Data(); day15Data(); day16Data(); day17Data(); day18Data(); day19Data(); day20Data(); day21Data(); day22Data(); day23Data();
    dpr = scale; vw = w; vh = h; canvas.width = w * scale; canvas.height = h * scale; base = Math.min(vw, vh) / 540;
    return { trees: TREES.length, houses: ALLH.length };
  },
  // state: { t, cam:{x,y,z}, night, roll, crowds, labels, show, fx, windows, figs }
  frame(state) {
    ST = Object.assign({ night: 0, crowds: [], labels: [], show: {}, fx: [] }, state);
    NIGHT = ST.night > 0.4;
    cam.x = ST.cam.x; cam.y = ST.cam.y; sc = ST.cam.z * base; cam.z = ST.cam.z;
    render(ST.t);
  },
  get ctx() { return ctx; }, get dpr() { return dpr; },
};
})();
