"""Infinite Dungeon · Day 9 · "The double life" (4 Dec 2026). The full episode, about 2:18: the real world as isometric dioramas (engine/parts/real9.js,
real9_people.js) and the game, the real Infinite Dungeon (Zero, the goblin shaman, at the Heart).
Story (validated by Tony): he is 21, at university in the morning, delivers food until midnight for $600 a month, his family calls him the loser. His ex left him for
a rich guy. Every night he plays the game, where he is Zero. Last night: the cursed treasure room of @sampat10504 (92 likes), then the game froze on the notary's message.
This morning: one million dollars from his grandfather, no conditions, and a letter sealed with a red crystal: "Log in, Zero." This afternoon: [ SYSTEM ] FOLLOWER REWARD,
1 new follower = $100. Tonight: his last pickup is her restaurant, they laugh, the million arrives, "You're right. We're not in the same league." The end asks the followers.
Voice: 15 ElevenLabs takes (Adam, plus the ex for take 1 and the boyfriend for take 2) in episodes/dungeon9/voice, aligned in words.json.
Vote of Day 8: @sampat10504 (92 likes). Shares 240 + 12: +2 skeletons (MONSTERS 16 -> 18). XP 116 / 2,000. Legendary Hero: 91.
python3 -I tools/make_dungeon9.py  ->  episodes/dungeon9/episode.json
"""
import json, math, os, sys
def M(*ds, **kw):
    o = {}
    for d_ in ds: o.update(d_)
    o.update(kw); return o

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'dungeon9'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from dg_path import U as PU, at as PAT
E23 = json.load(open(os.path.join(ROOT, 'episodes', 'day23', 'episode.json'))); ALL, DATA = E23['set'], E23['data']
WD = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'words.json'))).items()}
PI = math.pi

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
PAT6 = dict(pu=PU7, pN=7, pGap=PG, pdir=-1, pwalk=0, prise=1)                       # the patrol (7 skeletons) waits at the left end of coil 3, near the armory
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

# ------------------------------------------------------------------ the state at the end of Day 7
BASE8 = M(GIN, PAT6, ARM, LABB, MN0, dgTorch=1)
SH = dict(zsham=1, zstaff=1, zeyeV=1)                                               # Zero, the goblin shaman
ZFACE = (ZH['zx'] + 0.05, ZH['zy'], HZF + 1.05)                                     # his face
ZMID = (ZH['zx'] - 0.3, ZH['zy'] - 0.2, HZF + 0.9)
N1_U, N2_U = PU7 - 3.4, PU7 - 4.6                                                   # where the two knights stop, on coil 3, facing the patrol
N1P, N2P = PZ(N1_U, 1.0), PZ(N2_U, 1.0)
ZU8 = PU7 - 1.9                                                                     # where Zero steps out of the dark (between the patrol and the knights)
def lab8(P, text, sub, t0, col, **kw): return lab(P[0], P[1], P[2], text, sub, t0, col, **kw)



# ================================================================== Day 9 · the double life
LZ5 = -28.47 + 2 * 10.71                                                            # the floor of the left end of coil 5 (DGLZ(5))
CT = dict(ctB=1, ctGold=1)
RC = (-17.3, -1.5, LZ5 + 1.2)                                                       # the cursed room
HEAPC = (-17.3, -1.5, LZ5 + 0.9)
BASE9 = M(BASE8, ZH, SH, tilt23=1.0)
WIDE = (-24.0, -12.0, -13.0)
ZERO = dict(zears=1, zglow=1)

# ------------------------------------------------------------------ the takes on the timeline
T = {1: 0.30, 2: 6.05, 3: 10.45, 4: 20.30, 5: 30.10, 6: 46.30, 7: 57.05, 8: 66.55, 9: 75.45, 10: 85.85, 11: 94.75, 12: 102.35, 13: 110.25, 14: 116.75, 15: 119.85}
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
for k in range(1, 15): assert T[k] + LEN[k] < T[k + 1] - 0.1, (k, T[k] + LEN[k], T[k + 1])
W = lambda k, i: round(T[k] + WD[k][i][1], 3)
WE = lambda k, i: round(T[k] + WD[k][i][2], 3)
END = lambda k: round(T[k] + LEN[k], 2)
D = round(END(15) + 2.4, 2)

# ------------------------------------------------------------------ real-world shots (cut-open dioramas, real9.js)
def RCAM(X, Y, sx, sy, IS):
    p, q = (sx - 270) / (C30 * IS), (sy - 480) / (S30 * IS); return [round(X - (p + q) / 2, 3), round(Y - (q - p) / 2, 3)]
LIFE = dict(life9=1, bal9=312.4)
def rcut(t0, t1, P, s, z0, z1=None, P1=None, s1=None, st=None, ease='sine', life='', **kw):
    z1 = z1 or z0; P1 = P1 or P; s1 = s1 or s; c0 = RCAM(P[0], P[1], s[0], s[1], z0); c1 = RCAM(P1[0], P1[1], s1[0], s1[1], z1)
    S = M(dict(real9=1, icz9=P[2]), LIFE if life is not None else {}, dict(lifeT9=life) if life else {}, st or {})
    cut(t0, [[0, c0[0], c0[1], z0], [round(t1 - t0, 3), c1[0], c1[1], z1, ease]], noHud=True, drift=kw.pop('drift', 0.02), push=0, cy=kw.pop('cy', 760), set=S, **kw)
def cast(base, **over):
    c = {k: dict(v) for k, v in base.items()}
    for k, v in over.items():
        if v is None: c.pop(k, None)
        elif k in c: c[k].update(v)
        else: c[k] = dict(v)
    return c
def bub(P, text, t0, t1=None, dx=0, dy=-40, size=24, **kw):
    b = {'x': P[0], 'y': P[1], 'z': P[2], 'text': text, 'bub': 1, 'size': size, 't0': round(t0, 2), 'dx': dx, 'dy': dy}
    if t1 is not None: b['t1'] = round(t1, 2)
    b.update(kw); return b
def fxg(t0, name, g=1.0): sfx.append([round(max(0, t0), 2), name, g])

RESTO = dict(ex=dict(who='ex', x=1.75, y=4.2, f=1, sit=1, e='smug', af='wine'), bf=dict(who='bf', x=3.45, y=4.2, f=-1, sit=1, e='smug', af='watch'),
             hero=dict(who='hero', x=4.5, y=3.3, f=-1, e='down', bag=1, af='bag'), w=dict(who='waiter', x=8.8, y=0.35, f=-1, e='neutral'),
             d1=dict(who='dinB', x=1.75, y=6.8, f=1, sit=1, e='smile'), d2=dict(who='dinA', x=3.45, y=6.8, f=-1, sit=1, e='smile'),
             d3=dict(who='dinC', x=5.55, y=4.6, f=1, sit=1, e='smile', af='wine'), d4=dict(who='dinD', x=7.25, y=4.6, f=-1, sit=1, e='neutral'))
LAUGH = dict(ex=dict(e='laugh', bob=1), bf=dict(e='laugh', bob=1), d1=dict(e='laugh', bob=1), d2=dict(e='laugh', bob=1), d3=dict(e='laugh'), d4=dict(e='laugh', bob=1))
LAUGHC = {k: v for k, v in LAUGH.items() if k != 'd3'}
RP = dict(set9='resto', scoot9=[6.5, 9.8, 1], car9=[3.4, 13.0])
TRIO = (3.0, 3.9, 0.9)                                                              # the ex, her boyfriend and him at their table
EXF, BFF, HEF = (1.75, 4.2, 1.25), (3.45, 4.2, 1.25), (4.5, 3.3, 1.45)             # their faces (sitting 1.25, standing 1.45)
EXH, BFH, HEH = (1.75, 4.2, 1.62), (3.45, 4.2, 1.62), (4.5, 3.3, 1.85)             # the tops of their heads (speech bubbles)
TONIGHT = 'TONIGHT · 9:40 PM'
caps = []
def capt(k, groups):
    assert sum(n for _, n in groups) == len(WD[k]), (k, sum(n for _, n in groups), len(WD[k]))
    idx = 0
    for j, (txt, n) in enumerate(groups):
        if txt:
            t0 = W(k, idx) - 0.04; t1 = W(k, idx + n) - 0.04 if idx + n < len(WD[k]) else WE(k, len(WD[k]) - 1) + 0.3
            caps.append({'t0': round(max(0.02, t0), 2), 't1': round(t1, 2), 'text': txt})
        idx += n

# ------------------------------------------------------------------ 1 · tonight, her restaurant: the hook (takes 1-3)
cards.append({'type': 'pill', 't0': -0.4, 't1': 2.6, 'y': 150, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 9', 'border': '#ffd43b', 'color': '#ffd43b'})
a, b = 0.0, W(1, 7) - 0.06
rcut(a, b, TRIO, (270, 520), 112, 126, st=M(RP, c9=cast(RESTO, ex=dict(e='laugh', talk=0.7), bf=dict(e='laugh', bob=1)),
     dgLab=[bub(EXH, 'OH MY GOD.', -0.3, W(1, 3) - 0.05, dx=40, dy=-30, size=30), bub(EXH, "YOU'RE DELIVERING FOOD NOW?", W(1, 3), b + 0.1, dx=90, dy=-30, size=26)]), life=TONIGHT)
c = T[2] - 0.08
rcut(b, c, EXF, (250, 430), 300, 330, st=M(RP, c9=cast(RESTO, ex=dict(e='smug', talk=0.8)), dgLab=[bub(EXH, "WHAT'S THAT? $600 A MONTH?", W(1, 7), c + 0.1, dx=40, dy=-40, size=28)]), life=TONIGHT)
d = W(2, 7) - 0.06
rcut(c, d, BFF, (250, 430), 280, 305, st=M(RP, c9=cast(RESTO, bf=dict(e='smug', af='watch', talk=0.8, glint=1)),
     dgLab=[bub(BFH, 'BRO.', W(2, 0), W(2, 1) - 0.05, dx=30, dy=-40, size=34), bub(BFH, 'MY WATCH COSTS MORE', W(2, 1), d + 0.1, dx=40, dy=-40, size=30)]), life=TONIGHT)
# "...than your scooter": outside, his little scooter next to the red car
e = T[3] - 0.05
rcut(d, e, (4.95, 11.4, 0.4), (270, 540), 58, 64, st=M(RP, c9=cast(RESTO), dgLab=[bub((6.5, 9.8, 1.0), 'THAN YOUR SCOOTER.', W(2, 7) - 0.02, e + 0.1, dx=-120, dy=-50, size=28)]), life=TONIGHT, wide=True)
fxg(d, 'whoosh', 0.5)
f3 = W(3, 2) - 0.06
rcut(e, f3, TRIO, (270, 540), 118, 124, st=M(RP, c9=cast(RESTO, **LAUGH, hero=dict(e='down'))), life=TONIGHT, shakes=[[0.05, 3]])
g3 = W(3, 7) - 0.06
rcut(f3, g3, HEF, (270, 360), 270, 300, st=M(RP, c9=cast(RESTO, d3=None, **LAUGHC, hero=dict(e='sad'))), life=TONIGHT)
h3 = W(3, 16) - 0.06
rcut(g3, h3, (4.0, 3.7, 1.2), (300, 470), 150, 175, st=M(RP, c9=cast(RESTO, **LAUGH, hero=dict(e='down'))), life=TONIGHT)
i3 = T[4] - 0.08
rcut(h3, i3, HEF, (270, 380), 300, 340, st=M(RP, c9=cast(RESTO, d3=None, **LAUGHC, hero=dict(e='neutral', look=1)), glitch9=K((h3, 0), (i3 - 0.35, 0), (i3 - 0.05, 1, 'in')), fb9=K((h3, 0), (i3 - 0.4, 0), (i3, 1))), life=TONIGHT)
fxg(i3 - 0.45, 'rewind', 0.8)
capt(3, [("EVERYONE *LAUGHED*.", 2), ("AND HONESTLY,", 2), ("SHE WAS *RIGHT*.", 3), ("*$600* A MONTH.", 5), ("THAT WAS MY LIFE.", 4), ("UNTIL !YESTERDAY!.", 2)])

# ------------------------------------------------------------------ 2 · his life (take 4)
UNI = dict(prof=dict(who='dinC', x=3.6, y=1.0, f=1, e='neutral', af='point', talk=0.6), hero=dict(who='hero', x=7.2, y=5.6, f=-1, sit=1, e='closed', bag=1, z=0.55),
           s1=dict(who='dinA', x=3.0, y=2.6, f=-1, sit=1, z=0.1), s2=dict(who='sis', x=5.0, y=2.6, f=-1, sit=1, z=0.1, e='smile'), s3=dict(who='dinD', x=2.4, y=4.1, f=-1, sit=1, z=0.55),
           s4=dict(who='dinB', x=5.8, y=4.1, f=-1, sit=1, z=0.55))
a, b = i3, W(4, 9) - 0.06
rcut(a, b, (5.0, 3.8, 0.6), (270, 500), 50, 92, P1=(7.2, 5.6, 0.6), s1=(270, 580), st=dict(set9='uni', c9=UNI, dgLab=[bub((7.2, 5.6, 2.2), 'ZZZ...', a + 1.2, b + 0.1, dx=30, dy=-20, size=20)]), life='MORNING · 9:10 AM')
fxg(a, 'whoosh', 0.4)
c = W(4, 16) - 0.06
rcut(b, c, (2.0, 4.6, 0.8), (270, 560), 84, 90, st=dict(set9='street', c9={'hero': dict(who='hero', x=3.0, y=4.6, f=1, ride=1, bag=1, e='neutral')}, c9_hero=K((b, {'x': 2.0}), (c, {'x': 8.6}, 'linear')), rain9=0.8, car9=[16.0, 7.6]),
     P1=(8.6, 4.6, 0.8), s1=(270, 560), ease='linear', life='EVERY NIGHT · 11:40 PM')
fxg(b, 'whoosh', 0.4)
HOME = dict(dad=dict(who='dad', x=1.5, y=2.3, f=1, sit=1, e='angry', af='point', talk=0.6), mom=dict(who='mom', x=2.8, y=1.2, f=1, sit=1, e='sad'), sis=dict(who='sis', x=3.8, y=1.2, f=1, sit=1, e='smug', af='phone'),
            hero=dict(who='hero', x=5.8, y=3.6, f=-1, e='down', bag=1))
d = T[5] - 0.06
rcut(c, d, (3.6, 2.4, 0.7), (270, 520), 78, 88, st=dict(set9='home', c9=HOME, dgLab=[bub((1.5, 2.3, 2.3), 'LOSER.', W(4, 21) - 0.03, d + 0.1, dx=10, dy=-40, size=30, bg='#ff4a3a', col='#fff', rot=-4)]), life='AT HOME · 8:30 PM')
fxg(W(4, 21) - 0.03, 'pop', 0.7)
capt(4, [("I'M *21*.", 3), ("IN THE MORNING,", 3), ("I'M AT *UNIVERSITY*.", 3), ("AFTER CLASS,", 2), ("I DELIVER *FOOD*", 3), ("UNTIL *MIDNIGHT*.", 2), ("MY FAMILY CALLS ME", 4), ("THE !LOSER! OF THE FAMILY.", 5)])

# ------------------------------------------------------------------ 3 · her, the breakup, the game (take 5)
a, b = d, W(5, 7) - 0.06
rcut(a, b, (10.5, 3.3, 0.8), (270, 540), 80, 88, st=dict(set9='street', fb9=1, rain9=1, car9=[14.8, 4.6], scoot9=[4.0, 1.9, 1],
     c9={'hero': dict(who='hero', x=6.0, y=1.4, f=1, e='sad', bag=1, af='helmet'), 'ex': dict(who='ex', x=10.6, y=3.3, f=1, walk=0.6, e='smile'), 'bf': dict(who='bf', x=11.6, y=3.4, f=1, walk=0.6, e='smug')},
     c9_ex=K((a, {'x': 10.2}), (b, {'x': 12.6}, 'linear')), c9_bf=K((a, {'x': 11.2}), (b, {'x': 13.6}, 'linear'))), life='THE NIGHT SHE LEFT')
ROOM = dict(hero=dict(who='hero', x=1.9, y=1.3, f=1, sit=1, vr=0, af='headset', ab='headset'))
c = W(5, 17) - 0.06
rcut(b, c, (2.8, 1.5, 0.9), (270, 520), 92, 120, P1=(2.2, 1.4, 1.2), s1=(270, 470), st=dict(set9='room', c9=ROOM, monitor9=1), life='EVERY NIGHT · 1:10 AM')
fxg(c - 0.3, 'riser_s', 0.6)
d = W(5, 25) - 0.06
scut(c, d, *WIDE, 270, 520, 11.0, 12.0, BASE9, cy=745)
fxg(c, 'whoosh', 0.6)
e = W(5, 30) - 0.06
dcut(d, K3((0, A(*ZMID, 270, 600, 80), 80, None), (e - d, A(*ZMID, 270, 600, 96), 96, 'sine')), M(BASE9, ZERO, dgLab=[lab8((ZMID[0], ZMID[1], ZMID[2] + 1.3), 'ZERO', 'GOBLIN SHAMAN', W(5, 29) - 0.05, '#8cff9a', dy=-70, size=34, subSize=11)]), cy=745)
fxg(W(5, 29), 'sparkle', 0.7)
f5 = T[6] - 0.06
scut(e, f5, *WIDE, 270, 540, 12.5, 10.8, BASE9, cy=745)
capt(5, [("AND *HER*?", 2), ("SHE LEFT ME", 3), ("FOR !HIM!.", 2), ("SINCE THAT DAY,", 3), ("EVERY NIGHT,", 2), ("I PLAY THE *SAME GAME*.", 5), ("BECAUSE IN THE GAME,", 4), ("!NOBODY! LAUGHS AT ME.", 4),
         ("IN THE GAME,", 3), ("I'M *ZERO*.", 2), ("AND *THOUSANDS* OF YOU", 4), ("BUILD MY DUNGEON", 3), ("WITH ME.", 2)])

# ------------------------------------------------------------------ 4 · yesterday: the cursed treasure room of @sampat10504 (take 6)
tsa, tso, tta, tbe = W(6, 1), W(6, 13), W(6, 17), W(6, 23)
a, b = f5, tso - 0.08
scut(a, b, *RC, 270, 640, 30, 34, M(BASE9, ctGhost=K((a, 0), (a + 0.4, 1))), cy=745)
cards.append({'type': 'comment', 't0': round(tsa - 0.08, 2), 't1': round(b - 0.1, 2), 'y': 228, 'user': 'sampat10504', 'text': 'Day 7 of asking for a cursed treasure room at the entrance where if the adventurers take the treasure they are cursed to become monsters in the dungeon to test the adventurers will', 'likes': 92})
fxg(tsa - 0.08, 'pop', 0.6)
c = tta - 0.08; tit = WE(6, 16)
scut(b, c, *RC, 270, 640, 34, 38, M(BASE9, ctGhost=K((b, 1), (b + 0.3, 0)), ctB=K((b, 0), (tit + 0.25, 1, 'linear')), ctGold=K((b, 0), (b + 0.5, 0), (tit + 0.45, 1, 'linear')),
     dgLab=[lab(RC[0], RC[1], RC[2] + 3.0, 'THE CURSED TREASURE ROOM', 'IDEA BY @SAMPAT10504', W(6, 15) + 0.1, '#c8a8ff', dy=-40, size=26)]), cy=745, shakes=[[0.05, 5]])
fxg(b, 'impact', 0.55); fxg(W(6, 15) + 0.1, 'bell', 0.5)
d = tbe - 0.4
scut(c, d, *HEAPC, 270, 600, 62, 70, M(BASE9, CT, ctGrab=K((c, 0), (c + 0.2, 0), (d, 0.45))), cy=745)
fxg(c + 0.2, 'coins', 0.6)
e = T[7] - 0.06
scut(d, e, *HEAPC, 270, 600, 70, 60, M(BASE9, CT, ctGrab=K((d, 0.45), (tbe, 1)), ctCurse=K((d, 0), (tbe - 0.05, 0), (tbe + 0.45, 1, 'out'))), cy=745, shakes=[[round(tbe - d, 2), 9]])
flash(tbe, 0.6); fxg(tbe, 'boom', 0.55); fxg(tbe + 0.05, 'zap', 0.5)
cards.append({'type': 'pill', 't0': round(tbe + 0.3, 2), 't1': round(W(7, 4) - 0.1, 2), 'y': 230, 'text': '+2 SKELETONS', 'sub': '240 SHARES', 'border': '#8cff9a', 'color': '#8cff9a'})
capt(6, [("*YESTERDAY*,", 1), ("*SAMPAT* ASKED", 2), ("FOR A !CURSED!", 3), ("*TREASURE ROOM*,", 2), ("*7 DAYS* IN A ROW.", 5), ("SO I *BUILT* IT.", 4), ("TAKE THE *GOLD*...", 3), ("AND YOU BECOME", 3), ("!ONE OF US!.", 3)])

# ------------------------------------------------------------------ 5 · then the game froze: the notary's message (take 7)
tfr, tms = W(7, 4), W(7, 6)
a, b = e, END(7) + 0.12
scut(a, b, *WIDE, 270, 520, 12.0, 12.6, M(BASE9, CT, ctCurse=0.6, gray9=K((a, 0), (tfr - 0.05, 0), (tfr + 0.1, 1, 'linear')), glitch9=K((a, 0), (tfr - 0.05, 0), (tfr + 0.05, 1), (tfr + 0.5, 0.15), (b - 0.3, 0.15))), cy=745)
dcut(tms - 0.1, K3((0, A(*WIDE, 270, 520, 12.35), 12.35, None), (b - tms + 0.1, A(*WIDE, 270, 520, 12.6), 12.6, 'linear')), M(BASE9, CT, ctCurse=0.6, gray9=1, glitch9=0.12, msg9=K((tms - 0.1, 0), (tms + 0.45, 1, 'linear'))), cy=760, hud=False)
fxg(tfr, 'glitch', 0.8); fxg(tfr + 0.05, 'powerdown', 0.5); fxg(tms, 'notif', 0.9)
c = T[8] - 0.06
dcut(b, K3((0, A(*WIDE, 270, 520, 12.6), 12.6, None), (c - b, A(*WIDE, 270, 520, 12.8), 12.8, 'linear')), M(BASE9, CT, ctCurse=0.6, gray9=1, msg9=K((b, 1), (b + 0.25, 0)), disc9=K((b, 0), (b + 0.15, 0), (c - 0.05, 1, 'in'))), cy=760, hud=False)
fxg(b + 0.15, 'powerdown', 0.7)
capt(7, [("THEN THE WHOLE GAME", 4), ("!FROZE!.", 1), ("A MESSAGE POPPED UP:", 4), (None, 5), (None, 6)])

# ------------------------------------------------------------------ 6 · this morning, the notary (takes 8-9)
NOT = dict(n=dict(who='notary', x=2.2, y=2.4, f=1, sit=1, e='sad', af='doc'), hero=dict(who='hero', x=5.8, y=2.4, f=-1, sit=1, e='neutral'))
NP = dict(set9='notary', env9=1)
NOTF = (2.2, 2.4, 1.62); HNF = (5.8, 2.4, 1.25)
MORNING = 'THIS MORNING · 9:00 AM'
a, b = c, W(8, 11) - 0.06
rcut(a, b, (4.0, 2.6, 0.6), (270, 520), 62, 76, st=M(NP, c9=NOT), life=MORNING)
fxg(a + 0.05, 'whoosh', 0.4)
c = W(8, 15) - 0.06
rcut(b, c, (2.2, 2.4, 1.25), (220, 450), 200, 215, st=M(NP, c9=cast(NOT, n=dict(talk=0.6)), dgLab=[bub(NOTF, 'HE LEFT YOU EVERYTHING.', W(8, 11) - 0.03, c + 0.1, dx=90, dy=-40, size=28)]), life=MORNING)
fxg(W(8, 11) - 0.03, 'pop', 0.5)
d = T[9] - 0.06
rcut(c, d, (4.0, 2.4, 1.25), (270, 470), 118, 132, st=M(NP, envGlow9=1, c9=cast(NOT, n=dict(talk=0.6), hero=dict(e='shock', sweat=1)),
     dgLab=[bub(NOTF, 'ONE MILLION DOLLARS.', W(8, 15) - 0.03, W(8, 18) - 0.05, dx=120, dy=-40, size=30), bub(NOTF, 'NO CONDITIONS.', W(8, 18) - 0.03, d + 0.1, dx=110, dy=-40, size=32, bg='#ffd43b')]), life=MORNING, shakes=[[round(W(8, 15) - c, 2), 0.04]])
fxg(W(8, 15) - 0.03, 'impact', 0.7); fxg(W(8, 18) - 0.03, 'pop', 0.5)
capt(8, [("I HADN'T SEEN HIM", 4), ("IN *YEARS*.", 2), ("THIS MORNING,", 2), ("THE *NOTARY* SAID:", 3), (None, 4), (None, 3), (None, 2)])
# the letter, its red crystal = the red of the Heart
e = W(9, 8) - 0.06
rcut(d, e, (4.0, 2.4, 0.9), (270, 600), 190, 210, st=M(NP, envGlow9=1, c9=cast(NOT, hero=dict(e='shock')), letter9=K((d, 0), (W(9, 2), 0), (W(9, 2) + 0.5, 0.4, 'out'))), life=MORNING)
fxg(W(9, 2), 'whoosh', 0.4); fxg(W(9, 6), 'sparkle', 0.6)
f9 = W(9, 17) - 0.06
scut(e, f9, HC[0], HC[1], HZ - 0.4, 270, 470, 78, 92, M(BASE9, ZERO), cy=745)
fxg(e, 'whoosh', 0.5); fxg(W(9, 13), 'bell', 0.5)
g9 = T[10] - 0.08
rcut(f9, g9, (4.0, 2.4, 0.9), (270, 600), 210, 220, st=M(NP, envGlow9=1, c9=cast(NOT, hero=dict(e='shock')), letter9=K((f9, 0.4), (W(9, 18), 0.4), (W(9, 20) - 0.1, 1, 'linear'))), life=MORNING)
fxg(W(9, 18), 'click', 0.5); fxg(W(9, 20), 'sparkle', 0.6)
capt(9, [("AND A *LETTER*,", 3), ("SEALED WITH A", 3), ("!RED CRYSTAL!.", 2), ("THE SAME RED", 3), ("AS THE *HEART*", 3), ("OF MY DUNGEON.", 3), ("INSIDE,", 1), ("*3 WORDS*:", 2), ("*LOG IN, ZERO.*", 3)])

# ------------------------------------------------------------------ 7 · this afternoon: he logs in, the system (takes 10-11)
AFT = 'THIS AFTERNOON · 4:30 PM'
a, b = g9, W(10, 6) - 0.06
rcut(a, b, (2.2, 1.4, 1.2), (270, 470), 120, 140, st=dict(set9='room', day9=1, monitor9=1, c9={'hero': dict(who='hero', x=1.9, y=1.3, f=1, sit=1, af='headset', ab='headset', e='neutral')}, c9_hero=K((a, {'vr': 1}), (W(10, 3), {'vr': 1}), (W(10, 5), {'vr': 0}))), life=AFT)
fxg(W(10, 4), 'click', 0.6)
c = T[11] - 0.06
tsy = W(10, 9)
dcut(b, K3((0, A(*ZMID, 270, 640, 70), 70, None), (c - b, A(*ZMID, 270, 640, 84), 84, 'sine')), M(BASE9, ZERO, sys9=K((b, 0), (tsy - 0.1, 0), (tsy + 0.45, 0.5, 'linear'), (W(10, 12) - 0.1, 0.5), (W(10, 12) + 0.5, 1, 'linear'))), cy=760)
fxg(b, 'riser_s', 0.5); fxg(tsy - 0.05, 'ding', 0.8); fxg(W(10, 12) - 0.05, 'notif', 0.7)
capt(10, [("SO THIS AFTERNOON,", 3), ("I *LOGGED IN*.", 3), ("AND A WINDOW *APPEARED*.", 4), (None, 2), (None, 3), (None, 3)])
d = W(11, 9) - 0.06
rcut(c, d, (2.2, 1.4, 1.2), (270, 470), 150, 162, st=dict(set9='room', day9=1, monitor9=1, c9={'hero': dict(who='hero', x=1.9, y=1.3, f=1, sit=1, af='headset', ab='headset', e='shock')}, c9_hero=K((c, {'vr': 0}), (c + 0.5, {'vr': 1}))), life=AFT)
e = W(11, 14) - 0.06
rcut(d, e, (1.9, 1.3, 1.25), (270, 420), 260, 285, st=dict(set9='room', day9=1, monitor9=1, c9={'hero': dict(who='hero', x=1.9, y=1.3, f=1, sit=1, af='phone', e='neutral', look=1, phoneGlow=1)}), life=AFT)
f = T[12] - 0.06
dcut(e, K3((0, A(*ZFACE, 270, 520, 200), 200, None), (f - e, A(*ZFACE, 270, 520, 235), 235, 'sine')), M(BASE9, SH, ZERO, zeyeV=1), cy=760)
fxg(e, 'whoosh', 0.4); fxg(W(11, 19), 'bell', 0.4)
capt(11, [("*$100*", 3), ("FOR EVERY PERSON", 3), ("WHO *FOLLOWS* ME.", 3), ("I DON'T KNOW", 3), ("WHO'S *PAYING*.", 2), ("BUT MY GRANDFATHER", 3), ("KNEW MY *NAME*", 3), ("IN THE GAME.", 3)])

# ------------------------------------------------------------------ 8 · tonight: back to work, her restaurant (takes 12-13)
a, b = f, W(12, 5) - 0.06
rcut(a, b, (1.9, 1.3, 1.25), (270, 640), 240, 250, st=dict(set9='room', day9=1, monitor9=1, c9={'hero': dict(who='hero', x=1.9, y=1.3, f=1, sit=1, af='phone', e='down', phoneGlow=1)}, bank9=K((a, 0), (a + 0.1, 0), (a + 0.6, 0.3, 'linear'), (b - 0.25, 0.3), (b, 0)), rew9=0), life=AFT)
fxg(a + 0.1, 'whoosh', 0.4)
c = W(12, 13) - 0.06
rcut(b, c, (2.0, 4.6, 0.8), (270, 560), 84, 90, P1=(8.6, 4.6, 0.8), s1=(270, 560), ease='linear', st=dict(set9='street', c9={'hero': dict(who='hero', x=3.0, y=4.6, f=1, ride=1, bag=1, e='neutral')}, c9_hero=K((b, {'x': 2.0}), (c, {'x': 8.6}, 'linear')), rain9=0.8, car9=[16.0, 7.6]), life='TONIGHT · 8:55 PM')
d = T[13] - 0.06
rcut(c, d, (6.0, 8.0, 0.0), (270, 520), 26, 34, P1=(5.6, 7.0, 0.0), st=M(RP, c9=cast(RESTO, hero=dict(x=6.2, y=9.3, f=-1, e='neutral', bag=1, af='bag'), ex=dict(e='laugh'), bf=dict(e='laugh'))), life='TONIGHT · 9:38 PM', wide=True)
fxg(c, 'whoosh', 0.4)
capt(12, [("THE MONEY", 2), ("WASN'T THERE *YET*.", 3), ("SO I WENT TO WORK", 5), ("LIKE NOTHING HAPPENED.", 3), ("AND MY LAST *PICKUP*", 4), ("TONIGHT", 1), ("WAS !HER! RESTAURANT.", 3)])
e = W(13, 4) - 0.06
rcut(d, e, TRIO, (270, 540), 112, 120, st=M(RP, c9=cast(RESTO, **LAUGH, hero=dict(e='neutral'))), life=TONIGHT)
# he smiles, checks his phone: the million arrives
tdep = END(13) + 0.75
f = T[14] - 0.06
rcut(e, f, HEF, (270, 420), 290, 320, st=M(RP, c9=cast(RESTO, d3=None, hero=dict(e='smug', m='smirk', af='phone', phoneGlow=1, shade=0.8, glint=1)), bank9=K((e, 0), (W(13, 10) + 0.1, 0), (W(13, 10) + 0.6, 0.3, 'linear'), (tdep - 0.15, 0.45), (tdep + 0.45, 1, 'linear')),
     rew9=0, bal9=K((e, 312.4), (tdep + 0.2, 312.4), (tdep + 0.25, 1000312.4))), life=TONIGHT)
fxg(W(13, 10) + 0.1, 'whoosh', 0.4); fxg(tdep, 'ding', 1.0); fxg(tdep + 0.1, 'coins', 0.9); fxg(tdep + 0.15, 'sparkle', 0.6)
capt(13, [("SO WHILE THEY *LAUGHED*,", 4), ("I JUST *SMILED*", 3), ("AND CHECKED MY PHONE.", 4)])

# ------------------------------------------------------------------ 9 · "We're not in the same league." · the question (takes 14-15)
RICH = dict(bal9=1000312.4)
a, b = f, END(14) + 0.3
rcut(a, b, HEF, (270, 450), 300, 320, st=M(RP, RICH, c9=cast(RESTO, d3=None, hero=dict(e='smug', m='smirk', af='phonedown', glint=1, talk=0.6)), bank9=K((a, 1), (a + 0.3, 0)),
     dgLab=[bub(HEH, "YOU'RE RIGHT.", T[14] - 0.02, W(14, 2) - 0.05, dx=-20, dy=-40, size=34), bub(HEH, "WE'RE NOT IN THE SAME LEAGUE.", W(14, 2) - 0.02, b + 0.1, dx=0, dy=-40, size=28, bg='#ffd43b')]), life=TONIGHT)
c = W(15, 6) - 0.06
rcut(b, c, (2.6, 4.2, 1.25), (270, 440), 190, 205, st=M(RP, RICH, c9=cast(RESTO, ex=dict(e='shock', af='wine'), bf=dict(e='shock', sweat=1, af='watch'))), life=TONIGHT, shakes=[[0.05, 0.03]])
fxg(b, 'impact', 0.6)
d = W(15, 16) - 0.06
rcut(c, d, HEF, (270, 540), 240, 260, st=M(RP, RICH, c9=cast(RESTO, d3=None, hero=dict(e='smile', af='phone', phoneGlow=1, look=1))), life=TONIGHT)
for j, (txt, w0, col) in enumerate([('SHOW HER MY BANK ACCOUNT?', 6, '#ffd43b'), ('BUY SOMETHING CRAZY?', 11, '#8cff9a'), ('STAY HIDDEN?', 14, '#59c8ff')]):
    cards.append({'type': 'pill', 't0': round(W(15, w0) - 0.05, 2), 't1': round(d - 0.05, 2), 'y': 200 + j * 62, 'text': txt, 'border': col, 'color': col}); fxg(W(15, w0) - 0.05, 'pop', 0.6)
e = W(15, 30) - 0.06
rcut(d, e, (6.0, 8.0, 0.0), (270, 560), 30, 24, P1=(6.0, 7.4, 0.0), st=M(RP, RICH, c9=cast(RESTO, ex=dict(e='shock'), bf=dict(e='shock'), hero=dict(x=6.2, y=9.3, f=1, e='smile', bag=0, af='down'))), life=TONIGHT)
cards.append({'type': 'vote', 't0': round(d + 0.05, 2), 't1': round(e - 0.05, 2), 'y': 330, 'l1': 'WHAT SHOULD', 'l2': '*I DO NEXT?*', 'pill': 'MOST LIKED IDEA WINS'})
fxg(d + 0.05, 'impact', 0.5)
f = W(15, 42) - 0.06
dcut(e, K3((0, A(*ZMID, 270, 640, 66), 66, None), (f - e, A(*ZMID, 270, 640, 80), 80, 'sine')), M(BASE9, ZERO), cy=760)
cards.append({'type': 'pill', 't0': round(W(15, 32) - 0.05, 2), 't1': round(f - 0.05, 2), 'y': 330, 'text': '1 NEW FOLLOWER = +$100', 'sub': 'PAID INTO MY ACCOUNT', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(W(15, 32) - 0.05, 'coins', 0.6)
rcut(f, D, (5.0, 4.6, 0.8), (270, 660), 74, 80, P1=(8.5, 4.6, 0.8), s1=(270, 660), st=dict(set9='street', c9={'hero': dict(who='hero', x=5.0, y=4.6, f=1, ride=1, bag=1, e='smile')}, c9_hero=K((f, {'x': 4.0}), (D, {'x': 13.0}, 'in')), rain9=0.5, car9=[16.0, 7.6], **RICH), ease='linear', life='TONIGHT · 9:52 PM')
cards.append({'type': 'endcard', 't0': round(f + 0.05, 2), 't1': D, 'y': 360, 'word': 'DUNGEON', 'text': 'DAY 9', 'pill': 'FOLLOW FOR DAY 10'})
fxg(f + 0.05, 'impact', 0.6)
capt(15, [("SO WHAT DO I DO *NOW?*", 6), (None, 5), (None, 3), (None, 2), ("TELL ME IN THE *COMMENTS*.", 5), ("THE MOST LIKED IDEA", 4), ("IS WHAT I DO *NEXT*.", 5), ("AND REMEMBER:", 2), ("EVERY NEW FOLLOWER", 3), ("PUTS *$100*", 4), ("IN MY ACCOUNT.", 3),
          ("LET'S SEE HOW FAR", 4), ("YOU CAN *TAKE ME*.", 4)])

BEAT = 60 / 104; beats = []
tt = 0.0
while tt < D + 2: beats.append(round(tt, 3)); tt += 2 * BEAT
def phase(t):
    i = max(0, sum(1 for b_ in beats if b_ <= t + 1e-9) - 1); nxt = beats[i + 1] if i + 1 < len(beats) else beats[i] + 2 * BEAT
    return round(i + min(0.999, max(0.0, (t - beats[i]) / (nxt - beats[i]))), 4)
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



S = lambda k: round(T[k] - 0.02, 2)
MUS = [[0, 'hook'], [S(3), 'sad'], [W(5, 17) - 0.1, 'build'], [S(6), 'build'], [W(7, 4), 'silence'], [S(8), 'sad'], [W(9, 8) - 0.1, 'build'], [W(9, 17), 'sad'], [S(10), 'hook'],
       [W(11, 14), 'build'], [S(12), 'sad'], [S(13), 'silence'], [tdep, 'end'], [END(14) + 0.3, 'hook'], [W(15, 30), 'end']]
AMB = [[0, 'resto'], [S(4), 'room'], [W(4, 9) - 0.06, 'rain'], [W(4, 16) - 0.06, 'room'], [S(5), 'rain'], [W(5, 7) - 0.06, 'room'], [W(5, 17) - 0.06, 'dungeon'], [W(7, 4), 'none'],
       [S(8), 'room'], [W(9, 8) - 0.06, 'dungeon'], [W(9, 17) - 0.06, 'room'], [W(10, 6) - 0.06, 'dungeon'], [S(11), 'room'], [W(11, 14) - 0.06, 'dungeon'], [S(12), 'room'], [W(12, 5) - 0.06, 'rain'],
       [S(13), 'resto'], [W(15, 30) - 0.06, 'dungeon'], [W(15, 42) - 0.06, 'rain']]
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in range(1, 16)]
CLOCK = holds([[0, '11:36 PM'], [END(7), '11:52 PM'], [END(7) + 0.05, '4:31 PM'], [S(12), '4:34 PM'], [S(12) + 0.05, '9:47 PM'], [D, '9:52 PM']])
ep = {
    'name': 'Infinite Dungeon · Day 9 · The double life', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': 0, 'to': D, 'day': 9, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 10, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 116]], 'clock': CLOCK,
            'villagers': [[0, 16], [round(tbe + 0.3, 2), 16], [round(tbe + 0.35, 2), 18]], 'houses': [[0, 10], [round(tit + 0.2, 2), 10], [round(tit + 0.25, 2), 11]], 'dragon': [[0, 91]], 'rules': [[0, 4]],
            'deltas': [{'t0': round(tbe + 0.35, 2), 'text': '+2', 'color': '#8cff9a'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'bpm': 88, 'key': 'D', 'sections': MUS}, 'amb': AMB, 'sfx': sorted(sfx), 'voice': VOICE},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in range(1, 16): print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
