"""Infinite Dungeon · Day 22 · "The Book" (29 Dec 2026), an episode for newcomers. See README.md, section Jour 22.
python3 -I tools/make_dungeon22.py  ->  episodes/dungeon22/episode.json
"""
import json, math, os, sys
def M(*ds, **kw):
    o = {}
    for d_ in ds: o.update(d_)
    o.update(kw); return o

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'dungeon22'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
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

# ================================================================== Day 22 · The Book (an episode for newcomers). Takes 1-4, 6-13 are the Day 22 file; take 5 is the Day 18 take 4, take 14 the Day 15 take 10.
import math
ORDER = list(range(1, 15))
GAP = {1: 0.4, 2: 0.4, 3: 0.5, 4: 0.5, 5: 0.4, 6: 0.5, 7: 2.7, 8: 1.0, 9: 2.5, 10: 1.5, 11: 0.5, 12: 0.5, 13: 0.4}       # the silence after each take
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
T = {1: 0.6}
for p_, k in zip(ORDER, ORDER[1:]): T[k] = round(T[p_] + LEN[p_] + GAP[p_], 2)
KS = sorted(T)
S = lambda k: round(T[k] - 0.02, 2)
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
SPK = {'H': ('#ffffff', None), 'Z': ('#c9a6ff', 'ZERO'), 'ST': ('#f4ecd0', 'THE STRANGER'), 'W': ('#d6c4ff', 'THE WIZARD')}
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
# ------------------------------------------------------------------ Day 16: the dark golem, the swap, the lock, the scrying orb (engine/parts/dungeon_orb.js)
DKP = (-58.2, -3.15)                                                                    # the dark golem, on the left ledge, at the start of the bridge
AHP = (-50.9, -1.75)                                                                    # the stranger at the lever
ORB = (-46.35, -0.55)                                                                   # the scrying orb
ZHOME = (-47.6, -0.9, HZF)                                                              # Zero's own place in the Heart room
BDF = [-49.6, -2.6, HZF]                                                                # One, on the floor, staring at the stranger
LEVH = (-51.1, -1.15, HZF + 1.15)                                                       # the hand on the knob, close
LOCKC = (-50.75, -0.59, HZF + 0.06)                                                     # the padlock, close
AHC = (-50.85, -1.45, HZF + 1.05)                                                       # the stranger at the lever and the padlock
GOLC = (-56.4, -3.1, ZF + 1.5)                                                          # the ledge where the golem rises, the bridge
ORBM = (-47.2, -1.0, HZF + 1.1)                                                         # Zero, the place of the orb
ORBC = (ORB[0], ORB[1], HZF + 1.55)                                                     # the orb, close
G1 = surf(ZTOP, **GATE, spG=1, gdFill=1, gdDraw=1)
DARK = dict(dkA=1)                                                                       # Day 17: the dark golem stands guard
KEEP = dict(lvLock=1, acPort=1)                                                         # the padlock is on the lever from the start (it is seen before it is explained)
ONTRAP = lambda **kw: M(atLever(), DARK, KEEP, dict(asA=1, asH=0, asHands=0.25), kw)          # Day 15's last frame: the stranger on the trap door, Zero at the lever
SWAP = M(LIT, DONE, DARK, KEEP, dict(zx=ZLEV[0], zy=ZLEV[1], zz=ZLEV[2], zf=-1, zpop=0, crB=0, bdSh=0, bdP=BDF, bdF=-1, bdLook=0, azA=1, azH=0, azF=-1, azLookY=1, ahA=1, ahRk=1, asA=0))
# ------------------------------------------------------------------ Day 17: the hydra, the blood witch, the new skeleton, the march (engine/parts/dungeon_hydra.js)
HYC = (-37.4, -2.0, HZF + 3.4)                                                          # the hydra, close
HYW = (-37.6, -3.0, HZF + 2.8)                                                          # the hydra's room
TWO = (-40.2, -3.0, HZF + 2.4)                                                          # the Heart room and the hydra's room side by side
WRC = (-37.6, -3.0, ZF + 1.8)                                                           # the ritual room
SKC = (-45.3, -2.2, HZF + 1.1)                                                          # the new skeleton
ZST = (-49.2, -1.4, HZF + 1.1)                                                          # Zero and the stranger
ALL17 = (-40.5, -3.0, HZF - 3.8)                                                        # the whole new wing: the Heart, the hydra, the acid, the ritual room
HOME17 = M(SWAP, dict(zx=ZHOME[0], zy=ZHOME[1], zz=ZHOME[2], zf=-1, zpop=1, crB=1, bdSh=1, azA=0, ahA=1, ahRk=0, orA=1, orGlow=1, orV=4, orFlash=0, lvGlow=0.5))
BUILT = dict(hyB=1, hyA=1, wrB=1, wwA=1, wwCast=0.4)
OUT17 = lambda **kw: M(surf(ZTOP), GATE, dict(spG=1, gdFill=1, gdDraw=1, gdMine=1, dgMoon=0.7, gtPortal=1, zpop=0, crB=0, bdA=0, mrA=1), kw)   # outside: the gate at night, the dead players walking to it
# ------------------------------------------------------------------ Day 18: the worm, the gold dragon, the red key (engine/parts/dungeon_worm.js)
WTP = [[-23.5, -43.0], [-27.8, -46.6], [-29.4, -52.2], [-29.6, -59.0], [-31.4, -64.4], [-39.0, -65.6], [-47.5, -65.2], [-53.2, -67.0], [-53.6, -70.6], [-52.0, -73.2]]
def wtPath(u):
    L = [math.hypot(b_[0] - a_[0], b_[1] - a_[1]) for a_, b_ in zip(WTP, WTP[1:])]; s_ = max(0, min(1, u)) * sum(L)
    for i, l_ in enumerate(L):
        if s_ <= l_ or i == len(L) - 1: f_ = max(0, min(1, s_ / l_)); return (WTP[i][0] + (WTP[i + 1][0] - WTP[i][0]) * f_, WTP[i][1] + (WTP[i + 1][1] - WTP[i][1]) * f_)
        s_ -= l_
DEEP = dict(dgZB=-102)
CAVE = (-49.0, -3.0, -79.6)                                                              # the gold cave
TUN = (-40.0, -3.0, -58.0)                                                               # the tunnel, the rooms around it
NOW18 = M(HOME17, BUILT, DEEP, nsk=1, wtB=1, dcB=1, drA=1, drSm=0.5)
OUT18 = lambda **kw: M(surf(ZTOP), GATE, DEEP, dict(spG=1, gdFill=1, gdDraw=1, gdMine=1, gdWhite=1, dgMoon=0.6, gtPortal=1, zpop=0, crB=0, bdA=0, mrA=0, l8A=1), kw)
GATEW = GW(0, 6.0, 3.0)                                                                  # the gate, the line, the worm
# ------------------------------------------------------------------ Day 19: the ghost, the wizard's tower, the winged cat, the red key (engine/parts/dungeon_ghost.js)
OUT19 = lambda **kw: M(surf(ZTOP), GATE, DEEP, dict(spG=1, gdFill=1, gdDraw=1, gdMine=1, gdWhite=1, dgMoon=0.6, gtPortal=1, mrA=0, l8A=0, wsA=0), kw)
TOWER = dict(wzB=1, wzA=1, ctA=1)
KEYW = GW(0, 12.5, 2.6)                                                                  # the man with the key, the ghost
TWR = GW(-3.0, 5.0, 4.6)                                                                 # the tower beside the gate
TWC = GW(-6.0, 6.2, 5.0)                                                                 # the wizard in his window, close
ZWALL = GW(0, 1.75, 7.6)                                                                 # Zero on the wall, close
CATP = GW(-5.0, 5.8, 5.6)                                                                # the cat on the balcony (for its bubble)
# ------------------------------------------------------------------ Day 20: the hidden bell, the heroes, the magic incubator, the gold egg (engine/parts/dungeon_bell.js)
OUT20 = lambda **kw: M(OUT19(), TOWER, dict(kyG=0, ctFly=1, zKey=1, gtPortal=0, gtDoor=1), kw)        # outside at night: the tower, Zero on the wall with the red key, the cat beside him
BELLON = dict(blA=1)
FIGHT = GW(0, 3.9, 1.8)                                                                   # the heroes under the bell
BELLC = GW(0, 2.4, 3.6)                                                                   # the bell, close
DOORW = GW(0, 3.2, 3.4)                                                                   # the doorway and the bell
AVE = GW(0, 6.5, 2.6)                                                                     # the avenue, the gate
IN20 = lambda **kw: M(NOW18, dict(drSm=0.4), kw)                                          # inside: the gold cave at the bottom
INCC = (-56.2, -2.4, -83.0)                                                               # the incubator, close
CAVEW = (-51.8, -3.0, -81.2)                                                              # the incubator, the hoard, the dragon
EGGON = dict(inB=1, geA=1, drX=4.4, drE=1)                                                # after the dragon moved

# ------------------------------------------------------------------ Day 21: Minus in the egg, the thief (engine/parts/dungeon_minus.js)
NIGHT21 = lambda **kw: M(OUT20(), dict(blA=1, gtDoor=0, hrA=1, hrW=1, hrDie=1), kw)     # outside: the bell, the bones of the six heroes of Day 20
EGG21 = lambda **kw: M(IN20(), dict(inB=1, geA=1, drX=4.4, drE=0, inGlow=1, geIn=1), kw)  # inside: the gold egg in the incubator, the dragon asleep
EGGXC = (-57.4, -2.3, -83.6)                                                              # the egg, very close
THC = (-58.6, -1.8, -83.4)                                                                # the thief and the incubator

# ------------------------------------------------------------------ Day 21 v2: the egg hatches (engine/parts/dungeon_minus2.js)
MNC = [[-57.4, -2.3, 1.45], [-52.0, -1.6, 5.5], [-45.0, -3.3, 6.0], [-36.5, -4.4, 7.5]]   # Minus's flight through the gold cave (x, y, height over the floor)
MNG = [[0, 2.7, 1.2], [1.6, 7.2, 4.0], [2.4, 4.0, 8.6], [0.95, 1.75, 6.95]]             # at the gate (along, depth, height): out of the doors, a loop, to the wall
def bez3(Q, u): v = 1 - u; return [v**3 * Q[0][i] + 3 * v * v * u * Q[1][i] + 3 * v * u * u * Q[2][i] + u**3 * Q[3][i] for i in range(3)]
def mnC(u): q = bez3(MNC, u); return (q[0], q[1], -85.0 + q[2] + 0.8)                   # camera target on Minus in the cave
def mnG(u): q = bez3(MNG, u); return GW(q[0], q[1], q[2] + 0.6)
HATCH = lambda **kw: EGG21(**M(dict(geA=0, inBrk=1, mnA=1, mnX=0, mnSeal=0, geWob=0), kw))
PERCH = lambda **kw: NIGHT21(**M(dict(mnA=1, mnG=1, mnF=-1), kw))
clamp = lambda x: max(0.0, min(1.0, x))

# ------------------------------------------------------------------ Day 22: the book (engine/parts/dungeon_book.js): the stolen power, the satchel, the barrier, the arrow, the flat cut-ins
ASH = dict(thA=1, thC=1, thBurn=1)                                                        # the thief's ashes, by the broken incubator
MNF, MNF2, BAG = (-57.2, -0.75), (-59.65, -0.3), (-58.85, -0.7)                           # Minus on the floor of the cave (right of the ashes, then left of the satchel); the satchel
CAVE22 = lambda **kw: EGG21(**M(dict(geA=0, inBrk=1, mnX=0, mnSeal=0, geWob=0, inGlow=0.4, mnA=1, mnFree=1, mnPx=MNF[0], mnPy=MNF[1], mnPz=0, mnFly=0, mnBob=0, mnF=-1, bgA=1), ASH, kw))
ASHC = (-58.3, -1.1, -84.2)                                                               # the ashes, the satchel, Minus
BAGC = (-58.9, -0.7, -84.0)                                                               # the satchel, close
WALL22 = lambda **kw: NIGHT21(**M(dict(mnA=1, mnG=1, mnF=-1, bkH=1), kw))                  # outside: Minus on the wall next to Zero, the book in his hands
DOME = dict(brA=1)
CINE = dict(dg=1, tilt23=0, fg23='dust', fgn23=0.35)
def ccut(t0, t1, mode, st=None, z0=1.0, z1=1.06, x0=0, y0=0, x1=None, y1=None, **kw):       # a flat cut-in (cn22: 1 the book, 2 the arrow, 3 Minus casting); x / y pan in pixels
    cut(t0, [[0, x0, y0, z0], [round(t1 - t0, 3), x0 if x1 is None else x1, y0 if y1 is None else y1, z1, 'sine']], night=0, noHud=True, drift=kw.pop('drift', 2), push=0, set=dict(CINE, cn22=mode, **(st or {})), **kw)
kfx = lambda t0, name, g=1.0: fxg(t0, 'k:' + name, g)                                     # a sound of the CC0 SFX Kit (tools/dungeon22/sound22.py), its sync point on t0
HITP = (322, 537)                                                                          # where the arrow hits the barrier, on screen, in the shot of the impact
# ------------------------------------------------------------------ 1 · cold open, a cut-in (the new flat style): the black book, its red keyhole, Minus under it
cards.append({'type': 'pill', 't0': -0.4, 't1': 1.3, 'y': 132, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 22', 'border': '#ffd43b', 'color': '#ffd43b'})
cards.append({'type': 'pill', 't0': 0.15, 't1': round(END(1) + 0.2, 2), 'y': 198, 'text': "NEW HERE? YOU'RE NOT LATE.", 'border': '#ffffff', 'color': '#ffffff'})
tBk = W(1, 3) - 0.08; tWt = W(1, 7) - 0.08; b = T[2] - 0.06
tAI = W(1, 4) - 0.1
ccut(0.0, tAI, 1, dict(bkSil=1, bkKey=0.5), z0=1.0, z1=1.1, y0=-32, cy=734, drift=3)
ccut(tAI, b, 1, dict(bkKey=K((tAI, 0.6), (tWt, 0.7), (tWt + 0.25, 1)), bkRune=K((tWt - 0.25, 0), (b, 1, 'linear'))), z0=1.5, z1=1.86, x0=24, y0=-12, cy=744, drift=3, shakes=[[round(tWt - tAI, 2), 3]])
kfx(0.0, 'boom-hit-medium', 0.8); fxg(0.05, 'heartbeat', 0.8); fxg(0.95, 'heartbeat', 0.6); kfx(tBk, 'shimmer-medium-soft', 0.5); kfx(tAI + 0.08, 'whoosh-fast-medium', 0.6); fxg(tWt, 'growl_low', 0.6); fxg(tWt + 0.02, 'lockclick', 0.7); flash(tWt, 0.12)
capt(1, [("*MINUS* FOUND", 2), ("A !BOOK!.", 2), ("AND IT WAS", 3), ("*WAITING* FOR HIM.", 3)])

# ------------------------------------------------------------------ 2 · TikTok, Nate: Minus takes the powers of anyone he kills. In the gold cave, by the thief's ashes: his wisp rises
a = T[2] - 0.06; tKl = W(2, 11) - 0.08; b = T[3] - 0.06
C2 = CAVE22(gsA=K((a + 0.25, 0), (a + 0.8, 1)), gsR=K((a + 0.25, 0), (tKl + 0.3, 1)), mnGrin=0.3)
scut(a, b, *ASHC, 270, 570, 68, 78, C2, cy=835)
cards.append({'type': 'comment', 't0': round(T[2], 2), 't1': round(b - 0.05, 2), 'y': 296, 'user': 'Nate', 'plat': 'TIKTOK', 'noAt': 1, 'likes': 3, 'text': 'Minus should have the powers of anyone he kills'})
fxg(T[2], 'pop', 0.6); fxg(a + 0.25, 'ghost', 0.5); kfx(a + 0.3, 'shimmer-medium-soft', 0.4); fxg(tKl, 'impact', 0.4)
capt(2, [("*NATE* ON TIKTOK", 3), ("SAYS *MINUS* TAKES", 3), ("THE !POWERS!", 2), ("OF ANYONE", 2), ("HE !KILLS!.", 2)])

# ------------------------------------------------------------------ 3 · the wisp flows into his keyhole; the thief could vanish: now Minus can (he fades, then stands on the other side of the satchel)
a = T[3] - 0.06; tAs = W(3, 6) - 0.08; tVa = W(3, 10) - 0.08; tNw = W(3, 11) - 0.08; tMn = W(3, 14) - 0.08; b = T[4] - 0.06; tAb = tAs + 0.35
C3 = CAVE22(gsA=K((a, 1), (tAb + 0.7, 1), (tAb + 0.85, 0)), gsU=K((tAb, 0), (tAb + 0.8, 1)), mnKey=K((tAb + 0.3, 0), (tAb + 0.8, 1), (tNw, 1), (tNw + 0.3, 0)),
            mnInv=K((tNw, 0), (tNw + 0.5, 1), (tMn + 0.1, 1), (tMn + 0.35, 0)), mnPx=K((tNw + 0.55, MNF[0]), (tNw + 0.56, MNF2[0])), mnPy=K((tNw + 0.55, MNF[1]), (tNw + 0.56, MNF2[1])),
            mnF=K((tNw + 0.55, -1), (tNw + 0.56, 1)), mnGrin=K((a, 0.3), (tMn, 0.3), (tMn + 0.3, 1)))
tIn = round((tAb + 0.8) * 30) / 30; tCl = round(tAb + 0.1, 2)
scut(a, tCl, *ASHC, 270, 570, 76, 82, C3, cy=835)
scut(tCl, tVa - 0.06, MNF[0], MNF[1], -84.2, 270, 560, 132, 158, M(C3, dict(anSpd=K((tCl, 0.5), (tIn, 0.9), (tIn + 0.3, 0)), anSx=270, anSy=540, anImp=K((tCl, 0), (tIn - 0.002, 0), (tIn, 1), (tIn + 2 / 30 - 0.002, 1), (tIn + 2 / 30, 0)))), cy=835, shakes=[[round(tIn - tCl, 2), 5]])
scut(tVa - 0.06, b, *ASHC, 270, 570, 78, 84, C3, cy=835)
cards.append({'type': 'pill', 't0': round(tVa, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'STOLEN POWER: VANISH', 'sub': 'IDEA BY NATE (TIKTOK)', 'border': '#b48cff', 'color': '#d6c4ff'})
kfx(tIn, 'reverse-whoosh-medium-strong', 0.9); fxg(tIn, 'impact', 0.6); kfx(tIn, 'boom-hit-medium', 1.0); kfx(tCl + 0.02, 'whoosh-fast-soft', 0.5); flash(tIn + 2 / 30, 0.2); fxg(tVa, 'pop', 0.4); kfx(tNw, 'appear-poof', 0.8); kfx(tMn + 0.1, 'appear-materialise', 0.6); fxg(tMn + 0.22, 'pop', 0.5)
capt(3, [("SO HE WENT BACK", 4), ("TO THE *ASHES*.", 3), ("THE THIEF", 2), ("COULD !VANISH!...", 2), ("NOW,", 1), ("SO CAN *MINUS*.", 3)])

# ------------------------------------------------------------------ 4 · Instagram, _nik_razini_: magic learned from a mysterious book. It is in the thief's satchel
a = T[4] - 0.06; tBg = W(4, 3) - 0.08; tNk = W(4, 5) - 0.08; tMy = W(4, 11) - 0.08; tBo = W(4, 13) - 0.08; b = T[5] - 0.06
AT2 = dict(mnPx=MNF2[0], mnPy=MNF2[1], mnF=1)
C4 = CAVE22(**AT2, bgO=K((tBg + 0.1, 0), (tBg + 0.55, 1)), bgGl=K((tBg + 0.3, 0), (tBg + 0.8, 1)), bkA=K((tMy, 0), (tMy + 0.2, 1)), bkX=BAG[0], bkY=BAG[1], bkZ=K((tMy, 0.45), (tBo + 0.35, 1.9)), bkK=K((tMy, 0.6), (tBo + 0.35, 1.3)),
            bkGw=K((tMy, 0.5), (tBo, 0.6), (tBo + 0.25, 1)))
scut(a, b, *BAGC, 270, 600, 74, 92, C4, cy=830, shakes=[[round(tBo - a, 2), 3]])
cards.append({'type': 'comment', 't0': round(tNk - 0.25, 2), 't1': round(tBo - 0.1, 2), 'y': 300, 'user': '_nik_razini_', 'plat': 'INSTAGRAM', 'likes': 15,
              'text': 'Hè have: space manipolazione, reality manipulation and chaos control and he can create barriers using magic learned from a mysterious book'})
cards.append({'type': 'pill', 't0': round(tBo, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'A MYSTERIOUS BOOK', 'sub': 'IDEA BY @_NIK_RAZINI_', 'border': '#ff3b45', 'color': '#ff6a6a'})
kfx(tBg + 0.1, 'foley-fabric-touch', 0.8); fxg(tBg + 0.35, 'orb', 0.5); fxg(tNk - 0.25, 'pop', 0.6); kfx(tMy, 'transform-grow', 0.5); kfx(tMy + 0.1, 'shimmer-long-soft', 0.6); fxg(tBo, 'impact', 0.6); fxg(tBo + 0.02, 'growl_low', 0.5); flash(tBo, 0.2)
capt(4, [("AND IN THE", 3), ("THIEF'S *BAG*...", 2), ("*NIK RAZINI*", 2), ("ON INSTAGRAM", 2), ("CALLED IT.", 2), ("A !MYSTERIOUS!", 2), ("!BOOK!.", 1)])

# ------------------------------------------------------------------ 5 · new here? (the Day 18 take): Zero on the wall, Minus beside him with the book · 6 · 109 likes: 1,140 XP
NOW = WALL22()
a, b = T[5] - 0.06, W(5, 4) - 0.06
scut(a, b, *ZWALL, 270, 600, 96, 104, NOW, cy=760)
cards.append({'type': 'intro', 't0': round(W(5, 2) - 0.05, 2), 't1': round(b, 2), 'y': 330, 'name': 'ZERO', 'sub': "THE GOBLIN. THAT'S ME.", 'col': '#c9a6ff', 'side': 'left'})
kfx(a + 0.08, 'whoosh-medium-medium', 0.6); fxg(W(5, 2) - 0.05, 'impact', 0.4)
c = T[6] - 0.06
scut(b, c, *GW(0, 6.0, 3.2), 270, 560, 20, 22, NOW, cy=820)
cards.append({'type': 'rules', 't0': round(W(5, 5) - 0.05, 2), 't1': round(c - 0.05, 2), 'y': 320, 'head': 'THE RULES', 'r1': '1 LIKE OR 1 FOLLOW = +1 XP', 's1': 'ZERO GROWS WITH YOU',
              'r2': 'TOP COMMENT = MY NEXT MOVE', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
kfx(b + 0.09, 'whoosh-fast-medium', 0.6); fxg(W(5, 5) - 0.05, 'pop', 0.5)
capt(5, [("NEW HERE?", 2), ("I'M *ZERO*.", 2), ("EVERY *LIKE*", 2), ("AND EVERY *FOLLOW*", 3), ("MAKES ME STRONGER.", 3), ("THE *TOP COMMENT*", 3), ("BUILDS MY DUNGEON.", 3)])
a, b = T[6] - 0.06, T[7] - 0.06
tL = W(6, 0) - 0.05; tX = W(6, 4) - 0.05
scut(a, b, *ZWALL, 270, 600, 84, 92, M(NOW, zglow=K((a, 0.4), (tX, 0.4), (tX + 0.4, 1), (b, 0.8))), cy=760, shakes=[[round(tX - a, 2), 3]])
cards.append({'type': 'count', 't0': round(tL, 2), 't1': round(tX - 0.08, 2), 'y': 300, 'n': 109, 'from': 0, 'dur': 0.9, 'suffix': '', 'sub': 'LIKES', 'color': '#ff6a8a'})
cards.append({'type': 'pill', 't0': round(tX, 2), 't1': round(b - 0.05, 2), 'y': 300, 'text': '1,140 / 2,000 XP', 'sub': '+109 XP', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(tL, 'ding', 0.6); fxg(tL + 0.05, 'sparkle', 0.5); fxg(tX, 'impact', 0.7); fxg(tX + 0.1, 'sparkle', 0.6); flash(tX, 0.3)
capt(6, [("*109* LIKES.", 4), ("*1,140* XP!", 7)])

# ------------------------------------------------------------------ 7 · the book has a keyhole (cut-in), so does Minus (on the wall, a red thread between the two); then no voice for 2.7 s:
#                                                                      the lock turns, the cover cracks with light, the book opens, the pages fly, THE CLUE stays 0.5 s (the Legendary Hero, a red keyhole on his chest), chapter I
a = T[7] - 0.06; tKh = W(7, 4) - 0.06; tSo = W(7, 5) - 0.12; e7 = END(7); tU = round(e7 + 0.55, 2); tOp = round((tU + 0.75) * 30) / 30; tc = round(tOp + 0.62, 3); tCh = round(tc + 0.5, 3); b = T[8] - 0.06
ccut(a, tSo, 1, dict(bkKey=K((a, 0.6), (tKh, 0.6), (tKh + 0.2, 1)), bkRune=1), z0=1.3, z1=1.62, x0=0, y0=-20, x1=24, y1=-26, cy=742)
S7 = WALL22(bkH=0, mnF=1, mnKey=K((tSo, 0.2), (tSo + 0.35, 1)), bkGA=1, bkGx=1.95, bkGz=7.72, bkBeam=K((e7 - 0.2, 0), (e7 + 0.4, 1)), bkGw=K((tSo, 0.6), (e7 + 0.4, 1)))
scut(tSo, tU, *GW(1.42, 1.75, 7.55), 270, 560, 118, 136, S7, cy=800, shakes=[[round(e7 + 0.4 - tSo, 2), 2]])
ccut(tU, tOp, 1, dict(bkKey=1, bkRune=1, bkTurn=K((tU + 0.06, 0), (tU + 0.4, 1, 'back')), bkCrk=K((tU + 0.34, 0), (tOp, 1))), z0=1.55, z1=1.9, x0=24, y0=-26, cy=742, shakes=[[0.36, 4]])
tSoM = W(8, 3) - 0.28                                                                      # "so Minus..."
OPEN = dict(bkO=1, bkSil=1, bkKey=0.2, bkFlip=K((tOp, 0), (tc - 0.02, 5, 'linear'), (tCh, 5), (tCh + 0.3, 7, 'linear')), bkPg=K((tOp, 1), (tCh + 0.14, 1), (tCh + 0.15, 2)),
            bkCa=K((tOp, 0), (tc - 0.14, 0), (tc - 0.02, 1), (tCh, 1), (tCh + 0.04, 0), (tCh + 0.26, 0), (tCh + 0.4, 1)), bkInk=K((tCh + 0.4, 0), (W(8, 2) + 0.5, 1)),
            anImp=K((tOp, 2), (tOp + 0.066, 2), (tOp + 0.067, 3), (tOp + 0.1, 3), (tOp + 0.101, 0)), anSx=270, anSy=440)
ccut(tOp, tSoM, 1, OPEN, z0=1.04, z1=1.13, x0=0, y0=-12, cy=742, shakes=[[0.0, 6]])
cards.append({'type': 'pill', 't0': round(W(8, 2) - 0.05, 2), 't1': round(tSoM - 0.05, 2), 'y': 182, 'text': 'CHAPTER 1: BARRIERS', 'sub': 'MAGIC BY @_NIK_RAZINI_', 'border': '#b48cff', 'color': '#d6c4ff'})
fxg(a + 0.05, 'orb', 0.5); fxg(tKh, 'heartbeat', 0.7); fxg(tSo, 'heartbeat', 0.6); kfx(tSo + 0.05, 'whoosh-fast-soft', 0.5); fxg(e7 - 0.2, 'zap', 0.25); kfx(e7 + 0.4, 'shimmer-short-bright', 0.5)
kfx(tU + 0.01, 'whoosh-fast-medium', 0.5); fxg(tU + 0.38, 'lockclick', 1.0); kfx(tU + 0.4, 'cinematic-metal-big', 0.8); kfx(tOp, 'riser-1s-strong', 0.9); fxg(tU + 0.4, 'crack', 0.6)
kfx(tOp, 'cinematic-drum-big', 2.6); kfx(tOp, 'boom-hit-strong', 2.0); kfx(tOp + 0.02, 'shimmer-long-bright', 1.0); flash(tOp + 0.1, 0.35)
for i in range(5): kfx(tOp + 0.1 + i * 0.105, 'foley-paper-touch' if i % 2 else 'appear-flip-quick', 0.75)
fxg(tc, 'heartbeat', 0.4); fxg(tc + 0.02, 'zap', 0.12)
for i in range(2): kfx(tCh + 0.06 + i * 0.13, 'appear-flip-quick' if i else 'foley-paper-touch', 0.75)
kfx(tCh + 0.42, 'writing-pen-draw', 0.5); fxg(W(8, 2), 'impact', 0.5); kfx(W(8, 2) + 0.05, 'shimmer-medium-sparkle', 0.5)
capt(7, [("THE BOOK HAS", 3), ("A !KEYHOLE!.", 2), ("SO DOES", 2), ("*MINUS*.", 1)])

# ------------------------------------------------------------------ 8 · chapter I: barriers. A cut-in slides over the gate, Minus rises over the wall and casts: a dome of hexagons over the whole dungeon (the spectacle)
tPut = W(8, 5) - 0.06; tD = round(tPut + 1.5, 2); b = T[9] - 0.06
UP = dict(mnG=0, mnQ=1, mnFly=1, mnBob=1, mnF=-1, bkH=1, bkHO=1)
R8 = WALL22(**UP, mnQx=K((tSoM, 0.95), (tPut, 0.25)), mnQy=K((tSoM, 1.75), (tPut, 2.1)), mnQz=K((tSoM, 7.3), (tPut + 0.2, 9.9)), mnCast=K((tSoM, 0.3), (tPut, 1)),
            ciA=K((tSoM, 1), (tPut - 0.14, 1), (tPut - 0.02, 0)), ciU=K((tSoM, 0), (tSoM + 0.34, 1)))
scut(tSoM, tPut, *GW(0.5, 2.0, 8.6), 270, 520, 50, 44, R8, cy=830)
AIR = dict(UP, mnQx=0.25, mnQy=2.1, mnQz=9.9, mnCast=1)
DM = WALL22(**AIR, brA=K((tPut, 0), (tD, 1, 'linear')), brFl=K((tD - 0.12, 0), (tD, 1), (tD + 0.24, 0)), zpop=K((tD - 0.3, 1), (tD - 0.1, 1.12), (tD + 0.2, 1)))
scut(tPut, tD + 0.25, *GW(0.3, 2.0, 8.8), 270, 520, 44, 17.2, DM, cy=830, end=(*GW(0, 4.5, 4.3), 270, 540), shakes=[[0.0, 4], [round(tD - tPut, 2), 6]])
scut(tD + 0.25, b, *GW(0, 4.5, 4.3), 270, 540, 17.2, 16.6, WALL22(**AIR, **DOME), cy=830)
cards.append({'type': 'pill', 't0': round(tD + 0.1, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'THE BARRIER', 'sub': 'OVER THE WHOLE DUNGEON', 'border': '#b48cff', 'color': '#d6c4ff'})
kfx(tSoM + 0.2, 'whoosh-medium-hard', 0.8); fxg(tSoM + 0.3, 'shing', 0.6); kfx(tD, 'riser-2s-strong', 1.1); kfx(tPut, 'whoosh-slow-hard', 0.7); fxg(tPut, 'orb', 0.7)
kfx(tD, 'boom-drop-medium', 2.6); kfx(tD, 'cinematic-drum-big', 1.8); kfx(tD + 0.02, 'shimmer-long-sparkle', 1.1); fxg(tD, 'shing', 0.5); flash(tD, 0.45)
capt(8, [("*CHAPTER 1*:", 2), ("!BARRIERS!.", 1), ("SO *MINUS*", 2), ("PUT ONE...", 2), ("OVER MY *WHOLE*", 3), ("*DUNGEON*.", 1)])

# ------------------------------------------------------------------ 9 · far away the Legendary Hero saw it; he draws a bow, one shot; the arrow in flight (cut-in, speed lines);
#                                                                      it hits the barrier (impact frames: white, negative, black) and shatters · 10 · "It shattered." then almost silence
VST20 = dict(dg=1, dgVista=1, tilt23=0, fg23='dust', fgn23=0.5)
def vcut20(t0, t1, z0, z1, st=None, y0=0, y1=0, **kw): cut(t0, [[0, 0, y0, z0], [round(t1 - t0, 3), 0, y1, z1, 'sine']], night=0, noHud=True, drift=5, push=0, set=dict(VST20, **(st or {})), **kw)
a = T[9] - 0.06; tSaw = W(9, 5) - 0.08; tAnd = W(9, 7) - 0.14; e9 = END(9); tRel = round(e9 + 0.15, 2); tFl = round(tRel + 0.42, 2); tG = round(e9 + 1.55, 2); tHit = round((e9 + 1.95) * 30) / 30; b = T[10] - 0.06
vcut20(a, tAnd, 1.08, 1.26, dict(lgGlow=1, lgDome=1, lgEyes=K((a, 0.25), (tSaw, 0.25), (tSaw + 0.2, 1))), y0=6, y1=20, cy=775)
cards.append({'type': 'pill', 't0': round(W(9, 2), 2), 't1': round(tAnd - 0.1, 2), 'y': 150, 'text': 'THE LEGENDARY HERO', 'sub': 'HE SAW IT', 'border': '#ef5a4a', 'color': '#ffd43b'})
VB = dict(VST20, lgGlow=1, lgDome=1, lgEyes=1, lgBow=1, lgShot=K((tRel, 0), (tRel + 0.5, 1, 'linear')))
cut(tAnd, [[0, 54, 20, 1.2], [round(tFl - tAnd, 3), 64, 26, 1.32, 'sine']], night=0, noHud=True, drift=4, push=0, set=VB, cy=775, shakes=[[round(tRel - tAnd, 2), 3]])
ccut(tFl, tG, 2, dict(arZ=K((tFl, 0), (tG, 1, 'linear')), anSpd=0.9, anSx=432, anSy=652), z0=1.02, z1=1.3, x0=-20, y0=10, x1=-36, y1=0, cy=830, shakes=[[0.0, 3]])
tI = [tHit, tHit + 2 / 30, tHit + 4 / 30, tHit + 5 / 30]
G9 = WALL22(**AIR, **DOME, arU=K((tG, 0.3), (tHit, 1, 'linear')), brHit=K((tHit, 0), (tHit + 1.3, 1)), arBrk=K((tHit, 0), (tHit + 1.25, 1)), brFl=K((tHit, 1), (tHit + 0.4, 0)),
            anImp=K((tG, 0), (tI[0] - 0.002, 0), (tI[0], 2), (tI[1] - 0.002, 2), (tI[1], 1), (tI[2] - 0.002, 1), (tI[2], 3), (tI[3] - 0.002, 3), (tI[3], 0)), anSx=HITP[0], anSy=HITP[1])
tQ = round(END(10) + 0.3, 2)
scut(tG, tQ, *GW(-5.46, 7.45, 7.245), 340, 540, 27, 24.5, G9, cy=830, end=(*GW(-2.4, 5.6, 5.6), 270, 520), shakes=[[round(tHit - tG, 2), 9], [round(tHit - tG + 0.3, 2), 4]])
c = T[11] - 0.06                                                                           # almost silence: Minus shuts the book and grins, Zero stares
scut(tQ, c, *ZWALL, 270, 600, 84, 90, WALL22(**DOME, bkH=1, bkHO=K((tQ, 1), (tQ + 0.3, 1), (tQ + 0.36, 0)), mnGrin=K((tQ, 0.4), (tQ + 0.5, 1)), zpop=K((tQ, 1.1), (tQ + 0.4, 1))), cy=760)
fxg(a + 0.1, 'whoosh', 0.5); fxg(tSaw, 'shing', 0.6); fxg(tSaw + 0.25, 'horn', 0.5); flash(tSaw, 0.15); kfx(tAnd + 0.05, 'whoosh-fast-medium', 0.5); kfx(tAnd + 0.25, 'transform-stretch', 0.35)
kfx(tRel, 'zip-out-hard', 0.9); kfx(tRel, 'swish-hard', 0.8); fxg(tRel, 'zap', 0.2); kfx(tFl, 'whoosh-slow-hard', 0.8); kfx(tHit, 'riser-1s-strong', 1.2); fxg(tFl + 0.1, 'heartbeat', 0.6); fxg(tFl + 0.75, 'heartbeat', 0.7)
kfx(tHit, 'cinematic-thunder-big', 2.6); kfx(tHit, 'impact-deep-hard', 2.6); kfx(tHit + 0.03, 'cinematic-metal-big', 1.1); kfx(tHit + 0.08, 'appear-burst', 1.5); kfx(tHit + 0.12, 'shimmer-long-bright', 1.1); flash(tHit + 6 / 30, 0.3)
kfx(tQ + 0.36, 'foley-wood-touch', 0.9); fxg(tQ + 0.36, 'thud2', 0.6)
capt(9, [("FAR AWAY,", 2), ("THE !LEGENDARY HERO!", 3), ("SAW IT.", 2), ("AND HE TOOK", 3), ("!1 SHOT!.", 2)])
capt(10, [("IT !SHATTERED!.", 2)])

# ------------------------------------------------------------------ 11 · three chapters are still locked: space, reality, chaos (cut-in: the seals light one by one, their keyholes glint). Every chapter needs a key: Zero's red key glints
a = T[11] - 0.06; tS, tR, tC = W(11, 5) - 0.06, W(11, 6) - 0.06, W(11, 7) - 0.06; tAn = W(11, 8) - 0.1; tKey = W(11, 11) - 0.1; b = T[12] - 0.06
CH = dict(bkO=1, bkSil=1, bkKey=0.2, bkFlip=K((a, 7), (a + 0.24, 8, 'linear')), bkPg=3, bkCa=K((a, 0), (a + 0.2, 0), (a + 0.34, 1)), bkL1=K((tS, 0), (tS + 0.4, 1)), bkL2=K((tR, 0), (tR + 0.4, 1)), bkL3=K((tC, 0), (tC + 0.4, 1)),
          bkGlint=K((tAn, 0), (tKey + 0.1, 1, 'linear')))
ccut(a, tKey, 1, CH, z0=1.1, z1=1.22, x0=30, y0=-10, x1=44, cy=746, shakes=[[round(tS - a, 2), 2], [round(tR - a, 2), 2], [round(tC - a, 2), 3]])
scut(tKey, b, *GW(0.25, 1.75, 7.9), 270, 600, 104, 118, WALL22(**DOME, zKeyG=K((tKey + 0.12, 0), (tKey + 0.3, 1), (b, 0.7)), zglow=1, mnGrin=0.4), cy=770)
kfx(a + 0.06, 'appear-flip-quick', 0.8); fxg(W(11, 4), 'chain', 0.5)
for tt, nm in ((tS, 'shimmer-short-soft'), (tR, 'shimmer-short-bright'), (tC, 'shimmer-short-sparkle')): fxg(tt, 'ding', 0.6); kfx(tt + 0.02, nm, 0.6); fxg(tt, 'lockclick', 0.5)
fxg(tC, 'growl_low', 0.5); fxg(tAn + 0.2, 'tick', 0.4); fxg(tAn + 0.5, 'tick', 0.4); fxg(tAn + 0.8, 'tick', 0.4); fxg(tKey + 0.12, 'shing', 0.7); kfx(tKey + 0.14, 'shimmer-medium-sparkle', 0.6)
capt(11, [("*3 CHAPTERS*", 2), ("ARE STILL !LOCKED!.", 3), ("*SPACE*.", 1), ("*REALITY*.", 1), ("!CHAOS!.", 1), ("AND EVERY CHAPTER", 3), ("NEEDS A !KEY!.", 3)])

# ------------------------------------------------------------------ 12 · one day left: tomorrow he arrives · 13 · the vote: space, reality or chaos? · 14 · new here? follow
a = T[12] - 0.06; tOne = W(12, 2) + 0.05; tTm = W(12, 3) - 0.08; b = T[13] - 0.06
vcut20(a, b, 1.16, 1.42, dict(lgGlow=1, lgEyes=1, lgDome=1), y0=12, y1=30, cy=775)
cards.append({'type': 'herobox', 't0': round(a + 0.1, 2), 't1': round(b - 0.1, 2), 'y': 205, 'from': 2, 'to': 1, 'flipAt': round(tOne - a - 0.1, 2), 'label0': 'HE ARRIVES IN', 'unit0': 'DAYS', 'unit': 'DAY LEFT'})
fxg(a + 0.1, 'pop', 0.5); fxg(tOne, 'tick', 0.6); kfx(tOne + 0.02, 'boom-hit-strong', 0.9); flash(tOne, 0.3); fxg(tTm, 'horn', 0.5); fxg(W(12, 5), 'heartbeat', 0.6)
capt(12, [("!1 DAY! LEFT.", 3), ("TOMORROW...", 1), ("HE !ARRIVES!.", 2)])
D = round(END(14) + 2.6, 2)
a = T[13] - 0.06; d_ = T[14] - 0.06
END22 = WALL22(**DOME, bkH=1, bkHO=1)
scut(a, d_, *GW(0.4, 2.6, 5.6), 270, 620, 40, 33, M(END22, mnCast=0.5), cy=830)
cards.append({'type': 'vote', 't0': round(W(13, 1) - 0.05, 2), 't1': round(d_ - 0.05, 2), 'y': 300, 's': 0.8, 'l1': 'WHICH CHAPTER FIRST?', 'l2': '*SPACE, REALITY OR CHAOS?*', 'pill': 'MOST LIKED COMMENT WINS'})
fxg(W(13, 1) - 0.05, 'impact', 0.5); fxg(W(13, 7), 'ding', 0.4); fxg(W(13, 8), 'ding', 0.4); fxg(W(13, 10), 'ding', 0.4)
capt(13, [("SO WHICH *CHAPTER*", 3), ("DOES *MINUS*", 2), ("OPEN FIRST?", 2), ("*SPACE*,", 1), ("*REALITY*,", 1), ("OR !CHAOS!?", 2), ("*YOU* DECIDE.", 2), ("THE MOST LIKED", 3), ("COMMENT WINS.", 2)])
scut(d_, D, *GW(-1.2, 6.2, 4.0), 270, 560, 17.6, 18.4, M(END22), cy=760)
cards.append({'type': 'rules', 't0': round(T[14] - 0.05, 2), 't1': round(END(14) + 0.25, 2), 'y': 320, 'head': 'NEW HERE?', 'r1': '1 LIKE OR 1 FOLLOW = +1 XP', 's1': 'ZERO GROWS WITH YOU',
              'r2': 'TOP COMMENT = MY NEXT MOVE', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
cards.append({'type': 'endcard', 't0': round(END(14) + 0.3, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 22', 'pill': 'FOLLOW FOR DAY 23'})
fxg(T[14] - 0.05, 'pop', 0.5); fxg(END(14) + 0.3, 'impact', 0.6)
capt(14, [("NEW HERE?", 2), ("*FOLLOW*.", 1), ("TOMORROW,", 1), ("*YOU* DECIDE.", 2)])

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



MUS = [[0, 'hook'], [S(2), 'build'], [S(5), 'hook'], [S(7), 'silence'], [round(tOp, 2), 'battle'], [round(T[9] - 0.05, 2), 'build'], [round(tRel, 2), 'silence'], [S(11), 'build'], [S(12), 'sad'], [S(13), 'hook'], [round(T[14] - 0.05, 2), 'end']]
caps.sort(key=lambda c_: c_['t0'])
for cd in cards:
    if cd and cd.get('type') == 'intro':
        for c_ in caps:
            if c_['t0'] < cd['t0'] < c_['t1']: c_['t1'] = round(cd['t0'] - 0.04, 2)
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
CLOCK = holds([[0, '11:38 PM'], [round(T[5], 2), '11:47 PM'], [round(T[7], 2), '11:55 PM'], [round(T[9], 2), '11:58 PM'], [round(T[12], 2), '11:59 PM'], [round(END(14) + 0.3, 2), '12:00 AM'], [D, '12:00 AM']])
assert tCh < T[8] - 0.06, ('the clue must end before the next line', tCh, T[8])
assert all(a_['t1'] <= b_['t0'] + 0.01 for a_, b_ in zip(caps, caps[1:])), 'captions overlap'
ep = {
    'name': 'Infinite Dungeon · Day 22 · The Book', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': 0, 'to': D, 'day': 22, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 25, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 1031], [round(tX, 2), 1031], [round(tX + 1.2, 2), 1140]], 'clock': CLOCK,
            'villagers': [[0, 29]],
            'houses': [[0, 25]], 'dragon': [[0, 2], [round(tOne, 2), 2], [round(tOne + 0.05, 2), 1]], 'rules': [[0, 4]],
            'deltas': [{'t0': round(tX + 0.1, 2), 'text': '+109 XP', 'color': '#8cff9a', 'at': 'xp'}]},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'groove', 'bpm': 92, 'key': 'D', 'gain': 0.35, 'duck': 0.67, 'sections': MUS}, 'amb': [], 'sfx': sorted(sfx), 'voice': VOICE},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in ORDER: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
print('xp', round(tX, 2), 'unlock', round(tU, 2), 'open', round(tOp, 2), 'clue', round(tc, 2), '-', round(tCh, 2), 'cut-in', round(tSoM, 2), 'cast', round(tPut, 2), 'dome', round(tD, 2), 'bow', round(tAnd, 2), 'release', round(tRel, 2), 'flight', round(tFl, 2), 'hit', round(tHit, 2), 'quiet', round(tQ, 2), 'one', round(tOne, 2))
