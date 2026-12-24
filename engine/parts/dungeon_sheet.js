// =================================================================== INFINITE DUNGEON · design sheets (24 Nov 2026)
// For the training kit: the cast and the props drawn alone, at full colour (no light map), on a transparent background.
// ST keys · dgSheet: 1 · sheetBg: CSS colour (unset = transparent) · sheetCast: [{ c: 'zero' | 'skel' | 'thief' | 'knight' | 'archer' | 'mage' |
//   'cloak' | 'cart' | 'heap' | 'chest', x, y, z (world point of the feet), then the options of the drawing function (f, run, mouth, ears, coin…) }]
function renderSheet(t) {
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.clearRect(0, 0, canvas.width, canvas.height);
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
  IS = cam.z; ICX = cam.x; ICY = cam.y; ICZ = 0; DGLIGHTS = []; DGEMIT = [];
  if (ST.sheetBg) { ctx.fillStyle = ST.sheetBg; ctx.fillRect(0, 0, vw, vh); }
  const L = (ST.sheetCast || []).slice().sort((a, b) => (a.x + a.y) - (b.x + b.y));
  for (const c of L) {
    const P = [c.x, c.y, c.z || 0], o = Object.assign({ t }, c);
    if (c.c === 'zero') dgZero(P, o);
    else if (c.c === 'skel') dgSkeleton(P, o);
    else if (c.c === 'thief') dgThief(P, o);
    else if (c.c === 'knight' || c.c === 'archer' || c.c === 'mage') dgHero(c.c, P, o);
    else if (c.c === 'cloak') dgCloak(P, c.coin || 0, t);
    else if (c.c === 'cart') dgCart(c.x, c.y, c.yaw || 0, c.gold ?? 1, t, c.sd || 1);
    else if (c.c === 'heap') dgHeap(c.x, c.y, c.z || 0, c.r || 1, c.h || 0.8, c.sd || 1, t, 1);
    else if (c.c === 'chest') dgChest(c.x, c.y, c.z || 0, 1, c.sd || 1, 1);
  }
  for (const f of DGEMIT) f();
}
