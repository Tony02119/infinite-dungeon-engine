"""Infinite Dungeon · Day 21 · "The Bell" (23 Dec 2026), an episode for newcomers. See README.md, section Jour 20.
python3 -I tools/make_dungeon21.py  ->  episodes/dungeon21/episode.json
"""
import json, math, os, sys
def M(*ds, **kw):
    o = {}
    for d_ in ds: o.update(d_)
    o.update(kw); return o

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'dungeon21'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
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

# ================================================================== Day 21 · Minus (an episode for newcomers). v2 (26 Dec): the egg hatches. Takes 2, 3, 4, 6, 7, 8 are v1 takes; take 5 is the Day 18 take 4, take 15 the Day 15 take 10.
import math
ORDER = list(range(1, 16))
GAP = {1: 0.4, 2: 0.5, 3: 0.5, 4: 0.5, 5: 0.4, 6: 0.6, 7: 0.4, 8: 0.45, 9: 0.9, 10: 0.5, 11: 0.4, 12: 1.25, 13: 0.5, 14: 0.4}       # the silence after each take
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
# ------------------------------------------------------------------ 1 · cold open: the gold egg cracks, light pours out, two red eyes inside: it's hatching, two days early
cards.append({'type': 'pill', 't0': -0.4, 't1': 1.3, 'y': 132, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 21', 'border': '#ffd43b', 'color': '#ffd43b'})
cards.append({'type': 'pill', 't0': 0.15, 't1': round(END(1) + 0.2, 2), 'y': 198, 'text': "NEW HERE? YOU'RE NOT LATE.", 'border': '#ffffff', 'color': '#ffffff'})
tHa = W(1, 3) - 0.08; tEa = W(1, 6) - 0.08; tNot = W(1, 9) - 0.08; b = T[2] - 0.06
X1 = EGG21(geCr=K((0, 0.15), (tHa, 0.3), (tEa + 0.3, 1)), geLt=K((0, 0.1), (tEa + 0.3, 0.9), (tNot, 0.25)), mnX=K((0, 0.2), (tEa, 0.4), (tNot, 1)), mnEye=K((tNot, 0), (tNot + 0.12, 1)), geWob=K((0, 0.4), (tEa, 1)))
scut(0.0, b, *EGGXC, 270, 470, 92, 124, X1, cy=820, hud=False, shakes=[[round(tHa, 2), 3], [round(tEa, 2), 4], [round(tNot, 2), 4]])
fxg(0.0, 'crack', 0.7); fxg(0.05, 'heartbeat', 0.8); fxg(tHa, 'crack', 0.8); fxg(tEa, 'crack', 0.9); fxg(tEa + 0.05, 'riser_s', 0.5); fxg(tNot, 'growl_low', 0.8); fxg(tNot + 0.02, 'impact', 0.6); flash(tEa, 0.2); flash(tNot, 0.2)
capt(1, [("MY EGG IS !HATCHING!...", 4), ("*2 DAYS* EARLY.", 3), ("AND IT'S", 2), ("!NOT! A DRAGON.", 3)])

# ------------------------------------------------------------------ 2 · Instagram: a sealed anti-hero (story vote, no build) · 3 · TikTok: Ed names him Minus
a = T[2] - 0.06; tSe = W(2, 8) - 0.08; tFr = W(2, 16) - 0.08; b = T[3] - 0.06
SE = EGG21(mnX=0.75, mnEye=0.6, mnSeal=K((tSe, 0), (tSe + 0.5, 1)), geWob=0.4)
scut(a, b, *INCC, 270, 520, 40, 46, SE, cy=820)
CMT = "The anti hero is sealed in the egg when it hatches the dungeon champion is released"
cards.append({'type': 'comment', 't0': round(T[2], 2), 't1': round(tFr - 0.1, 2), 'y': 296, 'user': 'batfreak22', 'plat': 'INSTAGRAM', 'likes': 27, 'text': CMT})
cards.append({'type': 'pill', 't0': round(tFr, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'A SEALED ANTI-HERO', 'sub': 'IDEA BY @BATFREAK22', 'border': '#ff8a3d', 'color': '#ff8a3d'})
fxg(T[2], 'pop', 0.6); fxg(tSe, 'lockclick', 0.6); fxg(tSe + 0.05, 'orb', 0.5); fxg(tFr, 'impact', 0.4); flash(tFr, 0.15)
capt(2, [("*BATFREAK* ON INSTAGRAM", 3), ("SAYS THE EGG HOLDS", 4), ("A !SEALED! ANTI-HERO...", 4), ("AND WHEN IT HATCHES,", 4), ("THE DUNGEON *CHAMPION*", 3), ("IS FREE.", 2)])
a = T[3] - 0.06; tMn = W(3, 12) - 0.08; b = T[4] - 0.06
NM = EGG21(mnX=1, mnEye=K((a, 0.5), (tMn, 0.5), (tMn + 0.15, 1)), mnSeal=0.6, geWob=0.3)
scut(a, b, *EGGXC, 270, 470, 104, 124, NM, cy=820, shakes=[[round(tMn - a, 2), 2]])
cards.append({'type': 'comment', 't0': round(T[3], 2), 't1': round(tMn - 0.1, 2), 'y': 296, 'user': 'ED', 'plat': 'TIKTOK', 'noAt': 1, 'likes': 2, 'badge': 'LIKED BY CREATOR', 'text': 'Inside the egg should be a half goblin half dragon called minus'})
cards.append({'type': 'pill', 't0': round(tMn, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'MINUS', 'sub': 'HALF GOBLIN, HALF DRAGON · NAMED BY ED (TIKTOK)', 'border': '#ff3b45', 'color': '#ff6a6a'})
fxg(T[3], 'pop', 0.6); fxg(tMn, 'growl', 0.6); fxg(tMn + 0.02, 'impact', 0.6); fxg(tMn + 0.1, 'sparkle', 0.5); flash(tMn, 0.25)
capt(3, [("AND *ED* ON TIKTOK", 4), ("GAVE HIM A NAME.", 4), ("HALF *GOBLIN*,", 2), ("HALF *DRAGON*...", 2), ("!MINUS!.", 1)])


# ------------------------------------------------------------------ 4 · the Legendary Hero sent a thief (v1 take 7) · 5 · new here? · 6 · 162 likes · 7 · the creep (v1 take 8) · 8 · he touched the incubator (v1 take 9)
# ------------------------------------------------------------------ 7 · the Legendary Hero didn't wait: he sent a thief · 8 · past the bell, all the way down
VST20 = dict(dg=1, dgVista=1, tilt23=0, fg23='dust', fgn23=0.5)
def vcut20(t0, t1, z0, z1, st=None, y0=0, y1=0, **kw): cut(t0, [[0, 0, y0, z0], [round(t1 - t0, 3), 0, y1, z1, 'sine']], night=0, noHud=True, drift=5, push=0, set=dict(VST20, **(st or {})), **kw)
a = T[4] - 0.06; tLg = W(4, 2) - 0.08; tTh = W(4, 10) - 0.08; b = T[5] - 0.06
vcut20(a, tTh, 1.12, 1.3, dict(lgGlow=K((tLg, 0), (tLg + 0.3, 1)), lgEyes=K((tLg + 0.3, 0), (tLg + 0.5, 1))), y0=10, y1=24, cy=775)
cards.append({'type': 'pill', 't0': round(tLg, 2), 't1': round(tTh - 0.1, 2), 'y': 150, 'text': 'THE LEGENDARY HERO', 'sub': "HE DIDN'T WAIT", 'border': '#ef5a4a', 'color': '#ffd43b'})
scut(tTh, b, *GW(0, 9.8, 1.6), 270, 560, 40, 44, NIGHT21(thA=K((tTh, 0), (tTh + 0.3, 1)), thG=0.02), cy=820)
cards.append({'type': 'pill', 't0': round(tTh + 0.05, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'A THIEF', 'sub': 'FOR MY EGG', 'border': '#ff6a6a', 'color': '#ff6a6a'})
fxg(a + 0.1, 'whoosh', 0.5); fxg(tLg, 'shing', 0.7); fxg(tLg + 0.3, 'horn', 0.5); flash(tLg, 0.2); fxg(tTh, 'hush', 0.6); fxg(tTh + 0.05, 'tick', 0.4)
capt(4, [("BUT THE !LEGENDARY HERO!", 4), ("DIDN'T WAIT.", 2), ("TONIGHT, HE SENT", 3), ("A !THIEF!...", 2), ("FOR MY *EGG*.", 3)])
NOW = NIGHT21()
a, b = T[5] - 0.06, W(5, 4) - 0.06
scut(a, b, *ZWALL, 270, 600, 100, 108, NOW, cy=760)
cards.append({'type': 'intro', 't0': round(W(5, 2) - 0.05, 2), 't1': round(b, 2), 'y': 330, 'name': 'ZERO', 'sub': "THE GOBLIN. THAT'S ME.", 'col': '#c9a6ff', 'side': 'left'})
fxg(W(5, 2) - 0.05, 'impact', 0.4)
c = T[6] - 0.06
scut(b, c, *GW(0, 6.0, 3.2), 270, 560, 20, 22, NOW, cy=820)
cards.append({'type': 'rules', 't0': round(W(5, 5) - 0.05, 2), 't1': round(c - 0.05, 2), 'y': 320, 'head': 'THE RULES', 'r1': '1 LIKE OR 1 FOLLOW = +1 XP', 's1': 'ZERO GROWS WITH YOU',
              'r2': 'TOP COMMENT = MY NEXT MOVE', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
fxg(b, 'whoosh', 0.45); fxg(W(5, 5) - 0.05, 'pop', 0.5)
capt(5, [("NEW HERE?", 2), ("I'M *ZERO*.", 2), ("EVERY *LIKE*", 2), ("AND EVERY *FOLLOW*", 3), ("MAKES ME STRONGER.", 3), ("THE *TOP COMMENT*", 3), ("BUILDS MY DUNGEON.", 3)])
a, b = T[6] - 0.06, T[7] - 0.06
tL = W(6, 0) - 0.05; tX = W(6, 5) - 0.05
scut(a, b, *ZWALL, 270, 600, 84, 92, M(NOW, zglow=K((a, 0.4), (tX, 0.4), (tX + 0.4, 1), (b, 0.8))), cy=760, shakes=[[round(tX - a, 2), 3]])
cards.append({'type': 'count', 't0': round(tL, 2), 't1': round(tX - 0.08, 2), 'y': 300, 'n': 162, 'from': 0, 'dur': 0.9, 'suffix': '', 'sub': 'LIKES', 'color': '#ff6a8a'})
cards.append({'type': 'pill', 't0': round(tX, 2), 't1': round(b - 0.05, 2), 'y': 300, 'text': '1,031 / 2,000 XP', 'sub': '+162 XP', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(tL, 'ding', 0.6); fxg(tL + 0.05, 'sparkle', 0.5); fxg(tX, 'impact', 0.7); fxg(tX + 0.1, 'sparkle', 0.6); flash(tX, 0.3)
capt(6, [("*162* LIKES.", 5), ("*1,031* XP!", 6)])

a = T[7] - 0.06; tDn = W(7, 7) - 0.08; b = T[8] - 0.06
scut(a, tDn, *GW(0, 5.0, 2.0), 270, 560, 32, 36, NIGHT21(thA=1, thG=K((a, 0.05), (tDn, 0.95, 'linear'))), cy=820)
scut(tDn, b, *CAVEW, 270, 520, 27, 30, EGG21(inGlow=0.6, thA=1, thC=K((tDn, 0), (b + 0.4, 0.8, 'linear'))), cy=820)
for tt in (a + 0.3, a + 0.9, a + 1.5, a + 2.1): fxg(tt, 'knock', 0.15)
fxg(W(7, 6), 'bell', 0.12); fxg(tDn, 'whoosh', 0.35); fxg(tDn + 0.3, 'heartbeat', 0.4)
capt(7, [("NO *TORCH*.", 2), ("NO *SOUND*.", 2), ("PAST THE BELL...", 3), ("ALL THE WAY !DOWN!.", 4)])

a = T[8] - 0.06; tTo = W(8, 1) - 0.08; tWk = W(8, 7) - 0.08; tB = END(8) + 0.2; b = T[9] - 0.06
TO = EGG21(thA=1, thC=K((a, 0.8), (tTo, 1)), thT=K((tTo, 0), (tTo + 0.4, 1)), mnX=K((tWk, 0), (tWk + 0.3, 0.8)), mnEye=K((tWk, 0), (tWk + 0.15, 1)), mnSeal=K((tWk, 0), (tWk + 0.4, 1)),
           inGlow=K((a, 0.6), (tWk, 0.6), (tWk + 0.3, 1)), geWob=K((tWk, 0.2), (tWk + 0.3, 1)))
scut(a, b, *THC, 270, 500, 48, 56, TO, cy=820, shakes=[[round(tWk - a, 2), 4]])
fxg(tTo, 'click', 0.5); fxg(tTo + 0.1, 'glitch', 0.3); fxg(tWk, 'growl', 0.8); fxg(tWk + 0.05, 'orb', 0.6); fxg(tWk + 0.1, 'riser_s', 0.5); flash(tWk, 0.2)
capt(8, [("HE *TOUCHED*", 2), ("THE INCUBATOR.", 2), ("AND THE EGG", 3), ("!WOKE! !UP!.", 2)])

# ------------------------------------------------------------------ 9 · the seal broke, the shell exploded: Minus is out (the spectacle)
a = T[9] - 0.06; tBr = W(9, 2) - 0.08; tEx = W(9, 5) - 0.08; b = T[10] - 0.06
HT = EGG21(thA=1, thC=1, thT=K((a, 1), (tEx, 1), (tEx + 0.3, 0)), mnSeal=K((a, 1), (tBr, 1), (tBr + 0.2, 0)), mnEye=K((a, 1), (tEx, 1), (tEx + 0.05, 0)),
           mnX=K((a, 0.8), (tBr, 0.8), (tEx, 0.2)), geCr=K((a, 0.4), (tBr, 0.5), (tEx, 1)), geLt=K((a, 0.4), (tBr + 0.1, 0.8), (tEx, 1)), geWob=1, inGlow=1,
           geA=K((tEx, 1), (tEx + 0.04, 0)), inBrk=K((tEx, 0), (tEx + 0.04, 1)), mnHat=K((tEx, 0), (tEx + 1.1, 1, 'linear')), mnA=K((tEx + 0.05, 0), (tEx + 0.6, 1)), mnBob=1, mnFly=1, mnF=-1)
scut(a, tEx, *THC, 270, 500, 50, 56, HT, cy=820, shakes=[[round(tBr - a, 2), 5]])
scut(tEx, b, *THC, 270, 500, 72, 60, HT, cy=820, shakes=[[0.0, 9], [0.5, 4]])
cards.append({'type': 'pill', 't0': round(tEx + 0.5, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'MINUS IS OUT', 'sub': 'HATCHED 2 DAYS EARLY', 'border': '#ff8a3d', 'color': '#ffd43b'})
fxg(tBr, 'shing', 0.7); fxg(tBr + 0.02, 'glitch', 0.4); flash(tBr, 0.25); fxg(tEx - 0.3, 'riser_s', 0.6); fxg(tEx, 'boom', 1.0); fxg(tEx + 0.02, 'crack', 0.9); fxg(tEx + 0.1, 'glitch', 0.5); fxg(tEx + 0.5, 'roar', 0.6); flash(tEx, 0.6)
capt(9, [("THE !SEAL! BROKE.", 3), ("THE SHELL", 2), ("!EXPLODED!.", 1)])

# ------------------------------------------------------------------ 10 · Minus burns the thief to ash, then grins (push in on him)
a = T[10] - 0.06; tB = W(10, 2) - 0.12; tAsh = W(10, 6) + 0.5; tFw = W(10, 12) - 0.08; b = T[11] - 0.06
MNP = (-57.4, -2.3, -85.0 + 1.45 + 0.8)
BU = HATCH(thA=1, thC=1, mnBob=1, mnFly=1, mnF=-1, inGlow=1, mnBl=K((tB, 0), (tB + 1.6, 1, 'linear')), thBurn=K((tB + 0.2, 0), (tAsh, 1)), mnGrin=K((a, 0.3), (tFw - 0.3, 0.3), (tFw, 1)), mnPuff=K((tFw, 0), (tFw + 0.9, 1, 'linear')))
scut(a, b, *THC, 270, 500, 54, 112, BU, cy=820, end=(*MNP, 270, 560), shakes=[[round(tB - a, 2), 6]])
fxg(tB, 'roar', 0.8); fxg(tB + 0.05, 'boom', 0.6); fxg(tB + 0.15, 'sizzle', 0.4); fxg(tB + 0.9, 'sizzle', 0.25); flash(tB, 0.35); fxg(tFw, 'sizzle', 0.3)
capt(10, [("AND *MINUS* !BURNED!", 3), ("THE THIEF TO ASH...", 4), ("BEFORE HE EVEN SAID", 4), ("HIS *FIRST WORD*.", 3)])
ASH = dict(thA=1, thC=1, thBurn=1)

# ------------------------------------------------------------------ 11 · then he flew: through the cave, past the dragon (who wakes), up the stairs, straight to Zero
a = T[11] - 0.06; tFl = W(11, 2) - 0.08; tDr = W(11, 6) - 0.08; tUp = W(11, 9) - 0.08; tMe = W(11, 12) - 0.08; b = T[12] - 0.06
UC = lambda t_: round(0.9 * clamp((t_ - tFl) / (tUp - tFl)), 4)                               # his place on the cave path, linear in time
FLY = HATCH(**ASH, mnFly=1, mnF=-1, mnU=K((tFl, 0), (tUp, 0.9, 'linear')), drE=K((tDr, 0), (tDr + 0.25, 1)), drSm=K((tDr, 0.5), (tDr + 0.3, 1)))
scut(a, tFl, *mnC(0), 270, 520, 60, 52, FLY, cy=820)
N = 4; ts = [tFl + (tUp - tFl) * i / N for i in range(N + 1)]
for i in range(N): scut(ts[i], ts[i + 1], *mnC(UC(ts[i])), 270, 470, 40, 40, FLY, cy=820, ease='linear', end=(*mnC(UC(ts[i + 1])), 270, 470), shakes=[[round(tDr - ts[i], 2), 3]] if ts[i] <= tDr < ts[i + 1] else None)
UG = lambda t_: round(0.82 * clamp((t_ - tUp) / (tMe - tUp)), 4)
GFL = NIGHT21(mnA=1, mnG=K((tUp, 0), (tMe, 0.82, 'linear')), mnF=-1)
ts = [tUp + (tMe - tUp) * i / 2 for i in range(3)]
for i in range(2): scut(ts[i], ts[i + 1], *mnG(UG(ts[i])), 270, 520, 26, 26, GFL, cy=820, ease='linear', end=(*mnG(UG(ts[i + 1])), 270, 520))
scut(tMe, b, *ZWALL, 270, 600, 70, 88, NIGHT21(mnA=1, mnG=K((tMe, 0.82), (tMe + 0.7, 1)), mnF=-1, zpop=K((tMe + 0.6, 1), (tMe + 0.75, 1.1), (tMe + 0.95, 1))), cy=760)
for tt in (tFl, tFl + 0.7, tFl + 1.4): fxg(tt, 'whoosh', 0.5)
fxg(tDr, 'growl', 0.6); fxg(tUp, 'whoosh', 0.6); fxg(tUp + 0.6, 'whoosh', 0.5); fxg(tMe + 0.7, 'impact', 0.5); fxg(tMe + 0.75, 'pop', 0.5)
capt(11, [("THEN HE *FLEW*.", 3), ("THROUGH THE CAVE,", 3), ("PAST THE !DRAGON!,", 3), ("UP THE STAIRS...", 3), ("STRAIGHT TO *ME*.", 3)])

# ------------------------------------------------------------------ 12 · Zero and Minus, side by side on the wall. The dungeon champion is free. Then the clue (0.5 s)
a = T[12] - 0.06; tCh = W(12, 6) - 0.08; tFr = W(12, 10) - 0.08; c = T[13] - 0.06; tq = END(12) + 0.25
scut(a, tq, *ZWALL, 270, 600, 92, 100, PERCH(zmouth=K((a, 0), (W(12, 2), 2)), mnPuff=K((tFr, 0), (tFr + 0.9, 1, 'linear')), zglow=1), cy=760, shakes=[[round(tFr - a, 2), 3]])
cards.append({'type': 'pill', 't0': round(tCh, 2), 't1': round(tq - 0.05, 2), 'y': 300, 'text': 'THE DUNGEON CHAMPION', 'sub': '@BATFREAK22 WAS RIGHT', 'border': '#ffd43b', 'color': '#ffd43b'})
fxg(W(12, 2), 'sparkle', 0.5); fxg(tCh, 'shing', 0.6); fxg(tFr, 'sizzle', 0.35); fxg(tFr + 0.05, 'horn', 0.4)
capt(12, [("*ZERO*...", 1), ("AND *MINUS*.", 2), ("*BATFREAK* WAS RIGHT.", 3), ("THE DUNGEON !CHAMPION!", 3), ("IS *FREE*.", 2)])
tc = tq + 0.2
scut(tq, c, *mnG(1.0), 270, 560, 150, 160, PERCH(zmouth=2, mnKey=K((tc - 0.04, 0), (tc, 1), (tc + 0.46, 1), (tc + 0.5, 0))), cy=760)
fxg(tq, 'heartbeat', 0.3); fxg(tc, 'zap', 0.15)

# ------------------------------------------------------------------ 13 · far away, the Legendary Hero saw the fire. 2 days. Now he's coming for both of us
a = T[13] - 0.06; tSw = W(13, 5) - 0.08; t2 = W(13, 8) + 0.05; tCo = W(13, 13) - 0.08; b = T[14] - 0.06
vcut20(a, tCo, 1.1, 1.34, dict(lgGlow=1, lgEyes=K((a, 0.3), (tSw, 0.3), (tSw + 0.2, 1))), y0=8, y1=28, cy=775)
cards.append({'type': 'herobox', 't0': round(W(13, 7), 2), 't1': round(tCo - 0.1, 2), 'y': 205, 'from': 3, 'to': 2, 'flipAt': round(t2 - W(13, 7) - 0.1, 2), 'label0': 'HE ARRIVES IN', 'unit0': 'DAYS'})
scut(tCo, b, *GW(0.3, 2.2, 6.6), 270, 600, 46, 40, PERCH(zfear=0.4, mnPuff=0), cy=760)
fxg(a + 0.1, 'whoosh', 0.5); fxg(tSw, 'shing', 0.7); fxg(tSw + 0.25, 'horn', 0.5); flash(tSw, 0.2); fxg(t2, 'tick', 0.6); fxg(t2 + 0.02, 'boom', 0.7); flash(t2, 0.25); fxg(tCo, 'heartbeat', 0.5)
capt(13, [("FAR AWAY,", 2), ("THE !LEGENDARY HERO!", 3), ("SAW THE *FIRE*.", 3), ("*2 DAYS*.", 2), ("AND NOW HE'S COMING", 4), ("FOR !BOTH! OF US.", 4)])

# ------------------------------------------------------------------ 14 · the vote · 15 · new here? follow
D = round(END(15) + 2.6, 2)
a = T[14] - 0.06; d_ = T[15] - 0.06
scut(a, d_, *GW(0.4, 2.6, 5.6), 270, 620, 40, 34, PERCH(mnPuff=K((W(14, 3), 0), (W(14, 3) + 0.9, 1, 'linear'))), cy=820)
cards.append({'type': 'vote', 't0': round(W(14, 1) - 0.05, 2), 't1': round(d_ - 0.05, 2), 'y': 300, 'l1': 'WHAT IS', 'l2': "*MINUS'S FIRST POWER?*", 'pill': 'MOST LIKED COMMENT WINS'})
fxg(W(14, 1) - 0.05, 'impact', 0.5); fxg(W(14, 3), 'sizzle', 0.25)
capt(14, [("SO WHAT'S", 2), ("*MINUS'S* FIRST !POWER!?", 3), ("*YOU* DECIDE.", 2), ("THE MOST LIKED", 3), ("COMMENT WINS.", 2)])
scut(d_, D, *GW(-1.5, 6.5, 3.6), 270, 560, 19, 20, PERCH(), cy=760)
cards.append({'type': 'rules', 't0': round(T[15] - 0.05, 2), 't1': round(END(15) + 0.25, 2), 'y': 320, 'head': 'NEW HERE?', 'r1': '1 LIKE OR 1 FOLLOW = +1 XP', 's1': 'ZERO GROWS WITH YOU',
              'r2': 'TOP COMMENT = MY NEXT MOVE', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
cards.append({'type': 'endcard', 't0': round(END(15) + 0.3, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 21', 'pill': 'FOLLOW FOR DAY 22'})
fxg(T[15] - 0.05, 'pop', 0.5); fxg(END(15) + 0.3, 'impact', 0.6)
capt(15, [("NEW HERE?", 2), ("*FOLLOW*.", 1), ("TOMORROW,", 1), ("*YOU* DECIDE.", 2)])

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



MUS = [[0, 'hook'], [S(2), 'build'], [S(4), 'hook'], [S(7), 'silence'], [round(tBr, 2), 'battle'], [S(12), 'build'], [S(13), 'sad'], [S(14), 'hook'], [round(T[15] - 0.05, 2), 'end']]
caps.sort(key=lambda c_: c_['t0'])
for cd in cards:
    if cd and cd.get('type') == 'intro':
        for c_ in caps:
            if c_['t0'] < cd['t0'] < c_['t1']: c_['t1'] = round(cd['t0'] - 0.04, 2)
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
CLOCK = holds([[0, '11:52 PM'], [round(T[7], 2), '11:58 PM'], [round(T[9], 2), '11:59 PM'], [round(T[12], 2), '12:00 AM'], [D, '12:04 AM']])
assert tc + 0.5 < T[13] - 0.06, ('the clue must end before the cut', tc)
assert all(a_['t1'] <= b_['t0'] + 0.01 for a_, b_ in zip(caps, caps[1:])), 'captions overlap'
ep = {
    'name': 'Infinite Dungeon · Day 21 · Minus', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': 0, 'to': D, 'day': 21, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 25, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 869], [round(tX, 2), 869], [round(tX + 1.2, 2), 1031]], 'clock': CLOCK,
            'villagers': [[0, 29]],
            'houses': [[0, 25]], 'dragon': [[0, 3], [round(t2, 2), 3], [round(t2 + 0.05, 2), 2]], 'rules': [[0, 4]],
            'deltas': [{'t0': round(tX + 0.1, 2), 'text': '+162 XP', 'color': '#8cff9a', 'at': 'xp'}]},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'groove', 'bpm': 92, 'key': 'D', 'gain': 0.35, 'duck': 0.67, 'sections': MUS}, 'amb': [], 'sfx': sorted(sfx), 'voice': VOICE},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in ORDER: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
print('hero', round(tLg, 2), 'thief', round(tTh, 2), 'woke', round(tWk, 2), 'hatch', round(tEx, 2), 'burn', round(tB, 2), 'fly', round(tFl, 2), 'clue', round(tc, 2), 'two', round(t2, 2), 'xp', round(tX, 2))
