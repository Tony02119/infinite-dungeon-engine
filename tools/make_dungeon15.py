"""Infinite Dungeon · Day 15 · "The Acid Trap" (13 Dec 2026), an episode for newcomers like Day 14, 1:07 (version 3).
Vote of Day 14: Instagram @max_piet1 (46 likes, liked by the author): "I'm finally first so my plan is still the portal trap but simpler instead they teleport over a pool of acid
under the dungeon it has a trap door so can also be opened manually".
TikTok (received after the first cut): Threeoducks, "Yes" (first comment, 1 like), the answer to the Day 14 vote "Let him in? Yes or no"; its card shows no like count.
17 new followers (Instagram 24,028 against 24,011 the day before; TikTok 2,355, below 2,359): XP 153 -> 170. 4 shares (Day 14): skeletons 64 / 100. BUILDS 14 -> 15. Legendary Hero 85.
The takes play in ORDER (m15_body.py): 1, 4, 5, 2, 3, 6, 7, 8, 9, 10, so the comment card and the first spectacle come before 15 s.
Cold open (a flash-forward): the stranger falls out of a portal onto a trap door over the acid, Zero at the lever above. @max_piet1, finally first: the stranger still waits at the doors;
the plan of the portal on the shut doors; under the Heart room the smiths dig the cavern, the bridge and its trap door, the acid rises, the portal in the ceiling, the lever (BUILDS 15).
New here? Zero, the rules. Three days, nothing; today, seventeen of you came (+17 XP). Every trap needs a test: a straw dummy falls out of the portal, Zero pulls the lever, it melts.
11:59 PM, the gate: YESTERDAY'S VOTE / LET HIM IN? and the TikTok answer of Threeoducks, "Yes". "You want to join me? Come in." The doors open on the portal, the stranger steps in and falls out onto the trap door: "Nice trap. That empty armor at your door? It's mine."
(its visor flickers, then it straightens, visor burning white, sword up). The hidden clue (0.5 s, never explained): right after, the visors of the other guards turn white too.
Vote: my hand is on the lever, what do I do with him? For the newcomers: the rules, follow for Day 16.
Voice: 2 ElevenLabs files (Adam: 8 lines, the last one cut in two; Andrew: the stranger), cut into 10 takes (tools/dungeon15/prep15.py), aligned by tools/dungeon15/align15.py.
python3 -I tools/make_dungeon15.py  ->  episodes/dungeon15/episode.json
"""
import json, math, os, sys
def M(*ds, **kw):
    o = {}
    for d_ in ds: o.update(d_)
    o.update(kw); return o

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'dungeon15'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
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

# ================================================================== Day 15 · The Acid Trap (an episode for newcomers, like Day 14)
# The takes keep the numbers of the script as recorded; they play in ORDER: the comment and the build come right after the cold open
# (the comment card and the first spectacle before 15 s), the rules for the newcomers after them.
ORDER = [1, 4, 5, 2, 3, 6, 7, 8, 9, 10]
GAP = {1: 0.5, 4: 0.3, 5: 3.5, 2: 0.4, 3: 2.1, 6: 7.7, 7: 3.0, 8: 0.9, 9: 1.1}       # the silence after each take
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
T = {1: 0.9}
for p_, k in zip(ORDER, ORDER[1:]): T[k] = round(T[p_] + LEN[p_] + GAP[p_], 2)
KS = sorted(T)
import math
W = lambda k, i: round(T[k] + WD[k][i][1], 3)
WE = lambda k, i: round(T[k] + WD[k][i][2], 3)
END = lambda k: round(T[k] + LEN[k], 2)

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

# ------------------------------------------------------------------ Day 12 helpers: the 5 % zoom, the speakers
import re as _re
Z5 = 1.05
_scut = scut
def scut(t0, t1, X, Y, Z, sx, sy, z0, z1, *a, **kw): return _scut(t0, t1, X, Y, Z, sx, sy, z0 * Z5, z1 * Z5, *a, **kw)
_capt = capt
SPK = {'H': ('#ffffff', None), 'Z': ('#c9a6ff', 'ZERO'), 'ST': ('#f4ecd0', 'THE STRANGER')}
def capt(k, groups, who='H'):
    fix = lambda x: _re.sub(r'([*!])([^*!]+?)\1', lambda m: ' '.join(m.group(1) + w + m.group(1) for w in m.group(2).split()), x)
    n0 = len(caps); _capt(k, [(fix(t), n) for t, n in groups]); col, tag = SPK[who]
    for c in caps[n0:]:
        c['col'] = col
        if tag: c['who'] = tag

# ------------------------------------------------------------------ the chamber of the Heart, as Day 13 left it (One awake on Zero's shoulder, the six torches lit)
HZF = round(-39.18 - 9.4, 2); EGG = [-45.9, -1.6, HZF]
HEARTS = M(BASE10, FG1, ZERO, SH, fgB=1, fgDw=0, fgFire=0.6, mtB=1, mtDw=1, mtFire=1, zx=-47.6, zy=-0.9, zz=HZF, zf=1)
ZC = (-47.4, -0.9, HZF + 1.1)                                                          # Zero, close
RING = (-47.0, -2.4, HZF + 1.2)                                                        # the chamber: the Heart, Zero, the spirits
TQ = [[-46.9, -4.2, HZF], [-48.4, -4.9, HZF], [-50.3, -5.2, HZF], [-52.0, -4.6, HZF], [-52.6, -2.9, HZF], [-51.9, -1.2, HZF]]
CARVE = [HC[0] + 0.95, HC[1] + 0.95, HZF + 0.35]
LIT = M(HEARTS, egA=0, htB=1, htT=3.5, egGlow=1, kx=EGG[0] + 0.95, ky=EGG[1], kz=EGG[2] + 0.9, spB=1, spK=1, crB=1, bdSh=1, bdSleep=0, bdLook=1,
        torch13=[v for q in TQ for v in q], carveP=CARVE, trq13=len(TQ), dark13=0.25)

# ------------------------------------------------------------------ the surface: the cave frame (sx across the mouth, d toward us, h up), the gate (engine/parts/dungeon_gate.js)
q_ = 0.70710678
def GW(sx, d, h=0.0): return (round(-11.5 + q_ * (sx + d), 3), round(-11.5 + q_ * (d - sx), 3), h)
ZTOP = GW(0, 1.75, 6.8)                                                                 # Zero on the wall of the gate, between the merlons
ZGRD = GW(1.4, 3.6, 0.0)
def surf(zp=ZTOP, **kw):                                                                # the surface at night; Zero (One on his shoulder, the crown of blue fire) at zp
    return M(LIT, dict(gtOn=1, gcP=None, spB=0, htB=0, egA=0, egNest=0, egCrater=0, egP=[zp[0], zp[1], 0.0], bdP=list(zp), bdSh=1, bdLook=1, crB=1,
                       zx=zp[0], zy=zp[1], zz=zp[2], zf=1, dgMoon=0.8, torch13=None, trq13=None, dark13=0, carveP=None), kw)
GATE = dict(gtB=1, gtDoor=1, gtFire=1, gdA=1)
GWIDE = GW(0, 4.6, 3.0)                                                                 # the gate and its avenue
PCOL = '#ffd43b'
# ------------------------------------------------------------------ Day 15: the acid cavern under the Heart room (engine/parts/dungeon_acid.js), the lever, the portals
ZF = round(HZF - 11.2, 2)                                                               # the floor of the cavern
TRAP = (-52.3, -3.15)                                                                   # the trap door, under the portal
LEVER = (-50.8, -0.95)
ZLEV = (-50.55, -1.85, HZF)                                                             # Zero at the lever: behind it, so its arm and its red knob stay in front of him
ACC = (TRAP[0], TRAP[1], ZF + 1.4)                                                      # the trap door, close
ACW = (-52.3, -2.6, ZF + 2.6)                                                           # the cavern
VERT = (-51.55, -2.05, round((HZF + ZF) / 2 + 0.9, 2))                                  # the lever above, the trap door below: one vertical frame
LEVC = (-50.7, -1.3, HZF + 0.95)                                                        # the lever and Zero, close
DONE = dict(acB=1, lvOn=1)
def atLever(**kw): return M(LIT, DONE, dict(zx=ZLEV[0], zy=ZLEV[1], zz=ZLEV[2], zf=-1), kw)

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
MUS = [[0, 'silence'], [T[1] + 0.2, 'hook'], [S(4), 'build'], [S(2), 'hook'], [S(3), 'sad'], [round(tX - 0.1, 2), 'hook'], [S(6), 'silence'], [round(tO - 0.05, 2), 'battle'],
       [round(tG - 0.02, 2), 'silence'], [S(7), 'build'], [round(tF + 0.45, 2), 'silence'], [S(9), 'sad'], [round(T[10] - 0.05, 2), 'end']]
assert all(a_[0] < b_[0] for a_, b_ in zip(MUS, MUS[1:])), MUS
caps.sort(key=lambda c_: c_['t0'])
for cd in cards:                                                                       # no caption under a character card
    if cd and cd.get('type') == 'intro':
        for c_ in caps:
            if c_['t0'] < cd['t0'] < c_['t1']: c_['t1'] = round(cd['t0'] - 0.04, 2)
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
CLOCK = holds([[0, '9:12 PM'], [round(tG, 2), '11:59 PM'], [D, '12:00 AM']])
assert tAc + 1.5 < T[2], ('the trap needs more time before take 2', tAc, T[2])
assert tH + 0.5 < T[9] - 0.06, ('the clue must end before the cut', tH, T[9])
assert all(a_['t1'] <= b_['t0'] + 0.01 for a_, b_ in zip(caps, caps[1:])), 'captions overlap'
assert tSp + 1.0 < T[7], ('the test needs more time before take 7', tSp, T[7])
assert tO + 2.7 < tG, ('the trap door must be shut before the cut', tO, tG)
assert tIn + 0.4 < c8, ('he must be gone before the cut to the cavern', tIn, c8)
assert tF + 0.6 < T[8], ('the fall needs more time before take 8', tF, T[8])
ep = {
    'name': 'Infinite Dungeon · Day 15 · The Acid Trap', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': 0, 'to': D, 'day': 15, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 15, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 153], [round(tX + 0.1, 2), 153], [round(tX + 1.0, 2), 170]], 'clock': CLOCK, 'villagers': [[0, 21]], 'houses': [[0, 14], [round(TB15, 2), 14], [round(TB15 + 0.05, 2), 15]], 'dragon': [[0, 85]], 'rules': [[0, 4]],
            'deltas': [{'t0': round(tX + 0.1, 2), 'text': '+17 XP', 'color': '#8cff9a', 'at': 'xp'}, {'t0': round(TB15 + 0.05, 2), 'text': '+1', 'color': '#ffd43b', 'at': 'builds'}]},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'groove', 'bpm': 92, 'key': 'D', 'gain': 0.35, 'duck': 0.67, 'sections': MUS}, 'amb': [], 'sfx': sorted(sfx), 'voice': VOICE},   # no ambience (Tony, 10 Dec)
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in ORDER: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
print('xp', round(tX, 2), 'trap done', round(tAc, 2), 'splash', round(tSp, 2), 'portal', round(tIn, 2), 'fall', round(tF, 2), 'mine', round(tM, 2), 'clue', round(tH, 2), 'tiktok vote', round(tG, 2))
