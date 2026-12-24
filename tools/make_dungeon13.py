"""Infinite Dungeon · Day 13 · "Exactly Three" (11 Dec 2026), a short drama, episode 2, about 2:15.
Votes of Day 12: Instagram @will_le_sculpteur (40 likes): 'Name him "one"'. TikTok AJ: "Let her ahh not find out" (likes not shown).
0 new followers (Instagram 24,029, TikTok 2,359: both below Day 12, and followers never go down on screen): +$0, XP 153. 2 shares (Day 12): skeletons 59 / 100.
Cold open: 2:59 PM, the cafe, she holds his phone: "If it's not you... show me your phone." 6 hours earlier: the votes, the manager's text (a woman will be back at 3),
the email with its words blurred and, for half a second, the schedule menu (the hidden clue). Preston, two million views, "I'll wait." 2:58 PM: across the street, Preston waits.
She ordered the delivery herself; her proof is Day 12's clue (ZERO HOLDINGS on his phone). She takes his phone; the clock runs; "If it's you... I was wrong about you."
"For one second... I wanted her to know." "Then it's good it's not me." 3:00:00: the manager's phone, ZERO HOLDINGS; his phone, in her hand, stays black.
6 hours earlier: scheduled, 3:00 PM sharp. That night: "Your name... is One." His first fire lights the chamber; a carving on the dais (an old man with the red crystal, 0.5 s).
Preston's notes: "Nobody's that lucky." "Follow the delivery boy." Vote: Preston knows something. What do I do?
Voice: 4 ElevenLabs files (Adam: the hero and Zero; Jessica: the ex; Lyra: the manager; Posh Josh: Preston), cut into 26 takes (tools/dungeon13/prep13.py), aligned by tools/dungeon13/align13.py.
python3 -I tools/make_dungeon13.py  ->  episodes/dungeon13/episode.json
"""
import json, math, os, sys
def M(*ds, **kw):
    o = {}
    for d_ in ds: o.update(d_)
    o.update(kw); return o

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'dungeon13'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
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


# ================================================================== Day 13 · Exactly Three (a short drama, episode 2)
GAP = {1: 0.7, 2: 0.3, 3: 0.4, 4: 0.5, 5: 0.5, 6: 0.4, 7: 0.9, 8: 2.9, 9: 0.25, 10: 0.25, 11: 1.1, 12: 0.35, 13: 0.25, 14: 0.9, 15: 0.5, 16: 0.4, 17: 1.3,
       18: 0.35, 19: 1.4, 20: 1.4, 21: 0.4, 22: 4.4, 23: 1.2, 24: 0.35, 25: 0.9}
LEN = {k: round(WD[k][-1][2] + 0.12, 2) for k in WD}
T = {1: 0.9}
for k in range(2, 27): T[k] = round(T[k - 1] + LEN[k - 1] + GAP[k - 1], 2)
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


# ------------------------------------------------------------------ Day 13 · places and states
DAYC13 = dict(set9='cafe', night12=0, sign11=1, ch12=1, chL12=0.3, cs12=1, ban12=0, steam11=1)
ROOM = dict(set9='room', day9=1, monitor9=0)
PENT = dict(set9='pent13', pentN13=0); PENTN = dict(set9='pent13', pentN13=1)
DOOR = (4.5, 7.9); HT = (6.15, 2.8); EXT = (5.25, 2.2)                                 # the door, where he stops at her table, her chair
DAYCROWD = dict(c4=dict(CROWD['c4']), c6=dict(CROWD['c6']))
def day13(**over):                                                                     # the cafe, 2:58 PM: the ex at her table, the manager, a few customers
    c = dict(DAYCROWD, ex=dict(who='ex', x=EXT[0], y=EXT[1], f=-1, sit=1, e='neutral', af='cup'), mgr=dict(who='barista', x=MG0[0], y=MG0[1], f=1, e='neutral'),
             hero=dict(HERO, x=HT[0], y=HT[1], f=-1, e='neutral', af='bag'))
    for k, v in over.items(): c[k] = dict(c.get(k, {}), **v) if isinstance(v, dict) else v
    return c
MORN13 = 'TODAY · 9:02 AM'; AFT13 = 'TODAY · 2:59 PM'; NIGHT13 = 'TONIGHT · 11:58 PM'
SLEEP = M(HEARTS, egA=0, htB=1, htT=3.5, egGlow=1, kx=EGG[0] + 0.95, ky=EGG[1], kz=EGG[2] + 0.9, spB=1, spK=1, crB=1, bdSh=1, bdSleep=1)   # Day 12's last image
TQ = [[-46.9, -4.2, HZF], [-48.4, -4.9, HZF], [-50.3, -5.2, HZF], [-52.0, -4.6, HZF], [-52.6, -2.9, HZF], [-51.9, -1.2, HZF]]
CARVE = [HC[0] + 0.95, HC[1] + 0.95, HZF + 0.35]

# ------------------------------------------------------------------ 1 · cold open, 2:59 PM: she has his phone
cards.append({'type': 'pill', 't0': -0.4, 't1': 1.3, 'y': 132, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 13', 'border': '#ffd43b', 'color': '#ffd43b'})
a, b = 0.0, END(1) + 0.35
rcut(a, b, (5.6, 2.8, 1.35), (270, 600), 150, 166, st=M(DAYC13, c9=day13(ex=dict(sit=0, x=5.1, y=2.75, f=1, e='angry', af='phone', phoneGlow=1, talk=1), hero=dict(e='shock', af=None))), life=AFT13)
cards.append({'type': 'pill', 't0': 0.15, 't1': round(b, 2), 'y': 250, 'text': "YOU VOTED: SHE CAN'T FIND OUT.", 'border': ECOL, 'color': ECOL})
capt(1, [("IF IT'S NOT YOU...", 4), ("SHOW ME", 2), ("YOUR *PHONE*.", 2)], 'E')
fxg(0.0, 'impact', 0.5); fxg(0.05, 'hush', 0.3)
c = T[2] - 0.06
rcut(b, c, (5.0, 4.0, 1.2), (270, 560), 60, 52, st=M(DAYC13, c9=day13(ex=dict(sit=0, x=5.1, y=2.75, f=1, af='phone')), gray9=K((b, 0), (b + 0.2, 1)), glitch9=K((b, 0.6), (b + 0.3, 0.2), (c, 0.6))), life=AFT13, drift=0)
cards.append({'type': 'pill', 't0': round(b + 0.1, 2), 't1': round(c, 2), 'y': 420, 'text': '6 HOURS EARLIER', 'border': '#ffffff', 'color': '#ffffff'})
fxg(b, 'rewind', 0.8); flash(c - 0.02, 0.4)

# ------------------------------------------------------------------ 2-7 · this morning: the votes, the manager's text, the plan
BED = {'hero': dict(who='hero', x=1.9, y=1.3, f=1, sit=1, af='phone', e='smile', phoneGlow=1)}
a, b = T[2] - 0.06, T[3] - 0.06
rcut(a, b, (1.9, 1.3, 1.25), (270, 640), 160, 172, st=M(ROOM, c9=BED), life=MORN13)
cards.append({'type': 'comment', 't0': round(T[2] - 0.02, 2), 't1': round(b - 0.05, 2), 'y': 236, 'user': 'AJ', 'plat': 'TIKTOK', 'noAt': 1, 'text': 'Let her ahh not find out'})
fxg(T[2] - 0.02, 'pop', 0.6)
capt(2, [("*AJ* ON TIKTOK:", 3), ("LET HER", 2), ("!NOT! FIND OUT.", 3), ("*EASY*.", 1)])
c = T[4] - 0.06
rcut(b, c, (1.9, 1.3, 1.25), (270, 700), 230, 246, st=M(ROOM, c9=BED, sms13=K((b, 0), (b + 0.35, 1)), smsIn13=K((b, 0), (b + 0.45, 0), (b + 0.75, 1))), life=MORN13)
fxg(b + 0.4, 'notif', 0.8)
capt(3, [("A WOMAN CAME IN", 4), ("ASKING WHO", 2), ("OWNS THE CAFÉ.", 3), ("SHE'LL BE BACK", 3), ("AT *THREE*.", 2), ("SHE SAYS", 2), ("SHE !KNOWS!", 2), ("!SOMETHING!.", 1)], 'M')
d = T[5] - 0.06
rcut(c, d, (1.9, 1.3, 1.25), (270, 600), 186, 196, st=M(ROOM, c9={'hero': dict(BED['hero'], e='neutral')}), life=MORN13)
capt(4, [("NOT *EASY*.", 2)])
a, b = T[5] - 0.06, T[6] - 0.06                                                        # One, still asleep on Zero's shoulder (Day 12's last image)
scut(a, b, *ZC, 270, 600, 118, 128, SLEEP, cy=760)
cards.append({'type': 'comment', 't0': round(T[5] - 0.02, 2), 't1': round(b - 0.05, 2), 'y': 236, 'user': 'will_le_sculpteur', 'plat': 'INSTAGRAM', 'likes': 40, 'text': 'Name him "one"'})
fxg(T[5] - 0.02, 'pop', 0.6)
capt(5, [("AND *WILL*", 2), ("ON INSTAGRAM,", 2), ("*40* LIKES:", 2), ("NAME HIM *ONE*.", 3), ("*TONIGHT*.", 1)])
a, b = T[6] - 0.06, T[7] - 0.06
rcut(a, b, (1.9, 1.3, 1.25), (270, 640), 160, 170, st=M(ROOM, c9={'hero': dict(BED['hero'], e='smug')}), life=MORN13)
cards.append({'type': 'pill', 't0': round(T[6], 2), 't1': round(W(6, 6) - 0.1, 2), 'y': 150, 'text': '0 NEW FOLLOWERS · +$0', 'border': '#ff9b6a', 'color': '#ff9b6a'})
cards.append({'type': 'pill', 't0': round(W(6, 6) - 0.05, 2), 't1': round(b - 0.05, 2), 'y': 150, 'text': '2 SHARES · 59 / 100 TO THE NEXT SKELETON', 'border': '#8cff9a', 'color': '#8cff9a'})
capt(6, [("*ZERO* NEW FOLLOWERS", 3), ("YESTERDAY.", 1), ("*ZERO* DOLLARS.", 2), ("ZERO...", 1), ("MY *FAVORITE* NUMBER.", 3)])
a, b = T[7] - 0.06, T[8] - 0.06; tm = round(END(7) + 0.15, 2)                          # the plan: an email with its words blurred, and for half a second, the schedule menu
rcut(a, b, (1.9, 1.3, 1.25), (270, 700), 230, 246, st=M(ROOM, c9={'hero': dict(BED['hero'], e='smug', glint=1)}, sched13=K((a, 0), (a + 0.35, 1), (b - 0.2, 1), (b, 0)), schedBody13=0, schedMenu13=K((tm - 0.03, 0), (tm, 1), (tm + 0.55, 1), (tm + 0.58, 0))), life=MORN13)
fxg(a + 0.05, 'whoosh', 0.4); fxg(tm, 'click', 0.5)
capt(7, [("SHE WANTS THE OWNER", 4), ("AT *THREE*?", 2), ("FINE.", 1), ("THE OWNER", 2), ("WILL *BE THERE*.", 3)])

# ------------------------------------------------------------------ 8 · Preston, the clip everywhere
a, b = T[8] - 0.06, W(8, 6) - 0.06
PRES = {'pres': dict(who='bf', x=0.8, y=3.0, f=1, sit=1, e='angry', af='phone', phoneGlow=1)}
rcut(a, b, (0.9, 3.0, 1.2), (270, 700), 220, 236, st=M(PENT, c9=PRES, viral13=K((a, 0), (a + 0.35, 1)), viralV13=K((a, 1.2e6), (b, 2.1e6, 'linear')), viralC13=K((a + 0.4, 0), (b - 0.2, 4, 'linear'))), life=None)
fxg(a + 0.05, 'whoosh', 0.4); fxg(a + 0.6, 'pop', 0.3); fxg(a + 1.0, 'pop', 0.3)
c = round(END(8) + 0.2, 2)
rcut(b, c, (1.4, 3.0, 1.3), (270, 600), 150, 166, st=M(PENT, c9={'pres': dict(who='bf', x=1.1, y=3.0, f=1, e='angry', af='cup', pour=0)}, c9_pres=K((b, {'x': 0.8, 'sit': 1}), (b + 0.45, {'x': 1.5, 'sit': 0})), mood12=0.3), life=None)
capt(8, [("TWO MILLION PEOPLE", 3), ("!LAUGHING! AT ME.", 3), ("HE WANTS TO *HIDE*?", 4), ("FINE.", 1), ("I'LL *WAIT*.", 2)], 'P')
fxg(W(8, 7), 'clash', 0.3)
# 2:58 PM, the street: he parks and walks in with the bag; across the street, by the university, a man in a navy suit is waiting (hidden in plain sight)
d = T[9] - 0.06
rcut(c, d, (49.4, 55.6, 1.0), (270, 560), 54, 60, st=dict(set9='city', scoot10=[48.9, 56.0, 1], clock10=14.97, cafeSign11='reopen',
     c9={'hero': dict(who='hero', x=48.6, y=55.8, f=-1, bag=1, af='bag', walk=1, e='neutral'), 'pres': dict(who='bf', x=51.6, y=57.6, f=-1, af='phone', phoneGlow=1, e='smug')},
     c9_hero=K((c, {'x': 48.6, 'y': 55.8}), (d, {'x': 47.15, 'y': 53.7}, 'linear'))), life='TODAY · 2:58 PM')
cards.append({'type': 'pill', 't0': round(c + 0.1, 2), 't1': round(d - 0.1, 2), 'y': 420, 'text': '2:58 PM', 'border': '#ffffff', 'color': '#ffffff'})
fxg(c + 0.05, 'whoosh', 0.4)

# ------------------------------------------------------------------ 9-14 · 2:59 PM: the trap. She ordered the delivery herself
CLK = lambda t0, t1: dict(count13=K((t0, 0), (t0 + 0.3, 1)), cnt13=K((t0, 60 - (T3 - t0)), (T3, 60.0, 'linear'), (T3 + 5, 60.0)))
T3 = round(T[18] - 0.05, 2)                                                            # 3:00:00 PM sharp
a, b = T[9] - 0.06, T[10] - 0.06
rcut(a, b, (4.9, 5.2, 1.1), (270, 560), 96, 104, st=M(DAYC13, c9=day13(hero=dict(walk=1, e='neutral')), c9_hero=K((a, {'x': DOOR[0], 'y': DOOR[1] - 0.2}), (b, {'x': HT[0] - 0.3, 'y': HT[1] + 1.2, 'walk': 0}, 'out'))), life=AFT13)
fxg(a, 'bell', 0.4)
capt(9, [("DELIVERY FOR...", 2), ("THE *CAFÉ*?", 2)])
c = T[11] - 0.06
rcut(b, c, (MG0[0], MG0[1], 1.5), (270, 600), 150, 160, st=M(DAYC13, c9=day13(hero=dict(x=HT[0] - 0.3, y=HT[1] + 1.2), mgr=dict(e='shock', talk=1))), life=AFT13)
capt(10, [("WE DIDN'T ORDER", 3), ("*ANYTHING*.", 1)], 'M')
d = END(11) + 0.15
rcut(c, d, (EXT[0], EXT[1], 1.2), (270, 600), 170, 182, st=M(DAYC13, c9=day13(hero=dict(x=HT[0] - 0.3, y=HT[1] + 1.2), ex=dict(e='smug', talk=1))), life=AFT13)
capt(11, [("*I* DID.", 2)], 'E')
e = T[12] - 0.06
freeze(d, e, (EXT[0], EXT[1], 1.2), (270, 600), 182, M(DAYC13, c9=day13(hero=dict(x=HT[0] - 0.3, y=HT[1] + 1.2), ex=dict(e='smug'))), 'THE EX', 'SHE SAW SOMETHING LAST NIGHT.', ECOL, 'right', life=AFT13)
a, b = T[12] - 0.06, W(12, 6) - 0.06; tz = W(12, 6)                                    # "Zero Holdings": a flash of last night (Day 12's hidden clue)
TWO = (5.6, 2.8, 1.3)
rcut(a, b, TWO, (270, 600), 140, 148, st=M(DAYC13, c9=day13(hero=dict(x=HT[0], y=HT[1], e='neutral'), ex=dict(e='angry', talk=1))), life=AFT13)
f = END(12) + 0.1
rcut(b, f, (5.4, 2.8, 1.3), (270, 600), 128, 134, st=M(NIGHT, c9=cast(pres=dict(a=0), ex=dict(e='shock', f=1, look=1), hero=dict(e='smug', af='cup')), fz12=0.55,
     dgLab=[bub((HR0[0] - 0.2, HR0[1] + 0.3, 0.95), 'ZERO HOLDINGS', b - 0.1, f + 0.1, dx=0, dy=-8, size=16, bg='#1a3a8a', col='#ffffff')]), life='LAST NIGHT')
flash(b - 0.02, 0.35); fxg(b, 'rewind', 0.4); fxg(b + 0.1, 'notif', 0.5)
capt(12, [("LAST NIGHT", 2), ("YOUR PHONE LIT UP.", 4), ("!ZERO! !HOLDINGS!.", 2), ("I *SAW* IT.", 3)], 'E')
a = f; b = T[14] - 0.06
rcut(a, b, (HT[0], HT[1], 1.7), (270, 560), 176, 186, st=M(DAYC13, c9=day13(hero=dict(x=HT[0], y=HT[1], e='smile', af='bag'))), life=AFT13)
capt(13, [("IT'S THE *DELIVERY APP*.", 4), ("THEY TEXT", 2), ("*EVERYONE*.", 1)])

# ------------------------------------------------------------------ 14-18 · the phone in her hand, the clock, the temptation
a, b = T[14] - 0.06, T[15] - 0.06; tg = W(14, 1)
rcut(a, b, TWO, (270, 600), 140, 150, st=M(DAYC13, CLK(a, b), c9=day13(hero=dict(x=HT[0], y=HT[1], e='neutral', af=None), ex=dict(sit=0, x=5.1, y=2.75, f=1, e='angry', af=None, talk=1)),
     c9_ex=K((a, {'af': None}), (tg - 0.03, {'af': None}), (tg, {'af': 'phone'})), c9_hero=K((a, {'af': 'phone'}), (tg - 0.03, {'af': 'phone'}), (tg, {'af': None}))), life=AFT13, shakes=[[round(tg - a, 2), 0.03]])
fxg(tg, 'whoosh', 0.5); fxg(a + 0.3, 'tick', 0.4)
capt(14, [("THEN *SHOW* ME.", 3)], 'E')
c = T[16] - 0.06
rcut(b, c, (5.1, 2.75, 1.35), (270, 600), 176, 188, st=M(DAYC13, CLK(a, b), c9=day13(hero=dict(x=HT[0], y=HT[1]), ex=dict(sit=0, x=5.1, y=2.75, f=1, e='sad', af='phone', phoneGlow=1, talk=1)), mood12=-0.0), life=AFT13)
capt(15, [("IF IT'S *YOU*...", 3), ("I'LL SAY IT.", 3), ("I WAS *WRONG*", 3), ("ABOUT YOU.", 2)], 'E')
d = T[17] - 0.06                                                                        # his inner voice: the camera holds on him, the room goes still
rcut(c, d, (HT[0], HT[1], 1.7), (270, 560), 190, 214, st=M(DAYC13, CLK(a, b), c9=day13(hero=dict(x=HT[0], y=HT[1], e='sad'), ex=dict(sit=0, x=5.1, y=2.75, f=1, e='sad', af='phone')), fz12=0.35), life=AFT13, drift=0)
capt(16, [("*FOR ONE SECOND*...", 3), ("I WANTED HER", 3), ("TO *KNOW*.", 2)])
e = T3
rcut(d, e, TWO, (270, 600), 150, 158, st=M(DAYC13, CLK(a, b), c9=day13(hero=dict(x=HT[0], y=HT[1], e='smile'), ex=dict(sit=0, x=5.1, y=2.75, f=1, e='neutral', af='phone'))), life=AFT13)
capt(17, [("THEN IT'S GOOD", 3), ("IT'S *NOT ME*.", 3)])
for k in range(int(T3 - a) - 1): fxg(a + 0.5 + k, 'tick', 0.35 if T3 - (a + 0.5 + k) > 5 else 0.6)
# 3:00:00: the proof, side by side (her hand: his phone, black; the manager's phone: ZERO HOLDINGS)
f = round(T3 + 2.6, 2)
rcut(e, f, TWO, (270, 600), 158, 162, st=M(DAYC13, count13=K((e, 1), (e + 0.25, 1), (e + 0.45, 0)), cnt13=60.0, split13=K((e, 0), (e + 0.15, 0), (e + 0.5, 1), (f - 0.25, 1), (f, 0)), splitN13=K((e + 0.05, 0), (e + 0.3, 1)),
     c9=day13(hero=dict(x=HT[0], y=HT[1], e='neutral'), ex=dict(sit=0, x=5.1, y=2.75, f=1, e='shock', af='phone'))), life=AFT13, shakes=[[0.05, 0.03]])
flash(e, 0.5); fxg(e, 'ding', 1.0); fxg(e + 0.05, 'notif', 0.8); fxg(e + 0.1, 'impact', 0.4)
g = T[19] - 0.06
rcut(f, g, (MG0[0], MG0[1], 1.5), (270, 600), 150, 158, st=M(DAYC13, c9=day13(hero=dict(x=HT[0], y=HT[1]), mgr=dict(e='shock', af='phone', phoneGlow=1, talk=1), ex=dict(sit=0, x=5.1, y=2.75, f=-1, e='shock', af='phone'))), life=AFT13)
capt(18, [("IT'S *HIM*.", 2), ("I DON'T MEET PEOPLE", 4), ("WHO THREATEN", 2), ("MY STAFF.", 2), ("HER COFFEE", 2), ("IS *ON ME*.", 3)], 'M')
# she hands the phone back, leaves the coffee, and walks out
a, b = T[19] - 0.06, T[20] - 0.06; tw = END(19) + 0.2
rcut(a, b, (5.2, 4.0, 1.2), (270, 600), 104, 96, st=M(DAYC13, c9=day13(hero=dict(x=HT[0], y=HT[1], e='neutral', af='phone'), ex=dict(sit=0, x=5.1, y=2.75, f=-1, e='sad', af=None, talk=1)),
     c9_ex=K((a, {'x': 5.1, 'y': 2.75, 'walk': 0}), (tw, {'x': 5.1, 'y': 2.75, 'walk': 1}), (b, {'x': DOOR[0], 'y': DOOR[1], 'walk': 1}, 'linear'))), life=AFT13)
capt(19, [("KEEP THE *COFFEE*.", 3)], 'E')
fxg(b - 0.4, 'bell', 0.4)

# ------------------------------------------------------------------ 20 · how: "6 HOURS EARLIER", the email scheduled for 3:00 PM sharp
a, b = T[20] - 0.06, T[21] - 0.06; to = round(a + 1.3, 2)
rcut(a, b, (1.9, 1.3, 1.25), (270, 700), 230, 246, st=M(ROOM, c9={'hero': dict(BED['hero'], e='smug', glint=1)}, sched13=K((a, 0), (a + 0.3, 1)), schedBody13=1, schedMenu13=K((a, 1), (to - 0.1, 1), (to, 0)), schedOk13=K((to, 0), (to + 0.25, 1)),
     glitch9=K((a, 0.5), (a + 0.3, 0))), life=MORN13)
cards.append({'type': 'pill', 't0': round(a + 0.02, 2), 't1': round(a + 1.0, 2), 'y': 110, 'text': '6 HOURS EARLIER', 'border': '#ffffff', 'color': '#ffffff'})
fxg(a, 'rewind', 0.6); fxg(to, 'impact', 0.6); fxg(to + 0.05, 'sparkle', 0.5)
capt(20, [("RULE ONE", 2), ("OF BEING *NOBODY*:", 3), ("BE IN THE ROOM...", 4), ("WHEN THE OWNER", 3), ("DOESN'T *SHOW UP*.", 3)])

# ------------------------------------------------------------------ 21-23 · that night: the naming of One. His first real fire lights the chamber
DARK = M(SLEEP, torch13=[v for q in TQ for v in q], carveP=CARVE, trq13=0, dark13=0.85)
a, b = T[21] - 0.06, T[22] - 0.06
scut(a, b, *RING, 270, 600, 54, 62, M(DARK, bdSleep=K((a, 1), (END(21) - 0.2, 1), (END(21) + 0.1, 0))), cy=760)
fxg(a + 0.1, 'hush', 0.5)
capt(21, [("THAT NIGHT,", 2), ("MY DRAGON", 2), ("GOT HIS *NAME*.", 3)])
tn = W(22, 3); c = round(T[22] + LEN[22] + 1.1, 2)                                       # "Your name... is One.": he lifts him up
scut(b, c, *ZC, 270, 600, 112, 104, M(DARK, bdSleep=0, bdLook=1, zcast=K((b, 0), (b + 0.4, 1)), bdSh=K((b, 1), (b + 0.6, 0.6)), bdUp=K((b, 0), (b + 0.2, 0), (tn - 0.2, 1, 'out')), bdFlap=K((tn, 0), (tn + 0.3, 1)),
     dgLab=[lab8((-47.6, -0.9, HZF + 3.2), '[ SYSTEM ] NAME ACCEPTED', 'ONE', tn + 0.25, '#7fd8ff', dy=-40, size=22, subSize=16),
            bub((EGG[0] + 0.95, EGG[1], EGG[2] + 1.6), 'ONE?! ONE?!', tn + 0.7, c + 0.1, dx=-110, dy=-40, size=22, bg='#ffffff', col='#1a3a8a', rot=-4)]), cy=760)
capt(22, [("YOUR NAME...", 2), ("IS !ONE!.", 2)], 'Z')
fxg(tn, 'bell', 0.8); fxg(tn + 0.05, 'sparkle', 0.7); fxg(tn + 0.7, 'pop', 0.6)
d = c
cards.append({'type': 'intro', 't0': round(tn + 0.35, 2), 't1': round(c, 2), 'y': 470, 'name': 'ONE', 'sub': 'THE DRAGON. YOU NAMED HIM.', 'col': '#ff6a5a', 'side': 'left'})
# the fire: a jet sweeps the chamber, the torches catch one by one, the spirits raise their swords; in the light, for half a second, the carving on the dais
e = T[23] - 0.06; NTQ = len(TQ); tj = d + 0.15; tc = tj + 1.25
scut(d, e, -48.6, -2.9, HZF + 1.3, 270, 600, 76, 64, M(DARK, bdSleep=0, bdLook=1, zcast=1, bdSh=0.6, bdUp=1, bdFlap=1, bdF=1, jetT13=[TQ[0][0], TQ[0][1], HZF + 1.8], jetT13b=[TQ[-1][0], TQ[-1][1], HZF + 1.8],
     bdJet13=K((d, 0), (tj, 0), (tj + 2.2, 1, 'linear')), jetS13=K((tj, 0), (tj + 2.1, 1, 'linear')), trq13=K((tj + 0.3, 0), (tj + 2.3, NTQ, 'linear')), dark13=K((d, 0.85), (tj + 2.4, 0.25)),
     spAtk=K((tj + 1.6, 0), (tj + 2.1, 1)), carve13=K((tc - 0.03, 0), (tc, 1), (tc + 0.5, 1), (tc + 0.55, 0))), cy=760, shakes=[[round(tj - d, 2), 5]])
fxg(tj, 'boom', 0.8); fxg(tj + 0.1, 'riser', 0.5)
for i in range(NTQ): fxg(tj + 0.3 + i * 2.0 / NTQ, 'zap', 0.35)
fxg(tj + 1.7, 'clash', 0.5)
a, b = T[23] - 0.06, T[24] - 0.06
scut(a, b, *ZC, 270, 600, 116, 124, M(DARK, bdSleep=0, bdLook=1, zcast=0, bdSh=1, bdUp=0, trq13=NTQ, dark13=0.25, spAtk=1,
     dgLab=[lab8((-47.6, -0.9, HZF + 2.6), 'ONE', 'IDEA BY @WILL_LE_SCULPTEUR', T[23] + 0.2, '#ff6a5a', dy=-40, size=24, subSize=10)]), cy=760)
fxg(T[23] + 0.2, 'bell', 0.5)
capt(23, [("*ZERO*...", 1), ("AND *ONE*.", 2), ("LIKE IT WAS", 3), ("WRITTEN *SOMEWHERE*.", 2)])

# ------------------------------------------------------------------ 24-25 · that night, Preston's notes: the timing gives him away
a, b = T[24] - 0.06, T[25] - 0.06
rcut(a, b, (3.4, 1.2, 1.3), (270, 700), 220, 232, st=M(PENTN, c9={'pres': dict(who='bf', x=3.4, y=1.2, f=1, e='smug', af='phone', phoneGlow=1)}, notes13=K((a, 0), (a + 0.9, 0), (a + 1.25, 1)), notesT13=K((W(24, 8), 0), (END(24), 1, 'linear'))), life=None)
fxg(a + 0.05, 'whoosh', 0.4)
capt(24, [("WALKED IN AT *2:59*.", 6), ("EMAIL AT *THREE*.", 3), ("NOBODY'S", 1), ("THAT !LUCKY!.", 2)], 'P')
c = T[26] - 0.06
rcut(b, c, (3.4, 1.2, 1.3), (270, 700), 232, 240, st=M(PENTN, c9={'pres': dict(who='bf', x=3.4, y=1.2, f=1, e='smug', af='phone', phoneGlow=1)}, notes13=1, notesT13=1, notesC13=K((b, 0), (b + 0.6, 1)), mood12=0.5), life=None)
capt(25, [("FOLLOW", 1), ("THE !DELIVERY BOY!.", 3)], 'P')
fxg(b + 0.1, 'impact', 0.6); fxg(END(25) + 0.2, 'hush', 0.6)

# ------------------------------------------------------------------ 26 · the vote
D = round(END(26) + 2.6, 2)
a = T[26] - 0.06
scut(a, D, *ZC, 270, 600, 126, 114, M(DARK, bdSleep=0, bdLook=1, bdSh=1, trq13=NTQ, dark13=0.25, spAtk=0, spK=1), cy=760)
cards.append({'type': 'vote', 't0': round(W(26, 3) - 0.05, 2), 't1': round(END(26) + 0.2, 2), 'y': 300, 'l1': 'PRESTON KNOWS.', 'l2': '*WHAT DO I DO?*', 'pill': 'MOST LIKED IDEA WINS'})
cards.append({'type': 'endcard', 't0': round(END(26) + 0.25, 2), 't1': D, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 13', 'pill': 'FOLLOW FOR DAY 14'})
fxg(W(26, 3) - 0.05, 'impact', 0.5); fxg(END(26) + 0.25, 'impact', 0.6)
capt(26, [("*PRESTON* KNOWS", 2), ("SOMETHING.", 1), ("WHAT DO I DO?", 4), ("THE MOST LIKED IDEA", 4), ("*WINS*.", 1)])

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
MUS = [[0, 'silence'], [T[2] - 0.3, 'build'], [S(3), 'silence'], [S(5), 'hook'], [S(8), 'battle'], [END(8) + 0.2, 'build'], [S(14), 'silence'], [T3, 'hook'],
       [S(20), 'build'], [S(21), 'sad'], [W(22, 3), 'battle'], [S(24), 'silence'], [S(26), 'end']]
for cd in cards:                                                                       # no caption under a freeze-frame card
    if cd and cd.get('type') == 'intro':
        for c_ in caps:
            if c_['t0'] < cd['t0'] < c_['t1']: c_['t1'] = round(cd['t0'] - 0.04, 2)
VOICE = [[f'voice/take-{k:02d}.wav', T[k]] for k in KS if os.path.exists(os.path.join(EP, 'voice', f'take-{k:02d}.wav'))]
CLOCK = holds([[0, '11:58 PM'], [D, '11:59 PM']])
ep = {
    'name': 'Infinite Dungeon · Day 13 · Exactly Three', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': 0, 'to': D, 'day': 13, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 13, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 153]], 'clock': CLOCK, 'villagers': [[0, 21]], 'houses': [[0, 13]], 'dragon': [[0, 87]], 'rules': [[0, 4]], 'deltas': []},
    'shots': shots, 'captions': caps, 'cards': [c for c in cards if c], 'flashes': sorted(flashes), 'fadeOut': 0,
    'audio': {'music': {'style': 'groove', 'bpm': 92, 'key': 'D', 'gain': 0.35, 'duck': 0.67, 'sections': MUS}, 'amb': [], 'sfx': sorted(sfx), 'voice': VOICE},   # no ambience (Tony, 10 Dec)
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), '· captions', len(caps), '· cards', len(cards), '· sfx', len(sfx))
for k in KS: print(f'take {k:2d}  {T[k]:7.2f} - {END(k):7.2f}')
