
# ------------------------------------------------------------------ 1 · cold open: the stranger on the trap door over the acid; Zero's hand on the lever above
cards.append({'type': 'pill', 't0': -0.4, 't1': 1.3, 'y': 132, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 15', 'border': '#ffd43b', 'color': '#ffd43b'})
cards.append({'type': 'pill', 't0': 0.15, 't1': round(END(1) + 0.25, 2), 'y': 198, 'text': "NEW HERE? YOU'RE NOT LATE.", 'border': '#ffffff', 'color': '#ffffff'})
ON_TRAP = atLever(asA=1, asH=K((0, 2.9), (0.36, 0, 'in')), asHands=0, acFlash=K((0, 0.75), (0.5, 0)), lvGlow=K((0, 0.6), (3, 1)))
a, b = 0.0, W(1, 7) - 0.06
scut(a, b, *ACC, 270, 560, 70, 64, ON_TRAP, cy=760, hud=False)
c = T[4] - 0.06
scut(b, c, *VERT, 270, 470, 34, 37, ON_TRAP, cy=760, hud=False)
fxg(0.0, 'portal', 0.55); fxg(0.36, 'thud', 0.8); fxg(0.5, 'sizzle', 0.3); fxg(W(1, 17), 'sizzle', 0.35); fxg(b, 'whoosh', 0.4)
capt(1, [("A *STRANGER*", 2), ("ASKED TO JOIN", 3), ("MY DUNGEON.", 2), ("SO I LET HIM IN...", 5), ("RIGHT OVER", 2), ("A POOL OF !ACID!.", 4)])

# ------------------------------------------------------------------ 4 · @max_piet1, finally first
a, b = T[4] - 0.06, T[5] - 0.06
G1 = surf(ZTOP, **GATE, spG=1, gdFill=1, gdDraw=1)
WAIT = M(G1, dgMoon=0.8, stD=2.75, stHands=0)                                                # the stranger has been standing at my doors since midnight
STP = GW(0, 2.75, 2.3)
scut(a, b, *GWIDE, 270, 575, 30, 32, M(WAIT, dgLab=[lab8(STP, 'THE STRANGER', 'STILL WAITING AT MY DOOR', T[4] + 0.5, '#f4ecd0', dx=96, dy=-30, size=20)]), cy=800)
CMT = "I'm finally first so my plan is still the portal trap but simpler instead they teleport over a pool of acid under the dungeon it has a trap door so can also be opened manually"
cards.append({'type': 'comment', 't0': round(T[4], 2), 't1': round(W(5, 3) - 0.1, 2), 'y': 296, 'user': 'max_piet1', 'plat': 'INSTAGRAM', 'likes': 46, 'text': CMT})
fxg(T[4], 'pop', 0.6); fxg(W(4, 5), 'ding', 0.4)
capt(4, [("*@MAX_PIET1*", 3), ("FINALLY GOT", 2), ("*FIRST* PLACE.", 2), ("*46* LIKES.", 3)])

# ------------------------------------------------------------------ 5 · his plan: a portal at my door; under the dungeon, a trap door over a pool of acid; the lever
a, b = T[5] - 0.06, W(5, 7) - 0.06
tP = W(5, 3) - 0.05
scut(a, b, *GW(0, 3.6, 2.8), 270, 520, 38, 41, M(WAIT, gtPGhost=K((tP, 0), (tP + 0.35, 1)),
     dgLab=[lab8(GW(0, 1.95, 4.3), 'THE PORTAL', 'BEHIND MY DOORS', tP + 0.3, '#c9a6ff', dx=0, dy=-46, size=22)]), cy=760)
fxg(tP, 'portal', 0.7); flash(tP, 0.25)
c = W(5, 16) - 0.06                                                                     # "Over a pool of acid."
tPr = W(5, 9) - 0.1; tAc = END(5) + 1.7                                                  # "and you land on a trap door": the bridge and the trap door; the trap is finished at tAc
BLD = dict(acDw=K((b, 1), (c - 0.2, 1), (c + 0.3, 0)), acB=K((b, 0.2), (b + 0.9, 0.4, 'linear')), acProp=K((tPr, 0), (W(5, 14) + 0.15, 1)), acAcid=K((c, 0), (END(5) + 0.6, 1, 'sine')),
           acFizz=K((c, 1), (END(5) + 0.6, 1), (END(5) + 1.4, 0)), acPort=K((tAc - 0.7, 0), (tAc - 0.2, 1)), acFlash=K((tAc - 0.2, 0), (tAc - 0.1, 1), (tAc + 0.4, 0)),
           lvOn=K((tAc + 0.3, 0), (tAc + 0.31, 1)), lvGlow=K((tAc + 0.3, 1), (tAc + 1.2, 0)))
scut(b, c, -52.3, -2.6, ZF + 2.0, 270, 455, 38, 42, M(LIT, BLD), cy=800, shakes=[[0.0, 3]])
fxg(b, 'rumble', 0.9)
for j in range(4): fxg(b + 0.25 + j * 0.62, 'hammer', 0.5)
fxg(tPr + 0.1, 'thud', 0.6); fxg(W(5, 14), 'impact', 0.35)
d = T[2] - 0.06
scut(c, d, *VERT, 270, 470, 30, 33, M(LIT, BLD), cy=760)
cards.append({'type': 'pill', 't0': round(c + 0.1, 2), 't1': round(tAc + 1.3, 2), 'y': 228, 'text': 'BUILD #15 · THE ACID TRAP', 'sub': 'IDEA BY @MAX_PIET1', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(c, 'sizzle', 0.6); fxg(c + 0.1, 'rumble', 0.5); fxg(tAc - 0.2, 'portal', 0.6); fxg(tAc + 0.3, 'lever', 0.6); flash(tAc + 0.3, 0.3)
TB15 = tAc + 0.3                                                                         # BUILDS 14 -> 15
capt(5, [("HIS PLAN:", 2), ("A *PORTAL*", 2), ("AT MY DOOR.", 3), ("STEP THROUGH...", 2), ("AND YOU LAND", 3), ("ON A *TRAP DOOR*.", 4), ("OVER A POOL", 3), ("OF !ACID!.", 2)])

# ------------------------------------------------------------------ 2 · new here? who I am, the rules
a, b = T[2] - 0.06, W(2, 4) - 0.06
AFTER = M(LIT, DONE, acPort=0)                                                           # the trap is built (its portal sleeps: a piece of its ring would show in the corner of the next frames)
scut(a, b, *ZC, 270, 600, 120, 128, AFTER, cy=760)
cards.append({'type': 'intro', 't0': round(W(2, 2) - 0.05, 2), 't1': round(b, 2), 'y': 330, 'name': 'ZERO', 'sub': "THE GOBLIN. THAT'S ME.", 'col': '#c9a6ff', 'side': 'left'})
fxg(W(2, 2) - 0.05, 'impact', 0.4)
c = T[3] - 0.06
dcut(b, K3((0, A(*WIDE, 270, 560, 10.6), 10.6, None), (round(c - b, 3), A(*WIDE, 270, 560, 11.6), 11.6, 'sine')), AFTER, cy=760)
cards.append({'type': 'rules', 't0': round(W(2, 8) - 0.05, 2), 't1': round(c - 0.05, 2), 'y': 320, 'head': 'THE RULES', 'r1': '1 FOLLOWER = +1 XP', 's1': 'ZERO GROWS WITH YOU',
              'r2': 'TOP COMMENT = 1 BUILD', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
fxg(b, 'whoosh', 0.45); fxg(W(2, 8) - 0.05, 'pop', 0.5)
capt(2, [("NEW HERE?", 2), ("I'M *ZERO*.", 2), ("YOU BUILD", 2), ("MY DUNGEON.", 2), ("*1* FOLLOWER:", 2), ("*1* XP.", 3), ("*1* TOP COMMENT:", 3), ("*1* BUILD.", 2)])

# ------------------------------------------------------------------ 3 · three days, nothing; today, seventeen of you came
a, b = T[3] - 0.06, T[6] - 0.06
tX = W(3, 5) - 0.05                                                                      # "seventeen"
KARS = (EGG[0] + 0.95, EGG[1], EGG[2] + 0.9)
scut(a, b, *RING, 240, 600, 60, 68, M(AFTER, kSleep=K((a, 1), (tX, 1), (tX + 0.2, 0)), kExc=K((tX, 0), (tX + 0.2, 1)), zglow=K((tX, 0), (tX + 0.3, 1), (tX + 1.6, 0.4)),
                                         dgLab=[bub((KARS[0], KARS[1], KARS[2] + 0.9), 'SEVENTEEN!', tX + 0.25, b, dx=10, dy=-24, size=22, bg='#ffffff', col='#2a9a3c', rot=-5)]), cy=760)
cards.append({'type': 'count', 't0': round(tX, 2), 't1': round(END(3) + 0.45, 2), 'y': 300, 'n': 17, 'from': 0, 'dur': 0.9, 'suffix': '', 'sub': 'NEW FOLLOWERS', 'color': '#8cff9a'})
cards.append({'type': 'pill', 't0': round(END(3) + 0.5, 2), 't1': round(b, 2), 'y': 228, 'text': '4 SHARES · 64 / 100', 'sub': 'THE NEXT SKELETON', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(T[3], 'hush', 0.3); fxg(tX, 'ding', 0.6); fxg(tX + 0.05, 'sparkle', 0.6); fxg(tX + 0.95, 'impact', 0.5); fxg(END(3) + 0.5, 'pop', 0.4)
capt(3, [("*3* DAYS...", 2), ("!NOTHING!.", 1), ("THEN TODAY...", 2), ("*17* OF YOU", 3), ("SHOWED UP.", 2)])

# ------------------------------------------------------------------ 6 · every trap needs a test: the straw dummy falls out of the portal, Zero pulls the lever, the acid
a = T[6] - 0.06; tD0 = W(6, 4) - 0.02                                                     # the dummy falls out of the portal
b = END(6) + 0.6
scut(a, b, *ACC, 270, 540, 50, 54, atLever(dmA=K((tD0, 0), (tD0 + 0.05, 1)), dmH=K((tD0, 5.2), (tD0 + 0.45, 0, 'in')), acFlash=K((tD0 - 0.05, 0), (tD0, 1), (tD0 + 0.4, 0))), cy=760)
fxg(tD0 - 0.1, 'portal', 0.6); fxg(tD0 + 0.45, 'thud', 0.8)
c = END(6) + 1.6; tL = b + 0.35
scut(b, c, *LEVC, 262, 545, 94, 102, atLever(dmA=1, lvPull=K((tL, 0), (tL + 0.25, 1)), lvGlow=K((b, 0.4), (tL, 1))), cy=760)
fxg(tL, 'lever', 0.9)
d = END(6) + 4.54; tO = c + 0.05; tDr = tO + 0.1; dDr = 1.25; tSp = tDr + dDr * 0.475
TEST = atLever(lvPull=1, dmA=K((tDr + dDr, 1), (tDr + dDr + 0.4, 0)), dmDrop=K((tDr, 0), (tDr + dDr, 1, 'linear')), acTrap=K((tO, 0), (tO + 0.25, 1), (tO + 2.15, 1), (tO + 2.7, 0)),
               acSpl=K((tSp, 0), (tSp + 0.9, 1, 'linear')), acFizz=K((tSp, 0), (tSp + 0.3, 1), (d, 0.3)))
scut(c, d, TRAP[0], TRAP[1], ZF + 0.6, 270, 520, 50, 53, TEST, cy=760, shakes=[[round(tSp - c, 2), 6]])
fxg(tO, 'creak', 0.7); fxg(tSp, 'splash', 1.0); fxg(tSp + 0.1, 'sizzle', 0.9); flash(tSp, 0.25); fxg(tO + 2.2, 'creak', 0.4)
capt(6, [("EVERY TRAP", 2), ("NEEDS A *TEST*.", 3)])

# ------------------------------------------------------------------ 7 · 11:59 PM: the vote of TikTok (Threeoducks, the first comment: "Yes"); "You want to join me? Come in." The doors open, he steps into the portal, he falls out over the acid
MIDG = M(G1, dgMoon=0.55, gtPortal=1, stD=2.75, stHands=0)
tG = d; a = T[7] - 0.06                                                                 # the gate, the stranger still at the doors; yesterday's question and TikTok's answer
scut(tG, a, *GWIDE, 270, 634, 30, 31.2, MIDG, cy=800)
cards.append({'type': 'pill', 't0': round(tG + 0.1, 2), 't1': round(a - 0.05, 2), 'y': 228, 'text': 'LET HIM IN?', 'sub': "YESTERDAY'S VOTE", 'border': '#ffffff', 'color': '#ffffff'})
cards.append({'type': 'comment', 't0': round(tG + 0.5, 2), 't1': round(a - 0.05, 2), 'y': 320, 'user': 'Threeoducks', 'plat': 'TIKTOK', 'noAt': 1, 'badge': 'FIRST COMMENT', 'text': 'Yes', 'tsize': 24})
fxg(tG + 0.05, 'toll', 0.6); fxg(tG + 0.5, 'pop', 0.6); fxg(tG + 0.7, 'ding', 0.4); fxg(tG + 1.75, 'toll', 0.42)
b = W(7, 5) - 0.06                                                                      # "You want to join me?" on Zero; "Come in." on the doors
scut(a, b, *GW(2.0, 2.0, 7.4), 270, 520, 56, 62, MIDG, cy=760)
capt(7, [("YOU WANT", 2), ("TO *JOIN* ME?", 3), ("COME IN.", 2)], 'Z')
c = END(7) + 1.9; tOp = b + 0.05; tW = END(7) + 0.6; tIn = tW + 0.65
c8 = c
scut(b, c, *GW(0, 3.0, 2.6), 270, 540, 48, 52, M(MIDG, gtDoor=K((tOp, 1), (tOp + 0.75, 0)), stD=K((tW, 2.75), (tIn, 1.85, 'linear')), stWalk=K((tW, 1), (tIn, 1)), stA=K((tIn - 0.05, 1), (tIn + 0.15, 0)),
                                                        gtPFlash=K((tIn - 0.1, 0), (tIn, 1), (tIn + 0.5, 0))), cy=760)
fxg(tOp, 'creak', 0.8); fxg(tOp + 0.3, 'portal', 0.4); fxg(tIn - 0.1, 'portal', 0.9); flash(tIn, 0.4)
d = T[8] - 0.06; tF = c + 0.1
scut(c, d, *ACC, 270, 560, 62, 66, atLever(asA=K((tF, 0), (tF + 0.05, 1)), asH=K((tF, 5.2), (tF + 0.45, 0, 'in')), acFlash=K((tF - 0.05, 0), (tF, 1), (tF + 0.4, 0))), cy=760)
fxg(tF - 0.05, 'portal', 0.7); fxg(tF + 0.45, 'thud', 0.8)

# ------------------------------------------------------------------ 8 · "Nice trap. That empty armor at your door? It's mine."
a, b = T[8] - 0.06, W(8, 2) - 0.06
STAND = atLever(asA=1, asH=0, asHands=K((a, 0), (a + 0.6, 0.25)))
scut(a, b, *ACC, 270, 560, 66, 70, STAND, cy=760)
d = T[9] - 0.06; tC = W(8, 4) - 0.1; tM = W(8, 9) - 0.04; tH = END(8) + 0.22                                   # "armor": its visor flickers white, like last night; "mine": it straightens, the visor burns, the sword rises
scut(b, d, *GW(-1.85, 6.9, 1.4), 270, 470, 88, 97, M(G1, dgMoon=0.55, gtPortal=1, gtDoor=0, gdClue=K((b, 0), (tC, 0), (tC + 0.2, 1)), gdMine=K((tM, 0), (tM + 0.3, 1)),
     gdWhite=K((tH, 0), (tH + 0.06, 1), (tH + 0.44, 1), (tH + 0.5, 0))), cy=760, shakes=[[round(tM - b, 2), 4]])   # the hidden clue (0.5 s, never explained): the other guards' visors turn white too
fxg(tC, 'zap', 0.6); fxg(tM, 'clang', 0.9); fxg(tM + 0.02, 'impact', 0.6); flash(tM, 0.3); fxg(tM + 0.5, 'hush', 0.3); fxg(tH, 'zap', 0.18)
capt(8, [("NICE !TRAP!.", 2), ("THAT *EMPTY ARMOR*", 3), ("AT YOUR DOOR?", 3), ("IT'S *MINE*.", 2)], 'ST')

# ------------------------------------------------------------------ 9 · my hand is on the lever; the vote; the rules for the newcomers
a, b = T[9] - 0.06, W(9, 6) - 0.06
scut(a, b, *LEVC, 262, 545, 92, 98, atLever(asA=1, lvGlow=1, lvPull=K((a, 0), (a + 0.8, 0.12), (b, 0.08))), cy=760)
fxg(a + 0.2, 'lever', 0.25)
D = round(END(10) + 2.6, 2)
scut(b, D, *VERT, 270, 470, 35, 38, atLever(asA=1, asHands=0.25, lvGlow=1, lvPull=0.1), cy=760)
cards.append({'type': 'vote', 't0': round(W(9, 6) - 0.05, 2), 't1': round(T[10] - 0.1, 2), 'y': 300, 'l1': "HE'S ON MY TRAP DOOR.", 'l2': '*WHAT DO I DO?*', 'pill': 'MOST LIKED COMMENT WINS'})
cards.append({'type': 'rules', 't0': round(T[10] - 0.05, 2), 't1': round(END(10) + 0.25, 2), 'y': 320, 'head': 'NEW HERE?', 'r1': '1 FOLLOWER = +1 XP', 's1': 'ZERO GROWS WITH EVERY FOLLOWER',
              'r2': 'TOP COMMENT = MY NEXT MOVE', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
cards.append({'type': 'endcard', 't0': round(END(10) + 0.3, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 15', 'pill': 'FOLLOW FOR DAY 16'})
fxg(W(9, 6) - 0.05, 'impact', 0.5); fxg(T[10] - 0.05, 'pop', 0.5); fxg(END(10) + 0.3, 'impact', 0.6)
capt(9, [("MY HAND", 2), ("IS ON THE *LEVER*.", 4), ("WHAT DO I DO", 4), ("WITH HIM?", 2)])
capt(10, [("NEW HERE?", 2), ("*FOLLOW*.", 1), ("TOMORROW,", 1), ("*YOU* DECIDE.", 2)])
