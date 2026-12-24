
# ------------------------------------------------------------------ 1 · cold open: three knocks in the dark, the visor, two goblin eyes; Zero wakes up in his chamber
cards.append({'type': 'pill', 't0': -0.4, 't1': 1.3, 'y': 132, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 14', 'border': '#ffd43b', 'color': '#ffd43b'})
a, b = 0.0, W(1, 4) - 0.06
WAKE = M(LIT, trq13=K((0, 0), (W(1, 4), 0), (END(1) + 0.1, len(TQ), 'linear')), dark13=K((0, 0.92), (W(1, 4), 0.85), (END(1) + 0.2, 0.25)),
         zblink=K((0, 1), (W(1, 3) - 0.08, 1), (W(1, 3) + 0.12, 0)), zglow=K((W(1, 3), 0), (W(1, 3) + 0.4, 1)), bdSleep=K((0, 1), (W(1, 4) + 0.3, 1), (W(1, 4) + 0.5, 0)))
scut(a, b, *ZC, 270, 600, 168, 156, WAKE, cy=760, hud=False)
cards.append({'type': 'pill', 't0': 0.15, 't1': round(END(1) + 0.25, 2), 'y': 250, 'text': "NEW HERE? YOU'RE NOT LATE.", 'border': '#ffffff', 'color': '#ffffff'})
for i, tk in enumerate([0.02, 0.3, 0.58]): fxg(tk, 'knock', 0.75 + 0.1 * i)
fxg(W(1, 3) - 0.03, 'zap', 0.45); fxg(W(1, 3), 'impact', 0.45)
capt(1, [("I LOGGED", 2), ("BACK IN.", 2), ("THIS TIME...", 2), ("I'M *STAYING*.", 2)])
c = T[2] - 0.06
scut(b, c, *ZC, 270, 600, 140, 124, WAKE, cy=760)
for j in range(len(TQ)): fxg(W(1, 4) + j * (END(1) + 0.1 - W(1, 4)) / len(TQ), 'zap', 0.25)

# ------------------------------------------------------------------ 2 · every room was built by a stranger in the comments: down from the cave to the whole dungeon, the credits roll
a, b = T[2] - 0.06, T[3] - 0.06
CAVE0 = surf(ZGRD, gtOn=0, dgMoon=0.85)
dcut(a, K3((0, A(*GW(0, 3.0, 2.0), 270, 470, 26), 26, None), (1.5, A(*GW(0, 3.0, 2.0), 270, 470, 24), 24, 'sine'), (round(b - a, 3), A(*WIDE, 270, 540, 11.2), 11.2, 'inout')),
     M(LIT, CAVE0, dict(zx=None, zy=None, zz=None, bdP=None, crB=0)), cy=760)
CRED = [('TREASURE ROOM', '@stompie_abrahams'), ('THE PIT', '@ligon_m70'), ('GINGER', '@that_one_ginger__'), ('ARROW WALL', '@moto.k$awx'),
        ('THE NECROMANCER', '@axev03'), ('DRAGON EGG', '@forddenbow'), ('KARS THE PARROT', 'KARS · TIKTOK'), ('THE ARMORY', '@gedits710'), ('THE LABYRINTH', 'ED · TIKTOK'),
        ('CURSED TREASURE', '@sampat10504'), ('THE FORGE', '@blank_j111'), ('THE MINT', '@xad_insta'), ('THE HATCH', '@jacopo.dm12'), ('HIS NAME: ONE', '@will_le_sculpteur'),
        ('GOBLIN SHAMAN', '@tonijosha')]
rows = [[r, u] for r, u in CRED] + [['TONIGHT: THE GATE', '@lv.gray1', '#ffd43b']]
cards.append({'type': 'credits', 't0': round(T[2] + 0.1, 2), 't1': round(END(2) + 1.5, 2), 'y': 372, 'head': 'BUILT BY STRANGERS', 'sub': 'EVERY IDEA CAME FROM THE COMMENTS', 'rows': rows, 'vis': 7, 'dur': round(END(2) + 1.5 - T[2] - 1.2, 2), 'hold': 0.5})
cards.append({'type': 'comment', 't0': round(END(2) + 1.55, 2), 't1': round(T[3] - 0.1, 2), 'y': 300, 'user': 'lv.gray1', 'plat': 'INSTAGRAM', 'likes': 16,
              'text': 'build a huge gate on the entrance of the cave and revive the old adventurers to guard it'})
fxg(a, 'whoosh', 0.5); fxg(END(2) + 1.55, 'pop', 0.6)
capt(2, [("EVERY ROOM", 2), ("IN THIS DUNGEON...", 3), ("WAS BUILT", 2), ("BY A *STRANGER*", 3), ("IN MY *COMMENTS*.", 3)])

# ------------------------------------------------------------------ 3 · who I am, what I guard, who is coming
a, b = T[3] - 0.06, W(3, 2) - 0.06
scut(a, b, *ZC, 270, 600, 118, 126, LIT, cy=760)
cards.append({'type': 'intro', 't0': round(W(3, 1) - 0.05, 2), 't1': round(b, 2), 'y': 330, 'name': 'ZERO', 'sub': 'THE GOBLIN. THAT\'S ME.', 'col': '#c9a6ff', 'side': 'left'})
fxg(W(3, 1) - 0.05, 'impact', 0.4)
c = W(3, 8) - 0.06
scut(b, c, *HEARTV, 270, 560, 64, 72, LIT, cy=760, shakes=[[round(W(3, 5) - b, 2), 4]])
cards.append({'type': 'intro', 't0': round(b + 0.1, 2), 't1': round(c, 2), 'y': 330, 'name': 'THE HEART', 'sub': 'IF IT BREAKS: GAME OVER.', 'col': '#ff5a66', 'side': 'right'})
fxg(W(3, 5), 'impact', 0.6); fxg(W(3, 6), 'hush', 0.3)
d = T[4] - 0.06
cut(c, [[0, 0, 0, 1.08], [round(d - c, 3), 0, 18, 1.2, 'sine']], night=0, noHud=False, drift=4, push=0, set=dict(dg=1, dgVista=1, tilt23=0, fg23='dust', fgn23=0.5, lgGlow=1, lgHeart=1, lgEyes=K((c, 0), (W(3, 14), 0), (W(3, 14) + 0.3, 1))), cy=775)
cards.append({'type': 'herobox', 't0': round(W(3, 9) - 0.05, 2), 't1': round(d, 2), 'y': 330, 'from': 86, 'label0': 'THE LEGENDARY HERO', 'unit0': 'DAYS AWAY'})
fxg(W(3, 9) - 0.05, 'impact', 0.6); fxg(W(3, 14) + 0.2, 'growl_low', 0.5)
capt(3, [("I'M *ZERO*.", 2), ("IF THAT *HEART*", 3), ("!BREAKS!,", 1), ("IT'S !OVER!.", 2), ("IN *86* DAYS,", 4), ("A *LEGENDARY HERO*", 3), ("COMES", 1), ("TO !BREAK! IT.", 3)])

# ------------------------------------------------------------------ 4 · three days, zero new followers: Zero hasn't grown
a, b = T[4] - 0.06, T[5] - 0.06
KARS = (EGG[0] + 0.95, EGG[1], EGG[2] + 0.9)
scut(a, b, *RING, 270, 600, 60, 66, M(LIT, kExc=1, kSleep=0, dgLab=[bub((KARS[0], KARS[1], KARS[2] + 0.9), 'ZERO! ZERO!', W(4, 2) - 0.05, b, dx=10, dy=-24, size=22, bg='#ffffff', col='#c8283c', rot=-5)]), cy=760)
cards.append({'type': 'pill', 't0': round(T[4] + 0.05, 2), 't1': round(W(4, 5) - 0.1, 2), 'y': 228, 'text': '0 NEW FOLLOWERS · 3 DAYS', 'sub': '1 NEW FOLLOWER = +1 XP', 'border': '#ff9b6a', 'color': '#ff9b6a'})
cards.append({'type': 'pill', 't0': round(W(4, 5) - 0.05, 2), 't1': round(b, 2), 'y': 228, 'text': '1 SHARE · 60 / 100', 'sub': 'THE NEXT SKELETON', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(W(4, 2) - 0.05, 'pop', 0.5); fxg(W(4, 5) - 0.05, 'ding', 0.4)
capt(4, [("*3* DAYS.", 2), ("!0! NEW FOLLOWERS.", 3), ("ZERO HASN'T GROWN", 3), ("AN !INCH!.", 2)])

# ------------------------------------------------------------------ 5 · @lv.gray1's plan: the gate rises, the empty armors stand on the avenue, the doors slam
a = T[5] - 0.06; tA = W(5, 8) - 0.06
scut(a, tA, *GW(0, 4.0, 2.4), 270, 520, 34, 36, M(surf(ZGRD, gtOn=0, dgMoon=0.8)), cy=760)
cards.append({'type': 'comment', 't0': round(T[5], 2), 't1': round(tA, 2), 'y': 236, 'user': 'lv.gray1', 'plat': 'INSTAGRAM', 'likes': 16,
              'text': 'build a huge gate on the entrance of the cave and revive the old adventurers to guard it'})
fxg(T[5], 'pop', 0.6)
tD = tA + 8.2; tS = tD + 0.45                                                          # the doors swing shut, they hit
BUILD = dict(gtB=K((tA + 0.2, 0), (tA + 4.6, 0.5, 'sine'), (tA + 6.4, 0.72, 'sine'), (tA + 7.6, 0.92, 'sine'), (tA + 7.8, 1.0)), gtDw=K((tA, 0), (tA + 0.4, 1), (tD, 1), (tD + 0.5, 0)), gtDust=1,
             gtDoor=K((tD, 0), (tS, 1, 'linear')), gdA=K((W(5, 11) - 0.1, 0), (W(5, 11) + 1.2, 1)), gtFire=K((tS + 0.3, 0), (tS + 1.2, 1)))
GB = surf(ZGRD, **BUILD)
tB = tA + 3.0; tC = tA + 4.4; tE = tS + 1.4
scut(tA, tB, *GWIDE, 270, 470, 29, 31, GB, cy=760, shakes=[[0.0, 4]])
cards.append({'type': 'pill', 't0': round(tA + 0.1, 2), 't1': round(tB - 0.05, 2), 'y': 228, 'text': 'BUILD #14 · THE GATE', 'sub': 'IDEA BY @LV.GRAY1', 'border': '#ffd43b', 'color': '#ffd43b'})
flash(tA, 0.5); fxg(tA, 'impact', 0.7); fxg(tA + 0.15, 'rumble', 0.9); fxg(tA + 2.6, 'rumble', 0.7)
scut(tB, tC, *GW(-3.3, 3.3, 1.0), 270, 560, 86, 92, GB, cy=760)
for j in range(4): fxg(tB + 0.05 + j * 0.8, 'hammer', 0.6)
scut(tC, tE, *GWIDE, 270, 470, 28, 30, GB, cy=760, shakes=[[round(tS - tC, 2), 9]])
fxg(tC + 0.2, 'rumble', 0.8); fxg(tA + 6.3, 'impact', 0.4); fxg(tD - 0.1, 'whoosh', 0.6); fxg(tS, 'slam', 1.0); flash(tS, 0.6)
fxg(tS + 0.35, 'zap', 0.5); fxg(tS + 0.5, 'riser', 0.35)
capt(5, [("BUT *@LV.GRAY1*", 5), ("HAD A PLAN.", 3), ("A *GATE*.", 2), ("AND *GUARDS*", 2), ("WHO ALREADY KNOW", 3), ("THE WAY IN.", 3)])
TB14 = tS                                                                              # BUILDS 13 -> 14
c = T[6] - 0.06                                                                         # Zero on the wall of his gate, the blue fires lit; the spirits start to seep through the doors
G1 = surf(ZTOP, **GATE)
scut(tE, c, *GW(2.0, 2.0, 7.4), 270, 520, 56, 62, M(G1, zcast=K((tE, 1), (tE + 0.5, 0)), spG=K((c - 0.6, 0), (c + 0.4, 0.12))), cy=760)
flash(tE, 0.5); fxg(tE, 'zap', 0.6); fxg(tE + 0.05, 'sparkle', 0.5)

# ------------------------------------------------------------------ 6-7 · "You came here to kill me." "Now you guard my door." The spirits dive into the armors
a, b = T[6] - 0.06, T[7] - 0.06
SPG = K((T[6] - 0.6, 0), (T[6] + 0.4, 0.12), (T[7] + 0.2, 1, 'sine'))
scut(a, b, *GW(0, 3.8, 3.2), 270, 520, 38, 41, M(G1, spG=SPG), cy=760)
for j in range(4): fxg(T[6] + 0.1 + j * 0.45, 'ghost', 0.45)
capt(6, [("YOU CAME HERE", 3), ("TO !KILL! ME.", 3)], 'Z')
c = END(7) + 0.05
scut(b, c, *GW(-2.0, 2.0, 7.3), 270, 520, 64, 70, M(G1, spG=SPG), cy=760)
capt(7, [("NOW YOU", 2), ("*GUARD* MY *DOOR*.", 3)], 'Z')
tF = c + 0.05; dF = 2.7; d = tF + dF + 0.2
FILL = K((tF, 0), (tF + dF, 1, 'linear'))
scut(c, d, *GW(0, 5.4, 2.6), 270, 500, 36, 39, M(G1, spG=1, gdFill=FILL), cy=760)
fxg(c, 'whoosh', 0.6)
for r in range(7): fxg(tF + dF * (r * 0.1 + 0.3), 'zap', 0.35)
e = d + 1.7; tDr = d + 0.35
scut(d, e, *GW(-1.85, 4.0, 1.5), 270, 600, 96, 102, M(G1, spG=1, gdFill=1, gdDraw=K((tDr, 0), (tDr + 0.35, 1))), cy=760)
fxg(tDr, 'clang', 0.9); fxg(tDr + 0.05, 'impact', 0.5)

# ------------------------------------------------------------------ midnight: a stranger in white walks up the avenue; the empty armor's visor flickers; three knocks
f = T[8] - 0.06
MID = M(G1, spG=1, gdFill=1, gdDraw=1, dgMoon=0.55)
tW0 = e + 0.9; tW1 = tW0 + 3.6                                                           # he walks from the end of the avenue to the doors
STD = K((tW0, 11.8), (tW1, 2.75, 'linear'))
tClue = tW0 + 3.6 * 0.54                                                                 # he passes the armor that stays empty (d = 6.9)
g_ = tW1 + 0.25                                                                          # cut: behind him at the doors
scut(e, g_, *GW(0, 6.2, 2.4), 270, 500, 27, 30, M(MID, stD=STD, stWalk=K((tW0, 1), (tW1 - 0.3, 1), (tW1, 0)), stA=K((tW0, 0), (tW0 + 0.5, 1)), gdClue=K((tClue - 0.05, 0), (tClue, 1), (tClue + 0.45, 1), (tClue + 0.5, 0))), cy=760)
cards.append({'type': 'pill', 't0': round(e + 0.1, 2), 't1': round(e + 1.9, 2), 'y': 420, 'text': 'MIDNIGHT', 'border': '#ffffff', 'color': '#ffffff'})
fxg(e + 0.05, 'toll', 0.8); fxg(e + 0.05, 'hush', 0.3)
KN = [round(g_ + 0.7 + j * 0.4, 2) for j in range(3)]
STK = K(*[kk for tk in KN for kk in ((tk - 0.16, 0.2), (tk, 1, 'in'), (tk + 0.18, 0.2))])
scut(g_, f, *GW(0, 3.0, 2.6), 270, 560, 58, 64, M(MID, stD=2.75, stWalk=0, stHands=K((g_ + 0.1, 0), (g_ + 0.6, 1)), stKnock=STK, gtKn=KN, zlooky=1), cy=760)
for tk in KN: fxg(tk, 'knock', 1.0)

# ------------------------------------------------------------------ 8 · "I'm not here to fight. I'm here to join you."
a, b = T[8] - 0.06, T[9] - 0.06
scut(a, b, *GW(0, 2.9, 4.4), 270, 500, 44, 47, M(MID, stD=2.75, stHands=1, gtKn=KN, zlooky=1), cy=760)
cards.append({'type': 'intro', 't0': round(tW0 + 0.9, 2), 't1': round(tW1 - 0.1, 2), 'y': 300, 'name': 'A STRANGER', 'sub': 'ALONE. UNARMED. ALL IN WHITE.', 'col': '#f4ecd0', 'side': 'right'})
capt(8, [("I'M NOT HERE", 3), ("TO !FIGHT!.", 2), ("I'M HERE", 2), ("TO *JOIN* YOU.", 3)], 'ST')

# ------------------------------------------------------------------ 9 · Zero whispers; the vote; for the newcomers: the rules
c = W(9, 10) - 0.06
scut(b, c, *GW(1.6, 2.0, 7.3), 270, 520, 68, 74, M(MID, stD=2.75, stHands=1, zlooky=1), cy=760)
d = W(9, 14) - 0.06
scut(c, d, *GWIDE, 270, 480, 32, 34, M(MID, stD=2.75, stHands=1), cy=760)
D = round(END(9) + 2.8, 2)
scut(d, D, *GW(0, 3.2, 3.4), 270, 520, 40, 44, M(MID, stD=2.75, stHands=1), cy=760)
cards.append({'type': 'vote', 't0': round(W(9, 14) - 0.05, 2), 't1': round(W(9, 22) - 0.1, 2), 'y': 300, 'l1': 'A STRANGER WANTS IN.', 'l2': '*LET HIM IN?*', 'pill': 'YES OR NO'})
cards.append({'type': 'rules', 't0': round(W(9, 22) - 0.05, 2), 't1': round(END(9) + 0.25, 2), 'y': 320, 'head': 'NEW HERE?', 'r1': '1 FOLLOWER = +1 XP', 's1': 'ZERO GROWS WITH EVERY FOLLOWER',
              'r2': 'TOP COMMENT = MY NEXT MOVE', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
cards.append({'type': 'endcard', 't0': round(END(9) + 0.3, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 14', 'pill': 'FOLLOW FOR DAY 15'})
fxg(W(9, 14) - 0.05, 'impact', 0.5); fxg(W(9, 22) - 0.05, 'pop', 0.5); fxg(END(9) + 0.3, 'impact', 0.6)
capt(9, [("EVERY ROOM", 2), ("IN THIS DUNGEON", 3), ("WAS BUILT", 2), ("BY A *STRANGER*.", 3), ("TONIGHT,", 1), ("A *STRANGER*", 2), ("!KNOCKED!.", 1), ("DO I", 2), ("LET HIM IN?", 3),
         ("*YES* OR *NO*.", 3), ("NEW HERE?", 2), ("*FOLLOW*.", 1), ("TOMORROW,", 1), ("*YOU* DECIDE.", 2)])
