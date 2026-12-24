# ------------------------------------------------------------------ 1 · cold open (a flash-forward): five heads burst out of black water
cards.append({'type': 'pill', 't0': -0.4, 't1': 1.3, 'y': 132, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 17', 'border': '#ffd43b', 'color': '#ffd43b'})
cards.append({'type': 'pill', 't0': 0.15, 't1': round(END(1) + 0.2, 2), 'y': 198, 'text': "NEW HERE? YOU'RE NOT LATE.", 'border': '#ffffff', 'color': '#ffffff'})
tR = W(1, 9) - 0.1                                                                      # "five heads": they lunge
OPEN = M(HOME17, BUILT, hyA=K((0, 0.35), (0.9, 1)), hySpl=K((0, 0.15), (1.1, 1, 'linear')), hyRoar=K((0, 0), (tR, 0.15), (tR + 0.3, 1), (END(1) + 0.3, 0.6)))
a, b = 0.0, T[2] - 0.06
scut(a, b, *HYC, 270, 560, 46, 54, OPEN, cy=800, hud=False, shakes=[[0.0, 4], [round(tR, 2), 6]])
fxg(0.0, 'splash', 0.9); fxg(0.05, 'roar', 0.5); fxg(tR, 'roar', 0.9); fxg(tR + 0.05, 'impact', 0.5); flash(tR, 0.2)
capt(1, [("MY DUNGEON HAS", 3), ("A NEW *LAST DOOR*.", 4), ("IT HAS", 2), ("!FIVE HEADS!.", 2)])

# ------------------------------------------------------------------ 2 · Instagram: a giant hydra guarding the last room before my Heart (BUILD #18, MONSTERS 23)
a = T[2] - 0.06; tD = W(2, 4) - 0.05; tH = W(2, 13) - 0.05; b = T[3] - 0.06                  # "giant": the dwarves' dust; "Done.": the hydra rises
HY = M(HOME17, hyB=K((a, 0), (tD, 0.05), (tD + 1.6, 0.4, 'linear'), (tH - 0.4, 1)), hyA=K((tH, 0), (tH + 0.9, 1)), hySpl=K((tH, 0), (tH + 1.1, 1, 'linear')), hyRoar=K((tH + 0.9, 0), (tH + 1.2, 0.5), (b, 0.2)),
       dgLab=[lab8((-41.3, -2.95, HZF + 3.2), 'THE LAST ROOM', 'BEFORE MY HEART', W(2, 7), '#ff8aa0', dx=-70, dy=-20, size=20)])
scut(a, b, *TWO, 270, 640, 29, 32, HY, cy=820, shakes=[[round(tH - a, 2), 5]])
CMT = "Add a giant hydra that protects a final room before the crystal room. And for the stranger, let him join us. He seems to have the upper hand anyways in the scenario."
cards.append({'type': 'comment', 't0': round(T[2], 2), 't1': round(tH - 0.1, 2), 'y': 296, 'user': 'kyleralbert1', 'plat': 'INSTAGRAM', 'likes': 29, 'text': CMT})
cards.append({'type': 'pill', 't0': round(tH + 0.1, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'BUILD #18 · THE HYDRA', 'sub': 'IDEA BY @KYLERALBERT1', 'border': '#8cffd8', 'color': '#8cffd8'})
fxg(T[2], 'pop', 0.6); fxg(tD, 'rumble', 0.8)
for j in range(3): fxg(tD + 0.3 + j * 0.55, 'hammer', 0.45)
fxg(tH, 'splash', 0.9); fxg(tH + 0.9, 'roar', 0.7); flash(tH, 0.2)
TB18 = tH
capt(2, [("*KYLE ALBERT* WANTED", 3), ("A !GIANT HYDRA!...", 3), ("GUARDING THE LAST ROOM", 4), ("BEFORE MY *HEART*.", 3), ("*DONE*.", 1)])

# ------------------------------------------------------------------ 3 · TikTok: a blood witch with a ritual room (BUILD #19, MONSTERS 24)
a = T[3] - 0.06; tB = W(3, 7) - 0.05; tW = W(3, 10) - 0.05; b = T[4] - 0.06
WR = M(HOME17, hyB=1, hyA=1, wrB=K((a, 0), (tB - 0.6, 0.15), (tB + 0.9, 1)), wwA=K((tW, 0), (tW + 1.0, 1)), wwEye=K((tW + 0.9, 0), (tW + 1.05, 1)), wwCast=K((tW + 1.0, 0), (tW + 1.3, 1)), wcand=K((tB, 0), (tB + 0.8, 1)))
scut(a, b, *WRC, 270, 560, 36, 42, WR, cy=820)
cards.append({'type': 'comment', 't0': round(T[3], 2), 't1': round(tW - 0.1, 2), 'y': 296, 'user': 'Roman', 'plat': 'TIKTOK', 'noAt': 1, 'likes': 1, 'text': 'We need a blood witch with a ritual room'})
cards.append({'type': 'pill', 't0': round(tW + 0.95, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'BUILD #19 · THE BLOOD WITCH', 'sub': 'IDEA BY ROMAN (TIKTOK)', 'border': '#ff6a7a', 'color': '#ff6a7a'})
fxg(T[3], 'pop', 0.6); fxg(tB - 0.5, 'rumble', 0.6); fxg(tB, 'sparkle', 0.4); fxg(tW, 'ghost', 0.5); fxg(tW + 0.95, 'impact', 0.6); flash(tW + 0.95, 0.25)
TB19 = tW + 0.95
capt(3, [("AND *ROMAN* ON TIKTOK", 4), ("WANTED A !BLOOD WITCH!...", 4), ("WITH A RITUAL ROOM.", 4)])

# ------------------------------------------------------------------ 4 · new here? who I am, the rules (the Day 15 take); the dungeon, with its new wing
a, b = T[4] - 0.06, W(4, 4) - 0.06
NOW = M(HOME17, BUILT)
scut(a, b, *ZC, 270, 600, 118, 126, NOW, cy=760)
cards.append({'type': 'intro', 't0': round(W(4, 2) - 0.05, 2), 't1': round(b, 2), 'y': 330, 'name': 'ZERO', 'sub': "THE GOBLIN. THAT'S ME.", 'col': '#c9a6ff', 'side': 'left'})
fxg(W(4, 2) - 0.05, 'impact', 0.4)
c = T[5] - 0.06
scut(b, c, *ALL17, 270, 520, 15, 17, NOW, cy=820)
cards.append({'type': 'rules', 't0': round(W(4, 8) - 0.05, 2), 't1': round(c - 0.05, 2), 'y': 320, 'head': 'THE RULES', 'r1': '1 FOLLOWER = +1 XP', 's1': 'ZERO GROWS WITH YOU',
              'r2': 'TOP COMMENT = 1 BUILD', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
fxg(b, 'whoosh', 0.45); fxg(W(4, 8) - 0.05, 'pop', 0.5)
capt(4, [("NEW HERE?", 2), ("I'M *ZERO*.", 2), ("YOU BUILD", 2), ("MY DUNGEON.", 2), ("*1* FOLLOWER:", 2), ("*1* XP.", 3), ("*1* TOP COMMENT:", 3), ("*1* BUILD.", 2)])

# ------------------------------------------------------------------ 5 · 0 new followers again; 12 shares: 102 / 100, a new skeleton (MONSTERS 25)
a, b = T[5] - 0.06, T[6] - 0.06
tS = W(5, 5) - 0.05; tC = W(5, 11) - 0.05; tK = W(5, 12) - 0.05
scut(a, b, *SKC, 250, 600, 64, 72, M(NOW, zears=K((a, -0.6), (tS, -0.6), (tS + 0.3, 1)), nsk=K((tK, 0), (tK + 1.0, 1))), cy=760, shakes=[[round(tK - a, 2), 3]])
cards.append({'type': 'pill', 't0': round(W(5, 0) - 0.05, 2), 't1': round(tS - 0.08, 2), 'y': 300, 'text': '0 NEW FOLLOWERS', 'sub': 'AGAIN', 'border': '#aab0c0', 'color': '#aab0c0'})
cards.append({'type': 'count', 't0': round(tS, 2), 't1': round(tC - 0.08, 2), 'y': 300, 'n': 12, 'from': 0, 'dur': 0.7, 'suffix': '', 'sub': 'SHARES', 'color': '#8cff9a'})
cards.append({'type': 'pill', 't0': round(tC, 2), 't1': round(b - 0.05, 2), 'y': 300, 'text': '102 / 100 SHARES', 'sub': '+1 SKELETON', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(W(5, 0), 'hush', 0.3); fxg(tS, 'ding', 0.6); fxg(tC, 'pop', 0.5); fxg(tK, 'rumble', 0.6); fxg(tK + 0.6, 'impact', 0.6); fxg(tK + 0.1, 'sparkle', 0.5); flash(tK + 0.6, 0.2)
TSK = tK + 0.6
capt(5, [("*0* NEW FOLLOWERS...", 3), ("AGAIN.", 1), ("BUT *12* OF YOU", 4), ("SHARED.", 1), ("THAT'S A *HUNDRED*.", 3), ("!NEW SKELETON!!", 2)])

# ------------------------------------------------------------------ 6 · "You passed my test. You're in." (kyleralbert1: let him join us)
a, b = T[6] - 0.06, T[7] - 0.06
scut(a, b, *ZST, 270, 520, 64, 70, M(NOW, nsk=1, zlook=-0.6), cy=780)
cards.append({'type': 'intro', 't0': round(W(6, 4) - 0.05, 2), 't1': round(b, 2), 'y': 330, 'name': 'THE STRANGER', 'sub': 'ANOTHER PLAYER. NOW ON MY SIDE.', 'col': '#f4ecd0', 'side': 'right'})
fxg(W(6, 4) - 0.05, 'ding', 0.5)
capt(6, [("YOU *PASSED* MY TEST.", 4), ("YOU'RE *IN*.", 2)], 'Z')

# ------------------------------------------------------------------ 7 · "Then look in your orb. At your door." · 8 · the march: "Everyone who died in your dungeon... is coming back."
a, b = T[7] - 0.06, W(7, 5) - 0.06
VISN = M(NOW, nsk=1, orV=K((a, 4), (b - 0.3, 4), (b, 3)), orClue=K((b - 0.1, 0), (b + 0.15, 1)))
scut(a, b, *ZST, 270, 580, 74, 78, VISN, cy=760)
c = T[8] - 0.06
scut(b, c, *ORBC, 270, 470, 150, 175, VISN, cy=800)
fxg(b, 'orb', 0.6)
capt(7, [("THEN LOOK", 2), ("IN YOUR *ORB*.", 3), ("AT YOUR *DOOR*.", 3)], 'ST')
tWh = W(8, 6) - 0.05; d = T[9] - 0.06                                                   # "coming back": the guards' visors turn white
MARCH = OUT17(mrMove=K((c, 0), (d, 2.2, 'linear')), gdWhite=K((tWh, 0), (tWh + 0.3, 1)))
scut(c, d, *GW(0, 7.4, 1.6), 270, 520, 26, 30, MARCH, cy=800)
fxg(c, 'whoosh', 0.4); fxg(c + 0.1, 'march', 0.6); fxg(tWh, 'zap', 0.6); fxg(tWh + 0.05, 'impact', 0.5); flash(tWh, 0.2)
capt(8, [("*EVERYONE* WHO DIED", 3), ("IN YOUR DUNGEON...", 3), ("IS !COMING BACK!.", 3)], 'ST')

# ------------------------------------------------------------------ 9 · "How many?" · 10 · "All of them. I came to warn you." (the hidden clue: the last one in the line glows red, 0.5 s)
a, b = T[9] - 0.06, T[10] - 0.06
scut(a, b, *ZC, 270, 600, 120, 128, M(NOW, nsk=1, zfear=0.6, zears=-0.6), cy=760)
capt(9, [("HOW !MANY!?", 2)], 'Z')
c = W(10, 3) - 0.06
tR2 = T[10] + 0.3                                                                      # the clue
LINE = OUT17(mrMove=K((b, 2.2), (c, 3.4, 'linear')), gdWhite=1, mrRed=K((tR2, 0), (tR2 + 0.05, 1), (tR2 + 0.45, 1), (tR2 + 0.5, 0)))
scut(b, c, *GW(0, 10.5, 1.6), 270, 520, 20, 17, LINE, cy=800)
fxg(b, 'march', 0.7); fxg(b + 0.05, 'toll', 0.5)
d = T[11] - 0.06
scut(c, d, *AHC, 266, 560, 104, 110, M(NOW, nsk=1), cy=760)
capt(10, [("ALL OF THEM.", 3), ("I CAME TO *WARN* YOU.", 5)], 'ST')

# ------------------------------------------------------------------ 11 · the vote: fight them or let them in? · 12 · new here? follow
a = T[11] - 0.06; b = T[12] - 0.06
D = round(END(12) + 2.6, 2)
scut(a, b, *GWIDE, 270, 600, 28, 30, OUT17(mrMove=3.4, gdWhite=1), cy=800)
cards.append({'type': 'vote', 't0': round(W(11, 6) - 0.05, 2), 't1': round(b - 0.05, 2), 'y': 300, 'l1': 'THEY ARRIVE TOMORROW.', 'l2': '*FIGHT OR LET THEM IN?*', 'pill': 'MOST LIKED COMMENT WINS'})
scut(b, D, *ALL17, 270, 520, 15, 16, NOW, cy=760)
cards.append({'type': 'rules', 't0': round(T[12] - 0.05, 2), 't1': round(END(12) + 0.25, 2), 'y': 320, 'head': 'NEW HERE?', 'r1': '1 FOLLOWER = +1 XP', 's1': 'ZERO GROWS WITH EVERY FOLLOWER',
              'r2': 'TOP COMMENT = MY NEXT MOVE', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
cards.append({'type': 'endcard', 't0': round(END(12) + 0.3, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 17', 'pill': 'FOLLOW FOR DAY 18'})
fxg(W(11, 6) - 0.05, 'impact', 0.5); fxg(T[12] - 0.05, 'pop', 0.5); fxg(END(12) + 0.3, 'impact', 0.6)
capt(11, [("TOMORROW NIGHT,", 2), ("THEY REACH MY DOOR.", 4), ("DO I *FIGHT* THEM...", 4), ("OR *LET THEM IN*?", 4)])
capt(12, [("NEW HERE?", 2), ("*FOLLOW*.", 1), ("TOMORROW,", 1), ("*YOU* DECIDE.", 2)])
