"""Infinite Dungeon · Day 14 · "The Gate" (12 Dec 2026), back in the game, an episode for newcomers, about 1:25.
Vote of Day 13: Instagram @lv.gray1 (16 likes): "build a huge gate on the entrance of the cave and revive the old adventurers to guard it". No TikTok comment.
0 new followers (Instagram 24,011, TikTok 2,359: both below Day 13; followers never go down on screen): XP stays 153. 1 share (Day 13): skeletons 60 / 100.
Cold open: three knocks in the dark, the visor, two goblin eyes; "I logged back in. This time... I'm staying." Every room was built by a stranger in the comments (the credits roll),
tonight @lv.gray1's comment. Zero, the Heart, the Legendary Hero in 86 days. Three days, zero new followers. The gate rises (dwarves, towers, wall, doors), the empty armors stand
on the avenue, the doors slam (BUILDS 13 -> 14). Zero on the wall: "You came here to kill me." "Now you guard my door." The spirits dive into the armors, the visors light up,
the swords rise. Midnight: a stranger in white walks up the avenue (the armor that stayed empty flickers white as he passes: the hidden clue), knocks three times:
"I'm not here to fight. I'm here to join you." Vote: let him in? Yes or no. For the newcomers: the rules, follow for Day 15.
Voice: 2 ElevenLabs files (Adam: the hero and Zero, 8 lines; Andrew: the stranger), cut into 9 takes (tools/dungeon14/prep14.py), aligned by tools/dungeon14/align14.py.
python3 -I tools/make_dungeon14.py  ->  episodes/dungeon14/episode.json
"""
import json, math, os, sys
def M(*ds, **kw):
    o = {}
    for d_ in ds: o.update(d_)
    o.update(kw); return o

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'dungeon14'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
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

# ================================================================== Day 14 · The Gate (back in the game: an episode for newcomers)
GAP = {1: 0.35, 2: 3.2, 3: 0.45, 4: 0.5, 5: 9.0, 6: 1.6, 7: 11.4, 8: 0.9}
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
T = {1: 0.9}
for k in range(2, 10): T[k] = round(T[k - 1] + LEN[k - 1] + GAP[k - 1], 2)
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
ZGRD = GW(1.4, 3.6, 0.0)                                                                # Zero on the ground, in front of the cave, while the gate rises
def surf(zp=ZTOP, **kw):                                                                # the surface at night; Zero (One on his shoulder, the crown of blue fire) at zp
    return M(LIT, dict(gtOn=1, gcP=None, spB=0, htB=0, egA=0, egNest=0, egCrater=0, egP=[zp[0], zp[1], 0.0], bdP=list(zp), bdSh=1, bdLook=1, crB=1,
                       zx=zp[0], zy=zp[1], zz=zp[2], zf=1, dgMoon=0.8, torch13=None, trq13=None, dark13=0, carveP=None), kw)
GATE = dict(gtB=1, gtDoor=1, gtFire=1, gdA=1)
GWIDE = GW(0, 4.6, 3.0)                                                                 # the gate and its avenue
PCOL = '#ffd43b'

# ------------------------------------------------------------------ 1 · cold open: three knocks in the dark, the visor, two goblin eyes; Zero wakes up in his chamber
cards.append({'type': 'pill', 't0': -0.4, 't1': 1.3, 'y': 132, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 14', 'border': '#ffd43b', 'color': '#ffd43b'})
a, b = 0.0, W(1, 4) - 0.06
WAKE = M(LIT, trq13=K((0, 0), (W(1, 4), 0), (END(1) + 0.1, len(TQ), 'linear')), dark13=K((0, 0.92), (W(1, 4), 0.85), (END(1) + 0.2, 0.25)),
         zblink=K((0, 1), (W(1, 3) - 0.08, 1), (W(1, 3) + 0.12, 0)), zglow=K((W(1, 3), 0), (W(1, 3) + 0.4, 1)), bdSleep=K((0, 1), (W(1, 4) + 0.3, 1), (W(1, 4) + 0.5, 0)))
scut(a, b, *ZC, 270, 600, 168, 156, WAKE, cy=760, hud=False)
cards.append({'type': 'pill', 't0': 0.15, 't1': round(END(1) + 0.25, 2), 'y': 250, 'text': "NEW HERE? YOU'RE NOT LATE.", 'border': '#ffffff', 'color': '#ffffff'})
for i, tk in enumerate([0.02, 0.3, 0.58]): fxg(tk, 'knock', 0.75 + 0.1 * i)
fxg(W(1, 3) - 0.03, 'zap', 0.45); fxg(W(1, 3), 'impact', 0.45)
capt(1, [("I LOGGED", 2), ("BACK IN.", 2), ("THIS TIME...", 2), ("I'M *STAYING*.", 2)])
c = T[2] - 0.06
scut(b, c, *ZC, 270, 600, 140, 124, WAKE, cy=760)
for j in range(len(TQ)): fxg(W(1, 4) + j * (END(1) + 0.1 - W(1, 4)) / len(TQ), 'zap', 0.25)

# ------------------------------------------------------------------ 2 · every room was built by a stranger in the comments: down from the cave to the whole dungeon, the credits roll
a, b = T[2] - 0.06, T[3] - 0.06
CAVE0 = surf(ZGRD, gtOn=0, dgMoon=0.85)
dcut(a, K3((0, A(*GW(0, 3.0, 2.0), 270, 470, 26), 26, None), (1.5, A(*GW(0, 3.0, 2.0), 270, 470, 24), 24, 'sine'), (round(b - a, 3), A(*WIDE, 270, 540, 11.2), 11.2, 'inout')),
     M(LIT, CAVE0, dict(zx=None, zy=None, zz=None, bdP=None, crB=0)), cy=760)
CRED = [('TREASURE ROOM', '@stompie_abrahams'), ('THE PIT', '@ligon_m70'), ('GINGER', '@that_one_ginger__'), ('ARROW WALL', '@moto.k$awx'),
        ('THE NECROMANCER', '@axev03'), ('DRAGON EGG', '@forddenbow'), ('KARS THE PARROT', 'KARS · TIKTOK'), ('THE ARMORY', '@gedits710'), ('THE LABYRINTH', 'ED · TIKTOK'),
        ('CURSED TREASURE', '@sampat10504'), ('THE FORGE', '@blank_j111'), ('THE MINT', '@xad_insta'), ('THE HATCH', '@jacopo.dm12'), ('HIS NAME: ONE', '@will_le_sculpteur'),
        ('GOBLIN SHAMAN', '@tonijosha')]
rows = [[r, u] for r, u in CRED] + [['TONIGHT: THE GATE', '@lv.gray1', '#ffd43b']]
cards.append({'type': 'credits', 't0': round(T[2] + 0.1, 2), 't1': round(END(2) + 1.5, 2), 'y': 372, 'head': 'BUILT BY STRANGERS', 'sub': 'EVERY IDEA CAME FROM THE COMMENTS', 'rows': rows, 'vis': 7, 'dur': round(END(2) + 1.5 - T[2] - 1.2, 2), 'hold': 0.5})
cards.append({'type': 'comment', 't0': round(END(2) + 1.55, 2), 't1': round(T[3] - 0.1, 2), 'y': 300, 'user': 'lv.gray1', 'plat': 'INSTAGRAM', 'likes': 16,
              'text': 'build a huge gate on the entrance of the cave and revive the old adventurers to guard it'})
fxg(a, 'whoosh', 0.5); fxg(END(2) + 1.55, 'pop', 0.6)
capt(2, [("EVERY ROOM", 2), ("IN THIS DUNGEON...", 3), ("WAS BUILT", 2), ("BY A *STRANGER*", 3), ("IN MY *COMMENTS*.", 3)])

# ------------------------------------------------------------------ 3 · who I am, what I guard, who is coming
a, b = T[3] - 0.06, W(3, 2) - 0.06
scut(a, b, *ZC, 270, 600, 118, 126, LIT, cy=760)
cards.append({'type': 'intro', 't0': round(W(3, 1) - 0.05, 2), 't1': round(b, 2), 'y': 330, 'name': 'ZERO', 'sub': 'THE GOBLIN. THAT\'S ME.', 'col': '#c9a6ff', 'side': 'left'})
fxg(W(3, 1) - 0.05, 'impact', 0.4)
c = W(3, 8) - 0.06
scut(b, c, *HEARTV, 270, 560, 64, 72, LIT, cy=760, shakes=[[round(W(3, 5) - b, 2), 4]])
cards.append({'type': 'intro', 't0': round(b + 0.1, 2), 't1': round(c, 2), 'y': 330, 'name': 'THE HEART', 'sub': 'IF IT BREAKS: GAME OVER.', 'col': '#ff5a66', 'side': 'right'})
fxg(W(3, 5), 'impact', 0.6); fxg(W(3, 6), 'hush', 0.3)
d = T[4] - 0.06
cut(c, [[0, 0, 0, 1.08], [round(d - c, 3), 0, 18, 1.2, 'sine']], night=0, noHud=False, drift=4, push=0, set=dict(dg=1, dgVista=1, tilt23=0, fg23='dust', fgn23=0.5, lgGlow=1, lgHeart=1, lgEyes=K((c, 0), (W(3, 14), 0), (W(3, 14) + 0.3, 1))), cy=775)
cards.append({'type': 'herobox', 't0': round(W(3, 9) - 0.05, 2), 't1': round(d, 2), 'y': 330, 'from': 86, 'label0': 'THE LEGENDARY HERO', 'unit0': 'DAYS AWAY'})
fxg(W(3, 9) - 0.05, 'impact', 0.6); fxg(W(3, 14) + 0.2, 'growl_low', 0.5)
capt(3, [("I'M *ZERO*.", 2), ("IF THAT *HEART*", 3), ("!BREAKS!,", 1), ("IT'S !OVER!.", 2), ("IN *86* DAYS,", 4), ("A *LEGENDARY HERO*", 3), ("COMES", 1), ("TO !BREAK! IT.", 3)])

# ------------------------------------------------------------------ 4 · three days, zero new followers: Zero hasn't grown
a, b = T[4] - 0.06, T[5] - 0.06
KARS = (EGG[0] + 0.95, EGG[1], EGG[2] + 0.9)
scut(a, b, *RING, 270, 600, 60, 66, M(LIT, kExc=1, kSleep=0, dgLab=[bub((KARS[0], KARS[1], KARS[2] + 0.9), 'ZERO! ZERO!', W(4, 2) - 0.05, b, dx=10, dy=-24, size=22, bg='#ffffff', col='#c8283c', rot=-5)]), cy=760)
cards.append({'type': 'pill', 't0': round(T[4] + 0.05, 2), 't1': round(W(4, 5) - 0.1, 2), 'y': 228, 'text': '0 NEW FOLLOWERS · 3 DAYS', 'sub': '1 NEW FOLLOWER = +1 XP', 'border': '#ff9b6a', 'color': '#ff9b6a'})
cards.append({'type': 'pill', 't0': round(W(4, 5) - 0.05, 2), 't1': round(b, 2), 'y': 228, 'text': '1 SHARE · 60 / 100', 'sub': 'THE NEXT SKELETON', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(W(4, 2) - 0.05, 'pop', 0.5); fxg(W(4, 5) - 0.05, 'ding', 0.4)
capt(4, [("*3* DAYS.", 2), ("!0! NEW FOLLOWERS.", 3), ("ZERO HASN'T GROWN", 3), ("AN !INCH!.", 2)])

# ------------------------------------------------------------------ 5 · @lv.gray1's plan: the gate rises, the empty armors stand on the avenue, the doors slam
a = T[5] - 0.06; tA = W(5, 8) - 0.06
scut(a, tA, *GW(0, 4.0, 2.4), 270, 520, 34, 36, M(surf(ZGRD, gtOn=0, dgMoon=0.8)), cy=760)
cards.append({'type': 'comment', 't0': round(T[5], 2), 't1': round(tA, 2), 'y': 236, 'user': 'lv.gray1', 'plat': 'INSTAGRAM', 'likes': 16,
              'text': 'build a huge gate on the entrance of the cave and revive the old adventurers to guard it'})
fxg(T[5], 'pop', 0.6)
tD = tA + 8.2; tS = tD + 0.45                                                          # the doors swing shut, they hit
BUILD = dict(gtB=K((tA + 0.2, 0), (tA + 4.6, 0.5, 'sine'), (tA + 6.4, 0.72, 'sine'), (tA + 7.6, 0.92, 'sine'), (tA + 7.8, 1.0)), gtDw=K((tA, 0), (tA + 0.4, 1), (tD, 1), (tD + 0.5, 0)), gtDust=1,
             gtDoor=K((tD, 0), (tS, 1, 'linear')), gdA=K((W(5, 11) - 0.1, 0), (W(5, 11) + 1.2, 1)), gtFire=K((tS + 0.3, 0), (tS + 1.2, 1)))
GB = surf(ZGRD, **BUILD)
tB = tA + 3.0; tC = tA + 4.4; tE = tS + 1.4
scut(tA, tB, *GWIDE, 270, 470, 29, 31, GB, cy=760, shakes=[[0.0, 4]])
cards.append({'type': 'pill', 't0': round(tA + 0.1, 2), 't1': round(tB - 0.05, 2), 'y': 228, 'text': 'BUILD #14 · THE GATE', 'sub': 'IDEA BY @LV.GRAY1', 'border': '#ffd43b', 'color': '#ffd43b'})
flash(tA, 0.5); fxg(tA, 'impact', 0.7); fxg(tA + 0.15, 'rumble', 0.9); fxg(tA + 2.6, 'rumble', 0.7)
scut(tB, tC, *GW(-3.3, 3.3, 1.0), 270, 560, 86, 92, GB, cy=760)
for j in range(4): fxg(tB + 0.05 + j * 0.8, 'hammer', 0.6)
scut(tC, tE, *GWIDE, 270, 470, 28, 30, GB, cy=760, shakes=[[round(tS - tC, 2), 9]])
fxg(tC + 0.2, 'rumble', 0.8); fxg(tA + 6.3, 'impact', 0.4); fxg(tD - 0.1, 'whoosh', 0.6); fxg(tS, 'slam', 1.0); flash(tS, 0.6)
fxg(tS + 0.35, 'zap', 0.5); fxg(tS + 0.5, 'riser', 0.35)
capt(5, [("BUT *@LV.GRAY1*", 5), ("HAD A PLAN.", 3), ("A *GATE*.", 2), ("AND *GUARDS*", 2), ("WHO ALREADY KNOW", 3), ("THE WAY IN.", 3)])
TB14 = tS                                                                              # BUILDS 13 -> 14
c = T[6] - 0.06                                                                         # Zero on the wall of his gate, the blue fires lit; the spirits start to seep through the doors
G1 = surf(ZTOP, **GATE)
scut(tE, c, *GW(2.0, 2.0, 7.4), 270, 520, 56, 62, M(G1, zcast=K((tE, 1), (tE + 0.5, 0)), spG=K((c - 0.6, 0), (c + 0.4, 0.12))), cy=760)
flash(tE, 0.5); fxg(tE, 'zap', 0.6); fxg(tE + 0.05, 'sparkle', 0.5)

# ------------------------------------------------------------------ 6-7 · "You came here to kill me." "Now you guard my door." The spirits dive into the armors
a, b = T[6] - 0.06, T[7] - 0.06
SPG = K((T[6] - 0.6, 0), (T[6] + 0.4, 0.12), (T[7] + 0.2, 1, 'sine'))
scut(a, b, *GW(0, 3.8, 3.2), 270, 520, 38, 41, M(G1, spG=SPG), cy=760)
for j in range(4): fxg(T[6] + 0.1 + j * 0.45, 'ghost', 0.45)
capt(6, [("YOU CAME HERE", 3), ("TO !KILL! ME.", 3)], 'Z')
c = END(7) + 0.05
scut(b, c, *GW(-2.0, 2.0, 7.3), 270, 520, 64, 70, M(G1, spG=SPG), cy=760)
capt(7, [("NOW YOU", 2), ("*GUARD* MY *DOOR*.", 3)], 'Z')
tF = c + 0.05; dF = 2.7; d = tF + dF + 0.2
FILL = K((tF, 0), (tF + dF, 1, 'linear'))
scut(c, d, *GW(0, 5.4, 2.6), 270, 500, 36, 39, M(G1, spG=1, gdFill=FILL), cy=760)
fxg(c, 'whoosh', 0.6)
for r in range(7): fxg(tF + dF * (r * 0.1 + 0.3), 'zap', 0.35)
e = d + 1.7; tDr = d + 0.35
scut(d, e, *GW(-1.85, 4.0, 1.5), 270, 600, 96, 102, M(G1, spG=1, gdFill=1, gdDraw=K((tDr, 0), (tDr + 0.35, 1))), cy=760)
fxg(tDr, 'clang', 0.9); fxg(tDr + 0.05, 'impact', 0.5)

# ------------------------------------------------------------------ midnight: a stranger in white walks up the avenue; the empty armor's visor flickers; three knocks
f = T[8] - 0.06
MID = M(G1, spG=1, gdFill=1, gdDraw=1, dgMoon=0.55)
tW0 = e + 0.9; tW1 = tW0 + 3.6                                                           # he walks from the end of the avenue to the doors
STD = K((tW0, 11.8), (tW1, 2.75, 'linear'))
tClue = tW0 + 3.6 * 0.54                                                                 # he passes the armor that stays empty (d = 6.9)
g_ = tW1 + 0.25                                                                          # cut: behind him at the doors
scut(e, g_, *GW(0, 6.2, 2.4), 270, 500, 27, 30, M(MID, stD=STD, stWalk=K((tW0, 1), (tW1 - 0.3, 1), (tW1, 0)), stA=K((tW0, 0), (tW0 + 0.5, 1)), gdClue=K((tClue - 0.05, 0), (tClue, 1), (tClue + 0.45, 1), (tClue + 0.5, 0))), cy=760)
cards.append({'type': 'pill', 't0': round(e + 0.1, 2), 't1': round(e + 1.9, 2), 'y': 420, 'text': 'MIDNIGHT', 'border': '#ffffff', 'color': '#ffffff'})
fxg(e + 0.05, 'toll', 0.8); fxg(e + 0.05, 'hush', 0.3)
KN = [round(g_ + 0.7 + j * 0.4, 2) for j in range(3)]
STK = K(*[kk for tk in KN for kk in ((tk - 0.16, 0.2), (tk, 1, 'in'), (tk + 0.18, 0.2))])
scut(g_, f, *GW(0, 3.0, 2.6), 270, 560, 58, 64, M(MID, stD=2.75, stWalk=0, stHands=K((g_ + 0.1, 0), (g_ + 0.6, 1)), stKnock=STK, gtKn=KN, zlooky=1), cy=760)
for tk in KN: fxg(tk, 'knock', 1.0)

# ------------------------------------------------------------------ 8 · "I'm not here to fight. I'm here to join you."
a, b = T[8] - 0.06, T[9] - 0.06
scut(a, b, *GW(0, 2.9, 4.4), 270, 500, 44, 47, M(MID, stD=2.75, stHands=1, gtKn=KN, zlooky=1), cy=760)
cards.append({'type': 'intro', 't0': round(tW0 + 0.9, 2), 't1': round(tW1 - 0.1, 2), 'y': 300, 'name': 'A STRANGER', 'sub': 'ALONE. UNARMED. ALL IN WHITE.', 'col': '#f4ecd0', 'side': 'right'})
capt(8, [("I'M NOT HERE", 3), ("TO !FIGHT!.", 2), ("I'M HERE", 2), ("TO *JOIN* YOU.", 3)], 'ST')

# ------------------------------------------------------------------ 9 · Zero whispers; the vote; for the newcomers: the rules
c = W(9, 10) - 0.06
scut(b, c, *GW(1.6, 2.0, 7.3), 270, 520, 68, 74, M(MID, stD=2.75, stHands=1, zlooky=1), cy=760)
d = W(9, 14) - 0.06
scut(c, d, *GWIDE, 270, 480, 32, 34, M(MID, stD=2.75, stHands=1), cy=760)
D = round(END(9) + 2.8, 2)
scut(d, D, *GW(0, 3.2, 3.4), 270, 520, 40, 44, M(MID, stD=2.75, stHands=1), cy=760)
cards.append({'type': 'vote', 't0': round(W(9, 14) - 0.05, 2), 't1': round(W(9, 22) - 0.1, 2), 'y': 300, 'l1': 'A STRANGER WANTS IN.', 'l2': '*LET HIM IN?*', 'pill': 'YES OR NO'})
cards.append({'type': 'rules', 't0': round(W(9, 22) - 0.05, 2), 't1': round(END(9) + 0.25, 2), 'y': 320, 'head': 'NEW HERE?', 'r1': '1 FOLLOWER = +1 XP', 's1': 'ZERO GROWS WITH EVERY FOLLOWER',
              'r2': 'TOP COMMENT = MY NEXT MOVE', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
cards.append({'type': 'endcard', 't0': round(END(9) + 0.3, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 14', 'pill': 'FOLLOW FOR DAY 15'})
fxg(W(9, 14) - 0.05, 'impact', 0.5); fxg(W(9, 22) - 0.05, 'pop', 0.5); fxg(END(9) + 0.3, 'impact', 0.6)
capt(9, [("EVERY ROOM", 2), ("IN THIS DUNGEON", 3), ("WAS BUILT", 2), ("BY A *STRANGER*.", 3), ("TONIGHT,", 1), ("A *STRANGER*", 2), ("!KNOCKED!.", 1), ("DO I", 2), ("LET HIM IN?", 3),
         ("*YES* OR *NO*.", 3), ("NEW HERE?", 2), ("*FOLLOW*.", 1), ("TOMORROW,", 1), ("*YOU* DECIDE.", 2)])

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
MUS = [[0, 'silence'], [T[1] + 0.2, 'hook'], [S(2), 'build'], [S(3), 'sad'], [S(4), 'hook'], [round(tA - 0.02, 2), 'battle'], [round(tS + 0.3, 2), 'build'],
       [S(7), 'silence'], [round(tF, 2), 'battle'], [round(e - 0.05, 2), 'silence'], [S(9), 'sad'], [round(W(9, 22) - 0.05, 2), 'end']]
for cd in cards:                                                                       # no caption under a character card
    if cd and cd.get('type') == 'intro':
        for c_ in caps:
            if c_['t0'] < cd['t0'] < c_['t1']: c_['t1'] = round(cd['t0'] - 0.04, 2)
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
CLOCK = holds([[0, '11:41 PM'], [round(e, 2), '12:00 AM'], [D, '12:01 AM']])
assert tE + 2.0 < T[6], ('the gate needs more time before take 6', tE, T[6])
assert KN[-1] + 0.3 < T[8], ('the knocks need more time before take 8', KN, T[8])
ep = {
    'name': 'Infinite Dungeon · Day 14 · The Gate', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': 0, 'to': D, 'day': 14, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 14, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 153]], 'clock': CLOCK, 'villagers': [[0, 21]], 'houses': [[0, 13], [round(TB14, 2), 13], [round(TB14 + 0.05, 2), 14]], 'dragon': [[0, 86]], 'rules': [[0, 4]],
            'deltas': [{'t0': round(TB14 + 0.05, 2), 'text': '+1', 'color': '#ffd43b'}]},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'groove', 'bpm': 92, 'key': 'D', 'gain': 0.35, 'duck': 0.67, 'sections': MUS}, 'amb': [], 'sfx': sorted(sfx), 'voice': VOICE},   # no ambience (Tony, 10 Dec)
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in KS: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
print('build', round(tA, 2), 'slam', round(tS, 2), 'dive', round(tF, 2), 'midnight', round(e, 2), 'knocks', KN, 'clue', round(tClue, 2))
