# ------------------------------------------------------------------ 1 · cold open, a scene from the end shown first (flat cut-ins): the sword of the Legendary Hero comes down on the Heart
tHk = F30(0.4); t1b = W(1, 2) - 0.1; t1c = W(1, 5) - 0.08; b = T[2] - 0.06
ccut3(0.0, t1b, 1, dict(hsU=K((0.0, 0.2), (tHk, 1.0)), hsCrk=K((tHk, 0), (t1b, 0.5)), hsZero=K((0, 0.7), (0.25, 1)), anImp=IMP(tHk), anSx=278, anSy=345), z0=1.0, z1=1.1, cy=738, shakes=[[tHk, 8]])
ccut3(t1b, t1c, 2, dict(hfBg=2, lhGuard=1), z0=0.74, z1=0.84, x0=-30, y0=150, y1=170, cy=800)
ccut3(t1c, b, 1, dict(hsU=1, hsCrk=K((t1c, 0.5), (b, 0.95)), hsZero=1), z0=1.3, z1=1.5, y0=-120, y1=-150, cy=738, shakes=[[0.0, 3]])
cards.append({'type': 'slam', 't0': -0.12, 't1': round(b - 0.1, 2), 'y': 206, 'l1': 'INFINITE DUNGEON · DAY 23', 'l2': "HE'S HERE", 'size': 88, 'col2': '#ffd43b'})
kfx(tHk, 'riser-1s-strong', 1.1); kfx(0.05, 'whoosh-fast-hard', 0.8); kfx(tHk, 'cinematic-slam-massive', 2.5); kfx(tHk, 'cinematic-metal-big', 1.3); fxg(tHk + 0.02, 'crack', 0.9); flash(tHk + 0.1, 0.3); fxg(tHk + 0.4, 'heartbeat', 0.9)
kfx(t1b, 'whoosh-fast-medium', 0.7); fxg(t1b + 0.1, 'horn', 0.5); kfx(t1c, 'whoosh-fast-medium', 0.6); fxg(t1c + 0.05, 'crack', 0.7); fxg(t1c + 0.35, 'heartbeat', 0.9)
capt(1, [("AT *MIDNIGHT*...", 2), ("THE !LEGENDARY HERO'S!", 3), ("*SWORD* TOUCHED", 2), ("MY !HEART!.", 2)])

# ------------------------------------------------------------------ 2 · eight minutes earlier: he walks up to the barrier, raises his sword, one cut; the cut runs across the dome, the barrier breaks (the first spectacle)
a = T[2] - 0.06; tHud = a; t2b = W(2, 3) - 0.1; tCut = F30(WE(2, 8) + 0.14); tBk = round(tCut + 0.42, 3); tGone = round(tBk + 1.45, 3); b = T[3] - 0.06
cards.append({'type': 'pill', 't0': round(a + 0.05, 2), 't1': round(t2b + 0.45, 2), 'y': 228, 'text': '8 MINUTES EARLIER', 'sub': '11:52 PM', 'border': '#ffd43b', 'color': '#ffd43b'})
scut(a, t2b, *GW(0, 6.2, 4.0), 270, 520, 17.0, 18.2, OUT23(DOME, HOUT, lhD=K((a, 16.0), (t2b, 14.5, 'linear')), lhRun=1), cy=840)
S2 = OUT23(DOME, HOUT, lhD=14.5, lhRaise=K((t2b + 0.1, 0), (t2b + 0.5, 1), (tCut - 0.15, 1), (tCut - 0.1, 0)), lhAtk=K((tCut - 0.14, 0), (tCut + 0.3, 1, 'linear')), anImp=IMP(tCut), anSx=290, anSy=430)
scut(t2b, tCut + 0.1, *GW(0.5, 13.3, 2.1), 270, 560, 58, 66, S2, cy=850, shakes=[[round(tCut - t2b, 2), 6]])
S2w = OUT23(HOUT, brA=1, lhD=14.5, brCut=K((tCut + 0.1, 0), (tBk - 0.04, 1, 'linear')), brBrk=K((tBk, 0), (tGone, 1, 'linear')), zfear=K((tCut, 0), (tBk, 1)), zmouth=3, zears=-1, mnGrin=0)
scut(tCut + 0.1, b, *GW(0, 6.0, 4.2), 270, 520, 16.8, 18.6, S2w, cy=840, shakes=[[0.0, 5], [round(tBk - tCut - 0.1, 2), 10]]); seg('dome', tCut + 0.1, tGone)
fxg(a + 0.05, 'whoosh', 0.5); fxg(a + 0.1, 'pop', 0.5); fxg(a + 0.3, 'march', 0.5); kfx(t2b, 'whoosh-fast-medium', 0.6); fxg(t2b + 0.15, 'shing', 0.8); kfx(tCut, 'riser-1s-strong', 1.1); kfx(tCut - 0.12, 'swish-hard', 1.2)
kfx(tCut, 'cinematic-slam-big', 2.2); fxg(tCut + 0.02, 'cut', 1.0); kfx(tCut + 0.1, 'zip-out-hard', 0.8); kfx(tBk, 'cinematic-thunder-massive', 2.6); kfx(tBk, 'impact-deep-hard', 2.4); fxg(tBk + 0.02, 'crack', 1.0); kfx(tBk + 0.05, 'shimmer-long-bright', 1.3); kfx(tBk + 0.3, 'faller-2s-strong', 0.8); flash(tBk, 0.5)
capt(2, [("*8 MINUTES* EARLIER...", 3), ("HE !CUT! MY", 3), ("*BARRIER*", 1), ("IN !HALF!.", 2)])

# ------------------------------------------------------------------ 3 · Instagram, jerv_mojs: every share counted again, times two; 50 shares = one dark knight. 752 x 2 = 1,504 · 4 · thirty dark knights rise on the avenue
a = T[3] - 0.06; t3b = W(3, 7) - 0.1; t3t = W(3, 14) - 0.06; t3c = W(3, 16) - 0.1; b = T[4] - 0.06
scut(a, t3b, *ZWALL, 270, 600, 88, 96, OUT23(NOD, HOUT, lhD=14.5, zfear=K((a, 1), (W(3, 1), 1), (W(3, 1) + 0.3, 0)), zglow=K((W(3, 4), 0.4), (W(3, 4) + 0.3, 1)), mnGrin=K((a, 0), (W(3, 4), 0), (W(3, 4) + 0.3, 0.8))), cy=790)
cards.append({'type': 'comment', 't0': round(W(3, 1) - 0.15, 2), 't1': round(t3b + 0.9, 2), 'y': 322, 'user': 'jerv_mojs', 'plat': 'INSTAGRAM', 'likes': 9,
              'text': 'Every share from all previous episodes gets counted again and multiplied by two, shares summon a dark knight instead of skeleton for every 50 shares. And also reality manipulation chapter gets unlocked as it is the strongest of them all'})
AVN = OUT23(NOD, HOUT, lhD=14.5, k23A=1)
scut(t3b, t3c, *GW(0, 7.4, 1.6), 270, 600, 29, 31, M(AVN, k23Rise=K((t3t, 0), (t3c, 0.1, 'linear'))), cy=880)
cards.append({'type': 'count', 't0': round(t3b + 1.0, 2), 't1': round(t3t - 0.06, 2), 'y': 300, 'n': 752, 'from': 0, 'dur': 0.8, 'suffix': '', 'sub': 'SHARES SINCE DAY 1', 'color': '#8cff9a'})
cards.append({'type': 'pill', 't0': round(t3t, 2), 't1': round(t3c - 0.05, 2), 'y': 300, 'text': '752 × 2 = 1,504 SHARES', 'sub': 'COUNTED AGAIN, TIMES TWO', 'border': '#8cff9a', 'color': '#8cff9a'})
scut(t3c, b, *GW(-0.1, 4.75, 1.3), 270, 580, 72, 80, OUT23(NOD, k23A=1, k23Only=2, k23Rise=K((t3c + 0.12, 0), (W(3, 21), 1.0, 'linear'))), cy=850, shakes=[[round(W(3, 21) - t3c, 2), 3]])
cards.append({'type': 'pill', 't0': round(W(3, 17), 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': '50 SHARES = 1 DARK KNIGHT', 'sub': 'NEW RULE BY @JERV_MOJS', 'border': '#b48cff', 'color': '#d6c4ff'})
fxg(a + 0.08, 'whoosh', 0.5); fxg(W(3, 1) - 0.15, 'pop', 0.6); kfx(t3b + 0.05, 'whoosh-medium-medium', 0.6); kfx(t3b + 1.0, 'data-countup-short', 0.8); fxg(t3t, 'impact', 0.6); kfx(t3t + 0.02, 'data-number-land', 0.8)
kfx(t3c + 0.02, 'whoosh-fast-medium', 0.6); fxg(t3c + 0.15, 'rumble', 0.6); fxg(t3c + 0.2, 'ghost', 0.4); fxg(W(3, 21), 'clang', 0.7); fxg(W(3, 21) + 0.02, 'growl_low', 0.6)
capt(3, [("BUT *JERV*", 2), ("ON INSTAGRAM", 2), ("CHANGED MY *RULES*:", 3), ("EVERY *SHARE*", 2), ("SINCE *DAY 1*", 3), ("COUNTS AGAIN...", 2), ("!TIMES 2!.", 2), ("AND *50 SHARES*...", 3), ("IS *1*", 2), ("!DARK KNIGHT!.", 2)])
a = T[4] - 0.06; tR30 = a + 0.08; b = T[5] - 0.06; tK30 = round(tR30 + 1.3, 2)
scut(a, b, *GW(0, 7.3, 1.5), 270, 580, 30, 33.5, M(AVN, lhD=K((a, 14.5), (b, 13.9)), lhS=0.2, k23Rise=K((tR30, 0.02), (tR30 + 1.5, 1, 'linear')), zglow=1), cy=880, shakes=[[0.1, 4], [1.2, 3]])
cards.append({'type': 'count', 't0': round(tR30, 2), 't1': round(b - 0.08, 2), 'y': 246, 'n': 30, 'from': 1, 'dur': 1.3, 'suffix': '', 'sub': 'DARK KNIGHTS', 'color': '#c9a6ff'})
kfx(a + 0.04, 'whoosh-medium-hard', 0.7); fxg(tR30, 'rumble', 0.9); kfx(tK30, 'riser-1s-strong', 1.0); fxg(tR30 + 0.1, 'march', 0.8); fxg(tR30 + 0.6, 'march', 0.8); kfx(tK30, 'cinematic-drum-big', 2.0); kfx(tK30, 'boom-hit-strong', 1.6); fxg(tK30 + 0.02, 'clang', 0.8); fxg(tK30 + 0.05, 'growl_low', 0.7); flash(tK30, 0.25)
capt(4, [("THAT'S *30*", 2), ("!DARK KNIGHTS!!", 2)])

# ------------------------------------------------------------------ 5 · he cut through all thirty in one move: a dash through the ranks, a gold streak; a held breath; they all fall
a = T[5] - 0.06; tDs = F30(W(5, 5) - 0.03); tDe = round(tDs + 0.4, 3); tFall = round(tDe + 0.55, 3); tFe = round(tFall + 1.0, 3); b = T[6] - 0.06
scut(a, tDs, *GW(0.3, 12.7, 1.9), 270, 610, 50, 57, M(AVN, lhD=13.9, lhGuard=K((a, 0), (a + 0.4, 0.8))), cy=870)
DSH = OUT23(NOD, lhA=1, lhRoom=0, lhBack=1, lhS=0.2, lhD=13.9, k23A=1, dsU=K((tDs, 0.0005), (tDe, 1, 'linear')), dsA=K((tDs, 1), (tDe + 0.3, 1), (tFall + 0.35, 0)), k23Cut=K((tDs + 0.05, 0), (tDe + 0.1, 1, 'linear')), k23Fall=K((tFall, 0), (tFe, 1, 'linear')),
            lhPlant=K((tDe, 0), (tDe + 0.2, 1)), anSpd=K((tDs, 0.9), (tDe, 0.9), (tDe + 0.15, 0)), anSx=270, anSy=330, zfear=K((tFall, 0), (tFall + 0.4, 1)), zmouth=3)
scut(tDs, b, *GW(0, 7.5, 1.5), 270, 580, 33, 30.5, DSH, cy=880, shakes=[[0.0, 6], [round(tFall - tDs, 2), 8]]); seg('dash', tDs, tFe)
cards.append({'type': 'count', 't0': round(tFall, 2), 't1': round(b - 0.08, 2), 'y': 246, 'n': 0, 'from': 30, 'dur': 0.95, 'suffix': '', 'sub': 'DARK KNIGHTS', 'color': '#ff6a6a'})
kfx(a + 0.04, 'whoosh-fast-medium', 0.6); fxg(a + 0.3, 'shing', 0.6); fxg(tDs - 0.35, 'heartbeat', 0.7); kfx(tDs, 'zip-out-hard', 1.3); kfx(tDs, 'whoosh-fast-hard', 1.3); fxg(tDs + 0.05, 'cut', 0.9); fxg(tDs + 0.17, 'cut', 0.9); fxg(tDs + 0.29, 'cut', 0.9)
kfx(tDe + 0.02, 'impact-light-hard', 1.0); fxg(tDe + 0.2, 'shing', 0.7); kfx(tFall, 'cinematic-thunder-big', 2.4); kfx(tFall, 'boom-drop-strong', 2.0); fxg(tFall + 0.05, 'clang', 0.9); fxg(tFall + 0.3, 'clang', 0.7); fxg(tFall + 0.55, 'clang', 0.6); kfx(tFall + 0.1, 'faller-1s-strong', 0.8); flash(tFall, 0.3)
capt(5, [("HE !CUT! THROUGH", 3), ("ALL *30*...", 2), ("IN !1 MOVE!.", 3)])

# ------------------------------------------------------------------ 6 · then he walked · 7 · past my guards: the spirits flee their armors, the bell rings over him, he goes in
a = T[6] - 0.06; m7 = T[7] - 0.06; b = T[8] - 0.06
GT6 = OUT23(NOD, lhA=1, lhRoom=0, lhBack=1, lhS=0.0, gdDraw=K((a, 1), (m7 + 0.2, 1), (m7 + 0.5, 0)), zfear=1, zmouth=3)
scut(a, m7, *GW(0, 3.4, 2.2), 270, 600, 74, 82, M(GT6, lhD=K((a, 3.3), (a + 0.3, 3.3), (m7, 3.0, 'linear')), lhPlant=K((a, 1), (a + 0.3, 0)), lhRun=K((a + 0.25, 0), (a + 0.4, 1))), cy=870)
scut(m7, b, *GW(0, 5.0, 2.4), 270, 580, 40, 45, M(GT6, lhD=K((m7, 3.0), (b, 2.25, 'linear')), lhRun=1, gdFill=K((m7 + 0.05, 1), (m7 + 0.95, 0.0, 'linear')), spG=K((m7 + 0.7, 1), (b, 0.0)), blRing=K((m7 + 0.3, 0), (b, 1, 'linear')), blSw=K((m7 + 0.3, 0), (m7 + 0.6, 1), (b, 0.3))), cy=860, shakes=[[0.35, 3]]); seg('gate', m7, b)
cards.append({'type': 'pill', 't0': round(m7 + 0.05, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'THE GATE', 'sub': 'BUILT BY @LV.GRAY1', 'border': '#ffffff', 'color': '#ffffff'})
kfx(a + 0.04, 'whoosh-fast-soft', 0.5); fxg(a + 0.3, 'march', 0.6); fxg(a + 0.7, 'march', 0.6); kfx(m7 + 0.02, 'whoosh-fast-medium', 0.7); fxg(m7 + 0.1, 'ghost', 0.8); fxg(m7 + 0.35, 'toll', 0.9); fxg(m7 + 0.5, 'march', 0.6); fxg(m7 + 0.9, 'march', 0.6); fxg(m7 + 0.6, 'clang', 0.5)
capt(6, [("THEN HE *WALKED*.", 3)])
capt(7, [("PAST MY *GUARDS*.", 3)])

# ------------------------------------------------------------------ 8 · my pit: the trapdoor opens under him, he steps over it; the slimes look up
a = T[8] - 0.06; b = T[9] - 0.06; tH8 = round(WE(8, 1) + 0.08, 3)
scut(a, b, *PZ(C5 + 0.4, -0.9), 270, 540, 46, 50, IN23(lhA=1, lhRoom=2, lhU=K((a, C5 - 1.9), (b, C5 + 1.6, 'linear')), lhRun=1, dgHatch=K((tH8 - 0.15, 0), (tH8 + 0.1, 1)), lhHop=K((tH8, 0), (tH8 + 0.5, 1, 'linear')), slLook=-1, slMouth=K((tH8, 0), (tH8 + 0.3, 1))), cy=850, shakes=[[round(tH8 - a - 0.15, 2), 3]]); seg('pit', a, b)
cards.append({'type': 'pill', 't0': round(a + 0.08, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'THE PIT', 'sub': 'BUILT BY @LIGON_M70', 'border': '#8cff9a', 'color': '#8cff9a'})
kfx(a + 0.02, 'whoosh-fast-medium', 0.7); fxg(a + 0.15, 'march', 0.5); fxg(tH8 - 0.15, 'creak', 0.8); fxg(tH8 - 0.1, 'slam', 0.7); kfx(tH8 + 0.02, 'swish-medium', 0.8); fxg(tH8 + 0.5, 'thud', 0.7); kfx(tH8 + 0.3, 'notification-failure-wobble', 0.7)
capt(8, [("MY *PIT*.", 2)])

# ------------------------------------------------------------------ 9 · my skeletons: one cut, a crescent of light down the tunnel, the patrol falls apart; the necromancer raises his hand: nothing gets up
a = T[9] - 0.06; b = T[10] - 0.06; tS9 = round(WE(9, 1) - 0.12, 3)
SK9 = IN23(lhA=1, lhRoom=2, lhU=K((a, 111.9), (tS9, 113.6, 'linear')), lhRun=K((a, 1), (tS9 - 0.05, 1), (tS9, 0)), lhAtk=K((tS9, 0), (tS9 + 0.4, 1, 'linear')), swA=K((tS9 + 0.14, 0), (tS9 + 0.62, 1, 'linear')), swP0=list(PZ(114.4, 1.2)), swP1=list(PZ(124.6, 1.2)), swK=1.1,
           pshat=K((tS9 + 0.24, 0), (tS9 + 0.8, 1, 'linear')), nCast=K((tS9 + 0.6, 0), (b, 1)))
scut(a, b, *PZ(117.4, 1.0), 270, 540, 40, 44, SK9, cy=850, shakes=[[round(tS9 - a + 0.25, 2), 5]]); seg('skel', a, b)
cards.append({'type': 'pill', 't0': round(a + 0.08, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'THE NECROMANCER', 'sub': 'BUILT BY @AXEV03', 'border': '#8cff9a', 'color': '#8cff9a'})
kfx(a + 0.02, 'whoosh-fast-medium', 0.7); fxg(a + 0.1, 'march', 0.5); kfx(tS9 + 0.1, 'swish-hard', 1.2); fxg(tS9 + 0.14, 'cut', 0.9); kfx(tS9 + 0.3, 'impact-medium-hard', 1.4); fxg(tS9 + 0.32, 'clash', 0.7); fxg(tS9 + 0.45, 'thud', 0.6); fxg(tS9 + 0.62, 'thud', 0.5)
capt(9, [("MY *SKELETONS*.", 2)])

# ------------------------------------------------------------------ 10 · my arrows: the stone sinks, the wall fires; his sword is already up
a = T[10] - 0.06; b = T[11] - 0.06; tV10 = round(WE(10, 1) - 0.1, 3); HP10 = PZ(C2 - 0.55, 0)                    # he turns round: the arrows come from behind him, and stop on his blade
AR10 = IN23(lhA=1, lhRoom=2, lhU=K((a, C2 - 2.0), (tV10 + 0.1, C2 - 0.55, 'linear')), lhRun=K((a, 1), (tV10 + 0.05, 1), (tV10 + 0.12, 0)), dgPlate=K((tV10, 0), (tV10 + 0.08, 1)), qVolley=K((tV10 + 0.04, 0), (tV10 + 0.62, 1, 'linear')), qVP=[round(HP10[0] - 0.3, 3), round(HP10[1] + 0.3, 3), round(HP10[2] + 1.3, 3)], lhF=K((a, 1), (tV10 + 0.02, 1), (tV10 + 0.05, -1)),
            lhGuard=K((tV10, 0), (tV10 + 0.14, 1)), spkA=K((tV10 + 0.24, 0), (tV10 + 0.85, 1, 'linear')), spkP=[round(HP10[0] - 0.28, 3), round(HP10[1] + 0.28, 3), round(HP10[2] + 1.4, 3)], spkK=1.0)
scut(a, b, *PZ(C2 - 0.6, 1.0), 270, 540, 50, 55, AR10, cy=850, shakes=[[round(tV10 - a + 0.24, 2), 4]]); seg('arrows', a, b)
cards.append({'type': 'pill', 't0': round(a + 0.08, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'THE ARROW WALL', 'sub': 'BUILT BY @MOTO.K$AWX', 'border': '#5ef2ff', 'color': '#5ef2ff'})
kfx(a + 0.02, 'whoosh-fast-medium', 0.7); fxg(a + 0.1, 'march', 0.5); fxg(tV10, 'lockclick', 0.9); kfx(tV10 + 0.05, 'zip-out-hard', 0.9); kfx(tV10 + 0.12, 'zip-out-medium', 0.8); fxg(tV10 + 0.26, 'clash', 0.8); fxg(tV10 + 0.36, 'clang', 0.6); fxg(tV10 + 0.46, 'clash', 0.6); fxg(tV10 + 0.56, 'clang', 0.5)
capt(10, [("MY *ARROWS*.", 2)])

# ------------------------------------------------------------------ 11 · my Minotaur: he charges down the corridor of the labyrinth, swings; the blade stops him; he drops to his knees
a = T[11] - 0.06; b = T[12] - 0.06; tM11 = round(WE(11, 1) - 0.02, 3)
MN11 = IN23(lhA=1, lhRoom=1, lhX=K((a, -34.7), (tM11 - 0.1, -35.6, 'linear')), lhY=-0.35, lhZ=LB, lhF=-1, lhRun=K((a, 1), (tM11 - 0.15, 1), (tM11 - 0.1, 0)), lhGuard=K((tM11 - 0.16, 0), (tM11 - 0.02, 1), (tM11 + 0.35, 1), (tM11 + 0.5, 0)),
            mnPath=[-40.2, -0.35, -37.0, -0.35], mnU=K((a, 0.0), (tM11, 3.1, 'linear')), mnf=1, mnRise=K((a, 1), (tM11 + 0.22, 1), (tM11 + 0.6, 0.0)), mnRun=K((a, 1), (tM11, 1), (tM11 + 0.05, 0)), mnRoar=K((a, 1), (tM11 + 0.2, 1), (tM11 + 0.4, 0)), mnSwing=K((tM11 - 0.22, 0), (tM11 + 0.04, 1)),
            spkA=K((tM11, 0), (tM11 + 0.6, 1, 'linear')), spkP=[-36.25, -0.35, LB + 1.7], spkK=1.3)
scut(a, b, -37.0, -0.35, LB + 1.5, 270, 540, 56, 62, MN11, cy=850, shakes=[[round(tM11 - a, 2), 8]]); seg('mino', a, b)
cards.append({'type': 'pill', 't0': round(a + 0.08, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'THE MINOTAUR', 'sub': 'BUILT BY ED (TIKTOK)', 'border': '#5ef2ff', 'color': '#5ef2ff'})
kfx(a + 0.02, 'whoosh-fast-medium', 0.7); fxg(a + 0.05, 'roar', 0.6); fxg(a + 0.15, 'rumble', 0.6); kfx(tM11, 'cinematic-slam-big', 2.2); fxg(tM11 + 0.01, 'clash', 1.0); kfx(tM11 + 0.05, 'cinematic-metal-big', 1.2); fxg(tM11 + 0.55, 'thud', 0.9); flash(tM11, 0.2)
capt(11, [("MY *MINOTAUR*.", 2)])

# ------------------------------------------------------------------ 12 · my hydra: five heads roar; one cut; they sink
a = T[12] - 0.06; b = T[13] - 0.06; tS12 = round(WE(12, 1) - 0.2, 3)
HY12 = IN23(lhA=1, lhRoom=3, lhX=K((a, -31.7), (tS12, -32.7, 'linear')), lhY=-1.7, lhZ=HZF, lhF=-1, lhRun=K((a, 1), (tS12 - 0.05, 1), (tS12, 0)), hyRoar=K((a, 0.3), (tS12, 1), (tS12 + 0.5, 1), (tS12 + 0.8, 0)), lhAtk=K((tS12, 0), (tS12 + 0.4, 1, 'linear')),
            swA=K((tS12 + 0.14, 0), (tS12 + 0.6, 1, 'linear')), swP0=[-33.3, -1.9, HZF + 1.3], swP1=[-40.0, -2.6, HZF + 2.7], swK=1.5, hyA=K((tS12 + 0.42, 1), (tS12 + 1.05, 0.1)), hySpl=K((tS12 + 0.55, 0), (tS12 + 1.35, 1, 'linear')))
scut(a, b, -36.4, -2.6, HZF + 2.5, 270, 540, 44, 48, HY12, cy=850, shakes=[[round(tS12 - a + 0.3, 2), 6]]); seg('hydra', a, b)
cards.append({'type': 'pill', 't0': round(a + 0.08, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'THE HYDRA', 'sub': 'BUILT BY @KYLERALBERT1', 'border': '#8cff9a', 'color': '#8cff9a'})
kfx(a + 0.02, 'whoosh-fast-medium', 0.7); fxg(a + 0.05, 'roar', 0.7); kfx(tS12 + 0.1, 'swish-hard', 1.2); fxg(tS12 + 0.14, 'cut', 1.0); kfx(tS12 + 0.36, 'impact-heavy-hard', 1.6); fxg(tS12 + 0.6, 'splash', 1.0); kfx(tS12 + 0.62, 'props-splash', 1.0)
capt(12, [("MY *HYDRA*.", 2)])

# ------------------------------------------------------------------ 13 · he never even ran (a cut-in: the hero, close, walking; almost silence)
a = T[13] - 0.06; b = T[14] - 0.06
ccut3(a, b, 2, dict(hfBg=1, hfWalk=1), z0=0.74, z1=0.9, x0=-30, y0=150, y1=175, cy=820, drift=1)
kfx(a + 0.02, 'whoosh-slow-medium', 0.6); fxg(a + 0.15, 'march', 0.7); fxg(a + 0.6, 'march', 0.7); fxg(a + 1.05, 'march', 0.7); fxg(a + 0.3, 'heartbeat', 0.8); fxg(a + 1.2, 'heartbeat', 0.8)
capt(13, [("HE NEVER", 2), ("EVEN !RAN!.", 2)])

# ------------------------------------------------------------------ 14 · he hunts dragons, and Minus is half dragon: the Heart room. Then the duel, without a word:
#   the clash (cut-in) · two blows on the shield, it breaks · Minus vanishes, comes back behind him, breathes fire: the blade splits it · one cut: Minus is down · he walks to the Heart, raises his sword · midnight
a = T[14] - 0.06; t14b = W(14, 3) - 0.14; e14 = END(14); tCl = F30(e14 + 0.12)
HR = dict(lhA=1, lhRoom=1, lhZ=HZF, spB=0)
ZIN = dict(zx=ZD[0], zy=ZD[1], zz=HZF, zf=1, zfear=1, zmouth=3, zears=-1)
MIN = dict(mhA=1, mhY=MD[1], mhBook=1)
R14 = IN23(HR, ZIN, MIN, lhX=K((a, -43.4), (t14b + 0.25, HD[0], 'linear')), lhY=HD[1], lhF=-1, lhRun=K((a, 1), (t14b + 0.2, 1), (t14b + 0.3, 0)), mhX=MD[0], mhZ=MD[2], mhF=1, mhFly=1, mhBookO=1, mhGrin=0.1, mhCast=K((t14b - 0.4, 0), (t14b, 1)))
scut(a, t14b, -47.6, -3.1, HZF + 1.8, 270, 560, 50, 56, R14, cy=870)
cards.append({'type': 'pill', 't0': round(W(14, 1) - 0.05, 2), 't1': round(t14b - 0.05, 2), 'y': 228, 'text': 'THE LEGENDARY HERO', 'sub': 'HE HUNTS DRAGONS', 'border': '#ef5a4a', 'color': '#ffd43b'})
ccut3(t14b, tCl + 0.1, 3, dict(clU=K((t14b, 0), (t14b + 0.42, 1)), clHit=K((tCl, 0), (tCl + 0.5, 1)), anImp=IMP(tCl), anSx=296, anSy=462), z0=1.0, z1=1.0, cy=905, shakes=[[round(tCl - t14b, 2), 8]])
tD1 = round(tCl + 0.1, 3); tD2 = round(tD1 + 1.15, 3); tD3 = round(tD2 + 1.45, 3); tD4 = round(tD3 + 1.1, 3); tD5 = round(tD4 + 1.4, 3); tMid = F30(tD5 + 0.5); b = T[15] - 0.06
DU = IN23(HR, ZIN, MIN, lhY=HD[1])
D1 = M(DU, lhX=HD[0], lhF=-1, mhX=MD[0], mhZ=MD[2], mhF=1, mhFly=1, mhBookO=1, mhGrin=0, mhCast=1, shF=1, shA=K((tD1, 1), (tD2, 1)), lhAtk=K((tD1 + 0.05, 0), (tD1 + 0.4, 1, 'linear'), (tD1 + 0.45, 0), (tD1 + 0.82, 1, 'linear')),
       shHit=K((tD1 + 0.2, 0), (tD1 + 0.55, 1, 'linear'), (tD1 + 0.6, 0)), shBrk=K((tD1 + 0.66, 0), (tD1 + 1.1, 1, 'linear')))
scut(tD1, tD2, -47.3, -3.2, HZF + 2.0, 270, 560, 76, 83, D1, cy=880, shakes=[[0.24, 6], [0.68, 9]]); seg('d1', tD1, tD2)
tSw = round(tD2 + 0.3, 3)                                                                   # he is gone ... and over him
D2 = M(DU, lhX=HD[0], lhF=-1, mhX=K((tSw, MD[0]), (tSw + 0.01, MB[0])), mhZ=K((tSw, MD[2]), (tSw + 0.01, MB[2])), mhF=1, mhFly=1, mhBookO=1, mhGrin=0.7, mhInv=K((tD2, 0), (tD2 + 0.2, 1), (tSw + 0.1, 1), (tSw + 0.28, 0)), shA=0,
       mhFire=K((tSw + 0.32, 0), (tD3 - 0.05, 0.97, 'linear')), mhFireT=[HD[0] - 0.1, HD[1], HZF + 2.5], lhRaise=K((tSw + 0.2, 0), (tSw + 0.4, 1)), spkA=K((tSw + 0.55, 0), (tD3 - 0.1, 0.9, 'linear')), spkP=[HD[0] - 0.2, HD[1], HZF + 3.0], spkK=1.0)
scut(tD2, tD3, -46.9, -3.2, HZF + 2.6, 270, 560, 70, 66, D2, cy=880, shakes=[[round(tSw + 0.55 - tD2, 2), 5]]); seg('d2', tD2, tD3)
D3 = M(DU, lhX=HD[0], lhF=-1, mhF=1, mhInv=0, shA=0, lhRaise=K((tD3, 1), (tD3 + 0.06, 0)), lhAtk=K((tD3, 0), (tD3 + 0.36, 1, 'linear')), swA=K((tD3 + 0.1, 0), (tD3 + 0.42, 1, 'linear')), swP0=[HD[0] - 0.2, HD[1], HZF + 2.2], swP1=[MB[0], MB[1], HZF + 4.6], swK=1.0,
       mhX=K((tD3 + 0.3, MB[0]), (tD3 + 0.8, MDN[0])), mhY=K((tD3 + 0.3, MB[1]), (tD3 + 0.8, MDN[1])), mhZ=K((tD3 + 0.3, MB[2]), (tD3 + 0.8, 0.0, 'in')), mhFly=K((tD3 + 0.3, 1), (tD3 + 0.45, 0)), mhDown=K((tD3 + 0.3, 0), (tD3 + 0.8, 1)), mhBookO=K((tD3 + 0.3, 1), (tD3 + 0.31, 0)), mhGrin=0,
       spkA=K((tD3 + 0.3, 0), (tD3 + 0.85, 1, 'linear')), spkP=[MB[0], MB[1], HZF + 4.0], spkK=1.4)
scut(tD3, tD4, -46.8, -2.9, HZF + 2.3, 270, 560, 66, 62, D3, cy=880, shakes=[[0.3, 9], [0.8, 5]]); seg('d3', tD3, tD4)
DWN = dict(mhX=MDN[0], mhY=MDN[1], mhZ=0, mhF=-1, mhFly=0, mhDown=1, mhGrin=0, mhBookO=0)
D4 = M(DU, DWN, lhX=K((tD4 + 0.1, HD[0]), (tD4 + 0.9, HS[0], 'linear')), lhY=K((tD4 + 0.1, HD[1]), (tD4 + 0.9, HS[1], 'linear')), lhF=-1, lhRun=K((tD4, 0), (tD4 + 0.1, 1), (tD4 + 0.85, 1), (tD4 + 0.93, 0)), lhRaise=K((tD4 + 0.9, 0), (tD4 + 1.28, 1)), zbang=K((tD4 + 0.85, 0), (tD4 + 1.05, 1)))
scut(tD4, tD5, -48.6, -3.1, HZF + 2.0, 270, 560, 58, 66, D4, cy=880); seg('d4', tD4, tD5)
ccut3(tD5, b, 1, dict(hsU=K((tD5, 0.1), (tMid, 1.0)), hsCrk=K((tMid, 0), (b, 0.85)), hsZero=1, anImp=IMP(tMid, 3, 2), anSx=278, anSy=340), z0=1.04, z1=1.2, y0=-10, y1=-40, cy=738, noHud=False, shakes=[[round(tMid - tD5, 2), 10]]); seg('strike', tD5, b)
cards.append({'type': 'pill', 't0': round(tMid + 0.2, 2), 't1': round(b - 0.1, 2), 'y': 228, 'text': 'IF THE HEART BREAKS: GAME OVER', 'sub': '12:00 AM · MIDNIGHT', 'border': '#ef5a4a', 'color': '#ff6a6a'})
fxg(a + 0.08, 'whoosh', 0.5); fxg(a + 0.2, 'march', 0.6); fxg(a + 0.65, 'march', 0.6); fxg(W(14, 1), 'horn', 0.5); kfx(t14b, 'whoosh-medium-hard', 0.9); fxg(t14b + 0.1, 'shing', 0.7); fxg(t14b + 0.15, 'orb', 0.6); kfx(tCl, 'riser-1s-strong', 1.1)
kfx(tCl, 'cinematic-slam-massive', 2.6); fxg(tCl + 0.01, 'clash', 1.0); kfx(tCl + 0.04, 'cinematic-metal-massive', 1.4); flash(tCl + 0.1, 0.3)
kfx(tD1 + 0.1, 'swish-hard', 1.0); fxg(tD1 + 0.22, 'clash', 0.9); kfx(tD1 + 0.22, 'impact-medium-hard', 1.3); kfx(tD1 + 0.5, 'swish-hard', 1.0); kfx(tD1 + 0.66, 'cinematic-slam-big', 2.0); fxg(tD1 + 0.68, 'crack', 1.0); kfx(tD1 + 0.7, 'shimmer-short-bright', 0.9)
kfx(tD2 + 0.02, 'appear-poof', 0.9); kfx(tSw + 0.12, 'appear-materialise', 0.8); fxg(tSw + 0.3, 'growl', 0.8); fxg(tSw + 0.36, 'sizzle', 0.9); kfx(tSw + 0.35, 'whoosh-slow-hard', 1.0); fxg(tSw + 0.62, 'clash', 0.6); fxg(tSw + 0.8, 'sizzle', 0.8)
kfx(tD3 + 0.05, 'swish-hard', 1.2); fxg(tD3 + 0.12, 'cut', 1.0); kfx(tD3 + 0.3, 'cinematic-slam-big', 2.2); kfx(tD3 + 0.3, 'impact-heavy-hard', 1.6); fxg(tD3 + 0.72, 'thud', 1.0); flash(tD3 + 0.3, 0.25)
fxg(tD4 + 0.15, 'march', 0.8); fxg(tD4 + 0.5, 'march', 0.8); fxg(tD4 + 0.85, 'march', 0.8); fxg(tD4 + 0.2, 'heartbeat', 0.9); fxg(tD4 + 0.95, 'shing', 0.9); fxg(tD4 + 1.0, 'heartbeat', 1.0); kfx(tMid, 'riser-1s-strong', 1.2)
kfx(tMid, 'cinematic-slam-massive', 2.8); kfx(tMid, 'cinematic-metal-big', 1.6); fxg(tMid + 0.02, 'crack', 1.0); fxg(tMid + 0.05, 'toll', 1.0); flash(tMid + 5 / 30, 0.35); fxg(tMid + 0.7, 'heartbeat', 1.0); fxg(tMid + 1.5, 'heartbeat', 0.8)
capt(14, [("HE !HUNTS!", 2), ("!DRAGONS!.", 1), ("AND *MINUS*...", 2), ("IS *HALF*", 2), ("!DRAGON!.", 1)])

# ------------------------------------------------------------------ 15 · jerv picked the chapter: Reality, the strongest of them all (the page of the chapters); but every chapter needs a key, and I only had one (Zero, the red key)
#   then, without a word: he throws it · it goes into the seal of REALITY and turns · THE CLUE, 0.5 s: on the hero's chest, a keyhole lights up red · the chains break: OPEN
a = T[15] - 0.06; t15r = W(15, 4) - 0.06; t15b = W(15, 10) - 0.1; t15k = W(15, 15) - 0.06; e15 = END(15); tThr = F30(e15 + 0.22); tK2 = round(tThr + 0.5, 3); tClue = F30(tK2 + 0.62); tK3 = round(tClue + 0.5, 3); tOpn = round(tK3 + 0.38, 3); b = T[16] - 0.06
PG5 = dict(bkO=1, bkSil=0, bkKey=0.2, bkPg=5, bkCa=1)
ccut(a, t15b, 1, M(PG5, bkFlip=K((a, 7), (a + 0.24, 8, 'linear')), bkCa=K((a, 0), (a + 0.2, 0), (a + 0.34, 1)), bkL2=K((t15r, 0), (t15r + 0.35, 1))), z0=1.08, z1=1.3, x0=30, y0=-10, x1=56, cy=746, shakes=[[round(t15r - a, 2), 3]])
cards.append({'type': 'pill', 't0': round(t15r, 2), 't1': round(t15b - 0.05, 2), 'y': 182, 'text': 'TOP COMMENT: REALITY', 'sub': '@JERV_MOJS · INSTAGRAM', 'border': '#ffd43b', 'color': '#ffd43b'})
AFT = M(DU, DWN, lhX=HS[0], lhY=HS[1], lhF=-1, lhGuard=0.6, dgCrack=1, mhDown=0.55, mhBookO=1)                                   # after midnight: his sword on the Heart, Minus sitting up with the book
scut(t15b, tThr, ZD[0] + 0.25, ZD[1], HZF + 1.3, 270, 580, 100, 112, M(AFT, zfear=K((t15b, 1), (t15k - 0.3, 0.3)), zmouth=0, zk23=K((t15k - 0.55, 0), (t15k - 0.25, 1)), zlooky=K((t15k - 0.5, 0), (t15k, -1)), zears=K((t15b, -1), (t15k, 0.5))), cy=870, shakes=[[round(t15k - t15b, 2), 2]])
tKf = round(tThr + 0.24, 3)
scut(tThr, tKf, -49.0, -2.8, HZF + 1.9, 270, 560, 54, 52, M(AFT, zfear=0, zmouth=3, zears=1, kyT=K((tThr, 0.01), (tKf + 0.3, 0.99, 'linear')), kyP0=[ZD[0] + 0.4, ZD[1], HZF + 2.4], kyP1=[MDN[0] - 0.2, MDN[1], HZF + 0.8]), cy=870)
ccut3(tKf, tK2, 4, dict(kfU=K((tKf, 0.1), (tK2, 1.0, 'linear')), anSpd=0.8, anSx=430, anSy=290), z0=1.0, z1=1.12, cy=880, drift=0)
ccut(tK2, tClue, 1, M(PG5, bkL2=1, bkUn2=K((tK2, 0.0), (tClue, 0.44, 'linear'))), z0=1.5, z1=1.7, x0=64, y0=-2, cy=746)
ccut3(tClue, tK3, 2, dict(hfBg=2, lhGuard=0, hfKey=K((tClue, 0.15), (tClue + 0.1, 1), (tK3, 1))), z0=1.5, z1=1.58, x0=30, y0=-40, cy=880, drift=0)
ccut(tK3, b, 1, M(PG5, bkL2=1, bkUn2=K((tK3, 0.44), (tK3 + 0.75, 1.0, 'linear'))), z0=1.6, z1=1.42, x0=64, y0=-2, x1=52, cy=746, shakes=[[round(tOpn - tK3, 2), 6]])
fxg(a + 0.05, 'orb', 0.5); kfx(a + 0.06, 'props-page-turn', 0.9); fxg(t15r, 'ding', 0.7); kfx(t15r + 0.02, 'shimmer-short-bright', 0.7); fxg(W(15, 13), 'chain', 0.5); kfx(t15b + 0.02, 'whoosh-fast-soft', 0.5); fxg(t15k - 0.5, 'shing', 0.7); kfx(t15k - 0.45, 'shimmer-medium-sparkle', 0.6); fxg(t15k, 'heartbeat', 0.8)
kfx(tThr, 'swish-hard', 1.0); kfx(tThr + 0.02, 'whoosh-medium-hard', 0.9); kfx(tK2, 'zip-in-hard', 0.9); kfx(tK2 + 0.3, 'mechanical-latch-heavy', 1.2); fxg(tK2 + 0.5, 'lockclick', 1.0)
fxg(tClue, 'heartbeat', 1.0); fxg(tClue + 0.02, 'zap', 0.15); kfx(tK3 + 0.02, 'mechanical-lock-heavy', 1.4); fxg(tK3 + 0.2, 'chain', 0.8); kfx(tOpn, 'cinematic-drum-big', 2.2); kfx(tOpn, 'boom-hit-strong', 1.6); kfx(tOpn + 0.02, 'shimmer-long-bright', 1.1); flash(tOpn, 0.35)
capt(15, [("*JERV* PICKED", 2), ("THE CHAPTER:", 2), ("*REALITY*.", 1), ("THE *STRONGEST*", 2), ("OF THEM ALL.", 3), ("BUT EVERY CHAPTER", 3), ("NEEDS A !KEY!...", 3), ("AND I ONLY", 3), ("HAD !1!.", 2)])

# ------------------------------------------------------------------ 16 · so Minus rewrote one line: THE HERO REACHED THE HEART, struck; THE HERO NEVER GOT IN writes itself. Then the night rewinds (the second spectacle)
a = T[16] - 0.06; e16 = END(16); tWr = round(e16 + 0.12, 3); tWe = round(tWr + 1.35, 3); tRw = F30(tWe + 0.5)
ccut(a, tRw, 1, dict(bkO=1, bkSil=0, bkKey=0.2, bkPg=4, bkFlip=K((a, 8), (a + 0.24, 9, 'linear')), bkCa=K((a, 0), (a + 0.2, 0), (a + 0.32, 1)), rwS=K((W(16, 2) - 0.05, 0), (e16 + 0.05, 1, 'linear')), rwW=K((tWr, 0), (tWe, 1, 'linear'))),
     z0=1.12, z1=1.46, x0=30, y0=-6, x1=84, y1=-18, cy=760, shakes=[[round(tWe - a, 2), 5]])
fxg(a + 0.05, 'orb', 0.5); kfx(a + 0.06, 'props-page-turn', 0.9); kfx(W(16, 2), 'writing-marker-draw', 0.9); kfx(W(16, 2) + 0.35, 'writing-marker-draw', 0.9); kfx(W(16, 3) + 0.25, 'writing-marker-draw', 0.9)
kfx(tWr, 'writing-pen-write', 1.0); kfx(tWr + 0.5, 'writing-pen-write', 1.0); kfx(tWr + 0.95, 'writing-pen-write', 1.0); kfx(tRw, 'riser-2s-strong', 1.3); fxg(tWe, 'impact', 0.7); kfx(tWe + 0.02, 'shimmer-long-sparkle', 1.0); fxg(tWe + 0.1, 'heartbeat', 0.9)
capt(16, [("SO *MINUS*", 2), ("REWROTE", 1), ("!1 LINE!.", 2)])
RV = [('strike', 0.42), ('d4', 0.3), ('d3', 0.3), ('d2', 0.3), ('d1', 0.28), ('hydra', 0.3), ('mino', 0.3), ('arrows', 0.26), ('skel', 0.3), ('pit', 0.26), ('gate', 0.3), ('dash', 0.44), ('dome', 0.5)]
tRe = round(T[17] - 0.3, 3); kR = (tRe - tRw) / sum(d_ for _, d_ in RV); rT = {}; tt_ = tRw
for nm_, d_ in RV: rT[nm_] = (round(tt_, 3), round(tt_ + d_ * kR, 3)); rev(nm_, *rT[nm_]); tt_ += d_ * kR
kfx(tRw, 'cinematic-slam-big', 2.0); kfx(tRw + 0.02, 'reverse-whoosh-long-strong', 1.4); fxg(tRw + 0.05, 'rewind', 1.0); kfx(tRw + 0.1, 'digital-glitch-clear', 0.9); kfx(tRw + 1.0, 'time-clock-fast', 0.9); kfx(tRw + 1.1, 'digital-scramble', 0.7); fxg(tRw + 1.3, 'rewind', 0.9)
kfx(tRw + 2.0, 'reverse-whoosh-long-strong', 1.2); kfx(tRw + 2.2, 'digital-glitch-clear', 0.8); fxg(tRw + 2.5, 'rewind', 0.9); kfx(tRe, 'riser-1s-strong', 1.2); kfx(tRe, 'boom-drop-strong', 2.2); kfx(tRe + 0.02, 'shimmer-long-bright', 1.0); flash(tRw, 0.6); flash(tRe, 0.5)

# ------------------------------------------------------------------ 17 · 11:52, again: the barrier stands, he is outside, my knights are back, my Heart is beating
a = T[17] - 0.06; t17b = W(17, 4) - 0.1; t17c = W(17, 6) - 0.1; t17d = W(17, 10) - 0.1; b = T[18] - 0.06
NEW = OUT23(DOME, HOUT, lhD=14.5, k23A=1, zKey=0)
cut(tRe, [[0] + A(*GW(0, 6.2, 4.0), 270, 520, 18.0) + [18.0], [round(t17b - tRe, 3)] + A(*GW(0, 6.2, 4.0), 270, 520, 19.2) + [19.2, 'sine']], night=0, noHud=False, logz=True, px=True, drift=2.0, push=0.0, set=dict(DGB, **M(NEW, brFl=K((tRe, 1), (tRe + 0.5, 0)))), cy=840)
cards.append({'type': 'pill', 't0': round(T[17] - 0.05, 2), 't1': round(t17b - 0.05, 2), 'y': 228, 'text': '11:52 PM', 'sub': 'AGAIN', 'border': '#ffd43b', 'color': '#ffd43b'})
scut(t17b, t17c, *GW(0.5, 13.3, 2.1), 270, 560, 58, 62, NEW, cy=850)
scut(t17c, t17d, *GW(0, 7.3, 1.5), 270, 580, 31, 33, NEW, cy=880)
scut(t17d, b, HC23[0] + 0.3, HC23[1] + 0.4, HZF + 2.4, 270, 540, 52, 58, IN23(spB=1, zx=None, zy=None, zz=None), cy=860)
fxg(T[17], 'pop', 0.5); fxg(W(17, 3), 'tick', 0.6); kfx(t17b + 0.02, 'whoosh-fast-soft', 0.5); fxg(t17b + 0.2, 'orb', 0.4); kfx(t17c + 0.02, 'whoosh-fast-soft', 0.5); fxg(t17c + 0.15, 'clang', 0.6); fxg(t17c + 0.2, 'growl_low', 0.5); kfx(t17d + 0.02, 'whoosh-fast-soft', 0.5); fxg(t17d + 0.25, 'heartbeat', 1.0); fxg(t17d + 1.1, 'heartbeat', 0.9)
capt(17, [("*11:52*.", 3), ("AGAIN.", 1), ("HE'S *OUTSIDE*.", 2), ("MY *KNIGHTS*", 2), ("ARE BACK.", 2), ("MY !HEART!", 2), ("IS BEATING.", 2)])

# ------------------------------------------------------------------ 18 · it cost me my only key (Zero, his empty hand); dr doom on TikTok wanted chaos: chaos does not need a key (its seal cracks by itself)
a = T[18] - 0.06; t18b = W(18, 6) - 0.1; t18c = W(18, 13) - 0.1; tBst = round(WE(18, 17) + 0.06, 3); b = T[19] - 0.06
scut(a, t18b, *ZWALL, 270, 600, 92, 100, M(NEW, zears=-1, zlooky=1, bkHO=1, mnGrin=0.5), cy=790)
PG5b = M(PG5, bkL2=1, bkUn2=1)
ccut(t18b, t18c, 1, M(PG5b, bkL3=K((W(18, 12) - 0.05, 0), (W(18, 12) + 0.3, 1)), bkUn3=K((W(18, 12), 0), (t18c, 0.2, 'linear'))), z0=1.2, z1=1.34, x0=44, y0=40, x1=56, y1=60, cy=800)
cards.append({'type': 'comment', 't0': round(W(18, 7) - 0.2, 2), 't1': round(t18c - 0.05, 2), 'y': 250, 'user': 'dr doom', 'plat': 'TIKTOK', 'noAt': 1, 'badge': 'FIRST COMMENT', 'likes': 1, 'text': 'chaos', 'tsize': 24})
ccut(t18c, b, 1, M(PG5b, bkL3=1, bkUn3=K((t18c, 0.2), (tBst, 0.45, 'linear'), (b, 1.0, 'linear'))), z0=1.5, z1=1.74, x0=62, y0=96, y1=104, cy=800, shakes=[[round(tBst - t18c, 2), 8]])
kfx(a + 0.04, 'whoosh-fast-soft', 0.5); kfx(W(18, 5), 'notification-failure-low', 0.7); kfx(t18b + 0.02, 'whoosh-fast-medium', 0.6); fxg(W(18, 7) - 0.2, 'pop', 0.6); fxg(W(18, 12), 'growl_low', 0.7); fxg(W(18, 12) + 0.1, 'chain', 0.7)
kfx(t18c + 0.02, 'whoosh-fast-medium', 0.6); fxg(t18c + 0.1, 'crack', 0.8); fxg(t18c + 0.5, 'crack', 0.8); kfx(tBst, 'cinematic-thunder-big', 2.4); kfx(tBst, 'cinematic-slam-big', 1.8); fxg(tBst + 0.03, 'crack', 1.0); kfx(tBst + 0.05, 'digital-corrupt', 0.9); fxg(tBst + 0.1, 'growl', 0.8); flash(tBst, 0.3)
capt(18, [("IT COST ME", 3), ("MY ONLY !KEY!.", 3), ("AND *DR*  *DOOM*", 3), ("ON TIKTOK", 2), ("WANTED !CHAOS!...", 2), ("!CHAOS!", 1), ("DOESN'T NEED", 2), ("A KEY.", 2)])

# ------------------------------------------------------------------ 19 · it is open: what does it do? you decide · 20 · 79 likes: 1,219 XP; new here? follow
a = T[19] - 0.06; d_ = T[20] - 0.06
END23 = M(NEW, bkHO=1, mnCast=0.6, mnGrin=0)
scut(a, d_, *GW(0.4, 2.6, 5.6), 270, 640, 40, 33, END23, cy=850)
cards.append({'type': 'vote', 't0': round(W(19, 2) - 0.05, 2), 't1': round(d_ - 0.05, 2), 'y': 300, 's': 0.86, 'l1': '!CHAOS! IS OPEN.', 'l2': '*WHAT DOES IT DO?*', 'pill': 'MOST LIKED COMMENT WINS'})
kfx(a + 0.04, 'whoosh-medium-medium', 0.6); fxg(W(19, 2) - 0.05, 'impact', 0.6); fxg(W(19, 6), 'ding', 0.5); fxg(W(19, 8), 'ding', 0.4)
capt(19, [("IT'S !OPEN!.", 2), ("WHAT DOES", 2), ("IT *DO*?", 2), ("*YOU* DECIDE.", 2), ("THE MOST LIKED", 3), ("COMMENT WINS.", 2)])
D = round(END(20) + 2.1, 2)
a = T[20] - 0.06; t20n = W(20, 10) - 0.08; tL = W(20, 0) - 0.05; tX = W(20, 3) - 0.05
scut(a, t20n, *ZWALL, 270, 600, 86, 94, M(END23, zglow=K((a, 0.4), (tX, 0.4), (tX + 0.4, 1)), zears=1, zlooky=0), cy=790, shakes=[[round(tX - a, 2), 3]])
cards.append({'type': 'count', 't0': round(tL, 2), 't1': round(tX - 0.08, 2), 'y': 300, 'n': 79, 'from': 0, 'dur': 0.8, 'suffix': '', 'sub': 'LIKES', 'color': '#ff6a8a'})
cards.append({'type': 'pill', 't0': round(tX, 2), 't1': round(t20n - 0.05, 2), 'y': 300, 'text': '1,219 / 2,000 XP', 'sub': '+79 XP', 'border': '#8cff9a', 'color': '#8cff9a'})
scut(t20n, D, *GW(-1.2, 6.2, 4.0), 270, 560, 17.6, 18.4, END23, cy=780)
cards.append({'type': 'rules', 't0': round(t20n + 0.02, 2), 't1': round(END(20) + 0.25, 2), 'y': 320, 'head': 'NEW HERE?', 'r1': '1 LIKE OR 1 FOLLOW = +1 XP', 's1': 'ZERO GROWS WITH YOU', 'r2': 'TOP COMMENT = MY NEXT MOVE', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
cards.append({'type': 'endcard', 't0': round(END(20) + 0.3, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 23', 'pill': 'FOLLOW FOR DAY 24'})
kfx(a + 0.04, 'whoosh-fast-soft', 0.5); fxg(tL, 'ding', 0.6); fxg(tL + 0.05, 'sparkle', 0.5); fxg(tX, 'impact', 0.7); fxg(tX + 0.1, 'sparkle', 0.6); flash(tX, 0.25); kfx(t20n + 0.02, 'whoosh-medium-medium', 0.6); fxg(t20n + 0.05, 'pop', 0.5); fxg(END(20) + 0.3, 'impact', 0.6)
capt(20, [("*79* LIKES:", 3), ("*1,219* XP!", 7), ("NEW HERE?", 2), ("*FOLLOW*.", 1), ("TOMORROW,", 1), ("*YOU* DECIDE.", 2)])
