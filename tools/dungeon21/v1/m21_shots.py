# ------------------------------------------------------------------ 1 · cold open: an x-ray of my egg, something curled inside, the eyes open on "not a dragon"
cards.append({'type': 'pill', 't0': -0.4, 't1': 1.3, 'y': 132, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 21', 'border': '#ffd43b', 'color': '#ffd43b'})
cards.append({'type': 'pill', 't0': 0.15, 't1': round(END(1) + 0.2, 2), 'y': 198, 'text': "NEW HERE? YOU'RE NOT LATE.", 'border': '#ffffff', 'color': '#ffffff'})
tNot = W(1, 7) - 0.08; b = T[2] - 0.06
X1 = EGG21(mnX=K((0, 0.35), (W(1, 2), 1)), mnEye=K((tNot, 0), (tNot + 0.15, 1)), geWob=K((0, 0.3), (tNot, 0.8)))
scut(0.0, b, *EGGXC, 270, 470, 96, 118, X1, cy=820, hud=False, shakes=[[round(tNot, 2), 3]])
fxg(0.0, 'heartbeat', 0.8); fxg(0.05, 'orb', 0.5); fxg(0.9, 'heartbeat', 0.6); fxg(tNot, 'growl_low', 0.8); fxg(tNot + 0.02, 'impact', 0.5); flash(tNot, 0.2)
capt(1, [("SOMETHING IS", 2), ("INSIDE MY *EGG*.", 3), ("AND IT'S", 2), ("!NOT! A DRAGON.", 3)])

# ------------------------------------------------------------------ 2 · Instagram: a sealed anti-hero (story vote, no build) · 3 · TikTok: Ed names him Minus
a = T[2] - 0.06; tSe = W(2, 8) - 0.08; tFr = W(2, 16) - 0.08; b = T[3] - 0.06
SE = EGG21(mnX=0.75, mnEye=0.6, mnSeal=K((tSe, 0), (tSe + 0.5, 1)), geWob=0.4)
scut(a, b, *INCC, 270, 520, 40, 46, SE, cy=820)
CMT = "The anti hero is sealed in the egg when it hatches the dungeon champion is released"
cards.append({'type': 'comment', 't0': round(T[2], 2), 't1': round(tFr - 0.1, 2), 'y': 296, 'user': 'batfreak22', 'plat': 'INSTAGRAM', 'likes': 27, 'text': CMT})
cards.append({'type': 'pill', 't0': round(tFr, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'A SEALED ANTI-HERO', 'sub': 'IDEA BY @BATFREAK22', 'border': '#ff8a3d', 'color': '#ff8a3d'})
fxg(T[2], 'pop', 0.6); fxg(tSe, 'lockclick', 0.6); fxg(tSe + 0.05, 'orb', 0.5); fxg(tFr, 'impact', 0.4); flash(tFr, 0.15)
capt(2, [("*BATFREAK* ON INSTAGRAM", 3), ("SAYS THE EGG HOLDS", 4), ("A !SEALED! ANTI-HERO...", 4), ("AND WHEN IT HATCHES,", 4), ("THE DUNGEON *CHAMPION*", 3), ("IS FREE.", 2)])
a = T[3] - 0.06; tMn = W(3, 12) - 0.08; b = T[4] - 0.06
NM = EGG21(mnX=1, mnEye=K((a, 0.5), (tMn, 0.5), (tMn + 0.15, 1)), mnSeal=0.6, geWob=0.3)
scut(a, b, *EGGXC, 270, 470, 104, 124, NM, cy=820, shakes=[[round(tMn - a, 2), 2]])
cards.append({'type': 'comment', 't0': round(T[3], 2), 't1': round(tMn - 0.1, 2), 'y': 296, 'user': 'ED', 'plat': 'TIKTOK', 'noAt': 1, 'likes': 2, 'badge': 'LIKED BY CREATOR', 'text': 'Inside the egg should be a half goblin half dragon called minus'})
cards.append({'type': 'pill', 't0': round(tMn, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'MINUS', 'sub': 'HALF GOBLIN, HALF DRAGON · NAMED BY ED (TIKTOK)', 'border': '#ff3b45', 'color': '#ff6a6a'})
fxg(T[3], 'pop', 0.6); fxg(tMn, 'growl', 0.6); fxg(tMn + 0.02, 'impact', 0.6); fxg(tMn + 0.1, 'sparkle', 0.5); flash(tMn, 0.25)
capt(3, [("AND *ED* ON TIKTOK", 4), ("GAVE HIM A NAME.", 4), ("HALF *GOBLIN*,", 2), ("HALF *DRAGON*...", 2), ("!MINUS!.", 1)])

# ------------------------------------------------------------------ 4 · Zero likes him · 5 · new here? (the Day 18 take) · 6 · 162 likes: 1,031 XP
NOW = NIGHT21()
a = T[4] - 0.06; b = T[5] - 0.06
scut(a, b, *ZWALL, 270, 600, 88, 96, M(NOW, zglow=K((a, 0.4), (W(4, 4), 0.9))), cy=760)
fxg(a + 0.1, 'whoosh', 0.4); fxg(W(4, 4), 'sparkle', 0.4)
capt(4, [("*ZERO*...", 1), ("AND *MINUS*.", 2), ("I LIKE HIM", 3), ("ALREADY.", 1)])
a, b = T[5] - 0.06, W(5, 4) - 0.06
scut(a, b, *ZWALL, 270, 600, 100, 108, NOW, cy=760)
cards.append({'type': 'intro', 't0': round(W(5, 2) - 0.05, 2), 't1': round(b, 2), 'y': 330, 'name': 'ZERO', 'sub': "THE GOBLIN. THAT'S ME.", 'col': '#c9a6ff', 'side': 'left'})
fxg(W(5, 2) - 0.05, 'impact', 0.4)
c = T[6] - 0.06
scut(b, c, *GW(0, 6.0, 3.2), 270, 560, 20, 22, NOW, cy=820)
cards.append({'type': 'rules', 't0': round(W(5, 5) - 0.05, 2), 't1': round(c - 0.05, 2), 'y': 320, 'head': 'THE RULES', 'r1': '1 LIKE OR 1 FOLLOW = +1 XP', 's1': 'ZERO GROWS WITH YOU',
              'r2': 'TOP COMMENT = MY NEXT MOVE', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
fxg(b, 'whoosh', 0.45); fxg(W(5, 5) - 0.05, 'pop', 0.5)
capt(5, [("NEW HERE?", 2), ("I'M *ZERO*.", 2), ("EVERY *LIKE*", 2), ("AND EVERY *FOLLOW*", 3), ("MAKES ME STRONGER.", 3), ("THE *TOP COMMENT*", 3), ("BUILDS MY DUNGEON.", 3)])
a, b = T[6] - 0.06, T[7] - 0.06
tL = W(6, 0) - 0.05; tX = W(6, 5) - 0.05
scut(a, b, *ZWALL, 270, 600, 84, 92, M(NOW, zglow=K((a, 0.4), (tX, 0.4), (tX + 0.4, 1), (b, 0.8))), cy=760, shakes=[[round(tX - a, 2), 3]])
cards.append({'type': 'count', 't0': round(tL, 2), 't1': round(tX - 0.08, 2), 'y': 300, 'n': 162, 'from': 0, 'dur': 0.9, 'suffix': '', 'sub': 'LIKES', 'color': '#ff6a8a'})
cards.append({'type': 'pill', 't0': round(tX, 2), 't1': round(b - 0.05, 2), 'y': 300, 'text': '1,031 / 2,000 XP', 'sub': '+162 XP', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(tL, 'ding', 0.6); fxg(tL + 0.05, 'sparkle', 0.5); fxg(tX, 'impact', 0.7); fxg(tX + 0.1, 'sparkle', 0.6); flash(tX, 0.3)
capt(6, [("*162* LIKES.", 5), ("*1,031* XP!", 6)])

# ------------------------------------------------------------------ 7 · the Legendary Hero didn't wait: he sent a thief · 8 · past the bell, all the way down
VST20 = dict(dg=1, dgVista=1, tilt23=0, fg23='dust', fgn23=0.5)
def vcut20(t0, t1, z0, z1, st=None, y0=0, y1=0, **kw): cut(t0, [[0, 0, y0, z0], [round(t1 - t0, 3), 0, y1, z1, 'sine']], night=0, noHud=True, drift=5, push=0, set=dict(VST20, **(st or {})), **kw)
a = T[7] - 0.06; tLg = W(7, 2) - 0.08; tTh = W(7, 10) - 0.08; b = T[8] - 0.06
vcut20(a, tTh, 1.12, 1.3, dict(lgGlow=K((tLg, 0), (tLg + 0.3, 1)), lgEyes=K((tLg + 0.3, 0), (tLg + 0.5, 1))), y0=10, y1=24, cy=775)
cards.append({'type': 'pill', 't0': round(tLg, 2), 't1': round(tTh - 0.1, 2), 'y': 150, 'text': 'THE LEGENDARY HERO', 'sub': "HE DIDN'T WAIT", 'border': '#ef5a4a', 'color': '#ffd43b'})
scut(tTh, b, *GW(0, 9.8, 1.6), 270, 560, 40, 44, NIGHT21(thA=K((tTh, 0), (tTh + 0.3, 1)), thG=0.02), cy=820)
cards.append({'type': 'pill', 't0': round(tTh + 0.05, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'A THIEF', 'sub': 'FOR MY EGG', 'border': '#ff6a6a', 'color': '#ff6a6a'})
fxg(a + 0.1, 'whoosh', 0.5); fxg(tLg, 'shing', 0.7); fxg(tLg + 0.3, 'horn', 0.5); flash(tLg, 0.2); fxg(tTh, 'hush', 0.6); fxg(tTh + 0.05, 'tick', 0.4)
capt(7, [("BUT THE !LEGENDARY HERO!", 4), ("DIDN'T WAIT.", 2), ("TONIGHT, HE SENT", 3), ("A !THIEF!...", 2), ("FOR MY *EGG*.", 3)])
a = T[8] - 0.06; tDn = W(8, 7) - 0.08; b = T[9] - 0.06
scut(a, tDn, *GW(0, 5.0, 2.0), 270, 560, 32, 36, NIGHT21(thA=1, thG=K((a, 0.05), (tDn, 0.95, 'linear'))), cy=820)
scut(tDn, b, *CAVEW, 270, 520, 27, 30, EGG21(inGlow=0.6, thA=1, thC=K((tDn, 0), (b + 0.4, 0.8, 'linear'))), cy=820)
for tt in (a + 0.3, a + 0.9, a + 1.5, a + 2.1): fxg(tt, 'knock', 0.15)
fxg(W(8, 6), 'bell', 0.12); fxg(tDn, 'whoosh', 0.35); fxg(tDn + 0.3, 'heartbeat', 0.4)
capt(8, [("NO *TORCH*.", 2), ("NO *SOUND*.", 2), ("PAST THE BELL...", 3), ("ALL THE WAY !DOWN!.", 4)])

# ------------------------------------------------------------------ 9 · he touched the incubator, the egg woke up · 10 · Minus burned him to ash (the spectacle) · the clue
a = T[9] - 0.06; tTo = W(9, 1) - 0.08; tWk = W(9, 7) - 0.08; tB = END(9) + 0.2; b = T[10] - 0.06
TO = EGG21(thA=1, thC=K((a, 0.8), (tTo, 1)), thT=K((tTo, 0), (tTo + 0.4, 1)), mnX=K((tWk, 0), (tWk + 0.3, 0.8)), mnEye=K((tWk, 0), (tWk + 0.15, 1)), mnSeal=K((tWk, 0), (tWk + 0.4, 1)),
           inGlow=K((a, 0.6), (tWk, 0.6), (tWk + 0.3, 1)), geWob=K((tWk, 0.2), (tWk + 0.3, 1)))
scut(a, tB, *THC, 270, 500, 48, 56, TO, cy=820, shakes=[[round(tWk - a, 2), 4]])
fxg(tTo, 'click', 0.5); fxg(tTo + 0.1, 'glitch', 0.3); fxg(tWk, 'growl', 0.8); fxg(tWk + 0.05, 'orb', 0.6); fxg(tWk + 0.1, 'riser_s', 0.5); flash(tWk, 0.2)
capt(9, [("HE *TOUCHED*", 2), ("THE INCUBATOR.", 2), ("AND THE EGG", 3), ("!WOKE! !UP!.", 2)])
a = T[10] - 0.06; tBu = W(10, 8) - 0.08; b = END(10) + 0.35
BU = EGG21(thA=1, thC=1, thT=K((a, 1), (tB + 0.2, 0)), mnX=0.8, mnEye=1, mnSeal=1, inGlow=1, geWob=0.8, mnBl=K((tB, 0), (tB + 0.9, 0.45), (tBu + 0.2, 0.55), (tBu + 1.0, 1)),
           thBurn=K((tB + 0.3, 0), (tBu, 0.55), (b, 1)))
scut(tB, b, *THC, 270, 500, 50, 62, BU, cy=820, shakes=[[0.0, 6], [round(tBu - tB, 2), 5]])
fxg(tB, 'roar', 0.85); fxg(tB + 0.02, 'boom', 0.8); fxg(tB + 0.1, 'sizzle', 0.4); fxg(tB + 0.8, 'sizzle', 0.25); fxg(tBu, 'boom', 0.35); fxg(tBu + 0.1, 'sizzle', 0.25); flash(tB, 0.45); flash(tBu, 0.3)
capt(10, [("*MINUS* ISN'T", 2), ("EVEN BORN YET...", 3), ("AND HE STILL", 3), ("!BURNED! HIM", 2), ("TO ASH.", 2)])
ASH = dict(thA=1, thC=1, thBurn=1)
c = T[11] - 0.06; tc = b + 0.35                                                            # the clue: a red keyhole on Minus's chest (0.5 s)
scut(b, c, *EGGXC, 270, 470, 112, 120, EGG21(**ASH, mnX=1, mnEye=K((b, 1), (c, 0.4)), mnSeal=K((b, 1), (c, 0.5)), inGlow=0.8, mnKey=K((tc - 0.05, 0), (tc, 1), (tc + 0.45, 1), (tc + 0.5, 0))), cy=820)
fxg(b + 0.1, 'heartbeat', 0.35); fxg(tc, 'zap', 0.15)

# ------------------------------------------------------------------ 11 · two days left: the egg hatches, the hero arrives, same day · 12 · the vote · 13 · new here? follow
a = T[11] - 0.06; t2 = W(11, 0) + 0.05; tHr = W(11, 6) - 0.08; b = T[12] - 0.06
scut(a, tHr, *INCC, 270, 520, 38, 44, EGG21(**ASH, mnX=0.35, mnSeal=0.5, inGlow=1, geWob=K((a, 0.3), (tHr, 0.8))), cy=820)
vcut20(tHr, b, 1.2, 1.36, dict(lgGlow=1, lgEyes=1), y0=16, y1=30, cy=775)
cards.append({'type': 'herobox', 't0': round(a + 0.1, 2), 't1': round(b - 0.1, 2), 'y': 205, 'from': 3, 'to': 2, 'flipAt': round(t2 - a - 0.1, 2), 'label0': 'HE ARRIVES IN', 'unit0': 'DAYS'})
fxg(a + 0.1, 'pop', 0.5); fxg(t2, 'tick', 0.6); fxg(t2 + 0.02, 'boom', 0.8); flash(t2, 0.3); fxg(tHr, 'shing', 0.6); fxg(tHr + 0.3, 'horn', 0.5)
capt(11, [("*2 DAYS* LEFT.", 3), ("THE EGG *HATCHES*.", 3), ("THE !HERO! ARRIVES.", 3), ("SAME DAY.", 2)])
D = round(END(13) + 2.6, 2)
a = T[12] - 0.06; d_ = T[13] - 0.06
scut(a, d_, *CAVEW, 270, 520, 30, 28, EGG21(**ASH, mnX=0.5, mnEye=0.8, mnSeal=0.6, inGlow=1, geWob=0.5), cy=820)
cards.append({'type': 'vote', 't0': round(W(12, 1) - 0.05, 2), 't1': round(d_ - 0.05, 2), 'y': 300, 'l1': 'WHO WINS?', 'l2': '*MINUS OR THE HERO?*', 'pill': 'MOST LIKED COMMENT WINS'})
fxg(W(12, 1) - 0.05, 'impact', 0.5)
capt(12, [("SO WHO *WINS*?", 3), ("*MINUS*...", 1), ("OR THE !LEGENDARY HERO!?", 4), ("*YOU* DECIDE.", 2), ("THE MOST LIKED", 3), ("COMMENT WINS.", 2)])
scut(d_, D, *GW(-1.5, 6.5, 3.6), 270, 560, 19, 20, NIGHT21(), cy=760)
cards.append({'type': 'rules', 't0': round(T[13] - 0.05, 2), 't1': round(END(13) + 0.25, 2), 'y': 320, 'head': 'NEW HERE?', 'r1': '1 LIKE OR 1 FOLLOW = +1 XP', 's1': 'ZERO GROWS WITH YOU',
              'r2': 'TOP COMMENT = MY NEXT MOVE', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
cards.append({'type': 'endcard', 't0': round(END(13) + 0.3, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 21', 'pill': 'FOLLOW FOR DAY 22'})
fxg(T[13] - 0.05, 'pop', 0.5); fxg(END(13) + 0.3, 'impact', 0.6)
capt(13, [("NEW HERE?", 2), ("*FOLLOW*.", 1), ("TOMORROW,", 1), ("*YOU* DECIDE.", 2)])
