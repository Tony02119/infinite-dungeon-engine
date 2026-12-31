"""Infinite Dungeon · Day 23 · "Reality" (30 Dec 2026), an episode for newcomers. See README.md, section Jour 23.
python3 -I tools/make_dungeon23.py  ->  episodes/dungeon23/episode.json
"""
import json, math, os, sys
def M(*ds, **kw):
    o = {}
    for d_ in ds: o.update(d_)
    o.update(kw); return o

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'dungeon23'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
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

# ================================================================== Day 23 · Reality (the Legendary Hero arrives). 20 takes, one voice.
import math
ORDER = list(range(1, 21))
GAP = {1: 0.4, 2: 2.1, 3: 0.3, 4: 0.7, 5: 1.5, 6: 0.3, 7: 0.5, 8: 0.7, 9: 0.7, 10: 0.65, 11: 0.85, 12: 0.85, 13: 0.55, 14: 6.85, 15: 2.85, 16: 5.75, 17: 0.3, 18: 0.95, 19: 0.35}       # the silence after each take
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
T = {1: 0.62}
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
# ------------------------------------------------------------------ 1 · cold open, a scene from the end shown first (flat cut-ins): the sword of the Legendary Hero comes down on the Heart
tHk = F30(0.4); t1b = W(1, 2) - 0.1; t1c = W(1, 5) - 0.08; b = T[2] - 0.06
ccut3(0.0, t1b, 1, dict(hsU=K((0.0, 0.2), (tHk, 1.0)), hsCrk=K((tHk, 0), (t1b, 0.5)), hsZero=K((0, 0.7), (0.25, 1)), anImp=IMP(tHk), anSx=278, anSy=345), z0=1.0, z1=1.1, cy=738, shakes=[[tHk, 8]])
ccut3(t1b, t1c, 2, dict(hfBg=2, lhGuard=1), z0=0.74, z1=0.84, x0=-30, y0=150, y1=170, cy=800)
ccut3(t1c, b, 1, dict(hsU=1, hsCrk=K((t1c, 0.5), (b, 0.95)), hsZero=1), z0=1.3, z1=1.5, y0=-120, y1=-150, cy=738, shakes=[[0.0, 3]])
cards.append({'type': 'slam', 't0': -0.12, 't1': round(b - 0.1, 2), 'y': 206, 'l1': 'INFINITE DUNGEON · DAY 23', 'l2': "HE'S HERE", 'size': 88, 'col2': '#ffd43b'})
kfx(tHk, 'riser-1s-strong', 1.1); kfx(0.05, 'whoosh-fast-hard', 0.8); kfx(tHk, 'cinematic-slam-massive', 2.5); kfx(tHk, 'cinematic-metal-big', 1.3); fxg(tHk + 0.02, 'crack', 0.9); flash(tHk + 0.1, 0.3); fxg(tHk + 0.4, 'heartbeat', 0.9)
kfx(t1b, 'whoosh-fast-medium', 0.7); fxg(t1b + 0.1, 'horn', 0.5); kfx(t1c, 'whoosh-fast-medium', 0.6); fxg(t1c + 0.05, 'crack', 0.7); fxg(t1c + 0.35, 'heartbeat', 0.9)
capt(1, [("AT *MIDNIGHT*...", 2), ("THE !LEGENDARY HERO'S!", 3), ("*SWORD* TOUCHED", 2), ("MY !HEART!.", 2)])

# ------------------------------------------------------------------ 2 · eight minutes earlier: he walks up to the barrier, raises his sword, one cut; the cut runs across the dome, the barrier breaks (the first spectacle)
a = T[2] - 0.06; tHud = a; t2b = W(2, 3) - 0.1; tCut = F30(WE(2, 8) + 0.14); tBk = round(tCut + 0.42, 3); tGone = round(tBk + 1.45, 3); b = T[3] - 0.06
cards.append({'type': 'pill', 't0': round(a + 0.05, 2), 't1': round(t2b + 0.45, 2), 'y': 228, 'text': '8 MINUTES EARLIER', 'sub': '11:52 PM', 'border': '#ffd43b', 'color': '#ffd43b'})
scut(a, t2b, *GW(0, 6.2, 4.0), 270, 520, 17.0, 18.2, OUT23(DOME, HOUT, lhD=K((a, 16.0), (t2b, 14.5, 'linear')), lhRun=1), cy=840)
S2 = OUT23(DOME, HOUT, lhD=14.5, lhRaise=K((t2b + 0.1, 0), (t2b + 0.5, 1), (tCut - 0.15, 1), (tCut - 0.1, 0)), lhAtk=K((tCut - 0.14, 0), (tCut + 0.3, 1, 'linear')), anImp=IMP(tCut), anSx=290, anSy=430)
scut(t2b, tCut + 0.1, *GW(0.5, 13.3, 2.1), 270, 560, 58, 66, S2, cy=850, shakes=[[round(tCut - t2b, 2), 6]])
S2w = OUT23(HOUT, brA=1, lhD=14.5, brCut=K((tCut + 0.1, 0), (tBk - 0.04, 1, 'linear')), brBrk=K((tBk, 0), (tGone, 1, 'linear')), zfear=K((tCut, 0), (tBk, 1)), zmouth=3, zears=-1, mnGrin=0)
scut(tCut + 0.1, b, *GW(0, 6.0, 4.2), 270, 520, 16.8, 18.6, S2w, cy=840, shakes=[[0.0, 5], [round(tBk - tCut - 0.1, 2), 10]]); seg('dome', tCut + 0.1, tGone)
fxg(a + 0.05, 'whoosh', 0.5); fxg(a + 0.1, 'pop', 0.5); fxg(a + 0.3, 'march', 0.5); kfx(t2b, 'whoosh-fast-medium', 0.6); fxg(t2b + 0.15, 'shing', 0.8); kfx(tCut, 'riser-1s-strong', 1.1); kfx(tCut - 0.12, 'swish-hard', 1.2)
kfx(tCut, 'cinematic-slam-big', 2.2); fxg(tCut + 0.02, 'cut', 1.0); kfx(tCut + 0.1, 'zip-out-hard', 0.8); kfx(tBk, 'cinematic-thunder-massive', 2.6); kfx(tBk, 'impact-deep-hard', 2.4); fxg(tBk + 0.02, 'crack', 1.0); kfx(tBk + 0.05, 'shimmer-long-bright', 1.3); kfx(tBk + 0.3, 'faller-2s-strong', 0.8); flash(tBk, 0.5)
capt(2, [("*8 MINUTES* EARLIER...", 3), ("HE !CUT! MY", 3), ("*BARRIER*", 1), ("IN !HALF!.", 2)])

# ------------------------------------------------------------------ 3 · Instagram, jerv_mojs: every share counted again, times two; 50 shares = one dark knight. 752 x 2 = 1,504 · 4 · thirty dark knights rise on the avenue
a = T[3] - 0.06; t3b = W(3, 7) - 0.1; t3t = W(3, 14) - 0.06; t3c = W(3, 16) - 0.1; b = T[4] - 0.06
scut(a, t3b, *ZWALL, 270, 600, 88, 96, OUT23(NOD, HOUT, lhD=14.5, zfear=K((a, 1), (W(3, 1), 1), (W(3, 1) + 0.3, 0)), zglow=K((W(3, 4), 0.4), (W(3, 4) + 0.3, 1)), mnGrin=K((a, 0), (W(3, 4), 0), (W(3, 4) + 0.3, 0.8))), cy=790)
cards.append({'type': 'comment', 't0': round(W(3, 1) - 0.15, 2), 't1': round(t3b + 0.9, 2), 'y': 322, 'user': 'jerv_mojs', 'plat': 'INSTAGRAM', 'likes': 9,
              'text': 'Every share from all previous episodes gets counted again and multiplied by two, shares summon a dark knight instead of skeleton for every 50 shares. And also reality manipulation chapter gets unlocked as it is the strongest of them all'})
AVN = OUT23(NOD, HOUT, lhD=14.5, k23A=1)
scut(t3b, t3c, *GW(0, 7.4, 1.6), 270, 600, 29, 31, M(AVN, k23Rise=K((t3t, 0), (t3c, 0.1, 'linear'))), cy=880)
cards.append({'type': 'count', 't0': round(t3b + 1.0, 2), 't1': round(t3t - 0.06, 2), 'y': 300, 'n': 752, 'from': 0, 'dur': 0.8, 'suffix': '', 'sub': 'SHARES SINCE DAY 1', 'color': '#8cff9a'})
cards.append({'type': 'pill', 't0': round(t3t, 2), 't1': round(t3c - 0.05, 2), 'y': 300, 'text': '752 × 2 = 1,504 SHARES', 'sub': 'COUNTED AGAIN, TIMES TWO', 'border': '#8cff9a', 'color': '#8cff9a'})
scut(t3c, b, *GW(-0.1, 4.75, 1.3), 270, 580, 72, 80, OUT23(NOD, k23A=1, k23Only=2, k23Rise=K((t3c + 0.12, 0), (W(3, 21), 1.0, 'linear'))), cy=850, shakes=[[round(W(3, 21) - t3c, 2), 3]])
cards.append({'type': 'pill', 't0': round(W(3, 17), 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': '50 SHARES = 1 DARK KNIGHT', 'sub': 'NEW RULE BY @JERV_MOJS', 'border': '#b48cff', 'color': '#d6c4ff'})
fxg(a + 0.08, 'whoosh', 0.5); fxg(W(3, 1) - 0.15, 'pop', 0.6); kfx(t3b + 0.05, 'whoosh-medium-medium', 0.6); kfx(t3b + 1.0, 'data-countup-short', 0.8); fxg(t3t, 'impact', 0.6); kfx(t3t + 0.02, 'data-number-land', 0.8)
kfx(t3c + 0.02, 'whoosh-fast-medium', 0.6); fxg(t3c + 0.15, 'rumble', 0.6); fxg(t3c + 0.2, 'ghost', 0.4); fxg(W(3, 21), 'clang', 0.7); fxg(W(3, 21) + 0.02, 'growl_low', 0.6)
capt(3, [("BUT *JERV*", 2), ("ON INSTAGRAM", 2), ("CHANGED MY *RULES*:", 3), ("EVERY *SHARE*", 2), ("SINCE *DAY 1*", 3), ("COUNTS AGAIN...", 2), ("!TIMES 2!.", 2), ("AND *50 SHARES*...", 3), ("IS *1*", 2), ("!DARK KNIGHT!.", 2)])
a = T[4] - 0.06; tR30 = a + 0.08; b = T[5] - 0.06; tK30 = round(tR30 + 1.3, 2)
scut(a, b, *GW(0, 7.3, 1.5), 270, 580, 30, 33.5, M(AVN, lhD=K((a, 14.5), (b, 13.9)), lhS=0.2, k23Rise=K((tR30, 0.02), (tR30 + 1.5, 1, 'linear')), zglow=1), cy=880, shakes=[[0.1, 4], [1.2, 3]])
cards.append({'type': 'count', 't0': round(tR30, 2), 't1': round(b - 0.08, 2), 'y': 246, 'n': 30, 'from': 1, 'dur': 1.3, 'suffix': '', 'sub': 'DARK KNIGHTS', 'color': '#c9a6ff'})
kfx(a + 0.04, 'whoosh-medium-hard', 0.7); fxg(tR30, 'rumble', 0.9); kfx(tK30, 'riser-1s-strong', 1.0); fxg(tR30 + 0.1, 'march', 0.8); fxg(tR30 + 0.6, 'march', 0.8); kfx(tK30, 'cinematic-drum-big', 2.0); kfx(tK30, 'boom-hit-strong', 1.6); fxg(tK30 + 0.02, 'clang', 0.8); fxg(tK30 + 0.05, 'growl_low', 0.7); flash(tK30, 0.25)
capt(4, [("THAT'S *30*", 2), ("!DARK KNIGHTS!!", 2)])

# ------------------------------------------------------------------ 5 · he cut through all thirty in one move: a dash through the ranks, a gold streak; a held breath; they all fall
a = T[5] - 0.06; tDs = F30(W(5, 5) - 0.03); tDe = round(tDs + 0.4, 3); tFall = round(tDe + 0.55, 3); tFe = round(tFall + 1.0, 3); b = T[6] - 0.06
scut(a, tDs, *GW(0.3, 12.7, 1.9), 270, 610, 50, 57, M(AVN, lhD=13.9, lhGuard=K((a, 0), (a + 0.4, 0.8))), cy=870)
DSH = OUT23(NOD, lhA=1, lhRoom=0, lhBack=1, lhS=0.2, lhD=13.9, k23A=1, dsU=K((tDs, 0.0005), (tDe, 1, 'linear')), dsA=K((tDs, 1), (tDe + 0.3, 1), (tFall + 0.35, 0)), k23Cut=K((tDs + 0.05, 0), (tDe + 0.1, 1, 'linear')), k23Fall=K((tFall, 0), (tFe, 1, 'linear')),
            lhPlant=K((tDe, 0), (tDe + 0.2, 1)), anSpd=K((tDs, 0.9), (tDe, 0.9), (tDe + 0.15, 0)), anSx=270, anSy=330, zfear=K((tFall, 0), (tFall + 0.4, 1)), zmouth=3)
scut(tDs, b, *GW(0, 7.5, 1.5), 270, 580, 33, 30.5, DSH, cy=880, shakes=[[0.0, 6], [round(tFall - tDs, 2), 8]]); seg('dash', tDs, tFe)
cards.append({'type': 'count', 't0': round(tFall, 2), 't1': round(b - 0.08, 2), 'y': 246, 'n': 0, 'from': 30, 'dur': 0.95, 'suffix': '', 'sub': 'DARK KNIGHTS', 'color': '#ff6a6a'})
kfx(a + 0.04, 'whoosh-fast-medium', 0.6); fxg(a + 0.3, 'shing', 0.6); fxg(tDs - 0.35, 'heartbeat', 0.7); kfx(tDs, 'zip-out-hard', 1.3); kfx(tDs, 'whoosh-fast-hard', 1.3); fxg(tDs + 0.05, 'cut', 0.9); fxg(tDs + 0.17, 'cut', 0.9); fxg(tDs + 0.29, 'cut', 0.9)
kfx(tDe + 0.02, 'impact-light-hard', 1.0); fxg(tDe + 0.2, 'shing', 0.7); kfx(tFall, 'cinematic-thunder-big', 2.4); kfx(tFall, 'boom-drop-strong', 2.0); fxg(tFall + 0.05, 'clang', 0.9); fxg(tFall + 0.3, 'clang', 0.7); fxg(tFall + 0.55, 'clang', 0.6); kfx(tFall + 0.1, 'faller-1s-strong', 0.8); flash(tFall, 0.3)
capt(5, [("HE !CUT! THROUGH", 3), ("ALL *30*...", 2), ("IN !1 MOVE!.", 3)])

# ------------------------------------------------------------------ 6 · then he walked · 7 · past my guards: the spirits flee their armors, the bell rings over him, he goes in
a = T[6] - 0.06; m7 = T[7] - 0.06; b = T[8] - 0.06
GT6 = OUT23(NOD, lhA=1, lhRoom=0, lhBack=1, lhS=0.0, gdDraw=K((a, 1), (m7 + 0.2, 1), (m7 + 0.5, 0)), zfear=1, zmouth=3)
scut(a, m7, *GW(0, 3.4, 2.2), 270, 600, 74, 82, M(GT6, lhD=K((a, 3.3), (a + 0.3, 3.3), (m7, 3.0, 'linear')), lhPlant=K((a, 1), (a + 0.3, 0)), lhRun=K((a + 0.25, 0), (a + 0.4, 1))), cy=870)
scut(m7, b, *GW(0, 5.0, 2.4), 270, 580, 40, 45, M(GT6, lhD=K((m7, 3.0), (b, 2.25, 'linear')), lhRun=1, gdFill=K((m7 + 0.05, 1), (m7 + 0.95, 0.0, 'linear')), spG=K((m7 + 0.7, 1), (b, 0.0)), blRing=K((m7 + 0.3, 0), (b, 1, 'linear')), blSw=K((m7 + 0.3, 0), (m7 + 0.6, 1), (b, 0.3))), cy=860, shakes=[[0.35, 3]]); seg('gate', m7, b)
cards.append({'type': 'pill', 't0': round(m7 + 0.05, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'THE GATE', 'sub': 'BUILT BY @LV.GRAY1', 'border': '#ffffff', 'color': '#ffffff'})
kfx(a + 0.04, 'whoosh-fast-soft', 0.5); fxg(a + 0.3, 'march', 0.6); fxg(a + 0.7, 'march', 0.6); kfx(m7 + 0.02, 'whoosh-fast-medium', 0.7); fxg(m7 + 0.1, 'ghost', 0.8); fxg(m7 + 0.35, 'toll', 0.9); fxg(m7 + 0.5, 'march', 0.6); fxg(m7 + 0.9, 'march', 0.6); fxg(m7 + 0.6, 'clang', 0.5)
capt(6, [("THEN HE *WALKED*.", 3)])
capt(7, [("PAST MY *GUARDS*.", 3)])

# ------------------------------------------------------------------ 8 · my pit: the trapdoor opens under him, he steps over it; the slimes look up
a = T[8] - 0.06; b = T[9] - 0.06; tH8 = round(WE(8, 1) + 0.08, 3)
scut(a, b, *PZ(C5 + 0.4, -0.9), 270, 540, 46, 50, IN23(lhA=1, lhRoom=2, lhU=K((a, C5 - 1.9), (b, C5 + 1.6, 'linear')), lhRun=1, dgHatch=K((tH8 - 0.15, 0), (tH8 + 0.1, 1)), lhHop=K((tH8, 0), (tH8 + 0.5, 1, 'linear')), slLook=-1, slMouth=K((tH8, 0), (tH8 + 0.3, 1))), cy=850, shakes=[[round(tH8 - a - 0.15, 2), 3]]); seg('pit', a, b)
cards.append({'type': 'pill', 't0': round(a + 0.08, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'THE PIT', 'sub': 'BUILT BY @LIGON_M70', 'border': '#8cff9a', 'color': '#8cff9a'})
kfx(a + 0.02, 'whoosh-fast-medium', 0.7); fxg(a + 0.15, 'march', 0.5); fxg(tH8 - 0.15, 'creak', 0.8); fxg(tH8 - 0.1, 'slam', 0.7); kfx(tH8 + 0.02, 'swish-medium', 0.8); fxg(tH8 + 0.5, 'thud', 0.7); kfx(tH8 + 0.3, 'notification-failure-wobble', 0.7)
capt(8, [("MY *PIT*.", 2)])

# ------------------------------------------------------------------ 9 · my skeletons: one cut, a crescent of light down the tunnel, the patrol falls apart; the necromancer raises his hand: nothing gets up
a = T[9] - 0.06; b = T[10] - 0.06; tS9 = round(WE(9, 1) - 0.12, 3)
SK9 = IN23(lhA=1, lhRoom=2, lhU=K((a, 111.9), (tS9, 113.6, 'linear')), lhRun=K((a, 1), (tS9 - 0.05, 1), (tS9, 0)), lhAtk=K((tS9, 0), (tS9 + 0.4, 1, 'linear')), swA=K((tS9 + 0.14, 0), (tS9 + 0.62, 1, 'linear')), swP0=list(PZ(114.4, 1.2)), swP1=list(PZ(124.6, 1.2)), swK=1.1,
           pshat=K((tS9 + 0.24, 0), (tS9 + 0.8, 1, 'linear')), nCast=K((tS9 + 0.6, 0), (b, 1)))
scut(a, b, *PZ(117.4, 1.0), 270, 540, 40, 44, SK9, cy=850, shakes=[[round(tS9 - a + 0.25, 2), 5]]); seg('skel', a, b)
cards.append({'type': 'pill', 't0': round(a + 0.08, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'THE NECROMANCER', 'sub': 'BUILT BY @AXEV03', 'border': '#8cff9a', 'color': '#8cff9a'})
kfx(a + 0.02, 'whoosh-fast-medium', 0.7); fxg(a + 0.1, 'march', 0.5); kfx(tS9 + 0.1, 'swish-hard', 1.2); fxg(tS9 + 0.14, 'cut', 0.9); kfx(tS9 + 0.3, 'impact-medium-hard', 1.4); fxg(tS9 + 0.32, 'clash', 0.7); fxg(tS9 + 0.45, 'thud', 0.6); fxg(tS9 + 0.62, 'thud', 0.5)
capt(9, [("MY *SKELETONS*.", 2)])

# ------------------------------------------------------------------ 10 · my arrows: the stone sinks, the wall fires; his sword is already up
a = T[10] - 0.06; b = T[11] - 0.06; tV10 = round(WE(10, 1) - 0.1, 3); HP10 = PZ(C2 - 0.55, 0)                    # he turns round: the arrows come from behind him, and stop on his blade
AR10 = IN23(lhA=1, lhRoom=2, lhU=K((a, C2 - 2.0), (tV10 + 0.1, C2 - 0.55, 'linear')), lhRun=K((a, 1), (tV10 + 0.05, 1), (tV10 + 0.12, 0)), dgPlate=K((tV10, 0), (tV10 + 0.08, 1)), qVolley=K((tV10 + 0.04, 0), (tV10 + 0.62, 1, 'linear')), qVP=[round(HP10[0] - 0.3, 3), round(HP10[1] + 0.3, 3), round(HP10[2] + 1.3, 3)], lhF=K((a, 1), (tV10 + 0.02, 1), (tV10 + 0.05, -1)),
            lhGuard=K((tV10, 0), (tV10 + 0.14, 1)), spkA=K((tV10 + 0.24, 0), (tV10 + 0.85, 1, 'linear')), spkP=[round(HP10[0] - 0.28, 3), round(HP10[1] + 0.28, 3), round(HP10[2] + 1.4, 3)], spkK=1.0)
scut(a, b, *PZ(C2 - 0.6, 1.0), 270, 540, 50, 55, AR10, cy=850, shakes=[[round(tV10 - a + 0.24, 2), 4]]); seg('arrows', a, b)
cards.append({'type': 'pill', 't0': round(a + 0.08, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'THE ARROW WALL', 'sub': 'BUILT BY @MOTO.K$AWX', 'border': '#5ef2ff', 'color': '#5ef2ff'})
kfx(a + 0.02, 'whoosh-fast-medium', 0.7); fxg(a + 0.1, 'march', 0.5); fxg(tV10, 'lockclick', 0.9); kfx(tV10 + 0.05, 'zip-out-hard', 0.9); kfx(tV10 + 0.12, 'zip-out-medium', 0.8); fxg(tV10 + 0.26, 'clash', 0.8); fxg(tV10 + 0.36, 'clang', 0.6); fxg(tV10 + 0.46, 'clash', 0.6); fxg(tV10 + 0.56, 'clang', 0.5)
capt(10, [("MY *ARROWS*.", 2)])

# ------------------------------------------------------------------ 11 · my Minotaur: he charges down the corridor of the labyrinth, swings; the blade stops him; he drops to his knees
a = T[11] - 0.06; b = T[12] - 0.06; tM11 = round(WE(11, 1) - 0.02, 3)
MN11 = IN23(lhA=1, lhRoom=1, lhX=K((a, -34.7), (tM11 - 0.1, -35.6, 'linear')), lhY=-0.35, lhZ=LB, lhF=-1, lhRun=K((a, 1), (tM11 - 0.15, 1), (tM11 - 0.1, 0)), lhGuard=K((tM11 - 0.16, 0), (tM11 - 0.02, 1), (tM11 + 0.35, 1), (tM11 + 0.5, 0)),
            mnPath=[-40.2, -0.35, -37.0, -0.35], mnU=K((a, 0.0), (tM11, 3.1, 'linear')), mnf=1, mnRise=K((a, 1), (tM11 + 0.22, 1), (tM11 + 0.6, 0.0)), mnRun=K((a, 1), (tM11, 1), (tM11 + 0.05, 0)), mnRoar=K((a, 1), (tM11 + 0.2, 1), (tM11 + 0.4, 0)), mnSwing=K((tM11 - 0.22, 0), (tM11 + 0.04, 1)),
            spkA=K((tM11, 0), (tM11 + 0.6, 1, 'linear')), spkP=[-36.25, -0.35, LB + 1.7], spkK=1.3)
scut(a, b, -37.0, -0.35, LB + 1.5, 270, 540, 56, 62, MN11, cy=850, shakes=[[round(tM11 - a, 2), 8]]); seg('mino', a, b)
cards.append({'type': 'pill', 't0': round(a + 0.08, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'THE MINOTAUR', 'sub': 'BUILT BY ED (TIKTOK)', 'border': '#5ef2ff', 'color': '#5ef2ff'})
kfx(a + 0.02, 'whoosh-fast-medium', 0.7); fxg(a + 0.05, 'roar', 0.6); fxg(a + 0.15, 'rumble', 0.6); kfx(tM11, 'cinematic-slam-big', 2.2); fxg(tM11 + 0.01, 'clash', 1.0); kfx(tM11 + 0.05, 'cinematic-metal-big', 1.2); fxg(tM11 + 0.55, 'thud', 0.9); flash(tM11, 0.2)
capt(11, [("MY *MINOTAUR*.", 2)])

# ------------------------------------------------------------------ 12 · my hydra: five heads roar; one cut; they sink
a = T[12] - 0.06; b = T[13] - 0.06; tS12 = round(WE(12, 1) - 0.2, 3)
HY12 = IN23(lhA=1, lhRoom=3, lhX=K((a, -31.7), (tS12, -32.7, 'linear')), lhY=-1.7, lhZ=HZF, lhF=-1, lhRun=K((a, 1), (tS12 - 0.05, 1), (tS12, 0)), hyRoar=K((a, 0.3), (tS12, 1), (tS12 + 0.5, 1), (tS12 + 0.8, 0)), lhAtk=K((tS12, 0), (tS12 + 0.4, 1, 'linear')),
            swA=K((tS12 + 0.14, 0), (tS12 + 0.6, 1, 'linear')), swP0=[-33.3, -1.9, HZF + 1.3], swP1=[-40.0, -2.6, HZF + 2.7], swK=1.5, hyA=K((tS12 + 0.42, 1), (tS12 + 1.05, 0.1)), hySpl=K((tS12 + 0.55, 0), (tS12 + 1.35, 1, 'linear')))
scut(a, b, -36.4, -2.6, HZF + 2.5, 270, 540, 44, 48, HY12, cy=850, shakes=[[round(tS12 - a + 0.3, 2), 6]]); seg('hydra', a, b)
cards.append({'type': 'pill', 't0': round(a + 0.08, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'THE HYDRA', 'sub': 'BUILT BY @KYLERALBERT1', 'border': '#8cff9a', 'color': '#8cff9a'})
kfx(a + 0.02, 'whoosh-fast-medium', 0.7); fxg(a + 0.05, 'roar', 0.7); kfx(tS12 + 0.1, 'swish-hard', 1.2); fxg(tS12 + 0.14, 'cut', 1.0); kfx(tS12 + 0.36, 'impact-heavy-hard', 1.6); fxg(tS12 + 0.6, 'splash', 1.0); kfx(tS12 + 0.62, 'props-splash', 1.0)
capt(12, [("MY *HYDRA*.", 2)])

# ------------------------------------------------------------------ 13 · he never even ran (a cut-in: the hero, close, walking; almost silence)
a = T[13] - 0.06; b = T[14] - 0.06
ccut3(a, b, 2, dict(hfBg=1, hfWalk=1), z0=0.74, z1=0.9, x0=-30, y0=150, y1=175, cy=820, drift=1)
kfx(a + 0.02, 'whoosh-slow-medium', 0.6); fxg(a + 0.15, 'march', 0.7); fxg(a + 0.6, 'march', 0.7); fxg(a + 1.05, 'march', 0.7); fxg(a + 0.3, 'heartbeat', 0.8); fxg(a + 1.2, 'heartbeat', 0.8)
capt(13, [("HE NEVER", 2), ("EVEN !RAN!.", 2)])

# ------------------------------------------------------------------ 14 · he hunts dragons, and Minus is half dragon: the Heart room. Then the duel, without a word:
#   the clash (cut-in) · two blows on the shield, it breaks · Minus vanishes, comes back behind him, breathes fire: the blade splits it · one cut: Minus is down · he walks to the Heart, raises his sword · midnight
a = T[14] - 0.06; t14b = W(14, 3) - 0.14; e14 = END(14); tCl = F30(e14 + 0.12)
HR = dict(lhA=1, lhRoom=1, lhZ=HZF, spB=0)
ZIN = dict(zx=ZD[0], zy=ZD[1], zz=HZF, zf=1, zfear=1, zmouth=3, zears=-1)
MIN = dict(mhA=1, mhY=MD[1], mhBook=1)
R14 = IN23(HR, ZIN, MIN, lhX=K((a, -43.4), (t14b + 0.25, HD[0], 'linear')), lhY=HD[1], lhF=-1, lhRun=K((a, 1), (t14b + 0.2, 1), (t14b + 0.3, 0)), mhX=MD[0], mhZ=MD[2], mhF=1, mhFly=1, mhBookO=1, mhGrin=0.1, mhCast=K((t14b - 0.4, 0), (t14b, 1)))
scut(a, t14b, -47.6, -3.1, HZF + 1.8, 270, 560, 50, 56, R14, cy=870)
cards.append({'type': 'pill', 't0': round(W(14, 1) - 0.05, 2), 't1': round(t14b - 0.05, 2), 'y': 228, 'text': 'THE LEGENDARY HERO', 'sub': 'HE HUNTS DRAGONS', 'border': '#ef5a4a', 'color': '#ffd43b'})
ccut3(t14b, tCl + 0.1, 3, dict(clU=K((t14b, 0), (t14b + 0.42, 1)), clHit=K((tCl, 0), (tCl + 0.5, 1)), anImp=IMP(tCl), anSx=296, anSy=462), z0=1.0, z1=1.0, cy=905, shakes=[[round(tCl - t14b, 2), 8]])
tD1 = round(tCl + 0.1, 3); tD2 = round(tD1 + 1.15, 3); tD3 = round(tD2 + 1.45, 3); tD4 = round(tD3 + 1.1, 3); tD5 = round(tD4 + 1.4, 3); tMid = F30(tD5 + 0.5); b = T[15] - 0.06
DU = IN23(HR, ZIN, MIN, lhY=HD[1])
D1 = M(DU, lhX=HD[0], lhF=-1, mhX=MD[0], mhZ=MD[2], mhF=1, mhFly=1, mhBookO=1, mhGrin=0, mhCast=1, shF=1, shA=K((tD1, 1), (tD2, 1)), lhAtk=K((tD1 + 0.05, 0), (tD1 + 0.4, 1, 'linear'), (tD1 + 0.45, 0), (tD1 + 0.82, 1, 'linear')),
       shHit=K((tD1 + 0.2, 0), (tD1 + 0.55, 1, 'linear'), (tD1 + 0.6, 0)), shBrk=K((tD1 + 0.66, 0), (tD1 + 1.1, 1, 'linear')))
scut(tD1, tD2, -47.3, -3.2, HZF + 2.0, 270, 560, 76, 83, D1, cy=880, shakes=[[0.24, 6], [0.68, 9]]); seg('d1', tD1, tD2)
tSw = round(tD2 + 0.3, 3)                                                                   # he is gone ... and over him
D2 = M(DU, lhX=HD[0], lhF=-1, mhX=K((tSw, MD[0]), (tSw + 0.01, MB[0])), mhZ=K((tSw, MD[2]), (tSw + 0.01, MB[2])), mhF=1, mhFly=1, mhBookO=1, mhGrin=0.7, mhInv=K((tD2, 0), (tD2 + 0.2, 1), (tSw + 0.1, 1), (tSw + 0.28, 0)), shA=0,
       mhFire=K((tSw + 0.32, 0), (tD3 - 0.05, 0.97, 'linear')), mhFireT=[HD[0] - 0.1, HD[1], HZF + 2.5], lhRaise=K((tSw + 0.2, 0), (tSw + 0.4, 1)), spkA=K((tSw + 0.55, 0), (tD3 - 0.1, 0.9, 'linear')), spkP=[HD[0] - 0.2, HD[1], HZF + 3.0], spkK=1.0)
scut(tD2, tD3, -46.9, -3.2, HZF + 2.6, 270, 560, 70, 66, D2, cy=880, shakes=[[round(tSw + 0.55 - tD2, 2), 5]]); seg('d2', tD2, tD3)
D3 = M(DU, lhX=HD[0], lhF=-1, mhF=1, mhInv=0, shA=0, lhRaise=K((tD3, 1), (tD3 + 0.06, 0)), lhAtk=K((tD3, 0), (tD3 + 0.36, 1, 'linear')), swA=K((tD3 + 0.1, 0), (tD3 + 0.42, 1, 'linear')), swP0=[HD[0] - 0.2, HD[1], HZF + 2.2], swP1=[MB[0], MB[1], HZF + 4.6], swK=1.0,
       mhX=K((tD3 + 0.3, MB[0]), (tD3 + 0.8, MDN[0])), mhY=K((tD3 + 0.3, MB[1]), (tD3 + 0.8, MDN[1])), mhZ=K((tD3 + 0.3, MB[2]), (tD3 + 0.8, 0.0, 'in')), mhFly=K((tD3 + 0.3, 1), (tD3 + 0.45, 0)), mhDown=K((tD3 + 0.3, 0), (tD3 + 0.8, 1)), mhBookO=K((tD3 + 0.3, 1), (tD3 + 0.31, 0)), mhGrin=0,
       spkA=K((tD3 + 0.3, 0), (tD3 + 0.85, 1, 'linear')), spkP=[MB[0], MB[1], HZF + 4.0], spkK=1.4)
scut(tD3, tD4, -46.8, -2.9, HZF + 2.3, 270, 560, 66, 62, D3, cy=880, shakes=[[0.3, 9], [0.8, 5]]); seg('d3', tD3, tD4)
DWN = dict(mhX=MDN[0], mhY=MDN[1], mhZ=0, mhF=-1, mhFly=0, mhDown=1, mhGrin=0, mhBookO=0)
D4 = M(DU, DWN, lhX=K((tD4 + 0.1, HD[0]), (tD4 + 0.9, HS[0], 'linear')), lhY=K((tD4 + 0.1, HD[1]), (tD4 + 0.9, HS[1], 'linear')), lhF=-1, lhRun=K((tD4, 0), (tD4 + 0.1, 1), (tD4 + 0.85, 1), (tD4 + 0.93, 0)), lhRaise=K((tD4 + 0.9, 0), (tD4 + 1.28, 1)), zbang=K((tD4 + 0.85, 0), (tD4 + 1.05, 1)))
scut(tD4, tD5, -48.6, -3.1, HZF + 2.0, 270, 560, 58, 66, D4, cy=880); seg('d4', tD4, tD5)
ccut3(tD5, b, 1, dict(hsU=K((tD5, 0.1), (tMid, 1.0)), hsCrk=K((tMid, 0), (b, 0.85)), hsZero=1, anImp=IMP(tMid, 3, 2), anSx=278, anSy=340), z0=1.04, z1=1.2, y0=-10, y1=-40, cy=738, noHud=False, shakes=[[round(tMid - tD5, 2), 10]]); seg('strike', tD5, b)
cards.append({'type': 'pill', 't0': round(tMid + 0.2, 2), 't1': round(b - 0.1, 2), 'y': 228, 'text': 'IF THE HEART BREAKS: GAME OVER', 'sub': '12:00 AM · MIDNIGHT', 'border': '#ef5a4a', 'color': '#ff6a6a'})
fxg(a + 0.08, 'whoosh', 0.5); fxg(a + 0.2, 'march', 0.6); fxg(a + 0.65, 'march', 0.6); fxg(W(14, 1), 'horn', 0.5); kfx(t14b, 'whoosh-medium-hard', 0.9); fxg(t14b + 0.1, 'shing', 0.7); fxg(t14b + 0.15, 'orb', 0.6); kfx(tCl, 'riser-1s-strong', 1.1)
kfx(tCl, 'cinematic-slam-massive', 2.6); fxg(tCl + 0.01, 'clash', 1.0); kfx(tCl + 0.04, 'cinematic-metal-massive', 1.4); flash(tCl + 0.1, 0.3)
kfx(tD1 + 0.1, 'swish-hard', 1.0); fxg(tD1 + 0.22, 'clash', 0.9); kfx(tD1 + 0.22, 'impact-medium-hard', 1.3); kfx(tD1 + 0.5, 'swish-hard', 1.0); kfx(tD1 + 0.66, 'cinematic-slam-big', 2.0); fxg(tD1 + 0.68, 'crack', 1.0); kfx(tD1 + 0.7, 'shimmer-short-bright', 0.9)
kfx(tD2 + 0.02, 'appear-poof', 0.9); kfx(tSw + 0.12, 'appear-materialise', 0.8); fxg(tSw + 0.3, 'growl', 0.8); fxg(tSw + 0.36, 'sizzle', 0.9); kfx(tSw + 0.35, 'whoosh-slow-hard', 1.0); fxg(tSw + 0.62, 'clash', 0.6); fxg(tSw + 0.8, 'sizzle', 0.8)
kfx(tD3 + 0.05, 'swish-hard', 1.2); fxg(tD3 + 0.12, 'cut', 1.0); kfx(tD3 + 0.3, 'cinematic-slam-big', 2.2); kfx(tD3 + 0.3, 'impact-heavy-hard', 1.6); fxg(tD3 + 0.72, 'thud', 1.0); flash(tD3 + 0.3, 0.25)
fxg(tD4 + 0.15, 'march', 0.8); fxg(tD4 + 0.5, 'march', 0.8); fxg(tD4 + 0.85, 'march', 0.8); fxg(tD4 + 0.2, 'heartbeat', 0.9); fxg(tD4 + 0.95, 'shing', 0.9); fxg(tD4 + 1.0, 'heartbeat', 1.0); kfx(tMid, 'riser-1s-strong', 1.2)
kfx(tMid, 'cinematic-slam-massive', 2.8); kfx(tMid, 'cinematic-metal-big', 1.6); fxg(tMid + 0.02, 'crack', 1.0); fxg(tMid + 0.05, 'toll', 1.0); flash(tMid + 5 / 30, 0.35); fxg(tMid + 0.7, 'heartbeat', 1.0); fxg(tMid + 1.5, 'heartbeat', 0.8)
capt(14, [("HE !HUNTS!", 2), ("!DRAGONS!.", 1), ("AND *MINUS*...", 2), ("IS *HALF*", 2), ("!DRAGON!.", 1)])

# ------------------------------------------------------------------ 15 · jerv picked the chapter: Reality, the strongest of them all (the page of the chapters); but every chapter needs a key, and I only had one (Zero, the red key)
#   then, without a word: he throws it · it goes into the seal of REALITY and turns · THE CLUE, 0.5 s: on the hero's chest, a keyhole lights up red · the chains break: OPEN
a = T[15] - 0.06; t15r = W(15, 4) - 0.06; t15b = W(15, 10) - 0.1; t15k = W(15, 15) - 0.06; e15 = END(15); tThr = F30(e15 + 0.22); tK2 = round(tThr + 0.5, 3); tClue = F30(tK2 + 0.62); tK3 = round(tClue + 0.5, 3); tOpn = round(tK3 + 0.38, 3); b = T[16] - 0.06
PG5 = dict(bkO=1, bkSil=0, bkKey=0.2, bkPg=5, bkCa=1)
ccut(a, t15b, 1, M(PG5, bkFlip=K((a, 7), (a + 0.24, 8, 'linear')), bkCa=K((a, 0), (a + 0.2, 0), (a + 0.34, 1)), bkL2=K((t15r, 0), (t15r + 0.35, 1))), z0=1.08, z1=1.3, x0=30, y0=-10, x1=56, cy=746, shakes=[[round(t15r - a, 2), 3]])
cards.append({'type': 'pill', 't0': round(t15r, 2), 't1': round(t15b - 0.05, 2), 'y': 182, 'text': 'TOP COMMENT: REALITY', 'sub': '@JERV_MOJS · INSTAGRAM', 'border': '#ffd43b', 'color': '#ffd43b'})
AFT = M(DU, DWN, lhX=HS[0], lhY=HS[1], lhF=-1, lhGuard=0.6, dgCrack=1, mhDown=0.55, mhBookO=1)                                   # after midnight: his sword on the Heart, Minus sitting up with the book
scut(t15b, tThr, ZD[0] + 0.25, ZD[1], HZF + 1.3, 270, 580, 100, 112, M(AFT, zfear=K((t15b, 1), (t15k - 0.3, 0.3)), zmouth=0, zk23=K((t15k - 0.55, 0), (t15k - 0.25, 1)), zlooky=K((t15k - 0.5, 0), (t15k, -1)), zears=K((t15b, -1), (t15k, 0.5))), cy=870, shakes=[[round(t15k - t15b, 2), 2]])
tKf = round(tThr + 0.24, 3)
scut(tThr, tKf, -49.0, -2.8, HZF + 1.9, 270, 560, 54, 52, M(AFT, zfear=0, zmouth=3, zears=1, kyT=K((tThr, 0.01), (tKf + 0.3, 0.99, 'linear')), kyP0=[ZD[0] + 0.4, ZD[1], HZF + 2.4], kyP1=[MDN[0] - 0.2, MDN[1], HZF + 0.8]), cy=870)
ccut3(tKf, tK2, 4, dict(kfU=K((tKf, 0.1), (tK2, 1.0, 'linear')), anSpd=0.8, anSx=430, anSy=290), z0=1.0, z1=1.12, cy=880, drift=0)
ccut(tK2, tClue, 1, M(PG5, bkL2=1, bkUn2=K((tK2, 0.0), (tClue, 0.44, 'linear'))), z0=1.5, z1=1.7, x0=64, y0=-2, cy=746)
ccut3(tClue, tK3, 2, dict(hfBg=2, lhGuard=0, hfKey=K((tClue, 0.15), (tClue + 0.1, 1), (tK3, 1))), z0=1.5, z1=1.58, x0=30, y0=-40, cy=880, drift=0)
ccut(tK3, b, 1, M(PG5, bkL2=1, bkUn2=K((tK3, 0.44), (tK3 + 0.75, 1.0, 'linear'))), z0=1.6, z1=1.42, x0=64, y0=-2, x1=52, cy=746, shakes=[[round(tOpn - tK3, 2), 6]])
fxg(a + 0.05, 'orb', 0.5); kfx(a + 0.06, 'props-page-turn', 0.9); fxg(t15r, 'ding', 0.7); kfx(t15r + 0.02, 'shimmer-short-bright', 0.7); fxg(W(15, 13), 'chain', 0.5); kfx(t15b + 0.02, 'whoosh-fast-soft', 0.5); fxg(t15k - 0.5, 'shing', 0.7); kfx(t15k - 0.45, 'shimmer-medium-sparkle', 0.6); fxg(t15k, 'heartbeat', 0.8)
kfx(tThr, 'swish-hard', 1.0); kfx(tThr + 0.02, 'whoosh-medium-hard', 0.9); kfx(tK2, 'zip-in-hard', 0.9); kfx(tK2 + 0.3, 'mechanical-latch-heavy', 1.2); fxg(tK2 + 0.5, 'lockclick', 1.0)
fxg(tClue, 'heartbeat', 1.0); fxg(tClue + 0.02, 'zap', 0.15); kfx(tK3 + 0.02, 'mechanical-lock-heavy', 1.4); fxg(tK3 + 0.2, 'chain', 0.8); kfx(tOpn, 'cinematic-drum-big', 2.2); kfx(tOpn, 'boom-hit-strong', 1.6); kfx(tOpn + 0.02, 'shimmer-long-bright', 1.1); flash(tOpn, 0.35)
capt(15, [("*JERV* PICKED", 2), ("THE CHAPTER:", 2), ("*REALITY*.", 1), ("THE *STRONGEST*", 2), ("OF THEM ALL.", 3), ("BUT EVERY CHAPTER", 3), ("NEEDS A !KEY!...", 3), ("AND I ONLY", 3), ("HAD !1!.", 2)])

# ------------------------------------------------------------------ 16 · so Minus rewrote one line: THE HERO REACHED THE HEART, struck; THE HERO NEVER GOT IN writes itself. Then the night rewinds (the second spectacle)
a = T[16] - 0.06; e16 = END(16); tWr = round(e16 + 0.12, 3); tWe = round(tWr + 1.35, 3); tRw = F30(tWe + 0.5)
ccut(a, tRw, 1, dict(bkO=1, bkSil=0, bkKey=0.2, bkPg=4, bkFlip=K((a, 8), (a + 0.24, 9, 'linear')), bkCa=K((a, 0), (a + 0.2, 0), (a + 0.32, 1)), rwS=K((W(16, 2) - 0.05, 0), (e16 + 0.05, 1, 'linear')), rwW=K((tWr, 0), (tWe, 1, 'linear'))),
     z0=1.12, z1=1.46, x0=30, y0=-6, x1=84, y1=-18, cy=760, shakes=[[round(tWe - a, 2), 5]])
fxg(a + 0.05, 'orb', 0.5); kfx(a + 0.06, 'props-page-turn', 0.9); kfx(W(16, 2), 'writing-marker-draw', 0.9); kfx(W(16, 2) + 0.35, 'writing-marker-draw', 0.9); kfx(W(16, 3) + 0.25, 'writing-marker-draw', 0.9)
kfx(tWr, 'writing-pen-write', 1.0); kfx(tWr + 0.5, 'writing-pen-write', 1.0); kfx(tWr + 0.95, 'writing-pen-write', 1.0); kfx(tRw, 'riser-2s-strong', 1.3); fxg(tWe, 'impact', 0.7); kfx(tWe + 0.02, 'shimmer-long-sparkle', 1.0); fxg(tWe + 0.1, 'heartbeat', 0.9)
capt(16, [("SO *MINUS*", 2), ("REWROTE", 1), ("!1 LINE!.", 2)])
RV = [('strike', 0.42), ('d4', 0.3), ('d3', 0.3), ('d2', 0.3), ('d1', 0.28), ('hydra', 0.3), ('mino', 0.3), ('arrows', 0.26), ('skel', 0.3), ('pit', 0.26), ('gate', 0.3), ('dash', 0.44), ('dome', 0.5)]
tRe = round(T[17] - 0.3, 3); kR = (tRe - tRw) / sum(d_ for _, d_ in RV); rT = {}; tt_ = tRw
for nm_, d_ in RV: rT[nm_] = (round(tt_, 3), round(tt_ + d_ * kR, 3)); rev(nm_, *rT[nm_]); tt_ += d_ * kR
kfx(tRw, 'cinematic-slam-big', 2.0); kfx(tRw + 0.02, 'reverse-whoosh-long-strong', 1.4); fxg(tRw + 0.05, 'rewind', 1.0); kfx(tRw + 0.1, 'digital-glitch-clear', 0.9); kfx(tRw + 1.0, 'time-clock-fast', 0.9); kfx(tRw + 1.1, 'digital-scramble', 0.7); fxg(tRw + 1.3, 'rewind', 0.9)
kfx(tRw + 2.0, 'reverse-whoosh-long-strong', 1.2); kfx(tRw + 2.2, 'digital-glitch-clear', 0.8); fxg(tRw + 2.5, 'rewind', 0.9); kfx(tRe, 'riser-1s-strong', 1.2); kfx(tRe, 'boom-drop-strong', 2.2); kfx(tRe + 0.02, 'shimmer-long-bright', 1.0); flash(tRw, 0.6); flash(tRe, 0.5)

# ------------------------------------------------------------------ 17 · 11:52, again: the barrier stands, he is outside, my knights are back, my Heart is beating
a = T[17] - 0.06; t17b = W(17, 4) - 0.1; t17c = W(17, 6) - 0.1; t17d = W(17, 10) - 0.1; b = T[18] - 0.06
NEW = OUT23(DOME, HOUT, lhD=14.5, k23A=1, zKey=0)
cut(tRe, [[0] + A(*GW(0, 6.2, 4.0), 270, 520, 18.0) + [18.0], [round(t17b - tRe, 3)] + A(*GW(0, 6.2, 4.0), 270, 520, 19.2) + [19.2, 'sine']], night=0, noHud=False, logz=True, px=True, drift=2.0, push=0.0, set=dict(DGB, **M(NEW, brFl=K((tRe, 1), (tRe + 0.5, 0)))), cy=840)
cards.append({'type': 'pill', 't0': round(T[17] - 0.05, 2), 't1': round(t17b - 0.05, 2), 'y': 228, 'text': '11:52 PM', 'sub': 'AGAIN', 'border': '#ffd43b', 'color': '#ffd43b'})
scut(t17b, t17c, *GW(0.5, 13.3, 2.1), 270, 560, 58, 62, NEW, cy=850)
scut(t17c, t17d, *GW(0, 7.3, 1.5), 270, 580, 31, 33, NEW, cy=880)
scut(t17d, b, HC23[0] + 0.3, HC23[1] + 0.4, HZF + 2.4, 270, 540, 52, 58, IN23(spB=1, zx=None, zy=None, zz=None), cy=860)
fxg(T[17], 'pop', 0.5); fxg(W(17, 3), 'tick', 0.6); kfx(t17b + 0.02, 'whoosh-fast-soft', 0.5); fxg(t17b + 0.2, 'orb', 0.4); kfx(t17c + 0.02, 'whoosh-fast-soft', 0.5); fxg(t17c + 0.15, 'clang', 0.6); fxg(t17c + 0.2, 'growl_low', 0.5); kfx(t17d + 0.02, 'whoosh-fast-soft', 0.5); fxg(t17d + 0.25, 'heartbeat', 1.0); fxg(t17d + 1.1, 'heartbeat', 0.9)
capt(17, [("*11:52*.", 3), ("AGAIN.", 1), ("HE'S *OUTSIDE*.", 2), ("MY *KNIGHTS*", 2), ("ARE BACK.", 2), ("MY !HEART!", 2), ("IS BEATING.", 2)])

# ------------------------------------------------------------------ 18 · it cost me my only key (Zero, his empty hand); dr doom on TikTok wanted chaos: chaos does not need a key (its seal cracks by itself)
a = T[18] - 0.06; t18b = W(18, 6) - 0.1; t18c = W(18, 13) - 0.1; tBst = round(WE(18, 17) + 0.06, 3); b = T[19] - 0.06
scut(a, t18b, *ZWALL, 270, 600, 92, 100, M(NEW, zears=-1, zlooky=1, bkHO=1, mnGrin=0.5), cy=790)
PG5b = M(PG5, bkL2=1, bkUn2=1)
ccut(t18b, t18c, 1, M(PG5b, bkL3=K((W(18, 12) - 0.05, 0), (W(18, 12) + 0.3, 1)), bkUn3=K((W(18, 12), 0), (t18c, 0.2, 'linear'))), z0=1.2, z1=1.34, x0=44, y0=40, x1=56, y1=60, cy=800)
cards.append({'type': 'comment', 't0': round(W(18, 7) - 0.2, 2), 't1': round(t18c - 0.05, 2), 'y': 250, 'user': 'dr doom', 'plat': 'TIKTOK', 'noAt': 1, 'badge': 'FIRST COMMENT', 'likes': 1, 'text': 'chaos', 'tsize': 24})
ccut(t18c, b, 1, M(PG5b, bkL3=1, bkUn3=K((t18c, 0.2), (tBst, 0.45, 'linear'), (b, 1.0, 'linear'))), z0=1.5, z1=1.74, x0=62, y0=96, y1=104, cy=800, shakes=[[round(tBst - t18c, 2), 8]])
kfx(a + 0.04, 'whoosh-fast-soft', 0.5); kfx(W(18, 5), 'notification-failure-low', 0.7); kfx(t18b + 0.02, 'whoosh-fast-medium', 0.6); fxg(W(18, 7) - 0.2, 'pop', 0.6); fxg(W(18, 12), 'growl_low', 0.7); fxg(W(18, 12) + 0.1, 'chain', 0.7)
kfx(t18c + 0.02, 'whoosh-fast-medium', 0.6); fxg(t18c + 0.1, 'crack', 0.8); fxg(t18c + 0.5, 'crack', 0.8); kfx(tBst, 'cinematic-thunder-big', 2.4); kfx(tBst, 'cinematic-slam-big', 1.8); fxg(tBst + 0.03, 'crack', 1.0); kfx(tBst + 0.05, 'digital-corrupt', 0.9); fxg(tBst + 0.1, 'growl', 0.8); flash(tBst, 0.3)
capt(18, [("IT COST ME", 3), ("MY ONLY !KEY!.", 3), ("AND *DR*  *DOOM*", 3), ("ON TIKTOK", 2), ("WANTED !CHAOS!...", 2), ("!CHAOS!", 1), ("DOESN'T NEED", 2), ("A KEY.", 2)])

# ------------------------------------------------------------------ 19 · it is open: what does it do? you decide · 20 · 79 likes: 1,219 XP; new here? follow
a = T[19] - 0.06; d_ = T[20] - 0.06
END23 = M(NEW, bkHO=1, mnCast=0.6, mnGrin=0)
scut(a, d_, *GW(0.4, 2.6, 5.6), 270, 640, 40, 33, END23, cy=850)
cards.append({'type': 'vote', 't0': round(W(19, 2) - 0.05, 2), 't1': round(d_ - 0.05, 2), 'y': 300, 's': 0.86, 'l1': '!CHAOS! IS OPEN.', 'l2': '*WHAT DOES IT DO?*', 'pill': 'MOST LIKED COMMENT WINS'})
kfx(a + 0.04, 'whoosh-medium-medium', 0.6); fxg(W(19, 2) - 0.05, 'impact', 0.6); fxg(W(19, 6), 'ding', 0.5); fxg(W(19, 8), 'ding', 0.4)
capt(19, [("IT'S !OPEN!.", 2), ("WHAT DOES", 2), ("IT *DO*?", 2), ("*YOU* DECIDE.", 2), ("THE MOST LIKED", 3), ("COMMENT WINS.", 2)])
D = round(END(20) + 2.1, 2)
a = T[20] - 0.06; t20n = W(20, 10) - 0.08; tL = W(20, 0) - 0.05; tX = W(20, 3) - 0.05
scut(a, t20n, *ZWALL, 270, 600, 86, 94, M(END23, zglow=K((a, 0.4), (tX, 0.4), (tX + 0.4, 1)), zears=1, zlooky=0), cy=790, shakes=[[round(tX - a, 2), 3]])
cards.append({'type': 'count', 't0': round(tL, 2), 't1': round(tX - 0.08, 2), 'y': 300, 'n': 79, 'from': 0, 'dur': 0.8, 'suffix': '', 'sub': 'LIKES', 'color': '#ff6a8a'})
cards.append({'type': 'pill', 't0': round(tX, 2), 't1': round(t20n - 0.05, 2), 'y': 300, 'text': '1,219 / 2,000 XP', 'sub': '+79 XP', 'border': '#8cff9a', 'color': '#8cff9a'})
scut(t20n, D, *GW(-1.2, 6.2, 4.0), 270, 560, 17.6, 18.4, END23, cy=780)
cards.append({'type': 'rules', 't0': round(t20n + 0.02, 2), 't1': round(END(20) + 0.25, 2), 'y': 320, 'head': 'NEW HERE?', 'r1': '1 LIKE OR 1 FOLLOW = +1 XP', 's1': 'ZERO GROWS WITH YOU', 'r2': 'TOP COMMENT = MY NEXT MOVE', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
cards.append({'type': 'endcard', 't0': round(END(20) + 0.3, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 23', 'pill': 'FOLLOW FOR DAY 24'})
kfx(a + 0.04, 'whoosh-fast-soft', 0.5); fxg(tL, 'ding', 0.6); fxg(tL + 0.05, 'sparkle', 0.5); fxg(tX, 'impact', 0.7); fxg(tX + 0.1, 'sparkle', 0.6); flash(tX, 0.25); kfx(t20n + 0.02, 'whoosh-medium-medium', 0.6); fxg(t20n + 0.05, 'pop', 0.5); fxg(END(20) + 0.3, 'impact', 0.6)
capt(20, [("*79* LIKES:", 3), ("*1,219* XP!", 7), ("NEW HERE?", 2), ("*FOLLOW*.", 1), ("TOMORROW,", 1), ("*YOU* DECIDE.", 2)])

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



MUS = [[0, 'hook'], [S(2), 'build'], [round(tCut - 0.3, 2), 'silence'], [round(tBk, 2), 'battle'], [S(3), 'build'], [S(4), 'battle'], [S(5), 'build'], [round(tDs, 2), 'battle'], [S(13), 'silence'], [S(14), 'build'], [round(tCl, 2), 'battle'], [round(tD4, 2), 'silence'],
       [S(15), 'sad'], [round(tThr, 2), 'build'], [S(16), 'sad'], [round(tRw, 2), 'battle'], [round(tRe, 2), 'silence'], [S(17), 'hook'], [S(18), 'sad'], [round(t18c, 2), 'build'], [S(19), 'hook'], [round(T[20] - 0.05, 2), 'end']]
caps.sort(key=lambda c_: c_['t0'])
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
CLOCK = [[0, '11:52 PM'], [round(T[4], 2), '11:53 PM'], [round(tDs, 2), '11:54 PM'], [round(T[6], 2), '11:55 PM'], [round(T[8], 2), '11:56 PM'], [round(T[10], 2), '11:57 PM'], [round(T[12], 2), '11:58 PM'], [round(T[14], 2), '11:59 PM'],
         [round(tMid - 0.02, 3), '11:59 PM'], [round(tMid, 4), '12:00 AM'], [round(tRw, 4), '12:00 AM'], [round(tRw + 0.03, 3), '11:59 PM'], [round(tRe - 0.05, 3), '11:52 PM'], [round(T[18], 2), '11:52 PM'], [round(T[19], 2), '11:53 PM'], [D, '11:54 PM']]
assert all(a_[0] < b_[0] for a_, b_ in zip(CLOCK, CLOCK[1:])), 'clock keys out of order'
assert tGone < T[3] - 0.06, ('the barrier must be gone before the next line', tGone, T[3])
assert tFe < T[6] - 0.06, ('the knights must be down before the next line', tFe, T[6])
assert tMid + 0.8 < T[15] - 0.06, ('a held breath after midnight', tMid, T[15])
assert tOpn + 0.4 < T[16] - 0.06, ('the seal must be open before the next line', tOpn, T[16])
assert tRe - tRw > 3.2, ('the rewind', tRw, tRe)
assert all(a_['t1'] <= b_['t0'] + 0.01 for a_, b_ in zip(caps, caps[1:])), 'captions overlap'
kR0, kR1 = rT['dash']
ep = {
    'name': 'Infinite Dungeon · Day 23 · Reality', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': round(tHud, 2), 'to': D, 'day': 23, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'boxWord': 'HERE', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 25, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 1140], [round(tX, 2), 1140], [round(tX + 1.2, 2), 1219]], 'clock': CLOCK,
            'villagers': [[0, 29], [round(tK30 - 0.2, 2), 29], [round(tK30, 2), 59], [round(tFe - 0.3, 2), 59], [round(tFe - 0.1, 2), 29], [round(kR0, 2), 29], [round(kR1, 2), 59]],
            'houses': [[0, 25]], 'dragon': [[0, 0]], 'rules': [[0, 4]],
            'deltas': [{'t0': round(tK30, 2), 'text': '+30', 'color': '#c9a6ff'}, {'t0': round(tFe - 0.25, 2), 'text': '-30', 'color': '#ff6a6a'}, {'t0': round(kR1 - 0.05, 2), 'text': '+30', 'color': '#c9a6ff'}, {'t0': round(tX + 0.1, 2), 'text': '+79 XP', 'color': '#8cff9a', 'at': 'xp'}]},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'groove', 'bpm': 92, 'key': 'D', 'gain': 0.35, 'duck': 0.67, 'sections': MUS}, 'amb': [], 'sfxDuck': 0.7, 'sfx': sorted(sfx), 'voice': VOICE},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in ORDER: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
print('hook hit', tHk, '· cut', round(tCut, 2), '· break', round(tBk, 2), '-', round(tGone, 2), '· 30 knights', tK30, '· dash', round(tDs, 2), '· fall', round(tFall, 2), '-', round(tFe, 2), '· clash', round(tCl, 2), '· duel', tD1, tD2, tD3, tD4, tD5, '· midnight', round(tMid, 2),
      '· throw', round(tThr, 2), '· clue', round(tClue, 2), '-', round(tK3, 2), '· open', tOpn, '· write', tWr, '-', tWe, '· rewind', round(tRw, 2), '-', tRe)
print('rewind', {k_: v_ for k_, v_ in rT.items()})
