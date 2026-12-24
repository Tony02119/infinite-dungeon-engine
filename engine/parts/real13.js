// =================================================================== INFINITE DUNGEON \u00b7 Day 13 (11 Dec 2026): "Exactly Three"
// The ex sets a trap at the cafe for 3 PM; he walks in as the delivery boy, she takes his phone, and at 3:00:00 an email from ZERO HOLDINGS
// reaches the manager while his phone, in her hand, stays black: he had scheduled it that morning. Preston, across the street, saw the timing.
// Sets: set9 'pent13' (Preston's penthouse; pentN13 0 day / 1 night).
// Overlays (screen): sms13 / smsIn13 (the manager's text at 9:02 AM) \u00b7 sched13 / schedBody13 / schedMenu13 / schedOk13 (the scheduled email)
//   viral13 / viralV13 / viralC13 (Preston's viral clip) \u00b7 notes13 / notesT13 / notesC13 (Preston's notes) \u00b7 split13 / splitN13 (his phone vs the manager's)
//   count13 / cnt13 (the clock: 2:59:50 -> 3:00:00, cnt13 = seconds past 2:59:00)
const SCHED13 = ["I don't meet people", 'who threaten my staff.', '', 'Her coffee is on me.'];
const SMS13 = ['A woman came in asking', 'who owns the caf\u00e9.', "She'll be back at 3.", 'She says she knows', 'something.'];
const VIRAL13 = [['@lena.k', 'WHO IS THE OWNER'], ['@mike_d', '"neither does the owner" LMAO'], ['@coffeegirl', 'manager deserves a raise'], ['@jt.22', 'the delivery boy won tonight']];
function set13Pent(t) {                                                                         // Preston's penthouse: marble, a glass wall over the city, a white sofa
  const N = clamp(sv('pentN13', 0));
  wSlab(-0.4, -0.4, 7.4, 6.4, 0, 1.4, '#1c1e26', [40, 42, 52]);
  wq([[0, 0, 0.08], [7, 0, 0.08], [7, 6, 0.08], [0, 6, 0.08]], '#2a2c36');
  for (let i = 0; i < 9; i++) { const a = ip(0.2 + 0.8 * i, 0.1, 0.081), b = ip(0.9 + 0.7 * i, 5.8, 0.081); ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.strokeStyle = 'rgba(255,255,255,0.05)'; ctx.lineWidth = Math.max(0.5, IS * 0.02); ctx.stroke(); }
  ibox(-0.3, -0.3, 0, 7, 0, 3.4, [52, 56, 72], { lw: 0.6 }); ibox(-0.3, 0, 0, 0, 6, 3.4, [44, 47, 62], { lw: 0.6 });
  dgPY(0.01, () => {                                                                                // the glass wall: the city, by day or by night
    const sky = ctx.createLinearGradient(0, 3.2, 0, 0.3); sky.addColorStop(0, N > 0.5 ? '#070a1c' : '#7fb4e8'); sky.addColorStop(1, N > 0.5 ? '#1a1c40' : '#d6e8f6'); ctx.fillStyle = sky; ctx.fillRect(0.6, 0.3, 5.8, 2.9);
    for (let i = 0; i < 16; i++) { const x = 0.6 + i * 0.37, h = 0.6 + 1.9 * hash(i, 1331); ctx.fillStyle = N > 0.5 ? '#0c0e1e' : '#8a98b0'; ctx.fillRect(x, 0.3, 0.34, h);
      for (let j = 0; j < 8; j++) for (let k = 0; k < 2; k++) { if (hash(i * 31 + j * 7 + k, 1332) < (N > 0.5 ? 0.45 : 0.15)) { ctx.fillStyle = N > 0.5 ? 'rgba(255,214,140,0.9)' : 'rgba(255,255,255,0.5)'; ctx.fillRect(x + 0.05 + k * 0.15, 0.4 + j * 0.25, 0.08, 0.1); } } }
    ctx.strokeStyle = '#c8ccd8'; ctx.lineWidth = 0.06; ctx.strokeRect(0.6, 0.3, 5.8, 2.9); for (let i = 1; i < 4; i++) ctx.fillRect(0.6 + i * 1.45, 0.3, 0.04, 2.9); });
  const items = [];
  items.push({ k: 0.9 + 3.0, fn: () => { ibox(0.05, 1.5, 0, 1.25, 4.6, 0.42, [228, 226, 222], { lw: 0.5 }); ibox(0.05, 1.5, 0.42, 0.45, 4.6, 1.0, [238, 236, 232], { lw: 0.5 }); ibox(0.05, 1.3, 0, 1.25, 1.5, 0.7, [238, 236, 232], { lw: 0.5 }); ibox(0.05, 4.6, 0, 1.25, 4.8, 0.7, [238, 236, 232], { lw: 0.5 }); } });
  items.push({ k: 2.2 + 3.0, fn: () => { ibox(1.7, 2.4, 0.36, 2.7, 3.6, 0.42, [150, 200, 220], { lw: 0.4 }); for (const [x, y] of [[1.75, 2.45], [2.65, 2.45], [1.75, 3.55], [2.65, 3.55]]) ibox(x - 0.03, y - 0.03, 0, x + 0.03, y + 0.03, 0.36, [200, 170, 90], { lw: 0.2 }); icyl(2.3, 2.9, 0.42, 0.09, 0.22, [240, 240, 244], { lw: 0.3 }); } });
  items.push({ k: 6.4 + 0.8, fn: () => { icyl(6.4, 0.8, 0, 0.04, 1.6, [200, 170, 90], { lw: 0.3 }); icyl(6.4, 0.8, 1.6, 0.3, 0.32, [240, 220, 170], { lw: 0.3 }); wglow([6.4, 0.8, 1.7], 2.4, '255,210,150', N > 0.5 ? 0.55 : 0.2); } });
  items.push({ k: 6.3 + 5.2, fn: () => { icyl(6.3, 5.2, 0, 0.28, 0.5, [60, 60, 66], { lw: 0.3 }); for (let i = 0; i < 7; i++) { const a = i / 7 * 2 * PI, p = ip(6.3 + 0.25 * Math.cos(a), 5.2 + 0.25 * Math.sin(a), 0.9 + 0.25 * hash(i, 1333)); ctx.beginPath(); ctx.ellipse(p[0], p[1], IS * 0.2, IS * 0.08, a, 0, 7); ctx.fillStyle = '#3a7a4a'; ctx.fill(); } } });
  wActors(t, items); wDraw(items);
  if (N > 0.5) { ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = 'rgba(90,100,150,0.55)'; ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillRect(0, 0, ctx.canvas.width, ctx.canvas.height); ctx.restore(); }
  ibox(0, 5.9, 0.08, 7, 6.1, 0.4, [52, 56, 72], { lw: 0.5 }); ibox(6.9, 0, 0.08, 7.1, 6.1, 0.4, [52, 56, 72], { lw: 0.5 });
}
function post13(t) {
  const sm = clamp(sv('sms13', 0)), sc = clamp(sv('sched13', 0)), vr = clamp(sv('viral13', 0)), nt = clamp(sv('notes13', 0)), sp = clamp(sv('split13', 0)), ck = clamp(sv('count13', 0));
  if (sm + sc + vr + nt + sp + ck <= 0.001) return;
  ctx.save(); ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.textBaseline = 'middle';
  const phone = (a, rot, x0, fn, sc2 = 1, dark = false) => { const y = lerp(vh + 420, vh * 0.45, eOutBack(clamp(a * 3.5), 1.2)); ctx.save(); ctx.translate(vw / 2 + x0, y); ctx.rotate(rot); ctx.scale(sc2, sc2);
    ctx.beginPath(); ctx.roundRect(-160, -310, 320, 620, 40); ctx.fillStyle = '#14151b'; ctx.fill(); ctx.strokeStyle = '#000'; ctx.lineWidth = 5; ctx.stroke();
    ctx.beginPath(); ctx.roundRect(-144, -292, 288, 584, 28); ctx.fillStyle = dark ? '#05060a' : '#f4f5f8'; ctx.fill(); ctx.save(); ctx.clip(); fn(); ctx.restore(); ctx.restore(); };
  const T = (s, x, y, font, col, al = 'left') => { ctx.font = font; ctx.fillStyle = col; ctx.textAlign = al; ctx.fillText(s, x, y); };
  if (sm > 0.01) phone(sm, -0.03, 0, () => { const A = clamp(sv('smsIn13', 1));                           // the manager, 9:02 AM
    ctx.fillStyle = '#e6e8ef'; ctx.fillRect(-144, -292, 288, 80); T('Caf\u00e9 manager', 0, -246, '800 16px Inter', '#1a1c24', 'center'); T('to ZERO HOLDINGS LLC', 0, -226, '600 11px Inter', '#7a7e8a', 'center');
    T('Today 9:02 AM', 0, -190, '600 11px Inter', '#9a9eaa', 'center');
    if (A > 0.01) { ctx.globalAlpha = A; ctx.save(); ctx.translate(0, 12 * (1 - A)); ctx.beginPath(); ctx.roundRect(-128, -170, 236, 30 + SMS13.length * 22, 16); ctx.fillStyle = '#e2e4ea'; ctx.fill();
      SMS13.forEach((l, i) => T(l, -114, -150 + i * 22, '600 14px Inter', '#1a1c24')); ctx.restore(); ctx.globalAlpha = 1; } });
  if (sc > 0.01) phone(sc, 0.03, 0, () => { const B = clamp(sv('schedBody13', 0)), Mn = clamp(sv('schedMenu13', 0)), Ok = clamp(sv('schedOk13', 0));   // the email, scheduled
    ctx.fillStyle = '#e6e8ef'; ctx.fillRect(-144, -292, 288, 70); T('New message', 0, -250, '800 17px Inter', '#1a1c24', 'center');
    T('From:', -126, -200, '700 12px Inter', '#7a7e8a'); T('To:', -126, -174, '700 12px Inter', '#7a7e8a'); T('Subject:', -126, -148, '700 12px Inter', '#7a7e8a');
    T('ZERO HOLDINGS LLC', -80, -200, '800 13px Inter', '#1a1c24'); T('Caf\u00e9 manager', -96, -174, '800 13px Inter', '#1a1c24'); T('3 PM', -66, -148, '800 13px Inter', '#1a1c24');
    ctx.fillStyle = '#d8dbe4'; ctx.fillRect(-126, -130, 252, 1);
    SCHED13.forEach((l, i) => { if (!l) return; if (B > 0.5) T(l, -126, -100 + i * 26, '600 15px Inter', '#1a1c24'); else { ctx.fillStyle = '#cfd2db'; ctx.beginPath(); ctx.roundRect(-126, -108 + i * 26, 60 + 140 * hash(i, 1341), 14, 7); ctx.fill(); } });
    ctx.save(); ctx.translate(0, 220); ctx.beginPath(); ctx.roundRect(-90, -28, 180, 56, 18); ctx.fillStyle = Ok > 0.5 ? '#1d9a3a' : '#2a6ad8'; ctx.fill(); T(Ok > 0.5 ? 'SCHEDULED \u2713' : 'SEND  \u25be', 0, 2, '400 24px Anton', '#fff', 'center'); ctx.restore();
    if (Mn > 0.01) { ctx.globalAlpha = Mn; ctx.save(); ctx.translate(0, 120 + 14 * (1 - Mn)); ctx.beginPath(); ctx.roundRect(-118, -46, 236, 92, 14); ctx.fillStyle = '#ffffff'; ctx.shadowColor = 'rgba(0,0,0,0.3)'; ctx.shadowBlur = 14; ctx.fill(); ctx.shadowBlur = 0;
      T('Schedule send', -100, -24, '800 14px Inter', '#1a1c24'); ctx.beginPath(); ctx.roundRect(-108, -4, 216, 38, 10); ctx.fillStyle = '#e8f0ff'; ctx.fill(); T('Today \u00b7 3:00:00 PM', -96, 15, '800 15px Inter', '#2a6ad8'); ctx.restore(); ctx.globalAlpha = 1; }
    if (Ok > 0.01) { ctx.globalAlpha = Ok; ctx.save(); ctx.translate(0, 60); ctx.rotate(-0.12); ctx.scale(1 + 0.4 * (1 - Ok), 1 + 0.4 * (1 - Ok)); ctx.strokeStyle = '#1d9a3a'; ctx.lineWidth = 5; ctx.beginPath(); ctx.roundRect(-110, -30, 220, 60, 10); ctx.stroke();
      T('3:00 PM SHARP', 0, 2, '400 30px Anton', '#1d9a3a', 'center'); ctx.restore(); ctx.globalAlpha = 1; } });
  if (vr > 0.01) phone(vr, -0.02, 0, () => { const V = sv('viralV13', 0), C = sv('viralC13', 0);          // Preston's clip, everywhere
    ctx.fillStyle = '#000'; ctx.fillRect(-144, -292, 288, 300);
    ctx.save(); ctx.translate(0, -150); ctx.fillStyle = '#3a2a22'; ctx.fillRect(-144, 30, 288, 120); ctx.fillStyle = '#e8b878'; ctx.beginPath(); ctx.arc(-20, -30, 22, 0, 7); ctx.fill(); ctx.fillStyle = '#f0d070'; ctx.beginPath(); ctx.arc(-20, -44, 20, PI, 0); ctx.fill();
    ctx.fillStyle = '#1c2a4a'; ctx.beginPath(); ctx.roundRect(-46, -8, 52, 70, 10); ctx.fill(); ctx.strokeStyle = '#1c2a4a'; ctx.lineWidth = 10; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(0, 10); ctx.lineTo(48, -8); ctx.stroke();
    T('DO YOU KNOW WHO I AM?', 0, -100, '400 26px Anton', '#fff', 'center'); ctx.restore();
    ctx.beginPath(); ctx.moveTo(-14, -150 - 16); ctx.lineTo(14, -150); ctx.lineTo(-14, -150 + 16); ctx.closePath(); ctx.fillStyle = 'rgba(255,255,255,0.85)'; ctx.fill();
    T(`${(V / 1e6).toFixed(1)}M views`, -126, 28, '800 14px Inter', '#1a1c24'); T('\u2665 412K', 126, 28, '800 13px Inter', '#d8283c', 'right');
    ctx.fillStyle = '#d8dbe4'; ctx.fillRect(-126, 46, 252, 1);
    VIRAL13.forEach(([u, c], i) => { const a = clamp(C - i); if (a <= 0) return; ctx.globalAlpha = a; T(u, -126, 70 + i * 50, '700 11px Inter', '#7a7e8a'); T(c, -126, 88 + i * 50, '700 14px Inter', '#1a1c24'); ctx.globalAlpha = 1; }); });
  if (nt > 0.01) phone(nt, 0.02, 0, () => { const Tt = clamp(sv('notesT13', 0)), Cc = clamp(sv('notesC13', 0));      // Preston's notes, that night
    ctx.fillStyle = '#fff8d8'; ctx.fillRect(-144, -292, 288, 584); T('Notes', -126, -250, '800 22px Inter', '#c89a20');
    T('THE OWNER', -126, -200, '800 18px Inter', '#1a1c24');
    T('2:59 PM  delivery boy walks in', -126, -158, '600 14px Inter', '#1a1c24'); T("3:00 PM  email from \u201cthe owner\u201d", -126, -128, '600 14px Inter', '#1a1c24');
    const q = "Nobody's that lucky.", n = Math.round(q.length * Tt); T(q.slice(0, n), -126, -84, '800 16px Inter', '#d8283c'); if (Tt < 1 && Tt > 0 && Math.sin(t * 12) > 0) { ctx.font = '800 16px Inter'; ctx.fillRect(-126 + ctx.measureText(q.slice(0, n)).width + 2, -93, 2, 18); }
    if (Cc > 0.01) { ctx.save(); ctx.strokeStyle = '#d8283c'; ctx.lineWidth = 4; ctx.lineCap = 'round'; ctx.beginPath(); const L = 2 * PI * Cc; ctx.ellipse(-10, -158, 66, 20, -0.04, -PI * 0.6, -PI * 0.6 + L); ctx.stroke(); ctx.restore(); } });
  if (sp > 0.01) {                                                                                    // the proof: her hand, his black phone / the manager's phone lights up
    const N = clamp(sv('splitN13', 0)), lab = (s, x, col) => { ctx.save(); ctx.translate(vw / 2 + x, vh * 0.45 - 345 * 0.86); ctx.beginPath(); ctx.roundRect(-92, -18, 184, 36, 18); ctx.fillStyle = '#14151b'; ctx.fill(); ctx.strokeStyle = col; ctx.lineWidth = 3; ctx.stroke(); T(s, 0, 1, '400 20px Anton', col, 'center'); ctx.restore(); };
    phone(sp, -0.04, -112, () => { T('3:00', 0, -190, '300 64px Inter', '#cfd3e0', 'center'); T('Thursday', 0, -140, '600 14px Inter', '#8a8ea0', 'center'); T('No notifications', 0, 40, '600 13px Inter', '#55596a', 'center'); }, 0.78, true);
    phone(sp, 0.04, 112, () => { ctx.fillStyle = '#dfe3ec'; ctx.fillRect(-144, -292, 288, 584); T('3:00', 0, -190, '300 64px Inter', '#1a1c24', 'center');
      if (N > 0.01) { ctx.globalAlpha = N; ctx.save(); ctx.translate(0, -60 + 30 * (1 - eOutBack(N, 1.4))); ctx.beginPath(); ctx.roundRect(-132, -54, 264, 118, 18); ctx.fillStyle = '#ffffff'; ctx.shadowColor = 'rgba(0,0,0,0.25)'; ctx.shadowBlur = 12; ctx.fill(); ctx.shadowBlur = 0;
        T('ZERO HOLDINGS LLC', -116, -30, '800 14px Inter', '#1a3a8a'); T('now', 116, -30, '600 11px Inter', '#8a8ea0', 'right'); SCHED13.filter(Boolean).forEach((l, i) => T(l, -116, -4 + i * 22, '600 13px Inter', '#1a1c24')); ctx.restore(); ctx.globalAlpha = 1; } }, 0.78);
    if (sp > 0.6) { ctx.globalAlpha = clamp((sp - 0.6) / 0.3); lab('HIS PHONE', -112, '#ff9ad5'); lab("MANAGER'S PHONE", 112, '#8cff9a'); ctx.globalAlpha = 1; } }
  if (ck > 0.01) {                                                                                    // the clock
    const s = sv('cnt13', 50), whole = Math.floor(s), hot = s >= 55, txt = whole >= 60 ? '3:00:00' : `2:59:${String(whole).padStart(2, '0')}`, pulse = 1 + 0.06 * Math.max(0, 1 - (s - whole) * 4) * (hot ? 1.6 : 1);
    ctx.globalAlpha = ck; ctx.save(); ctx.translate(vw / 2, vh * 0.2); ctx.scale(pulse, pulse); ctx.beginPath(); ctx.roundRect(-170, -60, 340, 120, 24); ctx.fillStyle = 'rgba(10,10,16,0.82)'; ctx.fill(); ctx.strokeStyle = whole >= 60 ? '#8cff9a' : hot ? '#ff3e54' : '#ffffff'; ctx.lineWidth = 4; ctx.stroke();
    T(txt, 0, 4, '400 84px Anton', whole >= 60 ? '#8cff9a' : hot ? '#ff3e54' : '#ffffff', 'center'); T('PM', 150, 36, '400 18px Anton', '#9a9eaa', 'right'); ctx.restore(); ctx.globalAlpha = 1; }
  ctx.restore();
}
