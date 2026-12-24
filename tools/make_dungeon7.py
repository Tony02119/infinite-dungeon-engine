"""Infinite Dungeon · Day 7 — "The labyrinth", cut on the voice (9 ElevenLabs takes in episodes/dungeon7/voice, sped up 5%).
Votes of Day 6: Instagram @gedits710, "Add a magical armory so that the skeletons can have armor, that protects them against magic And swords that use dark magic
( something like poison or shadow )" (159 likes); TikTok ED (a hole emoji after the name), "Make a labyrinth room with a Minotaur so people get lost and get hunted
down with no escape" (5 likes). Followers: Instagram 24,068 (+133), TikTok 2,361 (+7): +140 XP, 973 -> 1,113: the bar of 1,000 is full (Tony, 29 Nov: the bar starts
again from 0 after the evolution, 113 / 2,000 on Day 8; the vote of Day 7 picks the form, HOBGOBLIN or GOBLIN SHAMAN, the most liked comment wins; Day 8 shows the
transformation, no build). Shares of Day 6 (Instagram): 103, so 3 + 103 = 106: one new skeleton, 6 / 100 towards the next. Legendary Hero: 93 days.
Night 7 (decided by Claude, logically): a battle mage and a knight. The lightning bounces off the anti-magic armor, the swords of poison and shadow finish the mage;
the knight runs into the labyrinth and the Minotaur hunts him down. 13 heroes in 7 nights, none came out. No monster dies. Hidden clue: a dragon carved long ago on the
back wall of the Minotaur's lair (0.55 s). The Minotaur is an adult (Tony's choice).
Without voice/words.json, the timings are made up from the text (a draft to check the shots).
"""
import json, math, os, sys
def M(*ds, **kw):
    o = {}
    for d_ in ds: o.update(d_)
    o.update(kw); return o

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'dungeon7'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from dg_path import U as PU, at as PAT
E23 = json.load(open(os.path.join(ROOT, 'episodes', 'day23', 'episode.json'))); ALL, DATA = E23['set'], E23['data']
NT = 9
SPOKEN = {
    1: "this is zero a goblin building his own dungeon and you decide what goes inside every day your top comments become part of the world and today you gave him a minotaur",
    2: "you voted on instagram gedits wanted a magical armory armor that blocks magic and swords of poison and shadow one hundred fifty nine of you agreed and on tiktok ed wanted a labyrinth where heroes get lost and hunted down",
    3: "so zero built the armory every skeleton got armor that magic can't touch and a new sword one drips with poison the other is made of pure shadow",
    4: "then zero dug the labyrinth wall after wall one way in no way out and in the middle something woke up the minotaur",
    5: "and the community showed up one hundred forty of you joined and zero's bar is full one thousand xp plus your one hundred three shares raised one more skeleton",
    6: "at midnight two heroes came a battle mage and a knight the mage threw lightning at the skeletons it bounced right off the swords did the rest",
    7: "the knight ran straight into the labyrinth left right left again then he heard the hooves",
    8: "seven nights thirteen heroes not a single one made it out ninety three days until the legendary hero",
    9: "and now zero is ready to evolve hobgoblin or goblin shaman you choose comment your pick the most liked comment wins and tomorrow zero transforms",
}
PAUSE = {1: {2: 0.35, 8: 0.3, 14: 0.45, 24: 0.4, 26: 0.5}, 2: {1: 0.4, 8: 0.15, 18: 0.4, 25: 0.4, 32: 0.35}, 3: {4: 0.4, 12: 0.4, 16: 0.4, 20: 0.35}, 4: {4: 0.4, 7: 0.35, 10: 0.45, 13: 0.5, 17: 0.4, 20: 0.6},
         5: {4: 0.35, 10: 0.2, 15: 0.3, 18: 0.4}, 6: {1: 0.2, 4: 0.35, 7: 0.45, 10: 0.4, 17: 0.5, 21: 0.4}, 7: {2: 0.4, 6: 0.5, 7: 0.55, 8: 0.55, 10: 0.6}, 8: {1: 0.35, 3: 0.35, 10: 0.5}, 9: {1: 0.4, 6: 0.4, 7: 0.45, 10: 0.4, 12: 0.4, 15: 0.3, 20: 0.4}}
VD = os.path.join(EP, 'voice'); SYNTH = not os.path.exists(os.path.join(VD, 'words.json'))
if SYNTH:                                                                          # a draft: about 2.6 words a second, pauses where the text breaks
    WD, PH = {}, {}
    for k, s in SPOKEN.items():
        t, out = 0.05, []
        for i, w in enumerate(s.split()):
            d = 0.2 + 0.035 * len(w); out.append([w, round(t, 3), round(t + d, 3)]); t += d + 0.05 + PAUSE[k].get(i, 0.0)
        WD[k] = out; PH[k] = {'dur': round(t + 0.1, 3)}
else:
    PH = {int(k): v for k, v in json.load(open(os.path.join(VD, 'phrases.json'))).items()}
    WD = {int(k): v for k, v in json.load(open(os.path.join(VD, 'words.json'))).items()}
GAP = {k: 0.26 for k in range(1, NT + 1)}; GAP.update({1: 0.3, 2: 0.3, 4: 1.3, 5: 0.3, 6: 0.3, 7: 4.6, 8: 0.4, 9: 0.0})
VGAIN = {}
SKIP = set()
start, t = {}, 0.15
for k in range(1, NT + 1):
    if k in SKIP: continue
    start[k] = round(t, 3); t += PH[k]['dur'] + GAP[k]
W = lambda k, i: round(start[k] + WD[k][i][1], 3)
WE = lambda k, i: round(start[k] + WD[k][i][2], 3)
VOICE_END = start[NT] + PH[NT]['dur']; D = round(VOICE_END + 2.0, 2)
PI = math.pi

# ------------------------------------------------------------------ captions: (text, number of spoken words)
CAPS = {
    1: [("THIS IS *ZERO*.", 3), ("A *GOBLIN*", 2), ("BUILDING HIS\nOWN *DUNGEON*...", 4), ("AND *YOU* DECIDE", 3), ("WHAT GOES *INSIDE*!", 3), ("EVERY DAY,", 2), ("YOUR TOP COMMENTS", 3), ("BECOME PART\nOF THE WORLD.", 5), ("AND TODAY...", 2), ("YOU GAVE HIM", 3), ("A !MINOTAUR!.", 2)],
    2: [("YOU *VOTED*.", 2), ("ON *INSTAGRAM*,", 2), ("GEDITS WANTED", 2), ("A MAGICAL\n*ARMORY*:", 3), ("ARMOR THAT\n*BLOCKS MAGIC*,", 4), ("AND SWORDS OF", 3), ("!POISON!\nAND !SHADOW!.", 3), ("*159* OF YOU", 6), ("AGREED.", 1), ("AND ON *TIKTOK*,", 3), ("ED WANTED", 2), ("A *LABYRINTH*...", 2), ("WHERE HEROES\nGET *LOST*,", 4), ("AND !HUNTED DOWN!.", 3)],
    3: [("SO ZERO BUILT\nTHE *ARMORY*.", 5), ("EVERY *SKELETON*", 2), ("GOT ARMOR", 2), ("THAT MAGIC\n*CAN'T TOUCH*...", 4), ("AND A NEW *SWORD*.", 4), ("ONE DRIPS\nWITH !POISON!.", 4), ("THE OTHER\nIS MADE", 4), ("OF PURE !SHADOW!.", 3)],
    4: [("THEN ZERO DUG\nTHE *LABYRINTH*.", 5), ("WALL\nAFTER WALL.", 3), ("ONE WAY *IN*...", 3), ("!NO WAY OUT!.", 3), ("AND IN\nTHE MIDDLE...", 4), ("SOMETHING\n!WOKE UP!.", 3), ("THE !MINOTAUR!.", 2)],
    5: [("AND THE COMMUNITY\n*SHOWED UP*!", 5), ("*140* OF YOU\nJOINED,", 6), ("AND ZERO'S BAR\nIS *FULL*.", 5), ("*1,000 XP*!", 3), ("PLUS, YOUR\n*103 SHARES*", 6), ("RAISED ONE\nMORE *SKELETON*.", 4)],
    6: [("AT !MIDNIGHT!,", 2), ("TWO HEROES\nCAME.", 3), ("A *BATTLE MAGE*...", 3), ("AND A *KNIGHT*.", 3), ("THE MAGE THREW\n!LIGHTNING!", 4), ("AT THE\n*SKELETONS*.", 3), ("IT *BOUNCED*\nRIGHT OFF.", 4), ("THE SWORDS\nDID THE *REST*.", 5)],
    7: [("THE KNIGHT *RAN*.", 3), ("STRAIGHT INTO\nTHE *LABYRINTH*.", 4), ("LEFT...", 1), ("RIGHT...", 1), ("LEFT AGAIN...", 2), ("THEN HE HEARD", 3), ("THE !HOOVES!.", 2)],
    8: [("SEVEN NIGHTS.", 2), ("*13 HEROES*.", 2), ("NOT A\nSINGLE ONE", 4), ("MADE IT !OUT!.", 3), ("*93 DAYS*", 3), ("UNTIL THE\n!LEGENDARY HERO!.", 4)],
    9: [("AND NOW...", 2), ("ZERO IS READY\nTO *EVOLVE*!", 5), ("*HOBGOBLIN*...", 1), ("OR\n*GOBLIN SHAMAN*?", 3), ("*YOU* CHOOSE!", 2), ("COMMENT\nYOUR *PICK*.", 3), ("THE MOST LIKED\nCOMMENT *WINS*...", 5), ("AND TOMORROW...", 2), ("ZERO\n*TRANSFORMS*!", 2)],
}
caps = []
for k in range(1, NT + 1):
    if k in SKIP: continue
    assert sum(n for _, n in CAPS[k]) == len(WD[k]), (k, sum(n for _, n in CAPS[k]), len(WD[k]))
    idx = 0
    for j, (txt, n) in enumerate(CAPS[k]):
        t0 = W(k, idx) - 0.04
        t1 = W(k, idx + n) - 0.04 if j + 1 < len(CAPS[k]) else min(start[min(x for x in start if x > k)] - 0.04 if k < NT else D - 1.45, WE(k, idx + n - 1) + 0.6)
        caps.append({'t0': round(t0, 2), 't1': round(t1, 2), 'text': txt}); idx += n

# ------------------------------------------------------------------ helpers (as Day 6)
C30, S30 = 0.8660254, 0.5
cuts, cards, sfx, flashes = [], [], [], []
def A(X, Y, Z, sx, sy, IS):
    p, q = (sx - 270) / (C30 * IS), (sy - 480) / (S30 * IS); return [round(X - Z - (p + q) / 2, 3), round(Y - Z - (q - p) / 2, 3)]
def K3(*ks): return [[round(t_, 3), p_[0], p_[1], z_] + ([e_] if e_ else []) for t_, p_, z_, e_ in ks]
def cut(t0, cam, **kw): cuts.append((round(t0, 3), cam, kw))
def cam(x, y, z0, z1): return {'x': x, 'y': y, 'z0': z0, 'z1': z1}
def g(t0, t1, v0, v1, ease='linear'): return ('ramp', t0, t1, v0, v1, ease)
def K(*pairs): return ('keys', [list(p) for p in pairs])
def fx(t0, name): sfx.append([round(max(0, t0), 2), name])
def flash(t0, a=0.85): flashes.append([round(t0, 2), a])
DGB = dict(dg=1, dgAmb=1, dgTorch=1, dgTorchS=1, dgHeart=1, dgVeins=1, dgZB=-100, sk=1, skHide=1, dgShield=1, tilt23=1.0)
def dcut(t0, keys, st=None, cy=600, hud=True, **kw):
    cut(t0, keys, night=0, noHud=not hud, logz=True, px=True, drift=kw.pop('drift', 2.0), push=kw.pop('push', 0.0), set=dict(DGB, **(st or {})), cy=cy, **kw)
def scut(t0, t1, X, Y, Z, sx, sy, z0, z1, st=None, ease='sine', end=None, **kw):
    e = end or (X, Y, Z, sx, sy); dcut(t0, K3((0, A(X, Y, Z, sx, sy, z0), z0, None), (t1 - t0, A(e[0], e[1], e[2], e[3], e[4], z1), z1, ease)), st, **kw)
LZ, ZF, VZ = -61.0, -65.5, -83.0
def PZ(u, dz=0.0): p_ = PAT(u); return (p_[0], p_[1], p_[2] + dz)
PLAT = [{'text': 'INSTAGRAM', 'col': '#ff7ac0'}, {'text': 'TIKTOK', 'col': '#5ef2ff'}]
C5, C3, C2, C1, END, CAVEU = PU(5, 45), PU(3, 45), PU(2, 45), PU(1, 45), PU('end'), PU('cave')
MOON = [0.60, 0.68, 0.98]
def bounce(*ts): return K(*[(ts[0] - 1.0, 1)] + [kk for T_ in ts for kk in ((T_, 1), (T_ + 0.05, 0.92), (T_ + 0.3, 1.08, 'back'), (T_ + 0.6, 1, 'sine'))])
def lab(x, y, z, text, sub, t0, col, dx=0, dy=-60, size=30, subSize=9): return {'x': x, 'y': y, 'z': z, 'text': text, 'sub': sub, 'subSize': subSize, 't0': round(t0 - 0.03, 2), 'dx': dx, 'dy': dy, 'size': size, 'col': col}

# ------------------------------------------------------------------ the state at the end of Day 6
FULL = dict(dgDoor=1, dgStair=1, dgVault=1, dgVGold=1, dgVTop=1, dgGold=0, dgEngr=0.5, dgCoin1=1, dgPit=1, slN=3, pitJunk=1, pitBones=0, dgArrow=1, peye=1)
NU = C3 + 6.0; SP = list(PAT(NU)); NEC = dict(nu=NU, ndir=-1)
KSH = list(PAT(END - 1.3)); URN = [-15.95, -2.6, VZ]
GZ = (-6.3, -2.9, LZ); GDOOR = dict(gx=GZ[0], gy=GZ[1], gz=GZ[2])
D1 = [-6.75, -2.2, LZ]; HAMF = [-6.65, -2.45, LZ]
EG = [-8.4, -9.6, 0.0]; KTOP = dict(kx=EG[0], ky=EG[1], kz=round(EG[2] + 1.55, 3))
B6 = M(FULL, NEC, sumP=SP, sumDraw=1, kshP=KSH, urnP=URN, urnEmpty=1, gcP=[-6.6, -6.4, 0.0], gcDraw=1, gcA=0.5,
       w1x=D1[0] - 1.2, w1y=D1[1] + 1.2, w1z=LZ, wDown1=1, w2x=-6.0, w2y=-3.85, w2z=LZ, wDown2=1, hamP=HAMF, hamA=1,
       egP=EG, egCrater=1, egTilt=0.12, egSmoke=0.15, egGlow=0.9, egHalo=0.6, egCrack=0.5, egEye=0, kS=1.2, kSleep=1, kExc=0, kFly=0, **KTOP)
HZF = round(-39.18 - 9.4, 2)                                                       # Tony, 30 Nov: a big square maze (10 x 10) and the Heart in its own chamber after it, under the maze
HC = [-49.6, -3.3]; HZ = HZF + 3.7
HMV = dict(hMoved=1, hP=[HC[0], HC[1], round(HZ, 2)], dgVeins=0, tnWall=1, tnWU=144.5, dgX0=-67)   # the tunnel is walled just after the door of the labyrinth; the block grows to the left
EGL = [-45.9, -1.6, HZF]
EGG7 = dict(egP=EGL, egNest=1, egCrater=0, egSmoke=0, egTilt=0.05, egGlow=0.9, egHalo=0.4, egCrack=0.5, egEye=0, kx=EGL[0], ky=EGL[1], kz=round(EGL[2] + 1.55, 3), kS=1.2, kSleep=1, kExc=0, kFly=0)
GL = [-53.3, -2.3]; GIN7 = dict(gx=GL[0], gy=GL[1], gz=HZF, gf=1, gAwake=1, gCarve=1, gUp=2)       # Ginger guards the foot of the stairs, next to the Heart
GIN = M(B6, HMV, EGG7, GIN7)
PRE = dict(egA=0, gA=0, kA=0)                                                      # before the labyrinth is dug: the egg, Ginger and Kars are not there yet
PU7 = 117.0; PG = 1.1
PAT6 = dict(pu=PU7, pN=6, pGap=PG, pdir=-1, pwalk=0, prise=1)                       # the patrol (6 skeletons) waits at the left end of coil 3, near the new armory
ARM = dict(arB=1, parm=1, pswk=3, pgear=1)
ZA, ZLB = -28.47, -39.18                                                           # floors of the armory and the labyrinth (left ends of coils 3 and 2)
def cell(cx, cy): return [round(-63.45 + 2.4 * cx, 2), round(-22.95 + 2.4 * cy, 2)]
LABB = dict(lbB=1, lbT=1)
LAIRC = [-52.3, -12.1]                                                              # the lair, in the middle of the labyrinth (cells 4..5, 4..5)
MN0 = dict(mnP=LAIRC + [ZLB], mnf=1, mnRise=0, mnEye=0, mnSteam=0.4)               # the Minotaur asleep in his lair
ZH = dict(zx=-47.6, zy=-0.9, zz=HZF, zf=-1)                                         # Zero, next to the Heart
ZL = dict(zx=-5.75, zy=-4.5, zz=LZ, zf=-1)
ROOMC = lambda IS, sy=560: A(-5.95, -3.2, -59.8, 270, sy, IS)
H0X, H0Y = -9.5, -4.6; HEAP0 = 3.0
ZHEAP = dict(zx=H0X, zy=H0Y, zz=VZ + HEAP0); ZHH = (H0X, H0Y, VZ + HEAP0 + 0.88)
MIDW = A(-6.0, -6.0, -69.0, 270, 470, 12.5)
ARC = (-16.8, -1.3, ZA + 2.0)                                                       # the armory
FGT = (-4.9, -2.6, -30.2)                                                           # the fight, coil 3 (mage, knight, the patrol)
LABC = (-50.5, -9.5, ZLB - 1.5)                                                     # the whole labyrinth, the chamber of the Heart under it
LAIR = (LAIRC[0], LAIRC[1], ZLB + 1.8)
HEARTV = (HC[0] - 0.6, HC[1] + 1.2, HZF + 2.0)                                       # the Heart, the egg, Ginger and Zero in one frame
SKP = [PZ(PU7 + i * PG) for i in range(7)]                                          # where the skeletons stand
BM_U, BK_U = PU7 - 3.4, PU7 - 4.3                                                   # where the mage and the knight stop

# ================================================================== take 1 · THIS IS ZERO. A GOBLIN BUILDING HIS OWN DUNGEON... AND YOU DECIDE WHAT GOES INSIDE! EVERY DAY, YOUR TOP COMMENTS BECOME PART OF THE WORLD. AND TODAY... YOU GAVE HIM A MINOTAUR.
t1b = W(1, 3) - 0.08; t1c = W(1, 9) - 0.08; t1d = W(1, 15) - 0.08; t1e = W(1, 18) - 0.08; t1f = W(1, 21) - 0.08; t1g = W(1, 25) - 0.08; t1h = W(1, 31) - 0.1
dcut(0.0, K3((0, A(*ZHH, 270, 590, 92), 92, None), (t1b, A(*ZHH, 270, 590, 104), 104, 'sine')), M(GIN, PRE, PAT6, ZHEAP, zf=1, zmouth=K((0, 2), (W(1, 2) - 0.1, 2)), zears=1, zglow=1, zwig=1, zpop=bounce(W(1, 2)), zpick=1, zsw=0, tilt23=0.4,
     dgLab=[{'x': ZHH[0], 'y': ZHH[1], 'z': ZHH[2] + 0.4, 'text': 'ZERO', 'sub': 'THE GOBLIN', 't0': round(W(1, 2) - 0.03, 2), 'dx': 92, 'dy': -40, 'size': 40, 'col': '#8fd45a'}]), cy=830, hud=False)
cards.append({'type': 'pill', 't0': 0.05, 't1': round(t1c - 0.1, 2), 'y': 215, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 7', 'border': '#ffd43b', 'color': '#ffd43b'})
fx(0.0, 'impact'); fx(0.0, 'coins'); fx(W(1, 2), 'pop')
dcut(t1b, K3((0, A(*ZHH, 270, 590, 104), 104, None), (t1c - t1b, MIDW, 12.5, 'inout')), M(GIN, PRE, PAT6, ZHEAP, zf=1, zmouth=2, zears=0.9, zpick=1, tilt23=g(t1b, t1c, 0.4, 1.6)), cy=780, hud=False, wide=True)
fx(t1b, 'whoosh'); fx(t1b + 0.3, 'wind')
dcut(t1c, K3((0, MIDW, 12.5, None), (t1d - t1c, A(-6.0, -6.0, -69.0, 270, 470, 13.5), 13.5, 'sine')), M(GIN, PRE, PAT6, ZHEAP, dgGhost=g(t1c, t1c + 0.6, 0, 2), dgQ=1, dgGmax=2, dgOrd=0, dgGLab=PLAT, tilt23=1.6), cy=790, hud=False)
fx(t1c, 'whoosh'); fx(t1c + 0.2, 'pops')
scut(t1d, t1e, *HEARTV, 270, 600, 54, 62, M(GIN, ARM, PAT6, LABB, MN0, ZH, gf=1, gSmile=1, zmouth=2, zears=1, tilt23=0.6, dgLab=[lab(GL[0], GL[1], HZF + 2.9, 'GINGER', 'IDEA BY @THAT_ONE_GINGER__ · INSTAGRAM', W(1, 15), '#f2913f', size=34, dx=40)]), cy=860, hud=False)
fx(t1d, 'whoosh'); fx(W(1, 15), 'impact'); fx(W(1, 15) + 0.05, 'pop'); flash(W(1, 15), 0.2)
NP = PZ(NU, 1.0)
scut(t1e, t1f, *NP, 270, 540, 66, 74, M(GIN, PRE, PAT6, nCast=1, nWisp=1, tilt23=0.8, dgLab=[lab(NP[0], NP[1], NP[2] + 1.3, 'THE NECROMANCER', 'IDEA BY @AXEV03 · INSTAGRAM', W(1, 18), '#8fd45a')]), cy=820, hud=False)
fx(t1e, 'whoosh'); fx(W(1, 18), 'zap'); fx(W(1, 18) + 0.05, 'pop')
EGM = (EGL[0] + 0.4, EGL[1] - 0.4, HZF + 1.4)
scut(t1f, t1g, *EGM, 270, 600, 62, 70, M(GIN, ARM, PAT6, LABB, MN0, ZH, kSleep=0, kExc=0.4, egEye=0.6, tilt23=0.5, dgLab=[lab(EGL[0], EGL[1], HZF + 2.4, "THE DRAGON KING'S EGG", 'IDEA BY @FORDDENBOW · INSTAGRAM', W(1, 21), '#ff8a4a', size=28, dx=60)]), cy=860, hud=False)
fx(t1f, 'whoosh'); fx(W(1, 21), 'pop'); fx(W(1, 21) + 0.1, 'fire')
LAB1 = M(GIN, ARM, PAT6, LABB, dgTorch=1)
scut(t1g, t1h, *LABC, 270, 580, 13.5, 14.5, M(LAB1, MN0, mnEye=K((t1g, 0), (W(1, 27), 0), (W(1, 28), 1)), lbRed=K((t1g, 0), (W(1, 28), 0), (t1h, 0.6)), tilt23=1.0), cy=800, hud=False, wide=True)
fx(t1g, 'whoosh'); fx(W(1, 27), 'snort'); fx(W(1, 29), 'hoof')
MR = (LAIRC[0], LAIRC[1], ZLB + 2.4)
SPEC0 = t1h + 0.1
dcut(t1h, K3((0, A(*MR, 270, 520, 70), 70, None), (start[2] - 0.06 - t1h, A(*MR, 270, 520, 80), 80, 'out')), M(LAB1, MN0, mnRise=K((t1h, 0.2), (t1h + 0.35, 1, 'back')), mnEye=1, mnRoar=K((t1h, 0), (t1h + 0.3, 1, 'out')), mnSteam=1, mnSwing=0.3, lbRed=1, dgLk=0.8, tilt23=0.8), cy=860, hud=False, shakes=[[0.35, 10]])
fx(t1h, 'bellow'); fx(t1h + 0.05, 'impact'); flash(t1h + 0.05, 0.4)
cards.append({'type': 'pill', 't0': round(t1h + 0.15, 2), 't1': round(start[2] - 0.1, 2), 'y': 215, 'text': 'THE MINOTAUR', 'sub': 'NEW MONSTER', 'border': '#ff4a3a', 'color': '#ff6a4a'})

# ================================================================== take 2 · YOU VOTED. ON INSTAGRAM, GEDITS WANTED A MAGICAL ARMORY: ARMOR THAT BLOCKS MAGIC, AND SWORDS OF POISON AND SHADOW. 159 OF YOU AGREED. AND ON TIKTOK, ED WANTED A LABYRINTH... WHERE HEROES GET LOST, AND HUNTED DOWN.
a = start[2] - 0.06; b = W(2, 26) - 0.08; f2 = start[3] - 0.06
SK0 = SKP[1]
scut(a, b, -16.4, -1.4, ZA + 2.2, 270, 660, 44, 50, M(GIN, PRE, PAT6, arGhost=K((a, 0), (a + 0.3, 0), (a + 1.0, 0.75), (W(2, 7) - 0.1, 0.75), (W(2, 8) + 0.2, 1)), tilt23=0.6), cy=860, hud=False)
cards.append({'type': 'mlc', 't0': round(a + 0.1, 2), 't1': round(W(2, 2) - 0.1, 2), 'y': 230, 'text': 'A MAGICAL ARMORY', 'head': 'MOST LIKED ON INSTAGRAM'})
cards.append({'type': 'comment', 't0': round(W(2, 2) - 0.08, 2), 't1': round(b - 0.12, 2), 'y': 228, 'user': 'gedits710', 'text': 'Add a magical armory so that the skeletons can have armor, that protects them against magic And swords that use dark magic ( something like poison or shadow )', 'likes': 159, 'plat': 'INSTAGRAM', 'platCol': '#ff7ac0'})
fx(a + 0.3, 'pop'); fx(W(2, 2), 'pop'); fx(W(2, 16), 'shing'); fx(W(2, 22), 'chime')
DOOR = (-17.0, -1.3, ZLB + 1.4)
scut(b, f2, -52.0, -11.0, ZLB + 0.5, 270, 560, 12.5, 13.5, M(GIN, PRE, PAT6, ARM, lbGhost=K((b, 0), (b + 0.3, 0), (b + 1.0, 0.75), (W(2, 32) - 0.1, 0.75), (W(2, 33) + 0.3, 1)), tilt23=0.8), cy=860, hud=False)
cards.append({'type': 'comment', 't0': round(b - 0.02, 2), 't1': round(f2 - 0.12, 2), 'y': 228, 'user': 'ED', 'text': 'Make a labyrinth room with a Minotaur so people get lost and get hunted down with no escape 👀', 'likes': 5, 'plat': 'TIKTOK', 'platCol': '#5ef2ff'})
fx(b, 'pop'); fx(W(2, 32), 'drip'); fx(W(2, 38), 'growl_low')

# ================================================================== take 3 · SO ZERO BUILT THE ARMORY. EVERY SKELETON GOT ARMOR THAT MAGIC CAN'T TOUCH... AND A NEW SWORD. ONE DRIPS WITH POISON. THE OTHER IS MADE OF PURE SHADOW.
a = start[3] - 0.06; b = W(3, 5) - 0.08; c = W(3, 17) - 0.08; d = W(3, 21) - 0.08; f3 = start[4] - 0.06
AB0, AB1 = a + 0.15, b - 0.15
ZAR = dict(zx=-16.0, zy=-0.85, zz=ZA, zf=-1)
scut(a, b, *ARC, 270, 520, 38, 44, M(GIN, PRE, PAT6, ZAR, arB=g(AB0, AB1, 0.0, 1.0), arGlow=K((a, 0), (AB1, 0), (AB1 + 0.3, 1), (b + 0.6, 0.4)), zpick=1, zsw=K((a, 0), (b, 6)), zmouth=2, zears=1, tilt23=0.6,
     dgLab=[lab(ARC[0], ARC[1], ARC[2] + 2.6, 'THE MAGICAL ARMORY', 'IDEA BY @GEDITS710 · INSTAGRAM', W(3, 4), '#8ad8ff', dy=-50)]), cy=840)
for k_ in range(5): fx(a + 0.2 + k_ * (AB1 - a) / 5, 'anvil' if k_ % 2 == 0 else 'stone')
fx(AB1, 'chime'); fx(AB1 + 0.05, 'ward'); flash(AB1, 0.25)
GR0 = W(3, 6) - 0.05
dcut(b, K3((0, A(*FGT, 270, 560, 50), 50, None), (c - b, A(*FGT, 270, 560, 56), 56, 'sine')), M(GIN, PRE, PAT6, arB=1, parm=1, pswk=3, pgear=g(GR0, GR0 + 1.6, 0, 1), pgStag=0.12, arGlow=K((b, 0.4), (GR0, 0.4), (GR0 + 1.6, 1), (c, 0.6)), tilt23=0.8), cy=860)
for k_ in range(6): fx(GR0 + 0.05 + k_ * 0.19, 'ward' if k_ in (0, 5) else 'pop')
SPZ, SSH = SKP[0], SKP[1]
scut(c, d, SPZ[0], SPZ[1], SPZ[2] + 1.1, 270, 560, 86, 96, M(GIN, PRE, PAT6, ARM, arGlow=0.6, padv=0.2, tilt23=0.4), cy=860)
fx(c, 'whoosh'); fx(W(3, 18), 'drip'); fx(W(3, 20), 'drip')
scut(d, f3, SSH[0], SSH[1], SSH[2] + 1.1, 270, 560, 86, 96, M(GIN, PRE, PAT6, ARM, arGlow=0.6, padv=0.2, tilt23=0.4), cy=860)
fx(d, 'whoosh'); fx(W(3, 26), 'slash')

# ================================================================== take 4 · THEN ZERO DUG THE LABYRINTH. WALL AFTER WALL. ONE WAY IN... NO WAY OUT. AND IN THE MIDDLE... SOMETHING WOKE UP. THE MINOTAUR.
a = start[4] - 0.06; b = W(4, 14) - 0.08; c = W(4, 21) - 0.1; f4 = start[5] - 0.06
LB0, LB1 = a + 0.1, W(4, 9) - 0.1
ZLAB = dict(zx=K((a, -36.5), (LB0 + 0.9, -40.2)), zy=-1.3, zz=ZLB, zf=-1)
ENT = (-41.0, -1.4, ZLB + 1.0)
dcut(a, K3((0, A(*LABC, 270, 520, 12.5), 12.5, None), (W(4, 8) - a, A(*LABC, 270, 520, 13.5), 13.5, 'sine'), (W(4, 10) - a, A(*ENT, 270, 560, 30), 30, 'inout'), (W(4, 12) - a, A(*HEARTV, 270, 600, 36), 36, 'inout'), (b - a, A(*HEARTV, 270, 600, 40), 40, 'sine')), M(GIN, PAT6, ARM, MN0, ZLAB, mnA=K((a, 0), (LB1 + 0.5, 0), (LB1 + 1.2, 1)), hDz=K((a, 9), (W(4, 12) - 0.3, 9), (W(4, 13) + 0.3, 0, 'out')), egA=K((a, 0), (W(4, 13), 0), (W(4, 13) + 0.4, 1)), kA=K((a, 0), (W(4, 13), 0), (W(4, 13) + 0.4, 1)), gA=K((a, 0), (W(4, 13) + 0.1, 0), (W(4, 13) + 0.5, 1)), lbB=K((a, 0.12), (W(4, 2), 0.3, 'out'), (LB1, 0.9), (LB1 + 0.6, 1)), lbT=1, zpick=1, zsw=K((a, 0), (W(4, 5), 5)), zrun=K((a, 0.6), (LB0 + 0.9, 0)), tilt23=0.9,
     dgLab=[lab(-46.5, -4.0, ZLB + 3.0, 'THE LABYRINTH', 'IDEA BY ED · TIKTOK', W(4, 4), '#5ef2ff', dy=-40)]), cy=860, wide=True)
cards.append({'type': 'pill', 't0': round(W(4, 12) - 0.05, 2), 't1': round(b - 0.1, 2), 'y': 250, 'text': 'THE HEART', 'sub': 'AFTER THE LABYRINTH', 'border': '#ff4a5a', 'color': '#ff6a78'})
fx(a, 'whoosh'); fx(LB0, 'stone'); fx(W(4, 3), 'impact'); fx(W(4, 6), 'stone'); fx(W(4, 8), 'stone'); fx(LB1 + 0.3, 'ignite'); fx(W(4, 12), 'riser'); fx(W(4, 13) + 0.25, 'impact'); fx(W(4, 13) + 0.3, 'heart'); flash(W(4, 13) + 0.25, 0.3)
dcut(b, K3((0, A(*LAIR, 270, 560, 44), 44, None), (c - b, A(*LAIR, 270, 560, 54), 54, 'sine')), M(GIN, PAT6, ARM, LABB, MN0, mnEye=K((b, 0), (W(4, 19), 0), (W(4, 19) + 0.3, 1)), mnSteam=K((b, 0.3), (W(4, 20), 1)), lbRed=K((b, 0), (W(4, 19), 0.5)), dgLk=0.8, tilt23=0.8), cy=860)
fx(b, 'hush'); fx(W(4, 19), 'snort'); fx(W(4, 20), 'growl_low')
MR2 = (LAIRC[0], LAIRC[1], ZLB + 2.2)
dcut(c, K3((0, A(*MR2, 270, 560, 62), 62, None), (f4 - c, A(*MR2, 270, 560, 72), 72, 'out')), M(GIN, PAT6, ARM, LABB, MN0, mnRise=K((c, 0), (c + 0.5, 1, 'back')), mnEye=1, mnSteam=1, mnRoar=K((c, 0), (W(4, 22), 0), (W(4, 22) + 0.3, 1, 'out'), (f4 - 0.2, 0.4)), lbRed=1, dgLk=0.85, tilt23=0.8,
     dgLab=[lab(MR2[0], MR2[1], ZLB + 4.4, 'THE MINOTAUR', 'IDEA BY ED · TIKTOK', W(4, 22), '#ff5a4a', dy=-50, size=34)]), cy=880, shakes=[[round(W(4, 22) + 0.1 - c, 2), 12]])
fx(c, 'stone'); fx(c + 0.3, 'hoof'); fx(W(4, 22), 'bellow'); flash(W(4, 22) + 0.05, 0.3)
SPEC1 = W(4, 22)

# ================================================================== take 5 · AND THE COMMUNITY SHOWED UP! 140 OF YOU JOINED, AND ZERO'S BAR IS FULL. 1,000 XP! PLUS, YOUR 103 SHARES RAISED ONE MORE SKELETON.
a = start[5] - 0.06; b = W(5, 19) - 0.08; f5 = start[6] - 0.06
GHZ = (GZ[0] + 0.3, GZ[1] - 0.8, LZ + 1.4)
AFTER4 = M(GIN, PAT6, ARM, LABB, MN0, mnRise=1, mnEye=1, mnSteam=1)
scut(a, b, ZH['zx'] - 0.9, ZH['zy'] - 0.5, HZF + 1.4, 270, 640, 60, 66, M(AFTER4, ZH, zmouth=2, zears=1, zglow=1, zwig=1, zAura=K((a, 0), (W(5, 12), 0), (W(5, 15) + 0.3, 1)), zpop=bounce(W(5, 15)), tilt23=0.6, dgLab=[{'x': ZH['zx'], 'y': ZH['zy'], 'z': HZF + 1.4, 'text': '+140 XP', 't0': round(W(5, 9), 2), 'dx': 70, 'dy': -70, 'size': 40, 'col': '#8fd45a'}]), cy=860)
cards.append({'type': 'count', 't0': round(W(5, 5) - 0.05, 2), 't1': round(W(5, 11) + 0.4, 2), 'y': 260, 'n': 140, 'from': 0, 'dur': 1.0, 'sub': 'NEW FOLLOWERS', 'color': '#8fd45a'})
cards.append({'type': 'evo', 't0': round(W(5, 11) + 0.45, 2), 't1': round(b - 0.1, 2), 'y': 280, 'head': 'ZERO · GOBLIN', 'sub': 'EVERY 1,000 NEW FOLLOWERS', 'stamp': 'BAR FULL!', 'at1': round(W(5, 15) - W(5, 11) - 0.45, 2), 'count': '1,000 / 1,000 XP', 'frac': 1.0})
fx(W(5, 5), 'pops'); fx(W(5, 11), 'chime'); fx(W(5, 15), 'evolve'); fx(W(5, 15) + 0.05, 'impact'); flash(W(5, 15), 0.35)
P7 = SKP[6]
SKR = W(5, 26) - 0.1
scut(b, f5, P7[0], P7[1], P7[2] + 1.0, 270, 640, 62, 70, M(AFTER4, PAT6, pN=7, prise=K((b, 0), (SKR, 0), (SKR + 1.1, 1, 'out'))), cy=860)
cards.append({'type': 'count', 't0': round(W(5, 21) - 0.05, 2), 't1': round(SKR + 0.4, 2), 'y': 260, 'n': 103, 'from': 0, 'dur': 0.9, 'sub': 'SHARES OF DAY 6', 'color': '#ffd43b'})
cards.append({'type': 'evo', 't0': round(SKR + 0.5, 2), 't1': round(f5 - 0.1, 2), 'y': 280, 'head': 'NEXT SKELETON', 'sub': '94 SHARES TO GO', 'count': '6 / 100 SHARES', 'frac': 0.06})
fx(W(5, 21), 'pops'); fx(SKR, 'bones'); fx(SKR + 0.6, 'ward'); fx(SKR + 0.9, 'pop')

# ================================================================== take 6 · AT MIDNIGHT, TWO HEROES CAME. A BATTLE MAGE... AND A KNIGHT. THE MAGE THREW LIGHTNING AT THE SKELETONS. IT BOUNCED RIGHT OFF. THE SWORDS DID THE REST.
a = start[6] - 0.06; b = W(6, 5) - 0.08; c = W(6, 11) - 0.08; f6 = start[7] - 0.06
NIGHT = M(AFTER4, PAT6, pN=7, dgTorch=0.9, kSleep=1)
CV = (-11.2, -11.2, 0.8)
scut(a, b, *CV, 270, 560, 30, 34, M(NIGHT, bmU=K((a, CAVEU - 9), (b, CAVEU - 2.5)), bkU=K((a, CAVEU - 10.3), (b, CAVEU - 3.8)), bmRun=0.3, tilt23=1.0), cy=820)
fx(a, 'wind'); fx(a + 0.2, 'bell'); fx(W(6, 3), 'steps')
BMP, BKP = PZ(BM_U, 1.0), PZ(BK_U, 1.0)
MG = dict(bmU=BM_U, bkU=BK_U, bkdir=1)
BOLT = W(6, 14) - 0.05; HITB = BOLT + 0.28; RIC = W(6, 19) - 0.1; S1 = W(6, 23) - 0.05; S2 = W(6, 25) - 0.05
T0 = SKP[0]; BT = [round(T0[0], 2), round(T0[1], 2), round(T0[2] + 1.0, 2)]; MGC = [round(BMP[0], 2), round(BMP[1], 2), round(BMP[2] + 0.2, 2)]
FIGHT = M(NIGHT, ARM, MG, pwI=0, pward=K((b, 0), (HITB, 0), (HITB + 0.05, 1), (RIC + 0.6, 0.2), (RIC + 1.0, 0)), mgBolt=K((b, 0), (BOLT, 0), (HITB, 1)), mgT=BT, mgRic=K((b, 0), (RIC, 0), (RIC + 0.5, 0.5), (RIC + 0.9, 1)), mgR=MGC,
          bmAtk=K((b, 0), (BOLT - 0.3, 0), (BOLT, 0.6), (RIC + 0.3, 0.6), (RIC + 0.5, 0)), bmHurt=K((b, 0), (RIC + 0.45, 0), (RIC + 0.55, 0.3), (S1, 0.3), (S1 + 0.3, 0.8), (S2 + 0.6, 0)), bmFear=K((b, 0), (RIC + 0.5, 0), (RIC + 0.6, 1)),
          bmDown=K((b, 0), (S2 + 0.1, 0), (S2 + 0.7, 1, 'in')), bmA=K((b, 1), (S2 + 1.1, 1), (S2 + 1.7, 0)), padv=K((b, 0), (RIC + 0.5, 0), (S1, 1)),
          sl1=K((b, 0), (S1, 0), (S1 + 0.5, 1)), sl1P=MGC, sl1K=1, sl1f=1, sl2=K((b, 0), (S2, 0), (S2 + 0.5, 1)), sl2P=[MGC[0], MGC[1], MGC[2] + 0.3], sl2K=2, sl2f=-1, bkFear=K((b, 0.2), (RIC, 0.2), (RIC + 0.3, 1)))
dcut(b, K3((0, A(*FGT, 270, 640, 50), 50, None), (c - b, A(*FGT, 270, 640, 54), 54, 'sine')), M(FIGHT, tilt23=0.8,
     dgLab=[lab(BMP[0], BMP[1], BMP[2] + 1.4, 'BATTLE MAGE', 'HERO · NIGHT 7', W(6, 6), '#ff7a6a', dx=110, dy=10, size=24), lab(BKP[0], BKP[1], BKP[2] + 1.4, 'KNIGHT', 'HERO · NIGHT 7', W(6, 9), '#8fb4ff', dx=90, dy=-40, size=24)]), cy=860)
fx(b, 'whoosh'); fx(W(6, 6), 'zap'); fx(W(6, 9), 'shing')
dcut(c, K3((0, A(*FGT, 270, 640, 54), 54, None), (f6 - c, A(*FGT, 270, 620, 62), 62, 'sine')), M(FIGHT, tilt23=0.8), cy=860, shakes=[[round(HITB - c, 2), 8]])
fx(BOLT, 'thunder'); fx(HITB, 'ward'); flash(HITB, 0.5); fx(RIC, 'zap'); fx(RIC + 0.45, 'thunder'); flash(RIC + 0.45, 0.35); fx(S1, 'slash'); fx(S2, 'slash'); fx(S2 + 0.7, 'thud')
SPEC2 = HITB

# ================================================================== take 7 · THE KNIGHT RAN. STRAIGHT INTO THE LABYRINTH. LEFT... RIGHT... LEFT AGAIN... THEN HE HEARD THE HOOVES.  (then, no voice: the hunt)
a = start[7] - 0.06; b = W(7, 3) - 0.08; c = W(7, 7) - 0.08; d = W(7, 11) - 0.08
AFT6 = M(NIGHT, ARM, MG, bmA=0, padv=0)
dcut(a, K3((0, A(*FGT, 270, 540, 56), 56, None), (b - a, A(-3.2, -3.4, -31.0, 270, 540, 48), 48, 'sine')), M(AFT6, bkU=K((a, BK_U), (b + 0.3, BK_U + 9.0)), bkDr=2.4, bkRun=1, bkFear=1, bkdir=1, pf=K((a, 1), (W(7, 2), 1), (W(7, 2) + 0.05, -1)), tilt23=0.8), cy=860)
fx(a, 'steps'); fx(W(7, 1) + 0.2, 'steps')
KP = [-31.0, -1.4, -40.6, -1.4] + cell(9, 9)                                         # along the passage (the tunnel is walled after its door), into the maze
DLU = 9.6 + math.hypot(cell(9, 9)[0] + 40.6, cell(9, 9)[1] + 1.4)
dcut(b, K3((0, A(-33.0, -1.5, ZLB + 1.2, 270, 560, 38), 38, None), (c - b, A(-39.5, -1.5, ZLB + 1.2, 270, 560, 38), 38, 'sine')), M(AFT6, LABB, MN0, bmU=None, bkU=None, bkPath=KP, bkPU=g(b, c, 0, DLU), bkTorch=1, bkRun=1, bkFear=0.8, tilt23=0.9), cy=860)
fx(b, 'steps'); fx(W(7, 5), 'steps')
# left... right... left again... (the knight in the front right corner of the maze)
L1, R1, L2 = W(7, 7) - 0.05, W(7, 8) - 0.05, W(7, 9) - 0.05
P1 = cell(9, 9) + cell(8, 9) + cell(7, 9) + cell(7, 8); P2 = cell(7, 8) + cell(8, 8) + cell(9, 8) + cell(9, 7); P3 = cell(9, 7) + cell(9, 6) + cell(8, 6) + cell(8, 5)
LW = lambda IS, x, y: A(x, y, ZLB + 1.0, 270, 560, IS)
dcut(c, K3((0, LW(38, -44.0, -2.4), 38, None), (R1 - c, LW(40, -44.8, -3.4), 40, 'sine')), M(AFT6, LABB, MN0, bmU=None, bkU=None, bkPath=P1, bkPU=g(c, R1, 0.0, 7.2), bkTorch=1, bkRun=1, bkFear=0.6, tilt23=0.9), cy=880)
dcut(R1, K3((0, LW(42, -43.9, -4.2), 42, None), (L2 - R1, LW(44, -43.6, -4.8), 44, 'sine')), M(AFT6, LABB, MN0, bmU=None, bkU=None, bkPath=P2, bkPU=g(R1, L2 - 0.1, 0.0, 7.2), bkTorch=1, bkRun=K((R1, 1), (L2 - 0.3, 1), (L2 - 0.1, 0)), bkFear=1, tilt23=0.9), cy=880)
fx(R1, 'steps'); fx(L2 - 0.2, 'thud')
dcut(L2, K3((0, LW(40, -44.6, -6.4), 40, None), (d - L2, LW(42, -45.2, -7.6), 42, 'sine')), M(AFT6, LABB, MN0, bmU=None, bkU=None, bkPath=P3, bkPU=g(L2, d + 0.3, 0.0, 7.2), bkTorch=1, bkRun=1, bkFear=1, tilt23=0.9), cy=880)
fx(L2, 'steps'); fx(L2 + 0.7, 'steps')
# then he heard the hooves: the Minotaur gets up and walks to the door of his lair (the hidden clue: the dragon carved on the back wall of the lair, 0.55 s)
e = W(7, 15) + 0.5
MP = LAIRC + cell(4, 5) + cell(3, 5)
CLUE = e - 0.62
LCAM = (LAIRC[0] - 0.2, LAIRC[1] - 0.9, ZLB + 1.6)
dcut(d, K3((0, A(*LCAM, 270, 600, 44), 44, None), (e - d, A(*LCAM, 270, 600, 47), 47, 'sine')), M(AFT6, LABB, bmU=None, bkU=None, bkPath=P3, bkPU=7.2, bkTorch=1, bkFear=1, mnPath=MP, mnU=K((d, 0), (d + 0.6, 0), (e, 1.6)), mnRise=K((d, 0.4), (d + 0.5, 1, 'back')), mnEye=1, mnSteam=1, mnWalk=K((d, 0), (d + 0.6, 0), (d + 0.8, 1)),
     lbRed=K((d, 0.5), (CLUE - 0.1, 0.6), (CLUE, 1.0), (CLUE + 0.55, 1.0), (CLUE + 0.75, 0.6)), lbCarve=K((d, 0), (CLUE, 0), (CLUE + 0.05, 1), (CLUE + 0.55, 1), (CLUE + 0.65, 0)), dgLk=0.8, tilt23=0.8), cy=880)
for k_ in range(4): fx(W(7, 14) + 0.2 + k_ * 0.42, 'hoof')
fx(d, 'snort')
# the hunt (no voice): one step from the stairs down to the Heart, the Minotaur charges down his shortcut (column 1) and blocks the way; the knight backs into a dead end
H1 = e; H2 = H1 + 1.5; SW0 = H2 + 0.6; SWH = SW0 + 0.95; f7 = start[8] - 0.06
C19, C29, C39 = cell(1, 9), cell(2, 9), cell(3, 9)
KN = cell(2, 8) + [C29[0], -0.95, C29[0] - 0.9, -0.95]                                       # the knight: down to the front row, towards the stairs
KB = [C29[0] - 0.9, -0.95, C39[0] - 0.25, -0.95]                           # then back, into the dead end
MNS = cell(1, 6) + cell(1, 7) + cell(1, 8) + [C19[0], -1.0]                                     # the Minotaur's shortcut
MNB = [C19[0], -1.0, C29[0] + 0.3, -1.0]
HUNT = (-55.6, -1.6, ZLB - 2.6)                                                      # the front left of the maze, the stairs, and the Heart below
dcut(H1, K3((0, A(*HUNT, 270, 520, 28), 28, None), (H2 - H1, A(*HUNT, 270, 520, 31), 31, "sine")), M(AFT6, LABB, bmU=None, bkU=None, bkPath=KN, bkPU=K((H1, 0.0), (H1 + 1.1, 3.3, 'out')), bkf=K((H1, -1), (H1 + 1.15, -1), (H1 + 1.2, 1), (H1 + 1.35, -1)), bkRun=K((H1, 1), (H1 + 1.0, 1), (H1 + 1.2, 0)), bkFear=1, bkTorch=1,
     mnPath=MNS, mnU=K((H1, 0), (H2 - 0.15, 7.2)), mnRun=K((H1, 1), (H2 - 0.3, 1), (H2 - 0.1, 0)), mnf=K((H1, 1), (H2 - 0.2, 1)), mnEye=1, mnSteam=1, gf=1, tilt23=0.7), cy=900)
fx(H1, 'hoof'); fx(H1 + 0.35, 'hoof'); fx(H1 + 0.7, 'hoof'); fx(H1 + 1.05, 'hoof'); fx(H2 - 0.2, 'snort')
dcut(H2, K3((0, A(*HUNT, 270, 520, 31), 31, None), (SWH - H2, A(-57.4, -1.0, ZLB + 1.3, 270, 500, 52), 52, 'inout')), M(AFT6, LABB, bmU=None, bkU=None, bkPath=KB, bkPU=K((H2, 0), (SW0 + 0.2, 2.95, 'out')), bkf=-1, bkFear=1, bkTorch=1,
     mnPath=MNB, mnU=K((H2, 0), (SW0, 2.1, 'out')), mnf=1, mnWalk=K((H2, 1), (SW0, 1), (SW0 + 0.1, 0)), mnEye=1, mnSteam=1, mnRoar=K((H2, 0), (H2 + 0.25, 1, 'out'), (SW0, 0.6)), mnSwing=K((H2, 0), (SW0, 0), (SW0 + 0.55, 0.35, 'out'), (SWH, 0.7, 'in')), gf=1, tilt23=0.7), cy=900, shakes=[[0.3, 8]])
fx(H2, 'bellow'); fx(SW0, 'riser'); fx(SWH - 0.15, 'whoosh')
SPEC3 = SWH
TD = [C39[0] - 0.1, -0.45, ZLB]
MEND = [C29[0] + 0.3, -1.0, ZLB]
dcut(SWH, K3((0, A(-57.4, -1.0, ZLB + 1.3, 270, 500, 50), 50, None), (f7 - SWH, A(*HUNT, 270, 520, 34), 34, 'inout')), M(AFT6, LABB, bkA=0, mnP=MEND, mnf=1, mnSwing=0.75, mnEye=1, mnSteam=1, tdP=TD, tdK=K((SWH, 1), (SWH + 1.2, 0.6), (f7 - 0.2, 0.0)), lbT=K((SWH, 1), (f7, 0.35)), dgLk=0.7, gf=1, tilt23=0.6), cy=900)
fx(SWH, 'boom'); fx(SWH + 0.02, 'cut'); flash(SWH, 0.9); fx(SWH + 0.6, 'hush'); fx(SWH + 0.9, 'heart')

# ================================================================== take 8 · SEVEN NIGHTS. THIRTEEN HEROES. NOT A SINGLE ONE MADE IT OUT. 93 DAYS UNTIL THE LEGENDARY HERO.
a = start[8] - 0.06; f8 = start[9] - 0.06
END7 = M(AFT6, LABB, lbT=0.5, tdP=TD, tdK=0, mnP=LAIRC + [ZLB], mnf=1, mnRise=1, mnEye=1, mnSteam=1)
dcut(a, K3((0, A(*LABC, 270, 580, 13.5), 13.5, None), (f8 - a, A(*LABC, 270, 580, 12.5), 12.5, 'sine')), M(END7, dgLk=0.9, tilt23=1.2), cy=820, wide=True)
cards.append({'type': 'pill', 't0': round(W(8, 3) - 0.05, 2), 't1': round(W(8, 11) - 0.1, 2), 'y': 250, 'text': '13 HEROES', 'sub': 'NONE CAME OUT', 'border': '#ff4a3a', 'color': '#ff6a4a'})
cards.append({'type': 'herobox', 't0': round(W(8, 11) - 0.05, 2), 't1': round(f8 - 0.1, 2), 'y': 300, 'from': 94, 'to': 93, 'flipAt': round(W(8, 12) - W(8, 11) + 0.05, 2), 'label': 'THE LEGENDARY HERO', 'unit': 'DAYS LEFT'})
fx(a, 'hush'); fx(W(8, 3), 'pop'); fx(W(8, 12), 'impact'); fx(W(8, 12) + 0.05, 'heart')

# ================================================================== take 9 · AND NOW... ZERO IS READY TO EVOLVE! HOBGOBLIN... OR GOBLIN SHAMAN? YOU CHOOSE! COMMENT YOUR PICK. THE MOST LIKED COMMENT WINS... AND TOMORROW, ZERO TRANSFORMS!
a = start[9] - 0.06; b = W(9, 7) - 0.08; c = W(9, 11) - 0.08; e = W(9, 21) - 0.08
ZRC = (ZH['zx'] - 0.6, ZH['zy'] - 0.4, HZF + 1.0)
PK = dict(pkA=K((a, 0), (b - 0.05, 0), (b + 0.9, 1, 'out')), pkS=290, pkY=580, pkGap=0.25, pkSel=K((a, 0), (W(9, 7) - 0.05, 0), (W(9, 7) + 0.1, -1), (W(9, 9) - 0.05, -1), (W(9, 9) + 0.1, 1), (c + 0.2, 1), (c + 0.4, 0)))
dcut(a, K3((0, A(*ZRC, 270, 700, 54), 54, None), (e - a, A(*ZRC, 270, 700, 60), 60, 'sine')), M(END7, ZH, pN=7, zmouth=2, zears=1, zglow=1, zwig=1, zAura=1, zpop=bounce(W(9, 6)), dgHeart=1, tilt23=0.5, **PK), cy=880)
cards.append({'type': 'pill', 't0': round(W(9, 7) - 0.03, 2), 't1': round(e - 0.1, 2), 'x': 135, 'y': 640, 's': 0.62, 'text': 'HOBGOBLIN', 'sub': 'FORM A', 'border': '#ffb040', 'color': '#ffc860'})
cards.append({'type': 'pill', 't0': round(W(9, 9) - 0.03, 2), 't1': round(e - 0.1, 2), 'x': 405, 'y': 640, 's': 0.62, 'text': 'GOBLIN SHAMAN', 'sub': 'FORM B', 'border': '#a07cff', 'color': '#c8a8ff'})
cards.append({'type': 'vote', 't0': round(c + 0.05, 2), 't1': round(e - 0.1, 2), 'y': 210, 'l1': 'ZERO EVOLVES', 'l2': '*YOU CHOOSE*', 'pill': 'COMMENT YOUR PICK'})
fx(a, 'riser'); fx(b, 'evolve'); fx(W(9, 7), 'impact'); fx(W(9, 9), 'impact'); fx(c, 'pops'); fx(W(9, 13), 'pop')
dcut(e, K3((0, A(*ZRC, 270, 700, 60), 60, None), (D - e, A(*ZRC, 270, 700, 64), 64, 'sine')), M(END7, ZH, pN=7, zmouth=2, zears=1, zAura=1, pkA=1, pkS=290, pkY=580, pkGap=0.25, pkSel=0, tilt23=0.5), cy=880)
ec = W(9, 22) - 0.05
cards.append({'type': 'endcard', 't0': round(ec, 2), 't1': D + 0.5, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 8', 'pill': 'FOLLOW FOR DAY 8'})
flash(ec, 0.6); fx(ec, 'impact'); fx(ec, 'boom'); fx(round(D - 0.03, 2), 'cut')
for k in (2, 3, 5, 8): fx(start[k] - 0.06, 'whoosh')

# ------------------------------------------------------------------ the heartbeat of the dungeon (soft, under the end)
BEAT = 60 / 104; beats = []
tt = 0.0
while tt < D + 2: beats.append(round(tt, 3)); tt += 2 * BEAT
def phase(t):
    i = max(0, sum(1 for b_ in beats if b_ <= t + 1e-9) - 1); nxt = beats[i + 1] if i + 1 < len(beats) else beats[i] + 2 * BEAT
    return round(i + min(0.999, max(0.0, (t - beats[i]) / (nxt - beats[i]))), 4)
for b_ in beats:
    if start[9] - 0.06 <= b_ <= D - 1: fx(b_, 'heart')

# ------------------------------------------------------------------ cuts -> shots
cuts.sort(key=lambda c_: c_[0]); shots = []
def fix_ramp(v, t0):
    _, a0, a1, v0, v1, e_ = v
    if a0 < t0 and a1 > a0 and isinstance(v0, (int, float)): v0 = v0 + (v1 - v0) * min(1.0, (t0 - a0) / (a1 - a0)); a0 = t0
    return [[round(max(0, a0 - t0), 3), v0], [round(max(0.01, a1 - t0), 3), v1, e_]]
def clip_keys(ks, t0):
    ks = [list(k_) for k_ in ks]; out = []
    if not isinstance(ks[0][1], (int, float)) or ks[0][0] >= t0: return [[round(max(0, k_[0] - t0), 3), k_[1]] + k_[2:] for k_ in ks]
    for i_, k_ in enumerate(ks):
        if k_[0] > t0:
            p_ = ks[i_ - 1]; v0 = p_[1] + (k_[1] - p_[1]) * (t0 - p_[0]) / max(1e-6, k_[0] - p_[0])
            out = [[0, round(v0, 4)]] + [[round(q_[0] - t0, 3), q_[1]] + q_[2:] for q_ in ks[i_:]]; break
    return out or [[0, ks[-1][1]]]
for i, (t0, c_, kw) in enumerate(cuts):
    t1 = cuts[i + 1][0] if i + 1 < len(cuts) else D; dd = round(t1 - t0, 3); kw = dict(kw)
    keys = [k_[:4] + ([k_[4]] if len(k_) > 4 else (['linear'] if j else [])) for j, k_ in enumerate(c_)] if isinstance(c_, list) else [[0, c_['x'], c_['y'], c_['z0']], [dd, c_['x'], c_['y'], c_['z1']]]
    s_ = {'t0': t0, 't1': round(t1, 3), 'cam': keys}; st = dict(kw.pop('set', {}))
    for k_ in [k_ for k_, v in st.items() if v is None]: st.pop(k_)
    for k_, v in list(st.items()):
        if isinstance(v, tuple) and v[0] == 'ramp': st[k_] = fix_ramp(v, t0)
        elif isinstance(v, tuple) and v[0] == 'keys': st[k_] = clip_keys(v[1], t0)
    if st.get('dg'):
        st['dgPhase'] = [[0, phase(t0)]] + [[round(b_ - t0, 3), phase(b_), 'linear'] for b_ in beats if t0 < b_ < t1] + [[dd, phase(t1 - 1e-4), 'linear']]
        if 'fg23' not in st and not st.get('dgVista') and not st.get('coinCU'): st['fg23'] = 'dust'; st['fgn23'] = 0.6
    if 'fg23' in st: st.update({'fgx23': keys[0][1], 'fgy23': keys[0][2], 'fgs23': keys[0][3]})
    s_['set'] = st; s_.update(kw); shots.append(s_)
for c_ in caps:
    sh = [s_ for s_ in shots if s_['t0'] <= c_['t0'] + 0.06 < s_['t1']]; c_['y'] = (sh[0] if sh else shots[-1]).get('cy', 600)
def _mins(l): h, m = l.split(' ')[0].split(':'); h = int(h) % 12 + (12 if l.endswith('PM') else 0); return h * 60 + int(m)
def _lab(m): m %= 1440; h = m // 60; return f"{(h % 12) or 12}:{m % 60:02d} {'PM' if h >= 12 else 'AM'}"
def holds(keys):
    out = []
    for i, (t_, l) in enumerate(keys):
        out.append([round(t_, 2), l])
        if i + 1 < len(keys):
            m0, m1 = _mins(l), _mins(keys[i + 1][1]); step = max(1, min(25, int((keys[i + 1][0] - t_) * 2)))
            if m1 > m0: step = min(step, m1 - m0 - 1)
            else: step = 0; out.append([round(keys[i + 1][0] - 0.01, 3), l])
            if step > 0: out.append([round(keys[i + 1][0] - 0.03, 2), _lab(m0 + step)])
    return out

H0 = round(start[3] - 0.06, 2)
NIGHT0 = round(start[6] - 0.06, 2)
ep = {
    'name': 'Infinite Dungeon · Day 7 · The labyrinth', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': H0, 'to': round(W(9, 11) - 0.05, 2), 'day': 7, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN', 'evoMax': 1000, 'evoUnit': 'XP', 'builds': 8, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 973], [round(W(5, 11), 2), 973], [round(W(5, 15) + 0.3, 2), 1000]],
            'clock': holds([[H0, '7:10 AM'], [round(NIGHT0 - 0.04, 2), '8:05 AM'], [NIGHT0, '11:59 PM'], [round(NIGHT0 + 1.2, 2), '12:00 AM'], [D, '12:31 AM']]),
            'villagers': [[0, 14], [round(W(4, 22), 2), 14], [round(W(4, 22) + 0.3, 2), 15], [round(W(5, 26), 2), 15], [round(W(5, 26) + 0.3, 2), 16]],
            'houses': [[0, 8], [round(W(3, 4) - 0.02, 2), 8], [round(W(3, 4) + 0.3, 2), 9], [round(W(4, 4) - 0.02, 2), 9], [round(W(4, 4) + 0.3, 2), 10]], 'dragon': [[0, 94], [round(W(8, 12), 2), 94], [round(W(8, 12) + 0.05, 2), 93]], 'dragonPulse': [round(W(8, 12), 2)], 'rules': [[0, 4]],
            'deltas': [{'t0': round(W(3, 4), 2), 'text': '+1 ARMORY', 'color': '#8ad8ff'}, {'t0': round(W(4, 4), 2), 'text': '+1 LABYRINTH', 'color': '#5ef2ff'}, {'t0': round(W(4, 22), 2), 'text': '+1 MINOTAUR', 'color': '#ff5a4a'}, {'t0': round(W(5, 26), 2), 'text': '+1 SKELETON', 'color': '#8fd45a'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 88, 'key': 'D', 'sections': [[0, 'ambient'], [round(e, 2), 'ambient']]},
              'cave': [[round(start[2] - 0.06, 2), round(start[5] - 0.06, 2)], [round(start[6] + 1.5, 2), round(start[9] - 0.06, 2)]],
              'sfx': sorted([s_ for s_ in sfx if s_[1]]), 'voice': [] if SYNTH else [[f'voice/tight-{k:02d}.wav', start[k]] + ([VGAIN[k]] if k in VGAIN else []) for k in range(1, NT + 1) if k not in SKIP]},
}
os.makedirs(EP, exist_ok=True)
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('SYNTH (no voice yet)' if SYNTH else 'voice', '· duration', D, '· shots', len(shots), f'· minotaur at {SPEC0:.1f} s, roar {SPEC1:.1f} s, ward {SPEC2:.1f} s ({100 * SPEC2 / D:.0f}%), axe {SPEC3:.1f} s ({100 * SPEC3 / D:.0f}%)', '· takes', {k: start[k] for k in start})
