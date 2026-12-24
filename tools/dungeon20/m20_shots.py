# ------------------------------------------------------------------ 1 · cold open (a flash-forward): under the bell, the heroes, purple-eyed, kill each other
cards.append({'type': 'pill', 't0': -0.4, 't1': 1.3, 'y': 132, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 20', 'border': '#ffd43b', 'color': '#ffd43b'})
cards.append({'type': 'pill', 't0': 0.15, 't1': round(END(1) + 0.2, 2), 'y': 198, 'text': "NEW HERE? YOU'RE NOT LATE.", 'border': '#ffffff', 'color': '#ffffff'})
tK1 = W(1, 7) - 0.1                                                                        # "killed"
OPEN = OUT20(blA=1, gtDoor=0, blSw=1, blRing=K((0, 1), (tK1, 0.6)), hrA=1, hrW=1, hrHyp=1, hrFight=1, hrDie=K((tK1, 0), (END(1) + 0.3, 0.34)))
scut(0.0, T[2] - 0.06, *FIGHT, 270, 560, 40, 46, OPEN, cy=820, hud=False, shakes=[[0.0, 3], [round(tK1, 2), 4]])
fxg(0.0, 'toll', 0.9); fxg(0.05, 'clash', 0.6); fxg(0.6, 'clang', 0.5); fxg(1.3, 'zap', 0.4); fxg(tK1, 'clash', 0.7); fxg(tK1 + 0.1, 'impact', 0.5); flash(tK1, 0.25); fxg(W(1, 10) - 0.05, 'clang', 0.5)
capt(1, [("THE HEROES", 2), ("CAME TO !KILL! ME.", 4), ("THEY !KILLED!", 2), ("EACH OTHER", 2), ("*INSTEAD*.", 1)])

# ------------------------------------------------------------------ 2 · Instagram: a hidden bell in my hall (BUILD #24) · 3 · "about my voice": the ghost borrowed it
a = T[2] - 0.06; tO = W(2, 4) - 0.1; tBl = W(2, 6) - 0.05; TB24 = W(2, 9) - 0.03; b = T[3] - 0.06
BL = OUT20(gtDoor=K((a, 1), (tO, 1), (tO + 0.7, 0)), blA=K((tBl, 0), (tBl + 0.9, 1)), blSw=K((tBl, 0.2), (TB24, 0.6), (b, 0.25)), blRing=K((W(2, 11), 0), (W(2, 11) + 0.2, 0.5), (W(2, 17), 0.5), (b, 0)))
scut(a, b, *DOORW, 270, 600, 34, 38, BL, cy=820)
CMT = "What with the new voice? Anyways i want a hidden bell in the hall of he dungeon that hypnotizes all the heroes heard it to turn on each other until they go for themselves because of the huger to kill"
cards.append({'type': 'comment', 't0': round(T[2], 2), 't1': round(TB24 - 0.1, 2), 'y': 296, 'user': 'jerv_mojs', 'plat': 'INSTAGRAM', 'likes': 15, 'text': CMT, 'tsize': 13})
cards.append({'type': 'pill', 't0': round(TB24, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'BUILD #24 · THE HIDDEN BELL', 'sub': 'IDEA BY @JERV_MOJS', 'border': '#c9a6ff', 'color': '#c9a6ff'})
fxg(T[2], 'pop', 0.6); fxg(tO, 'creak', 0.6); fxg(tBl, 'chain', 0.6); fxg(TB24, 'bell', 0.5); fxg(TB24, 'impact', 0.4); flash(TB24, 0.2); fxg(W(2, 11), 'toll', 0.35)
capt(2, [("*JERV* ON INSTAGRAM", 3), ("WANTED A HIDDEN *BELL*", 4), ("IN MY HALL...", 3), ("THAT TURNS EVERY HERO", 4), ("WHO HEARS IT", 3), ("AGAINST THE !OTHERS!.", 3)])
a = T[3] - 0.06; tTb = W(3, 10) - 0.05; b = T[4] - 0.06
VO = OUT20(blA=1, ghA=K((a, 1), (tTb + 0.4, 1), (b, 0)), ghS=K((a, 1.55), (tTb, 1.55), (b, 3.4)), ghD=1.9, ghH=K((a, 7.9), (tTb, 8.1), (b, 9.2)), ghK=K((a, 0.75), (tTb, 0.75), (tTb + 0.15, 0.6), (b, 0.55)), ghScream=K((a, 0.1), (tTb, 0.1), (tTb + 0.1, 0.8), (tTb + 0.6, 0.2)))
scut(a, b, *ZWALL, 270, 600, 86, 92, M(VO, zglow=K((tTb, 0.3), (tTb + 0.2, 0.9), (b, 0.5))), cy=760, shakes=[[round(tTb - a, 2), 2]])
fxg(a + 0.1, 'ghost', 0.4); fxg(tTb, 'whoosh', 0.5); fxg(tTb + 0.05, 'pop', 0.5)
capt(3, [("AND *JERV*,", 2), ("ABOUT MY *VOICE*?", 3), ("THE *GHOST* BORROWED IT.", 4), ("I TOOK IT *BACK*.", 4)])

# ------------------------------------------------------------------ 4 · TikTok: a magic incubator (BUILD #25) · 5 · one problem: no egg · 6 · then the gold dragon moved
a = T[4] - 0.06; tI = W(4, 7) - 0.1; TB25 = W(4, 8) + 0.35; b = T[5] - 0.06
INB = IN20(inB=K((tI, 0), (TB25, 1)), inGlow=K((TB25, 0), (TB25 + 0.4, 0.6)))
scut(a, b, *INCC, 270, 520, 30, 34, INB, cy=820, shakes=[[round(tI - a, 2), 3]])
cards.append({'type': 'comment', 't0': round(T[4], 2), 't1': round(TB25 - 0.1, 2), 'y': 296, 'user': 'Jim the juggler', 'plat': 'TIKTOK', 'noAt': 1, 'likes': 3, 'badge': 'FIRST COMMENT', 'text': 'add a magic incubator to speed up the egg hatching'})
cards.append({'type': 'pill', 't0': round(TB25, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'BUILD #25 · THE MAGIC INCUBATOR', 'sub': 'IDEA BY JIM THE JUGGLER (TIKTOK)', 'border': '#5ef2ff', 'color': '#5ef2ff'})
fxg(T[4], 'pop', 0.6); fxg(tI, 'hammer', 0.6); fxg(tI + 0.5, 'hammer', 0.5); fxg(TB25 - 0.2, 'orb', 0.6); fxg(TB25, 'impact', 0.4); fxg(TB25 + 0.05, 'sparkle', 0.5); flash(TB25, 0.2)
capt(4, [("*JIM THE JUGGLER*", 3), ("ON TIKTOK, AGAIN:", 3), ("A MAGIC *INCUBATOR*,", 3), ("TO MAKE AN EGG", 4), ("HATCH *FASTER*.", 2)])
a = T[5] - 0.06; b = T[6] - 0.06
scut(a, b, *INCC, 270, 520, 34, 37, IN20(inB=1, inGlow=0.5, dgLab=[bub((INCC[0], INCC[1], INCC[2] + 3.6), '?', a + 0.3, b - 0.05, dx=0, dy=-20, size=40, bg='#ffffff', col='#2a1a4a')]), cy=820)
fxg(a + 0.3, 'pop', 0.5)
capt(5, [("ONE *PROBLEM*.", 2), ("I DIDN'T HAVE", 3), ("AN !EGG!.", 2)])
a = T[6] - 0.06; tM = W(6, 4) - 0.1; tE = tM + 0.9; b = T[7] - 0.06
MV = IN20(inB=1, inGlow=0.5, drX=K((tM, 0), (tM + 1.1, 4.4)), drZ=K((tM, 0), (tM + 0.4, 0.5), (tM + 1.1, 0)), drE=K((tM - 0.4, 0), (tM - 0.2, 1)), geA=K((tE - 0.3, 0), (tE, 1)), drSm=K((tM, 0.4), (tM + 0.3, 1), (b, 0.6)))
scut(a, b, *CAVEW, 270, 520, 26, 30, MV, cy=820, shakes=[[round(tM - a, 2), 5]])
cards.append({'type': 'pill', 't0': round(tE + 0.1, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'SHE WAS SITTING ON AN EGG', 'border': '#ffd43b', 'color': '#ffd43b'})
fxg(tM - 0.3, 'growl', 0.6); fxg(tM, 'rumble', 0.9); fxg(tE, 'sparkle', 0.7); fxg(tE + 0.05, 'ding', 0.5); flash(tE, 0.25)
capt(6, [("THEN THE", 2), ("*GOLD DRAGON*", 2), ("MOVED.", 1)])

# ------------------------------------------------------------------ 7 · new here? (the Day 18 take) · 8 · 113 likes: 869 XP · the egg goes into the incubator (no words)
NOW = OUT20(blA=1)
a, b = T[7] - 0.06, W(7, 4) - 0.06
scut(a, b, *ZWALL, 270, 600, 100, 108, NOW, cy=760)
cards.append({'type': 'intro', 't0': round(W(7, 2) - 0.05, 2), 't1': round(b, 2), 'y': 330, 'name': 'ZERO', 'sub': "THE GOBLIN. THAT'S ME.", 'col': '#c9a6ff', 'side': 'left'})
fxg(W(7, 2) - 0.05, 'impact', 0.4)
c = T[8] - 0.06
scut(b, c, *GW(0, 6.0, 3.2), 270, 560, 20, 22, NOW, cy=820)
cards.append({'type': 'rules', 't0': round(W(7, 5) - 0.05, 2), 't1': round(c - 0.05, 2), 'y': 320, 'head': 'THE RULES', 'r1': '1 LIKE OR 1 FOLLOW = +1 XP', 's1': 'ZERO GROWS WITH YOU',
              'r2': 'TOP COMMENT = 1 BUILD', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
fxg(b, 'whoosh', 0.45); fxg(W(7, 5) - 0.05, 'pop', 0.5)
capt(7, [("NEW HERE?", 2), ("I'M *ZERO*.", 2), ("EVERY *LIKE*", 2), ("AND EVERY *FOLLOW*", 3), ("MAKES ME STRONGER.", 3), ("THE *TOP COMMENT*", 3), ("BUILDS MY DUNGEON.", 3)])
a, b = T[8] - 0.06, END(8) + 0.3
tL = W(8, 0) - 0.05; tX = W(8, 5) - 0.05
scut(a, b, *ZWALL, 270, 600, 84, 92, M(NOW, zglow=K((a, 0.4), (tX, 0.4), (tX + 0.4, 1), (b, 0.8))), cy=760, shakes=[[round(tX - a, 2), 3]])
cards.append({'type': 'count', 't0': round(tL, 2), 't1': round(tX - 0.08, 2), 'y': 300, 'n': 113, 'from': 0, 'dur': 0.9, 'suffix': '', 'sub': 'LIKES', 'color': '#ff6a8a'})
cards.append({'type': 'pill', 't0': round(tX, 2), 't1': round(b - 0.05, 2), 'y': 300, 'text': '869 / 2,000 XP', 'sub': '+113 XP', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(tL, 'ding', 0.6); fxg(tL + 0.05, 'sparkle', 0.5); fxg(tX, 'impact', 0.7); fxg(tX + 0.1, 'sparkle', 0.6); flash(tX, 0.3)
capt(8, [("*113* LIKES.", 5), ("*869* XP!", 6)])
tF = b; c = T[9] - 0.06
FL = IN20(**EGGON, inGlow=K((tF, 0.5), (c, 1)), geIn=K((tF + 0.2, 0), (c - 0.3, 1)))
scut(tF, c, *CAVEW, 270, 520, 27, 29, FL, cy=820)
fxg(tF + 0.2, 'orb', 0.6); fxg(tF + 0.25, 'whoosh', 0.4); fxg(c - 0.35, 'ding', 0.5); fxg(c - 0.3, 'sparkle', 0.5)

# ------------------------------------------------------------------ 9 · 11:59: torches on the road, six heroes, they want my red key
a = T[9] - 0.06; tTo = W(9, 3) - 0.1; tSx = W(9, 7) - 0.06; tKy = W(9, 15) - 0.06; b = T[10] - 0.06
ROAD = OUT20(blA=1, hrA=K((tTo, 0), (tTo + 0.5, 1)), hrT=1, hrW=K((a, 0), (b, 0.3, 'linear')))
scut(a, tSx, *GW(0, 13.0, 2.0), 270, 560, 24, 26, ROAD, cy=820)
scut(tSx, tKy, *GW(0, 11.2, 1.6), 270, 560, 36, 40, ROAD, cy=820)
cards.append({'type': 'pill', 't0': round(tSx + 0.05, 2), 't1': round(tKy - 0.05, 2), 'y': 228, 'text': '6 HEROES', 'sub': '11:59 PM', 'border': '#ff6a6a', 'color': '#ff6a6a'})
scut(tKy, b, *ZWALL, 270, 600, 92, 100, OUT20(blA=1, zglow=K((tKy, 0.3), (tKy + 0.4, 1))), cy=760)
cards.append({'type': 'pill', 't0': round(tKy + 0.05, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'THEY WANT THE RED KEY', 'border': '#ff3b45', 'color': '#ff3b45'})
fxg(a + 0.1, 'tick', 0.4); fxg(tTo, 'whoosh', 0.4); fxg(tSx, 'march', 0.6); fxg(tSx + 0.05, 'pop', 0.4); fxg(tKy, 'lockclick', 0.6); fxg(tKy + 0.05, 'sparkle', 0.5)
capt(9, [("*11:59*.", 3), ("TORCHES ON THE ROAD.", 4), ("SIX !HEROES!...", 2), ("AND THEY ALL WANTED", 4), ("ONE THING:", 2), ("MY *RED KEY*.", 3)])

# ------------------------------------------------------------------ 10 · combat 1: my guards draw their swords, the heroes cut right through them · 11 · combat 2: the ghost screams, they don't run
a = T[10] - 0.06; tDr = W(10, 2) - 0.1; tH = W(10, 5) - 0.06; tCt = W(10, 7) - 0.06; b = T[11] - 0.06
G1 = OUT20(blA=1, hrA=1, hrT=1, hrW=K((a, 0.3), (tH, 0.36), (b, 0.42)), gdDraw=K((a, 0.2), (tDr, 0.2), (tDr + 0.4, 1)), hrG=K((tH - 0.2, 0), (tH, 1), (b - 0.2, 1), (b, 0)),
           gdFill=K((tCt, 1), (b - 0.1, 0.25)), spG=K((tCt, 1), (b - 0.3, 1), (b, 0)))
scut(a, b, *GW(0, 7.4, 2.0), 270, 560, 32, 36, G1, cy=820, shakes=[[round(tH - a, 2), 3], [round(tCt - a, 2), 4], [round(tCt + 0.7 - a, 2), 3]])
for i_, tt in enumerate([tH, tH + 0.35, tH + 0.7, tCt, tCt + 0.3, tCt + 0.6, tCt + 0.9]): fxg(tt, 'clash' if i_ % 2 == 0 else 'clang', 0.6)
fxg(tDr, 'clang', 0.5); fxg(tCt + 0.2, 'ghost', 0.35); flash(tCt, 0.2)
capt(10, [("MY *GUARDS*", 2), ("DREW THEIR SWORDS.", 3), ("THE HEROES", 2), ("!CUT! RIGHT", 2), ("THROUGH THEM.", 2)])
a = T[11] - 0.06; tSc = W(11, 2) - 0.1; b = T[12] - 0.06
G2 = OUT20(blA=1, hrA=1, hrT=1, hrW=K((a, 0.42), (b, 0.62)), gdFill=0.25, spG=0, ghA=K((a, 0), (a + 0.3, 1), (b - 0.3, 1), (b, 0.2)), ghS=0, ghD=K((a, 4.2), (b, 3.4)), ghH=K((a, 2.4), (tSc, 3.2)), ghK=K((a, 0.9), (tSc, 1.25)),
           ghScream=K((a, 0.2), (tSc, 0.2), (tSc + 0.2, 1), (b, 0.8)), hrFear=K((tSc, 0), (tSc + 0.2, 0.7), (b, 0.3)))
scut(a, b, *GW(0, 6.2, 2.6), 270, 560, 28, 31, G2, cy=820, shakes=[[round(tSc - a, 2), 5]])
fxg(a + 0.1, 'whoosh', 0.4); fxg(tSc, 'ghost', 1.0); fxg(tSc + 0.05, 'impact', 0.5); flash(tSc, 0.2); fxg(W(11, 3), 'march', 0.5)
capt(11, [("THE *GHOST*", 2), ("!SCREAMED!.", 1), ("THEY DIDN'T", 2), ("EVEN *RUN*.", 2)])

# ------------------------------------------------------------------ 12 · so I opened the doors, I let them in · 13 · the bell rang · combat 3: they turn on each other (no words) · the hidden clue
a = T[12] - 0.06; tOp = W(12, 2) - 0.1; b = T[13] - 0.06
LET = OUT20(blA=1, hrA=1, hrT=1, hrW=K((a, 0.62), (tOp + 0.6, 0.66), (b, 1)), gdFill=0.25, spG=0, gtDoor=K((tOp, 1), (tOp + 0.9, 0)), blSw=0.1)
scut(a, b, *GW(0, 4.6, 2.6), 270, 560, 30, 33, LET, cy=820)
fxg(tOp, 'creak', 0.7); fxg(tOp + 0.6, 'slam', 0.3); fxg(W(12, 6), 'march', 0.5)
capt(12, [("SO I *OPENED*", 3), ("THE DOORS.", 2), ("AND I LET", 3), ("THEM *IN*.", 2)])
a = T[13] - 0.06; tR = W(13, 3) - 0.05; b = END(13) + 0.25
RG = OUT20(blA=1, gtDoor=0, gdFill=0.25, spG=0, hrA=1, hrT=1, hrW=1, blSw=K((tR, 0.1), (tR + 0.2, 1)), blRing=K((tR, 0), (tR + 0.15, 1)), hrHyp=K((tR + 0.1, 0), (tR + 0.5, 1)))
scut(a, b, *DOORW, 270, 600, 36, 40, RG, cy=820, shakes=[[round(tR - a, 2), 4]])
fxg(tR, 'toll', 1.0); fxg(tR + 0.05, 'impact', 0.5); flash(tR, 0.3)
capt(13, [("THEN THE BELL", 3), ("!RANG!.", 1)])
tQ = T[14] - 0.06; tB = tQ - 1.0; c = tB
FT = OUT20(blA=1, gtDoor=0, gdFill=0.25, spG=0, blSw=1, blRing=K((b, 1), (c, 0.7)), hrA=1, hrT=1, hrW=1, hrHyp=1, hrFight=K((b, 0), (b + 0.3, 1)), hrDie=K((b + 0.9, 0), (c - 0.1, 1)))
scut(b, c, *FIGHT, 270, 560, 40, 48, FT, cy=820, shakes=[[0.0, 3], [1.2, 3], [2.2, 4], [round(c - 0.4 - b, 2), 5]])
for i_, tt in enumerate([b + 0.35, b + 0.8, b + 1.3, b + 1.75, b + 2.3, b + 2.8]): fxg(tt, 'clash' if i_ % 2 == 0 else 'clang', 0.6)
for tt in [b + 1.0, b + 1.9, b + 2.6]: fxg(tt, 'zap', 0.35)
fxg(c - 0.4, 'impact', 0.7); flash(c - 0.4, 0.3)
tc = tB + 0.25                                                                             # the clue: on the bell, a small keyhole glows red (0.5 s)
scut(tB, tQ, *BELLC, 270, 600, 62, 66, OUT20(blA=1, gtDoor=0, gdFill=0.25, spG=0, blSw=0.5, blRing=0.3, blKey=K((tc - 0.05, 0), (tc, 1), (tc + 0.45, 1), (tc + 0.5, 0)), hrA=1, hrW=1, hrDie=1), cy=820)
fxg(tB, 'bell', 0.35); fxg(tc, 'zap', 0.2)

# ------------------------------------------------------------------ 14 · nobody made it out · 15 · the egg cracked · 16 · the vote · 17 · new here? follow
AFTER = dict(blA=1, gtDoor=0, gdFill=1, spG=1, hrA=1, hrW=1, hrDie=1)                    # the spirits are back in their armors
a, b = T[14] - 0.06, T[15] - 0.06
scut(a, b, *GW(0, 4.2, 2.2), 270, 560, 36, 32, OUT20(**AFTER, blSw=0.3), cy=820)
capt(14, [("*NOBODY*", 1), ("MADE IT OUT.", 3), ("NOT *ONE*.", 2)])

# ------------------------------------------------------------------ 18 · why the Legendary Hero comes in 3 days (Tony, 23 Dec): the incubator makes the egg hatch in 3 days, and he hunts dragons
a = T[18] - 0.06; tH3 = W(18, 12) - 0.06; tLg = W(18, 14) - 0.08; tLg2 = W(18, 16) - 0.06; t80 = W(18, 20) - 0.08; t3 = W(18, 31) - 0.05; b = T[15] - 0.06
scut(a, tLg, *INCC, 270, 520, 36, 42, IN20(**EGGON, inGlow=1, geIn=1, geWob=K((a, 0.3), (tH3, 0.8)), geLt=K((a, 0), (tH3, 0.25))), cy=820, shakes=[[round(tH3 - a, 2), 2]])
cards.append({'type': 'pill', 't0': round(tH3, 2), 't1': round(tLg - 0.05, 2), 'y': 228, 'text': 'IT HATCHES IN 3 DAYS', 'border': '#ffd43b', 'color': '#ffd43b'})
fxg(a + 0.1, 'heartbeat', 0.5); fxg(tH3, 'tick', 0.6); fxg(tH3 + 0.02, 'impact', 0.4)
VST20 = dict(dg=1, dgVista=1, tilt23=0, fg23='dust', fgn23=0.5)
def vcut20(t0, t1, z0, z1, st=None, y0=0, y1=0, **kw): cut(t0, [[0, 0, y0, z0], [round(t1 - t0, 3), 0, y1, z1, 'sine']], night=0, noHud=True, drift=5, push=0, set=dict(VST20, **(st or {})), **kw)
vcut20(tLg, b, 1.1, 1.36, dict(lgGlow=K((tLg2, 0), (tLg2 + 0.3, 1)), lgEyes=K((tLg2 + 0.3, 0), (tLg2 + 0.5, 1))), y0=10, y1=30, cy=775)
cards.append({'type': 'pill', 't0': round(tLg2, 2), 't1': round(t80 - 0.1, 2), 'y': 150, 'text': 'THE LEGENDARY HERO', 'sub': 'HE HUNTS DRAGONS', 'border': '#ef5a4a', 'color': '#ffd43b'})
cards.append({'type': 'herobox', 't0': round(t80, 2), 't1': round(b - 0.1, 2), 'y': 205, 'from': 80, 'to': 3, 'flipAt': round(t3 - t80, 2), 'label0': 'HE ARRIVES IN', 'unit0': 'DAYS'})
fxg(tLg, 'whoosh', 0.5); fxg(tLg2, 'shing', 0.7); fxg(tLg2 + 0.02, 'impact', 0.6); flash(tLg2, 0.3); fxg(tLg2 + 0.4, 'horn', 0.6); fxg(t80, 'pop', 0.5); fxg(t3, 'tick', 0.6); fxg(t3 + 0.02, 'boom', 0.9); flash(t3, 0.35)
capt(18, [("BUT THE *INCUBATOR*", 3), ("DIDN'T JUST", 2), ("SPEED UP THE EGG.", 4), ("IT HATCHES", 2), ("IN *3 DAYS*...", 3), ("AND THE !LEGENDARY HERO!", 4), ("HUNTS *DRAGONS*.", 2), ("SO HE'S NOT COMING", 4), ("IN *80 DAYS* ANYMORE.", 4), ("HE'S COMING IN !3!.", 4)])
a = T[15] - 0.06; tCr = W(15, 6) - 0.1; c = T[16] - 0.06
CR = IN20(**EGGON, inGlow=1, geIn=1, geWob=K((a, 0.2), (tCr, 1), (c, 0.4)), geCr=K((tCr, 0), (tCr + 0.5, 1)), geLt=K((tCr, 0), (tCr + 0.6, 1)))
scut(a, c, *INCC, 270, 520, 40, 48, CR, cy=820, shakes=[[round(tCr - a, 2), 5]])
fxg(a + 0.2, 'heartbeat', 0.5); fxg(tCr, 'crack', 1.0); fxg(tCr + 0.05, 'impact', 0.5); fxg(tCr + 0.1, 'sparkle', 0.7); flash(tCr, 0.35)
capt(15, [("AND IN THE", 3), ("*INCUBATOR*...", 1), ("THE EGG", 2), ("!CRACKED!.", 1)])
D = round(END(17) + 2.6, 2)
d_ = T[17] - 0.06
scut(c, d_, *CAVEW, 270, 520, 30, 28, IN20(**EGGON, inGlow=1, geIn=1, geWob=0.5, geCr=1, geLt=1), cy=820)
cards.append({'type': 'vote', 't0': round(W(16, 1) - 0.05, 2), 't1': round(d_ - 0.05, 2), 'y': 300, 'l1': 'THE EGG CRACKED.', 'l2': "*WHAT'S INSIDE?*", 'pill': 'MOST LIKED COMMENT WINS'})
fxg(W(16, 1) - 0.05, 'impact', 0.5)
capt(16, [("WHAT'S *INSIDE*?", 2), ("*YOU* DECIDE.", 2), ("THE MOST LIKED", 3), ("COMMENT WINS.", 2)])
scut(d_, D, *GW(-1.5, 6.5, 3.6), 270, 560, 19, 20, OUT20(**AFTER, blSw=0.2), cy=760)
cards.append({'type': 'rules', 't0': round(T[17] - 0.05, 2), 't1': round(END(17) + 0.25, 2), 'y': 320, 'head': 'NEW HERE?', 'r1': '1 LIKE OR 1 FOLLOW = +1 XP', 's1': 'ZERO GROWS WITH YOU',
              'r2': 'TOP COMMENT = MY NEXT MOVE', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
cards.append({'type': 'endcard', 't0': round(END(17) + 0.3, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 20', 'pill': 'FOLLOW FOR DAY 21'})
fxg(T[17] - 0.05, 'pop', 0.5); fxg(END(17) + 0.3, 'impact', 0.6)
capt(17, [("NEW HERE?", 2), ("*FOLLOW*.", 1), ("TOMORROW,", 1), ("*YOU* DECIDE.", 2)])
