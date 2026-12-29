# ------------------------------------------------------------------ 1 · cold open, a cut-in (the new flat style): the black book, its red keyhole, Minus under it
cards.append({'type': 'pill', 't0': -0.4, 't1': 1.3, 'y': 132, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 22', 'border': '#ffd43b', 'color': '#ffd43b'})
cards.append({'type': 'pill', 't0': 0.15, 't1': round(END(1) + 0.2, 2), 'y': 198, 'text': "NEW HERE? YOU'RE NOT LATE.", 'border': '#ffffff', 'color': '#ffffff'})
tBk = W(1, 3) - 0.08; tWt = W(1, 7) - 0.08; b = T[2] - 0.06
tAI = W(1, 4) - 0.1
ccut(0.0, tAI, 1, dict(bkSil=1, bkKey=0.5), z0=1.0, z1=1.1, y0=-32, cy=734, drift=3)
ccut(tAI, b, 1, dict(bkKey=K((tAI, 0.6), (tWt, 0.7), (tWt + 0.25, 1)), bkRune=K((tWt - 0.25, 0), (b, 1, 'linear'))), z0=1.5, z1=1.86, x0=24, y0=-12, cy=744, drift=3, shakes=[[round(tWt - tAI, 2), 3]])
kfx(0.0, 'boom-hit-medium', 0.8); fxg(0.05, 'heartbeat', 0.8); fxg(0.95, 'heartbeat', 0.6); kfx(tBk, 'shimmer-medium-soft', 0.5); kfx(tAI + 0.08, 'whoosh-fast-medium', 0.6); fxg(tWt, 'growl_low', 0.6); fxg(tWt + 0.02, 'lockclick', 0.7); flash(tWt, 0.12)
capt(1, [("*MINUS* FOUND", 2), ("A !BOOK!.", 2), ("AND IT WAS", 3), ("*WAITING* FOR HIM.", 3)])

# ------------------------------------------------------------------ 2 · TikTok, Nate: Minus takes the powers of anyone he kills. In the gold cave, by the thief's ashes: his wisp rises
a = T[2] - 0.06; tKl = W(2, 11) - 0.08; b = T[3] - 0.06
C2 = CAVE22(gsA=K((a + 0.25, 0), (a + 0.8, 1)), gsR=K((a + 0.25, 0), (tKl + 0.3, 1)), mnGrin=0.3)
scut(a, b, *ASHC, 270, 570, 68, 78, C2, cy=835)
cards.append({'type': 'comment', 't0': round(T[2], 2), 't1': round(b - 0.05, 2), 'y': 296, 'user': 'Nate', 'plat': 'TIKTOK', 'noAt': 1, 'likes': 3, 'text': 'Minus should have the powers of anyone he kills'})
fxg(T[2], 'pop', 0.6); fxg(a + 0.25, 'ghost', 0.5); kfx(a + 0.3, 'shimmer-medium-soft', 0.4); fxg(tKl, 'impact', 0.4)
capt(2, [("*NATE* ON TIKTOK", 3), ("SAYS *MINUS* TAKES", 3), ("THE !POWERS!", 2), ("OF ANYONE", 2), ("HE !KILLS!.", 2)])

# ------------------------------------------------------------------ 3 · the wisp flows into his keyhole; the thief could vanish: now Minus can (he fades, then stands on the other side of the satchel)
a = T[3] - 0.06; tAs = W(3, 6) - 0.08; tVa = W(3, 10) - 0.08; tNw = W(3, 11) - 0.08; tMn = W(3, 14) - 0.08; b = T[4] - 0.06; tAb = tAs + 0.35
C3 = CAVE22(gsA=K((a, 1), (tAb + 0.7, 1), (tAb + 0.85, 0)), gsU=K((tAb, 0), (tAb + 0.8, 1)), mnKey=K((tAb + 0.3, 0), (tAb + 0.8, 1), (tNw, 1), (tNw + 0.3, 0)),
            mnInv=K((tNw, 0), (tNw + 0.5, 1), (tMn + 0.1, 1), (tMn + 0.35, 0)), mnPx=K((tNw + 0.55, MNF[0]), (tNw + 0.56, MNF2[0])), mnPy=K((tNw + 0.55, MNF[1]), (tNw + 0.56, MNF2[1])),
            mnF=K((tNw + 0.55, -1), (tNw + 0.56, 1)), mnGrin=K((a, 0.3), (tMn, 0.3), (tMn + 0.3, 1)))
tIn = round((tAb + 0.8) * 30) / 30; tCl = round(tAb + 0.1, 2)
scut(a, tCl, *ASHC, 270, 570, 76, 82, C3, cy=835)
scut(tCl, tVa - 0.06, MNF[0], MNF[1], -84.2, 270, 560, 132, 158, M(C3, dict(anSpd=K((tCl, 0.5), (tIn, 0.9), (tIn + 0.3, 0)), anSx=270, anSy=540, anImp=K((tCl, 0), (tIn - 0.002, 0), (tIn, 1), (tIn + 2 / 30 - 0.002, 1), (tIn + 2 / 30, 0)))), cy=835, shakes=[[round(tIn - tCl, 2), 5]])
scut(tVa - 0.06, b, *ASHC, 270, 570, 78, 84, C3, cy=835)
cards.append({'type': 'pill', 't0': round(tVa, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'STOLEN POWER: VANISH', 'sub': 'IDEA BY NATE (TIKTOK)', 'border': '#b48cff', 'color': '#d6c4ff'})
kfx(tIn, 'reverse-whoosh-medium-strong', 0.9); fxg(tIn, 'impact', 0.6); kfx(tIn, 'boom-hit-medium', 1.0); kfx(tCl + 0.02, 'whoosh-fast-soft', 0.5); flash(tIn + 2 / 30, 0.2); fxg(tVa, 'pop', 0.4); kfx(tNw, 'appear-poof', 0.8); kfx(tMn + 0.1, 'appear-materialise', 0.6); fxg(tMn + 0.22, 'pop', 0.5)
capt(3, [("SO HE WENT BACK", 4), ("TO THE *ASHES*.", 3), ("THE THIEF", 2), ("COULD !VANISH!...", 2), ("NOW,", 1), ("SO CAN *MINUS*.", 3)])

# ------------------------------------------------------------------ 4 · Instagram, _nik_razini_: magic learned from a mysterious book. It is in the thief's satchel
a = T[4] - 0.06; tBg = W(4, 3) - 0.08; tNk = W(4, 5) - 0.08; tMy = W(4, 11) - 0.08; tBo = W(4, 13) - 0.08; b = T[5] - 0.06
AT2 = dict(mnPx=MNF2[0], mnPy=MNF2[1], mnF=1)
C4 = CAVE22(**AT2, bgO=K((tBg + 0.1, 0), (tBg + 0.55, 1)), bgGl=K((tBg + 0.3, 0), (tBg + 0.8, 1)), bkA=K((tMy, 0), (tMy + 0.2, 1)), bkX=BAG[0], bkY=BAG[1], bkZ=K((tMy, 0.45), (tBo + 0.35, 1.9)), bkK=K((tMy, 0.6), (tBo + 0.35, 1.3)),
            bkGw=K((tMy, 0.5), (tBo, 0.6), (tBo + 0.25, 1)))
scut(a, b, *BAGC, 270, 600, 74, 92, C4, cy=830, shakes=[[round(tBo - a, 2), 3]])
cards.append({'type': 'comment', 't0': round(tNk - 0.25, 2), 't1': round(tBo - 0.1, 2), 'y': 300, 'user': '_nik_razini_', 'plat': 'INSTAGRAM', 'likes': 15,
              'text': 'Hè have: space manipolazione, reality manipulation and chaos control and he can create barriers using magic learned from a mysterious book'})
cards.append({'type': 'pill', 't0': round(tBo, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'A MYSTERIOUS BOOK', 'sub': 'IDEA BY @_NIK_RAZINI_', 'border': '#ff3b45', 'color': '#ff6a6a'})
kfx(tBg + 0.1, 'foley-fabric-touch', 0.8); fxg(tBg + 0.35, 'orb', 0.5); fxg(tNk - 0.25, 'pop', 0.6); kfx(tMy, 'transform-grow', 0.5); kfx(tMy + 0.1, 'shimmer-long-soft', 0.6); fxg(tBo, 'impact', 0.6); fxg(tBo + 0.02, 'growl_low', 0.5); flash(tBo, 0.2)
capt(4, [("AND IN THE", 3), ("THIEF'S *BAG*...", 2), ("*NIK RAZINI*", 2), ("ON INSTAGRAM", 2), ("CALLED IT.", 2), ("A !MYSTERIOUS!", 2), ("!BOOK!.", 1)])

# ------------------------------------------------------------------ 5 · new here? (the Day 18 take): Zero on the wall, Minus beside him with the book · 6 · 109 likes: 1,140 XP
NOW = WALL22()
a, b = T[5] - 0.06, W(5, 4) - 0.06
scut(a, b, *ZWALL, 270, 600, 96, 104, NOW, cy=760)
cards.append({'type': 'intro', 't0': round(W(5, 2) - 0.05, 2), 't1': round(b, 2), 'y': 330, 'name': 'ZERO', 'sub': "THE GOBLIN. THAT'S ME.", 'col': '#c9a6ff', 'side': 'left'})
kfx(a + 0.08, 'whoosh-medium-medium', 0.6); fxg(W(5, 2) - 0.05, 'impact', 0.4)
c = T[6] - 0.06
scut(b, c, *GW(0, 6.0, 3.2), 270, 560, 20, 22, NOW, cy=820)
cards.append({'type': 'rules', 't0': round(W(5, 5) - 0.05, 2), 't1': round(c - 0.05, 2), 'y': 320, 'head': 'THE RULES', 'r1': '1 LIKE OR 1 FOLLOW = +1 XP', 's1': 'ZERO GROWS WITH YOU',
              'r2': 'TOP COMMENT = MY NEXT MOVE', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
kfx(b + 0.09, 'whoosh-fast-medium', 0.6); fxg(W(5, 5) - 0.05, 'pop', 0.5)
capt(5, [("NEW HERE?", 2), ("I'M *ZERO*.", 2), ("EVERY *LIKE*", 2), ("AND EVERY *FOLLOW*", 3), ("MAKES ME STRONGER.", 3), ("THE *TOP COMMENT*", 3), ("BUILDS MY DUNGEON.", 3)])
a, b = T[6] - 0.06, T[7] - 0.06
tL = W(6, 0) - 0.05; tX = W(6, 4) - 0.05
scut(a, b, *ZWALL, 270, 600, 84, 92, M(NOW, zglow=K((a, 0.4), (tX, 0.4), (tX + 0.4, 1), (b, 0.8))), cy=760, shakes=[[round(tX - a, 2), 3]])
cards.append({'type': 'count', 't0': round(tL, 2), 't1': round(tX - 0.08, 2), 'y': 300, 'n': 109, 'from': 0, 'dur': 0.9, 'suffix': '', 'sub': 'LIKES', 'color': '#ff6a8a'})
cards.append({'type': 'pill', 't0': round(tX, 2), 't1': round(b - 0.05, 2), 'y': 300, 'text': '1,140 / 2,000 XP', 'sub': '+109 XP', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(tL, 'ding', 0.6); fxg(tL + 0.05, 'sparkle', 0.5); fxg(tX, 'impact', 0.7); fxg(tX + 0.1, 'sparkle', 0.6); flash(tX, 0.3)
capt(6, [("*109* LIKES.", 4), ("*1,140* XP!", 7)])

# ------------------------------------------------------------------ 7 · the book has a keyhole (cut-in), so does Minus (on the wall, a red thread between the two); then no voice for 2.7 s:
#                                                                      the lock turns, the cover cracks with light, the book opens, the pages fly, THE CLUE stays 0.5 s (the Legendary Hero, a red keyhole on his chest), chapter I
a = T[7] - 0.06; tKh = W(7, 4) - 0.06; tSo = W(7, 5) - 0.12; e7 = END(7); tU = round(e7 + 0.55, 2); tOp = round((tU + 0.75) * 30) / 30; tc = round(tOp + 0.62, 3); tCh = round(tc + 0.5, 3); b = T[8] - 0.06
ccut(a, tSo, 1, dict(bkKey=K((a, 0.6), (tKh, 0.6), (tKh + 0.2, 1)), bkRune=1), z0=1.3, z1=1.62, x0=0, y0=-20, x1=24, y1=-26, cy=742)
S7 = WALL22(bkH=0, mnF=1, mnKey=K((tSo, 0.2), (tSo + 0.35, 1)), bkGA=1, bkGx=1.95, bkGz=7.72, bkBeam=K((e7 - 0.2, 0), (e7 + 0.4, 1)), bkGw=K((tSo, 0.6), (e7 + 0.4, 1)))
scut(tSo, tU, *GW(1.42, 1.75, 7.55), 270, 560, 118, 136, S7, cy=800, shakes=[[round(e7 + 0.4 - tSo, 2), 2]])
ccut(tU, tOp, 1, dict(bkKey=1, bkRune=1, bkTurn=K((tU + 0.06, 0), (tU + 0.4, 1, 'back')), bkCrk=K((tU + 0.34, 0), (tOp, 1))), z0=1.55, z1=1.9, x0=24, y0=-26, cy=742, shakes=[[0.36, 4]])
tSoM = W(8, 3) - 0.28                                                                      # "so Minus..."
OPEN = dict(bkO=1, bkSil=1, bkKey=0.2, bkFlip=K((tOp, 0), (tc - 0.02, 5, 'linear'), (tCh, 5), (tCh + 0.3, 7, 'linear')), bkPg=K((tOp, 1), (tCh + 0.14, 1), (tCh + 0.15, 2)),
            bkCa=K((tOp, 0), (tc - 0.14, 0), (tc - 0.02, 1), (tCh, 1), (tCh + 0.04, 0), (tCh + 0.26, 0), (tCh + 0.4, 1)), bkInk=K((tCh + 0.4, 0), (W(8, 2) + 0.5, 1)),
            anImp=K((tOp, 2), (tOp + 0.066, 2), (tOp + 0.067, 3), (tOp + 0.1, 3), (tOp + 0.101, 0)), anSx=270, anSy=440)
ccut(tOp, tSoM, 1, OPEN, z0=1.04, z1=1.13, x0=0, y0=-12, cy=742, shakes=[[0.0, 6]])
cards.append({'type': 'pill', 't0': round(W(8, 2) - 0.05, 2), 't1': round(tSoM - 0.05, 2), 'y': 182, 'text': 'CHAPTER 1: BARRIERS', 'sub': 'MAGIC BY @_NIK_RAZINI_', 'border': '#b48cff', 'color': '#d6c4ff'})
fxg(a + 0.05, 'orb', 0.5); fxg(tKh, 'heartbeat', 0.7); fxg(tSo, 'heartbeat', 0.6); kfx(tSo + 0.05, 'whoosh-fast-soft', 0.5); fxg(e7 - 0.2, 'zap', 0.25); kfx(e7 + 0.4, 'shimmer-short-bright', 0.5)
kfx(tU + 0.01, 'whoosh-fast-medium', 0.5); fxg(tU + 0.38, 'lockclick', 1.0); kfx(tU + 0.4, 'cinematic-metal-big', 0.8); kfx(tOp, 'riser-1s-strong', 0.9); fxg(tU + 0.4, 'crack', 0.6)
kfx(tOp, 'cinematic-drum-big', 2.6); kfx(tOp, 'boom-hit-strong', 2.0); kfx(tOp + 0.02, 'shimmer-long-bright', 1.0); flash(tOp + 0.1, 0.35)
for i in range(5): kfx(tOp + 0.1 + i * 0.105, 'foley-paper-touch' if i % 2 else 'appear-flip-quick', 0.75)
fxg(tc, 'heartbeat', 0.4); fxg(tc + 0.02, 'zap', 0.12)
for i in range(2): kfx(tCh + 0.06 + i * 0.13, 'appear-flip-quick' if i else 'foley-paper-touch', 0.75)
kfx(tCh + 0.42, 'writing-pen-draw', 0.5); fxg(W(8, 2), 'impact', 0.5); kfx(W(8, 2) + 0.05, 'shimmer-medium-sparkle', 0.5)
capt(7, [("THE BOOK HAS", 3), ("A !KEYHOLE!.", 2), ("SO DOES", 2), ("*MINUS*.", 1)])

# ------------------------------------------------------------------ 8 · chapter I: barriers. A cut-in slides over the gate, Minus rises over the wall and casts: a dome of hexagons over the whole dungeon (the spectacle)
tPut = W(8, 5) - 0.06; tD = round(tPut + 1.5, 2); b = T[9] - 0.06
UP = dict(mnG=0, mnQ=1, mnFly=1, mnBob=1, mnF=-1, bkH=1, bkHO=1)
R8 = WALL22(**UP, mnQx=K((tSoM, 0.95), (tPut, 0.25)), mnQy=K((tSoM, 1.75), (tPut, 2.1)), mnQz=K((tSoM, 7.3), (tPut + 0.2, 9.9)), mnCast=K((tSoM, 0.3), (tPut, 1)),
            ciA=K((tSoM, 1), (tPut - 0.14, 1), (tPut - 0.02, 0)), ciU=K((tSoM, 0), (tSoM + 0.34, 1)))
scut(tSoM, tPut, *GW(0.5, 2.0, 8.6), 270, 520, 50, 44, R8, cy=830)
AIR = dict(UP, mnQx=0.25, mnQy=2.1, mnQz=9.9, mnCast=1)
DM = WALL22(**AIR, brA=K((tPut, 0), (tD, 1, 'linear')), brFl=K((tD - 0.12, 0), (tD, 1), (tD + 0.24, 0)), zpop=K((tD - 0.3, 1), (tD - 0.1, 1.12), (tD + 0.2, 1)))
scut(tPut, tD + 0.25, *GW(0.3, 2.0, 8.8), 270, 520, 44, 17.2, DM, cy=830, end=(*GW(0, 4.5, 4.3), 270, 540), shakes=[[0.0, 4], [round(tD - tPut, 2), 6]])
scut(tD + 0.25, b, *GW(0, 4.5, 4.3), 270, 540, 17.2, 16.6, WALL22(**AIR, **DOME), cy=830)
cards.append({'type': 'pill', 't0': round(tD + 0.1, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'THE BARRIER', 'sub': 'OVER THE WHOLE DUNGEON', 'border': '#b48cff', 'color': '#d6c4ff'})
kfx(tSoM + 0.2, 'whoosh-medium-hard', 0.8); fxg(tSoM + 0.3, 'shing', 0.6); kfx(tD, 'riser-2s-strong', 1.1); kfx(tPut, 'whoosh-slow-hard', 0.7); fxg(tPut, 'orb', 0.7)
kfx(tD, 'boom-drop-medium', 2.6); kfx(tD, 'cinematic-drum-big', 1.8); kfx(tD + 0.02, 'shimmer-long-sparkle', 1.1); fxg(tD, 'shing', 0.5); flash(tD, 0.45)
capt(8, [("*CHAPTER 1*:", 2), ("!BARRIERS!.", 1), ("SO *MINUS*", 2), ("PUT ONE...", 2), ("OVER MY *WHOLE*", 3), ("*DUNGEON*.", 1)])

# ------------------------------------------------------------------ 9 · far away the Legendary Hero saw it; he draws a bow, one shot; the arrow in flight (cut-in, speed lines);
#                                                                      it hits the barrier (impact frames: white, negative, black) and shatters · 10 · "It shattered." then almost silence
VST20 = dict(dg=1, dgVista=1, tilt23=0, fg23='dust', fgn23=0.5)
def vcut20(t0, t1, z0, z1, st=None, y0=0, y1=0, **kw): cut(t0, [[0, 0, y0, z0], [round(t1 - t0, 3), 0, y1, z1, 'sine']], night=0, noHud=True, drift=5, push=0, set=dict(VST20, **(st or {})), **kw)
a = T[9] - 0.06; tSaw = W(9, 5) - 0.08; tAnd = W(9, 7) - 0.14; e9 = END(9); tRel = round(e9 + 0.15, 2); tFl = round(tRel + 0.42, 2); tG = round(e9 + 1.55, 2); tHit = round((e9 + 1.95) * 30) / 30; b = T[10] - 0.06
vcut20(a, tAnd, 1.08, 1.26, dict(lgGlow=1, lgDome=1, lgEyes=K((a, 0.25), (tSaw, 0.25), (tSaw + 0.2, 1))), y0=6, y1=20, cy=775)
cards.append({'type': 'pill', 't0': round(W(9, 2), 2), 't1': round(tAnd - 0.1, 2), 'y': 150, 'text': 'THE LEGENDARY HERO', 'sub': 'HE SAW IT', 'border': '#ef5a4a', 'color': '#ffd43b'})
VB = dict(VST20, lgGlow=1, lgDome=1, lgEyes=1, lgBow=1, lgShot=K((tRel, 0), (tRel + 0.5, 1, 'linear')))
cut(tAnd, [[0, 54, 20, 1.2], [round(tFl - tAnd, 3), 64, 26, 1.32, 'sine']], night=0, noHud=True, drift=4, push=0, set=VB, cy=775, shakes=[[round(tRel - tAnd, 2), 3]])
ccut(tFl, tG, 2, dict(arZ=K((tFl, 0), (tG, 1, 'linear')), anSpd=0.9, anSx=432, anSy=652), z0=1.02, z1=1.3, x0=-20, y0=10, x1=-36, y1=0, cy=830, shakes=[[0.0, 3]])
tI = [tHit, tHit + 2 / 30, tHit + 4 / 30, tHit + 5 / 30]
G9 = WALL22(**AIR, **DOME, arU=K((tG, 0.3), (tHit, 1, 'linear')), brHit=K((tHit, 0), (tHit + 1.3, 1)), arBrk=K((tHit, 0), (tHit + 1.25, 1)), brFl=K((tHit, 1), (tHit + 0.4, 0)),
            anImp=K((tG, 0), (tI[0] - 0.002, 0), (tI[0], 2), (tI[1] - 0.002, 2), (tI[1], 1), (tI[2] - 0.002, 1), (tI[2], 3), (tI[3] - 0.002, 3), (tI[3], 0)), anSx=HITP[0], anSy=HITP[1])
tQ = round(END(10) + 0.3, 2)
scut(tG, tQ, *GW(-5.46, 7.45, 7.245), 340, 540, 27, 24.5, G9, cy=830, end=(*GW(-2.4, 5.6, 5.6), 270, 520), shakes=[[round(tHit - tG, 2), 9], [round(tHit - tG + 0.3, 2), 4]])
c = T[11] - 0.06                                                                           # almost silence: Minus shuts the book and grins, Zero stares
scut(tQ, c, *ZWALL, 270, 600, 84, 90, WALL22(**DOME, bkH=1, bkHO=K((tQ, 1), (tQ + 0.3, 1), (tQ + 0.36, 0)), mnGrin=K((tQ, 0.4), (tQ + 0.5, 1)), zpop=K((tQ, 1.1), (tQ + 0.4, 1))), cy=760)
fxg(a + 0.1, 'whoosh', 0.5); fxg(tSaw, 'shing', 0.6); fxg(tSaw + 0.25, 'horn', 0.5); flash(tSaw, 0.15); kfx(tAnd + 0.05, 'whoosh-fast-medium', 0.5); kfx(tAnd + 0.25, 'transform-stretch', 0.35)
kfx(tRel, 'zip-out-hard', 0.9); kfx(tRel, 'swish-hard', 0.8); fxg(tRel, 'zap', 0.2); kfx(tFl, 'whoosh-slow-hard', 0.8); kfx(tHit, 'riser-1s-strong', 1.2); fxg(tFl + 0.1, 'heartbeat', 0.6); fxg(tFl + 0.75, 'heartbeat', 0.7)
kfx(tHit, 'cinematic-thunder-big', 2.6); kfx(tHit, 'impact-deep-hard', 2.6); kfx(tHit + 0.03, 'cinematic-metal-big', 1.1); kfx(tHit + 0.08, 'appear-burst', 1.5); kfx(tHit + 0.12, 'shimmer-long-bright', 1.1); flash(tHit + 6 / 30, 0.3)
kfx(tQ + 0.36, 'foley-wood-touch', 0.9); fxg(tQ + 0.36, 'thud2', 0.6)
capt(9, [("FAR AWAY,", 2), ("THE !LEGENDARY HERO!", 3), ("SAW IT.", 2), ("AND HE TOOK", 3), ("!1 SHOT!.", 2)])
capt(10, [("IT !SHATTERED!.", 2)])

# ------------------------------------------------------------------ 11 · three chapters are still locked: space, reality, chaos (cut-in: the seals light one by one, their keyholes glint). Every chapter needs a key: Zero's red key glints
a = T[11] - 0.06; tS, tR, tC = W(11, 5) - 0.06, W(11, 6) - 0.06, W(11, 7) - 0.06; tAn = W(11, 8) - 0.1; tKey = W(11, 11) - 0.1; b = T[12] - 0.06
CH = dict(bkO=1, bkSil=1, bkKey=0.2, bkFlip=K((a, 7), (a + 0.24, 8, 'linear')), bkPg=3, bkCa=K((a, 0), (a + 0.2, 0), (a + 0.34, 1)), bkL1=K((tS, 0), (tS + 0.4, 1)), bkL2=K((tR, 0), (tR + 0.4, 1)), bkL3=K((tC, 0), (tC + 0.4, 1)),
          bkGlint=K((tAn, 0), (tKey + 0.1, 1, 'linear')))
ccut(a, tKey, 1, CH, z0=1.1, z1=1.22, x0=30, y0=-10, x1=44, cy=746, shakes=[[round(tS - a, 2), 2], [round(tR - a, 2), 2], [round(tC - a, 2), 3]])
scut(tKey, b, *GW(0.25, 1.75, 7.9), 270, 600, 104, 118, WALL22(**DOME, zKeyG=K((tKey + 0.12, 0), (tKey + 0.3, 1), (b, 0.7)), zglow=1, mnGrin=0.4), cy=770)
kfx(a + 0.06, 'appear-flip-quick', 0.8); fxg(W(11, 4), 'chain', 0.5)
for tt, nm in ((tS, 'shimmer-short-soft'), (tR, 'shimmer-short-bright'), (tC, 'shimmer-short-sparkle')): fxg(tt, 'ding', 0.6); kfx(tt + 0.02, nm, 0.6); fxg(tt, 'lockclick', 0.5)
fxg(tC, 'growl_low', 0.5); fxg(tAn + 0.2, 'tick', 0.4); fxg(tAn + 0.5, 'tick', 0.4); fxg(tAn + 0.8, 'tick', 0.4); fxg(tKey + 0.12, 'shing', 0.7); kfx(tKey + 0.14, 'shimmer-medium-sparkle', 0.6)
capt(11, [("*3 CHAPTERS*", 2), ("ARE STILL !LOCKED!.", 3), ("*SPACE*.", 1), ("*REALITY*.", 1), ("!CHAOS!.", 1), ("AND EVERY CHAPTER", 3), ("NEEDS A !KEY!.", 3)])

# ------------------------------------------------------------------ 12 · one day left: tomorrow he arrives · 13 · the vote: space, reality or chaos? · 14 · new here? follow
a = T[12] - 0.06; tOne = W(12, 2) + 0.05; tTm = W(12, 3) - 0.08; b = T[13] - 0.06
vcut20(a, b, 1.16, 1.42, dict(lgGlow=1, lgEyes=1, lgDome=1), y0=12, y1=30, cy=775)
cards.append({'type': 'herobox', 't0': round(a + 0.1, 2), 't1': round(b - 0.1, 2), 'y': 205, 'from': 2, 'to': 1, 'flipAt': round(tOne - a - 0.1, 2), 'label0': 'HE ARRIVES IN', 'unit0': 'DAYS', 'unit': 'DAY LEFT'})
fxg(a + 0.1, 'pop', 0.5); fxg(tOne, 'tick', 0.6); kfx(tOne + 0.02, 'boom-hit-strong', 0.9); flash(tOne, 0.3); fxg(tTm, 'horn', 0.5); fxg(W(12, 5), 'heartbeat', 0.6)
capt(12, [("!1 DAY! LEFT.", 3), ("TOMORROW...", 1), ("HE !ARRIVES!.", 2)])
D = round(END(14) + 2.6, 2)
a = T[13] - 0.06; d_ = T[14] - 0.06
END22 = WALL22(**DOME, bkH=1, bkHO=1)
scut(a, d_, *GW(0.4, 2.6, 5.6), 270, 620, 40, 33, M(END22, mnCast=0.5), cy=830)
cards.append({'type': 'vote', 't0': round(W(13, 1) - 0.05, 2), 't1': round(d_ - 0.05, 2), 'y': 300, 's': 0.8, 'l1': 'WHICH CHAPTER FIRST?', 'l2': '*SPACE, REALITY OR CHAOS?*', 'pill': 'MOST LIKED COMMENT WINS'})
fxg(W(13, 1) - 0.05, 'impact', 0.5); fxg(W(13, 7), 'ding', 0.4); fxg(W(13, 8), 'ding', 0.4); fxg(W(13, 10), 'ding', 0.4)
capt(13, [("SO WHICH *CHAPTER*", 3), ("DOES *MINUS*", 2), ("OPEN FIRST?", 2), ("*SPACE*,", 1), ("*REALITY*,", 1), ("OR !CHAOS!?", 2), ("*YOU* DECIDE.", 2), ("THE MOST LIKED", 3), ("COMMENT WINS.", 2)])
scut(d_, D, *GW(-1.2, 6.2, 4.0), 270, 560, 17.6, 18.4, M(END22), cy=760)
cards.append({'type': 'rules', 't0': round(T[14] - 0.05, 2), 't1': round(END(14) + 0.25, 2), 'y': 320, 'head': 'NEW HERE?', 'r1': '1 LIKE OR 1 FOLLOW = +1 XP', 's1': 'ZERO GROWS WITH YOU',
              'r2': 'TOP COMMENT = MY NEXT MOVE', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
cards.append({'type': 'endcard', 't0': round(END(14) + 0.3, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 22', 'pill': 'FOLLOW FOR DAY 23'})
fxg(T[14] - 0.05, 'pop', 0.5); fxg(END(14) + 0.3, 'impact', 0.6)
capt(14, [("NEW HERE?", 2), ("*FOLLOW*.", 1), ("TOMORROW,", 1), ("*YOU* DECIDE.", 2)])
