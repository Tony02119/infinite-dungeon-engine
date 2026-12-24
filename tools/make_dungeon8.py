"""Infinite Dungeon · Day 8 — "The goblin shaman", cut on the voice (10 ElevenLabs takes in episodes/dungeon8/voice, sped up 5%).
Vote of Day 7 (the form of Zero, the most liked comment on Instagram or TikTok): Instagram @tonijosha (128 likes) wants the GOBLIN SHAMAN and a magic study room;
TikTok ED (10 likes) wanted the hobgoblin. The shaman wins. Followers: Instagram 24,044 (24,068 the day before: XP never goes down, so 0), TikTok 2,364 (+3):
113 + 3 = 116 / 2,000 XP (Tony, 2 Dec). Shares of Day 7 (Instagram): 6, so 6 + 6 = 12 / 100 (88 to go). Night 8 (Tony): two knights in full armor, Zero kills them
both himself: his first spells. 15 heroes in 8 nights, none came out. No monster dies. Legendary Hero: 92 days. No build today (the change of form);
the magic study room of @tonijosha is announced. Hidden clue: the egg opens its eye while Zero changes (0.5 s).
"""
import json, math, os, sys
def M(*ds, **kw):
    o = {}
    for d_ in ds: o.update(d_)
    o.update(kw); return o

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'dungeon8'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from dg_path import U as PU, at as PAT
E23 = json.load(open(os.path.join(ROOT, 'episodes', 'day23', 'episode.json'))); ALL, DATA = E23['set'], E23['data']
NT = 10
SPOKEN = json.load(open(os.path.join(EP, 'voice', 'spoken.json'))); SPOKEN = {int(k): v for k, v in SPOKEN.items()}
PAUSE = {k: {} for k in range(1, 11)}
VD = os.path.join(EP, 'voice'); SYNTH = not os.path.exists(os.path.join(VD, 'words.json'))
if SYNTH:                                                                          # a draft: about 2.6 words a second, pauses where the text breaks
    WD, PH = {}, {}
    for k, s in SPOKEN.items():
        t, out = 0.05, []
        for i, w in enumerate(s.split()):
            d = 0.2 + 0.035 * len(w); out.append([w, round(t, 3), round(t + d, 3)]); t += d + 0.05 + PAUSE[k].get(i, 0.0)
        WD[k] = out; PH[k] = {'dur': round(t + 0.1, 3)}
else:
    PH = {int(k): v for k, v in json.load(open(os.path.join(VD, 'phrases.json'))).items()}
    WD = {int(k): v for k, v in json.load(open(os.path.join(VD, 'words.json'))).items()}
GAP = {k: 0.26 for k in range(1, NT + 1)}; GAP.update({1: 0.35, 2: 0.3, 3: 0.7, 4: 0.3, 5: 0.2, 6: 0.25, 7: 1.6, 8: 0.5, 9: 0.3, 10: 0.0})
VGAIN = {}
SKIP = set()
start, t = {}, 0.15
for k in range(1, NT + 1):
    if k in SKIP: continue
    start[k] = round(t, 3); t += PH[k]['dur'] + GAP[k]
W = lambda k, i: round(start[k] + WD[k][i][1], 3)
WE = lambda k, i: round(start[k] + WD[k][i][2], 3)
VOICE_END = start[NT] + PH[NT]['dur']; D = round(VOICE_END + 2.0, 2)
PI = math.pi


# ------------------------------------------------------------------ captions: (text, number of spoken words)
CAPS = {
    1: [("STRANGERS *VOTE*...", 2), ("AND THIS GOBLIN", 3), ("*CHANGES FORM*.", 2), ("TODAY,", 1), ("YOU GAVE HIM", 3), ("*MAGIC*!", 1)],
    2: [("YOU *VOTED*.", 2), ("ON *INSTAGRAM*,", 2), ("TONI SAID", 2), ("ZERO MUST BECOME\nA *SHAMAN*", 5), ("WITH A MAGIC\n*STUDY ROOM*.", 5), ("*128* OF YOU\nAGREED.", 7), ("ON *TIKTOK*,", 2), ("ED WANTED\nA *HOBGOBLIN*.", 4), ("SORRY, ED...", 2), ("THE *SHAMAN* WINS!", 3)],
    3: [("ZERO STOOD\nBEFORE THE *HEART*.", 5), ("*GOLDEN LIGHT*...", 2), ("A *BONE STAFF*...", 3), ("*GLOWING EYES*.", 2), ("ZERO...", 1), ("THE *GOBLIN SHAMAN*!", 3)],
    4: [("AND YOU MADE HIM\n*STRONGER*.", 5), ("*116 XP*.", 4), ("*1,884* TO GO.", 8), ("YOU SHARED\nDAY 7", 4), ("*6 TIMES*.", 2), ("*12* IN ALL.", 3), ("*88* MORE,", 3), ("AND A NEW *SKELETON*", 4), ("JOINS THE PATROL.", 3)],
    5: [("THEN, !MIDNIGHT!.", 2), ("TWO *KNIGHTS*.", 2), ("FULL *ARMOR*,", 2), ("HEAD TO TOE.", 3)],
    6: [("THE SKELETONS\n*CHARGED*.", 3), ("THE SWORDS\n!BOUNCED OFF!", 4), ("THE *STEEL*.", 2)],
    7: [("AND *ZERO*", 2), ("STEPPED OUT\nOF THE !DARK!.", 5), ("HIS *FIRST SPELL*...", 3), ("THEN HIS *SECOND*.", 3)],
    8: [("TWO KNIGHTS\nCAME IN.", 4), ("!NONE! CAME OUT.", 3)],
    9: [("EIGHT NIGHTS.", 2), ("*15 HEROES*.", 2), ("NOT A\nSINGLE ONE", 4), ("MADE IT !OUT!.", 3), ("*92 DAYS*", 3), ("UNTIL THE\n!LEGENDARY HERO!.", 4)],
    10: [("TONI'S *MAGIC*\n*STUDY ROOM*", 4), ("IS *COMING*.", 2), ("BUT FIRST...", 2), ("WHAT DO WE\n*BUILD* NEXT?", 5), ("*YOU* DECIDE.", 2), ("COMMENT BELOW.", 2), ("THE MOST LIKED\nCOMMENT *WINS*!", 5)],
}
caps = []
for k in range(1, NT + 1):
    if k in SKIP: continue
    assert sum(n for _, n in CAPS[k]) == len(WD[k]), (k, sum(n for _, n in CAPS[k]), len(WD[k]))
    idx = 0
    for j, (txt, n) in enumerate(CAPS[k]):
        t0 = W(k, idx) - 0.04
        t1 = W(k, idx + n) - 0.04 if j + 1 < len(CAPS[k]) else min(start[min(x for x in start if x > k)] - 0.04 if k < NT else D - 1.45, WE(k, idx + n - 1) + 0.6)
        caps.append({'t0': round(t0, 2), 't1': round(t1, 2), 'text': txt}); idx += n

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

# ================================================================== take 1 · STRANGERS VOTE... AND THIS GOBLIN CHANGES FORM. TODAY, YOU GAVE HIM MAGIC.
a = 0.0; b = W(1, 7) - 0.08; f1 = start[2] - 0.06
TRB = W(1, 6)                                                                       # "form": the burst
CLUE = W(1, 8) - 0.1                                                                 # the hidden clue: the egg opens its eye (0.5 s)
dcut(a, K3((0, A(*ZMID, 270, 580, 150), 150, None), (b - a, A(*ZMID, 270, 580, 170), 170, 'sine')), M(BASE8, ZH, zmouth=K((0, 0), (TRB, 0), (TRB + 0.1, 2)), zears=1, zglow=1, zAura=K((0, 0.8), (TRB, 1), (TRB + 0.4, 0.3)), zTr=K((0, 0.05), (TRB - 0.02, 0.5), (TRB + 0.9, 1)),
     zsham=K((0, 0), (TRB, 0), (TRB + 0.04, 1)), zstaff=K((0, 0), (TRB, 0), (TRB + 0.04, 1)), zeyeV=K((0, 0), (TRB, 0), (TRB + 0.04, 1)), zpop=bounce(TRB), tilt23=0.4), cy=840, hud=False, shakes=[[round(TRB, 2), 8]])
cards.append({'type': 'pill', 't0': 0.05, 't1': round(b - 0.1, 2), 'y': 215, 'text': 'INFINITE DUNGEON', 'sub': 'DAY 8', 'border': '#ffd43b', 'color': '#ffd43b'})
fx(0.0, 'riser'); fx(0.0, 'impact'); fx(TRB, 'evolve'); fx(TRB + 0.02, 'boom'); flash(TRB, 0.85)
EGV = (EGL[0] - 0.6, EGL[1] + 0.3, HZF + 1.1)
dcut(b, K3((0, A(*EGV, 270, 620, 70), 70, None), (f1 - b, A(*EGV, 270, 620, 78), 78, 'sine')), M(BASE8, ZH, SH, zmouth=2, zears=1, zglow=1, zcast=K((b, 0), (W(1, 11) - 0.3, 0), (W(1, 11), 1, 'back')), kSleep=0, kExc=0.5,
     egEye=K((b, 0), (CLUE, 0), (CLUE + 0.06, 1), (CLUE + 0.5, 1), (CLUE + 0.6, 0)), tilt23=0.5,
     dgLab=[lab(ZH['zx'], ZH['zy'], HZF + 2.3, 'ZERO', 'THE GOBLIN SHAMAN', W(1, 8), '#b98cff', dx=-60, dy=-50, size=36)]), cy=860, hud=False)
fx(b, 'whoosh'); fx(W(1, 11), 'zap'); fx(W(1, 11) + 0.05, 'chime')

# ================================================================== take 2 · YOU VOTED. ON INSTAGRAM, TONI SAID ZERO MUST BECOME A SHAMAN, WITH A MAGIC STUDY ROOM. 128 OF YOU AGREED. ON TIKTOK, ED WANTED A HOBGOBLIN. SORRY, ED... THE SHAMAN WINS!
a = start[2] - 0.06; f2 = start[3] - 0.06
ZRC = (ZH['zx'] - 0.6, ZH['zy'] - 0.4, HZF + 1.0)
PK2 = dict(pkA=K((a, 0), (a + 0.6, 1, 'out')), pkS=290, pkY=580, pkGap=0.25, pkSel=K((a, 0), (W(2, 10) - 0.05, 0), (W(2, 10) + 0.1, 1), (W(2, 25) - 0.05, 1), (W(2, 28) - 0.05, 1), (W(2, 28) + 0.1, -1), (W(2, 32) - 0.05, -1), (W(2, 32) + 0.1, 1)))
dcut(a, K3((0, A(*ZRC, 270, 700, 54), 54, None), (f2 - a, A(*ZRC, 270, 700, 60), 60, 'sine')), M(BASE8, ZH, zmouth=2, zears=1, zglow=1, zAura=1, tilt23=0.5, **PK2), cy=880, hud=False)
cards.append({'type': 'mlc', 't0': round(a + 0.1, 2), 't1': round(W(2, 16) - 0.1, 2), 'y': 230, 'text': 'GOBLIN SHAMAN', 'head': '@TONIJOSHA · INSTAGRAM'})
cards.append({'type': 'count', 't0': round(W(2, 16) - 0.05, 2), 't1': round(W(2, 23) - 0.1, 2), 'y': 260, 'n': 128, 'from': 0, 'dur': 0.9, 'sub': 'LIKES · INSTAGRAM', 'color': '#ff7ac0'})
cards.append({'type': 'pill', 't0': round(W(2, 23) - 0.05, 2), 't1': round(W(2, 31) - 0.1, 2), 'y': 230, 'text': 'HOBGOBLIN', 'sub': 'ED · TIKTOK · 10 LIKES', 'border': '#ffb040', 'color': '#ffc860'})
cards.append({'type': 'pill', 't0': round(W(2, 31) - 0.05, 2), 't1': round(f2 - 0.1, 2), 'y': 230, 'text': 'THE SHAMAN WINS', 'sub': '128 LIKES VS 10', 'border': '#a07cff', 'color': '#c8a8ff'})
fx(a + 0.2, 'pop'); fx(W(2, 10), 'impact'); fx(W(2, 16), 'pops'); fx(W(2, 23), 'pop'); fx(W(2, 28), 'impact'); fx(W(2, 30), 'thud'); fx(W(2, 32), 'chime'); fx(W(2, 32) + 0.05, 'impact')

# ================================================================== take 3 · ZERO STOOD BEFORE THE HEART. GOLDEN LIGHT... A BONE STAFF... GLOWING EYES. ZERO... THE GOBLIN SHAMAN!
a = start[3] - 0.06; b = W(3, 5) - 0.08; c = W(3, 7) - 0.08; d = W(3, 10) - 0.08; e = W(3, 12) - 0.08; f3 = start[4] - 0.06
TR3 = W(3, 7)                                                                       # "a bone staff": the burst
scut(a, b, *HEARTV, 270, 640, 40, 46, M(BASE8, ZH, zmouth=0, zears=0.4, zglow=1, zlooky=-1, tilt23=0.6), cy=880)
fx(a, 'riser'); fx(W(3, 4), 'heart')
dcut(b, K3((0, A(*ZMID, 270, 600, 80), 80, None), (c - b, A(*ZMID, 270, 600, 92), 92, 'in')), M(BASE8, ZH, zmouth=0, zears=1, zglow=1, zAura=K((b, 0), (b + 0.4, 1)), zTr=K((b, 0.0), (TR3 - 0.02, 0.49)), tilt23=0.5), cy=860)
fx(b, 'evolve'); fx(b + 0.3, 'chime')
dcut(c, K3((0, A(*ZMID, 270, 600, 92), 92, None), (d - c, A(ZMID[0], ZMID[1], ZMID[2] + 0.3, 270, 560, 86), 86, 'out')), M(BASE8, ZH, SH, zeyeV=0, zmouth=0, zears=1, zglow=1, zAura=K((c, 1), (c + 0.8, 0.4)), zTr=K((c, 0.5), (c + 0.9, 1)), zcast=K((c, 0), (W(3, 9), 0.6, 'back')), zpop=bounce(TR3), tilt23=0.5), cy=860, shakes=[[0.05, 10]])
fx(c, 'boom'); fx(c + 0.02, 'impact'); flash(c + 0.02, 0.9); fx(W(3, 9), 'bones')
dcut(d, K3((0, A(*ZFACE, 270, 520, 210), 210, None), (e - d, A(*ZFACE, 270, 520, 240), 240, 'sine')), M(BASE8, ZH, SH, zeyeV=K((d, 0), (W(3, 11) - 0.15, 0), (W(3, 11), 1)), zcast=0.6, zmouth=0, zears=1, zglow=1, tilt23=0.4), cy=880)
fx(W(3, 11), 'zap'); fx(W(3, 11) + 0.05, 'chime')
dcut(e, K3((0, A(*ZMID, 270, 640, 70), 70, None), (f3 - e, A(*ZMID, 270, 640, 58), 58, 'out')), M(BASE8, ZH, SH, zcast=K((e, 0.6), (W(3, 14) - 0.2, 0.6), (W(3, 14) + 0.1, 1, 'back')), zmouth=2, zears=1, zglow=1, zAura=K((e, 0), (W(3, 14), 0), (W(3, 14) + 0.3, 0.7)), tilt23=0.5,
     dgLab=[lab(ZH['zx'], ZH['zy'], HZF + 2.4, 'ZERO', 'GOBLIN SHAMAN · IDEA BY @TONIJOSHA', W(3, 14), '#b98cff', dx=-30, dy=-60, size=40)]), cy=880)
fx(W(3, 14), 'impact'); fx(W(3, 14) + 0.05, 'boom'); flash(W(3, 14), 0.4)
SPEC0 = TR3

# ================================================================== take 4 · AND YOU MADE HIM STRONGER. 116 XP. 1,884 TO GO. YOU SHARED DAY 7 6 TIMES. 12 IN ALL. 88 MORE, AND A NEW SKELETON JOINS THE PATROL.
a = start[4] - 0.06; b = W(4, 17) - 0.08; f4 = start[5] - 0.06
scut(a, b, ZH['zx'] - 0.9, ZH['zy'] - 0.5, HZF + 1.4, 270, 640, 60, 66, M(BASE8, ZH, SH, zmouth=2, zears=1, zglow=1, zcast=0.3, zAura=K((a, 0), (W(4, 5), 0), (W(4, 8), 0.6), (b, 0.3)), tilt23=0.6,
     dgLab=[{'x': ZH['zx'], 'y': ZH['zy'], 'z': HZF + 1.6, 'text': '+3 XP', 't0': round(W(4, 5), 2), 'dx': 70, 'dy': -70, 'size': 40, 'col': '#b98cff'}]), cy=860)
cards.append({'type': 'evo', 't0': round(W(4, 5) - 0.1, 2), 't1': round(b - 0.1, 2), 'y': 280, 'head': 'ZERO · GOBLIN SHAMAN', 'sub': '1,884 TO GO', 'count': '116 / 2,000 XP', 'frac': 0.058})
fx(W(4, 5), 'chime'); fx(W(4, 9), 'pop')
SPZ = SKP[0]
scut(b, f4, SKP[3][0], SKP[3][1], SKP[3][2] + 1.0, 270, 640, 48, 54, M(BASE8, padv=0.1, tilt23=0.6), cy=860)
cards.append({'type': 'count', 't0': round(W(4, 17) - 0.05, 2), 't1': round(W(4, 26) - 0.1, 2), 'y': 260, 'n': 6, 'from': 0, 'dur': 0.6, 'sub': 'SHARES OF DAY 7', 'color': '#ffd43b'})
cards.append({'type': 'evo', 't0': round(W(4, 26) - 0.05, 2), 't1': round(f4 - 0.1, 2), 'y': 280, 'head': 'NEXT SKELETON', 'sub': '88 SHARES TO GO', 'count': '12 / 100 SHARES', 'frac': 0.12})
fx(b, 'whoosh'); fx(W(4, 21), 'pops'); fx(W(4, 26), 'pop'); fx(W(4, 32), 'bones')

# ================================================================== take 5 · THEN, MIDNIGHT. TWO KNIGHTS. FULL ARMOR, HEAD TO TOE.
a = start[5] - 0.06; f5 = start[6] - 0.06
NIGHT = M(BASE8, dgTorch=0.9, kSleep=1)
CV = (-11.2, -11.2, 0.8)
scut(a, W(5, 4) - 0.08, *CV, 270, 560, 30, 34, M(NIGHT, n1U=K((a, CAVEU - 8.6), (W(5, 4), CAVEU - 3.0)), n2U=K((a, CAVEU - 9.9), (W(5, 4), CAVEU - 4.3)), n1Run=0.2, n2Run=0.2, tilt23=1.0), cy=820)
fx(a, 'wind'); fx(a + 0.2, 'bell'); fx(W(5, 2), 'steps')
KN = (N1P[0] - 0.5, N1P[1] - 0.6, N1P[2] + 0.3)
dcut(W(5, 4) - 0.08, K3((0, A(*KN, 270, 600, 60), 60, None), (f5 - W(5, 4) + 0.08, A(*KN, 270, 600, 66), 66, 'sine')), M(NIGHT, n1U=K((W(5, 4), N1_U - 0.7), (f5, N1_U)), n2U=K((W(5, 4), N2_U - 0.7), (f5, N2_U)), n1Run=0.3, n2Run=0.3, tilt23=0.8,
     dgLab=[lab8(N1P, 'KNIGHT', 'FULL ARMOR · NIGHT 8', W(5, 4), '#8fb4ff', dx=100, dy=-30, size=24), lab8(N2P, 'KNIGHT', 'FULL ARMOR · NIGHT 8', W(5, 6), '#8fb4ff', dx=-90, dy=-70, size=24)]), cy=860)
fx(W(5, 4), 'shing'); fx(W(5, 6), 'shing'); fx(W(5, 6) + 0.4, 'steps')

# ================================================================== take 6 · THE SKELETONS CHARGED. THE SWORDS BOUNCED OFF THE STEEL.
a = start[6] - 0.06; f6 = start[7] - 0.06
KNS = dict(n1U=N1_U, n2U=N2_U, n1f=1, n2f=1)
S1 = W(6, 5) - 0.05; S2 = W(6, 6) + 0.15
FIGHT8 = M(NIGHT, KNS, padv=K((a, 0), (W(6, 2), 1)), sl1=K((a, 0), (S1, 0), (S1 + 0.45, 1)), sl1P=list(N1P), sl1K=1, sl1f=1, sl2=K((a, 0), (S2, 0), (S2 + 0.45, 1)), sl2P=[N1P[0] - 0.3, N1P[1] - 0.3, N1P[2] + 0.2], sl2K=2, sl2f=-1,
           sp1=K((a, 0), (S1 + 0.15, 0), (S1 + 0.6, 1)), sp1P=[N1P[0], N1P[1], N1P[2] + 0.2], sp2=K((a, 0), (S2 + 0.15, 0), (S2 + 0.6, 1)), sp2P=[N1P[0] - 0.3, N1P[1] - 0.3, N1P[2] + 0.4], n1Atk=K((a, 0), (S2 + 0.5, 0), (S2 + 0.8, 0.6), (f6, 0.6)))
FGK = ((N1P[0] + SKP[0][0]) / 2, (N1P[1] + SKP[0][1]) / 2, N1P[2] + 0.2)
dcut(a, K3((0, A(*FGK, 270, 600, 58), 58, None), (f6 - a, A(*FGK, 270, 600, 68), 68, 'sine')), M(FIGHT8, tilt23=0.8), cy=860, shakes=[[round(S1 + 0.15 - a, 2), 6], [round(S2 + 0.15 - a, 2), 6]])
fx(a, 'bones'); fx(W(6, 2), 'steps'); fx(S1 + 0.1, 'shing'); fx(S1 + 0.15, 'anvil'); fx(S2 + 0.1, 'shing'); fx(S2 + 0.15, 'anvil')

# ================================================================== take 7 · AND ZERO STEPPED OUT OF THE DARK. HIS FIRST SPELL... THEN HIS SECOND.
a = start[7] - 0.06; f7 = start[8] - 0.06
PUF = W(7, 1) - 0.1; C1 = W(7, 8) - 0.25; H1 = C1 + 0.45; C2 = W(7, 11) - 0.25; H2 = C2 + 0.45
ZT = dict(zu=ZU8, zx=None, zz=None, zf=-1)
SPELL = M(NIGHT, KNS, SH, ZT, padv=1, zpop=K((a, 0), (PUF, 0), (PUF + 0.35, 1, 'back')), zPuf=K((a, 0), (PUF - 0.05, 0), (PUF + 0.9, 1)), zmouth=K((a, 0), (C1, 0), (C1 + 0.1, 2)), zears=1, zglow=1,
          zcast=K((a, 0), (C1 - 0.25, 0), (C1, 1, 'back'), (C1 + 0.5, 0.4), (C2 - 0.25, 0.4), (C2, 1, 'back'), (C2 + 0.6, 0.5)),
          zs1=K((a, 0), (C1, 0), (H1, 1)), zs1T=[N1P[0], N1P[1], N1P[2] + 0.1], zsB1=K((a, 0), (H1, 0), (H1 + 0.7, 1)), n1Hit=K((a, 0), (H1, 0), (H1 + 0.6, 1)), n1Down=K((a, 0), (H1 + 0.1, 0), (H1 + 0.7, 1, 'in')), n1Fear=K((a, 0), (PUF + 0.3, 0), (PUF + 0.5, 1)),
          zs2=K((a, 0), (C2, 0), (H2, 1)), zs2T=[N2P[0], N2P[1], N2P[2] + 0.1], zsB2=K((a, 0), (H2, 0), (H2 + 0.7, 1)), n2Hit=K((a, 0), (H2, 0), (H2 + 0.6, 1)), n2Down=K((a, 0), (H2 + 0.1, 0), (H2 + 0.7, 1, 'in')), n2Fear=K((a, 0), (H1 + 0.2, 0), (H1 + 0.4, 1)),
          n1Atk=K((a, 0.6), (PUF + 0.4, 0)), tilt23=0.8)
ZP8 = PZ(ZU8, 1.0)
FGZ = ((ZP8[0] + N1P[0]) / 2, (ZP8[1] + N1P[1]) / 2, ZP8[2] + 0.2); json.dump([round(v, 3) for v in FGZ], open(os.path.join(EP, 'fgz.json'), 'w'))
dcut(a, K3((0, A(*FGZ, 270, 600, 54), 54, None), (C1 - a, A(*FGZ, 270, 600, 62), 62, 'sine'), (H2 + 0.6 - a, A(*FGZ, 270, 600, 58), 58, 'sine'), (f7 - a, A(*FGZ, 270, 600, 54), 54, 'sine')), M(SPELL), cy=860,
     shakes=[[round(H1 - a, 2), 10], [round(H2 - a, 2), 12]])
fx(PUF, 'whoosh'); fx(PUF + 0.05, 'growl_low'); fx(C1, 'zap'); fx(H1, 'boom'); flash(H1, 0.45); fx(H1 + 0.7, 'thud'); fx(C2, 'zap'); fx(H2, 'boom'); flash(H2, 0.55); fx(H2 + 0.7, 'thud'); fx(H2 + 1.1, 'hush')
SPEC1 = H1; SPEC2 = H2

# ================================================================== take 8 · TWO KNIGHTS CAME IN. NONE CAME OUT.
a = start[8] - 0.06; f8 = start[9] - 0.06
AFT8 = M(NIGHT, KNS, SH, ZT, padv=1, n1Down=1, n2Down=1, n1A=K((a, 1), (W(8, 4), 1), (f8, 0)), n2A=K((a, 1), (W(8, 4), 1), (f8, 0)), zcast=0.3, zmouth=2, zears=1, zglow=1, zAura=0.3, tilt23=0.8)
dcut(a, K3((0, A(*FGZ, 270, 600, 60), 60, None), (f8 - a, A(*FGZ, 270, 600, 48), 48, 'out')), M(AFT8), cy=860)
fx(a, 'hush'); fx(W(8, 4), 'heart')

# ================================================================== take 9 · EIGHT NIGHTS. 15 HEROES. NOT A SINGLE ONE MADE IT OUT. 92 DAYS UNTIL THE LEGENDARY HERO.
a = start[9] - 0.06; f9 = start[10] - 0.06
dcut(a, K3((0, A(*LABC, 270, 580, 13.5), 13.5, None), (f9 - a, A(*LABC, 270, 580, 12.5), 12.5, 'sine')), M(BASE8, ZH, SH, lbT=0.6, dgLk=0.9, tilt23=1.2), cy=820, wide=True)
cards.append({'type': 'pill', 't0': round(W(9, 2) - 0.05, 2), 't1': round(W(9, 11) - 0.1, 2), 'y': 250, 'text': '15 HEROES', 'sub': 'NONE CAME OUT', 'border': '#ff4a3a', 'color': '#ff6a4a'})
cards.append({'type': 'herobox', 't0': round(W(9, 11) - 0.05, 2), 't1': round(f9 - 0.1, 2), 'y': 300, 'from': 93, 'to': 92, 'flipAt': round(W(9, 12) - W(9, 11) + 0.05, 2), 'label': 'THE LEGENDARY HERO', 'unit': 'DAYS LEFT'})
fx(a, 'hush'); fx(W(9, 2), 'pop'); fx(W(9, 12), 'impact'); fx(W(9, 12) + 0.05, 'heart')

# ================================================================== take 10 · TONI'S MAGIC STUDY ROOM IS COMING. BUT FIRST... WHAT DO WE BUILD NEXT? YOU DECIDE. COMMENT BELOW. THE MOST LIKED COMMENT WINS!
a = start[10] - 0.06; c = W(10, 8) - 0.08
dcut(a, K3((0, A(*ZRC, 270, 700, 54), 54, None), (D - a, A(*ZRC, 270, 700, 62), 62, 'sine')), M(BASE8, ZH, SH, zcast=K((a, 0.3), (W(10, 1) - 0.2, 0.3), (W(10, 1) + 0.1, 1, 'back'), (c, 0.6)), zmouth=2, zears=1, zglow=1, zAura=0.5, dgHeart=1, tilt23=0.5), cy=880)
cards.append({'type': 'pill', 't0': round(a + 0.1, 2), 't1': round(c - 0.1, 2), 'y': 240, 'text': 'THE MAGIC STUDY ROOM', 'sub': "COMING SOON · @TONIJOSHA'S IDEA", 'border': '#a07cff', 'color': '#c8a8ff'})
cards.append({'type': 'vote', 't0': round(c + 0.05, 2), 't1': round(W(10, 21) - 0.1, 2), 'y': 210, 'l1': 'WHAT DO WE BUILD NEXT?', 'l2': '*YOU DECIDE*', 'pill': 'MOST LIKED COMMENT WINS'})
fx(a, 'riser'); fx(W(10, 1), 'chime'); fx(c, 'pops'); fx(W(10, 13), 'pop')
ec = W(10, 21)
cards.append({'type': 'endcard', 't0': round(ec, 2), 't1': D + 0.5, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 9', 'pill': 'FOLLOW FOR DAY 9'})
flash(ec, 0.6); fx(ec, 'impact'); fx(ec, 'boom'); fx(round(D - 0.03, 2), 'cut')
for k in (2, 3, 4, 9, 10): fx(start[k] - 0.06, 'whoosh')
e = c

# ------------------------------------------------------------------ the heartbeat of the dungeon (soft, under the end)
BEAT = 60 / 104; beats = []
tt = 0.0
while tt < D + 2: beats.append(round(tt, 3)); tt += 2 * BEAT
def phase(t):
    i = max(0, sum(1 for b_ in beats if b_ <= t + 1e-9) - 1); nxt = beats[i + 1] if i + 1 < len(beats) else beats[i] + 2 * BEAT
    return round(i + min(0.999, max(0.0, (t - beats[i]) / (nxt - beats[i]))), 4)
for b_ in beats:
    if start[10] - 0.06 <= b_ <= D - 1: fx(b_, 'heart')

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

H0 = round(start[3] - 0.06, 2)
NIGHT0 = round(start[5] - 0.06, 2)
ep = {
    'name': 'Infinite Dungeon · Day 8 · The goblin shaman', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'hud': {'from': H0, 'to': round(W(10, 8) - 0.05, 2), 'day': 8, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN SHAMAN', 'evoMax': 2000, 'evoUnit': 'XP', 'builds': 10, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 113], [round(W(4, 5), 2), 113], [round(W(4, 8) + 0.3, 2), 116]],
            'clock': holds([[H0, '7:10 AM'], [round(NIGHT0 - 0.04, 2), '7:40 AM'], [NIGHT0, '11:59 PM'], [round(NIGHT0 + 1.2, 2), '12:00 AM'], [D, '12:24 AM']]),
            'villagers': [[0, 16]], 'houses': [[0, 10]], 'dragon': [[0, 93], [round(W(9, 12), 2), 93], [round(W(9, 12) + 0.05, 2), 92]], 'dragonPulse': [round(W(9, 12), 2)], 'rules': [[0, 4]],
            'deltas': [{'t0': round(W(4, 5), 2), 'text': '+3 XP', 'color': '#b98cff'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 88, 'key': 'D', 'sections': [[0, 'ambient'], [round(e, 2), 'ambient']]},
              'cave': [[round(start[3] - 0.06, 2), round(start[5] - 0.06, 2)], [round(start[5] + 1.5, 2), round(start[9] - 0.06, 2)]],
              'sfx': sorted([s_ for s_ in sfx if s_[1]]), 'voice': [] if SYNTH else [[f'voice/tight-{k:02d}.wav', start[k]] + ([VGAIN[k]] if k in VGAIN else []) for k in range(1, NT + 1) if k not in SKIP]},
}
os.makedirs(EP, exist_ok=True)
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('SYNTH (no voice yet)' if SYNTH else 'voice', '· duration', D, '· shots', len(shots), f'· change {SPEC0:.1f} s, spells {SPEC1:.1f} s / {SPEC2:.1f} s ({100 * SPEC2 / D:.0f}%)', '· takes', {k: start[k] for k in start})
