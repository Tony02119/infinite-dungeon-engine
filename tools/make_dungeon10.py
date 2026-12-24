"""Infinite Dungeon · Day 10 · "Stay hidden" (5 Dec 2026), about 1:50.
Votes of Day 9: Instagram @blank_j111 (58 likes): a forge room, the necromancer raises the dwarfs as the smiths, he stays hidden. TikTok: Thomas (2 likes), "Just stay hidden gng".
Story (Tony): he stays hidden; he rides home, logs in, builds the forge (the necromancer opens the ossuary: the hunter of night 3, the ashes of night 4, the two dwarves of
night 5, who rise as smiths), the first thing they forge is a key with a red crystal; he logs out, looks at his million and smiles; next morning, university jacket, same old
scooter, through the whole city (real10_city.js) past the car dealer, the real estate agency and the mall, to the university. The end asks: what do I buy, without getting caught?
Voice: 14 ElevenLabs takes (Adam), take 10 not recorded (the morning plays without voice), aligned in episodes/dungeon10/voice/words.json.
python3 -I tools/make_dungeon10.py  ->  episodes/dungeon10/episode.json
"""
import json, math, os, sys
def M(*ds, **kw):
    o = {}
    for d_ in ds: o.update(d_)
    o.update(kw); return o

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'dungeon10'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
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



# ================================================================== Day 10 · Stay hidden
CT = dict(ctB=1, ctGold=1)                                                           # the cursed treasure room (Day 9) stays
BASE10 = M(BASE8, ZH, SH, CT, tilt23=1.0)
WIDE = (-24.0, -12.0, -13.0)
ZERO = dict(zears=1, zglow=1)
Z4, Z3 = -17.77, ZA                                                                  # floors of the ossuary (coil 4) and the forge (coil 3)
OSC = (-18.4, -1.2, Z4 + 1.0)                                                         # the ossuary
DW1, DW2 = (-17.9, -1.6), (-15.9, -1.0)                                               # the two dwarves on their slabs
HUNT, ASH = (-21.3, -0.8, Z4), (-19.9, -0.5, Z4 + 0.5)
FGC = (-23.6, -1.4, Z3 + 1.2)                                                         # the forge
ANV = (-23.2, -1.3, Z3 + 0.95)                                                        # the anvil (the key)
OSIN = dict(zx=-16.3, zy=-0.3, zz=Z4, zf=-1, nx=-19.6, ny=-2.6, nz=Z4, nf=1, nu=None)   # Zero and the necromancer inside the ossuary
OSOUT = dict(zx=-12.2, zy=-1.0, zz=Z4, zf=-1, nx=-13.0, ny=-1.3, nz=Z4, nf=-1, nu=None)  # in the tunnel, at the left end of coil 4
ZFG = dict(zx=-21.3, zy=-0.6, zz=Z3, zf=-1)                                           # Zero watches the smiths
OS1 = dict(osB=1)
FG1 = dict(fgB=1, fgDw=1)

# ------------------------------------------------------------------ the takes on the timeline (take 10 was not recorded: the morning plays without voice)
T = {1: 0.25, 2: 5.90, 3: 17.40, 4: 23.20, 5: 31.20, 6: 37.80, 7: 44.00, 8: 50.30, 9: 60.20, 11: 74.40, 12: 82.90, 13: 87.00, 14: 94.60, 15: 104.00}
if 10 in WD: T[10] = round(T[9] + WD[9][-1][2] + 0.12 + 0.5, 2)                  # take 10, when it exists: the morning
KS = sorted(T)
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
for a_, b_ in zip(KS, KS[1:]): assert T[a_] + LEN[a_] < T[b_] - 0.1, (a_, T[a_] + LEN[a_], T[b_])
W = lambda k, i: round(T[k] + WD[k][i][1], 3)
WE = lambda k, i: round(T[k] + WD[k][i][2], 3)
END = lambda k: round(T[k] + LEN[k], 2)
D = round(END(15) + 2.5, 2)

# ------------------------------------------------------------------ real-world shots (as Day 9)
def RCAM(X, Y, sx, sy, IS):
    p, q = (sx - 270) / (C30 * IS), (sy - 480) / (S30 * IS); return [round(X - (p + q) / 2, 3), round(Y - (q - p) / 2, 3)]
RICH = 1000312.4
LIFE = dict(life9=1, bal9=RICH, rew9=0)
def rcut(t0, t1, P, s, z0, z1=None, P1=None, s1=None, st=None, ease='sine', life='', **kw):
    z1 = z1 or z0; P1 = P1 or P; s1 = s1 or s; c0 = RCAM(P[0], P[1], s[0], s[1], z0); c1 = RCAM(P1[0], P1[1], s1[0], s1[1], z1)
    S = M(dict(real9=1, icz9=P[2]), LIFE if life is not None else {}, dict(lifeT9=life) if life else {}, st or {})
    cut(t0, [[0, c0[0], c0[1], z0], [round(t1 - t0, 3), c1[0], c1[1], z1, ease]], noHud=True, drift=kw.pop('drift', 0.02), push=0, cy=kw.pop('cy', 760), set=S, **kw)
def bub(P, text, t0, t1=None, dx=0, dy=-40, size=24, **kw):
    b = {'x': P[0], 'y': P[1], 'z': P[2], 'text': text, 'bub': 1, 'size': size, 't0': round(t0, 2), 'dx': dx, 'dy': dy}
    if t1 is not None: b['t1'] = round(t1, 2)
    b.update(kw); return b
def fxg(t0, name, g=1.0): sfx.append([round(max(0, t0), 2), name, g])
caps = []
def capt(k, groups):
    assert sum(n for _, n in groups) == len(WD[k]), (k, sum(n for _, n in groups), len(WD[k]))
    idx = 0
    for txt, n in groups:
        if txt:
            t0 = W(k, idx) - 0.04; t1 = W(k, idx + n) - 0.04 if idx + n < len(WD[k]) else WE(k, len(WD[k]) - 1) + 0.3
            caps.append({'t0': round(max(0.02, t0), 2), 't1': round(t1, 2), 'text': txt})
        idx += n
def ctext(t0, t1, txt): caps.append({'t0': round(t0, 2), 't1': round(t1, 2), 'text': txt})
# the city (real10_city.js): his route R10 and a camera that rides with him
R10 = [[0, 5.6], [0, 7.8], [20.2, 7.8], [20.2, 21.8], [34.2, 21.8], [34.2, 35.8], [48.2, 35.8], [48.2, 58.6], [54.6, 58.6]]
def r10(u):
    for i in range(1, len(R10)):
        a_, b_ = R10[i - 1], R10[i]; L = math.hypot(b_[0] - a_[0], b_[1] - a_[1])
        if u <= L or i == len(R10) - 1: k = max(0, min(1, u / L)); return (a_[0] + (b_[0] - a_[0]) * k, a_[1] + (b_[1] - a_[1]) * k)
        u -= L
def ride(t0, t1, u0, u1, IS, sy=600, st=None, life='', who=None, n=10):
    keys = []
    for j in range(n + 1):
        tt = (t1 - t0) * j / n; x, y = r10(u0 + (u1 - u0) * j / n); c = RCAM(x, y, 270, sy, IS); keys.append([round(tt, 3)] + c + [IS] + (['linear'] if j else []))
    S = M(dict(real9=1, set9='city', icz9=0.8, ride10=[[0, u0], [round(t1 - t0, 3), u1, 'linear']], ghost10=1, c9r10=M(dict(who='heroU', pack=1, e='smile'), who or {})), LIFE, dict(lifeT9=life) if life else {}, st or {})
    cut(t0, keys, noHud=True, drift=0.0, push=0, cy=760, set=S)
CITYL = [dict(x=0, y=0, z=13, text='HIS HOME', dx=-30, dy=-40, size=20, col='#ffd43b'), dict(x=14, y=0, z=10, text='NOTARY + BANK', dx=40, dy=-30, size=16, col='#fff'),
         dict(x=14, y=14, z=4.5, text='HER RESTAURANT', dx=-50, dy=-30, size=16, col='#ff6a7a'), dict(x=28, y=14, z=6.5, text='CAR DEALER', dx=60, dy=-20, size=16, col='#fff'),
         dict(x=28, y=28, z=6.5, text='REAL ESTATE', dx=-60, dy=-20, size=16, col='#fff'), dict(x=42, y=28, z=8.5, text='THE MALL', dx=50, dy=-30, size=16, col='#fff'),
         dict(x=56, y=53, z=19, text='UNIVERSITY', dx=0, dy=-40, size=20, col='#8cff9a')]
def citymap(t0, t1, z0=8.8, z1=9.4, st=None, labT=None):
    c0 = RCAM(28, 24, 270, 500, z0); c1 = RCAM(28, 24, 270, 500, z1); L = [dict(l, t0=round((labT or t0) + 0.12 * i, 2)) for i, l in enumerate(CITYL)]
    cut(t0, [[0] + c0 + [z0], [round(t1 - t0, 3)] + c1 + [z1, 'sine']], noHud=True, drift=0.0, push=0, cy=760, set=M(dict(real9=1, set9='city', icz9=0, dgLab=L), LIFE, st or {}))
NIGHT = 'TONIGHT · 10:12 PM'
HOMEC = dict(dad=dict(who='dad', x=1.5, y=2.3, f=1, sit=1, e='angry', af='point', talk=0.6), mom=dict(who='mom', x=2.8, y=1.2, f=1, sit=1, e='sad'), sis=dict(who='sis', x=3.8, y=1.2, f=1, sit=1, e='smug', af='phone'),
             hero=dict(who='hero', x=6.4, y=1.6, f=-1, e='smug', m='smirk'))
DGL10 = []                                                                           # dungeon labels (added to the shots that need them)

# ------------------------------------------------------------------ 1 · the hook: "I'm a millionaire. My family still thinks I'm a loser… and you voted to keep it that way."
cards.append({'type': 'pill', 't0': -0.4, 't1': 1.5, 'y': 96, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 10', 'border': '#ffd43b', 'color': '#ffd43b'})
a, b = 0.0, W(1, 3) - 0.06
rcut(a, b, (1.9, 1.3, 1.25), (270, 700), 230, 245, st=dict(set9='room', monitor9=1, c9={'hero': dict(who='hero', x=1.9, y=1.3, f=1, sit=1, af='phone', e='smug', phoneGlow=1)}, bank9=1), life=None)
fxg(0.0, 'coins', 0.7); fxg(0.05, 'ding', 0.8)
c = W(1, 10) - 0.06
rcut(b, c, (4.2, 2.0, 0.7), (270, 540), 76, 84, st=dict(set9='home', c9=HOMEC, dgLab=[bub((1.5, 2.3, 1.95), 'LOSER.', W(1, 9) - 0.05, c + 0.1, dx=20, dy=-40, size=32, bg='#ff4a3a', col='#fff', rot=-4)]), life='AT HOME · 8:30 PM')
fxg(b, 'whoosh', 0.4); fxg(W(1, 9) - 0.05, 'pop', 0.7)
d = T[2] - 0.06
rcut(c, d, (6.4, 1.6, 1.45), (270, 430), 260, 290, st=dict(set9='home', c9=M(HOMEC, hero=dict(who='hero', x=6.4, y=1.6, f=-1, e='wink', m='smirk', glint=1))), life='AT HOME · 8:30 PM')
capt(1, [("I'M A *MILLIONAIRE*.", 3), ("MY FAMILY STILL THINKS", 4), ("I'M A !LOSER!...", 3), ("AND YOU *VOTED*", 3), ("TO KEEP IT THAT WAY.", 5)])

# ------------------------------------------------------------------ 2 · the vote (Instagram @blank_j111, 58 likes · TikTok Thomas)
a, b = d, W(2, 13) - 0.06
scut(a, b, *WIDE, 270, 560, 11.0, 12.4, BASE10, cy=760)
cards.append({'type': 'comment', 't0': round(T[2] - 0.05, 2), 't1': round(W(2, 8) - 0.1, 2), 'y': 236, 'user': 'blank_j111', 'plat': 'INSTAGRAM', 'likes': 58,
              'text': 'Can we please get a forge room this time guys. The necromancer can raise the dwarfs as the smiths. Also he definitely needs to stay hidden.'})
cards.append({'type': 'comment', 't0': round(W(2, 8) - 0.05, 2), 't1': round(b - 0.05, 2), 'y': 236, 'user': 'Thomas', 'noAt': 1, 'plat': 'TIKTOK', 'platCol': '#59c8ff', 'likes': 2, 'text': 'Just stay hidden gng'})
fxg(T[2] - 0.05, 'pop', 0.6); fxg(W(2, 8) - 0.05, 'pop', 0.6)
c = T[3] - 0.06
scut(b, c, -21.5, -1.3, Z3 + 1.6, 270, 560, 30, 36, M(BASE10, fgGhost=K((b, 0), (b + 0.4, 1))), cy=760)
fxg(b + 0.05, 'whoosh', 0.4)
capt(2, [("*BLANK* ON INSTAGRAM,", 3), ("*58* LIKES:", 3), ("STAY HIDDEN.", 2), ("*THOMAS* ON TIKTOK:", 3), ("SAME ANSWER.", 2), ("BLANK ALSO WANTED", 3), ("A *FORGE*...", 2), ("WITH DWARVES", 2), ("AS THE *SMITHS*.", 3)])

# ------------------------------------------------------------------ 3 · last night: he rides home and logs in
a, b = c, W(3, 11) - 0.06
rcut(a, b, (2.0, 4.6, 0.8), (270, 560), 84, 90, P1=(8.6, 4.6, 0.8), s1=(270, 560), ease='linear', st=dict(set9='street', c9={'hero': dict(who='hero', x=3.0, y=4.6, f=1, ride=1, bag=1, e='smug')}, c9_hero=K((a, {'x': 2.0}), (b, {'x': 8.6}, 'linear')), rain9=0.8, car9=[16.0, 7.6]), life=NIGHT)
fxg(a, 'whoosh', 0.4)
c = T[4] - 0.06
SITB = {'x': 1.9, 'y': 1.3, 'z': 0.0, 'sit': 1, 'lie': 0}; LIEB = {'x': 0.85, 'y': 1.95, 'z': 0.58, 'sit': 0, 'lie': 1}   # on the edge of his bed / lying in it
rcut(b, c, (1.25, 1.35, 0.9), (270, 520), 118, 128, st=dict(set9='room', monitor9=1, c9={'hero': dict(who='hero', x=1.9, y=1.3, f=1, sit=1, af='headset', ab='headset', e='smile', noShadow=1)}, c9_hero=K((b, M(SITB, vr=1)), (b + 0.15, M(SITB, vr=1)), (b + 0.5, M(SITB, vr=0)), (b + 0.6, M(SITB, vr=0)), (b + 1.15, M(LIEB, vr=0))), blanket9=K((b, 0), (b + 1.0, 0), (b + 1.25, 1))), life='TONIGHT · 10:31 PM')
fxg(b + 0.6, 'click', 0.6); fxg(c - 0.3, 'riser_s', 0.6)
capt(3, [("SO LAST NIGHT,", 3), ("I DIDN'T SAY A WORD.", 5), ("I RODE *HOME*...", 3), ("AND *LOGGED IN*.", 3)])

# ------------------------------------------------------------------ 4 · the necromancer, the wall, the ossuary
a, b = c, W(4, 10) - 0.06
scut(a, b, -15.0, -1.3, Z4 + 1.2, 270, 560, 54, 60, M(BASE10, OSOUT, ZERO, nWalk=0.6, nCast=K((a, 0), (W(4, 4), 0), (W(4, 6), 1)), nFire=K((a, 0), (W(4, 4), 0), (W(4, 6), 1))), cy=760)
fxg(a, 'whoosh', 0.5); fxg(W(4, 6), 'zap', 0.4)
c = T[5] - 0.06; tr = W(4, 10)
scut(b, c, *OSC, 270, 560, 60, 74, M(BASE10, OSOUT, ZERO, nCast=1, nFire=0.6, osB=K((b, 0), (tr, 0), (tr + 1.1, 1, 'out'))), cy=760, shakes=[[round(tr - b, 2), 7]])
fxg(tr, 'boom', 0.7); fxg(tr + 0.1, 'impact', 0.4)
capt(4, [("MY *NECROMANCER*", 2), ("LED ME THROUGH A WALL", 5), ("I'D NEVER NOTICED.", 3), ("BEHIND IT:", 2), ("EVERY !BONE!", 2), ("MY DUNGEON EVER LOST.", 4)])

# ------------------------------------------------------------------ 5 · the hunter, the ashes: "So that's who's been emptying it."
a, b = c, W(5, 5) - 0.06
scut(a, b, HUNT[0] + 0.1, HUNT[1], HUNT[2] + 0.4, 270, 560, 120, 132, M(BASE10, OS1, OSIN, ZERO, dgLab=[lab8((HUNT[0] - 0.2, HUNT[1], HUNT[2] + 0.5), 'THE HUNTER', 'NIGHT 3 · THE PIT', T[5] + 0.3, '#ddd6c2', dy=-60, size=28, subSize=11)]), cy=760)
fxg(a, 'whoosh', 0.4)
c = W(5, 10) - 0.06
scut(b, c, ASH[0], ASH[1], ASH[2] + 0.2, 270, 560, 120, 132, M(BASE10, OS1, OSIN, ZERO, dgLab=[lab8((ASH[0], ASH[1], ASH[2] + 0.3), 'THE ASHES', 'NIGHT 4 · THE URN', W(5, 5) + 0.1, '#c8c4cc', dy=-70, size=28, subSize=11)]), cy=760)
d = T[6] - 0.06
scut(c, d, OSIN['zx'] - 0.5, OSIN['zy'], Z4 + 1.0, 270, 560, 90, 100, M(BASE10, OS1, OSIN, ZERO, zmouth=3, zbang=K((c, 0), (W(5, 14) - 0.2, 0), (W(5, 14), 1)), zlook=-1), cy=760)
fxg(W(5, 14), 'pop', 0.6)
capt(5, [("THE *HUNTER* FROM THE PIT.", 5), ("THE *ASHES* FROM THE URN.", 5), ("SO THAT'S WHO'S BEEN", 4), ("!EMPTYING! IT.", 2)])

# ------------------------------------------------------------------ 6 · the two dwarves of night 5: "get up"
a, b = d, W(6, 7) - 0.06
scut(a, b, -18.3, -1.4, Z4 + 0.7, 270, 560, 88, 96, M(BASE10, OS1, OSIN, ZERO, dgLab=[lab8((-18.3, -1.4, Z4 + 0.9), 'THE DWARVES', 'NIGHT 5', T[6] + 0.3, '#c9c4bc', dy=-70, size=28, subSize=11)]), cy=760)
c = W(6, 11) - 0.06
scut(b, c, OSIN['nx'], OSIN['ny'], Z4 + 1.2, 270, 560, 110, 120, M(BASE10, OS1, OSIN, ZERO, nCast=K((b, 0.3), (c, 1)), nFire=K((b, 0.3), (c, 1))), cy=760)
fxg(W(6, 8), 'hush', 0.6)
tg = W(6, 11); e = T[7] - 0.06
scut(c, e, -18.3, -1.4, Z4 + 1.0, 270, 560, 84, 76, M(BASE10, OS1, OSIN, ZERO, nCast=1, nFire=1, osFire=K((c, 0), (tg, 0), (tg + 0.3, 1), (e, 0.7)), osRise=K((c, 0), (tg + 0.15, 0), (tg + 1.25, 1, 'linear'))), cy=760, shakes=[[round(tg - c, 2), 8]])
flash(tg, 0.5); fxg(tg, 'boom', 0.7); fxg(tg + 0.05, 'zap', 0.6); fxg(tg + 0.4, 'riser_s', 0.4)
capt(6, [("AND THE TWO *DWARVES*", 4), ("FROM NIGHT 5.", 3), ("HE SAID ONE WORD...", 4), ("!GET UP.!", 2)])

# ------------------------------------------------------------------ 7 · green fire, two hammers; the forge, next to the armory
a, b = e, W(7, 4) - 0.06
scut(a, b, -18.3, -1.4, Z4 + 1.0, 270, 560, 100, 112, M(BASE10, OS1, OSIN, ZERO, nCast=0.5, nFire=0.5, osRise=1, osFire=K((a, 0.7), (b, 0.25)), osSw=K((a, 0), (W(7, 2), 0), (W(7, 3) + 0.2, 1))), cy=760)
fxg(W(7, 2), 'clash', 0.4)
tb0, tb1 = W(7, 4), W(7, 9) + 0.3; tf = W(7, 12)
c = T[8] - 0.06
scut(b, c, -20.4, -1.3, Z3 + 1.6, 270, 560, 36, 42, M(BASE10, OS1, osGone=1, fgB=K((b, 0), (tb0, 0), (tb1, 1, 'linear')), fgDw=K((b, 0), (tb1 - 0.3, 0), (tb1 + 0.3, 1)),
     dgLab=[lab8((-23.6, -1.4, Z3 + 4.0), 'THE FORGE', 'IDEA BY @BLANK_J111', tf - 0.1, '#ffb070', dy=-50, size=28, subSize=11), lab8((-16.8, -1.3, Z3 + 4.6), 'THE ARMORY', None, W(7, 7), '#9cc8ff', dy=-36, size=18)]), cy=760, shakes=[[round(tb0 - b, 2), 5]])
fxg(tb0, 'impact', 0.6); fxg(tb0 + 0.8, 'impact', 0.4); fxg(tf - 0.1, 'bell', 0.5)
capt(7, [("GREEN FIRE.", 2), ("TWO *HAMMERS*.", 2), ("RIGHT NEXT TO THE *ARMORY*,", 5), ("THEY BUILT THE *FORGE*.", 4)])

# ------------------------------------------------------------------ 8 · the first strike; out of the fire, a key with a red crystal
ts = W(8, 2) + 0.05                                                                   # the first strike lands on "strike"
HAM = K((T[8] - 0.06, 0.55), (ts, 1.0, 'linear'), (ts + 3.6, 5.0, 'linear'), (ts + 3.7, 5.0), (D, 5.0))
a, b = T[8] - 0.06, W(8, 6) - 0.06
scut(a, b, *FGC, 270, 560, 64, 72, M(BASE10, FG1, ZFG, ZERO, fgHam=HAM, fgFire=1), cy=760, shakes=[[round(ts - a, 2), 9]])
flash(ts, 0.45); fxg(ts, 'clash', 0.9); fxg(ts + 0.02, 'boom', 0.5)
for j in range(1, 4): fxg(ts + 0.9 * j, 'clash', 0.35)
c = W(8, 15) - 0.06
scut(b, c, -25.2, -1.6, Z3 + 1.2, 270, 560, 80, 92, M(BASE10, FG1, ZFG, ZERO, fgHam=HAM, fgFire=K((b, 1), (W(8, 12), 1.0), (c, 1.0))), cy=760)
tk = W(8, 16)
d = T[9] - 0.06
scut(c, d, *ANV, 270, 600, 140, 165, M(BASE10, FG1, ZFG, ZERO, fgHam=HAM, fgKey=K((c, 0), (tk - 0.1, 0), (tk + 0.35, 1)), fgKeyUp=K((c, 0), (W(8, 19), 0), (d, 0.5, 'linear'))), cy=760)
fxg(tk - 0.05, 'sparkle', 0.8); fxg(W(8, 19), 'bell', 0.6)
capt(8, [("THEIR FIRST *STRIKE*", 3), ("SHOOK THE WALLS.", 3), ("AND WHAT CAME OUT", 4), ("OF THE *FIRE*...", 3), ("!NOBODY! ORDERED.", 2), ("A *KEY*...", 2), ("WITH A !RED CRYSTAL!.", 4)])

# ------------------------------------------------------------------ 9 · logged out, the balance, a smile
LATE = 'TONIGHT · 11:58 PM'
a, b = d, W(9, 3) - 0.06
rcut(a, b, (1.25, 1.35, 0.9), (270, 520), 128, 136, st=dict(set9='room', monitor9=1, c9={'hero': dict(who='hero', x=0.85, y=1.95, f=1, af='headset', ab='headset', e='neutral', noShadow=1)}, c9_hero=K((a, M(LIEB, vr=0)), (W(9, 1), M(LIEB, vr=0)), (W(9, 2) + 0.1, M(LIEB, vr=1)), (W(9, 2) + 0.2, M(LIEB, vr=1)), (b - 0.05, M(SITB, vr=1))), blanket9=K((a, 1), (W(9, 2) + 0.2, 1), (W(9, 2) + 0.45, 0))), life=LATE)
fxg(W(9, 1), 'powerdown', 0.4)
c = W(9, 9) - 0.06
rcut(b, c, (1.9, 1.3, 1.25), (270, 700), 230, 240, st=dict(set9='room', monitor9=1, c9={'hero': dict(who='hero', x=1.9, y=1.3, f=1, sit=1, af='phone', e='neutral', phoneGlow=1)}, bank9=K((b, 0.68), (b + 0.25, 1))), life=LATE)
fxg(b + 0.1, 'whoosh', 0.4); fxg(b + 0.6, 'ding', 0.7)
d = END(9) + 0.12
rcut(c, d, (1.9, 1.3, 1.25), (270, 420), 260, 300, st=dict(set9='room', monitor9=1, c9={'hero': dict(who='hero', x=1.9, y=1.3, f=1, sit=1, af='phone', e='smile', phoneGlow=1, blush=0.4)}), life=LATE)
capt(9, [("I LOGGED OUT.", 3), ("*ONE MILLION DOLLARS*", 3), ("ON MY SCREEN.", 3), ("I *SMILED*.", 2), ("HAVEN'T DONE THAT", 3), ("IN A LONG TIME.", 4)])

# ------------------------------------------------------------------ the morning (no voice): the jacket, the same old scooter
MORN = 'NEXT MORNING · 8:05 AM'
a, b = d, (W(10, 3) - 0.06 if 10 in T else d + 2.0)
rcut(a, b, (3.2, 2.6, 1.45), (270, 470), 150, 165, st=dict(set9='room', day9=1, monitor9=0, c9={'hero': dict(who='heroU', x=3.2, y=2.6, f=1, e='smile', pack=1, af='hip')}), life=MORN)
fxg(a, 'whoosh', 0.4); fxg(a + 0.2, 'sparkle', 0.4)
if 10 in T: capt(10, [("*MORNING*.", 1), ("UNIVERSITY *JACKET*.", 2), ("SAME OLD *SCOOTER*.", 3)])
else: ctext(a + 0.1, b - 0.05, 'NEXT *MORNING*.')
c = T[11] - 0.06
ride(b, c, 1.0, 16.0, 56, life=MORN)
if 10 not in T: ctext(b + 0.05, b + 2.1, 'UNIVERSITY *JACKET*.'); ctext(b + 2.1, c - 0.05, 'SAME OLD *SCOOTER*.')
fxg(b, 'whoosh', 0.4)

# ------------------------------------------------------------------ 11 · the car dealership, the real estate agency, the mall… "I didn't even slow down."
a, b = c, W(11, 3) - 0.06
ride(a, b, 38.5, 46.0, 50, life=MORN)
c = W(11, 7) - 0.06
ride(b, c, 51.5, 59.5, 50, life=MORN)
d = W(11, 9) - 0.06
ride(c, d, 66.0, 73.0, 50, life=MORN)
fxg(b, 'whoosh', 0.3); fxg(c, 'whoosh', 0.3)
e = W(11, 15) - 0.06
citymap(d, e, st=dict(gps10=K((d, 0), (e - 0.2, 1, 'linear'))), labT=d + 0.1)
fxg(d, 'whoosh', 0.5); fxg(d + 0.3, 'coins', 0.5)
f = T[12] - 0.06
ride(e, f, 80.0, 104.0, 44, life=MORN)
fxg(e, 'whoosh', 0.5)
capt(11, [("THE CAR *DEALERSHIP*.", 3), ("THE *REAL ESTATE* AGENCY.", 4), ("THE *MALL*.", 2), ("I COULD BUY", 3), ("*ALL OF IT*...", 3), ("I DIDN'T EVEN", 3), ("!SLOW DOWN!.", 2)])

# ------------------------------------------------------------------ 12 · "In class, I'm still the broke guy. Perfect."
UNIC = dict(prof=dict(who='dinC', x=5.6, y=1.1, f=-1, e='neutral', af='point', talk=0.6),                                      # the professor at the board; the class faces it
            hero=dict(who='heroU', x=5.0, y=4.3, f=1, sit=1, e='neutral', pack=1, z=0.55, back=1),
            s1=dict(who='dinA', x=3.0, y=2.8, f=1, sit=1, z=0.1, back=1), s2=dict(who='sis', x=5.2, y=2.8, f=1, sit=1, z=0.1, back=1), s5=dict(who='dinB', x=7.4, y=2.8, f=1, sit=1, z=0.1, back=1),
            s3=dict(who='dinD', x=2.6, y=4.3, f=1, sit=1, z=0.55, back=1), s6=dict(who='dinC', x=7.2, y=4.3, f=1, sit=1, z=0.55, back=1),
            s4=dict(who='dinB', x=6.4, y=5.8, f=1, sit=1, z=1.0, back=1), s7=dict(who='dinA', x=3.8, y=5.8, f=1, sit=1, z=1.0, back=1))
a, b = f, W(12, 2) - 0.06
ride(a, b, 104.0, 107.6, 34, sy=620, st=dict(clock10=8.4))
c = T[13] - 0.06; tp = W(12, 7)
rcut(b, c, (4.6, 3.0, 1.3), (270, 500), 84, 92, P1=(5.0, 4.0, 1.3), s1=(270, 520), st=dict(set9='uni', c9=UNIC, c9_hero=K((b, {'back': 1}), (tp - 0.12, {'back': 1}), (tp - 0.06, {'back': 0})), c9e_hero=K((b, 'neutral'), (tp - 0.06, 'wink'))), life='UNIVERSITY · 8:30 AM')
fxg(tp - 0.05, 'pop', 0.5)
capt(12, [("IN CLASS,", 2), ("I'M STILL", 2), ("THE *BROKE GUY*.", 3), ("!PERFECT.!", 1)])

# ------------------------------------------------------------------ 13 · the rules: 1 new follower = +$100 · 100 shares = 1 skeleton
a, b = c, W(13, 10) - 0.06
dcut(a, K3((0, A(*ZMID, 270, 640, 70), 70, None), (b - a, A(*ZMID, 270, 640, 80), 80, 'sine')), M(BASE10, ZERO, sys9=K((a, 0), (a + 0.4, 0.5, 'linear'), (a + 0.5, 1))), cy=760)
fxg(a + 0.05, 'ding', 0.7)
c = T[14] - 0.06
scut(b, c, *SKP[3], 270, 600, 52, 58, BASE10, cy=760)
cards.append({'type': 'pill', 't0': round(b + 0.1, 2), 't1': round(c - 0.05, 2), 'y': 236, 'text': '100 SHARES = +1 SKELETON', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(b + 0.1, 'pop', 0.5)
capt(13, [("EVERY NEW FOLLOWER", 3), ("PUTS *$100*", 4), ("IN MY ACCOUNT.", 3), ("EVERY *100 SHARES*,", 3), ("A NEW !SKELETON!", 3), ("JOINS MY PATROL.", 3)])

# ------------------------------------------------------------------ 14 · "So… what do I buy?"
a, b = c, W(14, 11) - 0.06
ux, uy = r10(44.0)
rcut(a, b, (ux, uy, 0.8), (270, 640), 46, 52, st=dict(set9='city', ride10=44.0, ghost10=1, c9r10=dict(who='heroU', pack=1, e='smug')), life=MORN)
for j, (txt, w0, col) in enumerate([('A HOUSE?', 5, '#ffd43b'), ('A CAR?', 7, '#8cff9a'), ('SOMETHING CRAZY?', 9, '#59c8ff')]):
    cards.append({'type': 'pill', 't0': round(W(14, w0) - 0.05, 2), 't1': round(b - 0.05, 2), 'y': 200 + j * 62, 'text': txt, 'border': col, 'color': col}); fxg(W(14, w0) - 0.05, 'pop', 0.6)
c = T[15] - 0.06
citymap(b, c, 9.6, 9.0, labT=b + 0.1)
cards.append({'type': 'vote', 't0': round(b + 0.05, 2), 't1': round(c - 0.05, 2), 'y': 300, 'l1': 'HOW DO I SPEND IT', 'l2': '*WITHOUT GETTING CAUGHT?*', 'pill': 'MOST LIKED IDEA WINS'})
fxg(b + 0.05, 'impact', 0.5)
capt(14, [("SO... WHAT DO I *BUY*?", 5), (None, 2), (None, 2), (None, 2), ("TELL ME HOW TO SPEND IT", 6), ("WITHOUT GETTING *CAUGHT*.", 3), ("THE MOST LIKED IDEA *WINS*.", 5)])

# ------------------------------------------------------------------ 15 · "And my dwarves? What do they forge next? Your call."
a = c
scut(a, D, *FGC, 270, 600, 60, 54, M(BASE10, FG1, ZFG, ZERO, fgHam=K((a, 0.3), (D, 0.3 + (D - a) * 1.2, 'linear')), fgKey=0), cy=760)
cards.append({'type': 'endcard', 't0': round(END(15) - 0.1, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 10', 'pill': 'FOLLOW FOR DAY 11'})
for j in range(int((D - a) * 1.2)): fxg(a + (0.7 + j) / 1.2, 'clash', 0.25)
fxg(END(15) - 0.1, 'impact', 0.6)
capt(15, [("AND MY *DWARVES*?", 3), ("WHAT DO THEY FORGE *NEXT*?", 5), ("!YOUR CALL.!", 2)])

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
MUS = [[0, 'hook'], [S(2), 'build'], [S(3), 'sad'], [S(4), 'silence'], [W(4, 10), 'build'], [S(6), 'silence'], [W(6, 11), 'battle'], [S(7), 'build'], [W(8, 13), 'silence'], [S(9), 'sad'],
       [END(9) + 0.1 if 10 not in T else S(10), 'hook'], [S(12), 'build'], [S(13), 'hook'], [S(14), 'build'], [S(15), 'end']]
AMB = [[0, 'room'], [W(1, 3) - 0.06, 'room'], [S(2), 'dungeon'], [S(3), 'rain'], [W(3, 11) - 0.06, 'room'], [S(4), 'dungeon'], [S(9), 'room'], [END(9) + 0.1, 'room'], [END(9) + 2.1, 'city'],
       [S(12) + WD[12][2][1], 'room'], [S(13), 'dungeon'], [S(14), 'city'], [S(15), 'dungeon']]
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS]
CLOCK = holds([[0, '10:31 PM'], [S(9), '10:58 PM'], [S(9) + 0.05, '8:31 AM'], [D, '8:33 AM']])
tup = round(W(6, 11) + 0.8, 2); tbd = round(W(7, 9) + 0.6, 2)
ep = {
    'name': 'Infinite Dungeon · Day 10 · Stay hidden', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': 0, 'to': D, 'day': 10, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 11, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 116]], 'clock': CLOCK,
            'villagers': [[0, 18], [tup, 18], [tup + 0.05, 20]], 'houses': [[0, 11], [tbd, 11], [tbd + 0.05, 12]], 'dragon': [[0, 90]], 'rules': [[0, 4]],
            'deltas': [{'t0': tup + 0.05, 'text': '+2', 'color': '#8cff9a'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'bpm': 92, 'key': 'D', 'sections': MUS}, 'amb': AMB, 'sfx': sorted(sfx), 'voice': VOICE},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in KS: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
