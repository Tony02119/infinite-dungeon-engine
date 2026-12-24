"""Infinite Dungeon · Day 5 — "Ginger", cut on the voice (14 ElevenLabs takes in episodes/dungeon5/voice, sped up 5%).
Votes of Day 4: Instagram @that_one_ginger__, "Zero gets a golem friend, who gets upgrades with each hero defeated, and I'm zeros best friend" (254 likes);
TikTok (name: emojis only), "make him a stand user" (19 likes). Followers: Instagram 23,876 (+89), TikTok 2,350 (+3): +92 XP, 910 / 1,000.
Shares of Day 4 (Instagram): 112, so 78 + 112 = 190: one new skeleton, 90 / 100 towards the next. Legendary Hero: 95 days.
Producer's choices (26 Nov 2026): Zero leaves the dungeon, carves a rock and a magic circle and makes the golem (Ginger); night 5: two dwarves.
Zero's spirit is an original design (a giant Zero of golden light with a golden pick). Hidden clue: the urn of ashes is empty (0.55 s).
"""
import json, math, os, sys
def M(*ds, **kw):
    o = {}
    for d_ in ds: o.update(d_)
    o.update(kw); return o

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'dungeon5'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from dg_path import U as PU, at as PAT
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
WD = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'words.json'))).items()}
E23 = json.load(open(os.path.join(ROOT, 'episodes', 'day23', 'episode.json'))); ALL, DATA = E23['set'], E23['data']
SKIP = set()
NT = 14
GAP = {k: 0.24 for k in range(1, NT + 1)}; GAP.update({1: 0.3, 2: 0.3, 4: 0.3, 6: 0.3, 9: 0.3, 10: 0.2, 11: 0.5, 12: 0.3, 14: 0.0})
VGAIN = {3: 1.15, 10: 1.75}
start, t = {}, 0.15
for k in range(1, NT + 1):
    start[k] = round(t, 3); t += PH[k]['dur'] + GAP[k]
W = lambda k, i: round(start[k] + WD[k][i][1], 3)
WE = lambda k, i: round(start[k] + WD[k][i][2], 3)
VOICE_END = start[NT] + PH[NT]['dur']; D = round(VOICE_END + 2.0, 2)
PI = math.pi

# ------------------------------------------------------------------ captions: (text, number of spoken words)
CAPS = {
    1: [("THIS GOBLIN\nIS *ZERO*,", 4), ("AND *YOU* BUILD\nHIS DUNGEON.", 5), ("EVERY DAY,", 2), ("YOUR TOP COMMENTS", 3), ("ON *INSTAGRAM*", 2), ("AND *TIKTOK*", 2), ("EACH BUILD\n*ONE THING*.", 4), ("TODAY,\nYOU GAVE HIM", 4), ("A *BEST FRIEND*.", 3), ("AND TONIGHT,", 2), ("!TWO DWARVES!\nCAME", 3), ("TO !BREAK! IT.", 3)],
    2: [("YOU *VOTED*.", 2), ("ON *INSTAGRAM*,", 2), ("GINGER ASKED\nFOR A *GOLEM FRIEND*", 6), ("WHO GETS STRONGER", 3), ("WITH EVERY\nHERO DEFEATED.", 4), ("*254* OF YOU", 7), ("AGREED.", 1), ("ON *TIKTOK*,", 2), ("SOMEONE ASKED", 2), ("TO MAKE HIM", 3), ("A *STAND USER*.", 3), ("SO, GINGER...", 2), ("THIS ONE'S\n*YOURS*.", 3)],
    3: [("SO ZERO DID\nSOMETHING *NEW*.", 5), ("HE *LEFT*\nTHE DUNGEON.", 4), ("HE FOUND\nTHE *BIGGEST ROCK*", 5), ("ON THE MOUNTAIN...", 3), ("*CARVED* IT...", 2), ("AND DREW\nA *CIRCLE*", 4), ("AROUND IT.", 2)],
    4: [("*GREEN FIRE*.", 2), ("CRACKS.", 1), ("MOSS.", 1), ("AND THE ROCK...", 3), ("OPENED ITS *EYES*.", 3), ("MEET *GINGER*.", 2), ("ZERO'S\n*BEST FRIEND*.", 3), ("EVERY HERO\nHE BEATS", 4), ("MAKES HIM\n*STRONGER*.", 3)],
    5: [("AND *TIKTOK'S* WISH?", 3), ("SOMETHING NOW", 2), ("LIVES *INSIDE* ZERO.", 3), ("IT ONLY\nCOMES OUT...", 4), ("WHEN HE'S\n!SCARED!.", 3)],
    6: [("AND *92* OF YOU\nJOINED.", 6), ("THAT'S *910 XP*", 6), ("FOR *ZERO*.", 2), ("ONLY *90*\nTO GO.", 4), ("YOU SHARED\nDAY 4", 4), ("*112* TIMES...", 5), ("SO ONE MORE\n*SKELETON*", 4), ("JOINED\nTHE PATROL.", 3)],
    7: [("THEN...\n!MIDNIGHT!.", 2), ("*TWO DWARVES*.", 2), ("CARRYING\nTHE ONE THING", 4), ("A GOLEM FEARS...", 3), ("!WAR HAMMERS!.", 2)],
    8: [("THEY WALKED AROUND\nTHE *TRAPDOOR*.", 5), ("THEY JUMPED OVER\n*MOTO'S STONE*.", 5), ("THEY !SMASHED!\nTHE SKELETONS...", 4), ("AND KEPT GOING.", 3)],
    9: [("AT THE HEART'S DOOR,", 4), ("*GINGER*\nWAS WAITING.", 3), ("THE FIRST DWARF\n!SWUNG!...", 4), ("AND GINGER\n*CAUGHT* THE HAMMER.", 5), ("ONE *PUNCH*.", 2), ("ONE *UPGRADE*.", 2)],
    10: [("BUT THE SECOND\nDWARF", 4), ("SLIPPED PAST HIM...", 3), ("STRAIGHT\nTO *ZERO*.", 3), ("AND ZERO WAS", 3), ("VERY, VERY\n!SCARED!.", 3)],
    11: [("THEN IT\n*CAME OUT*.", 4), ("A *GIANT ZERO*,", 3), ("MADE OF\n*GOLDEN LIGHT*...", 4), ("AND IT HIT\nEVEN HARDER", 5), ("THAN *GINGER*.", 2)],
    12: [("TWO DWARVES.", 2), ("TWO *UPGRADES*.", 2), ("ZERO HUGGED\nHIS *BEST FRIEND*...", 5), ("AND GINGER\nHUGGED BACK.", 4), ("*GENTLY*.", 1)],
    13: [("FIVE NIGHTS.", 2), ("*11* HEROES.", 2), ("!NONE! CAME OUT.", 3), ("*95 DAYS*", 3), ("UNTIL THE\n!LEGENDARY HERO!.", 4)],
    14: [("WHAT DO WE\n*BUILD NEXT*?", 5), ("YOU *DECIDE*,", 2), ("ON *INSTAGRAM*\nAND *TIKTOK*.", 4), ("DAY 6 STARTS...", 3), ("!NOW!!", 1)],
}
caps = []
for k in range(1, NT + 1):
    if k in SKIP: continue
    assert sum(n for _, n in CAPS[k]) == len(WD[k]), (k, sum(n for _, n in CAPS[k]), len(WD[k]))
    idx = 0
    for j, (txt, n) in enumerate(CAPS[k]):
        t0 = W(k, idx) - 0.04
        t1 = W(k, idx + n) - 0.04 if j + 1 < len(CAPS[k]) else min(start[k + 1] - 0.04 if k < NT else D - 1.45, WE(k, idx + n - 1) + 0.6)
        caps.append({'t0': round(t0, 2), 't1': round(t1, 2), 'text': txt}); idx += n


# ------------------------------------------------------------------ helpers
C30, S30 = 0.8660254, 0.5
cuts, cards, sfx, flashes = [], [], [], []
def A(X, Y, Z, sx, sy, IS):
    p, q = (sx - 270) / (C30 * IS), (sy - 480) / (S30 * IS); return [round(X - Z - (p + q) / 2, 3), round(Y - Z - (q - p) / 2, 3)]
def K3(*ks): return [[round(t_, 3), p_[0], p_[1], z_] + ([e_] if e_ else []) for t_, p_, z_, e_ in ks]
def cut(t0, cam, **kw): cuts.append((round(t0, 3), cam, kw))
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
WIDE = A(0, 0, -6, 270, 250, 6.3)
def PZ(u, dz=0.0): p_ = PAT(u); return (p_[0], p_[1], p_[2] + dz)
PLAT = [{'text': 'INSTAGRAM', 'col': '#ff7ac0'}, {'text': 'TIKTOK', 'col': '#5ef2ff'}]
C5, C3, C2, C1, END, CAVEU = PU(5, 45), PU(3, 45), PU(2, 45), PU(1, 45), PU('end'), PU('cave')


# ------------------------------------------------------------------ the state at the end of Day 4
FULL = dict(dgDoor=1, dgStair=1, dgVault=1, dgVGold=1, dgVTop=1, dgGold=0, dgEngr=0.5, dgCoin1=1, dgPit=1, slN=3, pitJunk=1, pitBones=0, dgArrow=1, peye=1)
NU = C3 + 6.0; SP = list(PAT(NU)); NEC = dict(nu=NU, ndir=-1)
def inward(u, d):
    q = PAT(u); v = (-6 - q[0], -6 - q[1]); L = math.hypot(*v); return (round(q[0] + v[0] / L * d, 3), round(q[1] + v[1] / L * d, 3), q[2])
PF = C3 + 1.0; PG4 = 1.1; KSH = list(PAT(END - 1.3)); URN = [-15.95, -2.6, VZ]
B4 = M(FULL, NEC, sumP=SP, sumDraw=1, pu=PF, pN=4, pGap=PG4, pdir=-1, kshP=KSH, urnP=URN)     # the necromancer on his circle, the patrol, the knight's shield, the urn
PC5 = (-1.7, -1.7, -11.9); HC5 = (-2.04, -2.04, -9.86)
SEC3 = lambda IS, sy=560: A(*PZ(C3 + 3.0, 0.8), 270, sy, IS)
SEC2 = lambda IS, sy=540: A(-2.6, -2.6, -40.6, 270, sy, IS)
ZT = C3 - 1.0; ZP = PZ(ZT, 0.88)
RK = (-6.6, -6.4, 0.0); GR = dict(gx=RK[0], gy=RK[1], gz=0.0)                    # the biggest rock, outside, by the cave
GZ = (-6.3, -2.9, LZ); GDOOR = dict(gx=GZ[0], gy=GZ[1], gz=GZ[2])                  # Ginger, guarding the door of the Heart room (on the ledge)
ZL = dict(zx=-5.75, zy=-4.5, zz=LZ, zf=-1)                                          # Zero, on the ledge
GIN = M(B4, GDOOR, gf=-1, gAwake=1, gCarve=1)                                       # after take 4
DOOR = PAT(END - 1.0); DOORC = (DOOR[0], DOOR[1], DOOR[2] + 1.0)
ROOMC = lambda IS, sy=560: A(-5.95, -3.2, -59.8, 270, sy, IS)                      # the ledge: door, Ginger, Zero
def ring(th, r=1.55): return (round(RK[0] + r * math.cos(th), 3), round(RK[1] + r * math.sin(th), 3))
def fdir(th): return 1 if -(math.sin(th) + math.cos(th)) > 0 else -1
def bounce(*ts): return K(*[(ts[0] - 1.0, 1)] + [kk for T_ in ts for kk in ((T_, 1), (T_ + 0.05, 0.92), (T_ + 0.3, 1.08, 'back'), (T_ + 0.6, 1, 'sine'))])

# ================================================================== take 1 · THIS GOBLIN IS ZERO, AND YOU BUILD HIS DUNGEON. EVERY DAY, YOUR TOP COMMENTS ON INSTAGRAM AND TIKTOK EACH BUILD ONE THING. TODAY, YOU GAVE HIM A BEST FRIEND. AND TONIGHT, TWO DWARVES CAME TO BREAK IT!
t1b = W(1, 4) - 0.08; t1c = W(1, 9) - 0.08; t1d = W(1, 22) - 0.08; t1e = W(1, 29) - 0.08
ZHEAP = dict(zx=-9.5, zy=-4.6, zz=VZ + 3.0); ZHH = (-9.5, -4.6, VZ + 3.88)           # Zero on the top of the big heap, like Day 2
dcut(0.0, K3((0, A(*ZHH, 270, 600, 96), 96, None), (t1b, A(*ZHH, 270, 600, 108), 108, 'sine')), M(GIN, ZHEAP, zf=1, zmouth=2, zears=0.9, zglow=1, zwig=1, tilt23=0.4,
     dgLab=[{'x': ZHH[0], 'y': ZHH[1], 'z': ZHH[2] + 0.4, 'text': 'ZERO', 'sub': 'THE GOBLIN', 't0': round(W(1, 3) - 0.03, 2), 'dx': 92, 'dy': -40, 'size': 40, 'col': '#8fd45a'}]), cy=830, hud=False)
fx(0.0, 'impact'); fx(0.0, 'coins'); fx(W(1, 3), 'pop')
dcut(t1b, K3((0, A(*ZHH, 270, 600, 108), 108, None), (t1c - t1b, WIDE, 6.3, 'inout')), M(GIN, ZHEAP, zf=1, zmouth=2, zears=0.9, tilt23=g(t1b, t1c, 0.4, 2.2)), cy=780, hud=False)
fx(t1b, 'whoosh'); fx(t1b + 0.3, 'wind')
dcut(t1c, K3((0, WIDE, 6.3, None), (t1d - t1c, A(0, 0, -6, 270, 250, 6.7), 6.7, 'sine')), M(GIN, dgGhost=g(W(1, 15) - 0.1, W(1, 17) + 0.4, 0, 2), dgQ=1, dgGmax=2, dgOrd=0, dgGLab=PLAT, tilt23=2.2), cy=790, hud=False, wide=True)
fx(W(1, 15), 'pop'); fx(W(1, 17), 'pop')
ZH = dict(zx=GZ[0] + 0.55, zy=GZ[1] - 0.55, zz=LZ, zf=-1)
dcut(t1d, K3((0, ROOMC(58), 58, None), (t1e - t1d, ROOMC(66), 66, 'inout')), M(GIN, ZH, gf=1, gSmile=1, gHug=K((t1d, 0), (W(1, 27), 0), (W(1, 28) + 0.3, 0.7, 'out')), zhug=K((t1d, 0), (W(1, 26), 0), (W(1, 27), 1, 'out')), zmouth=2, zears=1, zwig=1, tilt23=0.8), cy=840, hud=False)
fx(W(1, 27), 'chime'); fx(W(1, 28), 'stone')
DQ = CAVEU - 4.0
dcut(t1e, K3((0, A(*PZ(DQ - 1.5, 0.8), 270, 520, 46), 46, None), (start[2] - 0.06 - t1e, A(*PZ(DQ - 0.4, 0.8), 270, 520, 56), 56, 'sine')), M(GIN, wu=g(t1e, start[2], DQ - 1.4, DQ), wGap=1.3, wrun=0.4, wSw1=K((t1e, 0), (W(1, 35) - 0.3, 0), (W(1, 35), 0.5, 'out')), tilt23=1.2), cy=800, hud=False)
fx(t1e, 'hush'); fx(t1e + 0.2, 'steps'); fx(W(1, 35), 'clink')

# ================================================================== take 2 · YOU VOTED. ON INSTAGRAM, GINGER ASKED FOR A GOLEM FRIEND WHO GETS STRONGER WITH EVERY HERO DEFEATED. 254 OF YOU AGREED. ON TIKTOK, SOMEONE ASKED TO MAKE HIM A STAND USER. SO, GINGER... THIS ONE'S YOURS.
a = start[2] - 0.06; b = W(2, 35) - 0.08; f2 = start[3] - 0.06
scut(a, b, *ZP, 270, 600, 70, 80, M(B4, zu=ZT, zlooky=-1, zears=0.6, zlook=0.2, tilt23=0.4), cy=830, hud=False)
cards.append({'type': 'mlc', 't0': round(a + 0.1, 2), 't1': round(W(2, 2) - 0.1, 2), 'y': 230, 'text': 'A GOLEM FRIEND', 'head': 'MOST LIKED ON INSTAGRAM'})
cards.append({'type': 'comment', 't0': round(W(2, 2) - 0.08, 2), 't1': round(W(2, 25) - 0.12, 2), 'y': 228, 'user': 'that_one_ginger__', 'text': 'Zero gets a golem friend, who gets upgrades with each hero defeated, and I’m zeros best friend', 'likes': 254, 'plat': 'INSTAGRAM', 'platCol': '#ff7ac0'})
cards.append({'type': 'comment', 't0': round(W(2, 25) - 0.08, 2), 't1': round(b - 0.1, 2), 'y': 228, 'user': '\U0001F636‍\U0001F32B️\U0001F94A', 'text': 'make him a stand user', 'likes': 19, 'plat': 'TIKTOK', 'platCol': '#5ef2ff'})
fx(a + 0.3, 'pop'); fx(W(2, 2), 'pop'); fx(W(2, 23), 'chime'); fx(W(2, 25), 'pop')
scut(b, f2, *ZP, 270, 600, 118, 132, M(B4, zu=ZT, zmouth=K((b, 0), (W(2, 37), 0), (W(2, 37) + 0.02, 2)), zears=1, zwig=1, zpick=g(W(2, 38), W(2, 39), 0, 1), zsw=0.8, tilt23=0.4), cy=830, hud=False)
fx(W(2, 36), 'chime'); fx(W(2, 39), 'shing')

# ================================================================== take 3 · SO ZERO DID SOMETHING NEW. HE LEFT THE DUNGEON. HE FOUND THE BIGGEST ROCK ON THE MOUNTAIN... CARVED IT... AND DREW A CIRCLE AROUND IT.
a = start[3] - 0.06; b = W(3, 9) - 0.08; c = W(3, 14) - 0.08; d = W(3, 19) - 0.08; f3 = start[4] - 0.06
MOUTH = PAT(CAVEU - 0.6); CAVEC = (MOUTH[0] + 1.2, MOUTH[1] + 1.2, 0.9)
Z0u, Z1u = CAVEU + 2.2, CAVEU - 1.2
dcut(a, K3((0, A(*CAVEC, 270, 560, 50), 50, None), (b - a, A(*CAVEC, 270, 560, 56), 56, 'inout')), M(B4, zu=g(a + 0.3, b, Z0u, Z1u, 'inout'), zrun=K((a, 0.4), (b - 0.2, 0.4), (b, 0)), zlook=K((a, 0), (b - 0.4, 0), (b, 1)), zlooky=K((a, 0), (b - 0.4, 0), (b, -0.8)), zmouth=K((a, 0), (b - 0.5, 0), (b - 0.48, 1)), zears=0.4, tilt23=0.8), cy=820)
fx(a, 'wind'); fx(a + 0.4, 'steps'); fx(W(3, 6), 'wind')
P1 = PAT(Z1u); ZRK = (RK[0] + 1.35, RK[1] + 1.35)
ARR = c - 0.35
ZWALK = dict(zx=K((b, P1[0]), (ARR, ZRK[0], 'inout')), zy=K((b, P1[1]), (ARR, ZRK[1], 'inout')), zz=0.0, zrun=K((b, 0.3), (ARR - 0.15, 0.3), (ARR, 0)), zf=-1)
MIDR = ((RK[0] + P1[0]) / 2, (RK[1] + P1[1]) / 2, 1.0)
dcut(b, K3((0, A(*MIDR, 270, 560, 40), 40, None), (c - b, A(RK[0], RK[1], 1.1, 270, 560, 46), 46, 'inout')), M(B4, GR, ZWALK, gf=1, gCarve=0, gAwake=0, zlooky=K((b, 0), (ARR - 0.1, 0), (ARR + 0.2, -1)), zmouth=K((b, 0), (ARR, 0), (ARR + 0.02, 1)), zears=K((b, 0.3), (ARR, 0.3), (ARR + 0.2, 1)),
     dgLab=[{'x': RK[0], 'y': RK[1], 'z': 2.3, 'text': 'THE BIGGEST ROCK', 't0': round(W(3, 12), 2), 'dx': 0, 'dy': -60, 'size': 26, 'col': '#ffd43b'}]), cy=820)
fx(b, 'steps'); fx(b + 0.8, 'steps'); fx(ARR + 0.1, 'squeak')
NCH = int((W(3, 19) - c) / 0.36)
dcut(c, K3((0, A(RK[0], RK[1], 1.1, 270, 560, 46), 46, None), (d - c, A(RK[0], RK[1], 1.1, 270, 560, 52), 52, 'sine')), M(B4, GR, zx=ZRK[0], zy=ZRK[1], zz=0.0, zf=-1, gf=1, gCarve=g(c + 0.2, W(3, 19) + 0.15, 0.0, 1.0), gChip=K((c, 0), (c + 0.2, 1), (W(3, 19), 1), (W(3, 19) + 0.2, 0)), gAwake=0,
     zpick=K((c, 0), (c + 0.15, 1), (W(3, 19) + 0.1, 1), (W(3, 19) + 0.3, 0)), zsw=g(c + 0.2, c + 0.2 + NCH * 0.36, 0, NCH), zmouth=2, zears=0.6), cy=820, shakes=[[round(0.3 + 0.36 * i, 2), 2] for i in range(NCH)])
for i in range(NCH): fx(c + 0.3 + 0.36 * i, 'stone' if i % 2 else 'clink')
fx(W(3, 19), 'thud')
R0 = 1.55; TH0 = PI * 0.25; NL = 28; LAP = [(d + 0.3 + (f3 - 0.25 - d - 0.3) * i / NL, TH0 - 2 * PI * i / NL) for i in range(NL + 1)]
ZS3 = dict(zx=K(*[(d, ZRK[0])] + [(t_, ring(th)[0]) for t_, th in LAP]), zy=K(*[(d, ZRK[1])] + [(t_, ring(th)[1]) for t_, th in LAP]), zz=0.0,
           zf=K(*[(d, -1)] + [(t_, -fdir(th)) for t_, th in LAP[:-1]] + [(f3, -1)]), zrun=K((d, 0), (d + 0.3, 0.45), (f3 - 0.3, 0.45), (f3, 0)), zchalk=1, zmouth=2, zears=0.5)
dcut(d, K3((0, A(RK[0], RK[1], 1.1, 270, 560, 52), 52, None), (f3 - d, A(RK[0], RK[1], 0.9, 270, 560, 38), 38, 'inout')), M(B4, GR, ZS3, gf=1, gCarve=1, gAwake=0, gcP=list(RK), gcDraw=g(d + 0.3, f3 - 0.25, 0, 1)), cy=820)
fx(d + 0.3, 'stone'); fx(d + 1.0, 'stone')

# ================================================================== take 4 · GREEN FIRE. CRACKS. MOSS. AND THE ROCK... OPENED ITS EYES. MEET GINGER. ZERO'S BEST FRIEND. EVERY HERO HE BEATS MAKES HIM STRONGER.
a = start[4] - 0.06; b = W(4, 4) - 0.08; EYES = W(4, 7); c = W(4, 10) - 0.08; d = W(4, 15) - 0.08; f4 = start[5] - 0.06
ZBK = ring(TH0 + 0.0, 2.6)
OUT4 = dict(gcP=list(RK), gcDraw=1, zx=K((a, ring(TH0)[0]), (a + 0.4, ZBK[0], 'out')), zy=K((a, ring(TH0)[1]), (a + 0.4, ZBK[1], 'out')), zz=0.0, zf=-1)
dcut(a, K3((0, A(RK[0], RK[1], 0.9, 270, 560, 38), 38, None), (b - a, A(RK[0], RK[1], 1.2, 270, 560, 42), 42, 'sine')), M(B4, GR, OUT4, gf=1, gCarve=1, gcFire=K((a, 0), (a + 0.3, 1, 'out')), gcSmoke=g(W(4, 1), b + 1.0, 0, 0.8), gFire=K((a, 0), (W(4, 2) - 0.1, 0), (W(4, 2) + 0.3, 1)), gAwake=K((a, 0), (W(4, 3) - 0.1, 0), (W(4, 3) + 0.4, 0.35)),
     zfear=K((a, 0), (a + 0.05, 1)), zbang=K((a, 0), (a + 0.1, 1), (b, 1), (b + 0.1, 0)), zmouth=3, zears=-0.8), cy=820, shakes=[[0.05, 4]])
fx(a, 'ignite'); fx(a + 0.05, 'zap'); fx(a + 0.1, 'squeak'); fx(W(4, 2), 'stone'); fx(W(4, 3), 'whoosh'); flash(a, 0.25)
HEAD = (RK[0], RK[1], 2.05)
dcut(b, K3((0, A(*HEAD, 270, 520, 70), 70, None), (c - b, A(*HEAD, 270, 520, 96), 96, 'inout')), M(B4, GR, OUT4, gf=1, gCarve=1, gcFire=g(b, c, 1, 0.3), gFire=g(b, c, 1, 0.2), gAwake=K((b, 0.35), (EYES - 0.05, 0.35), (W(4, 9) + 0.2, 1, 'out')), gLook=K((b, 0), (W(4, 9), 0), (W(4, 9) + 0.3, 0.8))), cy=840)
fx(EYES, 'growl'); fx(W(4, 9), 'chime'); flash(W(4, 9), 0.15)
ZNEXT = (RK[0] + 0.95, RK[1] + 0.95)
dcut(c, K3((0, A(RK[0] + 0.4, RK[1] + 0.4, 1.3, 270, 560, 58), 58, None), (d - c, A(RK[0] + 0.4, RK[1] + 0.4, 1.3, 270, 560, 64), 64, 'sine')), M(B4, GR, gcP=list(RK), gcDraw=1, gcFire=0.2, gf=1, gCarve=1, gAwake=1, gSmile=1, gLook=0.8,
     zx=K((c, ZBK[0]), (c + 0.6, ZNEXT[0], 'inout')), zy=K((c, ZBK[1]), (c + 0.6, ZNEXT[1], 'inout')), zz=0.0, zf=-1, zrun=K((c, 0.6), (c + 0.55, 0.6), (c + 0.6, 0)), zhug=K((c, 0), (W(4, 13), 0), (W(4, 13) + 0.3, 1, 'out')), zmouth=2, zears=1, zwig=1,
     gHug=K((c, 0), (W(4, 14), 0), (W(4, 14) + 0.4, 0.6, 'out')),
     dgLab=[{'x': RK[0], 'y': RK[1], 'z': 2.6, 'text': 'GINGER', 'sub': '@that_one_ginger__', 'subSize': 15, 't0': round(W(4, 11), 2), 'dx': 0, 'dy': -70, 'size': 40, 'col': '#f2913f'}]), cy=840)
fx(W(4, 11), 'chime'); fx(W(4, 11) + 0.05, 'impact'); fx(W(4, 13), 'squeak'); flash(W(4, 11), 0.15)
dcut(d, K3((0, A(RK[0], RK[1], 1.3, 270, 560, 52), 52, None), (f4 - d, A(RK[0], RK[1], 1.3, 270, 560, 60), 60, 'sine')), M(B4, GR, gcP=list(RK), gcDraw=1, gf=1, gCarve=1, gAwake=1, gSmile=1, gPunch=K((d, 0), (W(4, 19) - 0.2, 0), (W(4, 19), 1, 'out'), (W(4, 21), 1), (W(4, 21) + 0.3, 0.3)),
     zx=ZNEXT[0] + 0.5, zy=ZNEXT[1] + 0.5, zz=0.0, zf=-1, zmouth=2, zears=1, zwig=1, zpop=bounce(W(4, 19) + 0.1)), cy=820, shakes=[[round(W(4, 19) - d, 2), 3]])
fx(W(4, 19), 'whoosh'); fx(W(4, 21), 'pop')

# ================================================================== take 5 · AND TIKTOK'S WISH? SOMETHING NOW LIVES INSIDE ZERO. IT ONLY COMES OUT... WHEN HE'S SCARED.
a = start[5] - 0.06; b = W(5, 8) - 0.08; SCARE = W(5, 14); f5 = start[6] - 0.06
ZQ = (ZL['zx'], ZL['zy'], LZ + 0.9)
cards.append({'type': 'pill', 't0': round(a + 0.05, 2), 't1': round(W(5, 3) - 0.1, 2), 'y': 250, 'text': "TIKTOK'S WISH", 'sub': 'MAKE HIM A STAND USER', 'border': '#5ef2ff', 'color': '#5ef2ff'})
dcut(a, K3((0, A(*ZQ, 270, 600, 80), 80, None), (b - a, A(*ZQ, 270, 600, 104), 104, 'inout')), M(GIN, ZL, zmouth=0, zears=0.3, zlooky=K((a, 0), (W(5, 6), 0), (W(5, 7), 0.8)), zlook=K((a, 0), (W(5, 6), 0), (W(5, 7), -0.6)),
     spA=K((a, 0), (W(5, 5) - 0.1, 0), (W(5, 6), 0.3), (W(5, 7) + 0.3, 0.12), (b, 0)), spRise=0.25, spK=2.4), cy=820)
fx(a, 'pop'); fx(W(5, 5), 'riser'); fx(W(5, 6), 'chime')
GB = (-5.8, -2.8)
dcut(b, K3((0, A(*ZQ, 270, 600, 72), 72, None), (f5 - b, A(*ZQ, 270, 600, 62), 62, 'inout')), M(GIN, ZL, gx=K((b, GZ[0]), (SCARE - 0.4, GB[0], 'inout')), gy=K((b, GZ[1]), (SCARE - 0.4, GB[1], 'inout')), gWalk=K((b, 0.8), (SCARE - 0.45, 0.8), (SCARE - 0.4, 0)), gf=1, gPunch=K((b, 0), (SCARE - 0.35, 0), (SCARE - 0.15, 0.4)), gLean=K((b, 0), (SCARE - 0.35, 0), (SCARE - 0.12, 0.1, 'out'), (SCARE + 0.6, 0.1), (SCARE + 1.0, 0, 'inout')),
     zfear=K((b, 0), (SCARE - 0.15, 0), (SCARE, 1), (f5 - 0.5, 1), (f5 - 0.2, 0)), zbang=K((b, 0), (SCARE - 0.1, 0), (SCARE + 0.1, 1), (f5 - 0.5, 1), (f5 - 0.4, 0)), zmouth=K((b, 0), (SCARE - 0.1, 0), (SCARE - 0.08, 3), (f5 - 0.5, 3), (f5 - 0.48, 2)), zf=K((b, -1), (SCARE - 0.1, -1), (SCARE, 1)),
     spA=K((b, 0), (SCARE - 0.1, 0), (SCARE + 0.1, 0.9), (SCARE + 0.6, 0.9), (f5 - 0.3, 0)), spRise=K((b, 0), (SCARE - 0.1, 0), (SCARE + 0.25, 1, 'out')), spF=1, spK=2.6, spMouth=3, gSmile=K((b, 0), (f5 - 0.5, 0), (f5 - 0.48, 1)), tilt23=0.6), cy=820, shakes=[[round(SCARE - b, 2), 6]])
fx(b, 'steps'); fx(SCARE - 0.3, 'stone'); fx(SCARE, 'squeak'); fx(SCARE + 0.02, 'impact'); fx(SCARE + 0.05, 'riser'); flash(SCARE, 0.4)

# ================================================================== take 6 · AND 92 OF YOU JOINED. THAT'S 910 XP FOR ZERO. ONLY 90 TO GO. YOU SHARED DAY 4 A HUNDRED AND TWELVE TIMES... SO ONE MORE SKELETON JOINED THE PATROL.
a = start[6] - 0.06; b = W(6, 6) - 0.08; c = W(6, 18) - 0.08; f6 = start[7] - 0.06
dcut(a, K3((0, WIDE, 6.3, None), (b - a, A(0, 0, -6, 270, 260, 6.9), 6.9, 'sine')), M(GIN, tilt23=2.2), cy=800)
cards.append({'type': 'count', 't0': round(W(6, 1) - 0.05, 2), 't1': round(b - 0.1, 2), 'y': 300, 'n': 92, 'dur': 0.9, 'suffix': '', 'sub': 'NEW FOLLOWERS', 'color': '#8fd45a'})
fx(a, 'wind'); fx(W(6, 1), 'pops')
ZP2 = (ZL['zx'], ZL['zy'], LZ + 0.88)
dcut(b, K3((0, A(*ZP2, 270, 600, 84), 84, None), (c - b, A(*ZP2, 270, 600, 96), 96, 'sine')), M(GIN, ZL, zmouth=2, zears=1, zwig=1, zglow=1, zpop=K((b, 1), (W(6, 11), 1), (W(6, 11) + 0.05, 0.9), (W(6, 11) + 0.35, 1.06, 'back'), (W(6, 11) + 0.7, 1, 'sine')), tilt23=0.4,
     dgLab=[{'x': ZP2[0], 'y': ZP2[1], 'z': ZP2[2] + 0.5, 'text': '+92 XP', 't0': round(W(6, 7) - 0.03, 2), 'dx': 0, 'dy': -96, 'size': 46, 'col': '#8fd45a'}]), cy=760)
cards.append({'type': 'evo', 't0': round(W(6, 14) - 0.05, 2), 't1': round(c - 0.1, 2), 'y': 280, 'head': 'NEXT EVOLUTION', 'sub': '90 XP TO GO', 'count': '910 / 1,000 XP', 'frac': 0.91})
fx(W(6, 7), 'evolve'); fx(W(6, 11), 'chime'); fx(W(6, 14), 'pop'); flash(W(6, 11), 0.2)
PS6 = C3 + 4.5; PQ6 = PZ(PS6 + 1.2, 0.9)
dcut(c, K3((0, A(*PQ6, 270, 560, 46), 46, None), (f6 - c, A(*PQ6, 270, 560, 56), 56, 'sine')), M(GIN, pu=PS6, pN=5, pGap=1.1, pdir=-1, pwalk=0, prise=K((c, 0), (W(6, 28), 0), (W(6, 31) + 0.3, 1, 'out')), nCast=K((c, 0.3), (W(6, 27), 0.3), (W(6, 28), 1)), nWisp=g(W(6, 27), W(6, 31), 0, 1), tilt23=0.8), cy=820)
cards.append({'type': 'count', 't0': round(W(6, 22) - 0.05, 2), 't1': round(W(6, 27) - 0.1, 2), 'y': 280, 'n': 112, 'dur': 0.9, 'suffix': '', 'sub': 'SHARES OF DAY 4'})
cards.append({'type': 'evo', 't0': round(W(6, 31) + 0.3, 2), 't1': round(f6 - 0.1, 2), 'y': 280, 'head': 'NEXT SKELETON', 'sub': '10 SHARES TO GO', 'count': '90 / 100 SHARES', 'frac': 0.9})
fx(W(6, 22), 'pops'); fx(W(6, 28), 'zap'); fx(W(6, 29), 'bones'); fx(W(6, 31), 'chime')

# ================================================================== take 7 · THEN... MIDNIGHT. TWO DWARVES. CARRYING THE ONE THING A GOLEM FEARS... WAR HAMMERS.
a = start[7] - 0.06; b = W(7, 2) - 0.08; c = W(7, 11) - 0.08; f7 = start[8] - 0.06
NIGHT = M(GIN, dgTorch=1)
dcut(a, K3((0, A(-20, -20, 8, 270, 600, 7.0), 7.0, None), (b - a, A(-20, -20, 8, 270, 600, 7.6), 7.6, 'sine')), M(NIGHT, wu=g(a, f7, DQ - 6.0, DQ - 1.0), wGap=1.3, tilt23=2.0), cy=800)
fx(a, 'wind'); fx(W(7, 1), 'bell'); fx(W(7, 1) + 0.1, 'hush')
def wq(t_): return DQ - 6.0 + 5.0 * min(1, max(0, (t_ - a) / (f7 - a)))
p = PZ(wq(b) - 0.65, 0.7); p1 = PZ(wq(c) - 0.65, 0.7)
scut(b, c, *p, 270, 540, 70, 78, M(NIGHT, wu=g(a, f7, DQ - 6.0, DQ - 1.0), wGap=1.3, wrun=0.3,
     dgLab=[{'x': p[0], 'y': p[1], 'z': p[2] + 0.9, 'text': 'TWO DWARVES', 't0': round(W(7, 2), 2), 'dx': 0, 'dy': -130, 'size': 30, 'col': '#ff8a5a'}]), cy=820, end=(*p1, 270, 540))
fx(b, 'steps'); fx(b + 0.7, 'steps')
p = PZ(wq(c), 1.0)
scut(c, f7, *p, 270, 520, 120, 140, M(NIGHT, wu=g(a, f7, DQ - 6.0, DQ - 1.0), wGap=1.3, wrun=0.2, wSw1=K((c, 0), (c + 0.4, 0.42, 'out'))), cy=820)
fx(c, 'shing'); fx(c + 0.4, 'clink')

# ================================================================== take 8 · THEY WALKED AROUND THE TRAPDOOR. THEY JUMPED OVER MOTO'S STONE. THEY SMASHED THE SKELETONS... AND KEPT GOING.
a = start[8] - 0.06; b = W(8, 5) - 0.08; c = W(8, 10) - 0.08; f8 = start[9] - 0.06
dcut(a, K3((0, A(*HC5, 270, 520, 58), 58, None), (b - a, A(*HC5, 270, 520, 64), 64, 'inout')), M(NIGHT, wu=g(a, b, C5 - 1.2, C5 + 2.4), wGap=1.3, wrun=0.4, wSide=K((a, 0), (a + 0.6, 1, 'sine'), (b - 0.5, 1), (b, 0, 'sine')), dgHatchSeam=0.5, slLook=-1, tilt23=0.6), cy=800)
fx(a, 'steps'); fx(a + 0.8, 'steps')
STONE = PAT(C2); H1 = W(8, 7); H2 = H1 + 0.45
def wuk(t_): return C2 - 1.2 + 2.6 * min(1, max(0, (t_ - b) / (c - b)))
dcut(b, K3((0, A(*PZ(C2, 0.6), 270, 540, 60), 60, None), (c - b, A(*PZ(C2, 0.6), 270, 540, 66), 66, 'sine')), M(NIGHT, w1u=g(b, c, C2 - 1.2, C2 + 1.4), w2u=g(b, c, C2 - 2.5, C2 + 0.1), wrun=0.5,
     wHop1=g(H1 - 0.2, H1 + 0.4, 0, 1), wHop2=g(H2 - 0.2, H2 + 0.4, 0, 1), dgPlate=0), cy=820)
fx(H1, 'whoosh'); fx(H1 + 0.4, 'thud'); fx(H2 + 0.4, 'thud'); fx(H2 + 0.5, 'squeak')
SM = W(8, 11); KG = W(8, 15)
FC8 = lambda IS: A(*PZ(C3 + 2.0, 0.8), 270, 560, IS)
dcut(c, K3((0, FC8(40), 40, None), (f8 - c, FC8(46), 46, 'sine')), M(NIGHT, wu=K((c, C3 - 0.5), (SM - 0.1, C3 + 0.6), (KG, C3 + 0.6), (f8, C3 + 4.5)), wGap=1.3, wrun=K((c, 0.5), (SM - 0.1, 0.5), (SM, 0), (KG - 0.1, 0), (KG, 0.6)),
     pu=K((c, PF + 3.0), (SM - 0.1, C3 + 1.6, 'out')), pN=5, pGap=1.0, pdir=-1, padv=1, pflare=1, pStag=0.25, pshat=K((c, 0), (SM, 0), (SM + 0.9, 1)), praise=K((c, 0), (f8 - 0.6, 0), (f8, 0.5)),
     wSw1=K((c, 0), (SM - 0.35, 0.5), (SM, 1), (SM + 0.3, 0.5), (SM + 0.55, 1), (SM + 0.9, 0)), wSw2=K((c, 0), (SM - 0.15, 0.5), (SM + 0.2, 1), (SM + 0.5, 0.5), (SM + 0.75, 1), (SM + 1.1, 0)), nCast=K((c, 0.3), (f8 - 0.6, 0.3), (f8, 1))), cy=820, shakes=[[round(SM - c, 2), 5], [round(SM + 0.55 - c, 2), 4]])
fx(c, 'march'); fx(SM, 'smash'); fx(SM + 0.05, 'bones'); fx(SM + 0.55, 'smash'); fx(SM + 0.6, 'bones'); fx(KG, 'steps'); fx(f8 - 0.5, 'zap')

# ================================================================== take 9 · AT THE HEART'S DOOR, GINGER WAS WAITING. THE FIRST DWARF SWUNG... AND GINGER CAUGHT THE HAMMER. ONE PUNCH. ONE UPGRADE.
a = start[9] - 0.06; b = W(9, 7) - 0.08; SWG = W(9, 10); CAT = W(9, 13); c = W(9, 16) - 0.08; PUN = W(9, 17); UPG = W(9, 19); f9 = start[10] - 0.06
D1 = [-6.75, -2.2, LZ]; D2 = [-6.75, -1.0, LZ]; D1B = [-7.05, -2.35, LZ]; HAMF = [-6.65, -2.45, LZ]
FIGHTR = M(NIGHT, ZL, GDOOR, gf=-1, gAwake=1, gCarve=1, zfear=0.5, zears=-0.4, dgHeart=1)
dcut(a, K3((0, ROOMC(54), 54, None), (b - a, ROOMC(64), 64, 'inout')), M(FIGHTR, w1x=g(a, b, D1B[0] - 1.0, D1B[0], 'out'), w1y=g(a, b, D1B[1] - 0.35, D1B[1], 'out'), w1z=LZ, wf1=1, w2x=g(a, b, D2[0] - 1.0, D2[0], 'out'), w2y=g(a, b, D2[1] - 0.35, D2[1], 'out'), w2z=LZ, wf2=1, wrun=K((a, 0.6), (b - 0.3, 0.6), (b, 0)),
     gLook=K((a, 0), (W(9, 3), 0), (W(9, 5), -1)), gLean=K((a, 0), (W(9, 5), 0), (W(9, 6), 0.06, 'out')), dgLab=[{'x': GZ[0], 'y': GZ[1], 'z': LZ + 2.6, 'text': 'GINGER', 't0': round(W(9, 4), 2), 'dx': 0, 'dy': -50, 'size': 30, 'col': '#f2913f'}]), cy=840)
fx(a, 'heart'); fx(a + 0.2, 'steps'); fx(a + 0.7, 'steps'); fx(W(9, 4), 'growl')
FMID = ((GZ[0] + D1[0]) / 2, (GZ[1] + D1[1]) / 2, LZ + 1.3)
DW2 = dict(w2x=D2[0], w2y=D2[1], w2z=LZ, wf2=1)
LEAP = SWG - 0.25
dcut(b, K3((0, A(*FMID, 270, 560, 78), 78, None), (CAT - b, A(*FMID, 270, 560, 92), 92, 'inout'), (c - b, A(*FMID, 270, 560, 88), 88, 'sine')), M(FIGHTR, DW2, w1x=K((b, D1B[0]), (LEAP, D1[0], 'inout')), w1y=K((b, D1B[1]), (LEAP, D1[1], 'inout')), w1z=LZ, wf1=1, wrun1=K((b, 0.7), (LEAP - 0.1, 0.7), (LEAP, 0)),
     wSw1=K((b, 0), (LEAP - 0.2, 0.1), (LEAP + 0.25, 0.5, 'out'), (CAT - 0.05, 0.6, 'in')), wHop1=K((b, 0), (LEAP, 0), (CAT, 0.5, 'out'), (CAT + 0.35, 1, 'in')), wHam1=K((b, 1), (CAT, 1), (CAT + 0.01, 0)),
     wFear1=K((b, 0), (CAT + 0.15, 0), (CAT + 0.35, 1)), gCatch=K((b, 0), (CAT - 0.3, 0), (CAT, 1, 'out')), gHam=K((b, 0), (CAT, 0), (CAT + 0.01, 1)), gLook=-1), cy=840, shakes=[[round(CAT - b, 2), 6]])
fx(LEAP, 'whoosh'); fx(LEAP + 0.05, 'squeak'); fx(CAT, 'clink'); fx(CAT + 0.02, 'impact'); flash(CAT, 0.3); fx(CAT + 0.4, 'thud'); fx(CAT + 0.5, 'squeak')
WIND = PUN - 0.45
dcut(c, K3((0, A(*FMID, 270, 560, 88), 88, None), (PUN - c, A(*FMID, 270, 560, 96), 96, 'in'), (UPG - 0.2 - c, A(*FMID, 270, 560, 66), 66, 'out'), (f9 - c, A(*FMID, 270, 560, 60), 60, 'sine')),
     M(FIGHTR, DW2, w1x=D1[0], w1y=D1[1], w1z=LZ, wf1=1, wHam1=0, wFear1=1, gHam=K((c, 1), (PUN + 0.25, 1), (PUN + 0.26, 0)), gCatch=K((c, 1), (PUN + 0.2, 1), (PUN + 0.6, 0)), hamP=HAMF, hamA=K((c, 0), (PUN + 0.25, 0), (PUN + 0.26, 1)),
       gPunch=K((c, 0), (WIND, 0), (PUN - 0.08, 0.35, 'out'), (PUN, 0.55, 'in'), (PUN + 0.7, 0.6), (PUN + 1.1, 0)), wFly1=K((c, 0), (PUN, 0), (PUN + 0.75, 1, 'out')), wDown1=K((c, 0), (PUN + 0.6, 0), (PUN + 1.4, 1)), wHit1=K((c, 0), (PUN + 0.62, 0), (PUN + 1.2, 1)),
       gUp=K((c, 0), (UPG - 0.05, 0), (UPG + 0.4, 1, 'out')), gUpFx=K((c, 0), (UPG - 0.05, 0), (UPG + 0.8, 1)),
       zfear=K((c, 0.5), (PUN + 0.3, 0.5), (PUN + 0.5, 0)), zmouth=K((c, 3), (PUN + 0.4, 3), (PUN + 0.42, 2)), zears=K((c, -0.4), (PUN + 0.4, -0.4), (PUN + 0.6, 1)), zwig=K((c, 0), (PUN + 0.5, 0), (PUN + 0.6, 1)), zpop=bounce(PUN + 0.7),
       dgLab=[{'x': GZ[0], 'y': GZ[1], 'z': LZ + 2.6, 'text': '+1 UPGRADE', 't0': round(UPG, 2), 'dx': 0, 'dy': -60, 'size': 32, 'col': '#ffd43b'}]), cy=840, shakes=[[round(PUN - c, 2), 9]])
fx(WIND, 'stone'); fx(PUN - 0.1, 'whoosh'); fx(PUN, 'smash'); fx(PUN + 0.05, 'impact'); flash(PUN, 0.45); fx(PUN + 0.3, 'whoosh'); fx(PUN + 0.75, 'thud'); fx(PUN + 0.3, 'clink'); fx(UPG, 'evolve'); fx(UPG + 0.1, 'chime')

# ================================================================== take 10 · BUT THE SECOND DWARF SLIPPED PAST HIM... STRAIGHT TO ZERO. AND ZERO WAS VERY, VERY SCARED.
a = start[10] - 0.06; b = W(10, 7) - 0.08; f10 = start[11] - 0.06
W2E = (-6.0, -3.85); WP = (-5.75, -3.15); MIDT = a + (b - a) * 0.5
AFTP = dict(w1x=D1[0] - 1.2, w1y=D1[1] + 1.2, w1z=LZ, wDown1=1, hamP=HAMF, hamA=1)
dcut(a, K3((0, ROOMC(58), 58, None), (b - a, A(-5.9, -4.0, -59.9, 270, 560, 66), 66, 'inout')), M(FIGHTR, AFTP, gUp=1, w2x=K((a, D2[0]), (MIDT, WP[0], 'in'), (b, W2E[0], 'out')), w2y=K((a, D2[1]), (MIDT, WP[1], 'in'), (b, W2E[1], 'out')), w2z=LZ,
     wf2=1, wSneak2=K((a, 0), (a + 0.3, 1), (b - 0.2, 1), (b, 0)), wrun2=0.6, gLook=K((a, -1), (MIDT, -1), (MIDT + 0.4, 0.8)), gLean=K((a, 0), (MIDT, 0), (b, -0.05)),
     zfear=K((a, 0.2), (W(10, 6), 0.2), (W(10, 8), 1)), zmouth=K((a, 2), (W(10, 6), 2), (W(10, 6) + 0.02, 1))), cy=840)
fx(a, 'steps'); fx(a + 0.5, 'steps'); fx(a + 1.0, 'steps'); fx(W(10, 7), 'squeak')
ZDW = ((ZL['zx'] + W2E[0]) / 2, (ZL['zy'] + W2E[1]) / 2, LZ + 0.75)
dcut(b, K3((0, A(*ZDW, 270, 580, 84), 84, None), (f10 - b, A(*ZDW, 270, 580, 112), 112, 'inout')), M(FIGHTR, AFTP, gUp=1, w2x=W2E[0], w2y=W2E[1], w2z=LZ, wf2=1, wSw2=K((b, 0), (W(10, 11), 0), (f10, 0.48, 'out')), wFear2=0,
     zfear=1, zbang=K((b, 0), (W(10, 12), 0), (W(10, 12) + 0.1, 1)), zmouth=3, zears=-1, zlook=-0.6, zx=K((b, ZL['zx']), (f10, ZL['zx'] + 0.12, 'out')), zy=K((b, ZL['zy']), (f10, ZL['zy'] - 0.12, 'out'))), cy=820)
fx(W(10, 12), 'squeak'); fx(W(10, 13), 'heart')

# ================================================================== take 11 · THEN IT CAME OUT. A GIANT ZERO, MADE OF GOLDEN LIGHT... AND IT HIT EVEN HARDER THAN GINGER.
a = start[11] - 0.06; OUT = W(11, 2); SL = W(11, 13); f11 = start[12] - 0.06
ZX1 = (ZL['zx'] + 0.12, ZL['zy'] - 0.12)
SPT = (ZX1[0] - 0.45, ZX1[1] + 0.2, LZ + 2.0)
SPEC = SL
dcut(a, K3((0, A(*ZDW, 270, 580, 112), 112, None), (OUT + 0.1 - a, A(*ZDW, 270, 580, 104), 104, 'sine'), (W(11, 9) - a, A(*SPT, 270, 560, 52), 52, 'inout'), (SL - 0.1 - a, A(*SPT, 270, 560, 56), 56, 'sine'), (SL + 0.15 - a, A(*SPT, 270, 580, 62), 62, 'in'), (f11 - a, A(*SPT, 270, 570, 50), 50, 'out')),
     M(FIGHTR, AFTP, gUp=1, zx=ZX1[0], zy=ZX1[1], w2x=W2E[0], w2y=W2E[1], w2z=LZ, wf2=1, wSw2=K((a, 0.48), (OUT, 0.48), (OUT + 0.4, 0.2)), wFear2=K((a, 0), (OUT + 0.2, 0), (OUT + 0.4, 1)), wSq2=K((a, 0), (SL + 0.05, 0), (SL + 0.14, 1, 'out')), wHit2=K((a, 0), (SL + 0.08, 0), (SL + 0.9, 1)), wDown2=K((a, 0), (SL + 0.7, 0), (SL + 1.5, 1)),
       spA=K((a, 0), (OUT - 0.05, 0), (OUT + 0.25, 1, 'out')), spRise=K((a, 0), (OUT - 0.05, 0), (W(11, 6), 1, 'out')), spSw=K((a, 0), (SL - 0.9, 0), (SL - 0.15, 0.32, 'out'), (SL + 0.08, 1, 'in')), spF=-1, spK=3.2, spMouth=K((a, 2), (SL - 0.4, 2), (SL - 0.38, 3)),
       zfear=K((a, 1), (OUT, 1), (OUT + 0.5, 0.3)), zbang=K((a, 1), (OUT + 0.3, 1), (OUT + 0.4, 0)), zmouth=K((a, 3), (W(11, 6), 3), (W(11, 6) + 0.02, 1), (SL + 0.4, 1), (SL + 0.42, 2)), zears=K((a, -1), (W(11, 6), -1), (W(11, 6) + 0.3, 0.6)), zlooky=K((a, 0), (OUT + 0.3, 0), (OUT + 0.6, -1), (SL, -1), (SL + 0.3, 0)), zpop=bounce(SL + 0.6)),
     cy=840, shakes=[[round(OUT - a, 2), 6], [round(SL + 0.08 - a, 2), 12]])
fx(OUT - 0.1, 'riser'); fx(OUT, 'impact'); fx(OUT + 0.05, 'chime'); flash(OUT, 0.6); fx(SL - 0.5, 'whoosh'); fx(SL + 0.08, 'smash'); fx(SL + 0.1, 'boom'); flash(SL + 0.08, 0.7); fx(SL + 0.6, 'squeak')

# ================================================================== take 12 · TWO DWARVES. TWO UPGRADES. ZERO HUGGED HIS BEST FRIEND... AND GINGER HUGGED BACK. GENTLY.
a = start[12] - 0.06; U2 = W(12, 2); b = W(12, 4) - 0.08; f12 = start[13] - 0.06
CAPS2 = M(AFTP, w2x=W2E[0], w2y=W2E[1], w2z=LZ, wDown2=1)
dcut(a, K3((0, ROOMC(52), 52, None), (b - a, ROOMC(60), 60, 'inout')), M(FIGHTR, CAPS2, zfear=0, zmouth=2, zears=1, spA=K((a, 0.6), (a + 0.8, 0)), spRise=1, spSw=1, spF=-1, gUp=K((a, 1), (U2 - 0.05, 1), (U2 + 0.4, 2, 'out')), gUpFx=K((a, 0), (U2 - 0.05, 0), (U2 + 0.8, 1)),
     dgLab=[{'x': GZ[0], 'y': GZ[1], 'z': LZ + 2.6, 'text': '+1 UPGRADE', 't0': round(U2, 2), 'dx': 0, 'dy': -60, 'size': 32, 'col': '#ffd43b'}]), cy=840)
fx(W(12, 0), 'pop'); fx(U2, 'evolve'); fx(U2 + 0.1, 'chime')
ZHUG = (GZ[0] + 0.62, GZ[1] - 0.62)
HUGC = (GZ[0] + 0.3, GZ[1] - 0.3, LZ + 1.3)
dcut(b, K3((0, A(*HUGC, 270, 560, 70), 70, None), (f12 - b, A(*HUGC, 270, 560, 86), 86, 'inout')), M(FIGHTR, CAPS2, gUp=2, gf=K((b, -1), (b + 0.4, -1), (b + 0.42, 1)), gSmile=1, zx=K((b, ZL['zx']), (W(12, 5) + 0.2, ZHUG[0], 'inout')), zy=K((b, ZL['zy']), (W(12, 5) + 0.2, ZHUG[1], 'inout')), zz=LZ, zf=-1,
     zrun=K((b, 0.8), (W(12, 5) + 0.15, 0.8), (W(12, 5) + 0.2, 0)), zfear=0, zhug=K((b, 0), (W(12, 5) + 0.1, 0), (W(12, 5) + 0.4, 1, 'out')), zmouth=2, zears=1, zblink=K((b, 0), (W(12, 7), 0), (W(12, 7) + 0.2, 1)),
     gHug=K((b, 0), (W(12, 11) - 0.1, 0), (W(12, 13), 0.8, 'inout')), gPunch=0), cy=840)
fx(W(12, 5), 'squeak'); fx(W(12, 11), 'stone'); fx(W(12, 13), 'chime')

# ================================================================== take 13 · FIVE NIGHTS. ELEVEN HEROES. NONE CAME OUT. 95 DAYS UNTIL THE LEGENDARY HERO.
a = start[13] - 0.06; CLUE = WE(13, 6) + 0.05; c = CLUE + 0.55; f13 = start[14] - 0.06
AFT = M(GIN, ZH, gUp=2, gf=1, gSmile=1, zmouth=2, zears=1, hamP=[D1[0] + 0.5, D1[1] + 0.6, LZ], hamA=1)
dcut(a, K3((0, WIDE, 6.3, None), (CLUE - a, A(0, 0, -6, 270, 260, 6.8), 6.8, 'sine')), M(AFT, tilt23=2.2), cy=800)
cards.append({'type': 'pill', 't0': round(W(13, 2) - 0.03, 2), 't1': round(CLUE - 0.1, 2), 'y': 250, 'text': '11 HEROES', 'sub': 'NONE CAME OUT', 'border': '#ef5a4a', 'color': '#ffd43b'})
fx(a, 'hush'); fx(W(13, 2), 'pop')
dcut(CLUE, K3((0, A(URN[0], URN[1], VZ + 0.4, 270, 540, 92), 92, None), (c - CLUE, A(URN[0], URN[1], VZ + 0.4, 270, 540, 96), 96, 'sine')), M(AFT, urnEmpty=1, dgEngr=0.5), cy=820)                 # the hidden clue: the urn is empty
fx(CLUE, 'drip')
VST = dict(dg=1, dgVista=1, tilt23=0, fg23='dust', fgn23=0.5)
cut(c, [[0, 0, 0, 1.1], [round(f13 - c, 3), 0, 20, 1.2, 'sine']], night=0, noHud=True, drift=5, push=0, set=dict(VST, lgGlow=1, lgEyes=g(c + 0.3, c + 0.6, 0, 1)), cy=775)
hb0 = round(c + 0.05, 2)
cards.append({'type': 'herobox', 't0': hb0, 't1': round(f13 - 0.15, 2), 'y': 205, 'from': 96, 'to': 95, 'flipAt': round(W(13, 8) - hb0, 2), 'label0': 'THE LEGENDARY HERO', 'unit0': 'DAYS LEFT'})
fx(c, 'wind'); fx(W(13, 8), 'tick'); fx(W(13, 8) + 0.02, 'impact'); flash(W(13, 8), 0.2)

# ================================================================== take 14 · WHAT DO WE BUILD NEXT? YOU DECIDE, ON INSTAGRAM AND TIKTOK. DAY 6 STARTS... NOW!
a = start[14] - 0.06; b = W(14, 5) - 0.08; e = W(14, 14) - 0.05
V13 = lambda s: A(0, 0, -30, 270, 520, s)
dcut(a, K3((0, V13(11.2), 11.2, None), (b - a, V13(12.2), 12.2, 'sine')), M(AFT, dgGhost=g(a + 0.1, a + 0.8, 0, 2), dgQ=1, dgGmax=2, dgOrd=0, dgGLab=PLAT, tilt23=2.2), cy=820)
cards.append({'type': 'vote', 't0': round(a + 0.05, 2), 't1': round(b - 0.08, 2), 'y': 300, 'l1': 'WHAT DO WE', 'l2': '*BUILD NEXT?*', 'pill': 'YOU DECIDE'})
fx(a, 'pops'); fx(W(14, 3), 'pop')
dcut(b, K3((0, A(*HUGC, 270, 560, 64), 64, None), (e - b, A(*HUGC, 270, 560, 78), 78, 'sine')), M(AFT, zx=ZHUG[0], zy=ZHUG[1], zz=LZ, zf=-1, zwig=1, zglow=1, gHug=0.3, tilt23=0.6), cy=780); fx(b, 'impact')
cards.append({'type': 'pill', 't0': round(W(14, 7) - 0.03, 2), 't1': round(e - 0.1, 2), 'y': 250, 'text': '2 WINNERS', 'sub': 'INSTAGRAM + TIKTOK', 'border': '#ffd43b', 'color': '#ffd43b'})
dcut(e, K3((0, ROOMC(44), 44, None), (D - e, ROOMC(50), 50, 'sine')), M(AFT, zx=ZHUG[0], zy=ZHUG[1], zz=LZ, zf=-1, tilt23=0.6), cy=820)
cards.append({'type': 'endcard', 't0': round(e + 0.02, 2), 't1': D + 0.5, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 6', 'pill': 'FOLLOW FOR DAY 6'})
flash(e, 0.7); fx(e, 'impact'); fx(e, 'boom'); fx(round(D - 0.03, 2), 'cut')
for k in (2, 3, 6, 7, 9, 13): fx(start[k] - 0.06, 'whoosh')

# ------------------------------------------------------------------ the heartbeat
BEAT = 60 / 104; beats = []
anchors = [(0.0, 2 * BEAT), (start[10] - 0.06, None), (SL + 0.2, 2 * BEAT)]
for i, (t0, per) in enumerate(anchors):
    t1 = anchors[i + 1][0] if i + 1 < len(anchors) else D + 2
    if per is None:
        tt, p_ = t0, BEAT
        while tt < t1 - 0.3: beats.append(round(tt, 3)); tt += p_; p_ = max(0.22, p_ * 0.9)
    else:
        tt = t0
        while tt < t1 - 0.45 * per: beats.append(round(tt, 3)); tt += per
beats = sorted(set(beats))
def phase(t):
    i = max(0, sum(1 for b_ in beats if b_ <= t + 1e-9) - 1); nxt = beats[i + 1] if i + 1 < len(beats) else beats[i] + 2 * BEAT
    return round(i + min(0.999, max(0.0, (t - beats[i]) / (nxt - beats[i]))), 4)
AUD = [(start[10] - 0.06, SL)]
for i, b_ in enumerate(beats):
    if any(a_ <= b_ <= z_ for a_, z_ in AUD): fx(b_, 'heart' if (beats[i + 1] - b_ if i + 1 < len(beats) else 1) > 0.42 else 'heart1')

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
            else: step = 0; out.append([round(keys[i + 1][0] - 0.01, 3), l])          # past midnight: hold, then flip (never count backwards)
            if step > 0: out.append([round(keys[i + 1][0] - 0.03, 2), _lab(m0 + step)])
    return out

H0 = round(start[3] - 0.06, 2)
ep = {
    'name': 'Infinite Dungeon · Day 5 · Ginger', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'title': {'text': 'DAY 5', 'word': 'DUNGEON', 'out': round(t1b - 0.22, 2), 'y': 285},
    'hud': {'from': H0, 'to': round(e, 2), 'day': 5, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN', 'evoMax': 1000, 'evoUnit': 'XP', 'builds': 6, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 818], [round(W(6, 7), 2), 818], [round(W(6, 11) + 0.3, 2), 910]],
            'clock': holds([[H0, '7:10 AM'], [round(start[7] - 0.1, 2), '8:05 AM'], [round(start[7] - 0.06, 2), '11:58 PM'], [round(W(7, 1) - 0.02, 2), '11:59 PM'], [round(W(7, 1), 2), '12:00 AM'], [round(start[9] - 0.06, 2), '12:19 AM'], [D, '12:41 AM']]),
            'villagers': [[0, 10], [round(W(4, 11), 2), 10], [round(W(4, 11) + 0.3, 2), 11], [round(W(6, 30), 2), 11], [round(W(6, 30) + 0.3, 2), 12]],
            'houses': [[0, 4], [round(W(4, 11) - 0.02, 2), 4], [round(W(4, 11) + 0.3, 2), 5], [round(W(5, 6) - 0.02, 2), 5], [round(W(5, 6) + 0.3, 2), 6]], 'dragon': [[0, 95]], 'dragonPulse': [round(W(13, 8), 2)], 'rules': [[0, 4]],
            'deltas': [{'t0': round(W(4, 11), 2), 'text': '+1 GOLEM', 'color': '#f2913f'}, {'t0': round(W(5, 6), 2), 'text': '+1 BUILD', 'color': '#ffd43b'}, {'t0': round(W(6, 30), 2), 'text': '+1 SKELETON', 'color': '#8fd45a'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 104, 'key': 'C', 'sections': [[0, 'hook'], [round(t1c, 2), 'build'], [round(t1e, 2), 'hush'], [round(start[2] - 0.06, 2), 'calm'], [round(start[3] - 0.06, 2), 'calm'], [round(start[4] - 0.06, 2), 'rise'],
                                                             [round(W(4, 10) - 0.08, 2), 'build'], [round(start[5] - 0.06, 2), 'dungeon'], [round(start[6] - 0.06, 2), 'calm'], [round(start[7] - 0.06, 2), 'hush'], [round(W(7, 2) - 0.08, 2), 'rise'],
                                                             [round(start[8] - 0.06, 2), 'dungeon'], [round(W(8, 10) - 0.08, 2), 'battle'], [round(start[9] - 0.06, 2), 'battle'], [round(start[10] - 0.06, 2), 'hush'], [round(start[11] - 0.06, 2), 'battle'],
                                                             [round(SL + 1.2, 2), 'calm'], [round(start[13] - 0.06, 2), 'rise'], [round(start[14] - 0.06, 2), 'end']]},
              'cave': [[round(start[5] - 0.06, 2), round(start[7] - 0.06, 2)], [round(start[8] - 0.06, 2), round(start[13] - 0.06, 2)], [round(start[14] - 0.06, 2), D]],
              'sfx': sorted([s_ for s_ in sfx if s_[1]]), 'voice': [[f'voice/tight-{k:02d}.wav', start[k]] + ([VGAIN[k]] if k in VGAIN else []) for k in range(1, NT + 1)]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), f'· spectacle at {SPEC:.1f} s ({100 * SPEC / D:.0f}%)', '· takes', {k: start[k] for k in start})
