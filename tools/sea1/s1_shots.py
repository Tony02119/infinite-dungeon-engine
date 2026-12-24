# ------------------------------------------------------------------ 1 · cold open: a shape the size of an island slides under the ship; then the depths: one eye opens
cards.append({'type': 'pill', 't0': -0.4, 't1': round(W(1, 5) - 0.12, 2), 'y': 132, 'text': 'NEW GAME', 'sub': 'DAY 1', 'border': '#ffd43b', 'color': '#ffd43b'})
tS = W(1, 5) - 0.1; tU = W(1, 9) - 0.1                                                     # "on" (day seven): down into the depths · "comes": the eye opens
SWIM = dict(krA=1, krPose=0, krDir=1, krEye=0, krS=1.15, krTop=1, ksS=1.15, krSw=2.4, ksEye=K((W(1, 3) - 0.1, 0), (W(1, 4) + 0.2, 0.55)),
            ksX=K((0, SW(-4, 0.5)[0]), (tS + 0.3, SW(24, 0.5)[0], 'linear')), ksY=K((0, SW(-4, 0.5)[1]), (tS + 0.3, SW(24, 0.5)[1], 'linear')),
            krX=K((0, SW(-4, -2)[0]), (tS + 0.3, SW(24, -2)[0], 'linear')), krY=K((0, SW(-4, -2)[1]), (tS + 0.3, SW(24, -2)[1], 'linear')), krZ=-17.0)
seacut(0.0, tS, SW(0.8, 0.0, 2.2), 270, 470, 18, 20.5, M(SWIM, ZDECK, zsU=-4.8, zsF=1, zsLook=0.6), hud=False, cy=820, shakes=[[0.0, 2]])
DEEP0 = dict(krA=1, krPose=1, krDir=1, krX=-21.0, krY=-21.0, krZ=-26.0, krS=1.0, krSw=1.2, seaDim=0.35, krEye=K((tU - 0.15, 0), (tU + 0.35, 1)), krLook=K((tU, 0.0), (tU + 0.8, 0.35)), krDil=K((tU, 0.6), (tU + 0.6, 0)))
seacut(tS, T[2] - 0.06, (-21.0, -21.0, -13.0), 270, 470, 9.5, 11.5, M(DEEP0, ZDECK), end=(-21.0, -21.0, -26.5, 270, 470), hud=False, cy=820, shakes=[[round(tU - tS, 2), 4]])
cards.append({'type': 'pill', 't0': round(tU + 0.1, 2), 't1': round(T[2] - 0.12, 2), 'y': 200, 'text': 'THE KRAKEN', 'sub': 'IT RISES ON DAY 7', 'border': '#ef5a4a', 'color': '#ff8a7a'})
fxg(0.0, 'groan', 0.45); fxg(0.0, 'rumble', 0.3); fxg(tS, 'whoosh', 0.5); fxg(tU, 'impact', 0.45); fxg(tU + 0.05, 'groan', 0.45); flash(tU, 0.18)
capt(1, [("SOMETHING'S SWIMMING", 2), ("UNDER MY *SHIP*.", 3), ("ON *DAY 7*...", 3), ("IT !COMES UP!.", 3)])

# ------------------------------------------------------------------ 2 · ten minutes ago: my old game, the dungeon (the man with the red key at my door, Zero on the wall)
a = T[2] - 0.06; b = T[3] - 0.06
scut(a, b, *GW(0, 6.0, 3.2), 270, 560, 19, 24, OUT19(hdA=1, hdKey=1, hdRun=0.3, hdD=K((a, 16.5), (b, 12.9, 'linear'))), cy=820, hud=False)
cards.append({'type': 'pill', 't0': round(T[2], 2), 't1': round(b - 0.05, 2), 'y': 200, 'text': '10 MINUTES AGO', 'sub': 'MY OLD GAME: INFINITE DUNGEON', 'border': '#c9a6ff', 'color': '#c9a6ff'})
fxg(a, 'whoosh', 0.6); flash(a, 0.35)
capt(2, [("TEN MINUTES AGO,", 3), ("I DIDN'T EVEN HAVE", 4), ("A *SHIP*.", 2), ("I HAD A *DUNGEON*.", 4)])

# ------------------------------------------------------------------ 3 · TikTok: luutje's ghost scares him away; he runs and drops the red key
a = T[3] - 0.06; tG = W(3, 5) - 0.1; tR = W(3, 10) - 0.06; tD = W(3, 14) - 0.05; b = T[4] - 0.06
SCARE = OUT19(hdA=1, hdKey=1, hdFear=K((tG, 0), (tG + 0.3, 1)), ghA=K((tG - 0.25, 0), (tG, 1)), ghH=K((tG - 0.25, 0.5), (tG + 0.3, 3.2)), ghD=11.4, ghS=0.2,
              ghScream=K((tG, 0.4), (tG + 0.25, 1)), ghK=K((a, 1), (tG, 1.05), (tG + 0.3, 1.3)))
scut(a, tR, *KEYW, 270, 540, 30, 36, SCARE, cy=820, hud=False, shakes=[[round(tG - a, 2), 5]])
RUN = OUT19(hdA=K((tD + 1.0, 1), (b, 0)), hdRun=1, hdFear=1, hdD=K((tR, 12.8), (b, 19.0, 'linear')), hdKey=K((tD, 1), (tD + 0.1, 0)), kyG=K((tD, 0), (tD + 0.1, 1)),
            ghA=K((tR, 1), (b, 0.3)), ghH=3.2, ghD=K((tR, 11.4), (b, 15.5)), ghS=0.2, ghScream=0.5)
scut(tR, b, *GW(0, 13.5, 2.0), 270, 560, 30, 27, RUN, cy=820, hud=False)
cards.append({'type': 'comment', 't0': round(T[3], 2), 't1': round(tR - 0.1, 2), 'y': 296, 'user': 'luutje', 'plat': 'TIKTOK', 'noAt': 1, 'likes': 4, 'text': 'make a ghost that scares everyone away'})
fxg(T[3], 'pop', 0.6); fxg(tG, 'ghost', 1.0); fxg(tG + 0.05, 'impact', 0.6); flash(tG, 0.2); fxg(tR, 'whoosh', 0.4); fxg(tD, 'lockclick', 0.7); fxg(tD + 0.05, 'ding', 0.4)
capt(3, [("*LUUTJE* ON TIKTOK", 3), ("WANTED A !GHOST!", 3), ("THAT SCARES EVERYONE AWAY.", 4), ("ONE HERO RAN...", 3), ("AND *DROPPED*", 2), ("A !RED KEY!.", 3)])

# ------------------------------------------------------------------ 4 · Instagram: jadd's wizard and his creature, a winged cat in a tie; the cat brings the key to Zero
a = T[4] - 0.06; tT = W(4, 0); tW = W(4, 6) - 0.05; tC = W(4, 10) - 0.05; tF = W(4, 11) - 0.06; tK = W(4, 18) - 0.05; b = T[5] - 0.06
TW = OUT19(kyG=1, wzB=K((tT, 0), (tT + 1.6, 1)), wzA=K((tW, 0), (tW + 0.3, 1)), ctA=K((tC, 0), (tC + 0.3, 1)), wzCast=K((tW, 0), (tW + 0.3, 1), (tF, 0.4)),
           dgLab=[bub(CATP, 'GREETINGS, TWIN.', tC + 0.35, tF - 0.05, dx=40, dy=-30, size=20, bg='#ffffff', col='#2a1a4a', rot=-4)])
scut(a, tF, *TWR, 270, 560, 27, 30, TW, cy=820, hud=False, shakes=[[round(tT - a, 2), 3]])
FETCH = M(OUT19(**TOWER, kyG=1), ctFly=K((tF + 0.05, 0), (tF + 1.0, 0.5), (tK, 1)), zKey=K((tK - 0.05, 0), (tK, 1)))
tKI = round(tK + 0.9, 2)                                                                  # cut close on Zero and the gem while the card still names him
scut(tF, tKI, *GW(-1.5, 6.0, 4.4), 270, 560, 24, 27, FETCH, cy=820, hud=False)
cards.append({'type': 'comment', 't0': round(T[4], 2), 't1': round(tF - 0.1, 2), 'y': 296, 'user': 'jadddarkazanli', 'plat': 'INSTAGRAM', 'likes': 28, 'text': 'Can I be a wizard and have a mythical creature in my own room'})
cards.append({'type': 'intro', 't0': round(tK, 2), 't1': round(b, 2), 'y': 330, 'name': 'ZERO', 'sub': 'MY GOBLIN', 'col': '#c9a6ff', 'side': 'left'})
fxg(T[4], 'pop', 0.6); fxg(tT, 'rumble', 0.8); fxg(tW, 'orb', 0.5); fxg(tC, 'sparkle', 0.5); fxg(tC + 0.35, 'pop', 0.4); fxg(tF + 0.05, 'whoosh', 0.5); fxg(tF + 1.0, 'ding', 0.5); fxg(tK, 'sparkle', 0.6); fxg(tK, 'impact', 0.35)
capt(4, [("*JADD DARKAZANLI* ASKED", 3), ("TO BE A *WIZARD*", 4), ("WITH A MYTHICAL CREATURE.", 4), ("HIS FLYING *CAT*", 3), ("BROUGHT THE !KEY!", 3), ("TO *ZERO*, MY GOBLIN.", 4)])

# ------------------------------------------------------------------ 5 · the key goes into the red gem; the doors open; the sea comes in; the ghost stays; the wave takes the wall
a = tKI; tI = tKI + 0.3; tO = W(5, 2) - 0.05; tDo = W(5, 4) - 0.05; tSe = W(5, 7) - 0.08; tE = END(5); tW0 = tE + 0.2; tFl = tW0 + 1.05; b = T[6] - 0.06
KEYIN = M(OUT19(**TOWER, ctFly=1), zKey=K((tI - 0.05, 1), (tI, 0)), kIn=K((tI, 0), (tO, 1)), gmG=K((tO, 0), (tO + 0.1, 1)))
assert tO - tI > 0.8, ('the key needs time to reach the gem', tI, tO)
scut(a, tDo, *GW(0, 3.5, 5.6), 270, 560, 34, 40, KEYIN, cy=820, hud=False)
GHP = GW(-3.6, 8.5, 9.6)
FLOOD = M(OUT19(**TOWER, ctFly=1), kIn=1, gmG=K((tDo, 1), (tSe, 0.6)), gtDoor=K((tDo, 1), (tDo + 0.7, 0)), sbA=K((tSe, 0), (tSe + 1.7, 1, 'linear')), sbWall=K((tW0, 0), (tFl + 0.15, 1)),
          ghA=K((tSe + 0.15, 0), (tSe + 0.45, 1)), ghD=8.5, ghS=-3.6, ghH=K((tSe + 0.15, 6.0), (tFl, 8.2)), ghScream=0,
          dgLab=[bub(GHP, "I'LL GUARD THE DUNGEON.", tSe + 0.5, tW0 + 0.4, dx=-10, dy=-34, size=18, bg='#e8f4ff', col='#1a2a4a', rot=3)])
scut(tDo, b, *GW(0, 7.0, 3.0), 270, 560, 20, 23, FLOOD, cy=820, hud=False, shakes=[[round(tSe - tDo, 2), 6], [round(tW0 - tDo, 2), 4]])
fxg(tI, 'whoosh', 0.4); fxg(tO, 'lockclick', 0.9); fxg(tO + 0.02, 'zap', 0.4); flash(tO, 0.25); fxg(tDo, 'rumble', 0.45); fxg(tDo + 0.05, 'creak', 0.45)
fxg(tSe, 'splash', 0.5); fxg(tSe, 'wave', 0.4); fxg(tSe + 0.05, 'impact', 0.4); fxg(tW0, 'wave', 1.0); fxg(tFl - 0.1, 'whoosh', 0.7); flash(tFl, 1.0); flash(tFl + 0.08, 0.8)
capt(5, [("THE KEY OPENED", 3), ("A *DOOR*...", 2), ("AND THE !SEA! CAME IN.", 5)])

# ------------------------------------------------------------------ 6 · new game: Zero falls out of the sky onto an empty ship, in the middle of the sea (INFINITE SEA · DAY 1)
a = T[6] - 0.06; tL = a + 0.75; b = T[7] - 0.06
LAND = M(LURK, ZDECK, zsLand=K((a, 0), (tL, 1, 'linear')), zsSpl=K((tL, 0), (tL + 0.9, 1, 'linear')), zsSit=K((tL, 1), (tL + 0.9, 1), (tL + 1.4, 0)), zsPud=K((tL, 0), (tL + 0.2, 1)), zsWet=K((tL, 1), (b + 3, 0.5)),
         zsLook=K((tL + 1.4, 0), (tL + 1.8, -0.6), (tL + 2.4, 0.6)), zsEars=K((tL, -1), (tL + 1.2, 0)), kyD=K((tL + 0.25, 0), (tL + 0.3, 1)), kyFall=K((tL + 0.25, 0), (tL + 0.75, 1, 'linear')), kyU=-0.2, kyV=1.1)
seacut(a, b, SW(-1.0, 0.4, 2.2), 270, 660, 21, 23.5, LAND, cy=840, shakes=[[round(tL - a, 2), 4]])
cards.append({'type': 'endcard', 't0': round(a + 0.1, 2), 't1': round(min(b, a + 2.6), 2), 'y': 250, 'word': 'SEA', 'text': 'DAY 1', 'pill': 'NEW GAME'})
fxg(a, 'whoosh', 0.5); fxg(tL, 'splash', 0.45); fxg(tL, 'thud', 0.4); fxg(a + 0.12, 'impact', 0.4); fxg(tL + 0.75, 'lockclick', 0.6); fxg(tL + 0.8, 'ding', 0.35)
capt(6, [("*NEW GAME*.", 2), ("ONE *SHIP*.", 2), ("ONE *GOBLIN*.", 2)])

# ------------------------------------------------------------------ 7 · the rules: the names on the hull; the builds (a cannon? a crow's nest? a harpoon?)
a = T[7] - 0.06; tN = W(7, 9) - 0.05; tB = W(7, 15) - 0.06; tSp = round(END(7) + 0.3, 2)
seacut(a, tB, SW(-1.4, 2.6, 1.2), 270, 600, 27, 31, M(LURK, ZDECK, zsWet=0.4, kyD=1, kyU=-0.2, kyV=1.1, nmA=K((tN, 0), (tB - 0.1, 1))), cy=820)
seacut(tB, tSp, SW(1.2, 0.0, 6.0), 270, 520, 15, 16.5, M(LURK, ZDECK, kyD=1, kyU=-0.2, kyV=1.1, nmA=1, bpA=K((tB, 0), (tB + 0.4, 1))), cy=820)
cards.append({'type': 'rules', 't0': round(W(7, 0) - 0.05, 2), 't1': round(tSp - 0.05, 2), 'y': 300, 'head': 'THE RULES', 'r1': '1 FOLLOW = 1 SAILOR', 's1': 'YOUR NAME ON THE HULL',
              'r2': 'TOP COMMENT = 1 BUILD A DAY', 's2': 'THE MOST LIKED COMMENT WINS', 'r3': 'DAY 7: THE KRAKEN RISES', 's3': 'KEEP THE SHIP AFLOAT',
              'at2': round(tB - W(7, 0) + 0.05, 2), 'at3': round(END(7) - W(7, 0) - 0.4, 2)})
fxg(W(7, 0) - 0.05, 'pop', 0.5); fxg(tN, 'sparkle', 0.5); fxg(tB, 'whoosh', 0.4); fxg(tB + 0.05, 'pop', 0.5); fxg(END(7) - 0.35, 'impact', 0.5)
capt(7, [("EVERY NEW *FOLLOWER*", 3), ("IS ONE *SAILOR*", 3), ("ON THIS SHIP,", 3), ("WITH *YOUR NAME*", 3), ("ON THE HULL.", 3), ("AND EVERY DAY,", 3), ("THE MOST LIKED COMMENT", 4), ("BUILDS *ONE THING*.", 3)])

# ------------------------------------------------------------------ the spectacle (no words): the sea swells beside the ship, its head rises, one eye; an arm coils round the mast; the hidden clue: a red keyhole in its pupil (0.5 s)
t1_ = tSp + 3.6; t2_ = tSp + 5.05; tKh = t1_ + 0.55; b = T[9] - 0.06
RISE = M(ZDECK, kyD=1, kyU=-0.2, kyV=1.1, zsU=-4.6, zsV=0.4, eyU=-12.5, eyV=-6.0, eyS=1.2, eyA=K((tSp + 0.1, 0), (tSp + 0.55, 0.12), (tSp + 1.0, 0.22), (tSp + 2.3, 1)), eySpl=K((tSp + 0.95, 0), (tSp + 1.9, 1, 'linear')),
         eyOpen=K((tSp + 1.5, 0), (tSp + 1.95, 1)), eyLook=K((tSp + 1.6, -0.4), (tSp + 2.5, 0.55)), tnA=K((tSp + 1.7, 0), (tSp + 3.2, 1)),
         seaTilt=K((tSp + 0.2, 0), (tSp + 0.5, -0.012), (tSp + 1.0, 0.014), (tSp + 2.4, 0.0), (tSp + 3.2, 0.05), (t2_ + 0.1, 0.05), (t2_ + 1.2, 0)),
         zsF=-1, zsFear=K((tSp + 0.6, 0), (tSp + 0.8, 1)), zsLooky=K((tSp + 1.0, 0), (tSp + 2.0, -1)), zsEars=K((tSp + 0.6, 0), (tSp + 0.9, -1)), seaSwell=K((tSp, 1), (tSp + 1.0, 1.8), (tSp + 3.5, 1.4)))
seacut(tSp, t1_, SW(-3.8, -1.5, 4.5), 270, 600, 11.5, 13.0, RISE, cy=820, shakes=[[0.25, 4], [1.0, 7]])
CLOSE = M(RISE, eyA=1, tnA=1, eyDil=K((tKh - 0.35, 0), (tKh, 1), (tKh + 0.7, 0.2)), keyG=K((tKh, 0), (tKh + 0.04, 1), (tKh + 0.5, 1), (tKh + 0.55, 0)))
seacut(t1_, t2_, EYEW, 270, 500, 34, 40, CLOSE, cy=820, shakes=[[0.0, 3]])
SINK = M(RISE, eyA=K((T[8] + 0.5, 1), (b - 0.2, 0.0)), eyOpen=1, eyLook=K((t2_, 0.55), (T[8] + 1.2, 0.3)), tnA=1, tnOff=K((t2_ + 0.1, 0), (t2_ + 1.3, 1)), zsFear=K((t2_, 1), (T[8] + 1.5, 0.4)), zsLooky=K((t2_, -1), (T[8] + 1.5, -0.3)))
seacut(t2_, b, SW(-4.2, -1.5, 4.0), 270, 600, 12.0, 13.0, SINK, cy=820)
fxg(tSp, 'rumble', 1.0); fxg(tSp + 0.1, 'creak', 0.7); fxg(tSp + 1.0, 'splash', 1.0); fxg(tSp + 1.0, 'groan', 1.0); fxg(tSp + 1.05, 'impact', 0.8); flash(tSp + 1.0, 0.15)
fxg(tSp + 1.7, 'squelch', 0.8); fxg(tSp + 1.8, 'splash', 0.5); fxg(tSp + 3.1, 'creak', 1.0); fxg(t1_, 'impact', 0.5); fxg(tKh, 'sparkle', 0.25)
fxg(t2_ + 0.1, 'squelch', 0.7); fxg(t2_ + 0.6, 'splash', 0.6); fxg(t2_ + 0.6, 'creak', 0.6); fxg(T[8] + 0.6, 'groan', 0.25); fxg(T[8] + 1.8, 'drip', 0.35)
capt(8, [("IT WASN'T *ATTACKING*.", 3), ("IT WAS JUST", 3), ("!LOOKING!.", 1)])

# ------------------------------------------------------------------ 9 · sunset: just Zero at the wheel; 6 days; follow; the vote; the end card
a = T[9] - 0.06; tV = W(9, 14) - 0.06; D = round(END(9) + 2.4, 2)
DUSK = M(LURK, ZDECK, kyD=1, kyU=-6.1, kyV=1.0, zsU=-6.95, zsV=0.15, zsF=1, zsLook=0.3, krEye=K((a, 0.0), (a + 1.5, 0.45)), krLook=0.2, lanA=1, seaSun=K((a, 0.75), (D, 1.0)))
seacut(a, tV, SW(-6.2, 0.0, 2.6), 270, 600, 21, 17, DUSK, cy=820)
seacut(tV, D, SW(-1.0, 0.0, -9.0), 270, 520, 9.5, 8.5, M(DUSK, zsLook=0.0), cy=760)
cards.append({'type': 'herobox', 't0': round(W(9, 5) - 0.1, 2), 't1': round(W(9, 8) - 0.1, 2), 'y': 330, 'from': 7, 'to': 6, 'flipAt': 0.35,
              'label0': 'THE KRAKEN RISES ON DAY', 'unit0': 'OF THE SEA', 'label': 'THE KRAKEN', 'unit': 'DAYS LEFT'})
cards.append({'type': 'pill', 't0': round(W(9, 8) - 0.05, 2), 't1': round(tV - 0.05, 2), 'y': 300, 'text': 'FOLLOW = YOUR NAME ON THE HULL', 'border': '#ffd43b', 'color': '#ffd43b'})
cards.append({'type': 'vote', 't0': round(tV, 2), 't1': round(W(9, 21) - 0.08, 2), 'y': 300, 'l1': 'WHAT DO WE BUILD', 'l2': '*FIRST?*', 'pill': 'MOST LIKED COMMENT WINS'})
cards.append({'type': 'endcard', 't0': round(W(9, 21) - 0.05, 2), 't1': D, 'y': 330, 'word': 'SEA', 'text': 'DAY 1', 'pill': 'FOLLOW FOR DAY 2'})
fxg(W(9, 5) - 0.1, 'impact', 0.6); fxg(W(9, 5) + 0.25, 'tick', 0.6); fxg(W(9, 8) - 0.05, 'pop', 0.5); fxg(tV, 'impact', 0.5); fxg(W(9, 21) - 0.05, 'impact', 0.6); fxg(W(9, 24) - 0.05, 'impact', 0.7)
capt(9, [("RIGHT NOW,", 2), ("IT'S JUST *ZERO*.", 3), ("!6 DAYS! LEFT.", 3), ("*FOLLOW*,", 1), ("AND YOU'RE ON BOARD", 4), ("TOMORROW.", 1), ("WHAT DO WE", 3), ("BUILD FIRST?", 2), ("*YOU* DECIDE.", 2), ("DAY 2 STARTS...", 3), ("!NOW!!", 1)])
