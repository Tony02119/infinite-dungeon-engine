# ------------------------------------------------------------------ 1 · cold open: the Legendary Hero RUNS, every monster of the dungeon behind him (flat cut-in); "never runs": the calm walk of yesterday
t1b = W(1, 3) - 0.1; t1c = W(1, 5) - 0.08; t1r = W(1, 7) - 0.04; b = T[2] - 0.06
ccut4(0.0, t1b, 1, dict(chNear=K((0, 0.0), (t1b, 0.6))), z0=1.0, z1=1.07, cy=740, shakes=[[0.0, 4], [0.55, 4], [1.1, 4]])
ccut3(t1b, t1c, 2, dict(hfBg=1, hfWalk=1), z0=0.74, z1=0.82, x0=-30, y0=150, y1=168, cy=800)
ccut4(t1c, b, 1, dict(chNear=K((t1c, 0.5), (b, 1.6)), anSpd=K((t1r, 0), (t1r + 0.05, 0.9)), anSx=400, anSy=560), z0=1.08, z1=1.22, x0=10, x1=26, cy=740, shakes=[[0.0, 5], [round(t1r - t1c, 2), 9]])
cards.append({'type': 'slam', 't0': -0.12, 't1': round(b - 0.1, 2), 'y': 196, 'l1': 'INFINITE DUNGEON · DAY 24', 'l2': 'NOW HE RUNS', 'size': 74, 'col2': '#ffd43b'})
fxg(0.0, 'roar', 1.0); fxg(0.02, 'march', 0.9); kfx(0.05, 'whoosh-fast-hard', 1.0); kfx(0.06, 'impact-deep-hard', 1.6); fxg(0.5, 'march', 0.8); fxg(0.7, 'growl_low', 0.7); fxg(1.0, 'heartbeat', 0.9); kfx(t1b, 'whoosh-fast-medium', 0.7); fxg(t1b + 0.1, 'march', 0.4)
kfx(t1c, 'whoosh-fast-hard', 1.0); fxg(t1c + 0.02, 'roar', 0.9); fxg(t1c + 0.05, 'march', 1.0); kfx(t1r, 'riser-1s-strong', 1.0); kfx(t1r, 'cinematic-slam-big', 2.0); fxg(t1r + 0.1, 'growl', 0.7); flash(t1r, 0.25)
capt(1, [("THE *LEGENDARY HERO*", 3), ("NEVER !RUNS!.", 2), ("TONIGHT...", 1), ("HE !RAN!.", 2)])

# ------------------------------------------------------------------ 2 · Instagram, jacopo.dm12: every creature in the dungeon evolves, even Zero (chaos is open since yesterday: this is the answer to the vote)
a = T[2] - 0.06; tHud = a; t2b = W(2, 8) - 0.1; t2c = W(2, 14) - 0.14; b = T[3] - 0.06
PG5 = dict(bkO=1, bkSil=0, bkKey=0.2, bkPg=5, bkCa=1, bkL2=1, bkUn2=1, bkL3=1, bkUn3=1)                 # the page of the chapters, as yesterday left it: REALITY and CHAOS are open
NEW = OUT23(DOME, HOUT, lhD=14.5, k23A=1, zKey=0)
ccut(a, t2b, 1, M(PG5), z0=1.2, z1=1.5, x0=52, y0=-96, x1=92, y1=-40, cy=800)
scut(t2b, t2c, *PZ(108, 0.4), 270, 560, 15.5, 17.5, IN23(), cy=850)
cards.append({'type': 'comment', 't0': round(W(2, 0) - 0.05, 2), 't1': round(t2c - 0.04, 2), 'y': 236, 'user': 'jacopo.dm12', 'plat': 'INSTAGRAM', 'likes': 50, 'text': 'Make every creature in the daungeon evolve,even Zero'})
scut(t2c, b, *ZWALL, 270, 600, 92, 102, M(NEW, zmouth=3, zears=-1, zfear=0.6, zlooky=-1, mnGrin=K((t2c, 0), (t2c + 0.3, 0.8))), cy=790, shakes=[[0.05, 3]])
fxg(a + 0.05, 'orb', 0.6); fxg(W(2, 0) - 0.05, 'pop', 0.6); fxg(W(2, 6), 'growl_low', 0.7); fxg(W(2, 6) + 0.05, 'heartbeat', 0.8); kfx(t2b + 0.02, 'whoosh-medium-medium', 0.7); fxg(t2b + 0.3, 'rumble', 0.5); kfx(t2c + 0.02, 'whoosh-fast-medium', 0.6); fxg(t2c + 0.12, 'pop', 0.5)
capt(2, [("*JACOPO* ON", 2), ("INSTAGRAM TOLD ME", 3), ("WHAT !CHAOS! DOES:", 3), ("*EVERY* CREATURE", 2), ("IN MY DUNGEON", 3), ("!EVOLVES!.", 1), ("*EVEN ME*.", 2)])

# ------------------------------------------------------------------ 3 · TikTok, ED: two more keys, written by REALITY · 4 · one for the book, one for Minus
a = T[3] - 0.06; t3b = W(3, 4) - 0.1; tW3 = round(W(3, 7), 3); tK3 = round(WE(3, 11) + 0.1, 3); b = T[4] - 0.06; t4m = W(4, 4) - 0.1; e4 = T[5] - 0.06
scut(a, t3b, *ZWALL, 300, 610, 84, 92, M(NEW, zears=1, zlooky=0, zglow=0.6, mnGrin=0.6), cy=790)
ccut(t3b, tK3, 1, dict(bkO=1, bkSil=0, bkKey=0.2, bkPg=6, bkFlip=K((t3b, 8), (t3b + 0.24, 9, 'linear')), bkCa=K((t3b, 0), (t3b + 0.2, 0), (t3b + 0.32, 1)), rwS=K((t3b + 0.45, 0), (tW3, 1, 'linear')), rwW=K((tW3, 0), (tK3 - 0.06, 1, 'linear'))),
     z0=1.12, z1=1.3, x0=40, y0=-70, x1=72, y1=-76, cy=800, shakes=[[round(tK3 - t3b - 0.06, 2), 4]])
cards.append({'type': 'comment', 't0': round(W(3, 1) - 0.1, 2), 't1': round(tK3 - 0.05, 2), 'y': 226, 'user': 'ED', 'plat': 'TIKTOK', 'noAt': 1, 'likes': 4, 'text': 'We should use the reality magic to make 2 more keys one for the book and the other one for the keyhole in minus'})
ccut4(tK3, b, 2, dict(k2U=K((tK3, 0), (b, 0.9, 'linear'))), z0=1.0, z1=1.1, cy=800, shakes=[[0.3, 5]])
ccut(b, t4m, 1, M(PG5, bkUn1=K((b, 0.0), (t4m, 0.3, 'linear'))), z0=1.6, z1=1.72, x0=92, y0=-72, cy=800)
ccut4(t4m, e4, 5, dict(khIn=K((t4m, 0), (e4, 0.62)), khT=0, kh2=0), z0=1.0, z1=1.1, y0=-40, cy=800)
fxg(a + 0.05, 'whoosh', 0.4); fxg(W(3, 1) - 0.1, 'pop', 0.6); kfx(t3b + 0.04, 'props-page-turn', 0.9); kfx(t3b + 0.5, 'writing-marker-draw', 0.9); kfx(tW3, 'writing-pen-write', 1.0); kfx(tW3 + 0.5, 'writing-pen-write', 1.0)
kfx(tK3 + 0.3, 'riser-1s-strong', 0.9); kfx(tK3 + 0.3, 'cinematic-drum-big', 1.8); kfx(tK3 + 0.3, 'shimmer-long-bright', 1.1); fxg(tK3 + 0.32, 'ding', 0.8); flash(tK3, 0.25)
kfx(b + 0.02, 'zip-in-hard', 0.8); kfx(b + 0.55, 'mechanical-latch-heavy', 0.9); kfx(t4m + 0.02, 'whoosh-fast-medium', 0.7); fxg(t4m + 0.3, 'heartbeat', 0.9)
capt(3, [("AND *ED* ON", 3), ("TIKTOK:", 1), ("USE *REALITY* MAGIC", 3), ("TO MAKE", 2), ("*2 MORE KEYS*.", 3)])
capt(4, [("1 FOR *THE BOOK*.", 4), ("1 FOR !MINUS!.", 3)])

# ------------------------------------------------------------------ 5 · so I opened chaos: Zero raises the book's power; then, without a word, the wave over the gate and down the whole dungeon (the first spectacle)
a = T[5] - 0.06; tCw = F30(WE(5, 3) + 0.12); tCw2 = round(tCw + 0.8, 3); b = T[6] - 0.06
scut(a, tCw, *ZWALL, 270, 600, 90, 104, M(NEW, zears=1, zglow=K((a, 0.4), (tCw, 1)), zmouth=3, bkHO=1, mnCast=1, mnGrin=0.5), cy=790, shakes=[[round(tCw - a - 0.3, 2), 3]])
scut(tCw, tCw2, *GW(0, 5.2, 3.6), 270, 540, 19.5, 17.0, M(NEW, cwU=K((tCw, 0.01), (tCw + 1.15, 1, 'linear')), cwP=list(GW(0, 1.75, 7.2)), bkHO=1, mnCast=1, zmouth=3, anImp=IMP(tCw), anSx=270, anSy=330, brFl=K((tCw, 0), (tCw + 0.15, 1), (tCw + 0.6, 0))), cy=840, shakes=[[0.0, 10], [0.4, 6]])
scut(tCw2, b, *PZ(117, -2), 270, 520, 15.0, 13.2, IN23(cwU=K((tCw2 + 0.04, 0.01), (tCw2 + 1.25, 1, 'linear')), cwP=[-6.0, -6.0, -14.0]), cy=850, shakes=[[0.0, 8], [0.45, 6]])
fxg(a + 0.1, 'orb', 0.6); kfx(tCw, 'riser-2s-strong', 1.3); kfx(tCw, 'cinematic-thunder-massive', 2.6); kfx(tCw, 'impact-deep-hard', 2.2); kfx(tCw + 0.03, 'digital-corrupt', 1.0); kfx(tCw + 0.1, 'faller-2s-strong', 0.9); fxg(tCw + 0.3, 'rumble', 0.9); kfx(tCw2, 'cinematic-slam-big', 1.8); fxg(tCw2 + 0.1, 'zap', 0.5); fxg(tCw2 + 0.5, 'zap', 0.4); fxg(tCw2 + 0.3, 'growl_low', 0.8); flash(tCw + 0.1, 0.45)
capt(5, [("SO I OPENED", 3), ("!CHAOS!.", 1)])

# ------------------------------------------------------------------ 6-9 · my slimes, my skeletons, my Minotaur, my hydra: a column of chaos, a white flash, and what comes out of it
def evo(k, key, pts, R, cam, z0, z1, st, name, by, col, snd, cap, sx=270, sy=560, d=1.15):
    a_ = T[k] - 0.06; b_ = T[k + 1] - 0.06; e_, ts = ev(W(k, 1) + 0.02, key, pts, R, d)
    scut(a_, b_, *cam, sx, sy, z0, z1, M(st, e_), cy=850, shakes=[[round(ts - a_, 2), 7]])
    cards.append({'type': 'pill', 't0': round(ts + 0.1, 2), 't1': round(b_ - 0.04, 2), 'y': 228, 'text': name, 'sub': by, 'border': col, 'color': col})
    kfx(a_ + 0.02, 'whoosh-fast-medium', 0.7); fxg(W(k, 1) + 0.02, 'zap', 0.4); kfx(ts, 'cinematic-drum-big', 2.0); kfx(ts, 'impact-heavy-hard', 1.3); kfx(ts + 0.02, 'shimmer-short-bright', 0.8); fxg(ts + 0.1, snd, 1.0); flash(ts, 0.3); capt(k, cap); return ts
IX = lambda *ds, **kw: IN23(*ds, kw)
evo(6, 'evSl', SLP, 1.15, (-1.62, -1.65, -13.2), 62, 82, IX(dgHatch=1, slLook=-1, slMouth=1), 'THE SLIME KINGS', 'THE PIT · BY @LIGON_M70', '#8cff9a', 'growl', [("MY *SLIMES*.", 2)])
SKQ = [v for u_ in (118.2, 120.4, 122.6) for v in PZ(u_)]
evo(7, 'evSk', SKQ, 1.5, PZ(119.4, 1.1), 46, 56, IX(EVO, evSk=0, evMn=0, evHy=0, nCast=1), 'THE REAPERS', 'THE NECROMANCER · BY @AXEV03', '#8cff9a', 'ghost', [("MY *SKELETONS*.", 2)])
MQ = dict(mnPath=[-40.6, -0.35, -37.0, -0.35], mnf=1, mnRise=1)
evo(8, 'evMn', [-40.6, -0.35, LB], 1.7, (-40.2, -0.35, LB + 1.9), 56, 63, IX(EVO, MQ, evMn=0, evHy=0, mnU=0, mnRoar=K((T[8] + 0.9, 0), (T[8] + 1.15, 1)), mnSteam=1, mnEye=1), 'THE LAVA MINOTAUR', 'THE LABYRINTH · BY ED (TIKTOK)', '#ff9a4a', 'roar', [("MY *MINOTAUR*.", 2)])
evo(9, 'evHy', [-37.6, -2.6, HZF + 0.6], 2.6, (-37.4, -2.8, HZF + 2.9), 42, 49, IX(EVO, evHy=0, hyA=1, hyRoar=K((T[9], 0.2), (T[9] + 0.8, 0.3), (T[9] + 1.1, 1))), '9 HEADS', 'THE HYDRA · BY @KYLERALBERT1', '#d08cff', 'roar', [("MY *HYDRA*.", 2)])

# ------------------------------------------------------------------ 10 · and me: the cut-in, white shapes, faster and faster... the ORC KING (the second spectacle)
a = T[10] - 0.06; tE0 = a; tEv = F30(a + 2.0); b = T[11] - 0.06
ccut4(a, b, 3, dict(ezU=K((a, 0.0), (tEv, 0.52, 'linear'), (b, 1.0, 'linear')), anImp=IMP(tEv), anSx=270, anSy=470), z0=1.0, z1=1.06, cy=850, shakes=[[1.2, 3], [round(tEv - a, 2), 12], [round(tEv - a + 0.45, 2), 6]])
cards.append({'type': 'slam', 't0': round(tEv + 0.42, 2), 't1': round(b - 0.06, 2), 'y': 800, 'l1': 'GOBLIN SHAMAN > EVOLVED', 'l2': 'ORC KING', 'size': 96, 'col2': '#c9a6ff'})
fxg(a + 0.02, 'heartbeat', 1.0); fxg(a + 0.5, 'zap', 0.5); fxg(a + 0.85, 'zap', 0.5); fxg(a + 1.15, 'zap', 0.5); fxg(a + 1.4, 'zap', 0.5); fxg(a + 1.6, 'zap', 0.5); kfx(tEv, 'riser-2s-strong', 1.5); kfx(tEv, 'cinematic-slam-massive', 2.8); kfx(tEv, 'impact-deep-hard', 2.2); kfx(tEv + 0.03, 'shimmer-long-bright', 1.1); fxg(tEv + 0.12, 'roar', 1.3); fxg(tEv + 0.2, 'growl', 1.0); kfx(tEv + 0.44, 'cinematic-drum-big', 1.8); flash(tEv + 4 / 30, 0.4)
capt(10, [("AND *ME*.", 2)])

# ------------------------------------------------------------------ 11 · 11:54, he cuts my barrier again; then, without a word, he dashes through the thirty knights, again
NX = lambda *ds, **kw: OUT23(HOUT, dict(lhD=14.5, k23A=1, zKey=0), ORC, EVO, dict(evK=0), *ds, kw)          # outside, after the wave
a = T[11] - 0.06; t11b = W(11, 3) - 0.1; tCut = F30(W(11, 4) + 0.06); tBk = round(tCut + 0.55, 3); tDs = F30(END(11) + 0.28); tDe = round(tDs + 0.36, 3); tFall = round(tDe + 0.3, 3); b = T[12] - 0.06
scut(a, t11b, *GW(0.1, 1.75, 7.9), 270, 590, 62, 68, NX(DOME, zroar=0), cy=800)
cards.append({'type': 'pill', 't0': round(a + 0.05, 2), 't1': round(t11b - 0.03, 2), 'y': 206, 'text': '11:54 PM', 'sub': 'HE IS STILL OUTSIDE', 'border': '#ffd43b', 'color': '#ffd43b'})
scut(t11b, tCut + 0.1, *GW(0.5, 13.3, 2.1), 270, 560, 60, 66, NX(DOME, lhRaise=K((t11b - 0.1, 0.6), (t11b + 0.06, 1), (tCut - 0.13, 1), (tCut - 0.08, 0)), lhAtk=K((tCut - 0.12, 0), (tCut + 0.3, 1, 'linear')), anImp=IMP(tCut), anSx=290, anSy=430), cy=850, shakes=[[round(tCut - t11b, 2), 6]])
scut(tCut + 0.1, tDs, *GW(0, 6.0, 4.2), 270, 520, 17.0, 19.0, NX(brA=1, brCut=K((tCut + 0.1, 0), (tBk - 0.04, 1, 'linear')), brBrk=K((tBk, 0), (tBk + 1.1, 1, 'linear'))), cy=840, shakes=[[0.0, 5], [round(tBk - tCut - 0.1, 2), 10]])
scut(tDs, b, *GW(0, 7.5, 1.5), 270, 580, 33, 30.5, NX(NOD, lhD=13.9, dsU=K((tDs, 0.0005), (tDe, 1, 'linear')), dsA=K((tDs, 1), (tDe + 0.2, 1), (tFall + 0.35, 0)), k23Cut=K((tDs + 0.05, 0), (tDe + 0.06, 1, 'linear')), k23Fall=K((tFall, 0), (b, 1, 'linear')), lhPlant=K((tDe, 0), (tDe + 0.2, 1)),
     anSpd=K((tDs, 0.9), (tDe, 0.9), (tDe + 0.15, 0)), anSx=270, anSy=330), cy=880, shakes=[[0.0, 6], [round(tFall - tDs, 2), 7]])
fxg(a + 0.05, 'toll', 0.6); fxg(a + 0.1, 'growl_low', 0.7); kfx(t11b, 'whoosh-fast-medium', 0.6); fxg(t11b + 0.05, 'shing', 0.8); kfx(tCut - 0.1, 'swish-hard', 1.2); kfx(tCut, 'cinematic-slam-big', 2.0); fxg(tCut + 0.02, 'cut', 1.0); kfx(tBk, 'cinematic-thunder-big', 2.3); kfx(tBk, 'impact-deep-hard', 1.8); fxg(tBk + 0.02, 'crack', 1.0); kfx(tBk + 0.05, 'shimmer-long-bright', 1.0); flash(tBk, 0.4)
kfx(tDs, 'zip-out-hard', 1.3); kfx(tDs, 'whoosh-fast-hard', 1.3); fxg(tDs + 0.08, 'cut', 0.9); fxg(tDs + 0.2, 'cut', 0.9); kfx(tFall, 'boom-drop-strong', 1.8); fxg(tFall + 0.05, 'clang', 0.9); fxg(tFall + 0.3, 'clang', 0.7)
capt(11, [("*11:54*.", 3), ("HE !CUT! MY", 3), ("*BARRIER* AGAIN.", 2)])

# ------------------------------------------------------------------ 12 · but my knights got back up: the same bones, wings of violet fire
a = T[12] - 0.06; tUp = F30(W(12, 3) + 0.05); b = T[13] - 0.06
KNP = [v for s_, d_ in ((-1.7, 9.0), (1.7, 9.0), (0, 7.4), (-1.7, 5.8), (1.7, 5.8)) for v in GW(s_, d_, 0)]
kev, tsK = ev(tUp - 0.25, 'evK', KNP, 1.5, 1.0)
scut(a, b, *GW(0, 7.2, 1.8), 270, 570, 34, 38, NX(NOD, kev, lhA=0, k23Cut=0, k23Fall=K((a, 1), (tUp, 1), (tUp + 0.42, 0)), k23Rise=1, zroar=K((tUp, 0), (tUp + 0.2, 1))), cy=880, shakes=[[round(tsK - a, 2), 9]])
cards.append({'type': 'pill', 't0': round(tsK + 0.12, 2), 't1': round(b - 0.04, 2), 'y': 228, 'text': 'THE WINGED KNIGHTS', 'sub': '30 · BY @JERV_MOJS', 'border': '#b48cff', 'color': '#d6c4ff'})
fxg(a + 0.05, 'heartbeat', 0.9); kfx(tsK, 'riser-1s-strong', 1.0); kfx(tsK, 'cinematic-drum-big', 2.1); kfx(tsK, 'boom-hit-strong', 1.6); fxg(tsK + 0.05, 'clang', 0.8); fxg(tsK + 0.1, 'growl_low', 0.9); fxg(tsK + 0.3, 'march', 0.7); flash(tsK, 0.35)
capt(12, [("BUT MY *KNIGHTS*...", 3), ("GOT BACK !UP!.", 3)])

# ------------------------------------------------------------------ 13 · my Minotaur hit back: in the corridor of the labyrinth, the axe on fire; the Legendary Hero flies
IE = lambda *ds, **kw: IN23(ORC, EVO, *ds, kw)
a = T[13] - 0.06; tM = F30(WE(13, 2) - 0.02); b = T[14] - 0.06
MX = IE(MQ, lhA=1, lhRoom=1, lhY=-0.35, lhF=-1, lhX=K((a, -37.4), (tM - 0.06, -38.9, 'linear'), (tM, -38.9), (tM + 0.62, -34.9, 'out')), lhZ=K((tM, LB), (tM + 0.28, LB + 0.9, 'out'), (tM + 0.62, LB, 'in')), lhRun=K((a, 1), (tM - 0.12, 1), (tM - 0.06, 0)), lhGuard=K((tM - 0.2, 0), (tM - 0.05, 1), (tM + 0.05, 1), (tM + 0.2, 0)),
        lhTilt=K((tM, 0), (tM + 0.3, -1.3), (tM + 0.66, -1.5), (tM + 1.1, 0)), mnU=K((a, 0.0), (tM, 0.4, 'linear')), mnRun=K((a, 0.6), (tM - 0.1, 0.6), (tM, 0)), mnRoar=K((a, 0.6), (tM + 0.1, 0.6), (tM + 0.5, 1)), mnSwing=K((tM - 0.24, 0), (tM + 0.03, 1), (tM + 0.6, 1), (tM + 0.9, 0)), mnSteam=1, mnEye=1,
        spkA=K((tM, 0), (tM + 0.6, 1, 'linear')), spkP=[-39.3, -0.35, LB + 1.7], spkK=1.8, psA=K((tM + 0.6, 0), (tM + 1.2, 1, 'linear')), psP=[-34.9, -0.35, LB], psK=0.9, anImp=IMP(tM), anSx=275, anSy=500)
scut(a, b, -38.4, -0.35, LB + 1.9, 250, 560, 52, 48, MX, cy=850, shakes=[[round(tM - a, 2), 12], [round(tM + 0.6 - a, 2), 7]])
kfx(a + 0.02, 'whoosh-fast-medium', 0.7); fxg(a + 0.1, 'roar', 0.45); kfx(tM, 'riser-1s-strong', 0.9); kfx(tM - 0.1, 'swish-hard', 1.2); kfx(tM, 'cinematic-slam-massive', 1.7); kfx(tM, 'cinematic-metal-big', 0.9); fxg(tM + 0.02, 'clash', 0.7); fxg(tM + 0.1, 'sizzle', 0.6); kfx(tM + 0.1, 'faller-1s-strong', 0.8); kfx(tM + 0.62, 'impact-heavy-hard', 1.6); fxg(tM + 0.63, 'thud', 1.0); flash(tM + 0.1, 0.25)
capt(13, [("MY *MINOTAUR*", 2), ("HIT !BACK!.", 2)])

# ------------------------------------------------------------------ 14 · and the Legendary Hero ran: the reapers, the Minotaur, he steps back, turns round... the chase
a = T[14] - 0.06; t14t = W(14, 4) - 0.26; tRun = F30(W(14, 4) - 0.06); b = T[15] - 0.06
scut(a, tRun, *PZ(119.0, 1.1), 270, 560, 44, 50, IE(lhA=1, lhRoom=2, lhU=K((a, 118.3), (t14t, 117.6, 'linear'), (tRun, 116.8)), lhDir=1, lhF=None, lhGuard=K((a, 1), (t14t, 1), (t14t + 0.12, 0)), lhRun=K((a, 0.25), (t14t, 0.25), (t14t + 0.1, 1)), rpA=1, rpN=4, rpGap=1.25, rpU=K((a, 122.4), (tRun, 119.4, 'linear')), mqA=1, mqU=K((a, 128.0), (tRun, 124.6, 'linear')), mqRoar=1, pu=None), cy=850, shakes=[[0.3, 2], [0.8, 3]])
ccut4(tRun, b, 1, dict(chNear=K((tRun, 0.2), (b, 1.3)), anSpd=K((tRun, 0.9), (tRun + 0.5, 0.5)), anSx=390, anSy=560), z0=1.14, z1=1.04, x0=20, x1=4, cy=850, shakes=[[0.0, 10], [0.5, 5], [1.0, 5]])
kfx(a + 0.02, 'whoosh-fast-soft', 0.5); fxg(a + 0.1, 'march', 0.5); fxg(a + 0.2, 'ghost', 0.4); fxg(a + 0.5, 'growl_low', 0.5); fxg(a + 0.3, 'heartbeat', 0.7); fxg(a + 1.1, 'heartbeat', 0.7); kfx(tRun, 'cinematic-slam-big', 1.3); kfx(tRun, 'whoosh-fast-hard', 0.9); fxg(tRun + 0.5, 'roar', 1.1); fxg(tRun + 0.05, 'march', 0.8); fxg(tRun + 0.5, 'march', 1.0); flash(tRun, 0.35)
capt(14, [("AND THE", 2), ("*LEGENDARY HERO*...", 2), ("!RAN!.", 1)])

# ------------------------------------------------------------------ 15 · he ran for the door, but the first key opened SPACE: now every door leads back to me. Then the duel, without a word
a = T[15] - 0.06; t15k = W(15, 5) - 0.1; tOp = round(W(15, 10) + 0.02, 3); t15d = W(15, 11) - 0.1; tPt = round(W(15, 12), 3); tIn = F30(W(15, 14) - 0.06); tOut = round(W(15, 17) - 0.1, 3); e15 = END(15)
DOOR = list(PZ(113.5, 0))
scut(a, t15k, *PZ(118.0, 1.1), 270, 560, 44, 49, IE(lhA=1, lhRoom=2, lhU=K((a, 120.2), (t15k, 115.8, 'linear')), lhDir=-1, lhRun=1, pu=None, rpA=1, rpN=4, rpGap=1.25, rpU=K((a, 122.6), (t15k, 118.1, 'linear')), mqA=1, mqU=K((a, 128.0), (t15k, 123.5, 'linear')), mqRoar=1), cy=850, shakes=[[0.2, 3], [0.7, 3]])
ccut(t15k, t15d, 1, M(PG5, bkUn1=K((t15k, 0.3), (tOp - 0.1, 0.6, 'linear'), (tOp + 0.5, 1.0, 'linear'))), z0=1.5, z1=1.66, x0=88, y0=-70, x1=94, cy=800, shakes=[[round(tOp - t15k, 2), 8]])
scut(t15d, tIn, *PZ(114.8, 1.1), 270, 560, 50, 62, IE(lhA=K((tIn - 0.14, 1), (tIn - 0.04, 0)), lhRoom=2, lhU=K((t15d, 117.6), (tIn, 113.5, 'linear')), lhDir=-1, lhRun=1, ptA=K((tPt - 0.1, 0), (tPt + 0.22, 1, 'back')), ptP=DOOR, ptK=1.3, pu=None, rpA=1, rpN=5, rpGap=1.2, rpU=K((t15d, 120.2), (tIn, 116.4, 'linear')), mqA=1, mqU=K((t15d, 126.0), (tIn, 122.4, 'linear')), mqRoar=1, anSpd=K((tIn - 0.35, 0), (tIn, 0.9)), anSx=270, anSy=520), cy=850, shakes=[[0.2, 3], [round(tPt - t15d, 2), 4]])
ZR = (-48.55, -3.35); PR = [-46.75, -3.55, HZF]; HR = dict(lhA=1, lhRoom=1, lhZ=HZF, spB=0)                     # the Heart room: the ORC KING on the left, the door of SPACE on the right
RM = lambda *ds, **kw: IE(HR, dict(zx=ZR[0], zy=ZR[1], zz=HZF, zf=1, orA=0), *ds, kw)
MNQ = dict(mhA=1, mhX=-50.7, mhY=-2.3, mhZ=0, mhF=1, mhFly=0, mhBook=0, mhBookO=0, mhGrin=0.4, mhCast=0, mhDown=0)
tHs = F30(e15 + 0.95); tHit = F30(tHs + 0.3); tP = F30(tHit + 0.95); tPn = F30(tP + 0.25); tFl = F30(tP + 0.72); b = T[16] - 0.06
scut(tIn, tHs, -48.1, -3.2, HZF + 1.9, 270, 560, 62, 70, RM(MNQ, ptA=K((tIn, 1), (tOut + 0.5, 1), (tOut + 0.85, 0)), ptP=PR, ptK=1.05, lhA=K((tOut - 0.01, 0), (tOut, 1)), lhX=K((tOut, PR[0]), (tOut + 0.34, -46.95)), lhY=K((tOut, PR[1]), (tOut + 0.34, -3.15)), lhZ=K((tOut, HZF + 1.2), (tOut + 0.34, HZF, 'in')), lhF=-1,
     lhTilt=K((tOut, 1.3), (tOut + 0.34, 1.0), (tOut + 0.75, 0)), lhKneel=K((tOut + 0.3, 0), (tOut + 0.5, 1), (tHs - 0.45, 1), (tHs - 0.15, 0)), lhRaise=K((tHs - 0.3, 0), (tHs - 0.05, 1)), psA=K((tOut + 0.33, 0), (tOut + 0.95, 1, 'linear')), psP=[-46.95, -3.15, HZF], psK=0.6, zroar=0), cy=870, shakes=[[round(tOut + 0.33 - tIn, 2), 6]])
ccut4(tHs, tP, 4, dict(gbU=K((tHs, 0.3), (tHit, 1)), gbHit=K((tHit, 0), (tHit + 0.7, 1, 'linear')), anImp=IMP(tHit), anSx=226, anSy=440), z0=1.0, z1=1.0, cy=905, drift=1, shakes=[[round(tHit - tHs, 2), 10]])
ccut4(tP, tFl, 4, dict(gbU=1, gbHit=1, gbP=K((tP, 0), (tPn, 0.44, 'linear'), (tFl, 0.9, 'linear')), anImp=IMP(tPn, 2, 2), anSx=150, anSy=500), z0=1.02, z1=1.08, cy=905, drift=0, shakes=[[round(tPn - tP, 2), 14]])
HK = (-46.8, -3.1)                                                                          # where he falls
scut(tFl, b, -47.9, -3.2, HZF + 1.9, 270, 560, 70, 64, RM(MNQ, lhX=K((tFl, -47.7), (tFl + 0.4, HK[0], 'out')), lhY=HK[1], lhZ=K((tFl, HZF + 1.3), (tFl + 0.4, HZF, 'in')), lhF=-1, lhTilt=K((tFl, -1.2), (tFl + 0.4, -1.5), (tFl + 0.95, 0)), lhKneel=K((tFl + 0.5, 0), (tFl + 0.95, 1)), zpunch=K((tFl, 0.7), (tFl + 0.5, 1, 'linear')),
     psA=K((tFl + 0.38, 0), (tFl + 1.05, 1, 'linear')), psP=[HK[0], HK[1], HZF], psK=1.0, zroar=K((tFl + 0.7, 0), (tFl + 0.9, 1), (tFl + 1.5, 1), (tFl + 1.7, 0)), zraise=K((tFl + 0.7, 0), (tFl + 0.9, 1), (tFl + 1.5, 1), (tFl + 1.7, 0))), cy=880, shakes=[[0.38, 10], [0.85, 4]])
fxg(a + 0.02, 'march', 1.0); fxg(a + 0.05, 'growl', 0.7); fxg(a + 0.5, 'march', 1.0); fxg(a + 0.6, 'ghost', 0.6); kfx(t15k + 0.02, 'whoosh-fast-medium', 0.6); kfx(t15k + 0.5, 'mechanical-latch-heavy', 1.1); fxg(tOp - 0.1, 'lockclick', 1.0); kfx(tOp, 'cinematic-drum-big', 2.0); kfx(tOp, 'boom-hit-strong', 1.4); kfx(tOp + 0.02, 'shimmer-long-bright', 1.1); flash(tOp, 0.3)
fxg(t15d + 0.02, 'march', 1.0); fxg(tPt - 0.05, 'portal', 1.0); kfx(tPt, 'appear-materialise', 0.9); kfx(tIn, 'riser-1s-strong', 1.0); kfx(tIn, 'zip-in-hard', 1.1); flash(tIn, 0.45); fxg(tOut - 0.1, 'portal', 0.9); kfx(tOut + 0.33, 'impact-heavy-hard', 1.4); fxg(tOut + 0.34, 'thud', 1.0); fxg(tOut + 0.6, 'heartbeat', 1.0); fxg(tHs - 0.35, 'shing', 0.9)
kfx(tHs, 'swish-hard', 1.3); kfx(tHit, 'cinematic-slam-massive', 2.7); kfx(tHit, 'cinematic-metal-massive', 1.5); fxg(tHit + 0.01, 'clash', 1.0); flash(tHit + 0.1, 0.25); fxg(tHit + 0.5, 'heartbeat', 1.0); kfx(tPn, 'riser-1s-strong', 0.8); kfx(tPn, 'cinematic-slam-massive', 2.9); kfx(tPn, 'impact-deep-hard', 2.4); fxg(tPn + 0.03, 'roar', 1.0); kfx(tPn + 0.05, 'faller-1s-strong', 0.9); flash(tPn + 4 / 30, 0.3)
kfx(tFl + 0.38, 'impact-heavy-hard', 1.8); fxg(tFl + 0.39, 'thud', 1.0); fxg(tFl + 0.42, 'crack', 0.7); fxg(tFl + 0.5, 'clang', 0.7); fxg(tFl + 0.75, 'roar', 1.0)
capt(15, [("HE !RAN!", 2), ("FOR THE *DOOR*...", 3), ("BUT THE *FIRST KEY*", 4), ("OPENED *SPACE*.", 2), ("NOW", 1), ("EVERY *DOOR*", 2), ("LEADS BACK", 2), ("TO !ME!.", 2)])

# ------------------------------------------------------------------ 16 · then I used the last key on Minus · 17 · it turned in Minus, and something turned inside the Hero too
DWN = dict(lhX=HK[0], lhY=HK[1], lhF=-1, lhKneel=1)
a = T[16] - 0.06; t16k = F30(W(16, 4) - 0.1); t16m = W(16, 6) - 0.04; b = T[17] - 0.06
M16 = M(MNQ, dict(mhX=-50.3, mhY=-2.6, mhF=1, mhGrin=0))
scut(a, t16m, -49.2, -3.0, HZF + 1.5, 270, 560, 82, 92, RM(DWN, M16, kyT=K((t16k - 0.02, 0), (t16k, 0.01), (t16m + 0.12, 0.99, 'linear')), kyG=1, kyP0=[ZR[0] - 0.9, ZR[1], HZF + 1.3], kyP1=[-50.3, -2.6, HZF + 0.6]), cy=870)
ccut4(t16m, b, 5, dict(khIn=K((t16m, 0), (b - 0.1, 1)), khT=0, kh2=0), z0=1.05, z1=1.16, y0=-40, cy=850)
a = b; tT1 = round(W(17, 1), 3); tSp = round(W(17, 4) - 0.02, 3); tT2 = round(W(17, 6), 3); e17 = END(17); tUl = F30(e17 + 0.1)
ccut4(a, tUl, 5, dict(khIn=1, khT=K((tT1, 0), (tT1 + 0.75, 1, 'linear')), kh2=K((tSp, 0), (tSp + 0.35, 1)), khT2=K((tT2, 0), (tT2 + 0.8, 1, 'linear'))), z0=1.16, z1=1.0, y0=-40, y1=0, cy=905, shakes=[[round(tT1 + 0.4 - a, 2), 5], [round(tT2 + 0.42 - a, 2), 8]])
mev, tsM = ev(tUl + 0.05, 'evMi', [-50.3, -2.6, HZF], 1.9, 1.15); tClue = F30(tUl + 2.15); tClE = round(tClue + 0.5, 3); b = T[18] - 0.06
scut(tUl, tClue, -49.0, -2.9, HZF + 2.2, 270, 560, 56, 50, RM(DWN, M16, mev, lhKey=1, mhGrin=K((tsM, 0), (tsM + 0.3, 0.9)), zglow=1), cy=880, shakes=[[round(tsM - tUl, 2), 11], [round(tsM - tUl + 0.5, 2), 5]])
cards.append({'type': 'pill', 't0': round(tsM + 0.2, 2), 't1': round(tClue - 0.05, 2), 'y': 228, 'text': 'MINUS UNLOCKED', 'sub': "ED'S LAST KEY", 'border': '#ff9a4a', 'color': '#ffb45a'})
ccut3(tClue, tClE, 2, dict(hfBg=2, lhGuard=0, lhCrk=K((tClue, 0), (tClue + 0.06, 1)), hfKey=1), z0=1.25, z1=1.32, x0=56, y0=4, cy=880, drift=0, shakes=[[0.03, 5]])
fxg(a - 1.2, 'heartbeat', 0.9); kfx(t16k, 'swish-medium', 0.9); kfx(t16m + 0.02, 'zip-in-hard', 0.8); kfx(tT1 + 0.1, 'mechanical-latch-heavy', 1.3); fxg(tT1 + 0.4, 'lockclick', 1.0); kfx(tT1 + 0.45, 'cinematic-drum-big', 1.5); kfx(tSp, 'whoosh-fast-hard', 0.9); kfx(tT2 + 0.1, 'mechanical-lock-heavy', 1.5); fxg(tT2 + 0.42, 'lockclick', 1.1); kfx(tT2 + 0.45, 'cinematic-slam-big', 2.2); fxg(tT2 + 0.9, 'heartbeat', 1.0); flash(tT2 + 0.45, 0.3)
kfx(tsM, 'riser-1s-strong', 1.0); kfx(tsM, 'cinematic-slam-massive', 2.6); kfx(tsM, 'impact-deep-hard', 2.0); fxg(tsM + 0.15, 'roar', 1.3); fxg(tsM + 0.2, 'sizzle', 0.7); flash(tsM, 0.45); fxg(tClue, 'crack', 1.0); fxg(tClue + 0.05, 'heartbeat', 0.9); kfx(tClE + 0.02, 'whoosh-fast-soft', 0.5); fxg(tClE + 0.2, 'heartbeat', 0.9)
capt(16, [("THEN I USED", 3), ("THE *LAST KEY*", 3), ("ON !MINUS!.", 2)])
capt(17, [("IT *TURNED*", 2), ("IN MINUS...", 2), ("AND *SOMETHING*", 2), ("!TURNED!", 1), ("INSIDE THE *HERO*", 3), ("!TOO!.", 1)])

# ------------------------------------------------------------------ 18 · why does the Legendary Hero have the same lock as Minus? you decide
a = T[18] - 0.06; t18c = W(18, 6) - 0.1; t18w = W(18, 11) - 0.1; b = T[19] - 0.06
MU = M(M16, dict(mhGrin=0.5, evMi=1))
scut(tClE, t18c, HK[0] - 0.35, HK[1], HZF + 1.4, 270, 560, 98, 84, RM(DWN, MU, lhKey=1, lhCrk=-1), cy=870)
ccut4(t18c, t18w, 5, dict(khIn=1, khT=1, kh2=1, khT2=1), z0=1.0, z1=1.1, cy=905)
scut(t18w, b, -48.9, -2.95, HZF + 2.2, 270, 610, 53, 48, RM(DWN, MU, lhKey=1, lhCrk=-1), cy=880)
cards.append({'type': 'vote', 't0': round(W(18, 11) - 0.1, 2), 't1': round(b - 0.05, 2), 'y': 262, 's': 0.8, 'l1': 'WHY THE !SAME LOCK!', 'l2': '*AS MINUS?*', 'pill': 'MOST LIKED COMMENT WINS'})
kfx(a + 0.04, 'whoosh-fast-soft', 0.5); fxg(a + 0.2, 'heartbeat', 0.9); kfx(t18c + 0.02, 'whoosh-fast-hard', 0.8); fxg(t18c + 0.1, 'impact', 0.7); fxg(t18c + 0.5, 'heartbeat', 0.9); kfx(t18w + 0.02, 'whoosh-medium-medium', 0.6); fxg(W(18, 11) - 0.05, 'impact', 0.6); fxg(W(18, 14), 'ding', 0.5); fxg(W(18, 17), 'ding', 0.4)
capt(18, [("WHY DOES THE", 3), ("*LEGENDARY HERO*", 2), ("HAVE THE", 2), ("!SAME LOCK!", 2), ("AS *MINUS*?", 2), ("*YOU* DECIDE.", 2), ("THE MOST LIKED", 3), ("COMMENT WINS.", 2)])

# ------------------------------------------------------------------ 19 · 104 likes: 1,323 XP; new here? follow
a = T[19] - 0.06; D = round(END(19) + 2.1, 2); t19n = W(19, 13) - 0.08; tL = W(19, 0) - 0.05; tX = W(19, 5) - 0.05
scut(a, t19n, ZR[0] - 0.55, ZR[1] + 0.1, HZF + 1.6, 270, 590, 76, 82, RM(DWN, MU, dict(lhKey=1, lhCrk=-1), zraise=K((tX - 0.1, 0), (tX + 0.2, 1), (t19n, 1)), zroar=K((tX - 0.1, 0), (tX + 0.2, 1), (tX + 1.2, 1), (tX + 1.5, 0))), cy=830, shakes=[[round(tX - a, 2), 4]])
cards.append({'type': 'count', 't0': round(tL, 2), 't1': round(tX - 0.08, 2), 'y': 226, 'n': 104, 'from': 0, 'dur': 0.9, 'suffix': '', 'sub': 'LIKES', 'color': '#ff6a8a'})
cards.append({'type': 'pill', 't0': round(tX, 2), 't1': round(t19n - 0.05, 2), 'y': 206, 'text': '1,323 / 2,000 XP', 'sub': '+104 XP', 'border': '#8cff9a', 'color': '#8cff9a'})
scut(t19n, D, *GW(-1.2, 6.2, 4.0), 270, 560, 17.6, 18.4, NX(NOD, evK=1, lhA=0), cy=780)
cards.append({'type': 'rules', 't0': round(t19n + 0.02, 2), 't1': round(END(19) + 0.25, 2), 'y': 320, 'head': 'NEW HERE?', 'r1': '1 LIKE OR 1 FOLLOW = +1 XP', 's1': 'ZERO GROWS WITH YOU', 'r2': 'TOP COMMENT = MY NEXT MOVE', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
cards.append({'type': 'endcard', 't0': round(END(19) + 0.3, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 24', 'pill': 'FOLLOW FOR DAY 25'})
kfx(a + 0.04, 'whoosh-fast-soft', 0.5); fxg(tL, 'ding', 0.6); fxg(tL + 0.05, 'sparkle', 0.5); fxg(tX, 'impact', 0.7); fxg(tX + 0.05, 'growl', 0.6); fxg(tX + 0.1, 'sparkle', 0.6); flash(tX, 0.25); kfx(t19n + 0.02, 'whoosh-medium-medium', 0.6); fxg(t19n + 0.05, 'pop', 0.5); fxg(END(19) + 0.3, 'impact', 0.6)
capt(19, [("*104* LIKES:", 5), ("*1,323* XP!", 8), ("NEW HERE?", 2), ("*FOLLOW*.", 1), ("TOMORROW,", 1), ("*YOU* DECIDE.", 2)])
