# ------------------------------------------------------------------ 1 · cold open: the gold egg cracks, light pours out, two red eyes inside: it's hatching, two days early
cards.append({'type': 'pill', 't0': -0.4, 't1': 1.3, 'y': 132, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 21', 'border': '#ffd43b', 'color': '#ffd43b'})
cards.append({'type': 'pill', 't0': 0.15, 't1': round(END(1) + 0.2, 2), 'y': 198, 'text': "NEW HERE? YOU'RE NOT LATE.", 'border': '#ffffff', 'color': '#ffffff'})
tHa = W(1, 3) - 0.08; tEa = W(1, 6) - 0.08; tNot = W(1, 9) - 0.08; b = T[2] - 0.06
X1 = EGG21(geCr=K((0, 0.15), (tHa, 0.3), (tEa + 0.3, 1)), geLt=K((0, 0.1), (tEa + 0.3, 0.9), (tNot, 0.25)), mnX=K((0, 0.2), (tEa, 0.4), (tNot, 1)), mnEye=K((tNot, 0), (tNot + 0.12, 1)), geWob=K((0, 0.4), (tEa, 1)))
scut(0.0, b, *EGGXC, 270, 470, 92, 124, X1, cy=820, hud=False, shakes=[[round(tHa, 2), 3], [round(tEa, 2), 4], [round(tNot, 2), 4]])
fxg(0.0, 'crack', 0.7); fxg(0.05, 'heartbeat', 0.8); fxg(tHa, 'crack', 0.8); fxg(tEa, 'crack', 0.9); fxg(tEa + 0.05, 'riser_s', 0.5); fxg(tNot, 'growl_low', 0.8); fxg(tNot + 0.02, 'impact', 0.6); flash(tEa, 0.2); flash(tNot, 0.2)
capt(1, [("MY EGG IS !HATCHING!...", 4), ("*2 DAYS* EARLY.", 3), ("AND IT'S", 2), ("!NOT! A DRAGON.", 3)])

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


# ------------------------------------------------------------------ 4 · the Legendary Hero sent a thief (v1 take 7) · 5 · new here? · 6 · 162 likes · 7 · the creep (v1 take 8) · 8 · he touched the incubator (v1 take 9)
# ------------------------------------------------------------------ 7 · the Legendary Hero didn't wait: he sent a thief · 8 · past the bell, all the way down
VST20 = dict(dg=1, dgVista=1, tilt23=0, fg23='dust', fgn23=0.5)
def vcut20(t0, t1, z0, z1, st=None, y0=0, y1=0, **kw): cut(t0, [[0, 0, y0, z0], [round(t1 - t0, 3), 0, y1, z1, 'sine']], night=0, noHud=True, drift=5, push=0, set=dict(VST20, **(st or {})), **kw)
a = T[4] - 0.06; tLg = W(4, 2) - 0.08; tTh = W(4, 10) - 0.08; b = T[5] - 0.06
vcut20(a, tTh, 1.12, 1.3, dict(lgGlow=K((tLg, 0), (tLg + 0.3, 1)), lgEyes=K((tLg + 0.3, 0), (tLg + 0.5, 1))), y0=10, y1=24, cy=775)
cards.append({'type': 'pill', 't0': round(tLg, 2), 't1': round(tTh - 0.1, 2), 'y': 150, 'text': 'THE LEGENDARY HERO', 'sub': "HE DIDN'T WAIT", 'border': '#ef5a4a', 'color': '#ffd43b'})
scut(tTh, b, *GW(0, 9.8, 1.6), 270, 560, 40, 44, NIGHT21(thA=K((tTh, 0), (tTh + 0.3, 1)), thG=0.02), cy=820)
cards.append({'type': 'pill', 't0': round(tTh + 0.05, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'A THIEF', 'sub': 'FOR MY EGG', 'border': '#ff6a6a', 'color': '#ff6a6a'})
fxg(a + 0.1, 'whoosh', 0.5); fxg(tLg, 'shing', 0.7); fxg(tLg + 0.3, 'horn', 0.5); flash(tLg, 0.2); fxg(tTh, 'hush', 0.6); fxg(tTh + 0.05, 'tick', 0.4)
capt(4, [("BUT THE !LEGENDARY HERO!", 4), ("DIDN'T WAIT.", 2), ("TONIGHT, HE SENT", 3), ("A !THIEF!...", 2), ("FOR MY *EGG*.", 3)])
NOW = NIGHT21()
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

a = T[7] - 0.06; tDn = W(7, 7) - 0.08; b = T[8] - 0.06
scut(a, tDn, *GW(0, 5.0, 2.0), 270, 560, 32, 36, NIGHT21(thA=1, thG=K((a, 0.05), (tDn, 0.95, 'linear'))), cy=820)
scut(tDn, b, *CAVEW, 270, 520, 27, 30, EGG21(inGlow=0.6, thA=1, thC=K((tDn, 0), (b + 0.4, 0.8, 'linear'))), cy=820)
for tt in (a + 0.3, a + 0.9, a + 1.5, a + 2.1): fxg(tt, 'knock', 0.15)
fxg(W(7, 6), 'bell', 0.12); fxg(tDn, 'whoosh', 0.35); fxg(tDn + 0.3, 'heartbeat', 0.4)
capt(7, [("NO *TORCH*.", 2), ("NO *SOUND*.", 2), ("PAST THE BELL...", 3), ("ALL THE WAY !DOWN!.", 4)])

a = T[8] - 0.06; tTo = W(8, 1) - 0.08; tWk = W(8, 7) - 0.08; tB = END(8) + 0.2; b = T[9] - 0.06
TO = EGG21(thA=1, thC=K((a, 0.8), (tTo, 1)), thT=K((tTo, 0), (tTo + 0.4, 1)), mnX=K((tWk, 0), (tWk + 0.3, 0.8)), mnEye=K((tWk, 0), (tWk + 0.15, 1)), mnSeal=K((tWk, 0), (tWk + 0.4, 1)),
           inGlow=K((a, 0.6), (tWk, 0.6), (tWk + 0.3, 1)), geWob=K((tWk, 0.2), (tWk + 0.3, 1)))
scut(a, b, *THC, 270, 500, 48, 56, TO, cy=820, shakes=[[round(tWk - a, 2), 4]])
fxg(tTo, 'click', 0.5); fxg(tTo + 0.1, 'glitch', 0.3); fxg(tWk, 'growl', 0.8); fxg(tWk + 0.05, 'orb', 0.6); fxg(tWk + 0.1, 'riser_s', 0.5); flash(tWk, 0.2)
capt(8, [("HE *TOUCHED*", 2), ("THE INCUBATOR.", 2), ("AND THE EGG", 3), ("!WOKE! !UP!.", 2)])

# ------------------------------------------------------------------ 9 · the seal broke, the shell exploded: Minus is out (the spectacle)
a = T[9] - 0.06; tBr = W(9, 2) - 0.08; tEx = W(9, 5) - 0.08; b = T[10] - 0.06
HT = EGG21(thA=1, thC=1, thT=K((a, 1), (tEx, 1), (tEx + 0.3, 0)), mnSeal=K((a, 1), (tBr, 1), (tBr + 0.2, 0)), mnEye=K((a, 1), (tEx, 1), (tEx + 0.05, 0)),
           mnX=K((a, 0.8), (tBr, 0.8), (tEx, 0.2)), geCr=K((a, 0.4), (tBr, 0.5), (tEx, 1)), geLt=K((a, 0.4), (tBr + 0.1, 0.8), (tEx, 1)), geWob=1, inGlow=1,
           geA=K((tEx, 1), (tEx + 0.04, 0)), inBrk=K((tEx, 0), (tEx + 0.04, 1)), mnHat=K((tEx, 0), (tEx + 1.1, 1, 'linear')), mnA=K((tEx + 0.05, 0), (tEx + 0.6, 1)), mnBob=1, mnFly=1, mnF=-1)
scut(a, tEx, *THC, 270, 500, 50, 56, HT, cy=820, shakes=[[round(tBr - a, 2), 5]])
scut(tEx, b, *THC, 270, 500, 72, 60, HT, cy=820, shakes=[[0.0, 9], [0.5, 4]])
cards.append({'type': 'pill', 't0': round(tEx + 0.5, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'MINUS IS OUT', 'sub': 'HATCHED 2 DAYS EARLY', 'border': '#ff8a3d', 'color': '#ffd43b'})
fxg(tBr, 'shing', 0.7); fxg(tBr + 0.02, 'glitch', 0.4); flash(tBr, 0.25); fxg(tEx - 0.3, 'riser_s', 0.6); fxg(tEx, 'boom', 1.0); fxg(tEx + 0.02, 'crack', 0.9); fxg(tEx + 0.1, 'glitch', 0.5); fxg(tEx + 0.5, 'roar', 0.6); flash(tEx, 0.6)
capt(9, [("THE !SEAL! BROKE.", 3), ("THE SHELL", 2), ("!EXPLODED!.", 1)])

# ------------------------------------------------------------------ 10 · Minus burns the thief to ash, then grins (push in on him)
a = T[10] - 0.06; tB = W(10, 2) - 0.12; tAsh = W(10, 6) + 0.5; tFw = W(10, 12) - 0.08; b = T[11] - 0.06
MNP = (-57.4, -2.3, -85.0 + 1.45 + 0.8)
BU = HATCH(thA=1, thC=1, mnBob=1, mnFly=1, mnF=-1, inGlow=1, mnBl=K((tB, 0), (tB + 1.6, 1, 'linear')), thBurn=K((tB + 0.2, 0), (tAsh, 1)), mnGrin=K((a, 0.3), (tFw - 0.3, 0.3), (tFw, 1)), mnPuff=K((tFw, 0), (tFw + 0.9, 1, 'linear')))
scut(a, b, *THC, 270, 500, 54, 112, BU, cy=820, end=(*MNP, 270, 560), shakes=[[round(tB - a, 2), 6]])
fxg(tB, 'roar', 0.8); fxg(tB + 0.05, 'boom', 0.6); fxg(tB + 0.15, 'sizzle', 0.4); fxg(tB + 0.9, 'sizzle', 0.25); flash(tB, 0.35); fxg(tFw, 'sizzle', 0.3)
capt(10, [("AND *MINUS* !BURNED!", 3), ("THE THIEF TO ASH...", 4), ("BEFORE HE EVEN SAID", 4), ("HIS *FIRST WORD*.", 3)])
ASH = dict(thA=1, thC=1, thBurn=1)

# ------------------------------------------------------------------ 11 · then he flew: through the cave, past the dragon (who wakes), up the stairs, straight to Zero
a = T[11] - 0.06; tFl = W(11, 2) - 0.08; tDr = W(11, 6) - 0.08; tUp = W(11, 9) - 0.08; tMe = W(11, 12) - 0.08; b = T[12] - 0.06
UC = lambda t_: round(0.9 * clamp((t_ - tFl) / (tUp - tFl)), 4)                               # his place on the cave path, linear in time
FLY = HATCH(**ASH, mnFly=1, mnF=-1, mnU=K((tFl, 0), (tUp, 0.9, 'linear')), drE=K((tDr, 0), (tDr + 0.25, 1)), drSm=K((tDr, 0.5), (tDr + 0.3, 1)))
scut(a, tFl, *mnC(0), 270, 520, 60, 52, FLY, cy=820)
N = 4; ts = [tFl + (tUp - tFl) * i / N for i in range(N + 1)]
for i in range(N): scut(ts[i], ts[i + 1], *mnC(UC(ts[i])), 270, 470, 40, 40, FLY, cy=820, ease='linear', end=(*mnC(UC(ts[i + 1])), 270, 470), shakes=[[round(tDr - ts[i], 2), 3]] if ts[i] <= tDr < ts[i + 1] else None)
UG = lambda t_: round(0.82 * clamp((t_ - tUp) / (tMe - tUp)), 4)
GFL = NIGHT21(mnA=1, mnG=K((tUp, 0), (tMe, 0.82, 'linear')), mnF=-1)
ts = [tUp + (tMe - tUp) * i / 2 for i in range(3)]
for i in range(2): scut(ts[i], ts[i + 1], *mnG(UG(ts[i])), 270, 520, 26, 26, GFL, cy=820, ease='linear', end=(*mnG(UG(ts[i + 1])), 270, 520))
scut(tMe, b, *ZWALL, 270, 600, 70, 88, NIGHT21(mnA=1, mnG=K((tMe, 0.82), (tMe + 0.7, 1)), mnF=-1, zpop=K((tMe + 0.6, 1), (tMe + 0.75, 1.1), (tMe + 0.95, 1))), cy=760)
for tt in (tFl, tFl + 0.7, tFl + 1.4): fxg(tt, 'whoosh', 0.5)
fxg(tDr, 'growl', 0.6); fxg(tUp, 'whoosh', 0.6); fxg(tUp + 0.6, 'whoosh', 0.5); fxg(tMe + 0.7, 'impact', 0.5); fxg(tMe + 0.75, 'pop', 0.5)
capt(11, [("THEN HE *FLEW*.", 3), ("THROUGH THE CAVE,", 3), ("PAST THE !DRAGON!,", 3), ("UP THE STAIRS...", 3), ("STRAIGHT TO *ME*.", 3)])

# ------------------------------------------------------------------ 12 · Zero and Minus, side by side on the wall. The dungeon champion is free. Then the clue (0.5 s)
a = T[12] - 0.06; tCh = W(12, 6) - 0.08; tFr = W(12, 10) - 0.08; c = T[13] - 0.06; tq = END(12) + 0.25
scut(a, tq, *ZWALL, 270, 600, 92, 100, PERCH(zmouth=K((a, 0), (W(12, 2), 2)), mnPuff=K((tFr, 0), (tFr + 0.9, 1, 'linear')), zglow=1), cy=760, shakes=[[round(tFr - a, 2), 3]])
cards.append({'type': 'pill', 't0': round(tCh, 2), 't1': round(tq - 0.05, 2), 'y': 300, 'text': 'THE DUNGEON CHAMPION', 'sub': '@BATFREAK22 WAS RIGHT', 'border': '#ffd43b', 'color': '#ffd43b'})
fxg(W(12, 2), 'sparkle', 0.5); fxg(tCh, 'shing', 0.6); fxg(tFr, 'sizzle', 0.35); fxg(tFr + 0.05, 'horn', 0.4)
capt(12, [("*ZERO*...", 1), ("AND *MINUS*.", 2), ("*BATFREAK* WAS RIGHT.", 3), ("THE DUNGEON !CHAMPION!", 3), ("IS *FREE*.", 2)])
tc = tq + 0.2
scut(tq, c, *mnG(1.0), 270, 560, 150, 160, PERCH(zmouth=2, mnKey=K((tc - 0.04, 0), (tc, 1), (tc + 0.46, 1), (tc + 0.5, 0))), cy=760)
fxg(tq, 'heartbeat', 0.3); fxg(tc, 'zap', 0.15)

# ------------------------------------------------------------------ 13 · far away, the Legendary Hero saw the fire. 2 days. Now he's coming for both of us
a = T[13] - 0.06; tSw = W(13, 5) - 0.08; t2 = W(13, 8) + 0.05; tCo = W(13, 13) - 0.08; b = T[14] - 0.06
vcut20(a, tCo, 1.1, 1.34, dict(lgGlow=1, lgEyes=K((a, 0.3), (tSw, 0.3), (tSw + 0.2, 1))), y0=8, y1=28, cy=775)
cards.append({'type': 'herobox', 't0': round(W(13, 7), 2), 't1': round(tCo - 0.1, 2), 'y': 205, 'from': 3, 'to': 2, 'flipAt': round(t2 - W(13, 7) - 0.1, 2), 'label0': 'HE ARRIVES IN', 'unit0': 'DAYS'})
scut(tCo, b, *GW(0.3, 2.2, 6.6), 270, 600, 46, 40, PERCH(zfear=0.4, mnPuff=0), cy=760)
fxg(a + 0.1, 'whoosh', 0.5); fxg(tSw, 'shing', 0.7); fxg(tSw + 0.25, 'horn', 0.5); flash(tSw, 0.2); fxg(t2, 'tick', 0.6); fxg(t2 + 0.02, 'boom', 0.7); flash(t2, 0.25); fxg(tCo, 'heartbeat', 0.5)
capt(13, [("FAR AWAY,", 2), ("THE !LEGENDARY HERO!", 3), ("SAW THE *FIRE*.", 3), ("*2 DAYS*.", 2), ("AND NOW HE'S COMING", 4), ("FOR !BOTH! OF US.", 4)])

# ------------------------------------------------------------------ 14 · the vote · 15 · new here? follow
D = round(END(15) + 2.6, 2)
a = T[14] - 0.06; d_ = T[15] - 0.06
scut(a, d_, *GW(0.4, 2.6, 5.6), 270, 620, 40, 34, PERCH(mnPuff=K((W(14, 3), 0), (W(14, 3) + 0.9, 1, 'linear'))), cy=820)
cards.append({'type': 'vote', 't0': round(W(14, 1) - 0.05, 2), 't1': round(d_ - 0.05, 2), 'y': 300, 'l1': 'WHAT IS', 'l2': "*MINUS'S FIRST POWER?*", 'pill': 'MOST LIKED COMMENT WINS'})
fxg(W(14, 1) - 0.05, 'impact', 0.5); fxg(W(14, 3), 'sizzle', 0.25)
capt(14, [("SO WHAT'S", 2), ("*MINUS'S* FIRST !POWER!?", 3), ("*YOU* DECIDE.", 2), ("THE MOST LIKED", 3), ("COMMENT WINS.", 2)])
scut(d_, D, *GW(-1.5, 6.5, 3.6), 270, 560, 19, 20, PERCH(), cy=760)
cards.append({'type': 'rules', 't0': round(T[15] - 0.05, 2), 't1': round(END(15) + 0.25, 2), 'y': 320, 'head': 'NEW HERE?', 'r1': '1 LIKE OR 1 FOLLOW = +1 XP', 's1': 'ZERO GROWS WITH YOU',
              'r2': 'TOP COMMENT = MY NEXT MOVE', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
cards.append({'type': 'endcard', 't0': round(END(15) + 0.3, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 21', 'pill': 'FOLLOW FOR DAY 22'})
fxg(T[15] - 0.05, 'pop', 0.5); fxg(END(15) + 0.3, 'impact', 0.6)
capt(15, [("NEW HERE?", 2), ("*FOLLOW*.", 1), ("TOMORROW,", 1), ("*YOU* DECIDE.", 2)])
