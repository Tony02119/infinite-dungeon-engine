"""Infinite Dungeon · Day 12 · "The Reopening" (9 Dec 2026), a short drama, about 2:20.
Votes of Day 11: Instagram @jacopo.dm12 (18 likes): "Day 2 of asking to make the egg of the dragon hatch,and then add a make zero the king of the spirits".
TikTok Andrizzz: "Make an interesting cup chandelier design and a new coffee station PLSSS!". 6 new followers on Instagram (24,034) and 3 on TikTok (2,358 on Day 9 -> 2,361): +$900, XP 144 -> 153. 5 shares (Day 11): skeletons 57 / 100.
Money (Tony): market $50,000 and the cafe $300,000 (Day 11), the chandelier and the coffee station $20,000: BALANCE $653,112.40 -> $654,012.40 -> $634,012.40.
Cold open: the café's night reopening under the cup chandelier; Preston spills coffee on the delivery boy, the ex laughs. "Funny thing is, he's standing in my café."
12 hours earlier: the two orders, +$600, the email to the manager signed ZERO HOLDINGS, the montage. Back to tonight: "The owner." The text under the table,
"Never heard of him." Preston is thrown out. The hidden clue: his phone lights up ZERO HOLDINGS and her eyes stop on it (0.5 s). That night the egg hatches, the baby dragon
sneezes fire on Kars, the dead heroes come back, "Kneel.", Zero is crowned king of the spirits. Her room: "ZERO HOLDINGS LLC owner", 1 result. Vote: name the dragon; should she find out?
Voice: 24 ElevenLabs takes (Adam + Preston, the ex, the manager), aligned in episodes/dungeon12/voice/words.json (provisional estimated times until the MP3s arrive).
python3 -I tools/make_dungeon12.py  ->  episodes/dungeon12/episode.json
"""
import json, math, os, sys
def M(*ds, **kw):
    o = {}
    for d_ in ds: o.update(d_)
    o.update(kw); return o

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'dungeon12'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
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


# ================================================================== Day 12 · The Reopening (a short drama)
GAP = {1: 1.0, 2: 0.95, 3: 2.1, 4: 0.35, 5: 0.4, 6: 0.5, 7: 0.25, 8: 0.6, 9: 5.4, 10: 0.25, 11: 0.55, 12: 0.3, 13: 0.2, 14: 3.0, 15: 0.3, 16: 0.25, 17: 5.4,
       18: 1.3, 19: 1.7, 20: 1.9, 21: 0.6, 22: 2.4, 23: 1.9}
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
T = {1: 1.45}
for k in range(2, 25): T[k] = round(T[k - 1] + LEN[k - 1] + GAP[k - 1], 2)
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
import math

# ------------------------------------------------------------------ Day 12 helpers: the 5 % zoom, speakers, freeze frames
import re as _re
Z5 = 1.05
_rcut, _scut = rcut, scut
def rcut(t0, t1, P, s, z0, z1=None, *a, **kw):                                      # close-ups: the face above the captions
    if z0 >= 110 and 'sms12' not in str(kw.get('st', '')): s = (s[0], s[1] - 80)
    return _rcut(t0, t1, P, s, z0 * Z5, (z1 or z0) * Z5, *a, **kw)
def scut(t0, t1, X, Y, Z, sx, sy, z0, z1, *a, **kw): return _scut(t0, t1, X, Y, Z, sx, sy, z0 * Z5, z1 * Z5, *a, **kw)
def rtrack(t0, keys, st=None, life=''):                                                # a camera that follows a path: keys = [(t, (X, Y, Z), (sx, sy), z)]
    ks = []
    for i, (t, P, sc, z) in enumerate(keys):
        z5 = z * Z5; sc = (sc[0], sc[1] - 80) if z >= 110 else sc; c_ = RCAM(P[0], P[1], sc[0], sc[1], z5)
        ks.append([round(t - t0, 3), c_[0], c_[1], round(z5, 2)] + (['sine'] if i else []))
    S = M(dict(real9=1, icz9=keys[0][1][2]), LIFE, dict(lifeT9=life) if life else {}, st or {})
    cut(t0, ks, noHud=True, drift=0, push=0, cy=760, set=S)
_capt = capt
SPK = {'P': ('#ff9b6a', 'PRESTON'), 'E': ('#ff9ad5', 'THE EX'), 'M': ('#8cff9a', 'THE MANAGER'), 'H': ('#ffffff', None), 'ME': ('#ffffff', 'ME'), 'Z': ('#c9a6ff', 'ZERO')}
def capt(k, groups, who='H'):
    fix = lambda x: _re.sub(r'([*!])([^*!]+?)\1', lambda m: ' '.join(m.group(1) + w + m.group(1) for w in m.group(2).split()), x)
    n0 = len(caps); _capt(k, [(fix(t), n) for t, n in groups]); col, tag = SPK[who]
    for c in caps[n0:]:
        c['col'] = col
        if tag: c['who'] = tag
def freeze(t0, t1, P, s, z, st, name, sub, col, side='left', y=330, life=None):   # a freeze frame with the character's card
    S = M(st, dict(tfz=round(t0, 2), fz12=K((t0, 0), (t0 + 0.12, 1))))
    rcut(t0, t1, P, s, z, z * 1.02, st=S, life=life, drift=0)
    cards.append({'type': 'intro', 't0': round(t0 + 0.05, 2), 't1': round(t1, 2), 'y': y, 'name': name, 'sub': sub, 'col': col, 'side': side})
    fxg(t0, 'impact', 0.55); fxg(t0 + 0.05, 'whoosh', 0.4)

# ------------------------------------------------------------------ Day 12 states and places
# the money (Tony, 9 Dec): Day 11 ended at $1,003,112.40 before the investments; market $50,000, the cafe $300,000 -> $653,112.40.
# Day 12: +$900 (6 Instagram + 3 TikTok followers) -> $654,012.40; the chandelier and the coffee station cost $20,000 -> $634,012.40.
BAL0, BAL1, BAL2 = 653112.4, 654012.4, 634012.4
LIFE.update(bal9=BAL2, rew9=3700, balL9='BALANCE')
NIGHT = dict(set9='cafe', night12=1, sign11=1, ch12=1, chL12=1, cs12=1, ban12=1, steam11=1)
HERO = dict(who='hero', bag=1)                                                        # the hero comes straight from a delivery: red hoodie, the FOOD bag
PR0 = (4.55, 3.15); HR0 = (5.6, 3.35); EXS = (5.25, 2.2); MG0 = (1.3, 2.6); MG1 = (3.75, 4.05)
CROWD = dict(c1=dict(who='dinA', x=6.35, y=2.4, f=1, sit=1, e='smile', af='cup'), c2=dict(who='dinB', x=7.65, y=2.4, f=-1, sit=1, e='smile'),
             c3=dict(who='dinC', x=4.15, y=5.4, f=1, sit=1, e='smile', af='phone'), c4=dict(who='dinD', x=5.45, y=5.4, f=-1, sit=1, e='smile', af='cup'),
             c5=dict(who='bro', x=6.75, y=5.8, f=1, sit=1, e='smile'), c6=dict(who='dinA', x=8.05, y=5.8, f=-1, sit=1, e='smile', af='cup'))
def cast(**over):                                                                     # the reopening night: Preston, the ex, the hero, the manager, the crowd
    c = dict(CROWD, pres=dict(who='bf', x=PR0[0], y=PR0[1], f=1, e='smug', af='cup'), ex=dict(who='ex', x=EXS[0], y=EXS[1], f=-1, sit=1, e='smile'),
             hero=dict(HERO, x=HR0[0], y=HR0[1], f=-1, e='neutral', stain=1), mgr=dict(who='barista', x=MG0[0], y=MG0[1], f=1, e='smile'))
    for k, v in over.items(): c[k] = dict(c.get(k, {}), **v) if isinstance(v, dict) else v
    return c
TONIGHT = 'TONIGHT · 9:40 PM'; MORN12 = 'THIS MORNING · 9:00 AM'; DAYC = 'TODAY · 2:00 PM'; NIGHT12 = 'THAT NIGHT · 11:58 PM'
PCOL, ECOL, MCOL = '#ff9b6a', '#ff9ad5', '#8cff9a'
HZF = round(-39.18 - 9.4, 2); EGG = [-45.9, -1.6, HZF]
HEARTS = M(BASE10, FG1, ZERO, SH, fgB=1, fgDw=0, fgFire=0.6, mtB=1, mtDw=1, mtFire=1, zx=-47.6, zy=-0.9, zz=HZF, zf=1)
EGV = (-46.2, -1.4, HZF + 1.0)                                                         # the egg, close
RING = (-47.0, -2.4, HZF + 1.2)                                                        # the chamber: the Heart, the egg, Zero, the spirits
ZC = (-47.4, -0.9, HZF + 1.1)                                                          # Zero, close

# ------------------------------------------------------------------ 1 · cold open: the coffee, in slow motion
cards.append({'type': 'pill', 't0': -0.4, 't1': 1.4, 'y': 132, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 12', 'border': '#ffd43b', 'color': '#ffd43b'})
SA = [PR0[0] + 0.35, PR0[1], 1.08]; SB = [HR0[0] - 0.24, HR0[1] + 0.14, 0.92]
a, b = 0.0, W(1, 1) - 0.06; tp = 0.3; tl = 1.0                                         # the cup tips, the coffee arcs in slow motion and lands on him, then "Oops."
rcut(a, b, (5.05, 3.25, 1.3), (270, 600), 158, 176, st=M(NIGHT, c9=cast(), spillA=SA, spillB=SB, spill12=K((a, 0), (tp, 0), (tp + 1.2, 1, 'linear')),
     c9_pres=K((a, {'pour': 0}), (tp, {'pour': 0}), (tp + 0.35, {'pour': 1})), c9_hero=K((a, {'stain': 0, 'e': 'neutral'}), (tl - 0.03, {'stain': 0, 'e': 'neutral'}), (tl + 0.2, {'stain': 1, 'e': 'shock'})),
     mood12=K((a, 0), (tl, 0), (tl + 0.6, 0.8))), life=TONIGHT, shakes=[[round(tl - a, 2), 0.05]])
fxg(tp, 'whoosh', 0.6); fxg(tl, 'impact', 0.75); fxg(tl + 0.05, 'pop', 0.4)
c = T[2] - 0.06
rcut(b, c, (PR0[0], PR0[1], 1.6), (270, 560), 165, 180, st=M(NIGHT, c9=cast(pres=dict(e='smug', talk=1, af='cup', pour=1)), mood12=0.8), life=TONIGHT)
capt(1, [("OOPS.", 1), ("DELIVERY BOYS", 2), ("DON'T DRINK HERE.", 3)], 'P')
freeze(c - (GAP[1] - 0.06), c, (PR0[0], PR0[1], 1.6), (270, 560), 180, M(NIGHT, c9=cast(pres=dict(e='smug', af='cup', pour=1)), mood12=0.8), 'PRESTON', 'HER NEW BOYFRIEND. RICH. LOUD.', PCOL, 'right')
# 2 · the ex laughs
a, b = T[2] - 0.06, T[3] - 0.06
rcut(a, END(2) + 0.04, (EXS[0], EXS[1], 1.2), (270, 600), 160, 172, st=M(NIGHT, c9=cast(ex=dict(e='laugh', talk=1)), mood12=0.8), life=TONIGHT)
capt(2, [("BABE, STOP.", 2), ("HE'LL CRY.", 2)], 'E')
freeze(END(2) + 0.04, b, (EXS[0], EXS[1], 1.2), (270, 600), 172, M(NIGHT, c9=cast(ex=dict(e='laugh')), mood12=0.8), 'THE EX', 'LEFT ME FOR A RICHER GUY.', ECOL, 'left')
# 3 · him: calm, stained, a small smile
a = T[3] - 0.06; b = END(3) + 0.05
rcut(a, b, (HR0[0], HR0[1], 1.7), (270, 560), 170, 190, st=M(NIGHT, c9=cast(hero=dict(e='neutral')), mood12=K((a, 0.8), (W(3, 4), 0.8), (W(3, 4) + 0.6, 0.3)),
     c9_hero=K((a, {'e': 'neutral', 'glint': 0}), (W(3, 4) - 0.05, {'e': 'smug', 'glint': 1}))), life=TONIGHT)
fxg(W(3, 4), 'sparkle', 0.5)
capt(3, [("FUNNY THING IS...", 3), ("HE'S STANDING", 2), ("IN MY *CAFÉ*.", 3)], 'H')
c = b + 1.0
freeze(b, c, (HR0[0], HR0[1], 1.7), (270, 560), 190, M(NIGHT, c9=cast(hero=dict(e='smug')), mood12=0.3), 'ME', 'THE DELIVERY BOY. I OWN THIS PLACE.', '#ffd43b', 'right')
# the rewind: 12 HOURS EARLIER
d = T[4] - 0.06
rcut(c, d, (5.0, 4.0, 1.2), (270, 560), 60, 52, st=M(NIGHT, c9=cast(), gray9=K((c, 0), (c + 0.2, 1)), glitch9=K((c, 0.6), (c + 0.3, 0.2), (d, 0.6))), life=TONIGHT, drift=0)
cards.append({'type': 'pill', 't0': round(c + 0.1, 2), 't1': round(d, 2), 'y': 420, 'text': '12 HOURS EARLIER', 'border': '#ffffff', 'color': '#ffffff'})
fxg(c, 'rewind', 0.8); flash(d - 0.02, 0.5)

# ------------------------------------------------------------------ 4-6 · this morning: two orders, +$600
ROOM = dict(set9='room', day9=1, monitor9=0)
a, b = T[4] - 0.06, W(4, 7) - 0.06
rcut(a, b, (1.9, 1.3, 1.25), (270, 640), 150, 165, st=M(ROOM, bal9=BAL0, c9={'hero': dict(who='hero', x=1.9, y=1.3, f=1, sit=1, af='phone', e='smile', phoneGlow=1)}), life=MORN12)
c = T[5] - 0.06
rcut(b, c, (4.4, 3.0, 1.5), (270, 560), 58, 64, st=M(NIGHT, night12=0, bal9=BAL0, c9=dict(barista=dict(who='barista', x=MG0[0], y=MG0[1], f=1, e='smile')), ch12=0, chL12=0, cs12=0, ban12=0,
     dgLab=[bub((5.0, 2.75, 2.6), 'A CUP CHANDELIER?', W(4, 11) - 0.05, c + 0.1, dx=0, dy=-10, size=20, bg='#ffffff', col='#1a1c24'), bub((2.4, 1.8, 2.2), 'NEW COFFEE STATION?', W(4, 18) - 0.05, c + 0.1, dx=0, dy=-10, size=20, bg='#ffffff', col='#1a1c24')]), life=MORN12)
cards.append({'type': 'comment', 't0': round(W(4, 7) - 0.05, 2), 't1': round(T[5] - 0.15, 2), 'y': 236, 'user': 'Andrizzz', 'plat': 'TIKTOK', 'noAt': 1, 'text': 'Make an interesting cup chandelier design and a new coffee station PLSSS!'})
fxg(W(4, 7) - 0.05, 'pop', 0.6); fxg(W(4, 11) - 0.05, 'pop', 0.5); fxg(W(4, 18) - 0.05, 'pop', 0.5)
capt(4, [("THIS MORNING,", 2), ("YOU GAVE ME", 3), ("TWO *ORDERS*.", 2), ("*ANDRI* ON TIKTOK:", 3), ("A CHANDELIER", 2), ("MADE OF *CUPS*...", 3), ("AND A BRAND-NEW", 4), ("*COFFEE STATION*.", 2)])
a, b = T[5] - 0.06, W(5, 11) - 0.06
scut(a, b, *EGV, 270, 600, 80, 92, M(HEARTS, egGlow=1, egHalo=0.8, egCrack=0.7, egWob=0.3), cy=760)
cards.append({'type': 'comment', 't0': round(T[5] - 0.05, 2), 't1': round(T[6] - 0.15, 2), 'y': 236, 'user': 'jacopo.dm12', 'plat': 'INSTAGRAM', 'likes': 18,
              'text': 'Day 2 of asking to make the egg of the dragon hatch,and then add a make zero the king of the spirits'})
fxg(T[5] - 0.05, 'pop', 0.6)
c = T[6] - 0.06
scut(b, c, *ZC, 270, 600, 110, 124, M(HEARTS, egGlow=1, egCrack=0.7, zlook=0, zcast=K((b, 0), (W(5, 16), 0), (W(5, 17) + 0.3, 1))), cy=760)
fxg(W(5, 17), 'sparkle', 0.6)
capt(5, [("AND *JACOPO*", 2), ("ON INSTAGRAM,", 2), ("*18* LIKES,", 2), ("SECOND DAY IN A ROW:", 5), ("!HATCH! THE !EGG!...", 3), ("AND MAKE ZERO", 3), ("*KING* OF THE *SPIRITS*.", 4)])
a, b = T[6] - 0.06, T[7] - 0.06; td = W(6, 5)
rcut(a, b, (1.9, 1.3, 1.25), (270, 700), 220, 240, st=M(ROOM, c9={'hero': dict(who='hero', x=1.9, y=1.3, f=1, sit=1, af='phone', e='smug', phoneGlow=1)},
     bank9=K((a, 0.3), (td - 0.1, 0.45), (td + 0.35, 1)), rew9=K((a, 2800), (td + 0.2, 2800), (W(6, 7) + 0.4, 3700)), bkLbl='BALANCE', bkBal0='$653,112.40', bkBal1='$654,012.40', bkDep='+$900.00', bkDepL='9 NEW FOLLOWERS \u00b7 FOLLOWER REWARDS',
     bal9=K((a, BAL0), (td + 0.3, BAL0), (td + 0.35, BAL1))), life=None)
cards.append({'type': 'pill', 't0': round(W(6, 3) - 0.05, 2), 't1': round(td - 0.1, 2), 'y': 110, 'text': '+6 INSTAGRAM \u00b7 +3 TIKTOK \u00b7 +9 XP', 'border': '#8cff9a', 'color': '#8cff9a'})
cards.append({'type': 'pill', 't0': round(W(6, 8) - 0.05, 2), 't1': round(b - 0.05, 2), 'y': 110, 'text': '5 SHARES · 57 / 100 TO THE NEXT SKELETON', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(td, 'ding', 0.8); fxg(td + 0.2, 'coins', 0.8)
capt(6, [("*9* OF YOU", 3), ("FOLLOWED ME.", 2), ("*$900*.", 3), ("LET'S SPEND IT", 3), ("*WELL*.", 1)])

# ------------------------------------------------------------------ 7-9 · the orders, signed ZERO HOLDINGS; the manager reads them
a, b = T[7] - 0.06, T[8] - 0.06                                                        # the orders, typed on the phone
rcut(a, b, (1.9, 1.3, 1.25), (270, 700), 230, 246, st=M(ROOM, bal9=BAL1, c9={'hero': dict(who='hero', x=1.9, y=1.3, f=1, sit=1, af='phone', e='neutral', phoneGlow=1)},
     mail12=K((a, 0), (a + 0.35, 1)), mailT12=K((a, 0), (W(7, 0), 0), (END(7), 0.62, 'linear'))), life=MORN12)
fxg(a + 0.05, 'whoosh', 0.4)
c = T[9] - 0.06; ts = round(W(8, 8) - 0.05, 2)                                         # "and one rule": his face, then SEND on "the owner"
rcut(b, c, (1.9, 1.3, 1.25), (270, 600), 176, 192, st=M(ROOM, bal9=BAL1, c9={'hero': dict(who='hero', x=1.9, y=1.3, f=1, sit=1, af='phone', e='smug', phoneGlow=1)},
     c9_hero=K((b, {'glint': 0}), (W(8, 7) - 0.03, {'glint': 0}), (W(8, 7), {'glint': 1}))), life=MORN12)
cards.append({'type': 'pill', 't0': ts, 't1': round(c - 0.05, 2), 'y': 150, 'text': 'SENT \u00b7 FROM ZERO HOLDINGS LLC', 'border': '#8cff9a', 'color': '#8cff9a'})
fxg(W(8, 7), 'sparkle', 0.5); fxg(ts, 'click', 0.8); fxg(ts + 0.1, 'whoosh', 0.5); fxg(ts + 0.3, 'notif', 0.6)
capt(7, [("CLOSE THE *CAFÉ* TODAY.", 4), ("HANG A *CHANDELIER*", 3), ("MADE OF CUPS.", 3), ("INSTALL A NEW", 3), ("*COFFEE STATION*.", 2), ("!REOPEN TONIGHT!.", 2)])
capt(8, [("AND *ONE RULE*:", 3), ("TREAT EVERY CUSTOMER", 3), ("LIKE HE'S", 2), ("*THE OWNER*.", 2)])
a, b = T[9] - 0.06, END(9) + 0.05
rcut(a, b, (1.4, 2.7, 1.5), (270, 600), 150, 160, st=M(NIGHT, night12=0, bal9=BAL1, ch12=0, chL12=0, cs12=0, ban12=0, c9=dict(mgr=dict(who='barista', x=1.4, y=2.7, f=1, e='shock', af='phone', phoneGlow=1))), life=MORN12)
capt(9, [("WHO *IS*", 2), ("THIS GUY?", 2)], 'M')
c = b + 0.9
freeze(b, c, (1.4, 2.7, 1.5), (270, 600), 160, M(NIGHT, night12=0, bal9=BAL1, ch12=0, chL12=0, cs12=0, ban12=0, c9=dict(mgr=dict(who='barista', x=1.4, y=2.7, f=1, e='shock', af='phone'))), 'THE MANAGER', 'HAS NEVER MET HER BOSS.', MCOL, 'right')
# the montage: the chandelier goes up, the copper station, the banner; the city sign
d = c + 2.3
WORK = dict(w1=dict(who='dinB', x=5.75, y=2.3, f=-1, e='smile', af='up'), w2=dict(who='dinD', x=4.35, y=3.35, f=1, e='smile', af='up'), mgr=dict(who='barista', x=3.6, y=2.4, f=1, e='smile', af='point'))
tpay = round(c + 0.5, 2)
rcut(c, d, (5.0, 2.9, 2.6), (270, 520), 72, 84, st=M(NIGHT, night12=0, bal9=K((c, BAL1), (tpay, BAL1), (tpay + 0.6, BAL2, 'out')), c9=WORK, ch12=K((c, 0), (d - 0.3, 1, 'linear')), chL12=K((c, 0), (d - 0.5, 0), (d - 0.1, 1)), cs12=K((c, 0), (c + 0.8, 0), (c + 1.6, 1)), ban12=K((c, 0), (c + 1.4, 0), (c + 1.9, 1))), life=DAYC)
cards.append({'type': 'pill', 't0': tpay, 't1': round(d - 0.1, 2), 'y': 150, 'text': '-$20,000 \u00b7 CUP CHANDELIER + COFFEE STATION', 'border': '#ff6b6b', 'color': '#ff6b6b'})
fxg(tpay, 'coins', 0.7)
for i in range(5): fxg(c + 0.1 + i * 0.42, 'click', 0.35)
fxg(d - 0.4, 'sparkle', 0.8)
e = T[10] - 0.06 - 1.0
rcut(d, e, (46.4, 53.5, 1.6), (270, 560), 50, 56, st=dict(set9='city', cafeSign11='reopen'), life=DAYC)
fxg(d + 0.05, 'whoosh', 0.5); fxg(d + 0.3, 'pop', 0.6)
f = T[10] - 0.06
rcut(e, f, (5.0, 4.0, 1.2), (270, 560), 52, 58, st=M(NIGHT, c9=cast(), glitch9=K((e, 0.5), (e + 0.3, 0)), mood12=0.8), life=TONIGHT, drift=0)
cards.append({'type': 'pill', 't0': round(e + 0.05, 2), 't1': round(f, 2), 'y': 420, 'text': 'BACK TO TONIGHT', 'border': '#ffffff', 'color': '#ffffff'})
fxg(e, 'rewind', 0.6)

# ------------------------------------------------------------------ 10-14 · tonight: "Who let you in?" "The owner."
a, b = T[10] - 0.06, T[11] - 0.06
rcut(a, b, (5.1, 3.2, 1.3), (270, 600), 118, 126, st=M(NIGHT, c9=cast(pres=dict(e='angry', talk=1, af='point')), mood12=0.8), life=TONIGHT)
capt(10, [("SERIOUSLY.", 1), ("WHO LET YOU IN?", 4)], 'P')
a, b = T[11] - 0.06, T[12] - 0.06
rcut(a, b, (HR0[0], HR0[1], 1.7), (270, 560), 190, 205, st=M(NIGHT, c9=cast(hero=dict(e='smug')), mood12=0.5), life=TONIGHT)
capt(11, [("*THE OWNER*.", 2)], 'ME')
fxg(END(11) + 0.1, 'hush', 0.4)
a, b = T[12] - 0.06, T[13] - 0.06
rcut(a, b, (4.9, 2.7, 1.5), (270, 600), 140, 150, st=M(NIGHT, c9=cast(pres=dict(e='laugh', talk=1, af='point'), ex=dict(e='laugh')), mood12=0.8), life=TONIGHT)
capt(12, [("THE OWNER?", 2), ("I *KNOW* THE OWNER.", 4), ("ONE CALL", 2), ("AND YOU'RE !OUT!.", 3)], 'P')
a, b = T[13] - 0.06, T[14] - 0.06
rcut(a, b, (4.6, 3.6, 1.2), (270, 600), 92, 98, st=M(NIGHT, c9=cast(mgr=dict(x=MG1[0], y=MG1[1], f=1, e='neutral', walk=1)), c9_mgr=K((a, {'x': 2.6, 'y': 3.8, 'walk': 1}), (a + 0.9, {'x': MG1[0], 'y': MG1[1], 'walk': 0})), mood12=0.8), life=TONIGHT)
capt(13, [("IS THERE", 2), ("A PROBLEM?", 2)], 'M')
a, b = T[14] - 0.06, END(14) + 0.1
rcut(a, b, (PR0[0], PR0[1], 1.6), (270, 560), 170, 182, st=M(NIGHT, c9=cast(pres=dict(e='smug', talk=1, af='point'), mgr=dict(x=MG1[0], y=MG1[1], f=1)), mood12=0.8), life=TONIGHT)
capt(14, [("TELL YOUR BOSS", 3), ("*PRESTON* SAYS HI.", 3)], 'P')
# the text, under the table
c = T[15] - 0.06; tr = b + 0.5; tt0 = b + 1.1; tt1 = c - 0.65; tsd = c - 0.45
rcut(b, c, (HR0[0], HR0[1], 1.3), (270, 640), 160, 172, st=M(NIGHT, c9=cast(hero=dict(e='smug', af='phone', phoneGlow=1), mgr=dict(x=MG1[0], y=MG1[1], f=1, af='phone', phoneGlow=1)), mood12=0.6,
     sms12=K((b, 0), (tr, 0), (tr + 0.3, 1)), smsIn12=K((tr, 0), (tr + 0.25, 1)), smsT12=K((tt0, 0), (tt1, 1, 'linear')), smsSend12=K((tsd, 0), (tsd + 0.2, 1))), life=TONIGHT)
fxg(tr, 'notif', 0.8); fxg(tt0, 'tick', 0.3); fxg(tsd, 'click', 0.7)
# ------------------------------------------------------------------ 15-18 · "Please leave." "Do you know who I am?" "No. Neither does the owner."
a, b = T[15] - 0.06, W(15, 8) - 0.06
rcut(a, b, (MG1[0], MG1[1], 1.5), (270, 600), 150, 160, st=M(NIGHT, c9=cast(mgr=dict(x=MG1[0], y=MG1[1], f=1, e='neutral', af='phone', phoneGlow=1, talk=1))), life=TONIGHT)
c = T[16] - 0.06; tq = W(15, 8)
crowd_turn = {f'c9_{n}': K((b, {'f': CROWD[n]['f'], 'e': 'smile', 'look': 0}), (tq + 0.05 * j, {'f': CROWD[n]['f'], 'e': 'smile', 'look': 0}), (tq + 0.05 * j + 0.04, {'f': -1 if CROWD[n]['x'] > PR0[0] else 1, 'e': 'shock', 'look': 1})) for j, n in enumerate(CROWD)}
rcut(b, c, (5.0, 3.7, 1.1), (270, 560), 84, 96, st=M(NIGHT, c9=cast(mgr=dict(x=MG1[0], y=MG1[1], f=1, talk=1), pres=dict(e='shock')), spot12=[PR0[0], PR0[1], 1.0], spotA12=K((b, 0), (tq, 0), (tq + 0.5, 1)), mood12=K((b, 0.8), (W(15, 15), 0.8), (END(15), 0.2)),
     dgLab=[bub((CROWD[n]['x'], CROWD[n]['y'], 1.75), '!', round(tq + 0.05 * j, 2), c + 0.1, dx=0, dy=-20, size=20, bg='#ffffff', col='#c8283c') for j, n in enumerate(CROWD)], **crowd_turn), life=TONIGHT)
fxg(tq, 'hush', 0.7)
capt(15, [("THE OWNER HAS", 3), ("!NEVER HEARD! OF YOU,", 4), ("SIR.", 1), ("AND YOU JUST BROKE", 4), ("HIS *ONLY RULE*.", 3), ("PLEASE *LEAVE*.", 2)], 'M')
a, b = T[16] - 0.06, T[17] - 0.06
rcut(a, b, (PR0[0], PR0[1], 1.6), (270, 560), 180, 196, st=M(NIGHT, c9=cast(pres=dict(e='angry', talk=1, af='point')), spot12=[PR0[0], PR0[1], 1.0], spotA12=1), life=TONIGHT, shakes=[[0.3, 0.04]])
capt(16, [("DO YOU KNOW", 3), ("!WHO I AM?!", 3)], 'P')
a, b = T[17] - 0.06, END(17) + 0.1
rcut(a, b, (MG1[0], MG1[1], 1.5), (270, 600), 160, 168, st=M(NIGHT, c9=cast(mgr=dict(x=MG1[0], y=MG1[1], f=1, e='smile', talk=1)), spotA12=0), life=TONIGHT)
capt(17, [("*NO*.", 1), ("NEITHER DOES", 2), ("*THE OWNER*.", 2)], 'M')
# Preston storms out (Tony, 10 Dec: redone). He turns on his heel, then stomps between the tables to the door, the camera on his heels;
# the whole room turns to watch him, two customers film him, the manager smiles. The bell over the door, the slam. Then the ex, frozen, and the hidden clue.
c = T[18] - 0.06; tA = b; tB = round(b + 0.5, 2)
PATH = [PR0, (4.35, 4.45), (3.45, 5.15), (3.5, 7.25), (4.45, 7.85), (4.5, 8.55)]
SPD = 2.4; tw = [tB]
for p0, p1 in zip(PATH, PATH[1:]): tw.append(round(tw[-1] + math.hypot(p1[0] - p0[0], p1[1] - p0[1]) / SPD, 2))
tDoor = round(tw[4] + (8.0 - 7.85) / 0.7 * (tw[5] - tw[4]), 2); tOut = tw[5]
pk = [(tA, {'x': PR0[0], 'y': PR0[1], 'f': 1, 'walk': 0, 'e': 'angry'}), (tA + 0.2, {'x': PR0[0], 'y': PR0[1], 'f': 1, 'walk': 0, 'e': 'angry'}),
      (tA + 0.23, {'x': PR0[0], 'y': PR0[1], 'f': -1, 'walk': 0, 'e': 'angry'}), (tB, {'x': PR0[0], 'y': PR0[1], 'f': -1, 'walk': 1, 'e': 'angry'})]
for (px, py), tt in zip(PATH[1:], tw[1:]): pk.append((tt, {'x': px, 'y': py, 'f': -1, 'walk': 1, 'e': 'angry'}, 'linear'))
WATCH = {n: dict(CROWD[n], f=-1, look=1, e=('laugh' if n in ('c2', 'c5') else 'smile')) for n in CROWD}
WATCH['c4'].update(af='phone', phoneGlow=1); WATCH['c6'].update(af='phone', phoneGlow=1)
turn = {f'c9_{n}': K((tB, {'f': CROWD[n]['f'], 'look': 0}), (tB + 0.25 + 0.07 * j, {'f': CROWD[n]['f'], 'look': 0}), (tB + 0.28 + 0.07 * j, {'f': -1, 'look': 1})) for j, n in enumerate(CROWD)}
X1 = dict(NIGHT, c9=cast(pres=dict(e='angry', af=None), mgr=dict(x=MG1[0], y=MG1[1], f=1, e='smile'), ex=dict(e='shock')), c9_pres=K(*pk), mood12=0.25)
rcut(tA, tB, (PR0[0], PR0[1], 1.4), (270, 600), 150, 158, st=dict(X1, dgLab=[bub((PR0[0], PR0[1], 1.95), 'UGH!', tA + 0.15, tB, dx=-30, dy=-24, size=24, bg='#ffffff', col='#c8283c', rot=-6)]), life=TONIGHT)
X2 = dict(X1, c9=cast(pres=dict(e='angry', af=None), mgr=dict(x=MG1[0], y=MG1[1], f=1, e='smile'), ex=dict(e='shock'), **WATCH), **turn)
ZT = [124, 120, 116, 112, 110, 110]                                                    # the camera on his heels: on him at every turn of the path
rtrack(tB, [(tB, (PR0[0], PR0[1], 1.1), (270, 560), ZT[0])] + [(tt, (px, py, 1.1), (270, 560), z) for (px, py), tt, z in zip(PATH[1:5], tw[1:5], ZT[1:5])]
       + [(tOut, (4.47, 8.0, 1.1), (270, 560), ZT[5])], st=X2, life=TONIGHT)
fxg(tA + 0.15, 'whoosh', 0.5)
for k in range(int((tw[4] - tB) / 0.21)): fxg(tB + 0.05 + k * 0.21, 'click', 0.18)             # his heels on the floor
fxg(tDoor, 'bell', 0.45); fxg(tOut, 'clash', 0.4); fxg(tOut + 0.02, 'impact', 0.45)                  # the bell over the door, then the slam on the cut
t2 = tOut; tg = round(t2 + 0.55, 2)
rcut(t2, c, (5.4, 2.8, 1.3), (270, 600), 120, 132, st=M(NIGHT, c9=cast(pres=dict(a=0), ex=dict(e='shock', f=1, look=1), hero=dict(e='smug', af='cup'), mgr=dict(x=MG1[0], y=MG1[1], f=1, e='smile'), **WATCH),
     c9_ex=K((t2, {'e': 'shock', 'look': 0}), (tg - 0.03, {'e': 'shock', 'look': 0}), (tg, {'e': 'shock', 'look': 1}), (tg + 0.5, {'e': 'shock', 'look': 1}), (tg + 0.53, {'e': 'shock', 'look': 0})),
     dgLab=[bub((HR0[0] - 0.2, HR0[1] + 0.3, 0.95), 'ZERO HOLDINGS', tg - 0.05, tg + 0.55, dx=0, dy=-8, size=14, bg='#1a3a8a', col='#ffffff')]), life=TONIGHT)
fxg(tg - 0.05, 'notif', 0.4)
a, b = T[18] - 0.06, T[19] - 0.06
rcut(a, b, (5.45, 3.15, 1.9), (270, 600), 132, 104, st=M(NIGHT, c9=cast(pres=dict(a=0), hero=dict(e='wink', af='cup', glint=1), ex=dict(e='shock', look=1), mgr=dict(x=MG1[0], y=MG1[1], f=1, e='smile'))), life=TONIGHT)
fxg(T[18], 'sparkle', 0.7)
capt(18, [("NICE *CHANDELIER*.", 2)], 'ME')

# ------------------------------------------------------------------ 19-22 · that night: the egg hatches, the spirits, "Kneel."
SITB = {'x': 1.9, 'y': 1.3, 'z': 0.0, 'sit': 1, 'lie': 0}; LIEB = {'x': 0.85, 'y': 1.95, 'z': 0.58, 'sit': 0, 'lie': 1}
a, b = T[19] - 0.06, W(19, 5) - 0.06
rcut(a, b, (1.25, 1.35, 0.9), (270, 520), 118, 128, st=dict(set9='room', monitor9=1, c9={'hero': dict(who='hero', x=1.9, y=1.3, f=1, sit=1, af='headset', ab='headset', e='smile', noShadow=1)},
     c9_hero=K((a, M(SITB, vr=1)), (a + 0.15, M(SITB, vr=1)), (a + 0.5, M(SITB, vr=0)), (a + 0.6, M(SITB, vr=0)), (a + 1.15, M(LIEB, vr=0))), blanket9=K((a, 0), (a + 1.0, 0), (a + 1.25, 1))), life=NIGHT12)
fxg(a + 0.6, 'click', 0.6); fxg(b - 0.3, 'riser', 0.5)
c = T[20] - 0.06; th = round(END(19) + 0.5, 2)                                         # the burst
HB = K((b, 0), (W(19, 9), 0.1), (th - 0.1, 0.45, 'linear'), (th + 0.12, 0.55), (c - 0.2, 0.9, 'out'))
scut(b, c, *EGV, 270, 600, 84, 104, M(HEARTS, egGlow=1, egHalo=0.8, egCrack=K((b, 0.6), (th, 1)), egWob=K((b, 0.3), (th, 1)), egA=K((b, 1), (th, 1), (th + 0.05, 0)), htB=HB, htT=K((b, 0), (th, 0), (th + 2.4, 1.2, 'out')),
     kFly=K((b, 0), (th - 0.1, 0), (th, 1)), ky=EGG[1], kf=-1, kz=K((b, EGG[2] + 1.55), (th, EGG[2] + 1.55), (th + 0.8, EGG[2] + 2.8, 'out')), kx=K((b, EGG[0]), (th + 0.8, EGG[0] + 0.9, 'out')), bdLook=K((b, 0), (c - 0.6, 0), (c - 0.2, 1))), cy=760, shakes=[[round(th - b, 2), 7]])
flash(th, 0.9); fxg(W(19, 10), 'riser', 0.6); fxg(th, 'boom', 0.9); fxg(th + 0.1, 'impact', 0.6); fxg(th + 0.6, 'sparkle', 0.6)
cards.append({'type': 'label', 't0': round(th + 0.6, 2), 't1': round(c, 2), 'y': 150, 'text': 'THE DRAGON KING · REBORN', 'sub': 'IDEA BY @JACOPO.DM12', 'color': '#ffd43b'}) if False else None
capt(19, [("THAT NIGHT,", 2), ("I *LOGGED IN*.", 3), ("AND THE *EGG*...", 3), ("WAS ALREADY", 2), ("!CRACKING!.", 1)])
a, b = T[20] - 0.06, T[21] - 0.06; tz = round(END(20) + 0.3, 2)
POST = dict(egA=0, htB=1, htT=3.5, egGlow=1)
scut(a, b, *EGV, 270, 600, 104, 116, M(HEARTS, POST, bdLook=1, bdF=K((a, -1), (tz - 0.05, -1), (tz, 1)), kf=-1, kFly=K((a, 1), (tz - 0.3, 1), (tz, 0)), kx=K((a, EGG[0] + 0.9), (tz, EGG[0] + 0.95)), ky=EGG[1], kz=K((a, EGG[2] + 2.8), (tz, EGG[2] + 0.9, 'out')),
     bdSneeze=K((a, 0), (tz + 0.2, 0), (tz + 0.35, 0.8), (tz + 1.0, 0)), kBurn=K((a, 0), (tz + 0.4, 0), (tz + 0.6, 1)),
     dgLab=[lab8((EGG[0], EGG[1], EGG[2] + 2.3), 'THE DRAGON KING', 'IDEA BY @JACOPO.DM12', T[20] + 0.3, '#ffd43b', dy=-40, size=24, subSize=10),
            bub((EGG[0] + 0.95, EGG[1], EGG[2] + 1.7), 'HOT! HOT!', tz + 0.6, b + 0.1, dx=20, dy=-30, size=22, bg='#ffffff', col='#c8283c', rot=-4)]), cy=760)
fxg(T[20] + 0.3, 'bell', 0.35); fxg(tz + 0.3, 'zap', 0.5); fxg(tz + 0.6, 'pop', 0.6)
capt(20, [("THE *DRAGON KING*.", 3), ("*BORN AGAIN*...", 2), ("IN MY DUNGEON.", 3)])
a, b = T[21] - 0.06, T[22] - 0.06
scut(a, b, *RING, 270, 600, 50, 66, M(HEARTS, POST, bdLook=1, kx=EGG[0] + 0.95, ky=EGG[1], kz=EGG[2] + 0.9, kBurn=1, spB=K((a, 0), (W(21, 8), 1, 'linear')), spAtk=K((a, 0), (W(21, 9), 0), (W(21, 11), 1))), cy=760)
fxg(a + 0.1, 'hush', 0.6); fxg(W(21, 2), 'riser', 0.6); fxg(W(21, 9), 'clash', 0.5)
capt(21, [("THEN *EVERY HERO*", 3), ("WHO EVER !DIED!", 3), ("DOWN HERE", 2), ("CAME BACK.", 2), ("!FOR HIM!.", 2)])
a = T[22] - 0.06; b = END(22) + 0.15; tk = W(22, 0)
scut(a, b, *ZC, 270, 600, 120, 132, M(HEARTS, POST, kx=EGG[0] + 0.95, ky=EGG[1], kz=EGG[2] + 0.9, kBurn=1, zcast=1, zglow=2, spB=1, spAtk=1), cy=760)
capt(22, [("!KNEEL!.", 1)], 'Z')
c = T[23] - 0.06
scut(b, c, *RING, 270, 600, 56, 84, end=(-47.4, -1.0, HZF + 1.35, 270, 620), st=M(HEARTS, POST, kx=EGG[0] + 0.95, ky=EGG[1], kz=EGG[2] + 0.9, kBurn=K((b, 1), (c, 0.3)), zcast=1, spB=1, spAtk=K((b, 1), (b + 0.2, 0)), spK=K((b, 0), (b + 0.5, 1)), knW=K((b, 0), (b + 1.0, 1, 'linear')),
     crB=K((b, 0), (b + 0.6, 0), (b + 1.4, 1)), bdSh=K((b, 0), (c - 0.9, 0), (c - 0.2, 1)), bdSleep=K((b, 0), (c - 0.4, 0), (c - 0.1, 1)),
     dgLab=[lab8((-47.6, -0.9, HZF + 2.3), 'ZERO · KING OF THE SPIRITS', 'IDEA BY @JACOPO.DM12', b + 1.3, '#7fd8ff', dy=-40, size=22, subSize=10),
            bub((EGG[0] + 0.95, EGG[1], EGG[2] + 1.6), 'KING! KING!', b + 1.6, c + 0.1, dx=-50, dy=-36, size=22, bg='#ffffff', col='#1a3a8a', rot=4)]), cy=760, shakes=[[0.05, 8]])
flash(b + 0.02, 0.7); fxg(b, 'boom', 0.9); fxg(b + 1.3, 'bell', 0.7); fxg(b + 1.6, 'pop', 0.6)

# ------------------------------------------------------------------ 23-24 · her room: the search. The vote.
EXR = dict(set9='exroom', c9={'ex': dict(who='ex', x=1.2, y=3.0, z=0.7, f=1, lie=1, lieA=1.0, e='neutral', af='phone', phoneGlow=1)})
a, b = T[23] - 0.06, T[24] - 0.06; tr2 = END(23) + 0.15
rcut(a, b, (1.6, 3.0, 1.1), (270, 640), 150, 165, st=M(EXR, search12=K((a, 0), (a + 0.9, 0), (a + 1.2, 1)), srT12=K((a + 1.25, 0), (END(23) + 0.35, 1, 'linear')), srRes12=K((tr2 + 0.4, 0), (tr2 + 0.65, 1))), life=NIGHT12)
fxg(a + 1.3, 'tick', 0.3); fxg(tr2 + 0.4, 'notif', 0.7); fxg(b - 0.15, 'hush', 0.6)
capt(23, [("SHE'S *LOOKING*", 2), ("FOR ME.", 2)])
D = round(END(24) + 2.6, 2)
a = T[24] - 0.06
scut(a, D, *ZC, 270, 600, 122, 112, M(HEARTS, POST, kx=EGG[0] + 0.95, ky=EGG[1], kz=EGG[2] + 0.9, kBurn=0.3, spB=1, spK=1, crB=1, bdSh=1, bdSleep=1), cy=760)
cards.append({'type': 'vote', 't0': round(W(24, 0) - 0.05, 2), 't1': round(W(24, 8) - 0.1, 2), 'y': 300, 'l1': 'NAME MY DRAGON', 'l2': '*MOST LIKED NAME WINS*', 'pill': 'COMMENT BELOW'})
cards.append({'type': 'pill', 't0': round(W(24, 8) - 0.05, 2), 't1': round(END(24) + 0.2, 2), 'y': 300, 'text': 'AND HER... SHOULD SHE FIND OUT?', 'border': ECOL, 'color': ECOL})
cards.append({'type': 'endcard', 't0': round(END(24) + 0.25, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 12', 'pill': 'FOLLOW FOR DAY 13'})
fxg(W(24, 0) - 0.05, 'impact', 0.5); fxg(END(24) + 0.25, 'impact', 0.6)
capt(24, [("NAME MY *DRAGON*.", 3), ("THE MOST LIKED NAME", 4), ("*WINS*.", 1), ("AND HER...", 2), ("SHOULD SHE", 2), ("!FIND OUT?!", 2)])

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
MUS = [[0, 'silence'], [END(3) + 1.0, 'build'], [S(4), 'hook'], [S(9), 'build'], [END(9) + 0.9, 'battle'], [T[10] - 1.1, 'silence'], [S(15), 'build'], [END(17) + 0.1, 'hook'],
       [S(19), 'sad'], [END(19) + 0.45, 'battle'], [S(21), 'silence'], [END(22) + 0.1, 'battle'], [S(23), 'silence'], [S(24), 'end']]
AMB = [[0, 'resto'], [END(3) + 1.0, 'room'], [W(4, 7) - 0.06, 'resto'], [S(5), 'dungeon'], [S(6), 'room'], [S(9), 'resto'], [END(9) + 3.2, 'city'], [T[10] - 1.1, 'resto'],
       [S(19), 'room'], [W(19, 5) - 0.06, 'dungeon'], [S(23), 'room'], [S(24), 'dungeon']]
for cd in cards:                                                                       # no caption under a freeze-frame card
    if cd and cd.get('type') == 'intro':
        for c_ in caps:
            if c_['t0'] < cd['t0'] < c_['t1']: c_['t1'] = round(cd['t0'] - 0.04, 2)
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
CLOCK = holds([[0, '11:58 PM'], [D, '11:59 PM']])
txp = round(W(6, 3), 2); thh = round(END(19) + 0.6, 2)
ep = {
    'name': 'Infinite Dungeon · Day 12 · The Reopening', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': 0, 'to': D, 'day': 12, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 13, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 144], [txp, 144], [txp + 0.05, 153]], 'clock': CLOCK,
            'villagers': [[0, 20], [thh, 20], [thh + 0.05, 21]], 'houses': [[0, 13]], 'dragon': [[0, 88]], 'rules': [[0, 4]],
            'deltas': [{'t0': thh + 0.05, 'text': '+1', 'color': '#ffd43b'}]},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'groove', 'bpm': 92, 'key': 'D', 'gain': 0.35, 'duck': 0.67, 'sections': MUS}, 'amb': [], 'sfx': sorted(sfx), 'voice': VOICE}   # no ambience (Tony, 10 Dec),
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in KS: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
