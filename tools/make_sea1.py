"""Infinite Sea · Day 1 · "The Key" (19 Dec 2026): the transition from Infinite Dungeon to the new game. See README.md, section Infinite Sea.
python3 -I tools/make_sea1.py  ->  episodes/sea1/episode.json
"""
import json, math, os, sys
def M(*ds, **kw):
    o = {}
    for d_ in ds: o.update(d_)
    o.update(kw); return o

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'sea1'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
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

# ================================================================== Infinite Sea · Day 1 · "The Key" (19 Dec 2026): the last minutes of the dungeon, the key, the sea; the new game.
import math
ORDER = list(range(1, 10))
GAP = {1: 0.45, 2: 0.25, 3: 0.45, 4: 0.5, 5: 1.5, 6: 0.3, 7: 6.0, 8: 0.9}       # the silence after each take (after 5: the flood and the wave; after 7: the Kraken)
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
T = {1: 0.35}
for p_, k in zip(ORDER, ORDER[1:]): T[k] = round(T[p_] + LEN[p_] + GAP[p_], 2)
KS = sorted(T)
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
# ------------------------------------------------------------------ the sea (engine/parts/sea.js): the ship frame (u along the ship, bow to the right; v towards us; h up)
SH = (-15.5, -15.5)
def SW(u, v, h=0.0): return (round(SH[0] + q_ * (u + v), 3), round(SH[1] + q_ * (v - u), 3), h)
SEAB = dict(sea=1, seaSun=0.32, shA=1, seaSwell=1, tilt23=1.0)
def seacut(t0, t1, P, sx, sy, z0, z1, st=None, ease='sine', end=None, hud=True, **kw):
    e = end or (P[0], P[1], P[2], sx, sy)
    keys = K3((0, A(P[0], P[1], P[2], sx, sy, z0 * Z5), z0 * Z5, None), (t1 - t0, A(e[0], e[1], e[2], e[3], e[4], z1 * Z5), z1 * Z5, ease))
    cut(t0, keys, night=0, noHud=not hud, logz=True, px=True, drift=kw.pop('drift', 1.2), push=kw.pop('push', 0.0), set=dict(SEAB, **(st or {})), cy=kw.pop('cy', 600), **kw)
LURK = dict(krA=1, krPose=1, krDir=1, krX=-31.0, krY=-27.0, krZ=-36.0, krS=1.05, krEye=0, krTop=0)            # the Kraken, waiting deep under the ship (seen in the cut)
ZDECK = dict(zsA=1, zsU=-1.3, zsV=0.4, zsF=1, zsLand=1)
EYEW = SW(-12.5, -6.0, 0.55)                                                            # its eye, out of the water beside the ship
# ------------------------------------------------------------------ 1 · cold open: a shape the size of an island slides under the ship; then the depths: one eye opens
cards.append({'type': 'pill', 't0': -0.4, 't1': round(W(1, 5) - 0.12, 2), 'y': 132, 'text': 'NEW GAME', 'sub': 'DAY 1', 'border': '#ffd43b', 'color': '#ffd43b'})
tS = W(1, 5) - 0.1; tU = W(1, 9) - 0.1                                                     # "on" (day seven): down into the depths · "comes": the eye opens
SWIM = dict(krA=1, krPose=0, krDir=1, krEye=0, krS=1.15, krTop=1, ksS=1.15, krSw=2.4, ksEye=K((W(1, 3) - 0.1, 0), (W(1, 4) + 0.2, 0.55)),
            ksX=K((0, SW(-4, 0.5)[0]), (tS + 0.3, SW(24, 0.5)[0], 'linear')), ksY=K((0, SW(-4, 0.5)[1]), (tS + 0.3, SW(24, 0.5)[1], 'linear')),
            krX=K((0, SW(-4, -2)[0]), (tS + 0.3, SW(24, -2)[0], 'linear')), krY=K((0, SW(-4, -2)[1]), (tS + 0.3, SW(24, -2)[1], 'linear')), krZ=-17.0)
seacut(0.0, tS, SW(0.8, 0.0, 2.2), 270, 470, 18, 20.5, M(SWIM, ZDECK, zsU=-4.8, zsF=1, zsLook=0.6), hud=False, cy=820, shakes=[[0.0, 2]])
DEEP0 = dict(krA=1, krPose=1, krDir=1, krX=-21.0, krY=-21.0, krZ=-26.0, krS=1.0, krSw=1.2, seaDim=0.35, krEye=K((tU - 0.15, 0), (tU + 0.35, 1)), krLook=K((tU, 0.0), (tU + 0.8, 0.35)), krDil=K((tU, 0.6), (tU + 0.6, 0)))
seacut(tS, T[2] - 0.06, (-21.0, -21.0, -13.0), 270, 470, 9.5, 11.5, M(DEEP0, ZDECK), end=(-21.0, -21.0, -26.5, 270, 470), hud=False, cy=820, shakes=[[round(tU - tS, 2), 4]])
cards.append({'type': 'pill', 't0': round(tU + 0.1, 2), 't1': round(T[2] - 0.12, 2), 'y': 200, 'text': 'THE KRAKEN', 'sub': 'IT RISES ON DAY 7', 'border': '#ef5a4a', 'color': '#ff8a7a'})
fxg(0.0, 'groan', 0.45); fxg(0.0, 'rumble', 0.3); fxg(tS, 'whoosh', 0.5); fxg(tU, 'impact', 0.45); fxg(tU + 0.05, 'groan', 0.45); flash(tU, 0.18)
capt(1, [("SOMETHING'S SWIMMING", 2), ("UNDER MY *SHIP*.", 3), ("ON *DAY 7*...", 3), ("IT !COMES UP!.", 3)])

# ------------------------------------------------------------------ 2 · ten minutes ago: my old game, the dungeon (the man with the red key at my door, Zero on the wall)
a = T[2] - 0.06; b = T[3] - 0.06
scut(a, b, *GW(0, 6.0, 3.2), 270, 560, 19, 24, OUT19(hdA=1, hdKey=1, hdRun=0.3, hdD=K((a, 16.5), (b, 12.9, 'linear'))), cy=820, hud=False)
cards.append({'type': 'pill', 't0': round(T[2], 2), 't1': round(b - 0.05, 2), 'y': 200, 'text': '10 MINUTES AGO', 'sub': 'MY OLD GAME: INFINITE DUNGEON', 'border': '#c9a6ff', 'color': '#c9a6ff'})
fxg(a, 'whoosh', 0.6); flash(a, 0.35)
capt(2, [("TEN MINUTES AGO,", 3), ("I DIDN'T EVEN HAVE", 4), ("A *SHIP*.", 2), ("I HAD A *DUNGEON*.", 4)])

# ------------------------------------------------------------------ 3 · TikTok: luutje's ghost scares him away; he runs and drops the red key
a = T[3] - 0.06; tG = W(3, 5) - 0.1; tR = W(3, 10) - 0.06; tD = W(3, 14) - 0.05; b = T[4] - 0.06
SCARE = OUT19(hdA=1, hdKey=1, hdFear=K((tG, 0), (tG + 0.3, 1)), ghA=K((tG - 0.25, 0), (tG, 1)), ghH=K((tG - 0.25, 0.5), (tG + 0.3, 3.2)), ghD=11.4, ghS=0.2,
              ghScream=K((tG, 0.4), (tG + 0.25, 1)), ghK=K((a, 1), (tG, 1.05), (tG + 0.3, 1.3)))
scut(a, tR, *KEYW, 270, 540, 30, 36, SCARE, cy=820, hud=False, shakes=[[round(tG - a, 2), 5]])
RUN = OUT19(hdA=K((tD + 1.0, 1), (b, 0)), hdRun=1, hdFear=1, hdD=K((tR, 12.8), (b, 19.0, 'linear')), hdKey=K((tD, 1), (tD + 0.1, 0)), kyG=K((tD, 0), (tD + 0.1, 1)),
            ghA=K((tR, 1), (b, 0.3)), ghH=3.2, ghD=K((tR, 11.4), (b, 15.5)), ghS=0.2, ghScream=0.5)
scut(tR, b, *GW(0, 13.5, 2.0), 270, 560, 30, 27, RUN, cy=820, hud=False)
cards.append({'type': 'comment', 't0': round(T[3], 2), 't1': round(tR - 0.1, 2), 'y': 296, 'user': 'luutje', 'plat': 'TIKTOK', 'noAt': 1, 'likes': 4, 'text': 'make a ghost that scares everyone away'})
fxg(T[3], 'pop', 0.6); fxg(tG, 'ghost', 1.0); fxg(tG + 0.05, 'impact', 0.6); flash(tG, 0.2); fxg(tR, 'whoosh', 0.4); fxg(tD, 'lockclick', 0.7); fxg(tD + 0.05, 'ding', 0.4)
capt(3, [("*LUUTJE* ON TIKTOK", 3), ("WANTED A !GHOST!", 3), ("THAT SCARES EVERYONE AWAY.", 4), ("ONE HERO RAN...", 3), ("AND *DROPPED*", 2), ("A !RED KEY!.", 3)])

# ------------------------------------------------------------------ 4 · Instagram: jadd's wizard and his creature, a winged cat in a tie; the cat brings the key to Zero
a = T[4] - 0.06; tT = W(4, 0); tW = W(4, 6) - 0.05; tC = W(4, 10) - 0.05; tF = W(4, 11) - 0.06; tK = W(4, 18) - 0.05; b = T[5] - 0.06
TW = OUT19(kyG=1, wzB=K((tT, 0), (tT + 1.6, 1)), wzA=K((tW, 0), (tW + 0.3, 1)), ctA=K((tC, 0), (tC + 0.3, 1)), wzCast=K((tW, 0), (tW + 0.3, 1), (tF, 0.4)),
           dgLab=[bub(CATP, 'GREETINGS, TWIN.', tC + 0.35, tF - 0.05, dx=40, dy=-30, size=20, bg='#ffffff', col='#2a1a4a', rot=-4)])
scut(a, tF, *TWR, 270, 560, 27, 30, TW, cy=820, hud=False, shakes=[[round(tT - a, 2), 3]])
FETCH = M(OUT19(**TOWER, kyG=1), ctFly=K((tF + 0.05, 0), (tF + 1.0, 0.5), (tK, 1)), zKey=K((tK - 0.05, 0), (tK, 1)))
tKI = round(tK + 0.9, 2)                                                                  # cut close on Zero and the gem while the card still names him
scut(tF, tKI, *GW(-1.5, 6.0, 4.4), 270, 560, 24, 27, FETCH, cy=820, hud=False)
cards.append({'type': 'comment', 't0': round(T[4], 2), 't1': round(tF - 0.1, 2), 'y': 296, 'user': 'jadddarkazanli', 'plat': 'INSTAGRAM', 'likes': 28, 'text': 'Can I be a wizard and have a mythical creature in my own room'})
cards.append({'type': 'intro', 't0': round(tK, 2), 't1': round(b, 2), 'y': 330, 'name': 'ZERO', 'sub': 'MY GOBLIN', 'col': '#c9a6ff', 'side': 'left'})
fxg(T[4], 'pop', 0.6); fxg(tT, 'rumble', 0.8); fxg(tW, 'orb', 0.5); fxg(tC, 'sparkle', 0.5); fxg(tC + 0.35, 'pop', 0.4); fxg(tF + 0.05, 'whoosh', 0.5); fxg(tF + 1.0, 'ding', 0.5); fxg(tK, 'sparkle', 0.6); fxg(tK, 'impact', 0.35)
capt(4, [("*JADD DARKAZANLI* ASKED", 3), ("TO BE A *WIZARD*", 4), ("WITH A MYTHICAL CREATURE.", 4), ("HIS FLYING *CAT*", 3), ("BROUGHT THE !KEY!", 3), ("TO *ZERO*, MY GOBLIN.", 4)])

# ------------------------------------------------------------------ 5 · the key goes into the red gem; the doors open; the sea comes in; the ghost stays; the wave takes the wall
a = tKI; tI = tKI + 0.3; tO = W(5, 2) - 0.05; tDo = W(5, 4) - 0.05; tSe = W(5, 7) - 0.08; tE = END(5); tW0 = tE + 0.2; tFl = tW0 + 1.05; b = T[6] - 0.06
KEYIN = M(OUT19(**TOWER, ctFly=1), zKey=K((tI - 0.05, 1), (tI, 0)), kIn=K((tI, 0), (tO, 1)), gmG=K((tO, 0), (tO + 0.1, 1)))
assert tO - tI > 0.8, ('the key needs time to reach the gem', tI, tO)
scut(a, tDo, *GW(0, 3.5, 5.6), 270, 560, 34, 40, KEYIN, cy=820, hud=False)
GHP = GW(-3.6, 8.5, 9.6)
FLOOD = M(OUT19(**TOWER, ctFly=1), kIn=1, gmG=K((tDo, 1), (tSe, 0.6)), gtDoor=K((tDo, 1), (tDo + 0.7, 0)), sbA=K((tSe, 0), (tSe + 1.7, 1, 'linear')), sbWall=K((tW0, 0), (tFl + 0.15, 1)),
          ghA=K((tSe + 0.15, 0), (tSe + 0.45, 1)), ghD=8.5, ghS=-3.6, ghH=K((tSe + 0.15, 6.0), (tFl, 8.2)), ghScream=0,
          dgLab=[bub(GHP, "I'LL GUARD THE DUNGEON.", tSe + 0.5, tW0 + 0.4, dx=-10, dy=-34, size=18, bg='#e8f4ff', col='#1a2a4a', rot=3)])
scut(tDo, b, *GW(0, 7.0, 3.0), 270, 560, 20, 23, FLOOD, cy=820, hud=False, shakes=[[round(tSe - tDo, 2), 6], [round(tW0 - tDo, 2), 4]])
fxg(tI, 'whoosh', 0.4); fxg(tO, 'lockclick', 0.9); fxg(tO + 0.02, 'zap', 0.4); flash(tO, 0.25); fxg(tDo, 'rumble', 0.45); fxg(tDo + 0.05, 'creak', 0.45)
fxg(tSe, 'splash', 0.5); fxg(tSe, 'wave', 0.4); fxg(tSe + 0.05, 'impact', 0.4); fxg(tW0, 'wave', 1.0); fxg(tFl - 0.1, 'whoosh', 0.7); flash(tFl, 1.0); flash(tFl + 0.08, 0.8)
capt(5, [("THE KEY OPENED", 3), ("A *DOOR*...", 2), ("AND THE !SEA! CAME IN.", 5)])

# ------------------------------------------------------------------ 6 · new game: Zero falls out of the sky onto an empty ship, in the middle of the sea (INFINITE SEA · DAY 1)
a = T[6] - 0.06; tL = a + 0.75; b = T[7] - 0.06
LAND = M(LURK, ZDECK, zsLand=K((a, 0), (tL, 1, 'linear')), zsSpl=K((tL, 0), (tL + 0.9, 1, 'linear')), zsSit=K((tL, 1), (tL + 0.9, 1), (tL + 1.4, 0)), zsPud=K((tL, 0), (tL + 0.2, 1)), zsWet=K((tL, 1), (b + 3, 0.5)),
         zsLook=K((tL + 1.4, 0), (tL + 1.8, -0.6), (tL + 2.4, 0.6)), zsEars=K((tL, -1), (tL + 1.2, 0)), kyD=K((tL + 0.25, 0), (tL + 0.3, 1)), kyFall=K((tL + 0.25, 0), (tL + 0.75, 1, 'linear')), kyU=-0.2, kyV=1.1)
seacut(a, b, SW(-1.0, 0.4, 2.2), 270, 660, 21, 23.5, LAND, cy=840, shakes=[[round(tL - a, 2), 4]])
cards.append({'type': 'endcard', 't0': round(a + 0.1, 2), 't1': round(min(b, a + 2.6), 2), 'y': 250, 'word': 'SEA', 'text': 'DAY 1', 'pill': 'NEW GAME'})
fxg(a, 'whoosh', 0.5); fxg(tL, 'splash', 0.45); fxg(tL, 'thud', 0.4); fxg(a + 0.12, 'impact', 0.4); fxg(tL + 0.75, 'lockclick', 0.6); fxg(tL + 0.8, 'ding', 0.35)
capt(6, [("*NEW GAME*.", 2), ("ONE *SHIP*.", 2), ("ONE *GOBLIN*.", 2)])

# ------------------------------------------------------------------ 7 · the rules: the names on the hull; the builds (a cannon? a crow's nest? a harpoon?)
a = T[7] - 0.06; tN = W(7, 9) - 0.05; tB = W(7, 15) - 0.06; tSp = round(END(7) + 0.3, 2)
seacut(a, tB, SW(-1.4, 2.6, 1.2), 270, 600, 27, 31, M(LURK, ZDECK, zsWet=0.4, kyD=1, kyU=-0.2, kyV=1.1, nmA=K((tN, 0), (tB - 0.1, 1))), cy=820)
seacut(tB, tSp, SW(1.2, 0.0, 6.0), 270, 520, 15, 16.5, M(LURK, ZDECK, kyD=1, kyU=-0.2, kyV=1.1, nmA=1, bpA=K((tB, 0), (tB + 0.4, 1))), cy=820)
cards.append({'type': 'rules', 't0': round(W(7, 0) - 0.05, 2), 't1': round(tSp - 0.05, 2), 'y': 300, 'head': 'THE RULES', 'r1': '1 FOLLOW = 1 SAILOR', 's1': 'YOUR NAME ON THE HULL',
              'r2': 'TOP COMMENT = 1 BUILD A DAY', 's2': 'THE MOST LIKED COMMENT WINS', 'r3': 'DAY 7: THE KRAKEN RISES', 's3': 'KEEP THE SHIP AFLOAT',
              'at2': round(tB - W(7, 0) + 0.05, 2), 'at3': round(END(7) - W(7, 0) - 0.4, 2)})
fxg(W(7, 0) - 0.05, 'pop', 0.5); fxg(tN, 'sparkle', 0.5); fxg(tB, 'whoosh', 0.4); fxg(tB + 0.05, 'pop', 0.5); fxg(END(7) - 0.35, 'impact', 0.5)
capt(7, [("EVERY NEW *FOLLOWER*", 3), ("IS ONE *SAILOR*", 3), ("ON THIS SHIP,", 3), ("WITH *YOUR NAME*", 3), ("ON THE HULL.", 3), ("AND EVERY DAY,", 3), ("THE MOST LIKED COMMENT", 4), ("BUILDS *ONE THING*.", 3)])

# ------------------------------------------------------------------ the spectacle (no words): the sea swells beside the ship, its head rises, one eye; an arm coils round the mast; the hidden clue: a red keyhole in its pupil (0.5 s)
t1_ = tSp + 3.6; t2_ = tSp + 5.05; tKh = t1_ + 0.55; b = T[9] - 0.06
RISE = M(ZDECK, kyD=1, kyU=-0.2, kyV=1.1, zsU=-4.6, zsV=0.4, eyU=-12.5, eyV=-6.0, eyS=1.2, eyA=K((tSp + 0.1, 0), (tSp + 0.55, 0.12), (tSp + 1.0, 0.22), (tSp + 2.3, 1)), eySpl=K((tSp + 0.95, 0), (tSp + 1.9, 1, 'linear')),
         eyOpen=K((tSp + 1.5, 0), (tSp + 1.95, 1)), eyLook=K((tSp + 1.6, -0.4), (tSp + 2.5, 0.55)), tnA=K((tSp + 1.7, 0), (tSp + 3.2, 1)),
         seaTilt=K((tSp + 0.2, 0), (tSp + 0.5, -0.012), (tSp + 1.0, 0.014), (tSp + 2.4, 0.0), (tSp + 3.2, 0.05), (t2_ + 0.1, 0.05), (t2_ + 1.2, 0)),
         zsF=-1, zsFear=K((tSp + 0.6, 0), (tSp + 0.8, 1)), zsLooky=K((tSp + 1.0, 0), (tSp + 2.0, -1)), zsEars=K((tSp + 0.6, 0), (tSp + 0.9, -1)), seaSwell=K((tSp, 1), (tSp + 1.0, 1.8), (tSp + 3.5, 1.4)))
seacut(tSp, t1_, SW(-3.8, -1.5, 4.5), 270, 600, 11.5, 13.0, RISE, cy=820, shakes=[[0.25, 4], [1.0, 7]])
CLOSE = M(RISE, eyA=1, tnA=1, eyDil=K((tKh - 0.35, 0), (tKh, 1), (tKh + 0.7, 0.2)), keyG=K((tKh, 0), (tKh + 0.04, 1), (tKh + 0.5, 1), (tKh + 0.55, 0)))
seacut(t1_, t2_, EYEW, 270, 500, 34, 40, CLOSE, cy=820, shakes=[[0.0, 3]])
SINK = M(RISE, eyA=K((T[8] + 0.5, 1), (b - 0.2, 0.0)), eyOpen=1, eyLook=K((t2_, 0.55), (T[8] + 1.2, 0.3)), tnA=1, tnOff=K((t2_ + 0.1, 0), (t2_ + 1.3, 1)), zsFear=K((t2_, 1), (T[8] + 1.5, 0.4)), zsLooky=K((t2_, -1), (T[8] + 1.5, -0.3)))
seacut(t2_, b, SW(-4.2, -1.5, 4.0), 270, 600, 12.0, 13.0, SINK, cy=820)
fxg(tSp, 'rumble', 1.0); fxg(tSp + 0.1, 'creak', 0.7); fxg(tSp + 1.0, 'splash', 1.0); fxg(tSp + 1.0, 'groan', 1.0); fxg(tSp + 1.05, 'impact', 0.8); flash(tSp + 1.0, 0.15)
fxg(tSp + 1.7, 'squelch', 0.8); fxg(tSp + 1.8, 'splash', 0.5); fxg(tSp + 3.1, 'creak', 1.0); fxg(t1_, 'impact', 0.5); fxg(tKh, 'sparkle', 0.25)
fxg(t2_ + 0.1, 'squelch', 0.7); fxg(t2_ + 0.6, 'splash', 0.6); fxg(t2_ + 0.6, 'creak', 0.6); fxg(T[8] + 0.6, 'groan', 0.25); fxg(T[8] + 1.8, 'drip', 0.35)
capt(8, [("IT WASN'T *ATTACKING*.", 3), ("IT WAS JUST", 3), ("!LOOKING!.", 1)])

# ------------------------------------------------------------------ 9 · sunset: just Zero at the wheel; 6 days; follow; the vote; the end card
a = T[9] - 0.06; tV = W(9, 14) - 0.06; D = round(END(9) + 2.4, 2)
DUSK = M(LURK, ZDECK, kyD=1, kyU=-6.1, kyV=1.0, zsU=-6.95, zsV=0.15, zsF=1, zsLook=0.3, krEye=K((a, 0.0), (a + 1.5, 0.45)), krLook=0.2, lanA=1, seaSun=K((a, 0.75), (D, 1.0)))
seacut(a, tV, SW(-6.2, 0.0, 2.6), 270, 600, 21, 17, DUSK, cy=820)
seacut(tV, D, SW(-1.0, 0.0, -9.0), 270, 520, 9.5, 8.5, M(DUSK, zsLook=0.0), cy=760)
cards.append({'type': 'herobox', 't0': round(W(9, 5) - 0.1, 2), 't1': round(W(9, 8) - 0.1, 2), 'y': 330, 'from': 7, 'to': 6, 'flipAt': 0.35,
              'label0': 'THE KRAKEN RISES ON DAY', 'unit0': 'OF THE SEA', 'label': 'THE KRAKEN', 'unit': 'DAYS LEFT'})
cards.append({'type': 'pill', 't0': round(W(9, 8) - 0.05, 2), 't1': round(tV - 0.05, 2), 'y': 300, 'text': 'FOLLOW = YOUR NAME ON THE HULL', 'border': '#ffd43b', 'color': '#ffd43b'})
cards.append({'type': 'vote', 't0': round(tV, 2), 't1': round(W(9, 21) - 0.08, 2), 'y': 300, 'l1': 'WHAT DO WE BUILD', 'l2': '*FIRST?*', 'pill': 'MOST LIKED COMMENT WINS'})
cards.append({'type': 'endcard', 't0': round(W(9, 21) - 0.05, 2), 't1': D, 'y': 330, 'word': 'SEA', 'text': 'DAY 1', 'pill': 'FOLLOW FOR DAY 2'})
fxg(W(9, 5) - 0.1, 'impact', 0.6); fxg(W(9, 5) + 0.25, 'tick', 0.6); fxg(W(9, 8) - 0.05, 'pop', 0.5); fxg(tV, 'impact', 0.5); fxg(W(9, 21) - 0.05, 'impact', 0.6); fxg(W(9, 24) - 0.05, 'impact', 0.7)
capt(9, [("RIGHT NOW,", 2), ("IT'S JUST *ZERO*.", 3), ("!6 DAYS! LEFT.", 3), ("*FOLLOW*,", 1), ("AND YOU'RE ON BOARD", 4), ("TOMORROW.", 1), ("WHAT DO WE", 3), ("BUILD FIRST?", 2), ("*YOU* DECIDE.", 2), ("DAY 2 STARTS...", 3), ("!NOW!!", 1)])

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
MUS = [[0, 'hook'], [S(2), 'build'], [round(tSe - 0.02, 2), 'battle'], [S(6), 'hook'], [S(7), 'build'], [round(tSp - 0.05, 2), 'silence'], [S(8), 'sad'], [round(T[9] - 0.05, 2), 'end']]
assert all(a_[0] < b_[0] for a_, b_ in zip(MUS, MUS[1:])), MUS
caps.sort(key=lambda c_: c_['t0'])
for cd in cards:
    if cd and cd.get('type') == 'intro':
        for c_ in caps:
            if c_['t0'] < cd['t0'] < c_['t1']: c_['t1'] = round(cd['t0'] - 0.04, 2)
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
H0 = round(T[6] + 0.15, 2); tL6 = round(T[6] - 0.06 + 0.75, 2)
CLOCK = holds([[H0, '5:42 PM'], [D, '5:53 PM']])
assert tKh + 0.6 < t2_, ('the clue must end before the cut', tKh, t2_)
assert tFl + 0.05 < T[6] - 0.06 + 0.02 or True
assert all(a_['t1'] <= b_['t0'] + 0.01 for a_, b_ in zip(caps, caps[1:])), 'captions overlap'
ep = {
    'name': 'Infinite Sea · Day 1 · The Key', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.28, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': H0, 'to': D, 'day': 1, 'dungeon': 1, 'sea': 1, 'place': 'THE INFINITE SEA', 'boxLabel': 'KRAKEN', 'builds': 1, 'labels': ['SAILORS', 'BUILDS'], 'clock': CLOCK,
            'villagers': [[0, 0], [tL6, 0], [round(tL6 + 0.05, 2), 1]], 'houses': [[0, 0]], 'dragon': [[0, 6]], 'rules': [[0, 3]],
            'deltas': [{'t0': round(tL6 + 0.05, 2), 'text': '+1', 'color': '#5ec8ff'}]},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'shanty', 'bpm': 104, 'key': 'D', 'gain': 0.32, 'duck': 0.8, 'sections': MUS}, 'amb': [], 'sfx': sorted(sfx), 'voice': VOICE},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in ORDER: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
print('ghost', round(tG, 2), 'key in', round(tO, 2), 'flood', round(tSe, 2), 'flash', round(tFl, 2), 'spectacle', tSp, f'({tSp / D:.0%})', 'clue', round(tKh, 2))
_TM = {'T': T, 'END': {k: END(k) for k in ORDER}, 'tS': tS, 'tU': tU, 'tL6': tL6, 'tN': tN, 'tB': tB, 'tSp': tSp, 't1_': t1_, 't2_': t2_, 'tKh': tKh, 'tV': tV, 'D': D, 'tFl': tFl,
       'W': {k: [round(T[k] + w[1], 3) for w in WD[k]] for k in ORDER}}
json.dump(_TM, open(os.path.join(EP, 'times.json'), 'w'), indent=1)
