"""Infinite Dungeon · Day 11 · "The silent partner" (7 Dec 2026), about 1:45.
Vote of Day 10: Instagram @xad_insta (43 likes): "Nothing start investing and watch your money grow while still being hidden". TikTok: no comment. 28 new followers on Instagram.
Story (Tony + Claude): yesterday the broke guy in class, today he owns the café across from campus. 28 followers = $2,800, his first follower money (FOLLOWER REWARDS).
At the bank he says no to the private advisor, the black card and the champagne; most of the million goes into the market, one click. The banker says "your million" out loud,
the whole bank turns around, he hides behind a brochure (the hidden clue: the vault door's red crystal glints, 0.5 s). That afternoon the café across from campus is for sale, the owner retiring;
he buys it through a company (the contract: ZERO HOLDINGS LLC). Next morning he pays for his coffee in his own café; the guy from his class laughs at him. That night the dwarves
build a mint next to the forge (BUILDS 13); the red key fits nothing down here. The end asks: I own a café now, what do I change first?
Voice: 15 ElevenLabs takes (Adam), aligned in episodes/dungeon11/voice/words.json (provisional estimated times until the MP3s arrive).
python3 -I tools/make_dungeon11.py  ->  episodes/dungeon11/episode.json
"""
import json, math, os, sys
def M(*ds, **kw):
    o = {}
    for d_ in ds: o.update(d_)
    o.update(kw); return o

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'dungeon11'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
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


# ================================================================== Day 11 · The silent partner
MT1 = dict(mtB=1, mtDw=1, mtFire=1)
MTC = (-30.2, -1.4, Z3 + 1.2)                                                         # the mint
PRESS = (-30.4, -1.5, Z3 + 0.9)                                                       # the screw press (the die)
ZMT = dict(zx=-29.75, zy=-0.15, zz=Z3, zf=-1)                                         # Zero, at the door of the mint
FGW = (-28.4, -1.4, Z3 + 1.6)                                                         # the forge and the mint in one frame
GAP = {1: 0.35, 2: 0.45, 3: 0.4, 4: 0.45, 5: 0.4, 6: 0.25, 7: 0.55, 8: 0.4, 9: 1.3, 10: 0.3, 11: 0.6, 12: 0.9, 13: 0.6, 14: 0.4}
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
T = {1: 0.25}
for k in range(2, 16): T[k] = round(T[k - 1] + LEN[k - 1] + GAP[k - 1], 2)
KS = sorted(T)
W = lambda k, i: round(T[k] + WD[k][i][1], 3)
WE = lambda k, i: round(T[k] + WD[k][i][2], 3)
END = lambda k: round(T[k] + LEN[k], 2)
D = round(END(15) + 2.5, 2)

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

# ------------------------------------------------------------------ Day 11 states and places
import re as _re
_capt = capt
def capt(k, groups):                                                                  # a marked span of several words is marked word by word (keeps the spaces)
    fix = lambda x: _re.sub(r'([*!])([^*!]+?)\1', lambda m: ' '.join(m.group(1) + w + m.group(1) for w in m.group(2).split()), x)
    return _capt(k, [(fix(t), n) for t, n in groups])
BASE11 = M(BASE10, FG1, ZERO)                                                         # the forge (Day 10) and its two smiths
MINT = M(BASE10, ZERO, fgB=1, fgDw=0, fgFire=0.6, mtB=1, mtDw=1, mtFire=1)             # after the mint is built, the smiths work there
KEYP = (-29.9, -0.6, Z3 + 1.9)                                                        # the red key, floating in the mint
TODAY = 'TODAY · 9:12 AM'; BANKT = 'TODAY · CITY BANK · 2:10 PM'; AFT = 'TODAY · 4:40 PM'; NOT = 'TODAY · NOTARY · 5:30 PM'; MORN = 'NEXT MORNING · 8:10 AM'; NIGHT11 = 'THAT NIGHT · 10:34 PM'
RICH0, RICH1 = 1000312.4, 1003112.4
LIFE.update(bal9=RICH1, rew9=2800, balL9='NET WORTH'); BAL = dict(balL9='BALANCE')
DIRN = [0.866, -0.5]                                                                  # a sprite walking along -y (in through the front door)
BANKC = dict(banker=dict(who='banker', x=7.4, y=4.6, f=1, sit=1, e='smile', af='point', talk=0.5), teller=dict(who='dinB', x=3.0, y=0.8, f=1, e='smile'),
             cl1=dict(who='dinC', x=1.6, y=2.7, f=-1, e='neutral'), hero=dict(who='heroU', x=10.5, y=4.6, f=-1, sit=1, e='neutral', pack=1))
CAFEC = dict(barista=dict(who='barista', x=1.3, y=2.6, f=1, e='smile', af='cup'), st1=dict(who='dinA', x=7.6, y=2.4, f=-1, sit=1, e='smile', af='cup'), st2=dict(who='dinD', x=8.0, y=5.8, f=-1, sit=1, e='smile', af='phone'),
             bro=dict(who='bro', x=5.45, y=5.4, f=-1, sit=1, e='smile', af='phone'))
UNIC = dict(prof=dict(who='dinC', x=5.6, y=1.1, f=-1, e='neutral', af='point', talk=0.6), hero=dict(who='heroU', x=5.0, y=4.3, f=1, sit=1, e='down', pack=1, z=0.55),
            s1=dict(who='dinA', x=3.0, y=2.8, f=1, sit=1, z=0.1, back=1), s2=dict(who='dinD', x=5.2, y=2.8, f=1, sit=1, z=0.1, back=1), s5=dict(who='dinB', x=7.4, y=2.8, f=1, sit=1, z=0.1, back=1),
            s3=dict(who='bro', x=2.6, y=4.3, f=1, sit=1, z=0.55, e='laugh'), s6=dict(who='dinC', x=7.2, y=4.3, f=1, sit=1, z=0.55, back=1),
            s4=dict(who='dinB', x=6.4, y=5.8, f=1, sit=1, z=1.0, back=1), s7=dict(who='dinA', x=3.8, y=5.8, f=1, sit=1, z=1.0, back=1))
CAFEP = (44.6, 53.5); UNIP = (56.0, 53.3)

# ------------------------------------------------------------------ 1 · the hook: "Yesterday I was the broke guy in class. Today I own the café across the street."
cards.append({'type': 'pill', 't0': -0.4, 't1': 1.5, 'y': 96, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 11', 'border': '#ffd43b', 'color': '#ffd43b'})
a, b = 0.0, W(1, 8) - 0.06
rcut(a, b, (5.0, 4.3, 1.5), (270, 600), 120, 132, st=dict(set9='uni', c9=UNIC, bal9=RICH0, balL9='BALANCE', dgLab=[bub((5.0, 4.3, 2.45), 'BROKE.', W(1, 4) - 0.05, b + 0.1, dx=10, dy=-36, size=30, bg='#ff4a3a', col='#fff', rot=-5)]), life=None)
fxg(0.0, 'impact', 0.6); fxg(W(1, 4) - 0.05, 'pop', 0.7)
c = W(1, 13) - 0.06
rcut(b, c, (47.6, 54.2, 3.0), (270, 560), 28, 32, st=dict(set9='city', cafeSign11='sold', dgLab=[bub((CAFEP[0], CAFEP[1], 5.6), 'MINE.', b + 0.25, c + 0.1, dx=0, dy=-30, size=34, bg='#ffd43b', col='#1a1410', rot=4),
     dict(x=UNIP[0], y=UNIP[1], z=19, text='UNIVERSITY', dx=0, dy=-30, size=18, col='#8cff9a', t0=round(b + 0.05, 2))]), life='TODAY')
fxg(b, 'whoosh', 0.5); fxg(b + 0.25, 'coins', 0.8)
d = T[2] - 0.06
rcut(c, d, (4.8, 5.4, 1.4), (270, 560), 150, 165, st=dict(set9='cafe', sign11=1, c9=M(CAFEC, hero=dict(who='heroU', x=4.15, y=5.4, f=1, sit=1, e='wink', af='cup', glint=1, pack=1), bro=dict(a=0))), life='TODAY')
fxg(c, 'whoosh', 0.4); fxg(c + 0.2, 'sparkle', 0.5)
capt(1, [("YESTERDAY", 1), ("I WAS", 2), ("THE *BROKE GUY*", 3), ("IN CLASS.", 2), ("TODAY", 1), ("I *OWN*", 2), ("THE *CAFÉ*", 2), ("ACROSS THE STREET.", 3)])

# ------------------------------------------------------------------ 2 · the vote: Instagram @xad_insta (43 likes); TikTok: no comment
a, b = d, W(2, 8) - 0.06
scut(a, b, *WIDE, 270, 560, 11.0, 12.4, BASE11, cy=760)
cards.append({'type': 'comment', 't0': round(T[2] - 0.05, 2), 't1': round(T[3] - 0.15, 2), 'y': 236, 'user': 'xad_insta', 'plat': 'INSTAGRAM', 'likes': 43,
              'text': 'Nothing start investing and watch your money grow while still being hidden'})
fxg(T[2] - 0.05, 'pop', 0.6)
c = T[3] - 0.06
scut(b, c, -27.6, -1.3, Z3 + 1.6, 270, 560, 30, 36, M(BASE11, ZFG, mtGhost=K((b, 0), (b + 0.5, 1))), cy=760)
fxg(b + 0.05, 'whoosh', 0.4); fxg(b + 0.3, 'sparkle', 0.4)
capt(2, [("*XAD* ON INSTAGRAM,", 3), ("*43* LIKES:", 3), ("START *INVESTING*,", 2), ("WATCH YOUR MONEY *GROW*...", 4), ("AND STAY *HIDDEN*.", 3)])

# ------------------------------------------------------------------ 3 · 28 new followers = $2,800, his first follower money
a, b = c, T[4] - 0.06; td = W(3, 6)
rcut(a, b, (1.9, 1.3, 1.25), (270, 700), 220, 240, st=dict(BAL, set9='room', day9=1, monitor9=0, c9={'hero': dict(who='heroU', x=1.9, y=1.3, f=1, sit=1, af='phone', e='smile', phoneGlow=1, pack=1)},
     bank9=K((a, 0.3), (td - 0.1, 0.45), (td + 0.35, 1)), rew9=K((a, 0), (td + 0.2, 0), (W(3, 10) + 0.4, 2800)), bkBal0='$1,000,312.40', bkBal1='$1,003,112.40', bkDep='+$2,800.00', bkDepL='28 NEW FOLLOWERS · FOLLOWER REWARDS',
     bal9=K((a, RICH0), (td + 0.3, RICH0), (td + 0.35, RICH1))), life=None)
cards.append({'type': 'pill', 't0': round(W(3, 4) - 0.05, 2), 't1': round(td - 0.15, 2), 'y': 110, 'text': '+28 FOLLOWERS · +28 XP', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(a + 0.05, 'whoosh', 0.4); fxg(W(3, 4) - 0.05, 'pop', 0.6); fxg(td, 'ding', 0.8); fxg(td + 0.2, 'coins', 0.8)
capt(3, [("*28* OF YOU", 4), ("FOLLOWED ME.", 2), ("*$2,800*.", 5), ("MY FIRST", 2), ("FOLLOWER *MONEY*.", 2)])

# ------------------------------------------------------------------ 4 · the bank: private advisor, black card, champagne; no to all of it
a, b = T[4] - 0.06, W(4, 6) - 0.06
rcut(a, b, (8.5, 6.0, 1.2), (270, 560), 46, 50, st=dict(BAL, set9='bank', door11=K((a, 0), (a + 0.35, 1), (b - 0.5, 1), (b, 0)), c9=M(BANKC, hero=dict(who='heroU', x=10.5, y=9.8, f=1, walk=1, e='neutral', pack=1, dir=DIRN)),
     c9_hero=K((a, {'y': 9.8}), (b - 0.1, {'y': 6.6}, 'linear'))), life=BANKT)
fxg(a + 0.05, 'whoosh', 0.4); fxg(a + 0.1, 'click', 0.5)
c = W(4, 11) - 0.06
rcut(b, c, (9.2, 4.8, 1.3), (270, 560), 100, 108, st=dict(BAL, set9='bank', c9=M(BANKC, banker=dict(who='banker', x=7.4, y=4.6, f=1, sit=1, e='smile', af='point', talk=0.8)),
     card11=K((b, 0), (W(4, 8) - 0.05, 0), (W(4, 8) + 0.1, 1)), champ11=K((b, 0), (W(4, 10) - 0.05, 0), (W(4, 10) + 0.1, 1))), life=BANKT)
for j, (txt, w0, col) in enumerate([('PRIVATE ADVISOR', 6, '#ffd43b'), ('BLACK CARD', 8, '#e8e8ee'), ('CHAMPAGNE', 10, '#ffd43b')]):
    cards.append({'type': 'pill', 't0': round(W(4, w0) - 0.05, 2), 't1': round(c - 0.05, 2), 'y': 200 + j * 62, 'text': txt, 'border': col, 'color': col}); fxg(W(4, w0) - 0.05, 'pop', 0.6)
d = W(4, 18) - 0.06
rcut(c, d, (10.4, 4.6, 1.6), (270, 560), 150, 160, st=dict(BAL, set9='bank', champ11=1, card11=1, c9=M(BANKC, hero=dict(who='heroU', x=10.5, y=4.6, f=-1, sit=1, e='neutral', pack=1, af='hip')),
     dgLab=[bub((10.5, 4.6, 2.3), 'NO.', W(4, 13) - 0.05, d + 0.1, dx=-20, dy=-40, size=34, bg='#ffffff', col='#1a1410', rot=-4)]), life=BANKT)
fxg(W(4, 13) - 0.05, 'cut', 0.6)
e = T[5] - 0.06
rcut(d, e, (10.4, 4.6, 1.6), (270, 520), 170, 190, st=dict(BAL, set9='bank', champ11=1, card11=1, c9=M(BANKC, hero=dict(who='heroU', x=10.5, y=4.6, f=-1, sit=1, e='smug', m='smirk', pack=1)),
     c9_hero=K((d, {'glint': 0}), (W(4, 27) - 0.05, {'glint': 1}))), life=BANKT)
fxg(W(4, 27), 'sparkle', 0.7)
capt(4, [("SO I WALKED", 3), ("INTO THE *BANK*.", 3), ("PRIVATE ADVISOR.", 2), ("*BLACK CARD*.", 2), ("CHAMPAGNE.", 1), ("I SAID !NO!", 3), ("TO ALL OF IT.", 4), ("I DIDN'T WANT", 3), ("TO LOOK *RICH*...", 3), ("I WANTED", 2), ("TO GET *RICHER*.", 3)])

# ------------------------------------------------------------------ 5 · most of the million into the market, one click; it works while he sleeps
a, b = e, T[6] - 0.06; tc = W(5, 9)
rcut(a, b, (10.4, 4.6, 1.5), (270, 640), 140, 150, st=dict(set9='bank', champ11=1, card11=1, c9=M(BANKC, hero=dict(who='heroU', x=10.5, y=4.6, f=-1, sit=1, e='smug', af='phone', phoneGlow=1, pack=1)),
     inv11=K((a, 0), (a + 0.3, 0.27), (tc, 0.32), (b, 1.0, 'linear')), invTap11=K((tc - 0.12, 0), (tc + 0.25, 1)), invDone11=K((tc + 0.3, 0), (tc + 0.65, 1)), balL9=K((a, 'BALANCE'), (tc + 0.3, 'NET WORTH'))), life=BANKT)
fxg(a + 0.05, 'whoosh', 0.4); fxg(tc - 0.08, 'click', 0.9); fxg(tc + 0.3, 'ding', 0.7); fxg(W(5, 12), 'riser', 0.4)
capt(5, [("MOST OF THE *MILLION*", 4), ("WENT INTO THE *MARKET*.", 4), ("*ONE CLICK*.", 2), ("NOW IT *WORKS*", 3), ("WHILE I *SLEEP*.", 3)])

# ------------------------------------------------------------------ 6 · "Then he said it. Out loud. In front of everyone… your million."
BANKL = dict(balL9='NET WORTH')
a, b = T[6] - 0.06, W(6, 6) - 0.06
rcut(a, b, (9.0, 4.6, 1.4), (270, 600), 96, 104, st=M(BANKL, set9='bank', champ11=1, card11=1, c9=M(BANKC, banker=dict(who='banker', x=7.4, y=4.6, f=1, sit=1, e='smile', af='point', talk=1), hero=dict(who='heroU', x=10.5, y=4.6, f=-1, sit=1, e='smile', pack=1))), life=BANKT)
fxg(a + 0.05, 'whoosh', 0.3)
c = T[7] - 0.06; ty = W(6, 10)
rcut(b, c, (8.6, 4.6, 1.5), (270, 600), 116, 128, st=M(BANKL, set9='bank', champ11=1, card11=1, c9=M(BANKC, banker=dict(who='banker', x=7.4, y=4.6, f=1, sit=1, e='happy', af='point', talk=1), hero=dict(who='heroU', x=10.5, y=4.6, f=-1, sit=1, e='shock', pack=1, sweat=1)),
     dgLab=[bub((7.4, 4.6, 2.2), 'YOUR MILLION!', ty - 0.05, c + 0.1, dx=30, dy=-40, size=30, bg='#ffffff', col='#c8283c', rot=3)]), life=BANKT, shakes=[[round(ty - b, 2), 0.06]])
fxg(ty - 0.05, 'impact', 0.8)
capt(6, [("THEN HE SAID IT.", 4), ("OUT LOUD.", 2), ("IN FRONT OF *EVERYONE*...", 4), ("!YOUR MILLION.!", 2)])

# ------------------------------------------------------------------ 7 · "The whole bank turned around." The brochure. (hidden clue: the vault door's red crystal glints, 0.5 s)
a, b = T[7] - 0.06, W(7, 5) - 0.06; tt = W(7, 3); tg = round(tt + 0.25, 2)
CROWD = M(BANKC, cl2=dict(who='dinD', x=4.6, y=2.8, f=-1, e='neutral'), cl3=dict(who='dinA', x=2.0, y=6.2, f=-1, e='neutral'), cl4=dict(who='dinB', x=5.2, y=7.0, f=-1, e='neutral', af='phone'),
          hero=dict(who='heroU', x=10.5, y=4.6, f=-1, sit=1, e='shock', af='brochure', pack=1))
def turn(n, t0, f0=-1):
    return {f'c9_{n}': K((a, {'f': f0, 'e': 'neutral', 'look': 0}), (t0 - 0.03, {'f': f0, 'e': 'neutral', 'look': 0}), (t0, {'f': 1, 'e': 'shock', 'look': 1}))}
st7 = M(BANKL, set9='bank', champ11=1, card11=1, c9=CROWD, vaultGem11=K((a, 0), (tg, 0), (tg + 0.12, 1), (tg + 0.42, 1), (tg + 0.55, 0)))
for j, n in enumerate(['cl1', 'cl2', 'cl3', 'cl4', 'teller']): st7.update(turn(n, round(tt + 0.06 * j, 2), 1 if n == 'teller' else -1))
st7['c9_teller'] = K((a, {'e': 'smile', 'look': 0}), (tt - 0.03, {'e': 'smile', 'look': 0}), (tt + 0.24, {'e': 'shock', 'look': 1}))
st7['dgLab'] = [bub((P[0], P[1], 2.0), '!', round(tt + 0.06 * j, 2), b + 0.1, dx=0, dy=-24, size=22, bg='#ffffff', col='#c8283c', rot=0) for j, P in enumerate([(1.6, 2.7), (4.6, 2.8), (2.0, 6.2), (5.2, 7.0)])]
rcut(a, b, (5.4, 4.6, 1.3), (270, 560), 54, 58, st=st7, life=BANKT)
fxg(tt, 'hush', 0.7); fxg(tg + 0.1, 'sparkle', 0.25)
c = T[8] - 0.06
rcut(b, c, (10.45, 4.6, 1.7), (270, 560), 170, 184, st=M(BANKL, set9='bank', champ11=1, card11=1, c9=M(BANKC, hero=dict(who='heroU', x=10.5, y=4.6, f=-1, sit=1, e='shock', af='brochure', sweat=1, pack=1))), life=BANKT)
fxg(b + 0.05, 'whoosh', 0.4)
capt(7, [("THE *WHOLE BANK*", 3), ("TURNED AROUND.", 2), ("I'VE NEVER READ", 3), ("A *BROCHURE*", 2), ("SO CAREFULLY", 2), ("IN MY LIFE.", 3)])

# ------------------------------------------------------------------ 8 · that afternoon: the café across from campus, for sale; the owner retiring
a, b = T[8] - 0.06, W(8, 12) - 0.06
rcut(a, b, (47.0, 53.3, 2.0), (270, 600), 36, 40, st=dict(set9='city', cafeSign11='sale', ghost10=1, ride10=K((a, 90.0), (W(8, 9), 95.6, 'out')), c9r10=dict(who='heroU', pack=1, e='smile')), life=AFT)
fxg(a, 'whoosh', 0.5); fxg(W(8, 10) - 0.05, 'pop', 0.7)
c = T[9] - 0.06
rcut(b, c, (2.6, 3.0, 1.4), (270, 600), 120, 130, st=dict(set9='cafe', sign11=0, c9=M(CAFEC, barista=dict(who='owner', x=1.3, y=2.6, f=1, e='smile', af='hip'), hero=dict(who='heroU', x=3.5, y=3.1, f=-1, e='smile', pack=1), bro=dict(a=0))), life=AFT)
fxg(b, 'whoosh', 0.3)
capt(8, [("THAT AFTERNOON,", 2), ("A SIGN", 2), ("ON THE CAFÉ", 3), ("ACROSS FROM CAMPUS:", 3), ("!FOR SALE!.", 2), ("THE OWNER", 2), ("WAS *RETIRING*.", 2)])

# ------------------------------------------------------------------ 9 · the contract: through a company (ZERO HOLDINGS LLC); SOLD
a, b = T[9] - 0.06, round(END(9) + 0.5, 2); tst = round(END(9) + 0.08, 2)
rcut(a, b, (3.9, 2.3, 1.1), (270, 700), 110, 120, st=dict(set9='notary', env9=0, c9={'notary': dict(who='notary', x=2.2, y=2.4, f=1, sit=1, e='smile'), 'hero': dict(who='heroU', x=5.8, y=2.4, f=-1, sit=1, e='smug', af='pen', pack=1)},
     deal11=K((a, 0), (a + 0.35, 1)), dealSign11=K((W(9, 6), 0), (W(9, 12) + 0.2, 1, 'linear')), dealStamp11=K((tst, 0), (tst + 0.3, 1))), life=NOT, shakes=[[round(tst + 0.12 - a, 2), 0.07]])
fxg(a + 0.05, 'whoosh', 0.5); fxg(W(9, 6), 'tick', 0.5); fxg(tst + 0.12, 'impact', 0.9)
c = T[10] - 0.06
rcut(b, c, (46.4, 53.5, 1.6), (270, 560), 50, 56, st=dict(set9='city', cafeSign11='sold'), life=NOT)
fxg(b + 0.05, 'coins', 0.7)
capt(9, [("I *BOUGHT* IT", 3), ("THROUGH A *COMPANY*.", 3), ("MY NAME IS", 3), ("!NOWHERE!", 1), ("ON THE PAPERS.", 3)])

# ------------------------------------------------------------------ 10 · next morning: a coffee in his own café… and he pays for it
a, b = T[10] - 0.06, W(10, 10) - 0.06
rcut(a, b, (4.6, 4.0, 1.0), (270, 560), 52, 56, st=dict(set9='cafe', sign11=1, c9=M(CAFEC, hero=dict(who='heroU', x=3.5, y=3.1, f=-1, e='smile', pack=1))), life=MORN)
fxg(a, 'whoosh', 0.4)
c = T[11] - 0.06; tp = W(10, 11)
rcut(b, c, (2.9, 3.0, 1.4), (270, 620), 140, 150, st=dict(set9='cafe', sign11=1, c9=M(CAFEC, hero=dict(who='heroU', x=3.5, y=3.1, f=-1, e='smug', af='card', pack=1)),
     dgLab=[bub((2.4, 3.15, 1.9), 'PAID ✓', tp, c + 0.1, dx=-10, dy=-30, size=24, bg='#1d9a3a', col='#fff', rot=-3)]), life=MORN)
fxg(tp, 'ding', 0.8)
capt(10, [("NEXT *MORNING*,", 2), ("I ORDERED A COFFEE", 4), ("IN MY *OWN* CAFÉ...", 4), ("AND *PAID* FOR IT.", 4)])

# ------------------------------------------------------------------ 11 · "Can't even afford a large?" Every coffee he buys there… now pays me.
a, b = T[11] - 0.06, W(11, 11) - 0.06; tl = W(11, 6)
rcut(a, b, (4.6, 4.6, 1.3), (270, 500), 100, 110, st=dict(set9='cafe', sign11=1, c9=M(CAFEC, hero=dict(who='heroU', x=3.9, y=3.7, f=1, e='neutral', af='cup', pack=1), bro=dict(who='bro', x=5.45, y=5.4, f=-1, sit=1, e='laugh', af='point', talk=1)),
     dgLab=[bub((5.45, 5.4, 1.75), "CAN'T EVEN AFFORD A LARGE?", tl - 0.05, b + 0.1, dx=60, dy=-16, size=22, bg='#ffffff', col='#1a1410', rot=-3)]), life=MORN)
fxg(tl - 0.05, 'pop', 0.6)
c = W(11, 16) - 0.06
rcut(b, c, (3.2, 3.1, 1.2), (270, 600), 110, 118, st=dict(set9='cafe', sign11=1, c9=M(CAFEC, bro=dict(who='bro', x=3.5, y=3.1, f=-1, e='laugh', af='card'))), life=MORN)
fxg(b + 0.2, 'ding', 0.6); fxg(b + 0.3, 'coins', 0.6)
d = T[12] - 0.06
rcut(c, d, (3.9, 3.7, 1.7), (270, 540), 170, 190, st=dict(set9='cafe', sign11=1, c9=M(CAFEC, hero=dict(who='heroU', x=3.9, y=3.7, f=1, e='wink', m='smirk', af='cup', glint=1, pack=1))), life=MORN)
fxg(c + 0.1, 'sparkle', 0.7)
capt(11, [("THE GUY", 2), ("FROM MY CLASS", 3), ("LAUGHED:", 1), ("!CAN'T EVEN AFFORD!", 3), ("!A LARGE?!", 2), ("EVERY COFFEE", 2), ("HE BUYS THERE...", 3), ("NOW *PAYS ME*.", 3)])

# ------------------------------------------------------------------ 12 · that night: he logs in; "my gold should too"
SITB = {'x': 1.9, 'y': 1.3, 'z': 0.0, 'sit': 1, 'lie': 0}; LIEB = {'x': 0.85, 'y': 1.95, 'z': 0.58, 'sit': 0, 'lie': 1}
a, b = T[12] - 0.06, W(12, 5) - 0.06
rcut(a, b, (1.25, 1.35, 0.9), (270, 520), 118, 128, st=dict(set9='room', monitor9=1, balL9='NET WORTH', c9={'hero': dict(who='hero', x=1.9, y=1.3, f=1, sit=1, af='headset', ab='headset', e='smile', noShadow=1)},
     c9_hero=K((a, M(SITB, vr=1)), (a + 0.15, M(SITB, vr=1)), (a + 0.5, M(SITB, vr=0)), (a + 0.6, M(SITB, vr=0)), (a + 1.15, M(LIEB, vr=0))), blanket9=K((a, 0), (a + 1.0, 0), (a + 1.25, 1))), life=NIGHT11)
fxg(a + 0.6, 'click', 0.6); fxg(b - 0.3, 'riser', 0.5)
c = T[13] - 0.06
scut(b, c, -27.0, -1.3, Z3 + 1.5, 270, 560, 40, 46, M(BASE11, ZFG, zlook=-1, mtGhost=K((b, 0), (W(12, 11), 0), (W(12, 12) + 0.3, 1))), cy=760)
fxg(b, 'whoosh', 0.4); fxg(W(12, 12), 'sparkle', 0.5)
capt(12, [("THAT NIGHT,", 2), ("I *LOGGED IN*.", 3), ("IF MY MONEY", 3), ("*GROWS* OUT THERE...", 3), ("MY *GOLD*", 2), ("SHOULD TOO.", 2)])

# ------------------------------------------------------------------ 13 · the mint, next to the forge (BUILDS 13); every night, new coins; the red key fits nothing down here
a, b = T[13] - 0.06, W(13, 9) - 0.06; tb0 = W(13, 4); tb1 = W(13, 8) + 0.3
scut(a, b, *FGW, 270, 560, 32, 38, M(BASE11, ZFG, zlook=-1, mtB=K((a, 0), (tb0, 0), (tb1, 1, 'linear')), mtDw=K((a, 0), (tb1 - 0.2, 0), (tb1 + 0.3, 1)), fgDw=K((a, 1), (tb1 - 0.4, 1), (tb1 - 0.2, 0)), mtFire=K((a, 0), (tb1 - 0.2, 0), (tb1 + 0.4, 1)),
     dgLab=[lab8((-30.1, -1.4, Z3 + 4.0), 'THE MINT', 'IDEA BY @XAD_INSTA', W(13, 8), '#ffd43b', dy=-50, size=28, subSize=11), lab8((-23.6, -1.4, Z3 + 4.4), 'THE FORGE', None, W(13, 3), '#ffb070', dy=-36, size=18)]), cy=760, shakes=[[round(tb0 - a, 2), 6]])
flash(tb1, 0.35); fxg(tb0, 'boom', 0.7); fxg(tb0 + 0.6, 'impact', 0.5); fxg(tb1, 'bell', 0.6)
c = W(13, 15) - 0.06; P0 = 0.3; RATE = 1.15
PR = K((b, P0), (c, round(P0 + (c - b) * RATE, 3), 'linear'))
scut(b, c, *PRESS, 270, 600, 110, 124, M(MINT, mtPress=PR, mtPile=K((b, 0.35), (c, 0.8, 'linear'))), cy=760)
n = 1
while True:
    ts_ = b + (n + 0.6 - P0) / RATE
    if ts_ >= c: break
    if ts_ > b: fxg(ts_, 'clash', 0.6); fxg(ts_ + 0.05, 'coins', 0.4)
    n += 1
d = W(13, 19) - 0.06
scut(c, d, *KEYP, 270, 600, 96, 104, M(MINT, mtPress=K((c, 3.0), (d, 3.0 + (d - c) * 0.4, 'linear')), mtPile=0.8, mtKey=K((c, 0), (W(13, 16), 0), (W(13, 18), 1))), cy=760)
fxg(W(13, 17), 'sparkle', 0.8); fxg(W(13, 17) + 0.1, 'hush', 0.5)
e = T[14] - 0.06
scut(d, e, *KEYP, 270, 600, 110, 150, M(MINT, mtPress=3.4, mtPile=0.8, mtDw=0.8, mtKey=1, mtNo=K((d, 0), (W(13, 20), 0), (W(13, 23), 1, 'linear'))), cy=760)
fxg(W(13, 21), 'cut', 0.5); fxg(W(13, 25), 'riser', 0.6)
capt(13, [("NEXT TO THE *FORGE*,", 4), ("MY DWARVES", 2), ("BUILT A *MINT*.", 3), ("EVERY NIGHT,", 2), ("THEY STRIKE", 2), ("*NEW COINS*.", 2), ("AND THE !RED KEY!?", 4), ("IT FITS", 2), ("!NOTHING! DOWN HERE.", 3), ("IT OPENS", 2), ("SOMETHING *ELSE*.", 2)])

# ------------------------------------------------------------------ 14 · the rules: 1 new follower = +$100 · 100 shares = 1 skeleton
a, b = T[14] - 0.06, W(14, 6) - 0.06
ZM = (ZMT['zx'] - 0.2, ZMT['zy'], Z3 + 0.9)
dcut(a, K3((0, A(*ZM, 270, 640, 70), 70, None), (b - a, A(*ZM, 270, 640, 80), 80, 'sine')), M(MINT, ZMT, mtPress=K((a, 3.6), (b, 3.6 + (b - a), 'linear')), sys9=K((a, 0), (a + 0.4, 0.5, 'linear'), (a + 0.5, 1))), cy=760)
fxg(a + 0.05, 'ding', 0.7)
c = T[15] - 0.06
scut(b, c, *SKP[3], 270, 600, 52, 58, MINT, cy=760)
cards.append({'type': 'pill', 't0': round(b + 0.1, 2), 't1': round(c - 0.05, 2), 'y': 236, 'text': '100 SHARES = +1 SKELETON', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(b + 0.1, 'pop', 0.5)
capt(14, [("EVERY NEW FOLLOWER:", 3), ("*$100*.", 3), ("EVERY *100 SHARES*:", 3), ("A NEW !SKELETON!.", 3)])

# ------------------------------------------------------------------ 15 · "I own a café now. What do I change first? The most liked idea wins."
D = round(END(15) + 2.5, 2)
a = T[15] - 0.06
rcut(a, D, (4.6, 5.0, 1.3), (270, 640), 84, 74, st=dict(set9='cafe', sign11=1, c9=M(CAFEC, hero=dict(who='heroU', x=4.15, y=5.4, f=1, sit=1, e='smug', af='cup', pack=1), bro=dict(a=0))), life=MORN)
cards.append({'type': 'vote', 't0': round(W(15, 5) - 0.05, 2), 't1': round(END(15) - 0.15, 2), 'y': 300, 'l1': 'I OWN A CAF\u00c9 NOW', 'l2': '*WHAT DO I CHANGE FIRST?*', 'pill': 'MOST LIKED IDEA WINS'})
cards.append({'type': 'endcard', 't0': round(END(15) - 0.1, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 11', 'pill': 'FOLLOW FOR DAY 12'})
fxg(W(15, 5) - 0.05, 'impact', 0.5); fxg(END(15) - 0.1, 'impact', 0.6)
capt(15, [("I OWN", 2), ("A *CAFÉ* NOW.", 3), ("WHAT DO I", 3), ("*CHANGE* FIRST?", 2), ("THE MOST LIKED", 3), ("IDEA *WINS*.", 2)])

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
MUS = [[0, 'hook'], [S(2), 'build'], [S(4), 'hook'], [S(6), 'build'], [W(6, 10) - 0.1, 'silence'], [W(7, 5) - 0.05, 'hook'], [S(8), 'build'], [S(9), 'build'], [END(9) + 0.08, 'hook'],
       [S(12), 'sad'], [S(13), 'battle'], [W(13, 15) - 0.05, 'silence'], [S(14), 'hook'], [S(15), 'end']]
AMB = [[0, 'room'], [W(1, 8) - 0.06, 'city'], [W(1, 12) - 0.06, 'resto'], [S(2), 'dungeon'], [S(3), 'room'], [S(8), 'city'], [W(8, 12), 'resto'], [S(9), 'room'], [END(9) + 0.5, 'city'],
       [S(10), 'resto'], [S(12), 'room'], [T[13] - 0.06, 'dungeon'], [S(15), 'resto']]
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
CLOCK = holds([[0, '10:34 PM'], [D, '10:58 PM']])
txp = round(W(3, 4), 2); tbd = round(W(13, 8) + 0.4, 2)
ep = {
    'name': 'Infinite Dungeon · Day 11 · The silent partner', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': 0, 'to': D, 'day': 11, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 12, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 116], [txp, 116], [txp + 0.05, 144]], 'clock': CLOCK,
            'villagers': [[0, 20]], 'houses': [[0, 12], [tbd, 12], [tbd + 0.05, 13]], 'dragon': [[0, 89]], 'rules': [[0, 4]],
            'deltas': [{'t0': tbd + 0.05, 'text': '+1', 'color': '#ffd43b'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'groove', 'bpm': 92, 'key': 'D', 'gain': 0.35, 'duck': 0.67, 'sections': MUS}, 'amb': AMB, 'sfx': sorted(sfx), 'voice': VOICE},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in KS: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
