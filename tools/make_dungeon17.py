"""Infinite Dungeon · Day 17 · "The March" (16 Dec 2026), an episode for newcomers. See README.md, section Jour 17.
python3 -I tools/make_dungeon17.py  ->  episodes/dungeon17/episode.json
"""
import json, math, os, sys
def M(*ds, **kw):
    o = {}
    for d_ in ds: o.update(d_)
    o.update(kw); return o

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'dungeon17'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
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

# ================================================================== Day 17 · The March (an episode for newcomers)
# Takes 4 and 12 are the Day 15 takes 2 and 10 ("New here? I'm Zero..." and "New here? Follow. Tomorrow, you decide.").
ORDER = list(range(1, 13))
GAP = {1: 0.4, 2: 0.6, 3: 1.6, 4: 0.4, 5: 1.1, 6: 0.35, 7: 0.4, 8: 0.4, 9: 0.3, 10: 0.9, 11: 0.5}       # the silence after each take
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
T = {1: 0.6}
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
# ------------------------------------------------------------------ 1 · cold open (a flash-forward): five heads burst out of black water
cards.append({'type': 'pill', 't0': -0.4, 't1': 1.3, 'y': 132, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 17', 'border': '#ffd43b', 'color': '#ffd43b'})
cards.append({'type': 'pill', 't0': 0.15, 't1': round(END(1) + 0.2, 2), 'y': 198, 'text': "NEW HERE? YOU'RE NOT LATE.", 'border': '#ffffff', 'color': '#ffffff'})
tR = W(1, 9) - 0.1                                                                      # "five heads": they lunge
OPEN = M(HOME17, BUILT, hyA=K((0, 0.35), (0.9, 1)), hySpl=K((0, 0.15), (1.1, 1, 'linear')), hyRoar=K((0, 0), (tR, 0.15), (tR + 0.3, 1), (END(1) + 0.3, 0.6)))
a, b = 0.0, T[2] - 0.06
scut(a, b, *HYC, 270, 560, 46, 54, OPEN, cy=800, hud=False, shakes=[[0.0, 4], [round(tR, 2), 6]])
fxg(0.0, 'splash', 0.9); fxg(0.05, 'roar', 0.5); fxg(tR, 'roar', 0.9); fxg(tR + 0.05, 'impact', 0.5); flash(tR, 0.2)
capt(1, [("MY DUNGEON HAS", 3), ("A NEW *LAST DOOR*.", 4), ("IT HAS", 2), ("!FIVE HEADS!.", 2)])

# ------------------------------------------------------------------ 2 · Instagram: a giant hydra guarding the last room before my Heart (BUILD #18, MONSTERS 23)
a = T[2] - 0.06; tD = W(2, 4) - 0.05; tH = W(2, 13) - 0.05; b = T[3] - 0.06                  # "giant": the dwarves' dust; "Done.": the hydra rises
HY = M(HOME17, hyB=K((a, 0), (tD, 0.05), (tD + 1.6, 0.4, 'linear'), (tH - 0.4, 1)), hyA=K((tH, 0), (tH + 0.9, 1)), hySpl=K((tH, 0), (tH + 1.1, 1, 'linear')), hyRoar=K((tH + 0.9, 0), (tH + 1.2, 0.5), (b, 0.2)),
       dgLab=[lab8((-41.3, -2.95, HZF + 3.2), 'THE LAST ROOM', 'BEFORE MY HEART', W(2, 7), '#ff8aa0', dx=-70, dy=-20, size=20)])
scut(a, b, *TWO, 270, 640, 29, 32, HY, cy=820, shakes=[[round(tH - a, 2), 5]])
CMT = "Add a giant hydra that protects a final room before the crystal room. And for the stranger, let him join us. He seems to have the upper hand anyways in the scenario."
cards.append({'type': 'comment', 't0': round(T[2], 2), 't1': round(tH - 0.1, 2), 'y': 296, 'user': 'kyleralbert1', 'plat': 'INSTAGRAM', 'likes': 29, 'text': CMT})
cards.append({'type': 'pill', 't0': round(tH + 0.1, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'BUILD #18 · THE HYDRA', 'sub': 'IDEA BY @KYLERALBERT1', 'border': '#8cffd8', 'color': '#8cffd8'})
fxg(T[2], 'pop', 0.6); fxg(tD, 'rumble', 0.8)
for j in range(3): fxg(tD + 0.3 + j * 0.55, 'hammer', 0.45)
fxg(tH, 'splash', 0.9); fxg(tH + 0.9, 'roar', 0.7); flash(tH, 0.2)
TB18 = tH
capt(2, [("*KYLE ALBERT* WANTED", 3), ("A !GIANT HYDRA!...", 3), ("GUARDING THE LAST ROOM", 4), ("BEFORE MY *HEART*.", 3), ("*DONE*.", 1)])

# ------------------------------------------------------------------ 3 · TikTok: a blood witch with a ritual room (BUILD #19, MONSTERS 24)
a = T[3] - 0.06; tB = W(3, 7) - 0.05; tW = W(3, 10) - 0.05; b = T[4] - 0.06
WR = M(HOME17, hyB=1, hyA=1, wrB=K((a, 0), (tB - 0.6, 0.15), (tB + 0.9, 1)), wwA=K((tW, 0), (tW + 1.0, 1)), wwEye=K((tW + 0.9, 0), (tW + 1.05, 1)), wwCast=K((tW + 1.0, 0), (tW + 1.3, 1)), wcand=K((tB, 0), (tB + 0.8, 1)))
scut(a, b, *WRC, 270, 560, 36, 42, WR, cy=820)
cards.append({'type': 'comment', 't0': round(T[3], 2), 't1': round(tW - 0.1, 2), 'y': 296, 'user': 'Roman', 'plat': 'TIKTOK', 'noAt': 1, 'likes': 1, 'text': 'We need a blood witch with a ritual room'})
cards.append({'type': 'pill', 't0': round(tW + 0.95, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'BUILD #19 · THE BLOOD WITCH', 'sub': 'IDEA BY ROMAN (TIKTOK)', 'border': '#ff6a7a', 'color': '#ff6a7a'})
fxg(T[3], 'pop', 0.6); fxg(tB - 0.5, 'rumble', 0.6); fxg(tB, 'sparkle', 0.4); fxg(tW, 'ghost', 0.5); fxg(tW + 0.95, 'impact', 0.6); flash(tW + 0.95, 0.25)
TB19 = tW + 0.95
capt(3, [("AND *ROMAN* ON TIKTOK", 4), ("WANTED A !BLOOD WITCH!...", 4), ("WITH A RITUAL ROOM.", 4)])

# ------------------------------------------------------------------ 4 · new here? who I am, the rules (the Day 15 take); the dungeon, with its new wing
a, b = T[4] - 0.06, W(4, 4) - 0.06
NOW = M(HOME17, BUILT)
scut(a, b, *ZC, 270, 600, 118, 126, NOW, cy=760)
cards.append({'type': 'intro', 't0': round(W(4, 2) - 0.05, 2), 't1': round(b, 2), 'y': 330, 'name': 'ZERO', 'sub': "THE GOBLIN. THAT'S ME.", 'col': '#c9a6ff', 'side': 'left'})
fxg(W(4, 2) - 0.05, 'impact', 0.4)
c = T[5] - 0.06
scut(b, c, *ALL17, 270, 520, 15, 17, NOW, cy=820)
cards.append({'type': 'rules', 't0': round(W(4, 8) - 0.05, 2), 't1': round(c - 0.05, 2), 'y': 320, 'head': 'THE RULES', 'r1': '1 FOLLOWER = +1 XP', 's1': 'ZERO GROWS WITH YOU',
              'r2': 'TOP COMMENT = 1 BUILD', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
fxg(b, 'whoosh', 0.45); fxg(W(4, 8) - 0.05, 'pop', 0.5)
capt(4, [("NEW HERE?", 2), ("I'M *ZERO*.", 2), ("YOU BUILD", 2), ("MY DUNGEON.", 2), ("*1* FOLLOWER:", 2), ("*1* XP.", 3), ("*1* TOP COMMENT:", 3), ("*1* BUILD.", 2)])

# ------------------------------------------------------------------ 5 · 0 new followers again; 12 shares: 102 / 100, a new skeleton (MONSTERS 25)
a, b = T[5] - 0.06, T[6] - 0.06
tS = W(5, 5) - 0.05; tC = W(5, 11) - 0.05; tK = W(5, 12) - 0.05
scut(a, b, *SKC, 250, 600, 64, 72, M(NOW, zears=K((a, -0.6), (tS, -0.6), (tS + 0.3, 1)), nsk=K((tK, 0), (tK + 1.0, 1))), cy=760, shakes=[[round(tK - a, 2), 3]])
cards.append({'type': 'pill', 't0': round(W(5, 0) - 0.05, 2), 't1': round(tS - 0.08, 2), 'y': 300, 'text': '0 NEW FOLLOWERS', 'sub': 'AGAIN', 'border': '#aab0c0', 'color': '#aab0c0'})
cards.append({'type': 'count', 't0': round(tS, 2), 't1': round(tC - 0.08, 2), 'y': 300, 'n': 12, 'from': 0, 'dur': 0.7, 'suffix': '', 'sub': 'SHARES', 'color': '#8cff9a'})
cards.append({'type': 'pill', 't0': round(tC, 2), 't1': round(b - 0.05, 2), 'y': 300, 'text': '102 / 100 SHARES', 'sub': '+1 SKELETON', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(W(5, 0), 'hush', 0.3); fxg(tS, 'ding', 0.6); fxg(tC, 'pop', 0.5); fxg(tK, 'rumble', 0.6); fxg(tK + 0.6, 'impact', 0.6); fxg(tK + 0.1, 'sparkle', 0.5); flash(tK + 0.6, 0.2)
TSK = tK + 0.6
capt(5, [("*0* NEW FOLLOWERS...", 3), ("AGAIN.", 1), ("BUT *12* OF YOU", 4), ("SHARED.", 1), ("THAT'S A *HUNDRED*.", 3), ("!NEW SKELETON!!", 2)])

# ------------------------------------------------------------------ 6 · "You passed my test. You're in." (kyleralbert1: let him join us)
a, b = T[6] - 0.06, T[7] - 0.06
scut(a, b, *ZST, 270, 520, 64, 70, M(NOW, nsk=1, zlook=-0.6), cy=780)
cards.append({'type': 'intro', 't0': round(W(6, 4) - 0.05, 2), 't1': round(b, 2), 'y': 330, 'name': 'THE STRANGER', 'sub': 'ANOTHER PLAYER. NOW ON MY SIDE.', 'col': '#f4ecd0', 'side': 'right'})
fxg(W(6, 4) - 0.05, 'ding', 0.5)
capt(6, [("YOU *PASSED* MY TEST.", 4), ("YOU'RE *IN*.", 2)], 'Z')

# ------------------------------------------------------------------ 7 · "Then look in your orb. At your door." · 8 · the march: "Everyone who died in your dungeon... is coming back."
a, b = T[7] - 0.06, W(7, 5) - 0.06
VISN = M(NOW, nsk=1, orV=K((a, 4), (b - 0.3, 4), (b, 3)), orClue=K((b - 0.1, 0), (b + 0.15, 1)))
scut(a, b, *ZST, 270, 580, 74, 78, VISN, cy=760)
c = T[8] - 0.06
scut(b, c, *ORBC, 270, 470, 150, 175, VISN, cy=800)
fxg(b, 'orb', 0.6)
capt(7, [("THEN LOOK", 2), ("IN YOUR *ORB*.", 3), ("AT YOUR *DOOR*.", 3)], 'ST')
tWh = W(8, 6) - 0.05; d = T[9] - 0.06                                                   # "coming back": the guards' visors turn white
MARCH = OUT17(mrMove=K((c, 0), (d, 2.2, 'linear')), gdWhite=K((tWh, 0), (tWh + 0.3, 1)))
scut(c, d, *GW(0, 7.4, 1.6), 270, 520, 26, 30, MARCH, cy=800)
fxg(c, 'whoosh', 0.4); fxg(c + 0.1, 'march', 0.6); fxg(tWh, 'zap', 0.6); fxg(tWh + 0.05, 'impact', 0.5); flash(tWh, 0.2)
capt(8, [("*EVERYONE* WHO DIED", 3), ("IN YOUR DUNGEON...", 3), ("IS !COMING BACK!.", 3)], 'ST')

# ------------------------------------------------------------------ 9 · "How many?" · 10 · "All of them. I came to warn you." (the hidden clue: the last one in the line glows red, 0.5 s)
a, b = T[9] - 0.06, T[10] - 0.06
scut(a, b, *ZC, 270, 600, 120, 128, M(NOW, nsk=1, zfear=0.6, zears=-0.6), cy=760)
capt(9, [("HOW !MANY!?", 2)], 'Z')
c = W(10, 3) - 0.06
tR2 = T[10] + 0.3                                                                      # the clue
LINE = OUT17(mrMove=K((b, 2.2), (c, 3.4, 'linear')), gdWhite=1, mrRed=K((tR2, 0), (tR2 + 0.05, 1), (tR2 + 0.45, 1), (tR2 + 0.5, 0)))
scut(b, c, *GW(0, 10.5, 1.6), 270, 520, 20, 17, LINE, cy=800)
fxg(b, 'march', 0.7); fxg(b + 0.05, 'toll', 0.5)
d = T[11] - 0.06
scut(c, d, *AHC, 266, 560, 104, 110, M(NOW, nsk=1), cy=760)
capt(10, [("ALL OF THEM.", 3), ("I CAME TO *WARN* YOU.", 5)], 'ST')

# ------------------------------------------------------------------ 11 · the vote: fight them or let them in? · 12 · new here? follow
a = T[11] - 0.06; b = T[12] - 0.06
D = round(END(12) + 2.6, 2)
scut(a, b, *GWIDE, 270, 600, 28, 30, OUT17(mrMove=3.4, gdWhite=1), cy=800)
cards.append({'type': 'vote', 't0': round(W(11, 6) - 0.05, 2), 't1': round(b - 0.05, 2), 'y': 300, 'l1': 'THEY ARRIVE TOMORROW.', 'l2': '*FIGHT OR LET THEM IN?*', 'pill': 'MOST LIKED COMMENT WINS'})
scut(b, D, *ALL17, 270, 520, 15, 16, NOW, cy=760)
cards.append({'type': 'rules', 't0': round(T[12] - 0.05, 2), 't1': round(END(12) + 0.25, 2), 'y': 320, 'head': 'NEW HERE?', 'r1': '1 FOLLOWER = +1 XP', 's1': 'ZERO GROWS WITH EVERY FOLLOWER',
              'r2': 'TOP COMMENT = MY NEXT MOVE', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
cards.append({'type': 'endcard', 't0': round(END(12) + 0.3, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 17', 'pill': 'FOLLOW FOR DAY 18'})
fxg(W(11, 6) - 0.05, 'impact', 0.5); fxg(T[12] - 0.05, 'pop', 0.5); fxg(END(12) + 0.3, 'impact', 0.6)
capt(11, [("TOMORROW NIGHT,", 2), ("THEY REACH MY DOOR.", 4), ("DO I *FIGHT* THEM...", 4), ("OR *LET THEM IN*?", 4)])
capt(12, [("NEW HERE?", 2), ("*FOLLOW*.", 1), ("TOMORROW,", 1), ("*YOU* DECIDE.", 2)])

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
MUS = [[0, 'silence'], [round(END(1) + 0.1, 2), 'hook'], [S(3), 'build'], [S(4), 'hook'], [S(6), 'build'], [S(8), 'battle'], [S(9), 'silence'], [S(10), 'battle'], [S(11), 'sad'], [round(T[12] - 0.05, 2), 'end']]
assert all(a_[0] < b_[0] for a_, b_ in zip(MUS, MUS[1:])), MUS
caps.sort(key=lambda c_: c_['t0'])
for cd in cards:                                                                       # no caption under a character card
    if cd and cd.get('type') == 'intro':
        for c_ in caps:
            if c_['t0'] < cd['t0'] < c_['t1']: c_['t1'] = round(cd['t0'] - 0.04, 2)
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
CLOCK = holds([[0, '10:41 PM'], [D, '11:04 PM']])
assert TB19 + 0.4 < T[4], ('the witch needs her eyes before take 4', TB19, T[4])
assert tR2 + 0.5 < c, ('the clue must end before the cut', tR2, c)
assert all(a_['t1'] <= b_['t0'] + 0.01 for a_, b_ in zip(caps, caps[1:])), 'captions overlap'
ep = {
    'name': 'Infinite Dungeon · Day 17 · The March', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': 0, 'to': D, 'day': 17, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 19, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 170]], 'clock': CLOCK,
            'villagers': [[0, 22], [round(TB18, 2), 22], [round(TB18 + 0.05, 2), 23], [round(TB19, 2), 23], [round(TB19 + 0.05, 2), 24], [round(TSK, 2), 24], [round(TSK + 0.05, 2), 25]],
            'houses': [[0, 17], [round(TB18, 2), 17], [round(TB18 + 0.05, 2), 18], [round(TB19, 2), 18], [round(TB19 + 0.05, 2), 19]], 'dragon': [[0, 83]], 'rules': [[0, 4]],
            'deltas': [{'t0': round(TB18 + 0.05, 2), 'text': '+1', 'color': '#8cffd8'}, {'t0': round(TB18 + 0.05, 2), 'text': '+1', 'color': '#ffd43b', 'at': 'builds'},
                       {'t0': round(TB19 + 0.05, 2), 'text': '+1', 'color': '#ff6a7a'}, {'t0': round(TB19 + 0.05, 2), 'text': '+1', 'color': '#ffd43b', 'at': 'builds'},
                       {'t0': round(TSK + 0.05, 2), 'text': '+1', 'color': '#8cff9a'}]},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'groove', 'bpm': 92, 'key': 'D', 'gain': 0.35, 'duck': 0.67, 'sections': MUS}, 'amb': [], 'sfx': sorted(sfx), 'voice': VOICE},   # no ambience (Tony, 10 Dec)
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in ORDER: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
print('hydra', round(TB18, 2), 'witch', round(TB19, 2), 'skeleton', round(TSK, 2), 'march', round(T[8], 2), 'clue', round(tR2, 2))
