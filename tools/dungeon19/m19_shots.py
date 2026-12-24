# ------------------------------------------------------------------ 1 · cold open: the man with the red key, alone at my door; the worm sinks back; a ghost bursts up screaming
cards.append({'type': 'pill', 't0': -0.4, 't1': 1.3, 'y': 132, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 19', 'border': '#ffd43b', 'color': '#ffd43b'})
cards.append({'type': 'pill', 't0': 0.15, 't1': round(END(1) + 0.2, 2), 'y': 198, 'text': "NEW HERE? YOU'RE NOT LATE.", 'border': '#ffffff', 'color': '#ffffff'})
tG = W(1, 9) - 0.15                                                                       # "ghost"
OPEN = OUT19(hdA=1, hdKey=1, wsA=K((0, 0.9), (0.9, 0)), ghA=K((tG, 0), (tG + 0.2, 1)), ghH=K((tG, 0.5), (tG + 0.4, 3.2)), ghD=11.4, ghS=0.2, ghScream=K((tG, 0.4), (tG + 0.3, 1)), hdFear=K((tG, 0), (tG + 0.3, 1)))
scut(0.0, T[2] - 0.06, *KEYW, 270, 540, 30, 36, OPEN, cy=820, hud=False, shakes=[[0.0, 3], [round(tG, 2), 5]])
fxg(0.0, 'rumble', 0.8); fxg(0.1, 'roar', 0.4); fxg(tG, 'ghost', 1.0); fxg(tG + 0.05, 'impact', 0.6); flash(tG, 0.3)
capt(1, [("THE WORM", 2), ("WOULDN'T TOUCH HIM.", 3), ("SO I SENT", 3), ("A !GHOST!.", 2)])

# ------------------------------------------------------------------ 2 · TikTok: a ghost that scares everyone away (BUILD #22, MONSTERS 28) · 3 · he runs, he drops the red key
a = T[2] - 0.06; TB22 = W(2, 10) - 0.05; b = T[3] - 0.06
SCARE = OUT19(hdA=1, hdKey=1, hdFear=1, ghA=1, ghH=3.2, ghD=11.4, ghS=0.2, ghK=K((a, 1), (TB22, 1.1), (TB22 + 0.3, 1.35)), ghScream=K((a, 0.6), (TB22, 0.6), (TB22 + 0.2, 1)))
scut(a, b, *KEYW, 270, 560, 34, 38, SCARE, cy=820, shakes=[[round(TB22 - a, 2), 4]])
cards.append({'type': 'comment', 't0': round(T[2], 2), 't1': round(TB22 - 0.1, 2), 'y': 296, 'user': 'luutje', 'plat': 'TIKTOK', 'noAt': 1, 'likes': 4, 'text': 'make a ghost that scares everyone away'})
cards.append({'type': 'pill', 't0': round(TB22, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'BUILD #22 · THE GHOST', 'sub': 'IDEA BY LUUTJE (TIKTOK)', 'border': '#bfe0ff', 'color': '#bfe0ff'})
fxg(T[2], 'pop', 0.6); fxg(TB22, 'ghost', 0.9); fxg(TB22 + 0.05, 'impact', 0.6); flash(TB22, 0.2)
capt(2, [("*LUUTJE* ON TIKTOK", 3), ("WANTED A !GHOST!", 3), ("THAT SCARES EVERYONE AWAY.", 4), ("IT *WORKED*.", 2)])
tD = W(3, 3) - 0.05; c = T[4] - 0.06                                                      # "dropped"
RUN = OUT19(hdA=K((tD + 1.2, 1), (c, 0)), hdRun=1, hdFear=1, hdD=K((b, 12.8), (c, 19.5, 'linear')), hdKey=K((tD, 1), (tD + 0.1, 0)), kyG=K((tD, 0), (tD + 0.1, 1)),
            ghA=K((b, 1), (c, 0.2)), ghH=3.2, ghD=K((b, 11.4), (c, 16.0)), ghS=0.2, ghScream=0.5)
scut(b, c, *GW(0, 13.5, 2.0), 270, 560, 30, 27, RUN, cy=820)
fxg(b, 'whoosh', 0.4); fxg(tD, 'lockclick', 0.7); fxg(tD + 0.05, 'ding', 0.4)
capt(3, [("HE RAN...", 2), ("AND *DROPPED*", 2), ("THE !RED KEY!.", 3)])

# ------------------------------------------------------------------ 4 · Instagram: can I be a wizard, with a mythical creature, in my own room? Granted. (BUILD #23, MONSTERS 29)
a = T[4] - 0.06; tT = W(4, 8) - 0.05; tC = W(4, 12) - 0.05; tW = W(4, 15) - 0.05; TB23 = W(4, 17) - 0.03; b = T[5] - 0.06
TW = OUT19(kyG=1, wzB=K((tT, 0), (tT + 1.8, 1)), ctA=K((tC, 0), (tC + 0.3, 1)), wzA=K((tW, 0), (tW + 0.3, 1)), wzCast=K((TB23, 0), (TB23 + 0.2, 1), (b, 0.4)),
           dgLab=[bub(CATP, 'GREETINGS, TWIN.', TB23 + 0.5, b - 0.05, dx=40, dy=-30, size=20, bg='#ffffff', col='#2a1a4a', rot=-4)])
scut(a, b, *TWR, 270, 560, 27, 30, TW, cy=820, shakes=[[round(tT - a, 2), 3]])
CMT = "Can I be a wizard and have a mythical creature in my own room"
cards.append({'type': 'comment', 't0': round(T[4], 2), 't1': round(TB23 - 0.1, 2), 'y': 296, 'user': 'jadddarkazanli', 'plat': 'INSTAGRAM', 'likes': 28, 'text': CMT})
cards.append({'type': 'pill', 't0': round(TB23, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': "BUILD #23 · THE WIZARD'S TOWER", 'sub': 'IDEA BY @JADDDARKAZANLI', 'border': '#c9a6ff', 'color': '#c9a6ff'})
fxg(T[4], 'pop', 0.6); fxg(tT, 'rumble', 0.8); fxg(tC, 'sparkle', 0.5); fxg(TB23, 'orb', 0.6); fxg(TB23, 'impact', 0.5); flash(TB23, 0.25); fxg(TB23 + 0.5, 'pop', 0.4)
capt(4, [("AND *JADD DARKAZANLI* ASKED:", 4), ("CAN I BE A *WIZARD*,", 5), ("WITH A MYTHICAL CREATURE,", 4), ("IN MY OWN ROOM?", 4), ("*GRANTED*.", 1)])

# ------------------------------------------------------------------ 5 · new here? (the Day 18 take) · 6 · 289 likes: 756 XP
NOW = OUT19(**TOWER, kyG=1)
a, b = T[5] - 0.06, W(5, 4) - 0.06
scut(a, b, *ZWALL, 270, 600, 100, 108, NOW, cy=760)
cards.append({'type': 'intro', 't0': round(W(5, 2) - 0.05, 2), 't1': round(b, 2), 'y': 330, 'name': 'ZERO', 'sub': "THE GOBLIN. THAT'S ME.", 'col': '#c9a6ff', 'side': 'left'})
fxg(W(5, 2) - 0.05, 'impact', 0.4)
c = T[6] - 0.06
scut(b, c, *GW(0, 6.0, 3.2), 270, 560, 20, 22, NOW, cy=820)
cards.append({'type': 'rules', 't0': round(W(5, 5) - 0.05, 2), 't1': round(c - 0.05, 2), 'y': 320, 'head': 'THE RULES', 'r1': '1 LIKE OR 1 FOLLOW = +1 XP', 's1': 'ZERO GROWS WITH YOU',
              'r2': 'TOP COMMENT = 1 BUILD', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
fxg(b, 'whoosh', 0.45); fxg(W(5, 5) - 0.05, 'pop', 0.5)
capt(5, [("NEW HERE?", 2), ("I'M *ZERO*.", 2), ("EVERY *LIKE*", 2), ("AND EVERY *FOLLOW*", 3), ("MAKES ME STRONGER.", 3), ("THE *TOP COMMENT*", 3), ("BUILDS MY DUNGEON.", 3)])
a, b = T[6] - 0.06, END(6) + 0.3
tL = W(6, 0) - 0.05; tX = W(6, 7) - 0.05
scut(a, b, *ZWALL, 270, 600, 84, 92, M(NOW, zglow=K((a, 0.4), (tX, 0.4), (tX + 0.4, 1), (b, 0.8))), cy=760, shakes=[[round(tX - a, 2), 3]])
cards.append({'type': 'count', 't0': round(tL, 2), 't1': round(tX - 0.08, 2), 'y': 300, 'n': 289, 'from': 0, 'dur': 1.0, 'suffix': '', 'sub': 'LIKES', 'color': '#ff6a8a'})
cards.append({'type': 'pill', 't0': round(tX, 2), 't1': round(b - 0.05, 2), 'y': 300, 'text': '756 / 2,000 XP', 'sub': '+289 XP', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(tL, 'ding', 0.6); fxg(tL + 0.05, 'sparkle', 0.5); fxg(tX, 'impact', 0.7); fxg(tX + 0.1, 'sparkle', 0.6); flash(tX, 0.3)
capt(6, [("*289* LIKES.", 5), ("I'M AT", 2), ("*756* XP!", 6)])

# ------------------------------------------------------------------ the winged cat fetches the key and brings it to me (no words); the hidden clue: the red gem of the doors flares (0.5 s)
tF = b; tK = tF + 2.4; c = T[7] - 0.06
FETCH = M(NOW, ctFly=K((tF + 0.1, 0), (tF + 1.2, 0.5), (tK, 1)), kyG=1, zKey=K((tK - 0.05, 0), (tK, 1)), gmG=K((tK + 0.1, 0), (tK + 0.15, 1), (tK + 0.55, 1), (tK + 0.6, 0)))
scut(tF, c, *GW(-1.5, 6.0, 4.4), 270, 560, 24, 27, FETCH, cy=820)
fxg(tF + 0.1, 'whoosh', 0.5); fxg(tF + 1.2, 'ding', 0.5); fxg(tF + 1.3, 'whoosh', 0.5); fxg(tK, 'sparkle', 0.6); fxg(tK + 0.1, 'zap', 0.25)
tc = tK + 0.1

# ------------------------------------------------------------------ 7 · the wizard: "Careful. That key is older than your dungeon." · 8 · the vote · 9 · new here? follow
HAVE = M(NOW, ctFly=1, zKey=1)
a, b = T[7] - 0.06, T[8] - 0.06
scut(a, b, *TWC, 270, 520, 56, 62, M(HAVE, wzCast=K((a, 0.4), (a + 0.6, 1))), cy=820)
capt(7, [("*CAREFUL*.", 1), ("THAT KEY IS OLDER", 4), ("THAN YOUR DUNGEON.", 3)], 'W')
fxg(a + 0.1, 'orb', 0.35)
D = round(END(9) + 2.6, 2)
c = T[9] - 0.06
scut(b, c, *ZWALL, 270, 600, 80, 74, M(HAVE, zglow=0.8), cy=760)
cards.append({'type': 'vote', 't0': round(W(8, 1) - 0.05, 2), 't1': round(c - 0.05, 2), 'y': 300, 'l1': 'I HAVE THE RED KEY.', 'l2': '*WHAT DOES IT OPEN?*', 'pill': 'MOST LIKED COMMENT WINS'})
capt(8, [("THEN WHAT", 2), ("DOES IT *OPEN*?", 3), ("*YOU* TELL ME.", 3)])
scut(c, D, *GW(-1.5, 6.5, 3.6), 270, 560, 19, 20, HAVE, cy=760)
cards.append({'type': 'rules', 't0': round(T[9] - 0.05, 2), 't1': round(END(9) + 0.25, 2), 'y': 320, 'head': 'NEW HERE?', 'r1': '1 LIKE OR 1 FOLLOW = +1 XP', 's1': 'ZERO GROWS WITH YOU',
              'r2': 'TOP COMMENT = MY NEXT MOVE', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
cards.append({'type': 'endcard', 't0': round(END(9) + 0.3, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 19', 'pill': 'FOLLOW FOR DAY 20'})
fxg(W(8, 1) - 0.05, 'impact', 0.5); fxg(T[9] - 0.05, 'pop', 0.5); fxg(END(9) + 0.3, 'impact', 0.6)
capt(9, [("NEW HERE?", 2), ("*FOLLOW*.", 1), ("TOMORROW,", 1), ("*YOU* DECIDE.", 2)])
