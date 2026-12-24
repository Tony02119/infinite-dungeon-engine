# ------------------------------------------------------------------ 1 · cold open (a flash-forward): the stranger's hand on my trembling lever; me on my own trap door
cards.append({'type': 'pill', 't0': -0.4, 't1': 1.3, 'y': 132, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 16', 'border': '#ffd43b', 'color': '#ffd43b'})
cards.append({'type': 'pill', 't0': 0.15, 't1': round(END(1) + 0.25, 2), 'y': 198, 'text': "NEW HERE? YOU'RE NOT LATE.", 'border': '#ffffff', 'color': '#ffffff'})
FWD = M(SWAP, dkA=1, lvShake=K((0, 0.55), (END(1), 0.9)), lvGlow=K((0, 0.5), (2.0, 1)), dkZap=0.5, azFear=0.25)
a, b = 0.0, W(1, 6) - 0.06                                                              # "I handed a stranger my lever."
scut(a, b, *LEVH, 262, 560, 112, 100, FWD, cy=760, hud=False)
c = T[2] - 0.06                                                                         # "Then I stood on my own trap door."
scut(b, c, *ACC, 270, 520, 74, 62, FWD, cy=760, hud=False)
fxg(0.0, 'heartbeat', 0.7); fxg(0.05, 'chain', 0.35); fxg(1.0, 'heartbeat', 0.55); fxg(b, 'whoosh', 0.35); fxg(b + 0.1, 'sizzle', 0.35)
capt(1, [("I HANDED", 2), ("A *STRANGER*", 2), ("MY !LEVER!.", 2), ("THEN I STOOD", 3), ("ON MY OWN", 3), ("!TRAP DOOR!.", 2)])

# ------------------------------------------------------------------ 2 · back to midnight: the stranger on my trap door, my hand on the lever; the top comment of Instagram
a, b = T[2] - 0.06, T[3] - 0.06
scut(a, b, *VERT, 270, 470, 33, 35, ONTRAP(lvGlow=1, lvPull=0.08), cy=800)
CMT = "Hear him out, he must be another player. Perhaps a test of loyalty? Also should get a scrying orb for the dungeon to see other places"
cards.append({'type': 'comment', 't0': round(T[2], 2), 't1': round(b - 0.05, 2), 'y': 296, 'user': 'chanceinpantss', 'plat': 'INSTAGRAM', 'likes': 46, 'text': CMT})
fxg(T[2], 'pop', 0.6); fxg(T[2] + 0.2, 'ding', 0.35)
capt(2, [("YOUR *TOP COMMENT*", 3), ("SAID:", 1), ("*HEAR HIM OUT*.", 3), ("HE MUST BE", 3), ("ANOTHER *PLAYER*.", 2)])

# ------------------------------------------------------------------ 3 · TikTok: a dark magic golem guarding the acid (BUILD #16; MONSTERS 22)
a = T[3] - 0.06; tR = W(3, 4) - 0.05; tUp = W(3, 7) - 0.1; tEye = W(3, 10) - 0.03; b = T[4] - 0.06
GOL = ONTRAP(lvGlow=0.6, dkRune=K((a, 0), (tR, 0), (tR + 0.45, 1)), dkRise=K((tUp, 0), (tUp + 1.05, 1)), dkAwake=K((tEye, 0), (tEye + 0.15, 1)),
             dkZap=K((tR, 0), (tR + 0.3, 1), (tEye + 0.5, 1), (tEye + 1.2, 0)), asHands=K((a, 0.25), (tEye, 0.25), (tEye + 0.3, 0.6)))
scut(a, b, *GOLC, 270, 560, 50, 58, GOL, cy=800, shakes=[[round(tUp - a, 2), 3], [round(tEye - a, 2), 5]])
cards.append({'type': 'comment', 't0': round(T[3], 2), 't1': round(tUp + 0.2, 2), 'y': 296, 'user': 'Jim the juggler', 'plat': 'TIKTOK', 'noAt': 1, 'badge': 'FIRST COMMENT', 'likes': 4,
              'text': 'add a dark magic golem protecting at the acid trap entrance'})
cards.append({'type': 'pill', 't0': round(tEye + 0.05, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'BUILD #16 · THE DARK GOLEM', 'sub': 'IDEA BY JIM THE JUGGLER (TIKTOK)', 'border': '#c9a6ff', 'color': '#c9a6ff'})
fxg(T[3], 'pop', 0.6); fxg(tR, 'zap', 0.5); fxg(tUp, 'rumble', 0.9); fxg(tUp + 0.3, 'zap', 0.35); fxg(tEye, 'impact', 0.8); fxg(tEye + 0.02, 'boom', 0.5); flash(tEye, 0.3)
TB16 = tEye
capt(3, [("AND *TIKTOK* WANTED", 3), ("A !DARK MAGIC! GOLEM...", 4), ("GUARDING THE !ACID!.", 3), ("*DONE*.", 1)])

# ------------------------------------------------------------------ 4 · new here? who I am, the rules (the Day 15 take)
a, b = T[4] - 0.06, W(4, 4) - 0.06
ZLC = (ZLEV[0], ZLEV[1], HZF + 1.1)
scut(a, b, *ZLC, 270, 600, 118, 126, ONTRAP(lvGlow=0.5), cy=760)
cards.append({'type': 'intro', 't0': round(W(4, 2) - 0.05, 2), 't1': round(b, 2), 'y': 330, 'name': 'ZERO', 'sub': "THE GOBLIN. THAT'S ME.", 'col': '#c9a6ff', 'side': 'left'})
fxg(W(4, 2) - 0.05, 'impact', 0.4)
c = T[5] - 0.06
dcut(b, K3((0, A(*WIDE, 270, 560, 10.6), 10.6, None), (round(c - b, 3), A(*WIDE, 270, 560, 11.6), 11.6, 'sine')), ONTRAP(), cy=760)
cards.append({'type': 'rules', 't0': round(W(4, 8) - 0.05, 2), 't1': round(c - 0.05, 2), 'y': 320, 'head': 'THE RULES', 'r1': '1 FOLLOWER = +1 XP', 's1': 'ZERO GROWS WITH YOU',
              'r2': 'TOP COMMENT = 1 BUILD', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
fxg(b, 'whoosh', 0.45); fxg(W(4, 8) - 0.05, 'pop', 0.5)
capt(4, [("NEW HERE?", 2), ("I'M *ZERO*.", 2), ("YOU BUILD", 2), ("MY DUNGEON.", 2), ("*1* FOLLOWER:", 2), ("*1* XP.", 3), ("*1* TOP COMMENT:", 3), ("*1* BUILD.", 2)])

# ------------------------------------------------------------------ 5 · zero new followers today; 26 of you shared: 90 / 100, ten more and I get a skeleton
a, b = T[5] - 0.06, T[6] - 0.06
t0f = W(5, 1) - 0.05; tS = W(5, 5) - 0.05; tTen = W(5, 12) - 0.05
SH5 = (-49.3, -1.9, HZF + 1.2)
scut(a, b, *SH5, 250, 600, 62, 70, ONTRAP(lvGlow=0.4, zears=K((a, 1), (t0f, 1), (t0f + 0.3, -0.6), (tS, -0.6), (tS + 0.3, 1))), cy=760)
cards.append({'type': 'pill', 't0': round(t0f, 2), 't1': round(tS - 0.08, 2), 'y': 300, 'text': '0 NEW FOLLOWERS', 'sub': 'TODAY', 'border': '#aab0c0', 'color': '#aab0c0'})
cards.append({'type': 'count', 't0': round(tS, 2), 't1': round(tTen - 0.08, 2), 'y': 300, 'n': 26, 'from': 0, 'dur': 0.9, 'suffix': '', 'sub': 'SHARES', 'color': '#8cff9a'})
cards.append({'type': 'pill', 't0': round(tTen, 2), 't1': round(b - 0.05, 2), 'y': 300, 'text': '90 / 100 SHARES', 'sub': '10 MORE = A NEW SKELETON', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(t0f, 'hush', 0.3); fxg(tS, 'ding', 0.6); fxg(tS + 0.05, 'sparkle', 0.5); fxg(tS + 0.95, 'impact', 0.45); fxg(tTen, 'pop', 0.5)
capt(5, [("TODAY...", 1), ("*0* NEW FOLLOWERS.", 3), ("BUT *26* OF YOU", 5), ("SHARED MY DUNGEON.", 3), ("*10* MORE SHARES...", 3), ("AND I GET", 3), ("A NEW *SKELETON*.", 3)])

# ------------------------------------------------------------------ 6 · "Another player? Prove it."
a, b = T[6] - 0.06, T[7] - 0.06
scut(a, b, *LEVC, 262, 545, 96, 104, ONTRAP(lvGlow=1, zlook=0.4), cy=760)
fxg(a + 0.1, 'hush', 0.25)
capt(6, [("ANOTHER *PLAYER*?", 2), ("*PROVE IT*.", 2)], 'Z')

# ------------------------------------------------------------------ 7 · "I died at your door. My armor stayed. I came back." (the empty armor at the gate, straight, its visor white)
a, b = T[7] - 0.06, W(7, 5) - 0.06
scut(a, b, *ACC, 270, 560, 66, 70, ONTRAP(asHands=K((a, 0.25), (a + 0.5, 0.1))), cy=760)
c = W(7, 8) - 0.06
scut(b, c, *GW(-1.85, 6.9, 1.4), 270, 470, 90, 96, M(G1, dgMoon=0.55, gtPortal=1, gtDoor=0, gdMine=1), cy=760)
fxg(b, 'whoosh', 0.3); fxg(b + 0.15, 'ghost', 0.35)
d = END(7) + 0.3
scut(c, d, *ACC, 270, 560, 70, 72, ONTRAP(asHands=0.1), cy=760)
capt(7, [("I *DIED*", 2), ("AT YOUR DOOR.", 3), ("MY *ARMOR* STAYED.", 3), ("I *CAME BACK*.", 3)], 'ST')

# ------------------------------------------------------------------ the swap (no words): I vanish from the lever, he vanishes from the trap door; he is at the lever, I fall onto my own trap door
tSw = d; tZo = tSw + 0.3; tB = tSw + 1.0; tSo = tB + 0.15; tZi = tB + 0.45; tC = tB + 1.25; tSi = tC + 0.1; tRk = tSi + 0.45; e = T[8] - 0.06
BLK = [[ZLEV[0], ZLEV[1], HZF, round(tZo - 0.1, 2)], [TRAP[0], TRAP[1], ZF, round(tSo - 0.1, 2)], [AHP[0], AHP[1], HZF, round(tSi - 0.1, 2)]]
SWP = M(SWAP, zpop=K((tZo, 1), (tZo + 0.12, 0)), crB=K((tZo, 1), (tZo + 0.05, 0)), bdSh=K((tZo, 1), (tZo + 0.6, 0)),
        asA=K((tSo, 1), (tSo + 0.12, 0)), asH=0, asHands=0.1, ahA=K((tSi, 0), (tSi + 0.15, 1)), azA=K((tZi, 0), (tZi + 0.05, 1)), azH=K((tZi, 5.2), (tZi + 0.45, 0, 'in')),
        acFlash=K((tZi - 0.05, 0), (tZi, 1), (tZi + 0.4, 0)), ahRk=K((tRk, 0), (tRk + 0.45, 1)), lvGlow=K((tRk, 0.5), (tRk + 0.45, 1)), azLookY=K((tZi + 0.5, 0), (tZi + 0.75, 1)), blk16=[v for q in BLK for v in q])
scut(tSw, tB, *LEVC, 262, 545, 92, 96, SWP, cy=760)                                      # I vanish from the lever
scut(tB, tC, *ACC, 270, 540, 62, 66, SWP, cy=760)                                         # he vanishes from the trap door; I fall onto it
scut(tC, e, *AHC, 266, 560, 98, 104, SWP, cy=760)                                         # he is at my lever; his hand goes to the knob
fxg(tZo - 0.1, 'portal', 0.6); fxg(tSo - 0.1, 'portal', 0.5); fxg(tZi - 0.05, 'whoosh', 0.4); fxg(tZi + 0.45, 'thud', 0.8); fxg(tSi - 0.05, 'zap', 0.4); fxg(tRk + 0.3, 'chain', 0.4)
cards.append({'type': 'pill', 't0': round(tSw + 0.2, 2), 't1': round(e - 0.1, 2), 'y': 228, 'text': 'THE TEST', 'sub': 'MY LIFE IN HIS HAND', 'border': '#ff6a6a', 'color': '#ff6a6a'})

# ------------------------------------------------------------------ 8 · "One pull... and I'm soup." The hand trembles on the lever; the golem's eyes flare; he lets go
a, b = T[8] - 0.06, END(8) + 0.25
scut(a, b, *ACC, 270, 540, 70, 76, M(SWAP, azFear=0.5, azLookY=1, acFizz=0.6), cy=760)
tL = END(8) + 1.95; c = T[9] - 0.06                                                    # he lets go
scut(b, c, *LEVH, 262, 560, 120, 134, M(SWAP, lvShake=K((b, 0.4), (tL - 0.6, 1), (tL, 1), (tL + 0.1, 0)), lvGlow=K((b, 1), (tL, 1), (c, 0.5)), ahRk=K((tL, 1), (tL + 0.45, 0))), cy=760, shakes=[[0.0, 2]])
fxg(b, 'heartbeat', 0.8); fxg(b + 0.85, 'heartbeat', 0.9); fxg(b + 0.3, 'chain', 0.3); fxg(tL + 0.05, 'hush', 0.35)
capt(8, [("*ONE* PULL...", 2), ("AND I'M !SOUP!.", 3)], 'Z')

# ------------------------------------------------------------------ 9 · "Good. It was locked anyway." (the padlock) · 10 · "I know. I checked."
a, b = T[9] - 0.06, W(9, 2) - 0.06
scut(a, b, *ACC, 270, 540, 74, 76, M(SWAP, ahRk=0, azLookY=1), cy=760)
tLk = W(9, 3) - 0.05; c = T[10] - 0.06
scut(b, c, *LOCKC, 270, 500, 200, 212, M(SWAP, ahRk=0, lvLockG=K((tLk, 0), (tLk + 0.45, 1, 'linear'))), cy=760)
fxg(tLk, 'lockclick', 0.8); fxg(tLk + 0.05, 'chain', 0.5); fxg(tLk + 0.1, 'sparkle', 0.35)
capt(9, [("GOOD.", 1), ("IT WAS *LOCKED*", 3), ("ANYWAY.", 1)], 'Z')
d = END(10) + 0.25; tCk = W(10, 3) - 0.05
scut(c, d, *AHC, 266, 560, 104, 110, M(SWAP, ahRk=0, lvLockG=K((tCk, 0), (tCk + 0.45, 1, 'linear'))), cy=760)
fxg(tCk, 'lockclick', 0.4)
capt(10, [("I *KNOW*.", 2), ("I *CHECKED*.", 2)], 'ST')

# ------------------------------------------------------------------ back home (no words): I vanish from the trap door and come back to my place; One flies back to my shoulder
tB0 = d + 0.1; tBi = tB0 + 0.4; e = T[11] - 0.06
HOME = dict(zx=ZHOME[0], zy=ZHOME[1], zz=ZHOME[2], zf=1)
BACK = M(SWAP, HOME, azA=K((tB0, 1), (tB0 + 0.1, 0)), zpop=K((tBi, 0), (tBi + 0.15, 1)), crB=K((tBi, 0), (tBi + 0.1, 1)), bdSh=K((tBi + 0.1, 0), (tBi + 0.7, 1)), ahRk=0,
         blk16=[TRAP[0], TRAP[1], ZF, round(tB0 - 0.1, 2), ZHOME[0], ZHOME[1], HZF, round(tBi - 0.1, 2)])
scut(d, e, *ORBM, 270, 560, 70, 72, BACK, cy=760)
fxg(tB0 - 0.1, 'portal', 0.5); fxg(tBi - 0.05, 'zap', 0.35)

# ------------------------------------------------------------------ 11 · "Second build: a scrying orb. It sees anywhere." (BUILD #17)
a = T[11] - 0.06; tO = W(11, 2) - 0.05; tF = W(11, 4) - 0.03; b = W(11, 5) - 0.06
HOME2 = M(SWAP, HOME, azA=0, zpop=1, crB=1, bdSh=1, ahRk=0)
ORBS = dict(orA=K((tO, 0), (tO + 1.0, 1)), orGlow=K((tF, 0), (tF + 0.2, 1)), orFlash=K((tF, 0), (tF + 0.6, 1, 'linear')), orV=K((tF, 0), (b + 0.3, 0), (b + 0.6, 1)), zlook=0.5)
scut(a, b, *ORBM, 270, 560, 72, 78, M(HOME2, ORBS), cy=760, shakes=[[round(tO - a, 2), 2]])
cards.append({'type': 'pill', 't0': round(tF + 0.05, 2), 't1': round(b + 1.0, 2), 'y': 228, 'text': 'BUILD #17 · THE SCRYING ORB', 'sub': 'IDEA BY @CHANCEINPANTSS', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(tO, 'rumble', 0.6); fxg(tO + 0.4, 'sparkle', 0.4); fxg(tF, 'orb', 0.9); fxg(tF, 'impact', 0.5); flash(tF, 0.35)
TB17 = tF
tc = END(11) + 1.0                                                                      # the hidden clue (0.5 s, never explained): my gate from afar, white figures walking to it
c = T[12] - 0.06
VIS = M(HOME2, ORBS, orA=1, orGlow=1, orFlash=0, orV=K((b, 0.6), (b + 0.4, 1), (tc - 0.45, 1), (tc - 0.05, 2), (tc + 0.55, 2), (tc + 0.95, 3)), orClue=K((tc, 0), (tc + 0.05, 1), (tc + 0.45, 1), (tc + 0.5, 0)))
scut(b, c, *ORBC, 270, 470, 150, 160, VIS, cy=800)
fxg(b, 'whoosh', 0.35); fxg(tc, 'ghost', 0.15)
capt(11, [("SECOND *BUILD*:", 2), ("A *SCRYING ORB*.", 3), ("IT SEES *ANYWHERE*.", 3)])

# ------------------------------------------------------------------ 12 · the vote: where do I look first? · 13 · new here? follow
a = T[12] - 0.06
D = round(END(13) + 2.6, 2)
VOTE = M(HOME2, orA=1, orGlow=1, orV=K((a, 3), (a + 1.2, 3), (a + 1.6, 4)), zlook=0.5)          # 4 = mist: the orb waits for your answer
b = T[13] - 0.06
scut(a, b, *ORBC, 270, 490, 120, 112, VOTE, cy=800)
cards.append({'type': 'vote', 't0': round(W(12, 1) - 0.05, 2), 't1': round(b - 0.05, 2), 'y': 300, 'l1': 'THE ORB SEES ANYWHERE.', 'l2': '*WHERE DO I LOOK FIRST?*', 'pill': 'MOST LIKED COMMENT WINS'})
scut(b, D, *VERT, 270, 470, 34, 36, M(VOTE, orV=4), cy=760)
cards.append({'type': 'rules', 't0': round(T[13] - 0.05, 2), 't1': round(END(13) + 0.25, 2), 'y': 320, 'head': 'NEW HERE?', 'r1': '1 FOLLOWER = +1 XP', 's1': 'ZERO GROWS WITH EVERY FOLLOWER',
              'r2': 'TOP COMMENT = MY NEXT MOVE', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
cards.append({'type': 'endcard', 't0': round(END(13) + 0.3, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 16', 'pill': 'FOLLOW FOR DAY 17'})
fxg(W(12, 1) - 0.05, 'impact', 0.5); fxg(T[13] - 0.05, 'pop', 0.5); fxg(END(13) + 0.3, 'impact', 0.6)
capt(12, [("SO...", 1), ("WHERE DO I", 3), ("*LOOK FIRST*?", 2)])
capt(13, [("NEW HERE?", 2), ("*FOLLOW*.", 1), ("TOMORROW,", 1), ("*YOU* DECIDE.", 2)])
