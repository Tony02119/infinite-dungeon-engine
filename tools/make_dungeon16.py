"""Infinite Dungeon · Day 16 · "The Test" (14 Dec 2026), an episode for newcomers like Days 14 and 15.
Votes of Day 15: Instagram chanceinpantss (46 likes): "Hear him out, he must be another player. Perhaps a test of loyalty? Also should get a scrying orb for the dungeon
to see other places". TikTok Jim the juggler (4 likes, first comment): "add a dark magic golem protecting at the acid trap entrance".
0 new followers (Instagram 24,009 against 24,028; TikTok 2,354 against 2,355): XP stays 170. 26 shares (Day 15): skeletons 64 -> 90 / 100.
BUILDS 15 -> 17 (the dark golem, the scrying orb). MONSTERS 21 -> 22 (the dark golem, like Ginger). Legendary Hero 84.
Cold open (a flash-forward): the stranger's hand on Zero's trembling lever; Zero standing on his own trap door over the acid.
Back to midnight: the stranger on the trap door, Zero at the lever, the comment of chanceinpantss. TikTok: the dark golem rises on the ledge, violet eyes (BUILD #16).
New here? (the Day 15 take). 0 new followers, 26 shares: 90 / 100, ten more and Zero gets a skeleton. "Another player? Prove it."
"I died at your door. My armor stayed. I came back." (the armor at the gate). The swap through the portals: the stranger at the lever, Zero on the trap door.
"One pull... and I'm soup." The hand trembles; he lets go. "Good. It was locked anyway." (the padlock, on the lever since the first shot) "I know. I checked."
Zero comes back home; the scrying orb rises and wakes (BUILD #17): mountains, a castle with a red banner, the hidden clue (0.5 s, never explained: the gate from afar,
white figures walking to it), a village in a forest. Vote: "So... where do I look first?" For the newcomers: the rules, follow for Day 17.
Voice: 2 ElevenLabs files (Adam: 9 lines; Andrew: the stranger, 2 lines) cut into 11 takes (tools/dungeon16/prep16.py); takes 4 and 13 are the Day 15 takes 2 and 10.
python3 -I tools/make_dungeon16.py  ->  episodes/dungeon16/episode.json
"""
import json, math, os, sys
def M(*ds, **kw):
    o = {}
    for d_ in ds: o.update(d_)
    o.update(kw); return o

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'dungeon16'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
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

# ================================================================== Day 16 · The Test (an episode for newcomers, like Days 14 and 15)
# The takes play in their own order. Takes 4 and 13 are the Day 15 takes 2 and 10 ("New here? I'm Zero..." and "New here? Follow. Tomorrow, you decide.").
ORDER = list(range(1, 14))
GAP = {1: 0.45, 2: 0.35, 3: 1.6, 4: 0.4, 5: 0.6, 6: 0.3, 7: 3.8, 8: 2.9, 9: 0.35, 10: 1.7, 11: 2.2, 12: 0.5}       # the silence after each take
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
T = {1: 0.9}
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
DARK = dict(dkA=K((0, 0), (T[3] - 0.07, 0), (T[3] - 0.06, 1)))                           # the dark golem exists from take 3 on
KEEP = dict(lvLock=1, acPort=1)                                                         # the padlock is on the lever from the start (it is seen before it is explained)
ONTRAP = lambda **kw: M(atLever(), DARK, KEEP, dict(asA=1, asH=0, asHands=0.25), kw)          # Day 15's last frame: the stranger on the trap door, Zero at the lever
SWAP = M(LIT, DONE, DARK, KEEP, dict(zx=ZLEV[0], zy=ZLEV[1], zz=ZLEV[2], zf=-1, zpop=0, crB=0, bdSh=0, bdP=BDF, bdF=-1, bdLook=0, azA=1, azH=0, azF=-1, azLookY=1, ahA=1, ahRk=1, asA=0))
# ------------------------------------------------------------------ 1 · cold open (a flash-forward): the stranger's hand on my trembling lever; me on my own trap door
cards.append({'type': 'pill', 't0': -0.4, 't1': 1.3, 'y': 132, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 16', 'border': '#ffd43b', 'color': '#ffd43b'})
cards.append({'type': 'pill', 't0': 0.15, 't1': round(END(1) + 0.25, 2), 'y': 198, 'text': "NEW HERE? YOU'RE NOT LATE.", 'border': '#ffffff', 'color': '#ffffff'})
FWD = M(SWAP, dkA=1, lvShake=K((0, 0.55), (END(1), 0.9)), lvGlow=K((0, 0.5), (2.0, 1)), dkZap=0.5, azFear=0.25)
a, b = 0.0, W(1, 6) - 0.06                                                              # "I handed a stranger my lever."
scut(a, b, *LEVH, 262, 560, 112, 100, FWD, cy=760, hud=False)
c = T[2] - 0.06                                                                         # "Then I stood on my own trap door."
scut(b, c, *ACC, 270, 520, 74, 62, FWD, cy=760, hud=False)
fxg(0.0, 'heartbeat', 0.7); fxg(0.05, 'chain', 0.35); fxg(1.0, 'heartbeat', 0.55); fxg(b, 'whoosh', 0.35); fxg(b + 0.1, 'sizzle', 0.35)
capt(1, [("I HANDED", 2), ("A *STRANGER*", 2), ("MY !LEVER!.", 2), ("THEN I STOOD", 3), ("ON MY OWN", 3), ("!TRAP DOOR!.", 2)])

# ------------------------------------------------------------------ 2 · back to midnight: the stranger on my trap door, my hand on the lever; the top comment of Instagram
a, b = T[2] - 0.06, T[3] - 0.06
scut(a, b, *VERT, 270, 470, 33, 35, ONTRAP(lvGlow=1, lvPull=0.08), cy=800)
CMT = "Hear him out, he must be another player. Perhaps a test of loyalty? Also should get a scrying orb for the dungeon to see other places"
cards.append({'type': 'comment', 't0': round(T[2], 2), 't1': round(b - 0.05, 2), 'y': 296, 'user': 'chanceinpantss', 'plat': 'INSTAGRAM', 'likes': 46, 'text': CMT})
fxg(T[2], 'pop', 0.6); fxg(T[2] + 0.2, 'ding', 0.35)
capt(2, [("YOUR *TOP COMMENT*", 3), ("SAID:", 1), ("*HEAR HIM OUT*.", 3), ("HE MUST BE", 3), ("ANOTHER *PLAYER*.", 2)])

# ------------------------------------------------------------------ 3 · TikTok: a dark magic golem guarding the acid (BUILD #16; MONSTERS 22)
a = T[3] - 0.06; tR = W(3, 4) - 0.05; tUp = W(3, 7) - 0.1; tEye = W(3, 10) - 0.03; b = T[4] - 0.06
GOL = ONTRAP(lvGlow=0.6, dkRune=K((a, 0), (tR, 0), (tR + 0.45, 1)), dkRise=K((tUp, 0), (tUp + 1.05, 1)), dkAwake=K((tEye, 0), (tEye + 0.15, 1)),
             dkZap=K((tR, 0), (tR + 0.3, 1), (tEye + 0.5, 1), (tEye + 1.2, 0)), asHands=K((a, 0.25), (tEye, 0.25), (tEye + 0.3, 0.6)))
scut(a, b, *GOLC, 270, 560, 50, 58, GOL, cy=800, shakes=[[round(tUp - a, 2), 3], [round(tEye - a, 2), 5]])
cards.append({'type': 'comment', 't0': round(T[3], 2), 't1': round(tUp + 0.2, 2), 'y': 296, 'user': 'Jim the juggler', 'plat': 'TIKTOK', 'noAt': 1, 'badge': 'FIRST COMMENT', 'likes': 4,
              'text': 'add a dark magic golem protecting at the acid trap entrance'})
cards.append({'type': 'pill', 't0': round(tEye + 0.05, 2), 't1': round(b - 0.05, 2), 'y': 228, 'text': 'BUILD #16 · THE DARK GOLEM', 'sub': 'IDEA BY JIM THE JUGGLER (TIKTOK)', 'border': '#c9a6ff', 'color': '#c9a6ff'})
fxg(T[3], 'pop', 0.6); fxg(tR, 'zap', 0.5); fxg(tUp, 'rumble', 0.9); fxg(tUp + 0.3, 'zap', 0.35); fxg(tEye, 'impact', 0.8); fxg(tEye + 0.02, 'boom', 0.5); flash(tEye, 0.3)
TB16 = tEye
capt(3, [("AND *TIKTOK* WANTED", 3), ("A !DARK MAGIC! GOLEM...", 4), ("GUARDING THE !ACID!.", 3), ("*DONE*.", 1)])

# ------------------------------------------------------------------ 4 · new here? who I am, the rules (the Day 15 take)
a, b = T[4] - 0.06, W(4, 4) - 0.06
ZLC = (ZLEV[0], ZLEV[1], HZF + 1.1)
scut(a, b, *ZLC, 270, 600, 118, 126, ONTRAP(lvGlow=0.5), cy=760)
cards.append({'type': 'intro', 't0': round(W(4, 2) - 0.05, 2), 't1': round(b, 2), 'y': 330, 'name': 'ZERO', 'sub': "THE GOBLIN. THAT'S ME.", 'col': '#c9a6ff', 'side': 'left'})
fxg(W(4, 2) - 0.05, 'impact', 0.4)
c = T[5] - 0.06
dcut(b, K3((0, A(*WIDE, 270, 560, 10.6), 10.6, None), (round(c - b, 3), A(*WIDE, 270, 560, 11.6), 11.6, 'sine')), ONTRAP(), cy=760)
cards.append({'type': 'rules', 't0': round(W(4, 8) - 0.05, 2), 't1': round(c - 0.05, 2), 'y': 320, 'head': 'THE RULES', 'r1': '1 FOLLOWER = +1 XP', 's1': 'ZERO GROWS WITH YOU',
              'r2': 'TOP COMMENT = 1 BUILD', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
fxg(b, 'whoosh', 0.45); fxg(W(4, 8) - 0.05, 'pop', 0.5)
capt(4, [("NEW HERE?", 2), ("I'M *ZERO*.", 2), ("YOU BUILD", 2), ("MY DUNGEON.", 2), ("*1* FOLLOWER:", 2), ("*1* XP.", 3), ("*1* TOP COMMENT:", 3), ("*1* BUILD.", 2)])

# ------------------------------------------------------------------ 5 · zero new followers today; 26 of you shared: 90 / 100, ten more and I get a skeleton
a, b = T[5] - 0.06, T[6] - 0.06
t0f = W(5, 1) - 0.05; tS = W(5, 5) - 0.05; tTen = W(5, 12) - 0.05
SH5 = (-49.3, -1.9, HZF + 1.2)
scut(a, b, *SH5, 250, 600, 62, 70, ONTRAP(lvGlow=0.4, zears=K((a, 1), (t0f, 1), (t0f + 0.3, -0.6), (tS, -0.6), (tS + 0.3, 1))), cy=760)
cards.append({'type': 'pill', 't0': round(t0f, 2), 't1': round(tS - 0.08, 2), 'y': 300, 'text': '0 NEW FOLLOWERS', 'sub': 'TODAY', 'border': '#aab0c0', 'color': '#aab0c0'})
cards.append({'type': 'count', 't0': round(tS, 2), 't1': round(tTen - 0.08, 2), 'y': 300, 'n': 26, 'from': 0, 'dur': 0.9, 'suffix': '', 'sub': 'SHARES', 'color': '#8cff9a'})
cards.append({'type': 'pill', 't0': round(tTen, 2), 't1': round(b - 0.05, 2), 'y': 300, 'text': '90 / 100 SHARES', 'sub': '10 MORE = A NEW SKELETON', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(t0f, 'hush', 0.3); fxg(tS, 'ding', 0.6); fxg(tS + 0.05, 'sparkle', 0.5); fxg(tS + 0.95, 'impact', 0.45); fxg(tTen, 'pop', 0.5)
capt(5, [("TODAY...", 1), ("*0* NEW FOLLOWERS.", 3), ("BUT *26* OF YOU", 5), ("SHARED MY DUNGEON.", 3), ("*10* MORE SHARES...", 3), ("AND I GET", 3), ("A NEW *SKELETON*.", 3)])

# ------------------------------------------------------------------ 6 · "Another player? Prove it."
a, b = T[6] - 0.06, T[7] - 0.06
scut(a, b, *LEVC, 262, 545, 96, 104, ONTRAP(lvGlow=1, zlook=0.4), cy=760)
fxg(a + 0.1, 'hush', 0.25)
capt(6, [("ANOTHER *PLAYER*?", 2), ("*PROVE IT*.", 2)], 'Z')

# ------------------------------------------------------------------ 7 · "I died at your door. My armor stayed. I came back." (the empty armor at the gate, straight, its visor white)
a, b = T[7] - 0.06, W(7, 5) - 0.06
scut(a, b, *ACC, 270, 560, 66, 70, ONTRAP(asHands=K((a, 0.25), (a + 0.5, 0.1))), cy=760)
c = W(7, 8) - 0.06
scut(b, c, *GW(-1.85, 6.9, 1.4), 270, 470, 90, 96, M(G1, dgMoon=0.55, gtPortal=1, gtDoor=0, gdMine=1), cy=760)
fxg(b, 'whoosh', 0.3); fxg(b + 0.15, 'ghost', 0.35)
d = END(7) + 0.3
scut(c, d, *ACC, 270, 560, 70, 72, ONTRAP(asHands=0.1), cy=760)
capt(7, [("I *DIED*", 2), ("AT YOUR DOOR.", 3), ("MY *ARMOR* STAYED.", 3), ("I *CAME BACK*.", 3)], 'ST')

# ------------------------------------------------------------------ the swap (no words): I vanish from the lever, he vanishes from the trap door; he is at the lever, I fall onto my own trap door
tSw = d; tZo = tSw + 0.3; tB = tSw + 1.0; tSo = tB + 0.15; tZi = tB + 0.45; tC = tB + 1.25; tSi = tC + 0.1; tRk = tSi + 0.45; e = T[8] - 0.06
BLK = [[ZLEV[0], ZLEV[1], HZF, round(tZo - 0.1, 2)], [TRAP[0], TRAP[1], ZF, round(tSo - 0.1, 2)], [AHP[0], AHP[1], HZF, round(tSi - 0.1, 2)]]
SWP = M(SWAP, zpop=K((tZo, 1), (tZo + 0.12, 0)), crB=K((tZo, 1), (tZo + 0.05, 0)), bdSh=K((tZo, 1), (tZo + 0.6, 0)),
        asA=K((tSo, 1), (tSo + 0.12, 0)), asH=0, asHands=0.1, ahA=K((tSi, 0), (tSi + 0.15, 1)), azA=K((tZi, 0), (tZi + 0.05, 1)), azH=K((tZi, 5.2), (tZi + 0.45, 0, 'in')),
        acFlash=K((tZi - 0.05, 0), (tZi, 1), (tZi + 0.4, 0)), ahRk=K((tRk, 0), (tRk + 0.45, 1)), lvGlow=K((tRk, 0.5), (tRk + 0.45, 1)), azLookY=K((tZi + 0.5, 0), (tZi + 0.75, 1)), blk16=[v for q in BLK for v in q])
scut(tSw, tB, *LEVC, 262, 545, 92, 96, SWP, cy=760)                                      # I vanish from the lever
scut(tB, tC, *ACC, 270, 540, 62, 66, SWP, cy=760)                                         # he vanishes from the trap door; I fall onto it
scut(tC, e, *AHC, 266, 560, 98, 104, SWP, cy=760)                                         # he is at my lever; his hand goes to the knob
fxg(tZo - 0.1, 'portal', 0.6); fxg(tSo - 0.1, 'portal', 0.5); fxg(tZi - 0.05, 'whoosh', 0.4); fxg(tZi + 0.45, 'thud', 0.8); fxg(tSi - 0.05, 'zap', 0.4); fxg(tRk + 0.3, 'chain', 0.4)
cards.append({'type': 'pill', 't0': round(tSw + 0.2, 2), 't1': round(e - 0.1, 2), 'y': 228, 'text': 'THE TEST', 'sub': 'MY LIFE IN HIS HAND', 'border': '#ff6a6a', 'color': '#ff6a6a'})

# ------------------------------------------------------------------ 8 · "One pull... and I'm soup." The hand trembles on the lever; the golem's eyes flare; he lets go
a, b = T[8] - 0.06, END(8) + 0.25
scut(a, b, *ACC, 270, 540, 70, 76, M(SWAP, azFear=0.5, azLookY=1, acFizz=0.6), cy=760)
tL = END(8) + 1.95; c = T[9] - 0.06                                                    # he lets go
scut(b, c, *LEVH, 262, 560, 120, 134, M(SWAP, lvShake=K((b, 0.4), (tL - 0.6, 1), (tL, 1), (tL + 0.1, 0)), lvGlow=K((b, 1), (tL, 1), (c, 0.5)), ahRk=K((tL, 1), (tL + 0.45, 0))), cy=760, shakes=[[0.0, 2]])
fxg(b, 'heartbeat', 0.8); fxg(b + 0.85, 'heartbeat', 0.9); fxg(b + 0.3, 'chain', 0.3); fxg(tL + 0.05, 'hush', 0.35)
capt(8, [("*ONE* PULL...", 2), ("AND I'M !SOUP!.", 3)], 'Z')

# ------------------------------------------------------------------ 9 · "Good. It was locked anyway." (the padlock) · 10 · "I know. I checked."
a, b = T[9] - 0.06, W(9, 2) - 0.06
scut(a, b, *ACC, 270, 540, 74, 76, M(SWAP, ahRk=0, azLookY=1), cy=760)
tLk = W(9, 3) - 0.05; c = T[10] - 0.06
scut(b, c, *LOCKC, 270, 500, 200, 212, M(SWAP, ahRk=0, lvLockG=K((tLk, 0), (tLk + 0.45, 1, 'linear'))), cy=760)
fxg(tLk, 'lockclick', 0.8); fxg(tLk + 0.05, 'chain', 0.5); fxg(tLk + 0.1, 'sparkle', 0.35)
capt(9, [("GOOD.", 1), ("IT WAS *LOCKED*", 3), ("ANYWAY.", 1)], 'Z')
d = END(10) + 0.25; tCk = W(10, 3) - 0.05
scut(c, d, *AHC, 266, 560, 104, 110, M(SWAP, ahRk=0, lvLockG=K((tCk, 0), (tCk + 0.45, 1, 'linear'))), cy=760)
fxg(tCk, 'lockclick', 0.4)
capt(10, [("I *KNOW*.", 2), ("I *CHECKED*.", 2)], 'ST')

# ------------------------------------------------------------------ back home (no words): I vanish from the trap door and come back to my place; One flies back to my shoulder
tB0 = d + 0.1; tBi = tB0 + 0.4; e = T[11] - 0.06
HOME = dict(zx=ZHOME[0], zy=ZHOME[1], zz=ZHOME[2], zf=1)
BACK = M(SWAP, HOME, azA=K((tB0, 1), (tB0 + 0.1, 0)), zpop=K((tBi, 0), (tBi + 0.15, 1)), crB=K((tBi, 0), (tBi + 0.1, 1)), bdSh=K((tBi + 0.1, 0), (tBi + 0.7, 1)), ahRk=0,
         blk16=[TRAP[0], TRAP[1], ZF, round(tB0 - 0.1, 2), ZHOME[0], ZHOME[1], HZF, round(tBi - 0.1, 2)])
scut(d, e, *ORBM, 270, 560, 70, 72, BACK, cy=760)
fxg(tB0 - 0.1, 'portal', 0.5); fxg(tBi - 0.05, 'zap', 0.35)

# ------------------------------------------------------------------ 11 · "Second build: a scrying orb. It sees anywhere." (BUILD #17)
a = T[11] - 0.06; tO = W(11, 2) - 0.05; tF = W(11, 4) - 0.03; b = W(11, 5) - 0.06
HOME2 = M(SWAP, HOME, azA=0, zpop=1, crB=1, bdSh=1, ahRk=0)
ORBS = dict(orA=K((tO, 0), (tO + 1.0, 1)), orGlow=K((tF, 0), (tF + 0.2, 1)), orFlash=K((tF, 0), (tF + 0.6, 1, 'linear')), orV=K((tF, 0), (b + 0.3, 0), (b + 0.6, 1)), zlook=0.5)
scut(a, b, *ORBM, 270, 560, 72, 78, M(HOME2, ORBS), cy=760, shakes=[[round(tO - a, 2), 2]])
cards.append({'type': 'pill', 't0': round(tF + 0.05, 2), 't1': round(b + 1.0, 2), 'y': 228, 'text': 'BUILD #17 · THE SCRYING ORB', 'sub': 'IDEA BY @CHANCEINPANTSS', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(tO, 'rumble', 0.6); fxg(tO + 0.4, 'sparkle', 0.4); fxg(tF, 'orb', 0.9); fxg(tF, 'impact', 0.5); flash(tF, 0.35)
TB17 = tF
tc = END(11) + 1.0                                                                      # the hidden clue (0.5 s, never explained): my gate from afar, white figures walking to it
c = T[12] - 0.06
VIS = M(HOME2, ORBS, orA=1, orGlow=1, orFlash=0, orV=K((b, 0.6), (b + 0.4, 1), (tc - 0.45, 1), (tc - 0.05, 2), (tc + 0.55, 2), (tc + 0.95, 3)), orClue=K((tc, 0), (tc + 0.05, 1), (tc + 0.45, 1), (tc + 0.5, 0)))
scut(b, c, *ORBC, 270, 470, 150, 160, VIS, cy=800)
fxg(b, 'whoosh', 0.35); fxg(tc, 'ghost', 0.15)
capt(11, [("SECOND *BUILD*:", 2), ("A *SCRYING ORB*.", 3), ("IT SEES *ANYWHERE*.", 3)])

# ------------------------------------------------------------------ 12 · the vote: where do I look first? · 13 · new here? follow
a = T[12] - 0.06
D = round(END(13) + 2.6, 2)
VOTE = M(HOME2, orA=1, orGlow=1, orV=K((a, 3), (a + 1.2, 3), (a + 1.6, 4)), zlook=0.5)          # 4 = mist: the orb waits for your answer
b = T[13] - 0.06
scut(a, b, *ORBC, 270, 490, 120, 112, VOTE, cy=800)
cards.append({'type': 'vote', 't0': round(W(12, 1) - 0.05, 2), 't1': round(b - 0.05, 2), 'y': 300, 'l1': 'THE ORB SEES ANYWHERE.', 'l2': '*WHERE DO I LOOK FIRST?*', 'pill': 'MOST LIKED COMMENT WINS'})
scut(b, D, *VERT, 270, 470, 34, 36, M(VOTE, orV=4), cy=760)
cards.append({'type': 'rules', 't0': round(T[13] - 0.05, 2), 't1': round(END(13) + 0.25, 2), 'y': 320, 'head': 'NEW HERE?', 'r1': '1 FOLLOWER = +1 XP', 's1': 'ZERO GROWS WITH EVERY FOLLOWER',
              'r2': 'TOP COMMENT = MY NEXT MOVE', 's2': 'THE MOST LIKED COMMENT WINS', 'new1': 0})
cards.append({'type': 'endcard', 't0': round(END(13) + 0.3, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 16', 'pill': 'FOLLOW FOR DAY 17'})
fxg(W(12, 1) - 0.05, 'impact', 0.5); fxg(T[13] - 0.05, 'pop', 0.5); fxg(END(13) + 0.3, 'impact', 0.6)
capt(12, [("SO...", 1), ("WHERE DO I", 3), ("*LOOK FIRST*?", 2)])
capt(13, [("NEW HERE?", 2), ("*FOLLOW*.", 1), ("TOMORROW,", 1), ("*YOU* DECIDE.", 2)])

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
MUS = [[0, 'silence'], [round(END(1) + 0.1, 2), 'hook'], [S(3), 'build'], [S(4), 'hook'], [S(6), 'silence'], [round(tSw, 2), 'battle'], [S(8), 'silence'], [S(9), 'hook'],
       [S(11), 'build'], [S(12), 'sad'], [round(T[13] - 0.05, 2), 'end']]
assert all(a_[0] < b_[0] for a_, b_ in zip(MUS, MUS[1:])), MUS
caps.sort(key=lambda c_: c_['t0'])
for cd in cards:                                                                       # no caption under a character card
    if cd and cd.get('type') == 'intro':
        for c_ in caps:
            if c_['t0'] < cd['t0'] < c_['t1']: c_['t1'] = round(cd['t0'] - 0.04, 2)
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
CLOCK = holds([[0, '12:01 AM'], [D, '12:24 AM']])
assert tEye + 0.5 < T[4], ('the golem needs its eyes before take 4', tEye, T[4])
assert tRk + 0.6 < T[8], ('the hand must be on the lever before take 8', tRk, T[8])
assert tc + 0.5 < T[12] - 0.06, ('the clue must end before the cut', tc, T[12])
assert all(a_['t1'] <= b_['t0'] + 0.01 for a_, b_ in zip(caps, caps[1:])), 'captions overlap'
ep = {
    'name': 'Infinite Dungeon · Day 16 · The Test', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': 0, 'to': D, 'day': 16, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 17, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 170]], 'clock': CLOCK, 'villagers': [[0, 21], [round(TB16, 2), 21], [round(TB16 + 0.05, 2), 22]],
            'houses': [[0, 15], [round(TB16, 2), 15], [round(TB16 + 0.05, 2), 16], [round(TB17, 2), 16], [round(TB17 + 0.05, 2), 17]], 'dragon': [[0, 84]], 'rules': [[0, 4]],
            'deltas': [{'t0': round(TB16 + 0.05, 2), 'text': '+1', 'color': '#c9a6ff'}, {'t0': round(TB16 + 0.05, 2), 'text': '+1', 'color': '#ffd43b', 'at': 'builds'},
                       {'t0': round(TB17 + 0.05, 2), 'text': '+1', 'color': '#ffd43b', 'at': 'builds'}]},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'groove', 'bpm': 92, 'key': 'D', 'gain': 0.35, 'duck': 0.67, 'sections': MUS}, 'amb': [], 'sfx': sorted(sfx), 'voice': VOICE},   # no ambience (Tony, 10 Dec)
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in ORDER: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
print('golem', round(tEye, 2), 'swap', round(tSw, 2), 'let go', round(tL, 2), 'orb', round(tF, 2), 'clue', round(tc, 2))
