"""Infinite Dungeon · Day 24 · "Evolution" (1 Jan 2027). See README.md, section Jour 24.
python3 -I tools/make_dungeon24.py  ->  episodes/dungeon24/episode.json
"""
import json, math, os, sys
def M(*ds, **kw):
    o = {}
    for d_ in ds: o.update(d_)
    o.update(kw); return o

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'dungeon24'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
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

# ================================================================== Day 24 · Evolution (chaos makes every creature evolve, the Legendary Hero runs). 19 takes, one voice.
import math
ORDER = list(range(1, 20))
GAP = {1: 0.35, 2: 0.35, 3: 0.95, 4: 0.35, 5: 1.95, 6: 0.72, 7: 0.72, 8: 0.8, 9: 0.9, 10: 3.25, 11: 1.75, 12: 0.75, 13: 1.1, 14: 1.15, 15: 5.0, 16: 0.35, 17: 3.4, 18: 0.4}       # the silence after each take
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
T = {1: 0.5}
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

# ------------------------------------------------------------------ Day 23: the Legendary Hero arrives (engine/parts/dungeon_hero.js)
LB = -39.18                                                                               # the floor of the labyrinth and of its long corridor
OUT23 = lambda *ds, **kw: WALL22(**M(dict(bkHO=0, mnGrin=0.3), *ds, kw))                  # outside: Zero and Minus on the wall
IN23 = lambda *ds, **kw: CAVE22(**M(dict(mnOut=1), *ds, kw))                              # inside: Minus is not in the gold cave any more
NOD = dict(brA=0)                                                                         # the barrier is gone
HOUT = dict(lhA=1, lhRoom=0, lhS=0.2, lhBack=1)                                            # the hero outside, seen from behind
def ccut3(t0, t1, mode, st=None, z0=1.0, z1=1.06, x0=0, y0=0, x1=None, y1=None, **kw):       # a flat cut-in of Day 23 (cn23: 1 the sword on the Heart, 2 the hero, 3 the clash, 4 the key)
    cut(t0, [[0, x0, y0, z0], [round(t1 - t0, 3), x0 if x1 is None else x1, y0 if y1 is None else y1, z1, 'sine']], night=0, noHud=kw.pop('noHud', True), drift=kw.pop('drift', 2), push=0, set=dict(CINE, cn23=mode, **(st or {})), **kw)
def IMP(t_, n2=2, n3=1): return K((t_ - 0.002, 0), (t_, 2), (t_ + n2 / 30 - 0.002, 2), (t_ + n2 / 30, 3), (t_ + (n2 + n3) / 30 - 0.002, 3), (t_ + (n2 + n3) / 30, 0))     # impact frames: white, then black
F30 = lambda t_: round(round(t_ * 30) / 30, 4)
SEGS = {}
def seg(name, a_, b_): SEGS[name] = (len(cuts) - 1, a_, b_)                                # the last cut, to play backwards later
def rev(name, r0, r1, extra=None):                                                         # that cut, backwards, between r0 and r1, with the rewind overlay
    i_, a_, b_ = SEGS[name]; t0_, cam_, kw_ = cuts[i_]; s_ = (r1 - r0) / (b_ - a_); tau = lambda t_: r0 + (b_ - t_) * s_
    keys = sorted([[round(max(0.0, (b_ - a_ - k_[0]) * s_), 3)] + list(k_[1:4]) for k_ in cam_ if k_[0] <= b_ - a_ + 1e-6] or [[0] + list(cam_[-1][1:4])], key=lambda k_: k_[0])
    if keys[0][0] > 0: keys.insert(0, [0] + keys[0][1:4])
    keys = [k_ + (['linear'] if j else []) for j, k_ in enumerate(keys)]
    kw_ = dict(kw_); st = dict(kw_.pop('set', {}))
    for k_, v in list(st.items()):
        if isinstance(v, tuple) and v[0] == 'keys': st[k_] = ('keys', sorted([[round(tau(q_[0]), 3), q_[1]] for q_ in v[1]], key=lambda q_: q_[0]))
        elif isinstance(v, tuple) and v[0] == 'ramp': st[k_] = ('keys', [[round(tau(v[2]), 3), v[4]], [round(tau(v[1]), 3), v[3]]])
    st.update(dict(rw23=1, anImp=0, anSpd=0), **(extra or {})); kw_.pop('shakes', None); kw_['set'] = st; kw_['drift'] = 0; cuts.append((round(r0, 3), keys, kw_))
HC23 = (-49.6, -3.3)                                                                       # the Heart
HD, MD, MB = (-46.4, -3.2), (-48.1, -3.2, 1.5), (-46.2, -3.2, 3.4)                         # the duel: the hero, Minus in the air in front of the Heart, Minus over him (a point (x, y) of the room shows only if x - y < -42.6)
HS = (-47.95, -3.05)                                                                       # the hero at the Heart
ZD = (-51.3, -3.3)                                                                         # Zero, left of the Heart
MDN = (-46.9, -2.0)                                                                        # Minus on the floor

# ------------------------------------------------------------------ Day 24: the evolutions (engine/parts/dungeon_evo.js)
def ccut4(t0, t1, mode, st=None, z0=1.0, z1=1.06, x0=0, y0=0, x1=None, y1=None, **kw):       # a flat cut-in of Day 24 (cn24: 1 the chase, 2 two keys, 3 Zero evolves, 4 the blade caught, 5 the locks)
    cut(t0, [[0, x0, y0, z0], [round(t1 - t0, 3), x0 if x1 is None else x1, y0 if y1 is None else y1, z1, 'sine']], night=0, noHud=kw.pop('noHud', True), drift=kw.pop('drift', 2), push=0, set=dict(CINE, cn24=mode, **(st or {})), **kw)
ORC = dict(zorc=1, crB=0, bdSh=0, bdA=0, zfear=0)                                           # Zero, the ORC KING (the crown is his own, One waits somewhere else)
EVO = dict(evSl=1, evSk=1, evMn=1, evHy=1, evK=1)                                          # every creature, evolved
SLP = [-1.55, -1.6, -13.9, -0.8, -2.5, -13.9, -2.5, -0.85, -13.9]                          # the three slimes
def ev(t0, key, pts, R=1.0, d=1.15):                                                       # a column of chaos over the points, the creature changes in the white of it -> (state, the instant of the swap)
    return {key: K((t0 + 0.44 * d, 0), (t0 + 0.445 * d, 0.5001), (t0 + 0.445 * d + 0.34, 1)), 'evA': K((t0, 0), (t0 + d, 1, 'linear')), 'evP': [round(v, 3) for v in pts], 'evR': R}, round(t0 + 0.45 * d, 3)
# ------------------------------------------------------------------ 1 · cold open: the Legendary Hero RUNS, every monster of the dungeon behind him (flat cut-in); "never runs": the calm walk of yesterday
t1b = W(1, 3) - 0.1; t1c = W(1, 5) - 0.08; t1r = W(1, 7) - 0.04; b = T[2] - 0.06
ccut4(0.0, t1b, 1, dict(chNear=K((0, 0.0), (t1b, 0.6))), z0=1.0, z1=1.07, cy=740, shakes=[[0.0, 4], [0.55, 4], [1.1, 4]])
ccut3(t1b, t1c, 2, dict(hfBg=1, hfWalk=1), z0=0.74, z1=0.82, x0=-30, y0=150, y1=168, cy=800)
ccut4(t1c, b, 1, dict(chNear=K((t1c, 0.5), (b, 1.6)), anSpd=K((t1r, 0), (t1r + 0.05, 0.9)), anSx=400, anSy=560), z0=1.08, z1=1.22, x0=10, x1=26, cy=740, shakes=[[0.0, 5], [round(t1r - t1c, 2), 9]])
cards.append({'type': 'slam', 't0': -0.12, 't1': round(b - 0.1, 2), 'y': 196, 'l1': 'INFINITE DUNGEON · DAY 24', 'l2': 'NOW HE RUNS', 'size': 74, 'col2': '#ffd43b'})
fxg(0.0, 'roar', 1.0); fxg(0.02, 'march', 0.9); kfx(0.05, 'whoosh-fast-hard', 1.0); kfx(0.06, 'impact-deep-hard', 1.6); fxg(0.5, 'march', 0.8); fxg(0.7, 'growl_low', 0.7); fxg(1.0, 'heartbeat', 0.9); kfx(t1b, 'whoosh-fast-medium', 0.7); fxg(t1b + 0.1, 'march', 0.4)
kfx(t1c, 'whoosh-fast-hard', 1.0); fxg(t1c + 0.02, 'roar', 0.9); fxg(t1c + 0.05, 'march', 1.0); kfx(t1r, 'riser-1s-strong', 1.0); kfx(t1r, 'cinematic-slam-big', 2.0); fxg(t1r + 0.1, 'growl', 0.7); flash(t1r, 0.25)
capt(1, [("THE *LEGENDARY HERO*", 3), ("NEVER !RUNS!.", 2), ("TONIGHT...", 1), ("HE !RAN!.", 2)])

# ------------------------------------------------------------------ 2 · Instagram, jacopo.dm12: every creature in the dungeon evolves, even Zero (chaos is open since yesterday: this is the answer to the vote)
a = T[2] - 0.06; tHud = a; t2b = W(2, 8) - 0.1; t2c = W(2, 14) - 0.14; b = T[3] - 0.06
PG5 = dict(bkO=1, bkSil=0, bkKey=0.2, bkPg=5, bkCa=1, bkL2=1, bkUn2=1, bkL3=1, bkUn3=1)                 # the page of the chapters, as yesterday left it: REALITY and CHAOS are open
NEW = OUT23(DOME, HOUT, lhD=14.5, k23A=1, zKey=0)
ccut(a, t2b, 1, M(PG5), z0=1.2, z1=1.5, x0=52, y0=-96, x1=92, y1=-40, cy=800)
scut(t2b, t2c, *PZ(108, 0.4), 270, 560, 15.5, 17.5, IN23(), cy=850)
cards.append({'type': 'comment', 't0': round(W(2, 0) - 0.05, 2), 't1': round(t2c - 0.04, 2), 'y': 236, 'user': 'jacopo.dm12', 'plat': 'INSTAGRAM', 'likes': 50, 'text': 'Make every creature in the daungeon evolve,even Zero'})
scut(t2c, b, *ZWALL, 270, 600, 92, 102, M(NEW, zmouth=3, zears=-1, zfear=0.6, zlooky=-1, mnGrin=K((t2c, 0), (t2c + 0.3, 0.8))), cy=790, shakes=[[0.05, 3]])
fxg(a + 0.05, 'orb', 0.6); fxg(W(2, 0) - 0.05, 'pop', 0.6); fxg(W(2, 6), 'growl_low', 0.7); fxg(W(2, 6) + 0.05, 'heartbeat', 0.8); kfx(t2b + 0.02, 'whoosh-medium-medium', 0.7); fxg(t2b + 0.3, 'rumble', 0.5); kfx(t2c + 0.02, 'whoosh-fast-medium', 0.6); fxg(t2c + 0.12, 'pop', 0.5)
capt(2, [("*JACOPO* ON", 2), ("INSTAGRAM TOLD ME", 3), ("WHAT !CHAOS! DOES:", 3), ("*EVERY* CREATURE", 2), ("IN MY DUNGEON", 3), ("!EVOLVES!.", 1), ("*EVEN ME*.", 2)])

# ------------------------------------------------------------------ 3 · TikTok, ED: two more keys, written by REALITY · 4 · one for the book, one for Minus
a = T[3] - 0.06; t3b = W(3, 4) - 0.1; tW3 = round(W(3, 7), 3); tK3 = round(WE(3, 11) + 0.1, 3); b = T[4] - 0.06; t4m = W(4, 4) - 0.1; e4 = T[5] - 0.06
scut(a, t3b, *ZWALL, 300, 610, 84, 92, M(NEW, zears=1, zlooky=0, zglow=0.6, mnGrin=0.6), cy=790)
ccut(t3b, tK3, 1, dict(bkO=1, bkSil=0, bkKey=0.2, bkPg=6, bkFlip=K((t3b, 8), (t3b + 0.24, 9, 'linear')), bkCa=K((t3b, 0), (t3b + 0.2, 0), (t3b + 0.32, 1)), rwS=K((t3b + 0.45, 0), (tW3, 1, 'linear')), rwW=K((tW3, 0), (tK3 - 0.06, 1, 'linear'))),
     z0=1.12, z1=1.3, x0=40, y0=-70, x1=72, y1=-76, cy=800, shakes=[[round(tK3 - t3b - 0.06, 2), 4]])
cards.append({'type': 'comment', 't0': round(W(3, 1) - 0.1, 2), 't1': round(tK3 - 0.05, 2), 'y': 226, 'user': 'ED', 'plat': 'TIKTOK', 'noAt': 1, 'likes': 4, 'text': 'We should use the reality magic to make 2 more keys one for the book and the other one for the keyhole in minus'})
ccut4(tK3, b, 2, dict(k2U=K((tK3, 0), (b, 0.9, 'linear'))), z0=1.0, z1=1.1, cy=800, shakes=[[0.3, 5]])
ccut(b, t4m, 1, M(PG5, bkUn1=K((b, 0.0), (t4m, 0.3, 'linear'))), z0=1.6, z1=1.72, x0=92, y0=-72, cy=800)
ccut4(t4m, e4, 5, dict(khIn=K((t4m, 0), (e4, 0.62)), khT=0, kh2=0), z0=1.0, z1=1.1, y0=-40, cy=800)
fxg(a + 0.05, 'whoosh', 0.4); fxg(W(3, 1) - 0.1, 'pop', 0.6); kfx(t3b + 0.04, 'props-page-turn', 0.9); kfx(t3b + 0.5, 'writing-marker-draw', 0.9); kfx(tW3, 'writing-pen-write', 1.0); kfx(tW3 + 0.5, 'writing-pen-write', 1.0)
kfx(tK3 + 0.3, 'riser-1s-strong', 0.9); kfx(tK3 + 0.3, 'cinematic-drum-big', 1.8); kfx(tK3 + 0.3, 'shimmer-long-bright', 1.1); fxg(tK3 + 0.32, 'ding', 0.8); flash(tK3, 0.25)
kfx(b + 0.02, 'zip-in-hard', 0.8); kfx(b + 0.55, 'mechanical-latch-heavy', 0.9); kfx(t4m + 0.02, 'whoosh-fast-medium', 0.7); fxg(t4m + 0.3, 'heartbeat', 0.9)
capt(3, [("AND *ED* ON", 3), ("TIKTOK:", 1), ("USE *REALITY* MAGIC", 3), ("TO MAKE", 2), ("*2 MORE KEYS*.", 3)])
capt(4, [("1 FOR *THE BOOK*.", 4), ("1 FOR !MINUS!.", 3)])

# ------------------------------------------------------------------ 5 · so I opened chaos: Zero raises the book's power; then, without a word, the wave over the gate and down the whole dungeon (the first spectacle)
a = T[5] - 0.06; tCw = F30(WE(5, 3) + 0.12); tCw2 = round(tCw + 0.8, 3); b = T[6] - 0.06
scut(a, tCw, *ZWALL, 270, 600, 90, 104, M(NEW, zears=1, zglow=K((a, 0.4), (tCw, 1)), zmouth=3, bkHO=1, mnCast=1, mnGrin=0.5), cy=790, shakes=[[round(tCw - a - 0.3, 2), 3]])
scut(tCw, tCw2, *GW(0, 5.2, 3.6), 270, 540, 19.5, 17.0, M(NEW, cwU=K((tCw, 0.01), (tCw + 1.15, 1, 'linear')), cwP=list(GW(0, 1.75, 7.2)), bkHO=1, mnCast=1, zmouth=3, anImp=IMP(tCw), anSx=270, anSy=330, brFl=K((tCw, 0), (tCw + 0.15, 1), (tCw + 0.6, 0))), cy=840, shakes=[[0.0, 10], [0.4, 6]])
scut(tCw2, b, *PZ(117, -2), 270, 520, 15.0, 13.2, IN23(cwU=K((tCw2 + 0.04, 0.01), (tCw2 + 1.25, 1, 'linear')), cwP=[-6.0, -6.0, -14.0]), cy=850, shakes=[[0.0, 8], [0.45, 6]])
fxg(a + 0.1, 'orb', 0.6); kfx(tCw, 'riser-2s-strong', 1.3); kfx(tCw, 'cinematic-thunder-massive', 2.6); kfx(tCw, 'impact-deep-hard', 2.2); kfx(tCw + 0.03, 'digital-corrupt', 1.0); kfx(tCw + 0.1, 'faller-2s-strong', 0.9); fxg(tCw + 0.3, 'rumble', 0.9); kfx(tCw2, 'cinematic-slam-big', 1.8); fxg(tCw2 + 0.1, 'zap', 0.5); fxg(tCw2 + 0.5, 'zap', 0.4); fxg(tCw2 + 0.3, 'growl_low', 0.8); flash(tCw + 0.1, 0.45)
capt(5, [("SO I OPENED", 3), ("!CHAOS!.", 1)])

# ------------------------------------------------------------------ 6-9 · my slimes, my skeletons, my Minotaur, my hydra: a column of chaos, a white flash, and what comes out of it
def evo(k, key, pts, R, cam, z0, z1, st, name, by, col, snd, cap, sx=270, sy=560, d=1.15):
    a_ = T[k] - 0.06; b_ = T[k + 1] - 0.06; e_, ts = ev(W(k, 1) + 0.02, key, pts, R, d)
    scut(a_, b_, *cam, sx, sy, z0, z1, M(st, e_), cy=850, shakes=[[round(ts - a_, 2), 7]])
    cards.append({'type': 'pill', 't0': round(ts + 0.1, 2), 't1': round(b_ - 0.04, 2), 'y': 228, 'text': name, 'sub': by, 'border': col, 'color': col})
    kfx(a_ + 0.02, 'whoosh-fast-medium', 0.7); fxg(W(k, 1) + 0.02, 'zap', 0.4); kfx(ts, 'cinematic-drum-big', 2.0); kfx(ts, 'impact-heavy-hard', 1.3); kfx(ts + 0.02, 'shimmer-short-bright', 0.8); fxg(ts + 0.1, snd, 1.0); flash(ts, 0.3); capt(k, cap); return ts
IX = lambda *ds, **kw: IN23(*ds, kw)
evo(6, 'evSl', SLP, 1.15, (-1.62, -1.65, -13.2), 62, 82, IX(dgHatch=1, slLook=-1, slMouth=1), 'THE SLIME KINGS', 'THE PIT · BY @LIGON_M70', '#8cff9a', 'growl', [("MY *SLIMES*.", 2)])
SKQ = [v for u_ in (118.2, 120.4, 122.6) for v in PZ(u_)]
evo(7, 'evSk', SKQ, 1.5, PZ(119.4, 1.1), 46, 56, IX(EVO, evSk=0, evMn=0, evHy=0, nCast=1), 'THE REAPERS', 'THE NECROMANCER · BY @AXEV03', '#8cff9a', 'ghost', [("MY *SKELETONS*.", 2)])
MQ = dict(mnPath=[-40.6, -0.35, -37.0, -0.35], mnf=1, mnRise=1)
evo(8, 'evMn', [-40.6, -0.35, LB], 1.7, (-40.2, -0.35, LB + 1.9), 56, 63, IX(EVO, MQ, evMn=0, evHy=0, mnU=0, mnRoar=K((T[8] + 0.9, 0), (T[8] + 1.15, 1)), mnSteam=1, mnEye=1), 'THE LAVA MINOTAUR', 'THE LABYRINTH · BY ED (TIKTOK)', '#ff9a4a', 'roar', [("MY *MINOTAUR*.", 2)])
evo(9, 'evHy', [-37.6, -2.6, HZF + 0.6], 2.6, (-37.4, -2.8, HZF + 2.9), 42, 49, IX(EVO, evHy=0, hyA=1, hyRoar=K((T[9], 0.2), (T[9] + 0.8, 0.3), (T[9] + 1.1, 1))), '9 HEADS', 'THE HYDRA · BY @KYLERALBERT1', '#d08cff', 'roar', [("MY *HYDRA*.", 2)])

# ------------------------------------------------------------------ 10 · and me: the cut-in, white shapes, faster and faster... the ORC KING (the second spectacle)
a = T[10] - 0.06; tE0 = a; tEv = F30(a + 2.0); b = T[11] - 0.06
ccut4(a, b, 3, dict(ezU=K((a, 0.0), (tEv, 0.52, 'linear'), (b, 1.0, 'linear')), anImp=IMP(tEv), anSx=270, anSy=470), z0=1.0, z1=1.06, cy=850, shakes=[[1.2, 3], [round(tEv - a, 2), 12], [round(tEv - a + 0.45, 2), 6]])
cards.append({'type': 'slam', 't0': round(tEv + 0.42, 2), 't1': round(b - 0.06, 2), 'y': 800, 'l1': 'GOBLIN SHAMAN > EVOLVED', 'l2': 'ORC KING', 'size': 96, 'col2': '#c9a6ff'})
fxg(a + 0.02, 'heartbeat', 1.0); fxg(a + 0.5, 'zap', 0.5); fxg(a + 0.85, 'zap', 0.5); fxg(a + 1.15, 'zap', 0.5); fxg(a + 1.4, 'zap', 0.5); fxg(a + 1.6, 'zap', 0.5); kfx(tEv, 'riser-2s-strong', 1.5); kfx(tEv, 'cinematic-slam-massive', 2.8); kfx(tEv, 'impact-deep-hard', 2.2); kfx(tEv + 0.03, 'shimmer-long-bright', 1.1); fxg(tEv + 0.12, 'roar', 1.3); fxg(tEv + 0.2, 'growl', 1.0); kfx(tEv + 0.44, 'cinematic-drum-big', 1.8); flash(tEv + 4 / 30, 0.4)
capt(10, [("AND *ME*.", 2)])

# ------------------------------------------------------------------ 11 · 11:54, he cuts my barrier again; then, without a word, he dashes through the thirty knights, again
NX = lambda *ds, **kw: OUT23(HOUT, dict(lhD=14.5, k23A=1, zKey=0), ORC, EVO, dict(evK=0), *ds, kw)          # outside, after the wave
a = T[11] - 0.06; t11b = W(11, 3) - 0.1; tCut = F30(W(11, 4) + 0.06); tBk = round(tCut + 0.55, 3); tDs = F30(END(11) + 0.28); tDe = round(tDs + 0.36, 3); tFall = round(tDe + 0.3, 3); b = T[12] - 0.06
scut(a, t11b, *GW(0.1, 1.75, 7.9), 270, 590, 62, 68, NX(DOME, zroar=0), cy=800)
cards.append({'type': 'pill', 't0': round(a + 0.05, 2), 't1': round(t11b - 0.03, 2), 'y': 206, 'text': '11:54 PM', 'sub': 'HE IS STILL OUTSIDE', 'border': '#ffd43b', 'color': '#ffd43b'})
scut(t11b, tCut + 0.1, *GW(0.5, 13.3, 2.1), 270, 560, 60, 66, NX(DOME, lhRaise=K((t11b - 0.1, 0.6), (t11b + 0.06, 1), (tCut - 0.13, 1), (tCut - 0.08, 0)), lhAtk=K((tCut - 0.12, 0), (tCut + 0.3, 1, 'linear')), anImp=IMP(tCut), anSx=290, anSy=430), cy=850, shakes=[[round(tCut - t11b, 2), 6]])
scut(tCut + 0.1, tDs, *GW(0, 6.0, 4.2), 270, 520, 17.0, 19.0, NX(brA=1, brCut=K((tCut + 0.1, 0), (tBk - 0.04, 1, 'linear')), brBrk=K((tBk, 0), (tBk + 1.1, 1, 'linear'))), cy=840, shakes=[[0.0, 5], [round(tBk - tCut - 0.1, 2), 10]])
scut(tDs, b, *GW(0, 7.5, 1.5), 270, 580, 33, 30.5, NX(NOD, lhD=13.9, dsU=K((tDs, 0.0005), (tDe, 1, 'linear')), dsA=K((tDs, 1), (tDe + 0.2, 1), (tFall + 0.35, 0)), k23Cut=K((tDs + 0.05, 0), (tDe + 0.06, 1, 'linear')), k23Fall=K((tFall, 0), (b, 1, 'linear')), lhPlant=K((tDe, 0), (tDe + 0.2, 1)),
     anSpd=K((tDs, 0.9), (tDe, 0.9), (tDe + 0.15, 0)), anSx=270, anSy=330), cy=880, shakes=[[0.0, 6], [round(tFall - tDs, 2), 7]])
fxg(a + 0.05, 'toll', 0.6); fxg(a + 0.1, 'growl_low', 0.7); kfx(t11b, 'whoosh-fast-medium', 0.6); fxg(t11b + 0.05, 'shing', 0.8); kfx(tCut - 0.1, 'swish-hard', 1.2); kfx(tCut, 'cinematic-slam-big', 2.0); fxg(tCut + 0.02, 'cut', 1.0); kfx(tBk, 'cinematic-thunder-big', 2.3); kfx(tBk, 'impact-deep-hard', 1.8); fxg(tBk + 0.02, 'crack', 1.0); kfx(tBk + 0.05, 'shimmer-long-bright', 1.0); flash(tBk, 0.4)
kfx(tDs, 'zip-out-hard', 1.3); kfx(tDs, 'whoosh-fast-hard', 1.3); fxg(tDs + 0.08, 'cut', 0.9); fxg(tDs + 0.2, 'cut', 0.9); kfx(tFall, 'boom-drop-strong', 1.8); fxg(tFall + 0.05, 'clang', 0.9); fxg(tFall + 0.3, 'clang', 0.7)
capt(11, [("*11:54*.", 3), ("HE !CUT! MY", 3), ("*BARRIER* AGAIN.", 2)])

# ------------------------------------------------------------------ 12 · but my knights got back up: the same bones, wings of violet fire
a = T[12] - 0.06; tUp = F30(W(12, 3) + 0.05); b = T[13] - 0.06
KNP = [v for s_, d_ in ((-1.7, 9.0), (1.7, 9.0), (0, 7.4), (-1.7, 5.8), (1.7, 5.8)) for v in GW(s_, d_, 0)]
kev, tsK = ev(tUp - 0.25, 'evK', KNP, 1.5, 1.0)
scut(a, b, *GW(0, 7.2, 1.8), 270, 570, 34, 38, NX(NOD, kev, lhA=0, k23Cut=0, k23Fall=K((a, 1), (tUp, 1), (tUp + 0.42, 0)), k23Rise=1, zroar=K((tUp, 0), (tUp + 0.2, 1))), cy=880, shakes=[[round(tsK - a, 2), 9]])
cards.append({'type': 'pill', 't0': round(tsK + 0.12, 2), 't1': round(b - 0.04, 2), 'y': 228, 'text': 'THE WINGED KNIGHTS', 'sub': '30 · BY @JERV_MOJS', 'border': '#b48cff', 'color': '#d6c4ff'})
fxg(a + 0.05, 'heartbeat', 0.9); kfx(tsK, 'riser-1s-strong', 1.0); kfx(tsK, 'cinematic-drum-big', 2.1); kfx(tsK, 'boom-hit-strong', 1.6); fxg(tsK + 0.05, 'clang', 0.8); fxg(tsK + 0.1, 'growl_low', 0.9); fxg(tsK + 0.3, 'march', 0.7); flash(tsK, 0.35)
capt(12, [("BUT MY *KNIGHTS*...", 3), ("GOT BACK !UP!.", 3)])

# ------------------------------------------------------------------ 13 · my Minotaur hit back: in the corridor of the labyrinth, the axe on fire; the Legendary Hero flies
IE = lambda *ds, **kw: IN23(ORC, EVO, *ds, kw)
a = T[13] - 0.06; tM = F30(WE(13, 2) - 0.02); b = T[14] - 0.06
MX = IE(MQ, lhA=1, lhRoom=1, lhY=-0.35, lhF=-1, lhX=K((a, -37.4), (tM - 0.06, -38.9, 'linear'), (tM, -38.9), (tM + 0.62, -34.9, 'out')), lhZ=K((tM, LB), (tM + 0.28, LB + 0.9, 'out'), (tM + 0.62, LB, 'in')), lhRun=K((a, 1), (tM - 0.12, 1), (tM - 0.06, 0)), lhGuard=K((tM - 0.2, 0), (tM - 0.05, 1), (tM + 0.05, 1), (tM + 0.2, 0)),
        lhTilt=K((tM, 0), (tM + 0.3, -1.3), (tM + 0.66, -1.5), (tM + 1.1, 0)), mnU=K((a, 0.0), (tM, 0.4, 'linear')), mnRun=K((a, 0.6), (tM - 0.1, 0.6), (tM, 0)), mnRoar=K((a, 0.6), (tM + 0.1, 0.6), (tM + 0.5, 1)), mnSwing=K((tM - 0.24, 0), (tM + 0.03, 1), (tM + 0.6, 1), (tM + 0.9, 0)), mnSteam=1, mnEye=1,
        spkA=K((tM, 0), (tM + 0.6, 1, 'linear')), spkP=[-39.3, -0.35, LB + 1.7], spkK=1.8, psA=K((tM + 0.6, 0), (tM + 1.2, 1, 'linear')), psP=[-34.9, -0.35, LB], psK=0.9, anImp=IMP(tM), anSx=275, anSy=500)
scut(a, b, -38.4, -0.35, LB + 1.9, 250, 560, 52, 48, MX, cy=850, shakes=[[round(tM - a, 2), 12], [round(tM + 0.6 - a, 2), 7]])
kfx(a + 0.02, 'whoosh-fast-medium', 0.7); fxg(a + 0.1, 'roar', 0.45); kfx(tM, 'riser-1s-strong', 0.9); kfx(tM - 0.1, 'swish-hard', 1.2); kfx(tM, 'cinematic-slam-massive', 1.7); kfx(tM, 'cinematic-metal-big', 0.9); fxg(tM + 0.02, 'clash', 0.7); fxg(tM + 0.1, 'sizzle', 0.6); kfx(tM + 0.1, 'faller-1s-strong', 0.8); kfx(tM + 0.62, 'impact-heavy-hard', 1.6); fxg(tM + 0.63, 'thud', 1.0); flash(tM + 0.1, 0.25)
capt(13, [("MY *MINOTAUR*", 2), ("HIT !BACK!.", 2)])

# ------------------------------------------------------------------ 14 · and the Legendary Hero ran: the reapers, the Minotaur, he steps back, turns round... the chase
a = T[14] - 0.06; t14t = W(14, 4) - 0.26; tRun = F30(W(14, 4) - 0.06); b = T[15] - 0.06
scut(a, tRun, *PZ(119.0, 1.1), 270, 560, 44, 50, IE(lhA=1, lhRoom=2, lhU=K((a, 118.3), (t14t, 117.6, 'linear'), (tRun, 116.8)), lhDir=1, lhF=None, lhGuard=K((a, 1), (t14t, 1), (t14t + 0.12, 0)), lhRun=K((a, 0.25), (t14t, 0.25), (t14t + 0.1, 1)), rpA=1, rpN=4, rpGap=1.25, rpU=K((a, 122.4), (tRun, 119.4, 'linear')), mqA=1, mqU=K((a, 128.0), (tRun, 124.6, 'linear')), mqRoar=1, pu=None), cy=850, shakes=[[0.3, 2], [0.8, 3]])
ccut4(tRun, b, 1, dict(chNear=K((tRun, 0.2), (b, 1.3)), anSpd=K((tRun, 0.9), (tRun + 0.5, 0.5)), anSx=390, anSy=560), z0=1.14, z1=1.04, x0=20, x1=4, cy=850, shakes=[[0.0, 10], [0.5, 5], [1.0, 5]])
kfx(a + 0.02, 'whoosh-fast-soft', 0.5); fxg(a + 0.1, 'march', 0.5); fxg(a + 0.2, 'ghost', 0.4); fxg(a + 0.5, 'growl_low', 0.5); fxg(a + 0.3, 'heartbeat', 0.7); fxg(a + 1.1, 'heartbeat', 0.7); kfx(tRun, 'cinematic-slam-big', 1.3); kfx(tRun, 'whoosh-fast-hard', 0.9); fxg(tRun + 0.5, 'roar', 1.1); fxg(tRun + 0.05, 'march', 0.8); fxg(tRun + 0.5, 'march', 1.0); flash(tRun, 0.35)
capt(14, [("AND THE", 2), ("*LEGENDARY HERO*...", 2), ("!RAN!.", 1)])

# ------------------------------------------------------------------ 15 · he ran for the door, but the first key opened SPACE: now every door leads back to me. Then the duel, without a word
a = T[15] - 0.06; t15k = W(15, 5) - 0.1; tOp = round(W(15, 10) + 0.02, 3); t15d = W(15, 11) - 0.1; tPt = round(W(15, 12), 3); tIn = F30(W(15, 14) - 0.06); tOut = round(W(15, 17) - 0.1, 3); e15 = END(15)
DOOR = list(PZ(113.5, 0))
scut(a, t15k, *PZ(118.0, 1.1), 270, 560, 44, 49, IE(lhA=1, lhRoom=2, lhU=K((a, 120.2), (t15k, 115.8, 'linear')), lhDir=-1, lhRun=1, pu=None, rpA=1, rpN=4, rpGap=1.25, rpU=K((a, 122.6), (t15k, 118.1, 'linear')), mqA=1, mqU=K((a, 128.0), (t15k, 123.5, 'linear')), mqRoar=1), cy=850, shakes=[[0.2, 3], [0.7, 3]])
ccut(t15k, t15d, 1, M(PG5, bkUn1=K((t15k, 0.3), (tOp - 0.1, 0.6, 'linear'), (tOp + 0.5, 1.0, 'linear'))), z0=1.5, z1=1.66, x0=88, y0=-70, x1=94, cy=800, shakes=[[round(tOp - t15k, 2), 8]])
scut(t15d, tIn, *PZ(114.8, 1.1), 270, 560, 50, 62, IE(lhA=K((tIn - 0.14, 1), (tIn - 0.04, 0)), lhRoom=2, lhU=K((t15d, 117.6), (tIn, 113.5, 'linear')), lhDir=-1, lhRun=1, ptA=K((tPt - 0.1, 0), (tPt + 0.22, 1, 'back')), ptP=DOOR, ptK=1.3, pu=None, rpA=1, rpN=5, rpGap=1.2, rpU=K((t15d, 120.2), (tIn, 116.4, 'linear')), mqA=1, mqU=K((t15d, 126.0), (tIn, 122.4, 'linear')), mqRoar=1, anSpd=K((tIn - 0.35, 0), (tIn, 0.9)), anSx=270, anSy=520), cy=850, shakes=[[0.2, 3], [round(tPt - t15d, 2), 4]])
ZR = (-48.55, -3.35); PR = [-46.75, -3.55, HZF]; HR = dict(lhA=1, lhRoom=1, lhZ=HZF, spB=0)                     # the Heart room: the ORC KING on the left, the door of SPACE on the right
RM = lambda *ds, **kw: IE(HR, dict(zx=ZR[0], zy=ZR[1], zz=HZF, zf=1, orA=0), *ds, kw)
MNQ = dict(mhA=1, mhX=-50.7, mhY=-2.3, mhZ=0, mhF=1, mhFly=0, mhBook=0, mhBookO=0, mhGrin=0.4, mhCast=0, mhDown=0)
tHs = F30(e15 + 0.95); tHit = F30(tHs + 0.3); tP = F30(tHit + 0.95); tPn = F30(tP + 0.25); tFl = F30(tP + 0.72); b = T[16] - 0.06
scut(tIn, tHs, -48.1, -3.2, HZF + 1.9, 270, 560, 62, 70, RM(MNQ, ptA=K((tIn, 1), (tOut + 0.5, 1), (tOut + 0.85, 0)), ptP=PR, ptK=1.05, lhA=K((tOut - 0.01, 0), (tOut, 1)), lhX=K((tOut, PR[0]), (tOut + 0.34, -46.95)), lhY=K((tOut, PR[1]), (tOut + 0.34, -3.15)), lhZ=K((tOut, HZF + 1.2), (tOut + 0.34, HZF, 'in')), lhF=-1,
     lhTilt=K((tOut, 1.3), (tOut + 0.34, 1.0), (tOut + 0.75, 0)), lhKneel=K((tOut + 0.3, 0), (tOut + 0.5, 1), (tHs - 0.45, 1), (tHs - 0.15, 0)), lhRaise=K((tHs - 0.3, 0), (tHs - 0.05, 1)), psA=K((tOut + 0.33, 0), (tOut + 0.95, 1, 'linear')), psP=[-46.95, -3.15, HZF], psK=0.6, zroar=0), cy=870, shakes=[[round(tOut + 0.33 - tIn, 2), 6]])
ccut4(tHs, tP, 4, dict(gbU=K((tHs, 0.3), (tHit, 1)), gbHit=K((tHit, 0), (tHit + 0.7, 1, 'linear')), anImp=IMP(tHit), anSx=226, anSy=440), z0=1.0, z1=1.0, cy=905, drift=1, shakes=[[round(tHit - tHs, 2), 10]])
ccut4(tP, tFl, 4, dict(gbU=1, gbHit=1, gbP=K((tP, 0), (tPn, 0.44, 'linear'), (tFl, 0.9, 'linear')), anImp=IMP(tPn, 2, 2), anSx=150, anSy=500), z0=1.02, z1=1.08, cy=905, drift=0, shakes=[[round(tPn - tP, 2), 14]])
HK = (-46.8, -3.1)                                                                          # where he falls
scut(tFl, b, -47.9, -3.2, HZF + 1.9, 270, 560, 70, 64, RM(MNQ, lhX=K((tFl, -47.7), (tFl + 0.4, HK[0], 'out')), lhY=HK[1], lhZ=K((tFl, HZF + 1.3), (tFl + 0.4, HZF, 'in')), lhF=-1, lhTilt=K((tFl, -1.2), (tFl + 0.4, -1.5), (tFl + 0.95, 0)), lhKneel=K((tFl + 0.5, 0), (tFl + 0.95, 1)), zpunch=K((tFl, 0.7), (tFl + 0.5, 1, 'linear')),
     psA=K((tFl + 0.38, 0), (tFl + 1.05, 1, 'linear')), psP=[HK[0], HK[1], HZF], psK=1.0, zroar=K((tFl + 0.7, 0), (tFl + 0.9, 1), (tFl + 1.5, 1), (tFl + 1.7, 0)), zraise=K((tFl + 0.7, 0), (tFl + 0.9, 1), (tFl + 1.5, 1), (tFl + 1.7, 0))), cy=880, shakes=[[0.38, 10], [0.85, 4]])
fxg(a + 0.02, 'march', 1.0); fxg(a + 0.05, 'growl', 0.7); fxg(a + 0.5, 'march', 1.0); fxg(a + 0.6, 'ghost', 0.6); kfx(t15k + 0.02, 'whoosh-fast-medium', 0.6); kfx(t15k + 0.5, 'mechanical-latch-heavy', 1.1); fxg(tOp - 0.1, 'lockclick', 1.0); kfx(tOp, 'cinematic-drum-big', 2.0); kfx(tOp, 'boom-hit-strong', 1.4); kfx(tOp + 0.02, 'shimmer-long-bright', 1.1); flash(tOp, 0.3)
fxg(t15d + 0.02, 'march', 1.0); fxg(tPt - 0.05, 'portal', 1.0); kfx(tPt, 'appear-materialise', 0.9); kfx(tIn, 'riser-1s-strong', 1.0); kfx(tIn, 'zip-in-hard', 1.1); flash(tIn, 0.45); fxg(tOut - 0.1, 'portal', 0.9); kfx(tOut + 0.33, 'impact-heavy-hard', 1.4); fxg(tOut + 0.34, 'thud', 1.0); fxg(tOut + 0.6, 'heartbeat', 1.0); fxg(tHs - 0.35, 'shing', 0.9)
kfx(tHs, 'swish-hard', 1.3); kfx(tHit, 'cinematic-slam-massive', 2.7); kfx(tHit, 'cinematic-metal-massive', 1.5); fxg(tHit + 0.01, 'clash', 1.0); flash(tHit + 0.1, 0.25); fxg(tHit + 0.5, 'heartbeat', 1.0); kfx(tPn, 'riser-1s-strong', 0.8); kfx(tPn, 'cinematic-slam-massive', 2.9); kfx(tPn, 'impact-deep-hard', 2.4); fxg(tPn + 0.03, 'roar', 1.0); kfx(tPn + 0.05, 'faller-1s-strong', 0.9); flash(tPn + 4 / 30, 0.3)
kfx(tFl + 0.38, 'impact-heavy-hard', 1.8); fxg(tFl + 0.39, 'thud', 1.0); fxg(tFl + 0.42, 'crack', 0.7); fxg(tFl + 0.5, 'clang', 0.7); fxg(tFl + 0.75, 'roar', 1.0)
capt(15, [("HE !RAN!", 2), ("FOR THE *DOOR*...", 3), ("BUT THE *FIRST KEY*", 4), ("OPENED *SPACE*.", 2), ("NOW", 1), ("EVERY *DOOR*", 2), ("LEADS BACK", 2), ("TO !ME!.", 2)])

# ------------------------------------------------------------------ 16 · then I used the last key on Minus · 17 · it turned in Minus, and something turned inside the Hero too
DWN = dict(lhX=HK[0], lhY=HK[1], lhF=-1, lhKneel=1)
a = T[16] - 0.06; t16k = F30(W(16, 4) - 0.1); t16m = W(16, 6) - 0.04; b = T[17] - 0.06
M16 = M(MNQ, dict(mhX=-50.3, mhY=-2.6, mhF=1, mhGrin=0))
scut(a, t16m, -49.2, -3.0, HZF + 1.5, 270, 560, 82, 92, RM(DWN, M16, kyT=K((t16k - 0.02, 0), (t16k, 0.01), (t16m + 0.12, 0.99, 'linear')), kyG=1, kyP0=[ZR[0] - 0.9, ZR[1], HZF + 1.3], kyP1=[-50.3, -2.6, HZF + 0.6]), cy=870)
ccut4(t16m, b, 5, dict(khIn=K((t16m, 0), (b - 0.1, 1)), khT=0, kh2=0), z0=1.05, z1=1.16, y0=-40, cy=850)
a = b; tT1 = round(W(17, 1), 3); tSp = round(W(17, 4) - 0.02, 3); tT2 = round(W(17, 6), 3); e17 = END(17); tUl = F30(e17 + 0.1)
ccut4(a, tUl, 5, dict(khIn=1, khT=K((tT1, 0), (tT1 + 0.75, 1, 'linear')), kh2=K((tSp, 0), (tSp + 0.35, 1)), khT2=K((tT2, 0), (tT2 + 0.8, 1, 'linear'))), z0=1.16, z1=1.0, y0=-40, y1=0, cy=905, shakes=[[round(tT1 + 0.4 - a, 2), 5], [round(tT2 + 0.42 - a, 2), 8]])
mev, tsM = ev(tUl + 0.05, 'evMi', [-50.3, -2.6, HZF], 1.9, 1.15); tClue = F30(tUl + 2.15); tClE = round(tClue + 0.5, 3); b = T[18] - 0.06
scut(tUl, tClue, -49.0, -2.9, HZF + 2.2, 270, 560, 56, 50, RM(DWN, M16, mev, lhKey=1, mhGrin=K((tsM, 0), (tsM + 0.3, 0.9)), zglow=1), cy=880, shakes=[[round(tsM - tUl, 2), 11], [round(tsM - tUl + 0.5, 2), 5]])
cards.append({'type': 'pill', 't0': round(tsM + 0.2, 2), 't1': round(tClue - 0.05, 2), 'y': 228, 'text': 'MINUS UNLOCKED', 'sub': "ED'S LAST KEY", 'border': '#ff9a4a', 'color': '#ffb45a'})
ccut3(tClue, tClE, 2, dict(hfBg=2, lhGuard=0, lhCrk=K((tClue, 0), (tClue + 0.06, 1)), hfKey=1), z0=1.25, z1=1.32, x0=56, y0=4, cy=880, drift=0, shakes=[[0.03, 5]])
fxg(a - 1.2, 'heartbeat', 0.9); kfx(t16k, 'swish-medium', 0.9); kfx(t16m + 0.02, 'zip-in-hard', 0.8); kfx(tT1 + 0.1, 'mechanical-latch-heavy', 1.3); fxg(tT1 + 0.4, 'lockclick', 1.0); kfx(tT1 + 0.45, 'cinematic-drum-big', 1.5); kfx(tSp, 'whoosh-fast-hard', 0.9); kfx(tT2 + 0.1, 'mechanical-lock-heavy', 1.5); fxg(tT2 + 0.42, 'lockclick', 1.1); kfx(tT2 + 0.45, 'cinematic-slam-big', 2.2); fxg(tT2 + 0.9, 'heartbeat', 1.0); flash(tT2 + 0.45, 0.3)
kfx(tsM, 'riser-1s-strong', 1.0); kfx(tsM, 'cinematic-slam-massive', 2.6); kfx(tsM, 'impact-deep-hard', 2.0); fxg(tsM + 0.15, 'roar', 1.3); fxg(tsM + 0.2, 'sizzle', 0.7); flash(tsM, 0.45); fxg(tClue, 'crack', 1.0); fxg(tClue + 0.05, 'heartbeat', 0.9); kfx(tClE + 0.02, 'whoosh-fast-soft', 0.5); fxg(tClE + 0.2, 'heartbeat', 0.9)
capt(16, [("THEN I USED", 3), ("THE *LAST KEY*", 3), ("ON !MINUS!.", 2)])
capt(17, [("IT *TURNED*", 2), ("IN MINUS...", 2), ("AND *SOMETHING*", 2), ("!TURNED!", 1), ("INSIDE THE *HERO*", 3), ("!TOO!.", 1)])

# ------------------------------------------------------------------ 18 · why does the Legendary Hero have the same lock as Minus? you decide
a = T[18] - 0.06; t18c = W(18, 6) - 0.1; t18w = W(18, 11) - 0.1; b = T[19] - 0.06
MU = M(M16, dict(mhGrin=0.5, evMi=1))
scut(tClE, t18c, HK[0] - 0.35, HK[1], HZF + 1.4, 270, 560, 98, 84, RM(DWN, MU, lhKey=1, lhCrk=-1), cy=870)
ccut4(t18c, t18w, 5, dict(khIn=1, khT=1, kh2=1, khT2=1), z0=1.0, z1=1.1, cy=905)
scut(t18w, b, -48.9, -2.95, HZF + 2.2, 270, 610, 53, 48, RM(DWN, MU, lhKey=1, lhCrk=-1), cy=880)
cards.append({'type': 'vote', 't0': round(W(18, 11) - 0.1, 2), 't1': round(b - 0.05, 2), 'y': 262, 's': 0.8, 'l1': 'WHY THE !SAME LOCK!', 'l2': '*AS MINUS?*', 'pill': 'MOST LIKED COMMENT WINS'})
kfx(a + 0.04, 'whoosh-fast-soft', 0.5); fxg(a + 0.2, 'heartbeat', 0.9); kfx(t18c + 0.02, 'whoosh-fast-hard', 0.8); fxg(t18c + 0.1, 'impact', 0.7); fxg(t18c + 0.5, 'heartbeat', 0.9); kfx(t18w + 0.02, 'whoosh-medium-medium', 0.6); fxg(W(18, 11) - 0.05, 'impact', 0.6); fxg(W(18, 14), 'ding', 0.5); fxg(W(18, 17), 'ding', 0.4)
capt(18, [("WHY DOES THE", 3), ("*LEGENDARY HERO*", 2), ("HAVE THE", 2), ("!SAME LOCK!", 2), ("AS *MINUS*?", 2), ("*YOU* DECIDE.", 2), ("THE MOST LIKED", 3), ("COMMENT WINS.", 2)])

# ------------------------------------------------------------------ 19 · 104 likes: 1,323 XP; new here? follow
a = T[19] - 0.06; D = round(END(19) + 2.1, 2); t19n = W(19, 13) - 0.08; tL = W(19, 0) - 0.05; tX = W(19, 5) - 0.05
scut(a, t19n, ZR[0] - 0.55, ZR[1] + 0.1, HZF + 1.6, 270, 590, 76, 82, RM(DWN, MU, dict(lhKey=1, lhCrk=-1), zraise=K((tX - 0.1, 0), (tX + 0.2, 1), (t19n, 1)), zroar=K((tX - 0.1, 0), (tX + 0.2, 1), (tX + 1.2, 1), (tX + 1.5, 0))), cy=830, shakes=[[round(tX - a, 2), 4]])
cards.append({'type': 'count', 't0': round(tL, 2), 't1': round(tX - 0.08, 2), 'y': 226, 'n': 104, 'from': 0, 'dur': 0.9, 'suffix': '', 'sub': 'LIKES', 'color': '#ff6a8a'})
cards.append({'type': 'pill', 't0': round(tX, 2), 't1': round(t19n - 0.05, 2), 'y': 206, 'text': '1,323 / 2,000 XP', 'sub': '+104 XP', 'border': '#8cff9a', 'color': '#8cff9a'})
scut(t19n, D, *GW(-1.2, 6.2, 4.0), 270, 560, 17.6, 18.4, NX(NOD, evK=1, lhA=0), cy=780)
cards.append({'type': 'rules', 't0': round(t19n + 0.02, 2), 't1': round(END(19) + 0.25, 2), 'y': 320, 'head': 'NEW HERE?', 'r1': '1 LIKE OR 1 FOLLOW = +1 XP', 's1': 'ZERO GROWS WITH YOU', 'r2': 'TOP COMMENT = MY NEXT MOVE', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
cards.append({'type': 'endcard', 't0': round(END(19) + 0.3, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 24', 'pill': 'FOLLOW FOR DAY 25'})
kfx(a + 0.04, 'whoosh-fast-soft', 0.5); fxg(tL, 'ding', 0.6); fxg(tL + 0.05, 'sparkle', 0.5); fxg(tX, 'impact', 0.7); fxg(tX + 0.05, 'growl', 0.6); fxg(tX + 0.1, 'sparkle', 0.6); flash(tX, 0.25); kfx(t19n + 0.02, 'whoosh-medium-medium', 0.6); fxg(t19n + 0.05, 'pop', 0.5); fxg(END(19) + 0.3, 'impact', 0.6)
capt(19, [("*104* LIKES:", 5), ("*1,323* XP!", 8), ("NEW HERE?", 2), ("*FOLLOW*.", 1), ("TOMORROW,", 1), ("*YOU* DECIDE.", 2)])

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



MUS = [[0, 'battle'], [round(t1b, 2), 'silence'], [round(t1c, 2), 'battle'], [S(2), 'hook'], [S(3), 'build'], [S(5), 'silence'], [round(tCw, 2), 'battle'], [S(10), 'build'], [round(tEv, 2), 'battle'], [S(11), 'build'], [round(tBk, 2), 'battle'], [S(12), 'build'], [round(tsK, 2), 'battle'],
       [S(14), 'silence'], [round(tRun, 2), 'battle'], [round(tIn, 2), 'silence'], [round(tHs, 2), 'battle'], [round(tHit, 2), 'silence'], [round(tPn, 2), 'battle'], [S(16), 'sad'], [round(tUl, 2), 'battle'], [round(tClue, 2), 'silence'], [S(18), 'sad'], [round(t18w, 2), 'build'], [round(T[19] - 0.05, 2), 'end']]
caps.sort(key=lambda c_: c_['t0'])
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
CLOCK = [[0, '11:53 PM'], [round(T[11] - 0.06, 2), '11:54 PM'], [round(T[13], 2), '11:55 PM'], [round(tIn, 2), '11:56 PM'], [round(T[18], 2), '11:57 PM'], [D, '11:58 PM']]
assert all(a_[0] < b_[0] for a_, b_ in zip(CLOCK, CLOCK[1:])), 'clock keys out of order'
assert tBk + 0.9 < tDs, ('the barrier must be gone before the dash', tBk, tDs)
assert tFl + 1.7 < T[16] - 0.06, ('the roar over the fallen hero', tFl, T[16])
assert all(a_['t1'] <= b_['t0'] + 0.01 for a_, b_ in zip(caps, caps[1:])), ('captions overlap', [(a_, b_) for a_, b_ in zip(caps, caps[1:]) if a_['t1'] > b_['t0'] + 0.01])
ep = {
    'name': 'Infinite Dungeon · Day 24 · Evolution', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': round(tHud, 2), 'to': D, 'day': 24, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'boxWord': 'HERE', 'evoName': [[0, 'GOBLIN SHAMAN'], [round(tEv, 2), 'ORC KING']], 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 25, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 1219], [round(tX, 2), 1219], [round(tX + 1.2, 2), 1323]], 'clock': CLOCK, 'villagers': [[0, 59]], 'houses': [[0, 25]], 'dragon': [[0, 0]], 'rules': [[0, 4]],
            'deltas': [{'t0': round(tX + 0.1, 2), 'text': '+104 XP', 'color': '#8cff9a', 'at': 'xp'}]},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'groove', 'bpm': 92, 'key': 'D', 'gain': 0.35, 'duck': 0.67, 'sections': MUS}, 'amb': [], 'sfxDuck': 0.7, 'sfx': sorted(sfx), 'voice': VOICE},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in ORDER: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
print('wave', round(tCw, 2), '· evolution', round(tEv, 2), '· cut', round(tCut, 2), '· break', round(tBk, 2), '· dash', round(tDs, 2), '· wings', tsK, '· axe', round(tM, 2), '· run', round(tRun, 2), '· space', tOp, '· door', round(tIn, 2), '· out', tOut, '· catch', round(tHit, 2), '· punch', round(tPn, 2), '· falls', round(tFl, 2),
      '· locks', tT1, tT2, '· Minus', tsM, '· clue', round(tClue, 2), '-', tClE)
print('SHOTS', ' '.join(f"{s_['t0']:.2f}" for s_ in shots))
