# ------------------------------------------------------------------ 1 · cold open: midnight, the dead reach the gate; the worm bursts out of the ground beside them
cards.append({'type': 'pill', 't0': -0.4, 't1': 1.3, 'y': 132, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 18', 'border': '#ffd43b', 'color': '#ffd43b'})
cards.append({'type': 'pill', 't0': 0.15, 't1': round(END(1) + 0.2, 2), 'y': 198, 'text': "NEW HERE? YOU'RE NOT LATE.", 'border': '#ffffff', 'color': '#ffffff'})
tH = W(1, 9) - 0.1                                                                       # "hungry": the maw opens wide
OPEN = OUT18(wsA=K((0.0, 0.25), (0.75, 1)), wsOpen=K((0, 0.3), (tH, 0.45), (tH + 0.35, 1)))
scut(0.0, T[2] - 0.06, *GATEW, 270, 560, 25, 29, OPEN, cy=820, hud=False, shakes=[[0.0, 6], [round(tH, 2), 4]])
fxg(0.0, 'rumble', 1.0); fxg(0.05, 'roar', 0.7); fxg(tH, 'roar', 0.9); fxg(0.1, 'impact', 0.6)
capt(1, [("THEY REACHED MY DOOR", 4), ("AT *MIDNIGHT*.", 2), ("MY !WORM!", 2), ("WAS HUNGRY.", 2)])

# ------------------------------------------------------------------ 2 · Instagram: a giant worm, thousands of teeth, the size of five trucks (BUILD #20, MONSTERS 26)
a = T[2] - 0.06; b = W(2, 6) - 0.06; c = T[3] - 0.06                                      # "thousands of teeth": we follow its head in the tunnel
u0, u1, u2 = 0.0, 0.42, 0.62
WRM = M(NOW18, wtB=K((a, 0), (b, 0.5, 'linear'), (c, 1, 'linear')), wtU=K((a + 0.4, 0), (b, u1, 'linear'), (c, u2, 'linear')), dcB=0, drA=0)
scut(a, b, *TUN, 270, 640, 15, 16.5, WRM, cy=820, shakes=[[0.3, 3]])
P1, P2 = wtPath(u1), wtPath(u2)
dcut(b, K3((0, A(P1[0], 0, P1[1], 270, 520, 34), 34, None), (round(c - b, 3), A(P2[0], 0, P2[1], 270, 520, 38), 38, 'sine')), WRM, cy=820)
CMT = "Add a Giant Worm that tunnels through the dungeon freely at its own free will and feeds upon any challengers of the dungeon when hungry. Make this worm have thousands of teeth and the size of 5 trucks"
cards.append({'type': 'comment', 't0': round(T[2], 2), 't1': round(b - 0.05, 2), 'y': 296, 'user': 'kyleralbert1', 'plat': 'INSTAGRAM', 'likes': 44, 'text': CMT})
TB20 = W(2, 9) - 0.05                                                                    # "the size of five trucks"
cards.append({'type': 'pill', 't0': round(TB20, 2), 't1': round(c - 0.05, 2), 'y': 228, 'text': 'BUILD #20 · THE GIANT WORM', 'sub': 'IDEA BY @KYLERALBERT1', 'border': '#ffb0a0', 'color': '#ffb0a0'})
fxg(T[2], 'pop', 0.6); fxg(a + 0.3, 'rumble', 0.8); fxg(b, 'roar', 0.6); fxg(TB20, 'impact', 0.6); flash(TB20, 0.15)
capt(2, [("*KYLE ALBERT* AGAIN:", 3), ("A !GIANT WORM!.", 3), ("THOUSANDS OF *TEETH*.", 3), ("THE SIZE OF", 3), ("*5* TRUCKS.", 2)])

# ------------------------------------------------------------------ 3 · TikTok: a dragon guarding gold at the very bottom (BUILD #21, MONSTERS 27)
a = T[3] - 0.06; tD = W(3, 6) - 0.05; b = T[4] - 0.06; TB21 = END(3) + 0.1
GLD = M(NOW18, dcB=K((a, 0), (tD - 0.3, 0.3), (tD + 1.2, 1)), drA=K((tD + 0.6, 0), (tD + 1.3, 1)), drSm=K((TB21, 0), (TB21 + 0.3, 1)))
scut(a, b, *CAVE, 270, 580, 26, 31, GLD, cy=820)
cards.append({'type': 'comment', 't0': round(T[3], 2), 't1': round(TB21 - 0.1, 2), 'y': 296, 'user': 'Tiarnan', 'plat': 'TIKTOK', 'noAt': 1, 'likes': 4, 'text': 'add a dragon guarding gold at the bottom of the dungeon'})
cards.append({'type': 'pill', 't0': round(TB21, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'BUILD #21 · THE GOLD DRAGON', 'sub': 'IDEA BY TIARNAN (TIKTOK)', 'border': '#ffd43b', 'color': '#ffd43b'})
fxg(T[3], 'pop', 0.6); fxg(tD - 0.3, 'rumble', 0.6); fxg(tD + 0.3, 'coins', 0.7); fxg(TB21, 'impact', 0.6); fxg(TB21 + 0.1, 'growl', 0.5); flash(TB21, 0.2)
capt(3, [("AND *TIARNAN* ON TIKTOK", 4), ("WANTED A !DRAGON!...", 3), ("GUARDING *GOLD*", 2), ("AT THE VERY BOTTOM.", 4)])

# ------------------------------------------------------------------ 4 · new here? (the new rule)
a, b = T[4] - 0.06, W(4, 4) - 0.06
scut(a, b, *ZC, 270, 600, 118, 126, NOW18, cy=760)
cards.append({'type': 'intro', 't0': round(W(4, 2) - 0.05, 2), 't1': round(b, 2), 'y': 330, 'name': 'ZERO', 'sub': "THE GOBLIN. THAT'S ME.", 'col': '#c9a6ff', 'side': 'left'})
fxg(W(4, 2) - 0.05, 'impact', 0.4)
c = T[5] - 0.06
scut(b, c, -41.5, -3.0, -62.0, 270, 520, 11, 12.2, NOW18, cy=820)
cards.append({'type': 'rules', 't0': round(W(4, 5) - 0.05, 2), 't1': round(c - 0.05, 2), 'y': 320, 'head': 'THE RULES', 'r1': '1 LIKE OR 1 FOLLOW = +1 XP', 's1': 'ZERO GROWS WITH YOU',
              'r2': 'TOP COMMENT = 1 BUILD', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 1})
fxg(b, 'whoosh', 0.45); fxg(W(4, 5) - 0.05, 'pop', 0.5)
capt(4, [("NEW HERE?", 2), ("I'M *ZERO*.", 2), ("EVERY *LIKE*", 2), ("AND EVERY *FOLLOW*", 3), ("MAKES ME STRONGER.", 3), ("THE *TOP COMMENT*", 3), ("BUILDS MY DUNGEON.", 3)])

# ------------------------------------------------------------------ 5 · the new rule: likes are XP. 284 likes + 13 new followers: XP 170 -> 467
a, b = T[5] - 0.06, T[6] - 0.06
tL = W(5, 9) - 0.05; tF = W(5, 14) - 0.05; tX = tF + 0.3
scut(a, b, *ZC, 270, 540, 96, 108, M(NOW18, zglow=K((a, 0.4), (tX, 0.4), (tX + 0.4, 1), (b, 0.8)), zears=1), cy=760, shakes=[[round(tX - a, 2), 3]])
cards.append({'type': 'pill', 't0': round(W(5, 0) - 0.05, 2), 't1': round(tL - 0.08, 2), 'y': 300, 'text': 'NEW RULE', 'sub': '1 LIKE = +1 XP', 'border': '#8cff9a', 'color': '#8cff9a'})
cards.append({'type': 'count', 't0': round(tL, 2), 't1': round(tF - 0.08, 2), 'y': 300, 'n': 284, 'from': 0, 'dur': 1.0, 'suffix': '', 'sub': 'LIKES', 'color': '#ff6a8a'})
cards.append({'type': 'pill', 't0': round(tF, 2), 't1': round(b - 0.05, 2), 'y': 300, 'text': '+13 NEW FOLLOWERS', 'sub': '+297 XP', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(W(5, 0), 'pop', 0.5); fxg(tL, 'ding', 0.6); fxg(tL + 0.05, 'sparkle', 0.5); fxg(tF, 'ding', 0.6); fxg(tX, 'impact', 0.7); fxg(tX + 0.1, 'sparkle', 0.7); flash(tX, 0.3)
capt(5, [("NEW RULE:", 2), ("YOUR *LIKES*", 2), ("ARE MY *XP* NOW.", 5), ("*284* LIKES...", 5), ("PLUS *13*", 2), ("NEW FOLLOWERS!", 2)])

# ------------------------------------------------------------------ 6 · "They're at your door. Fight them, or let them in?" · 7 · "Neither. Let the worm decide."
a, b = T[6] - 0.06, W(6, 4) - 0.06
scut(a, b, *AHC, 266, 560, 104, 110, NOW18, cy=760)
c = T[7] - 0.06
scut(b, c, *GATEW, 270, 600, 27, 29, OUT18(), cy=820)
capt(6, [("THEY'RE AT", 2), ("YOUR *DOOR*.", 2), ("*FIGHT* THEM,", 2), ("OR *LET THEM IN*?", 4)], 'ST')
fxg(b, 'march', 0.6)
d = W(7, 1) - 0.06
scut(c, d, *ZC, 270, 600, 120, 128, M(NOW18, zlook=0.3), cy=760)
e = T[8] - 0.06; tGo = END(7) + 0.1                                                     # "Let the worm decide": it races up its tunnel...
P3 = wtPath(0.45); P4 = wtPath(0.1)
dcut(d, K3((0, A(P3[0], 0, P3[1], 270, 520, 30), 30, None), (round(tGo + 0.3 - d, 3), A(P4[0], 0, P4[1], 270, 520, 30), 30, 'sine')), M(NOW18, wtU=K((d, 0.55), (tGo + 0.3, 0.0, 'linear'))), cy=760)
fxg(d, 'rumble', 0.8); fxg(d + 0.2, 'roar', 0.5)
capt(7, [("*NEITHER*.", 1), ("LET THE !WORM! DECIDE.", 4)], 'Z')
tUp = tGo + 0.3; tDv = tUp + 1.0                                                         # ... and out of the ground beside the line; it dives onto it
EAT = OUT18(wsA=K((tUp, 0), (tUp + 0.6, 1)), wsOpen=K((tUp, 0.4), (tDv, 1)), wsDive=K((tDv, 0), (tDv + 0.45, 1), (e + 0.4, 1)), l8Eat=K((tDv + 0.3, 0), (tDv + 0.9, 1)))
scut(tUp, e, *GATEW, 270, 560, 26, 29, EAT, cy=820, shakes=[[0.0, 6], [round(tDv + 0.45 - tUp, 2), 8]])
fxg(tUp, 'boom', 0.8); fxg(tUp + 0.05, 'roar', 0.9); fxg(tDv + 0.4, 'impact', 1.0); fxg(tDv + 0.45, 'rumble', 0.9); flash(tDv + 0.45, 0.35)

# ------------------------------------------------------------------ 8 · "It swallowed every one of them... except one." · 9 · "He's holding the red key." (the hidden clue: the dragon opens one eye, 0.5 s)
a = T[8] - 0.06; b = W(8, 6) - 0.06                                                      # "except one"
AFTER8 = OUT18(l8Eat=1, wsA=1, wsDive=K((a, 1), (a + 1.2, 0)), wsOpen=0.5)
scut(a, b, *GATEW, 270, 560, 29, 30, AFTER8, cy=820)
c = T[9] - 0.06
KEY = OUT18(l8Eat=1, wsA=1, wsDive=0, wsBack=K((b, 0), (T[10], 1)), wsOpen=0.4, l8Key=K((T[9], 0), (T[9] + 0.5, 1)))
scut(b, c, *GW(0, 9.6, 2.6), 270, 470, 36, 40, KEY, cy=840)
capt(8, [("IT *SWALLOWED*", 2), ("EVERY ONE OF THEM...", 4), ("EXCEPT *ONE*.", 2)])
d = END(9) + 0.3
scut(c, d, *GW(0, 9.6, 2.6), 270, 460, 44, 50, KEY, cy=840)
fxg(T[9], 'ghost', 0.5); fxg(T[9] + 0.2, 'sparkle', 0.4)
capt(9, [("HE'S HOLDING", 2), ("THE !RED KEY!.", 3)], 'ST')
tc = d; e = d + 0.55                                                                      # the clue: at the bottom of the dungeon, the dragon opens one eye
scut(tc, e, *CAVE, 270, 600, 46, 48, M(NOW18, drE=K((tc, 0), (tc + 0.08, 1))), cy=820)
fxg(tc, 'growl', 0.3)

# ------------------------------------------------------------------ 10 · the vote · 11 · new here? follow
a = e; b = T[11] - 0.06
D = round(END(11) + 2.6, 2)
scut(a, b, *GW(0, 9.0, 3.4), 270, 520, 32, 34, M(KEY, wsBack=1, l8Key=1), cy=840)
cards.append({'type': 'vote', 't0': round(W(10, 5) - 0.05, 2), 't1': round(b - 0.05, 2), 'y': 300, 'l1': 'HE HAS THE RED KEY.', 'l2': '*WHAT DO I DO?*', 'pill': 'MOST LIKED COMMENT WINS'})
scut(b, D, -41.5, -3.0, -62.0, 270, 520, 11.5, 12, NOW18, cy=760)
cards.append({'type': 'rules', 't0': round(T[11] - 0.05, 2), 't1': round(END(11) + 0.25, 2), 'y': 320, 'head': 'NEW HERE?', 'r1': '1 LIKE OR 1 FOLLOW = +1 XP', 's1': 'ZERO GROWS WITH YOU',
              'r2': 'TOP COMMENT = MY NEXT MOVE', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
cards.append({'type': 'endcard', 't0': round(END(11) + 0.3, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 18', 'pill': 'FOLLOW FOR DAY 19'})
fxg(W(10, 5) - 0.05, 'impact', 0.5); fxg(T[11] - 0.05, 'pop', 0.5); fxg(END(11) + 0.3, 'impact', 0.6)
capt(10, [("THE WORM", 2), ("WON'T *TOUCH* HIM.", 3), ("WHAT DO I DO?", 4)])
capt(11, [("NEW HERE?", 2), ("*FOLLOW*.", 1), ("TOMORROW,", 1), ("*YOU* DECIDE.", 2)])
