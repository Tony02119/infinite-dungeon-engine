"""Infinite Dungeon · Day 20 · "The Bell" (23 Dec 2026), an episode for newcomers. See README.md, section Jour 20.
python3 -I tools/make_dungeon20.py  ->  episodes/dungeon20/episode.json
"""
import json, math, os, sys
def M(*ds, **kw):
    o = {}
    for d_ in ds: o.update(d_)
    o.update(kw); return o

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'dungeon20'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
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

# ================================================================== Day 20 · The Bell (an episode for newcomers). Take 7 is the Day 18 take 4, take 17 the Day 15 take 10.
import math
ORDER = list(range(1, 15)) + [18, 15, 16, 17]                                    # take 18 (the Legendary Hero comes in 3 days) plays after take 14
GAP = {1: 0.4, 2: 0.5, 3: 0.5, 4: 0.6, 5: 0.3, 6: 1.6, 7: 0.4, 8: 2.4, 9: 0.5, 10: 0.9, 11: 0.4, 12: 0.3, 13: 4.6, 14: 0.5, 18: 1.0, 15: 1.0, 16: 0.4}       # the silence after each take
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
# ------------------------------------------------------------------ 1 · cold open (a flash-forward): under the bell, the heroes, purple-eyed, kill each other
cards.append({'type': 'pill', 't0': -0.4, 't1': 1.3, 'y': 132, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 20', 'border': '#ffd43b', 'color': '#ffd43b'})
cards.append({'type': 'pill', 't0': 0.15, 't1': round(END(1) + 0.2, 2), 'y': 198, 'text': "NEW HERE? YOU'RE NOT LATE.", 'border': '#ffffff', 'color': '#ffffff'})
tK1 = W(1, 7) - 0.1                                                                        # "killed"
OPEN = OUT20(blA=1, gtDoor=0, blSw=1, blRing=K((0, 1), (tK1, 0.6)), hrA=1, hrW=1, hrHyp=1, hrFight=1, hrDie=K((tK1, 0), (END(1) + 0.3, 0.34)))
scut(0.0, T[2] - 0.06, *FIGHT, 270, 560, 40, 46, OPEN, cy=820, hud=False, shakes=[[0.0, 3], [round(tK1, 2), 4]])
fxg(0.0, 'toll', 0.9); fxg(0.05, 'clash', 0.6); fxg(0.6, 'clang', 0.5); fxg(1.3, 'zap', 0.4); fxg(tK1, 'clash', 0.7); fxg(tK1 + 0.1, 'impact', 0.5); flash(tK1, 0.25); fxg(W(1, 10) - 0.05, 'clang', 0.5)
capt(1, [("THE HEROES", 2), ("CAME TO !KILL! ME.", 4), ("THEY !KILLED!", 2), ("EACH OTHER", 2), ("*INSTEAD*.", 1)])

# ------------------------------------------------------------------ 2 · Instagram: a hidden bell in my hall (BUILD #24) · 3 · "about my voice": the ghost borrowed it
a = T[2] - 0.06; tO = W(2, 4) - 0.1; tBl = W(2, 6) - 0.05; TB24 = W(2, 9) - 0.03; b = T[3] - 0.06
BL = OUT20(gtDoor=K((a, 1), (tO, 1), (tO + 0.7, 0)), blA=K((tBl, 0), (tBl + 0.9, 1)), blSw=K((tBl, 0.2), (TB24, 0.6), (b, 0.25)), blRing=K((W(2, 11), 0), (W(2, 11) + 0.2, 0.5), (W(2, 17), 0.5), (b, 0)))
scut(a, b, *DOORW, 270, 600, 34, 38, BL, cy=820)
CMT = "What with the new voice? Anyways i want a hidden bell in the hall of he dungeon that hypnotizes all the heroes heard it to turn on each other until they go for themselves because of the huger to kill"
cards.append({'type': 'comment', 't0': round(T[2], 2), 't1': round(TB24 - 0.1, 2), 'y': 296, 'user': 'jerv_mojs', 'plat': 'INSTAGRAM', 'likes': 15, 'text': CMT, 'tsize': 13})
cards.append({'type': 'pill', 't0': round(TB24, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'BUILD #24 · THE HIDDEN BELL', 'sub': 'IDEA BY @JERV_MOJS', 'border': '#c9a6ff', 'color': '#c9a6ff'})
fxg(T[2], 'pop', 0.6); fxg(tO, 'creak', 0.6); fxg(tBl, 'chain', 0.6); fxg(TB24, 'bell', 0.5); fxg(TB24, 'impact', 0.4); flash(TB24, 0.2); fxg(W(2, 11), 'toll', 0.35)
capt(2, [("*JERV* ON INSTAGRAM", 3), ("WANTED A HIDDEN *BELL*", 4), ("IN MY HALL...", 3), ("THAT TURNS EVERY HERO", 4), ("WHO HEARS IT", 3), ("AGAINST THE !OTHERS!.", 3)])
a = T[3] - 0.06; tTb = W(3, 10) - 0.05; b = T[4] - 0.06
VO = OUT20(blA=1, ghA=K((a, 1), (tTb + 0.4, 1), (b, 0)), ghS=K((a, 1.55), (tTb, 1.55), (b, 3.4)), ghD=1.9, ghH=K((a, 7.9), (tTb, 8.1), (b, 9.2)), ghK=K((a, 0.75), (tTb, 0.75), (tTb + 0.15, 0.6), (b, 0.55)), ghScream=K((a, 0.1), (tTb, 0.1), (tTb + 0.1, 0.8), (tTb + 0.6, 0.2)))
scut(a, b, *ZWALL, 270, 600, 86, 92, M(VO, zglow=K((tTb, 0.3), (tTb + 0.2, 0.9), (b, 0.5))), cy=760, shakes=[[round(tTb - a, 2), 2]])
fxg(a + 0.1, 'ghost', 0.4); fxg(tTb, 'whoosh', 0.5); fxg(tTb + 0.05, 'pop', 0.5)
capt(3, [("AND *JERV*,", 2), ("ABOUT MY *VOICE*?", 3), ("THE *GHOST* BORROWED IT.", 4), ("I TOOK IT *BACK*.", 4)])

# ------------------------------------------------------------------ 4 · TikTok: a magic incubator (BUILD #25) · 5 · one problem: no egg · 6 · then the gold dragon moved
a = T[4] - 0.06; tI = W(4, 7) - 0.1; TB25 = W(4, 8) + 0.35; b = T[5] - 0.06
INB = IN20(inB=K((tI, 0), (TB25, 1)), inGlow=K((TB25, 0), (TB25 + 0.4, 0.6)))
scut(a, b, *INCC, 270, 520, 30, 34, INB, cy=820, shakes=[[round(tI - a, 2), 3]])
cards.append({'type': 'comment', 't0': round(T[4], 2), 't1': round(TB25 - 0.1, 2), 'y': 296, 'user': 'Jim the juggler', 'plat': 'TIKTOK', 'noAt': 1, 'likes': 3, 'badge': 'FIRST COMMENT', 'text': 'add a magic incubator to speed up the egg hatching'})
cards.append({'type': 'pill', 't0': round(TB25, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'BUILD #25 · THE MAGIC INCUBATOR', 'sub': 'IDEA BY JIM THE JUGGLER (TIKTOK)', 'border': '#5ef2ff', 'color': '#5ef2ff'})
fxg(T[4], 'pop', 0.6); fxg(tI, 'hammer', 0.6); fxg(tI + 0.5, 'hammer', 0.5); fxg(TB25 - 0.2, 'orb', 0.6); fxg(TB25, 'impact', 0.4); fxg(TB25 + 0.05, 'sparkle', 0.5); flash(TB25, 0.2)
capt(4, [("*JIM THE JUGGLER*", 3), ("ON TIKTOK, AGAIN:", 3), ("A MAGIC *INCUBATOR*,", 3), ("TO MAKE AN EGG", 4), ("HATCH *FASTER*.", 2)])
a = T[5] - 0.06; b = T[6] - 0.06
scut(a, b, *INCC, 270, 520, 34, 37, IN20(inB=1, inGlow=0.5, dgLab=[bub((INCC[0], INCC[1], INCC[2] + 3.6), '?', a + 0.3, b - 0.05, dx=0, dy=-20, size=40, bg='#ffffff', col='#2a1a4a')]), cy=820)
fxg(a + 0.3, 'pop', 0.5)
capt(5, [("ONE *PROBLEM*.", 2), ("I DIDN'T HAVE", 3), ("AN !EGG!.", 2)])
a = T[6] - 0.06; tM = W(6, 4) - 0.1; tE = tM + 0.9; b = T[7] - 0.06
MV = IN20(inB=1, inGlow=0.5, drX=K((tM, 0), (tM + 1.1, 4.4)), drZ=K((tM, 0), (tM + 0.4, 0.5), (tM + 1.1, 0)), drE=K((tM - 0.4, 0), (tM - 0.2, 1)), geA=K((tE - 0.3, 0), (tE, 1)), drSm=K((tM, 0.4), (tM + 0.3, 1), (b, 0.6)))
scut(a, b, *CAVEW, 270, 520, 26, 30, MV, cy=820, shakes=[[round(tM - a, 2), 5]])
cards.append({'type': 'pill', 't0': round(tE + 0.1, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'SHE WAS SITTING ON AN EGG', 'border': '#ffd43b', 'color': '#ffd43b'})
fxg(tM - 0.3, 'growl', 0.6); fxg(tM, 'rumble', 0.9); fxg(tE, 'sparkle', 0.7); fxg(tE + 0.05, 'ding', 0.5); flash(tE, 0.25)
capt(6, [("THEN THE", 2), ("*GOLD DRAGON*", 2), ("MOVED.", 1)])

# ------------------------------------------------------------------ 7 · new here? (the Day 18 take) · 8 · 113 likes: 869 XP · the egg goes into the incubator (no words)
NOW = OUT20(blA=1)
a, b = T[7] - 0.06, W(7, 4) - 0.06
scut(a, b, *ZWALL, 270, 600, 100, 108, NOW, cy=760)
cards.append({'type': 'intro', 't0': round(W(7, 2) - 0.05, 2), 't1': round(b, 2), 'y': 330, 'name': 'ZERO', 'sub': "THE GOBLIN. THAT'S ME.", 'col': '#c9a6ff', 'side': 'left'})
fxg(W(7, 2) - 0.05, 'impact', 0.4)
c = T[8] - 0.06
scut(b, c, *GW(0, 6.0, 3.2), 270, 560, 20, 22, NOW, cy=820)
cards.append({'type': 'rules', 't0': round(W(7, 5) - 0.05, 2), 't1': round(c - 0.05, 2), 'y': 320, 'head': 'THE RULES', 'r1': '1 LIKE OR 1 FOLLOW = +1 XP', 's1': 'ZERO GROWS WITH YOU',
              'r2': 'TOP COMMENT = 1 BUILD', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
fxg(b, 'whoosh', 0.45); fxg(W(7, 5) - 0.05, 'pop', 0.5)
capt(7, [("NEW HERE?", 2), ("I'M *ZERO*.", 2), ("EVERY *LIKE*", 2), ("AND EVERY *FOLLOW*", 3), ("MAKES ME STRONGER.", 3), ("THE *TOP COMMENT*", 3), ("BUILDS MY DUNGEON.", 3)])
a, b = T[8] - 0.06, END(8) + 0.3
tL = W(8, 0) - 0.05; tX = W(8, 5) - 0.05
scut(a, b, *ZWALL, 270, 600, 84, 92, M(NOW, zglow=K((a, 0.4), (tX, 0.4), (tX + 0.4, 1), (b, 0.8))), cy=760, shakes=[[round(tX - a, 2), 3]])
cards.append({'type': 'count', 't0': round(tL, 2), 't1': round(tX - 0.08, 2), 'y': 300, 'n': 113, 'from': 0, 'dur': 0.9, 'suffix': '', 'sub': 'LIKES', 'color': '#ff6a8a'})
cards.append({'type': 'pill', 't0': round(tX, 2), 't1': round(b - 0.05, 2), 'y': 300, 'text': '869 / 2,000 XP', 'sub': '+113 XP', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(tL, 'ding', 0.6); fxg(tL + 0.05, 'sparkle', 0.5); fxg(tX, 'impact', 0.7); fxg(tX + 0.1, 'sparkle', 0.6); flash(tX, 0.3)
capt(8, [("*113* LIKES.", 5), ("*869* XP!", 6)])
tF = b; c = T[9] - 0.06
FL = IN20(**EGGON, inGlow=K((tF, 0.5), (c, 1)), geIn=K((tF + 0.2, 0), (c - 0.3, 1)))
scut(tF, c, *CAVEW, 270, 520, 27, 29, FL, cy=820)
fxg(tF + 0.2, 'orb', 0.6); fxg(tF + 0.25, 'whoosh', 0.4); fxg(c - 0.35, 'ding', 0.5); fxg(c - 0.3, 'sparkle', 0.5)

# ------------------------------------------------------------------ 9 · 11:59: torches on the road, six heroes, they want my red key
a = T[9] - 0.06; tTo = W(9, 3) - 0.1; tSx = W(9, 7) - 0.06; tKy = W(9, 15) - 0.06; b = T[10] - 0.06
ROAD = OUT20(blA=1, hrA=K((tTo, 0), (tTo + 0.5, 1)), hrT=1, hrW=K((a, 0), (b, 0.3, 'linear')))
scut(a, tSx, *GW(0, 13.0, 2.0), 270, 560, 24, 26, ROAD, cy=820)
scut(tSx, tKy, *GW(0, 11.2, 1.6), 270, 560, 36, 40, ROAD, cy=820)
cards.append({'type': 'pill', 't0': round(tSx + 0.05, 2), 't1': round(tKy - 0.05, 2), 'y': 228, 'text': '6 HEROES', 'sub': '11:59 PM', 'border': '#ff6a6a', 'color': '#ff6a6a'})
scut(tKy, b, *ZWALL, 270, 600, 92, 100, OUT20(blA=1, zglow=K((tKy, 0.3), (tKy + 0.4, 1))), cy=760)
cards.append({'type': 'pill', 't0': round(tKy + 0.05, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'THEY WANT THE RED KEY', 'border': '#ff3b45', 'color': '#ff3b45'})
fxg(a + 0.1, 'tick', 0.4); fxg(tTo, 'whoosh', 0.4); fxg(tSx, 'march', 0.6); fxg(tSx + 0.05, 'pop', 0.4); fxg(tKy, 'lockclick', 0.6); fxg(tKy + 0.05, 'sparkle', 0.5)
capt(9, [("*11:59*.", 3), ("TORCHES ON THE ROAD.", 4), ("SIX !HEROES!...", 2), ("AND THEY ALL WANTED", 4), ("ONE THING:", 2), ("MY *RED KEY*.", 3)])

# ------------------------------------------------------------------ 10 · combat 1: my guards draw their swords, the heroes cut right through them · 11 · combat 2: the ghost screams, they don't run
a = T[10] - 0.06; tDr = W(10, 2) - 0.1; tH = W(10, 5) - 0.06; tCt = W(10, 7) - 0.06; b = T[11] - 0.06
G1 = OUT20(blA=1, hrA=1, hrT=1, hrW=K((a, 0.3), (tH, 0.36), (b, 0.42)), gdDraw=K((a, 0.2), (tDr, 0.2), (tDr + 0.4, 1)), hrG=K((tH - 0.2, 0), (tH, 1), (b - 0.2, 1), (b, 0)),
           gdFill=K((tCt, 1), (b - 0.1, 0.25)), spG=K((tCt, 1), (b - 0.3, 1), (b, 0)))
scut(a, b, *GW(0, 7.4, 2.0), 270, 560, 32, 36, G1, cy=820, shakes=[[round(tH - a, 2), 3], [round(tCt - a, 2), 4], [round(tCt + 0.7 - a, 2), 3]])
for i_, tt in enumerate([tH, tH + 0.35, tH + 0.7, tCt, tCt + 0.3, tCt + 0.6, tCt + 0.9]): fxg(tt, 'clash' if i_ % 2 == 0 else 'clang', 0.6)
fxg(tDr, 'clang', 0.5); fxg(tCt + 0.2, 'ghost', 0.35); flash(tCt, 0.2)
capt(10, [("MY *GUARDS*", 2), ("DREW THEIR SWORDS.", 3), ("THE HEROES", 2), ("!CUT! RIGHT", 2), ("THROUGH THEM.", 2)])
a = T[11] - 0.06; tSc = W(11, 2) - 0.1; b = T[12] - 0.06
G2 = OUT20(blA=1, hrA=1, hrT=1, hrW=K((a, 0.42), (b, 0.62)), gdFill=0.25, spG=0, ghA=K((a, 0), (a + 0.3, 1), (b - 0.3, 1), (b, 0.2)), ghS=0, ghD=K((a, 4.2), (b, 3.4)), ghH=K((a, 2.4), (tSc, 3.2)), ghK=K((a, 0.9), (tSc, 1.25)),
           ghScream=K((a, 0.2), (tSc, 0.2), (tSc + 0.2, 1), (b, 0.8)), hrFear=K((tSc, 0), (tSc + 0.2, 0.7), (b, 0.3)))
scut(a, b, *GW(0, 6.2, 2.6), 270, 560, 28, 31, G2, cy=820, shakes=[[round(tSc - a, 2), 5]])
fxg(a + 0.1, 'whoosh', 0.4); fxg(tSc, 'ghost', 1.0); fxg(tSc + 0.05, 'impact', 0.5); flash(tSc, 0.2); fxg(W(11, 3), 'march', 0.5)
capt(11, [("THE *GHOST*", 2), ("!SCREAMED!.", 1), ("THEY DIDN'T", 2), ("EVEN *RUN*.", 2)])

# ------------------------------------------------------------------ 12 · so I opened the doors, I let them in · 13 · the bell rang · combat 3: they turn on each other (no words) · the hidden clue
a = T[12] - 0.06; tOp = W(12, 2) - 0.1; b = T[13] - 0.06
LET = OUT20(blA=1, hrA=1, hrT=1, hrW=K((a, 0.62), (tOp + 0.6, 0.66), (b, 1)), gdFill=0.25, spG=0, gtDoor=K((tOp, 1), (tOp + 0.9, 0)), blSw=0.1)
scut(a, b, *GW(0, 4.6, 2.6), 270, 560, 30, 33, LET, cy=820)
fxg(tOp, 'creak', 0.7); fxg(tOp + 0.6, 'slam', 0.3); fxg(W(12, 6), 'march', 0.5)
capt(12, [("SO I *OPENED*", 3), ("THE DOORS.", 2), ("AND I LET", 3), ("THEM *IN*.", 2)])
a = T[13] - 0.06; tR = W(13, 3) - 0.05; b = END(13) + 0.25
RG = OUT20(blA=1, gtDoor=0, gdFill=0.25, spG=0, hrA=1, hrT=1, hrW=1, blSw=K((tR, 0.1), (tR + 0.2, 1)), blRing=K((tR, 0), (tR + 0.15, 1)), hrHyp=K((tR + 0.1, 0), (tR + 0.5, 1)))
scut(a, b, *DOORW, 270, 600, 36, 40, RG, cy=820, shakes=[[round(tR - a, 2), 4]])
fxg(tR, 'toll', 1.0); fxg(tR + 0.05, 'impact', 0.5); flash(tR, 0.3)
capt(13, [("THEN THE BELL", 3), ("!RANG!.", 1)])
tQ = T[14] - 0.06; tB = tQ - 1.0; c = tB
FT = OUT20(blA=1, gtDoor=0, gdFill=0.25, spG=0, blSw=1, blRing=K((b, 1), (c, 0.7)), hrA=1, hrT=1, hrW=1, hrHyp=1, hrFight=K((b, 0), (b + 0.3, 1)), hrDie=K((b + 0.9, 0), (c - 0.1, 1)))
scut(b, c, *FIGHT, 270, 560, 40, 48, FT, cy=820, shakes=[[0.0, 3], [1.2, 3], [2.2, 4], [round(c - 0.4 - b, 2), 5]])
for i_, tt in enumerate([b + 0.35, b + 0.8, b + 1.3, b + 1.75, b + 2.3, b + 2.8]): fxg(tt, 'clash' if i_ % 2 == 0 else 'clang', 0.6)
for tt in [b + 1.0, b + 1.9, b + 2.6]: fxg(tt, 'zap', 0.35)
fxg(c - 0.4, 'impact', 0.7); flash(c - 0.4, 0.3)
tc = tB + 0.25                                                                             # the clue: on the bell, a small keyhole glows red (0.5 s)
scut(tB, tQ, *BELLC, 270, 600, 62, 66, OUT20(blA=1, gtDoor=0, gdFill=0.25, spG=0, blSw=0.5, blRing=0.3, blKey=K((tc - 0.05, 0), (tc, 1), (tc + 0.45, 1), (tc + 0.5, 0)), hrA=1, hrW=1, hrDie=1), cy=820)
fxg(tB, 'bell', 0.35); fxg(tc, 'zap', 0.2)

# ------------------------------------------------------------------ 14 · nobody made it out · 15 · the egg cracked · 16 · the vote · 17 · new here? follow
AFTER = dict(blA=1, gtDoor=0, gdFill=1, spG=1, hrA=1, hrW=1, hrDie=1)                    # the spirits are back in their armors
a, b = T[14] - 0.06, T[15] - 0.06
scut(a, b, *GW(0, 4.2, 2.2), 270, 560, 36, 32, OUT20(**AFTER, blSw=0.3), cy=820)
capt(14, [("*NOBODY*", 1), ("MADE IT OUT.", 3), ("NOT *ONE*.", 2)])

# ------------------------------------------------------------------ 18 · why the Legendary Hero comes in 3 days (Tony, 23 Dec): the incubator makes the egg hatch in 3 days, and he hunts dragons
a = T[18] - 0.06; tH3 = W(18, 12) - 0.06; tLg = W(18, 14) - 0.08; tLg2 = W(18, 16) - 0.06; t80 = W(18, 20) - 0.08; t3 = W(18, 31) - 0.05; b = T[15] - 0.06
scut(a, tLg, *INCC, 270, 520, 36, 42, IN20(**EGGON, inGlow=1, geIn=1, geWob=K((a, 0.3), (tH3, 0.8)), geLt=K((a, 0), (tH3, 0.25))), cy=820, shakes=[[round(tH3 - a, 2), 2]])
cards.append({'type': 'pill', 't0': round(tH3, 2), 't1': round(tLg - 0.05, 2), 'y': 228, 'text': 'IT HATCHES IN 3 DAYS', 'border': '#ffd43b', 'color': '#ffd43b'})
fxg(a + 0.1, 'heartbeat', 0.5); fxg(tH3, 'tick', 0.6); fxg(tH3 + 0.02, 'impact', 0.4)
VST20 = dict(dg=1, dgVista=1, tilt23=0, fg23='dust', fgn23=0.5)
def vcut20(t0, t1, z0, z1, st=None, y0=0, y1=0, **kw): cut(t0, [[0, 0, y0, z0], [round(t1 - t0, 3), 0, y1, z1, 'sine']], night=0, noHud=True, drift=5, push=0, set=dict(VST20, **(st or {})), **kw)
vcut20(tLg, b, 1.1, 1.36, dict(lgGlow=K((tLg2, 0), (tLg2 + 0.3, 1)), lgEyes=K((tLg2 + 0.3, 0), (tLg2 + 0.5, 1))), y0=10, y1=30, cy=775)
cards.append({'type': 'pill', 't0': round(tLg2, 2), 't1': round(t80 - 0.1, 2), 'y': 150, 'text': 'THE LEGENDARY HERO', 'sub': 'HE HUNTS DRAGONS', 'border': '#ef5a4a', 'color': '#ffd43b'})
cards.append({'type': 'herobox', 't0': round(t80, 2), 't1': round(b - 0.1, 2), 'y': 205, 'from': 80, 'to': 3, 'flipAt': round(t3 - t80, 2), 'label0': 'HE ARRIVES IN', 'unit0': 'DAYS'})
fxg(tLg, 'whoosh', 0.5); fxg(tLg2, 'shing', 0.7); fxg(tLg2 + 0.02, 'impact', 0.6); flash(tLg2, 0.3); fxg(tLg2 + 0.4, 'horn', 0.6); fxg(t80, 'pop', 0.5); fxg(t3, 'tick', 0.6); fxg(t3 + 0.02, 'boom', 0.9); flash(t3, 0.35)
capt(18, [("BUT THE *INCUBATOR*", 3), ("DIDN'T JUST", 2), ("SPEED UP THE EGG.", 4), ("IT HATCHES", 2), ("IN *3 DAYS*...", 3), ("AND THE !LEGENDARY HERO!", 4), ("HUNTS *DRAGONS*.", 2), ("SO HE'S NOT COMING", 4), ("IN *80 DAYS* ANYMORE.", 4), ("HE'S COMING IN !3!.", 4)])
a = T[15] - 0.06; tCr = W(15, 6) - 0.1; c = T[16] - 0.06
CR = IN20(**EGGON, inGlow=1, geIn=1, geWob=K((a, 0.2), (tCr, 1), (c, 0.4)), geCr=K((tCr, 0), (tCr + 0.5, 1)), geLt=K((tCr, 0), (tCr + 0.6, 1)))
scut(a, c, *INCC, 270, 520, 40, 48, CR, cy=820, shakes=[[round(tCr - a, 2), 5]])
fxg(a + 0.2, 'heartbeat', 0.5); fxg(tCr, 'crack', 1.0); fxg(tCr + 0.05, 'impact', 0.5); fxg(tCr + 0.1, 'sparkle', 0.7); flash(tCr, 0.35)
capt(15, [("AND IN THE", 3), ("*INCUBATOR*...", 1), ("THE EGG", 2), ("!CRACKED!.", 1)])
D = round(END(17) + 2.6, 2)
d_ = T[17] - 0.06
scut(c, d_, *CAVEW, 270, 520, 30, 28, IN20(**EGGON, inGlow=1, geIn=1, geWob=0.5, geCr=1, geLt=1), cy=820)
cards.append({'type': 'vote', 't0': round(W(16, 1) - 0.05, 2), 't1': round(d_ - 0.05, 2), 'y': 300, 'l1': 'THE EGG CRACKED.', 'l2': "*WHAT'S INSIDE?*", 'pill': 'MOST LIKED COMMENT WINS'})
fxg(W(16, 1) - 0.05, 'impact', 0.5)
capt(16, [("WHAT'S *INSIDE*?", 2), ("*YOU* DECIDE.", 2), ("THE MOST LIKED", 3), ("COMMENT WINS.", 2)])
scut(d_, D, *GW(-1.5, 6.5, 3.6), 270, 560, 19, 20, OUT20(**AFTER, blSw=0.2), cy=760)
cards.append({'type': 'rules', 't0': round(T[17] - 0.05, 2), 't1': round(END(17) + 0.25, 2), 'y': 320, 'head': 'NEW HERE?', 'r1': '1 LIKE OR 1 FOLLOW = +1 XP', 's1': 'ZERO GROWS WITH YOU',
              'r2': 'TOP COMMENT = MY NEXT MOVE', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
cards.append({'type': 'endcard', 't0': round(END(17) + 0.3, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 20', 'pill': 'FOLLOW FOR DAY 21'})
fxg(T[17] - 0.05, 'pop', 0.5); fxg(END(17) + 0.3, 'impact', 0.6)
capt(17, [("NEW HERE?", 2), ("*FOLLOW*.", 1), ("TOMORROW,", 1), ("*YOU* DECIDE.", 2)])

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



MUS = [[0, 'hook'], [S(2), 'build'], [S(5), 'silence'], [S(6), 'hook'], [S(7), 'build'], [S(9), 'hook'], [S(10), 'battle'], [S(12), 'silence'], [S(13), 'battle'], [round(tQ, 2), 'silence'], [S(14), 'sad'], [S(18), 'hook'], [S(15), 'build'], [round(T[17] - 0.05, 2), 'end']]
assert all(a_[0] < b_[0] for a_, b_ in zip(MUS, MUS[1:])), MUS
caps.sort(key=lambda c_: c_['t0'])
for cd in cards:
    if cd and cd.get('type') == 'intro':
        for c_ in caps:
            if c_['t0'] < cd['t0'] < c_['t1']: c_['t1'] = round(cd['t0'] - 0.04, 2)
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
CLOCK = holds([[0, '11:41 PM'], [round(T[9], 2), '11:59 PM'], [round(T[13], 2), '11:59 PM'], [round(T[13] + 0.4, 2), '12:00 AM'], [D, '12:06 AM']])
assert tc + 0.5 < tQ, ('the clue must end before the cut', tc, tQ)
assert all(a_['t1'] <= b_['t0'] + 0.01 for a_, b_ in zip(caps, caps[1:])), 'captions overlap'
ep = {
    'name': 'Infinite Dungeon · Day 20 · The Bell', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': 0, 'to': D, 'day': 20, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 25, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 756], [round(tX, 2), 756], [round(tX + 1.2, 2), 869]], 'clock': CLOCK,
            'villagers': [[0, 29]],
            'houses': [[0, 23], [round(TB24, 2), 23], [round(TB24 + 0.05, 2), 24], [round(TB25, 2), 24], [round(TB25 + 0.05, 2), 25]], 'dragon': [[0, 80], [round(t3, 2), 80], [round(t3 + 0.05, 2), 3]], 'rules': [[0, 4]],
            'deltas': [{'t0': round(TB24 + 0.05, 2), 'text': '+1', 'color': '#ffd43b', 'at': 'builds'}, {'t0': round(TB25 + 0.05, 2), 'text': '+1', 'color': '#ffd43b', 'at': 'builds'},
                       {'t0': round(tX + 0.1, 2), 'text': '+113 XP', 'color': '#8cff9a', 'at': 'xp'}]},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'groove', 'bpm': 92, 'key': 'D', 'gain': 0.35, 'duck': 0.67, 'sections': MUS}, 'amb': [], 'sfx': sorted(sfx), 'voice': VOICE},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in ORDER: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
print('hero', round(tLg, 2), round(t3, 2), 'bell', round(TB24, 2), 'incubator', round(TB25, 2), 'egg', round(tE, 2), 'xp', round(tX, 2), 'guards', round(tH, 2), 'ring', round(tR, 2), 'clue', round(tc, 2), 'crack', round(tCr, 2))
