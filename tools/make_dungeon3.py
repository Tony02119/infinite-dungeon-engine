"""Infinite Dungeon · Day 3 — "The pit", cut on the voice (13 ElevenLabs takes in episodes/dungeon3/voice).
Vote of Day 2: @ligon_m70, "Can we add a pit with a monster like the one Jabba the Hutt has in Star Wars, a rancor" (299 likes). 23,350 followers: +190 since Day 2 (360 / 1,000 XP).
83 shares of Day 2: no new skeleton (17 to go). Producer's choices (24 Nov 2026): an original monster, not the film's: two slimes in the pit (green and purple);
a slime that eats splits in two; the trapdoor in the first coil, where the thief fell; two treasure hunters who never heard of the gold (they just want a fortune):
the first falls and is swallowed, the second runs and the patrol catches him. Hidden clue: the thief's cloak is gone from the tunnel (a stain and drag marks, 0.55 s).
Rules: 1 follower = +1 XP for Zero, top comment = 1 build a day (BUILDS 2), heroes every night, 100 shares = +1 skeleton, Legendary Hero on day 100 (97 days left).
New rules announced at the end (24 Nov, 19:35): followers on Instagram OR TikTok give XP (TikTok point 0: 2,326); one winner per platform, so 2 builds a day;
each evolution needs twice the XP (1,000, then 2,000, then 4,000). Takes 1, 13, 14, 15 re-recorded (the old 13 became 15).
"""
import json, math, os, sys
def M(*ds, **kw):                                                                 # merge dicts
    o = {}
    for d_ in ds: o.update(d_)
    o.update(kw); return o

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'dungeon3'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from dg_path import U as PU, at as PAT, CU, cp_at as CPAT, CPL                        # the heroes' way (cave, coils) and the carriers' way (carts to the gold)
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
WD = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'words.json'))).items()}
E23 = json.load(open(os.path.join(ROOT, 'episodes', 'day23', 'episode.json'))); ALL, DATA = E23['set'], E23['data']     # the village of Infinite Wood, for the memories
GAP = {1: 0.3, 2: 0.3, 3: 0.3, 4: 0.3, 5: 0.35, 6: 0.3, 7: 0.35, 8: 0.25, 9: 0.2, 10: 0.2, 11: 0.4, 12: 0.3, 13: 0.3, 14: 0.3, 15: 0.0}
NT = 15
VGAIN = {9: 1.4, 10: 1.12, 11: 1.4}
start, t = {}, 0.15
for k in range(1, NT + 1):
    start[k] = round(t, 3); t += PH[k]['dur'] + GAP[k]
W = lambda k, i: round(start[k] + WD[k][i][1], 3)
WE = lambda k, i: round(start[k] + WD[k][i][2], 3)
VOICE_END = start[NT] + PH[NT]['dur']; D = round(VOICE_END + 2.0, 2)
PI = math.pi

# ------------------------------------------------------------------ captions: (text, number of spoken words)
CAPS = {
    1: [("THIS GOBLIN\nIS *ZERO*,", 4), ("AND *YOU* BUILD\nHIS DUNGEON.", 5), ("EVERY DAY,", 2), ("THE MOST LIKED\nCOMMENTS", 4), ("ON *INSTAGRAM*", 2), ("AND *TIKTOK*", 2), ("EACH BUILD\n*ONE THING*.", 4), ("TODAY,\nYOU GAVE HIM", 4), ("A *PIT*...", 2), ("WITH SOMETHING\n!HUNGRY!", 3), ("AT THE BOTTOM.", 3)],
    2: [("YOU *VOTED*.", 2), ("LIGON ASKED\nFOR A *PIT*", 5), ("WITH A *MONSTER*\nIN IT,", 5), ("AND *299* OF YOU", 8), ("AGREED.", 1), ("SO, LIGON...", 2), ("THIS ONE'S\n*YOURS*.", 3)],
    3: [("ZERO PICKED\nTHE *FIRST TURN*", 5), ("OF THE TUNNEL,", 3), ("RIGHT WHERE\nTHE !THIEF! FELL.", 5), ("HE DUG\nA *HOLE*...", 4), ("DEEP...", 1), ("THEN *DEEPER*...", 2), ("AND COVERED IT", 3), ("WITH A *TRAPDOOR*.", 4), ("FROM ABOVE,", 2), ("IT LOOKS LIKE\nANY OTHER STONE.", 6)],
    4: [("THEN HE DROPPED", 3), ("*TWO SLIMES*\nINSIDE.", 3), ("ONE *GREEN*,", 2), ("ONE *PURPLE*.", 2), ("THEY'RE SMALL.", 2), ("THEY'RE SLOW.", 2), ("AND THEY'RE\nALWAYS !HUNGRY!.", 4)],
    5: [("BUT SLIMES\nHAVE *ONE TRICK*.", 5), ("WHEN A SLIME\n*EATS* SOMETHING...", 5), ("IT *SPLITS*\nIN TWO.", 4)],
    6: [("AND TODAY,", 2), ("*190* OF YOU\nJOINED.", 7), ("THAT'S *360 XP*", 6), ("FOR *ZERO*.", 2), ("*640* TO GO.", 5)],
    7: [("YOU SHARED\nDAY 2", 4), ("*83* TIMES.", 3), ("*17* MORE...", 2), ("AND A NEW *SKELETON*", 4), ("JOINS THE PATROL.", 3)],
    8: [("THAT !NIGHT!,", 2), ("TWO *TREASURE*\n*HUNTERS* CAME.", 4), ("THEY'D NEVER\nHEARD OF", 4), ("OUR *GOLD*.", 2), ("THEY JUST WANTED", 3), ("WHAT EVERY\nDUNGEON PROMISES...", 4), ("A *FORTUNE*.", 2)],
    9: [("THEY WALKED DOWN\nTHE SPIRAL,", 5), ("*TORCH* FIRST,", 2), ("STEP BY STEP...", 3), ("AND THE FIRST ONE", 4), ("STEPPED ON\nTHE !WRONG STONE!.", 5)],
    10: [("THE TRAPDOOR\n!OPENED!.", 4), ("HE !FELL!...", 2), ("RIGHT ON TOP...", 3), ("OF THE *SLIMES*.", 3), ("AND THE *GREEN* ONE", 4), ("!SWALLOWED!\nHIM WHOLE.", 3)],
    11: [("THEN IT *SPLIT*\nIN TWO.", 5), ("TWO SLIMES\nBECAME *THREE*.", 4), ("THE OTHER HUNTER", 3), ("*RAN* FOR\nTHE CAVE...", 4), ("BUT THE SKELETONS\nWERE !FASTER!.", 5)],
    12: [("THREE NIGHTS.", 2), ("*6* HEROES.", 2), ("!NONE! CAME OUT.", 3), ("AND *97 DAYS*", 4), ("UNTIL THE\n!LEGENDARY HERO!.", 4)],
    13: [("*NEW RULES*!", 2), ("FROM NOW ON,", 3), ("EVERY NEW\n*FOLLOWER* COUNTS,", 4), ("ON *INSTAGRAM*", 2), ("OR ON *TIKTOK*.", 3), ("AND EVERY DAY,", 3), ("THERE ARE\n*TWO WINNERS*:", 4), ("THE MOST LIKED\nCOMMENT", 4), ("ON *INSTAGRAM*", 2), ("BUILDS ONE THING,", 3), ("THE MOST LIKED", 3), ("ON *TIKTOK*", 2), ("BUILDS ANOTHER.", 2), ("*2 BUILDS*\nA DAY.", 4)],
    14: [("AND EVERY TIME\n*ZERO EVOLVES*,", 5), ("THE NEXT ONE\nTAKES", 4), ("*TWICE* AS MUCH XP.", 5), ("*1,000*...", 2), ("THEN *2,000*...", 3), ("THEN *4,000*.", 3)],
    15: [("*3 SLIMES*\nIN THE PIT,", 5), ("AND THEY'RE\nSTILL !HUNGRY!.", 4), ("SO, WHAT DO WE", 4), ("*BUILD NEXT*?", 2), ("A *TRAP*?", 2), ("A *ROOM*?", 2), ("A NEW *MONSTER*?", 3), ("YOU *DECIDE*.", 2), ("DAY 4 STARTS...", 3), ("!NOW!!", 1)],
}
caps = []
for k in range(1, NT + 1):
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
def cam(x, y, z0, z1): return {'x': x, 'y': y, 'z0': z0, 'z1': z1}
def g(t0, t1, v0, v1, ease='linear'): return ('ramp', t0, t1, v0, v1, ease)
def K(*pairs): return ('keys', [list(p) for p in pairs])
def fx(t0, name): sfx.append([round(max(0, t0), 2), name])
def flash(t0, a=0.85): flashes.append([round(t0, 2), a])
DGB = dict(dg=1, dgAmb=1, dgTorch=1, dgTorchS=1, dgHeart=1, dgVeins=1, dgZB=-100, sk=1, skHide=1, dgShield=1, tilt23=1.0)
def dcut(t0, keys, st=None, cy=600, hud=True, **kw):                                # a shot of the dungeon diorama
    cut(t0, keys, night=0, noHud=not hud, logz=True, px=True, drift=kw.pop('drift', 2.0), push=kw.pop('push', 0.0), set=dict(DGB, **(st or {})), cy=cy, **kw)
def S(t0, X, Y, Z, sx, sy, z0, z1, ease='sine', dur=None, X1=None, Y1=None, Z1=None, sx1=None, sy1=None):     # a simple move: aim point and zoom from t0 to the next cut
    return ('S', t0, (X, Y, Z, sx, sy, z0), (X1 if X1 is not None else X, Y1 if Y1 is not None else Y, Z1 if Z1 is not None else Z, sx1 if sx1 is not None else sx, sy1 if sy1 is not None else sy, z1), ease)
def scut(t0, t1, X, Y, Z, sx, sy, z0, z1, st=None, ease='sine', end=None, **kw):
    e = end or (X, Y, Z, sx, sy); dcut(t0, K3((0, A(X, Y, Z, sx, sy, z0), z0, None), (t1 - t0, A(e[0], e[1], e[2], e[3], e[4], z1), z1, ease)), st, **kw)
MOON = [0.60, 0.68, 0.98]; GOLDT = [1.0, 0.88, 0.74]
LZ, ZF, VZ = -61.0, -65.5, -83.0                                                    # the ledge and the floor of the Heart room, the floor of the treasure room
HC = (-2.3, -3.3, -61.5)
ZE = dict(zx=-5.75, zy=-2.9, zz=LZ); ZEH = (-5.75, -2.9, LZ + 0.88)
ZHEAP = dict(zx=-9.5, zy=-4.6, zz=VZ + 3.0); ZHH = (-9.5, -4.6, VZ + 3.88)           # Zero on the top of the big heap
BUILT = dict(dgDoor=1, dgStair=1, dgVault=1)
FULL = dict(BUILT, dgVGold=1, dgVTop=1, dgGold=0, dgEngr=0.5)
PRE = dict(dgDoor=0, dgStair=0, dgVault=0, dgGold=1, dgEngrA=0)                                # Day 2 begins: the gold of the heroes still on the ledge
WIDE = A(0, 0, -6, 270, 250, 6.3)
CAVE = (-11.5, -11.5, 0)
def cw(sx, d, h=0): q = 0.70710678; return (-11.5 + q * sx + q * d, -11.5 - q * sx + q * d, h)
CART2 = cw(-6.3, 3.4)
def PZ(u, dz=0.0): p_ = PAT(u); return (p_[0], p_[1], p_[2] + dz)

# ------------------------------------------------------------------ Day 3: the pit
FULL = M(FULL, dgCoin1=1)
PIT0 = M(FULL, dgPit=0, slA=0)                                                     # before the build
PIT = M(FULL, dgPit=1, slN=2)                                                      # the pit and its two slimes
PC = (-1.7, -1.7, -11.9); HC = (-2.04, -2.04, -9.86); GS = (-1.55, -1.6, -13.9); PS = (-0.8, -2.5, -13.9)
ZC = 62.4                                                                           # Zero, next to the trapdoor
def pzb(p):                                                                         # the floor of the pit while it is dug (as in dgPZb)
    dg = 1 - (1 - min(1.0, p / 0.5)) ** 3; return -10.203 + (-13.9 + 10.203) * dg
SEC = lambda IS, sy=520: A(*PC, 270, sy, IS)
PLAT = [{'text': 'INSTAGRAM', 'col': '#ff7ac0'}, {'text': 'TIKTOK', 'col': '#5ef2ff'}]           # the two winners of a day

# ================================================================== take 1 · THIS GOBLIN IS ZERO, AND YOU BUILD HIS DUNGEON. EVERY DAY, THE MOST LIKED COMMENT BUILDS ONE THING. TODAY, YOU GAVE HIM A PIT... WITH SOMETHING HUNGRY AT THE BOTTOM.
t1b = W(1, 4) - 0.08; t1c = W(1, 9) - 0.08; t1d = W(1, 23) - 0.08; t1e = W(1, 28) - 0.08
ZP = PZ(ZC, 0.88)
dcut(0.0, K3((0, A(*ZP, 270, 600, 96), 96, None), (t1b, A(*ZP, 270, 600, 108), 108, 'sine')), M(PIT, zu=ZC, zmouth=2, zears=0.9, zglow=1, tilt23=0.4,
     dgLab=[{'x': ZP[0], 'y': ZP[1], 'z': ZP[2] + 0.4, 'text': 'ZERO', 'sub': 'THE GOBLIN', 't0': round(W(1, 3) - 0.03, 2), 'dx': 92, 'dy': -40, 'size': 40, 'col': '#8fd45a'}]), cy=830, hud=False)
fx(0.0, 'impact'); fx(0.0, 'drip'); fx(W(1, 3), 'pop')
dcut(t1b, K3((0, A(*ZP, 270, 600, 108), 108, None), (t1c - t1b, WIDE, 6.3, 'inout')), M(PIT, zu=ZC, zmouth=2, zears=0.9, tilt23=g(t1b, t1c, 0.4, 2.2)), cy=780, hud=False)
fx(t1b, 'whoosh'); fx(t1b + 0.3, 'wind')
dcut(t1c, K3((0, WIDE, 6.3, None), (t1d - t1c, A(0, 0, -6, 270, 250, 6.7), 6.7, 'sine')), M(PIT, dgGhost=g(W(1, 16) - 0.1, W(1, 18) + 0.4, 0, 2), dgQ=1, dgGmax=2, dgOrd=0, dgGLab=PLAT, tilt23=2.2), cy=790, hud=False, wide=True)
fx(W(1, 16), 'pop'); fx(W(1, 18), 'pop')
dcut(t1d, K3((0, A(*HC, 270, 520, 30), 30, None), (t1e - t1d, A(*HC, 270, 540, 36), 36, 'sine')), M(PIT, zu=ZC, zmouth=2, zears=0.8, dgHatchSeam=0.2, tilt23=1.0), cy=800, hud=False)
dcut(t1e, K3((0, A(*GS[:2], -13.4, 270, 520, 70), 70, None), (start[2] - 0.06 - t1e, A(*GS[:2], -13.4, 270, 520, 84), 84, 'sine')), M(PIT, dgAmb=0.55, slLook=-1, slMouth=K((t1e, 0), (W(1, 30), 0), (W(1, 30) + 0.2, 1)), tilt23=0.6), cy=800, hud=False)
fx(t1e, 'hush'); fx(W(1, 30), 'drip'); fx(W(1, 31), 'growl')

# ================================================================== take 2 · YOU VOTED. LIGON ASKED FOR A PIT WITH A MONSTER IN IT, AND 299 OF YOU AGREED. SO, LIGON... THIS ONE'S YOURS.
a = start[2] - 0.06; b = W(2, 21) - 0.08
ZH = PZ(57.5, 0.88)
scut(a, b, *ZH, 270, 560, 70, 80, M(PIT0, zu=57.5, zlooky=-1, zears=0.6, zlook=0.2, tilt23=0.4), cy=830, hud=False)
cards.append({'type': 'mlc', 't0': round(start[2], 2), 't1': round(W(2, 2) - 0.1, 2), 'y': 230, 'text': 'A PIT WITH A MONSTER', 'head': 'MOST LIKED COMMENT'})
cards.append({'type': 'comment', 't0': round(W(2, 2) - 0.08, 2), 't1': round(b - 0.1, 2), 'y': 228, 'user': 'ligon_m70', 'text': 'Can we add a pit with a monster like the one Jabba the Hutt has in Star Wars, a rancor', 'likes': 299})
fx(start[2] + 0.3, 'pop'); fx(W(2, 2), 'pop'); fx(W(2, 20), 'chime')
scut(b, start[3] - 0.06, *ZH, 270, 560, 118, 132, M(PIT0, zu=57.5, zmouth=K((b, 0), (W(2, 23), 0), (W(2, 23) + 0.02, 2)), zears=1, zwig=1, zpick=g(W(2, 24), W(2, 25), 0, 1), zsw=0.8, tilt23=0.4), cy=830, hud=False)
fx(W(2, 23), 'chime'); fx(W(2, 25), 'shing')

# ================================================================== take 3 · ZERO PICKED THE FIRST TURN OF THE TUNNEL, RIGHT WHERE THE THIEF FELL. HE DUG A HOLE... DEEP, THEN DEEPER... AND COVERED IT WITH A TRAP DOOR. FROM ABOVE, IT LOOKS LIKE ANY OTHER STONE.
a = start[3] - 0.06; b = W(3, 8) - 0.08; c = W(3, 13) - 0.08; c2 = W(3, 17) - 0.08; d = W(3, 20) - 0.08; d2 = W(3, 23) - 0.08; e3 = W(3, 27) - 0.08; f3 = start[4] - 0.06
dcut(a, K3((0, A(*PZ(57, 0.5), 270, 520, 20), 20, None), (b - a, A(*PZ(60, 0.5), 270, 520, 24), 24, 'sine')), M(PIT0, zu=g(a, b - 0.3, 55.5, 61.0, 'out'), zrun=K((a, 0.6), (b - 0.4, 0.6), (b - 0.3, 0)), zpick=1, zsw=0.9, tilt23=1.2), cy=800)
fx(a + 0.2, 'steps')
dcut(b, K3((0, A(*HC, 270, 520, 62), 62, None), (c - b, A(*HC, 270, 520, 70), 70, 'sine')), M(PIT0, zu=61.6, zf=-1, zlooky=1, zears=0.4, zpick=1, zsw=0.9, tilt23=0.6,
     dgLab=[{'x': HC[0], 'y': HC[1], 'z': HC[2], 'text': 'WHERE THE THIEF FELL', 't0': round(W(3, 9), 2), 'dx': -40, 'dy': 70, 'size': 22, 'col': '#c9a6ff'}]), cy=800)
fx(W(3, 11), 'hush')
CLUE = W(3, 12) + 0.15; CL = PZ(60.4, 0.1)
dcut(CLUE, K3((0, A(*CL, 270, 500, 92), 92, None), (c - CLUE, A(*CL, 270, 500, 98), 98, 'sine')), M(PIT0, dgDrag=[60.0, 67.6], dgAmb=0.8, tilt23=0.6), cy=800)     # the hidden clue: where the cloak lay, a stain and drag marks going deeper
fx(CLUE, 'drip')
dcut(c, K3((0, A(*HC, 270, 520, 54), 54, None), (c2 - c, A(*HC, 270, 520, 58), 58, 'sine')), M(PIT0, dgPit=g(c, c2, 0.02, 0.12), dgHatch=1, zu=62.0, zf=-1, zpick=1, zsw=g(c, c2, 0, (c2 - c) / 0.4), tilt23=0.6), cy=800,
     shakes=[[round(0.25 + 0.4 * i, 2), 3] for i in range(int((c2 - c) / 0.4))])
for i in range(int((c2 - c) / 0.4)): fx(c + 0.25 + 0.4 * i, 'stone' if i % 2 else 'thud')
NZ = 14; ZK = K(*[(c2 + (d - c2) * i / NZ, round(pzb(0.12 + 0.38 * i / NZ), 3)) for i in range(NZ + 1)])
dcut(c2, K3((0, SEC(40), 40, None), (d - c2, SEC(36, 540), 36, 'inout')), M(PIT0, dgPit=g(c2, d, 0.12, 0.5), zx=-1.45, zy=-1.35, zz=ZK, zf=1, zpick=1, zsw=g(c2, d, 0, (d - c2) / 0.4), tilt23=1.0), cy=820)
for i in range(int((d - c2) / 0.4)): fx(c2 + 0.2 + 0.4 * i, 'stone' if i % 2 else 'thud')
dcut(d, K3((0, SEC(36, 540), 36, None), (d2 - d, SEC(38, 540), 38, 'sine')), M(PIT0, dgPit=g(d, d2, 0.5, 0.86), tilt23=1.0), cy=820)
fx(d + 0.1, 'hammer'); fx(d + 0.6, 'hammer'); fx(d + 1.1, 'stone')
dcut(d2, K3((0, A(*HC, 270, 520, 56), 56, None), (e3 - d2, A(*HC, 270, 520, 62), 62, 'sine')), M(PIT0, dgPit=g(d2, d2 + 0.6, 0.86, 1.0), dgHatchSeam=0.6, zu=62.6, zf=-1, zpick=1, zsw=0.9, zmouth=2, tilt23=0.6), cy=800)
fx(d2 + 0.35, 'thud'); fx(d2 + 0.6, 'stone')
dcut(e3, K3((0, A(*HC, 270, 560, 40), 40, None), (f3 - e3, A(*HC, 270, 520, 30), 30, 'inout')), M(PIT0, dgPit=1, dgHatchSeam=g(e3, e3 + 0.8, 0.6, 0.16), zu=62.8, zf=-1, zmouth=2, zears=1, zwig=1, tilt23=1.0,
     dgLab=[{'x': HC[0], 'y': HC[1], 'z': HC[2], 'text': 'THE PIT', 'sub': '@ligon_m70', 'subSize': 15, 't0': round(W(3, 29), 2), 'dx': 0, 'dy': 120, 'size': 32}]), cy=820)
fx(W(3, 29), 'chime'); flash(W(3, 29), 0.2)

# ================================================================== take 4 · THEN HE DROPPED TWO SLIMES INSIDE. ONE GREEN, ONE PURPLE. THEY'RE SMALL. THEY'RE SLOW. AND THEY'RE ALWAYS HUNGRY.
a = start[4] - 0.06; b = W(4, 6) - 0.08; c = W(4, 8) - 0.08; d = W(4, 10) - 0.08; e = W(4, 14) - 0.08; f4 = start[5] - 0.06
dcut(a, K3((0, SEC(40), 40, None), (b - a, SEC(44), 44, 'sine')), M(PIT, dgHatch=1, slDrop=g(W(4, 2), W(4, 5) + 0.2, 0, 1, 'linear'), zu=ZC, zf=-1, zmouth=2, zears=1, tilt23=1.0), cy=820)
fx(W(4, 2), 'whoosh'); fx(W(4, 4) + 0.1, 'drip'); fx(W(4, 5) + 0.15, 'drip'); fx(W(4, 5) + 0.2, 'thud')
GH = (GS[0], GS[1], -13.55); PH_ = (PS[0], PS[1], -13.55)
scut(b, c, *GH, 270, 520, 112, 124, M(PIT, dgHatch=1, slLookX=1), cy=800); fx(b, 'pop')
scut(c, d, *PH_, 270, 520, 112, 124, M(PIT, dgHatch=1, slLookX=-1), cy=800); fx(c, 'pop')
dcut(d, K3((0, A(-1.2, -2.0, -13.4, 270, 520, 62), 62, None), (e - d, A(-1.2, -2.0, -13.4, 270, 520, 66), 66, 'sine')), M(PIT, dgHatch=0, slLook=0), cy=800)
fx(d + 0.2, 'drip')
dcut(e, K3((0, A(-1.2, -2.0, -13.4, 270, 520, 70), 70, None), (f4 - e, A(-1.2, -2.0, -13.4, 270, 520, 88), 88, 'sine')), M(PIT, slLook=-1, slMouth=K((e, 0), (W(4, 17), 0), (W(4, 17) + 0.2, 1))), cy=800)
fx(W(4, 17), 'growl')

# ================================================================== take 5 · BUT SLIMES HAVE ONE TRICK. WHEN A SLIME EATS SOMETHING... IT SPLITS IN TWO.
a = start[5] - 0.06; b = W(5, 5) - 0.08; f5 = start[6] - 0.06
dcut(a, K3((0, SEC(46), 46, None), (b - a, SEC(50), 50, 'sine')), M(PIT, slLookX=g(a, b, -1, 1)), cy=800)
fx(a, 'hush')
dcut(b, K3((0, SEC(34, 560), 34, None), (f5 - b, SEC(36, 560), 36, 'sine')), M(PIT, slGhost=g(b + 0.1, W(5, 11) + 0.4, 0, 1)), cy=820)
cards.append({'type': 'pill', 't0': round(W(5, 11) - 0.03, 2), 't1': round(f5 - 0.1, 2), 'y': 250, 'text': 'EAT = SPLIT', 'sub': 'ONE SLIME BECOMES TWO', 'border': '#8fd45a', 'color': '#8fd45a'})
fx(b + 0.2, 'zap'); fx(W(5, 11), 'pop'); fx(W(5, 11) + 0.1, 'chime')

# ================================================================== take 6 · AND TODAY, 190 OF YOU JOINED. THAT'S 360 XP FOR ZERO. 640 TO GO.
a = start[6] - 0.06; b = W(6, 9) - 0.08; c = W(6, 17) - 0.08; f6 = start[7] - 0.06
dcut(a, K3((0, WIDE, 6.3, None), (b - a, A(0, 0, -6, 270, 260, 6.9), 6.9, 'sine')), M(PIT, tilt23=2.2), cy=800)
cards.append({'type': 'count', 't0': round(W(6, 2) - 0.05, 2), 't1': round(b - 0.1, 2), 'y': 300, 'n': 190, 'dur': 1.0, 'suffix': '', 'sub': 'NEW FOLLOWERS', 'color': '#8fd45a'})
fx(a, 'wind'); fx(W(6, 2), 'pops')
ZP = PZ(ZC, 0.88)
dcut(b, K3((0, A(*ZP, 270, 600, 84), 84, None), (c - b, A(*ZP, 270, 600, 96), 96, 'sine')), M(PIT, zu=ZC, zmouth=2, zears=1, zwig=1, zglow=1, zpop=K((b, 1), (W(6, 13), 1), (W(6, 13) + 0.05, 0.9), (W(6, 13) + 0.35, 1.06, 'back'), (W(6, 13) + 0.7, 1, 'sine')), tilt23=0.4,
     dgLab=[{'x': ZP[0], 'y': ZP[1], 'z': ZP[2] + 0.5, 'text': '+190 XP', 't0': round(W(6, 10) - 0.03, 2), 'dx': 0, 'dy': -96, 'size': 46, 'col': '#8fd45a'}]), cy=760)
fx(W(6, 10), 'evolve'); fx(W(6, 13), 'chime'); flash(W(6, 13), 0.2)
dcut(c, K3((0, A(*HC, 270, 600, 30), 30, None), (f6 - c, A(*HC, 270, 600, 32), 32, 'sine')), M(PIT, zu=ZC, zmouth=2, zears=0.8, tilt23=1.0), cy=820)
cards.append({'type': 'evo', 't0': round(c + 0.02, 2), 't1': round(f6 - 0.1, 2), 'y': 280, 'head': 'NEXT EVOLUTION', 'sub': '640 XP TO GO', 'count': '360 / 1,000 XP', 'frac': 0.36})
fx(c, 'pop')

# ================================================================== take 7 · YOU SHARED DAY 2 EIGHTY-THREE TIMES. SEVENTEEN MORE, AND A NEW SKELETON JOINS THE PATROL.
a = start[7] - 0.06; b = W(7, 7) - 0.08; f7 = start[8] - 0.06
PP = PZ(57.0, 0.9)
dcut(a, K3((0, A(*PP, 270, 560, 40), 40, None), (b - a, A(*PP, 270, 560, 44), 44, 'sine')), M(PIT, pu=g(a, b, 58.6, 57.2), pdir=-1, pN=2, pGap=1.4, pwalk=1, tilt23=1.0), cy=820)
cards.append({'type': 'count', 't0': round(W(7, 4) - 0.05, 2), 't1': round(b - 0.1, 2), 'y': 280, 'n': 83, 'dur': 0.9, 'suffix': ' / 100', 'sub': 'SHARES'})
fx(a, 'bones'); fx(W(7, 4), 'pops')
dcut(b, K3((0, A(*PP, 270, 560, 52), 52, None), (f7 - b, A(*PP, 270, 560, 58), 58, 'sine')), M(PIT, pu=57.2, pdir=-1, pN=3, pGap=1.4, pwalk=0, prise=K((b, 0), (W(7, 10), 0), (W(7, 12) + 0.2, 0.3, 'out')), tilt23=0.8), cy=820)
cards.append({'type': 'evo', 't0': round(b + 0.02, 2), 't1': round(f7 - 0.1, 2), 'y': 280, 'head': 'NEXT SKELETON', 'sub': '17 SHARES TO GO', 'count': '83 / 100 SHARES', 'frac': 0.83})
fx(W(7, 11), 'bones'); fx(W(7, 12), 'squeak')

# ================================================================== take 8 · THAT NIGHT, TWO TREASURE HUNTERS CAME. THEY'D NEVER HEARD OF OUR GOLD. THEY JUST WANTED WHAT EVERY DUNGEON PROMISES... A FORTUNE.
a = start[8] - 0.06; b = W(8, 2) - 0.08; c = W(8, 6) - 0.08; d = W(8, 12) - 0.08; f8 = start[9] - 0.06
NIGHT = M(PIT, dgTorch=1)
dcut(a, K3((0, A(-20, -20, 8, 270, 600, 7.0), 7.0, None), (b - a, A(-20, -20, 8, 270, 600, 7.6), 7.6, 'sine')), M(NIGHT, tilt23=2.0), cy=800)
fx(a, 'wind'); fx(a + 0.2, 'hush')
GSP = 1.0; G0 = 24.0
def gu(t_): return G0 + GSP * (t_ - b)
p = PZ(gu(b), 0.9); p1 = PZ(gu(c), 0.9)
scut(b, c, *p, 270, 520, 34, 38, M(NIGHT, gu=g(b, c, gu(b), gu(c)), gN=2, gGap=1.6, gwalk=1,
     dgLab=[{'x': p[0], 'y': p[1], 'z': 2.0, 'text': 'TREASURE HUNTERS', 't0': round(W(8, 3), 2), 'dx': 0, 'dy': -95, 'size': 26, 'col': '#ffd43b'}]), cy=800, end=(*p1, 270, 520))
fx(b, 'steps')
scut(c, d, -9.5, -4.6, -80, 270, 560, 40, 46, M(FULL, ZHEAP, zsit=1, zblink=1, zglow=0, tilt23=0.6), cy=800); fx(c, 'coins')
p = PZ(39.5, 0.9); p1 = PZ(42.0, 0.9)
scut(d, f8, *p, 270, 520, 40, 46, M(NIGHT, gu=g(d, f8, 39.0, 42.5), gN=2, gGap=1.6, gwalk=1), cy=800, end=(*p1, 270, 520))
fx(d, 'steps'); fx(W(8, 20), 'chime')

# ================================================================== take 9 · THEY WALKED DOWN THE SPIRAL, TORCH FIRST, STEP BY STEP... AND THE FIRST ONE STEPPED ON THE WRONG STONE.
a = start[9] - 0.06; b = W(9, 5) - 0.08; c = W(9, 7) - 0.08; d = W(9, 10) - 0.08; f9 = start[10] - 0.06; STEP = W(9, 17)
dcut(a, K3((0, A(*PZ(56, 0.5), 270, 520, 20), 20, None), (b - a, A(*PZ(57.5, 0.5), 270, 520, 22), 22, 'sine')), M(NIGHT, gu=g(a, b, 53.5, 56.0), gN=2, gGap=1.6, gwalk=1, tilt23=1.2), cy=800)
fx(a, 'steps'); fx(a + 0.3, 'drip')
p = PZ(56.6, 1.5); scut(b, c, *p, 270, 520, 92, 100, M(NIGHT, gu=g(b, c, 56.2, 57.0), gN=2, gGap=1.6, gwalk=1), cy=800, end=(*PZ(57.0, 1.5), 270, 520)); fx(b, 'fire')
p = PZ(58.0, 0.2); scut(c, d, *p, 270, 520, 120, 128, M(NIGHT, gu=g(c, d, 57.4, 59.0), gN=2, gGap=1.6, gwalk=1), cy=800, end=(*PZ(59.0, 0.2), 270, 520)); fx(c + 0.1, 'steps')
scut(d, f9, *HC, 270, 540, 58, 66, M(NIGHT, gu=K((d, 59.4), (STEP, 61.0, 'out')), gN=2, gGap=1.6, gwalk=1, dgHatchSeam=K((d, 0.16), (STEP, 0.16), (STEP + 0.05, 0.75), (STEP + 0.5, 0.4))), cy=800)
fx(STEP, 'clink'); fx(STEP + 0.05, 'creak'); flash(STEP, 0.12)

# ================================================================== take 10 · THE TRAP DOOR OPENED. HE FELL... RIGHT ON TOP OF THE SLIMES. AND THE GREEN ONE SWALLOWED HIM WHOLE.
a = start[10] - 0.06; OPEN = W(10, 3); b = W(10, 4) - 0.08; FALL1 = W(10, 5) + 0.5; c = W(10, 12) - 0.08; f10 = start[11] - 0.06; GULP = W(10, 16)
G2 = dict(gu2=59.4, g2fear=1, g2dir=1)
scut(a, b, *HC, 270, 540, 66, 74, M(NIGHT, gu=61.0, gN=2, gGap=1.6, gfear=K((a, 0), (OPEN, 0), (OPEN + 0.1, 1)), dgHatch=K((a, 0), (OPEN - 0.05, 0), (OPEN + 0.12, 1, 'out')), gfall=K((a, 0), (OPEN + 0.05, 0), (b, 0.18, 'in')), **G2), cy=800)
fx(OPEN - 0.05, 'door'); fx(OPEN, 'creak'); flash(OPEN, 0.2)
dcut(b, K3((0, SEC(46), 46, None), (c - b, A(-1.5, -1.6, -13.2, 270, 520, 60), 60, 'inout')), M(NIGHT, dgHatch=1, gu=61.0, gN=2, gfall=K((b, 0.18), (FALL1, 1, 'in')), **G2, slLook=-1, slMouth=K((b, 0.5), (FALL1, 1)),
     slEat=K((b, 0), (FALL1, 0), (FALL1 + 0.12, 0.12, 'out')), slA=1), cy=820, shakes=[[round(FALL1 - b, 2), 6]])
fx(b, 'whoosh'); fx(FALL1, 'thud'); fx(FALL1 + 0.02, 'drip'); flash(FALL1, 0.3)
dcut(c, K3((0, A(-1.55, -1.6, -13.3, 270, 520, 76), 76, None), (f10 - c, A(-1.55, -1.6, -13.3, 270, 520, 90), 90, 'sine')), M(NIGHT, dgHatch=1, gu=61.0, gN=2, gfall=1, **G2,
     slEat=K((c, 0.12), (GULP - 0.1, 0.2), (GULP + 0.35, 1, 'out')), slInner=K((c, 0), (GULP, 0), (GULP + 0.3, 1)), slGulp=K((c, 0.3), (GULP - 0.1, 1), (GULP + 0.3, 0)), slLook=K((c, -1), (GULP + 0.3, 0))), cy=820, shakes=[[round(GULP - c, 2), 5]])
fx(GULP, 'growl'); fx(GULP + 0.05, 'drip'); fx(GULP + 0.2, 'pop')
SPEC = OPEN

# ================================================================== take 11 · THEN IT SPLIT IN TWO. TWO SLIMES BECAME THREE. THE OTHER HUNTER RAN FOR THE CAVE... BUT THE SKELETONS WERE FASTER.
a = start[11] - 0.06; SPL = W(11, 2); b = W(11, 5) - 0.08; c = W(11, 9) - 0.08; d = W(11, 16) - 0.08; f11 = start[12] - 0.06; KILL = W(11, 20) + 0.05
EAT = dict(slEat=1, slInner=1)
dcut(a, K3((0, A(-1.55, -1.6, -13.3, 270, 520, 90), 90, None), (b - a, A(-1.9, -1.2, -13.3, 270, 520, 70), 70, 'sine')), M(NIGHT, dgHatch=1, slEat=K((a, 1), (SPL, 1), (SPL + 0.3, 0)), slInner=K((a, 1), (SPL, 0.6), (SPL + 0.25, 0)),
     slSplit=K((a, 0), (SPL - 0.05, 0), (W(11, 4) + 0.35, 1, 'linear'))), cy=820)
fx(SPL, 'pop'); fx(SPL + 0.25, 'drip'); fx(W(11, 4), 'pop')
dcut(b, K3((0, SEC(46), 46, None), (c - b, SEC(50), 50, 'sine')), M(NIGHT, dgHatch=1, slN=3, pitJunk=g(b, b + 0.4, 0, 1), slLook=-1), cy=820)
fx(W(11, 8), 'pops'); fx(W(11, 8) + 0.1, 'chime')
RUN0 = c + 0.5
def g2(t_): return 59.4 if t_ < RUN0 else 59.4 - (59.4 - 54.4) * min(1, (t_ - RUN0) / (KILL - RUN0))
def pp(t_): return 69.8 if t_ < c + 0.3 else 69.8 - (69.8 - 55.2) * min(1, (t_ - c - 0.3) / (KILL - c - 0.3))
CH = dict(gu2=K(*[(c + (KILL - c) * i / 10, round(g2(c + (KILL - c) * i / 10), 3)) for i in range(11)]), g2run=K((c, 0), (RUN0, 0), (RUN0 + 0.1, 1)), g2fear=1, g2dir=-1,
          pu=K(*[(c + (KILL - c) * i / 10, round(pp(c + (KILL - c) * i / 10), 3)) for i in range(11)]), pdir=-1, pN=2, pGap=1.2, padv=1, pflare=1, gN=2)
p = PZ(59.0, 0.9); p1 = PZ(57.0, 0.9)
scut(c, d, *p, 270, 520, 34, 30, M(NIGHT, dgHatch=0, slN=3, pitJunk=1, **CH), cy=800, end=(*p1, 270, 520))
fx(RUN0, 'steps'); fx(RUN0 + 0.4, 'march'); fx(c + 0.5, 'bones')
MAPP = PZ(54.4); p = PZ(55.0, 1.0)
scut(d, f11, *p, 270, 520, 48, 56, M(NIGHT, dgHatch=0, slN=3, pitJunk=1, **CH, g2a=K((d, 1), (KILL + 0.18, 1), (KILL + 0.2, 0)), gpoof=K((d, 0), (KILL - 0.12, 0), (KILL + 0.9, 1))), cy=800, shakes=[[round(KILL - d, 2), 9]])
fx(KILL - 0.1, 'clash'); fx(KILL, 'smash'); fx(KILL + 0.05, 'bones'); flash(KILL, 0.5)

# ================================================================== take 12 · THREE NIGHTS. SIX HEROES. NONE CAME OUT. AND 97 DAYS UNTIL THE LEGENDARY HERO.
a = start[12] - 0.06; b = W(12, 4) - 0.08; c = W(12, 7) - 0.08; f12 = start[13] - 0.06
AFT = M(NIGHT, slN=3, pitJunk=1)
dcut(a, K3((0, WIDE, 6.3, None), (b - a, A(0, 0, -6, 270, 260, 6.8), 6.8, 'sine')), M(AFT, tilt23=2.2), cy=800)
cards.append({'type': 'pill', 't0': round(W(12, 2) - 0.03, 2), 't1': round(b - 0.1, 2), 'y': 250, 'text': '6 HEROES', 'sub': 'NONE CAME OUT', 'border': '#ef5a4a', 'color': '#ffd43b'})
fx(a, 'hush'); fx(W(12, 2), 'pop')
dcut(b, K3((0, SEC(42), 42, None), (c - b, SEC(46), 46, 'sine')), M(AFT, slLook=-1), cy=820)
fx(b, 'drip')
VST = dict(dg=1, dgVista=1, tilt23=0, fg23='dust', fgn23=0.5)
cut(c, [[0, 0, 0, 1.1], [round(f12 - c, 3), 0, 20, 1.2, 'sine']], night=0, noHud=True, drift=5, push=0, set=dict(VST, lgGlow=1, lgEyes=g(c + 0.3, c + 0.6, 0, 1)), cy=775)
hb0 = round(W(12, 7) - 0.05, 2)
cards.append({'type': 'herobox', 't0': hb0, 't1': round(f12 - 0.15, 2), 'y': 205, 'from': 98, 'to': 97, 'flipAt': round(W(12, 9) - hb0, 2), 'label0': 'THE LEGENDARY HERO', 'unit0': 'DAYS LEFT'})
fx(c, 'wind'); fx(W(12, 9), 'tick'); fx(W(12, 9) + 0.02, 'impact'); flash(W(12, 9), 0.2)

# ================================================================== take 13 · NEW RULES! FROM NOW ON, EVERY NEW FOLLOWER COUNTS, ON INSTAGRAM OR ON TIKTOK. AND EVERY DAY, THERE ARE TWO WINNERS: THE MOST LIKED COMMENT ON INSTAGRAM BUILDS ONE THING, THE MOST LIKED ON TIKTOK BUILDS ANOTHER. TWO BUILDS A DAY.
a = start[13] - 0.06; b = W(13, 5) - 0.08; c = W(13, 14) - 0.08; f13 = start[14] - 0.06
AFTZ = M(AFT, zu=ZC)
dcut(a, K3((0, WIDE, 6.3, None), (b - a, A(0, 0, -6, 270, 250, 6.6), 6.6, 'sine')), M(AFT, tilt23=2.2), cy=820)
cards.append({'type': 'rules', 't0': round(a + 0.1, 2), 't1': round(c - 0.1, 2), 'y': 300, 'head': 'NEW RULES', 'r1': '1 FOLLOWER = +1 XP FOR ZERO', 's1': 'ON INSTAGRAM OR TIKTOK', 'r2': '2 BUILDS A DAY', 's2': 'ONE WINNER ON INSTAGRAM, ONE ON TIKTOK',
              'r3': 'EVERY NIGHT, THE HEROES COME', 's3': 'IF THE HEART BREAKS: GAME OVER', 'r4': '100 SHARES = +1 SKELETON', 's4': 'ONE MORE ON PATROL', 'at2': 0.12, 'at3': 0.24, 'at4': 0.36, 'new1': True, 'new2': True})
fx(a, 'impact'); fx(a + 0.05, 'chime'); fx(a + 0.4, 'pops')
ZP = PZ(ZC, 0.88)
dcut(b, K3((0, A(*ZP, 270, 640, 70), 70, None), (c - b, A(*ZP, 270, 640, 84), 84, 'sine')), M(AFTZ, zmouth=2, zears=1, zwig=1, zglow=1, dgXp=g(W(13, 7), c - 0.2, 0, 9), tilt23=0.4), cy=840)
for i in range(9): fx(W(13, 7) + (c - 0.2 - W(13, 7)) * i / 9 + 0.05, 'pop' if i % 2 else 'tick')
V13 = lambda s_: A(0, 0, -30, 270, 520, s_)
dcut(c, K3((0, V13(11.2), 11.2, None), (f13 - c, V13(12.2), 12.2, 'sine')), M(AFT, dgGhost=K((c, 0), (W(13, 19) - 0.1, 0), (W(13, 20) + 0.4, 2, 'linear')), dgQ=1, dgGmax=2, dgOrd=0, dgGLab=PLAT, tilt23=2.2), cy=820)
cards.append({'type': 'pill', 't0': round(W(13, 37) - 0.03, 2), 't1': round(f13 - 0.1, 2), 'y': 250, 'text': '2 BUILDS', 'sub': 'EVERY DAY', 'border': '#ffd43b', 'color': '#ffd43b'})
fx(W(13, 19), 'pop'); fx(W(13, 20), 'pop'); fx(W(13, 26), 'chime'); fx(W(13, 34), 'chime'); fx(W(13, 37), 'impact')

# ================================================================== take 14 · AND EVERY TIME ZERO EVOLVES, THE NEXT ONE TAKES TWICE AS MUCH XP. A THOUSAND, THEN TWO THOUSAND, THEN FOUR THOUSAND.
a = start[14] - 0.06; b = W(14, 5) - 0.08; f14 = start[15] - 0.06
N1, N2, N4 = W(14, 15), W(14, 17), W(14, 20)
dcut(a, K3((0, A(*ZP, 270, 620, 84), 84, None), (b - a, A(*ZP, 270, 620, 96), 96, 'sine')), M(AFTZ, zmouth=2, zears=1, zglow=1, zpop=K((a, 1), (W(14, 4), 1), (W(14, 4) + 0.05, 0.9), (W(14, 4) + 0.35, 1.08, 'back'), (W(14, 4) + 0.7, 1, 'sine')), tilt23=0.4), cy=820)
fx(W(14, 4), 'evolve')
dcut(b, K3((0, A(*ZP, 270, 640, 110), 110, None), (f14 - b, A(*ZP, 270, 640, 128), 128, 'sine')), M(AFTZ, zmouth=2, zears=1, zwig=1, zglow=1,
     zpop=K(*[(b, 1)] + [kk for T_ in (N1, N2, N4) for kk in ((T_, 1), (T_ + 0.05, 0.92), (T_ + 0.3, 1.07, 'back'), (T_ + 0.6, 1, 'sine'))]), tilt23=0.4), cy=840)
cards.append({'type': 'pill', 't0': round(W(14, 9) - 0.03, 2), 't1': round(N1 - 0.12, 2), 'y': 250, 'text': 'XP x2', 'sub': 'EVERY EVOLUTION', 'border': '#8fd45a', 'color': '#8fd45a'})
for T0, T1, txt, sub in ((N1, N2, '1,000 XP', 'EVOLUTION 1'), (N2, N4, '2,000 XP', 'EVOLUTION 2'), (N4, f14, '4,000 XP', 'EVOLUTION 3')):
    cards.append({'type': 'pill', 't0': round(T0 - 0.05, 2), 't1': round(T1 - 0.12, 2), 'y': 250, 'text': txt, 'sub': sub, 'border': '#8fd45a', 'color': '#8fd45a'}); fx(T0, 'pop')
fx(W(14, 9), 'zap'); fx(N4 + 0.1, 'chime')

# ================================================================== take 15 · THREE SLIMES IN THE PIT, AND THEY'RE STILL HUNGRY. SO, WHAT DO WE BUILD NEXT? A TRAP? A ROOM? A NEW MONSTER? YOU DECIDE. DAY 4 STARTS... NOW!
a = start[15] - 0.06; b = W(15, 9) - 0.08; d = W(15, 22) - 0.08; e = W(15, 24) - 0.05
dcut(a, K3((0, SEC(40, 640), 40, None), (b - a, SEC(46, 640), 46, 'sine')), M(AFT, slLook=-1, slMouth=K((a, 0), (W(15, 8), 0), (W(15, 8) + 0.2, 1)), tilt23=1.0), cy=840)
fx(a, 'pop'); fx(W(15, 8), 'growl')
V13 = lambda s: A(0, 0, -30, 270, 520, s)
dcut(b, K3((0, V13(11.2), 11.2, None), (d - b, V13(12.4), 12.4, 'sine')), M(AFT, dgGhost=g(b + 0.1, b + 0.9, 0, 3), dgQ=1, dgGmax=3, dgNames=['A TRAP?', 'A ROOM?', 'A NEW MONSTER?'], dgKinds=[0, 3, 1], tilt23=2.2,
     dgIcons=K((b, 0), (W(15, 16) - 0.05, 0), (W(15, 16) + 0.28, 1, 'linear'), (W(15, 18) - 0.05, 1), (W(15, 18) + 0.28, 2, 'linear'), (W(15, 21) - 0.05, 2), (W(15, 21) + 0.28, 3, 'linear'))), cy=820)
fx(b, 'pops'); fx(W(15, 16), 'pop'); fx(W(15, 18), 'pop'); fx(W(15, 21), 'pop'); fx(W(15, 21) + 0.1, 'chime')
cards.append({'type': 'vote', 't0': round(W(15, 9) - 0.02, 2), 't1': round(e - 0.08, 2), 'y': 300, 'l1': 'WHAT DO WE', 'l2': '*BUILD NEXT?*', 'pill': 'YOU DECIDE'})
ZP = PZ(ZC, 0.88)
dcut(d, K3((0, A(*ZP, 270, 600, 110), 110, None), (e - d, A(*ZP, 270, 600, 130), 130, 'sine')), M(AFT, zu=ZC, zmouth=2, zears=1, zwig=1, zglow=1, tilt23=0.4), cy=760); fx(d, 'impact')
dcut(e, K3((0, SEC(40, 560), 40, None), (D - e, SEC(44, 560), 44, 'sine')), M(AFT, slLook=-1, slMouth=1, tilt23=0.6), cy=820)
cards.append({'type': 'endcard', 't0': round(e + 0.02, 2), 't1': D + 0.5, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 4', 'pill': 'FOLLOW FOR DAY 4'})
flash(e, 0.7); fx(e, 'impact'); fx(e, 'boom'); fx(round(D - 0.03, 2), 'cut')
for k in (2, 3, 6, 8, 12): fx(start[k] - 0.06, 'whoosh')

# ------------------------------------------------------------------ the heartbeat
BEAT = 60 / 104; beats = []
anchors = [(0.0, 2 * BEAT), (start[9] - 0.06, 2 * BEAT), (start[10] - 0.06, None), (KILL + 0.1, 2 * BEAT)]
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
AUD = [(start[9] - 0.06, KILL)]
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
    'name': 'Infinite Dungeon · Day 3 · The pit', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'title': {'text': 'DAY 3', 'word': 'DUNGEON', 'out': round(t1b - 0.22, 2), 'y': 285},
    'hud': {'from': H0, 'to': round(e, 2), 'day': 3, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN', 'evoMax': 1000, 'evoUnit': 'XP', 'builds': 2, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 170], [round(W(6, 10), 2), 170], [round(W(6, 13) + 0.3, 2), 360]],
            'clock': holds([[H0, '7:10 AM'], [round(start[6] - 0.1, 2), '8:02 AM'], [round(start[6] - 0.06, 2), '6:30 PM'], [round(start[8] - 0.1, 2), '6:51 PM'], [round(start[8] - 0.06, 2), '11:40 PM'], [round(start[9] - 0.06, 2), '12:25 AM'], [D, '1:10 AM']]),
            'villagers': [[0, 6], [round(W(4, 3), 2), 6], [round(W(4, 3) + 0.3, 2), 8], [round(W(11, 8), 2), 8], [round(W(11, 8) + 0.3, 2), 9]],
            'houses': [[0, 1], [round(W(3, 29) - 0.02, 2), 1], [round(W(3, 29) + 0.3, 2), 2]], 'dragon': [[0, 97]], 'dragonPulse': [round(W(12, 9), 2)], 'rules': [[0, 4]],
            'deltas': [{'t0': round(W(3, 29), 2), 'text': '+1 BUILD', 'color': '#ffd43b'}, {'t0': round(W(4, 3), 2), 'text': '+2 SLIMES', 'color': '#8fd45a'}, {'t0': round(W(11, 8), 2), 'text': '+1 SLIME', 'color': '#8fd45a'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 104, 'key': 'C', 'sections': [[0, 'hook'], [round(t1c, 2), 'build'], [round(t1e, 2), 'hush'], [round(start[2] - 0.06, 2), 'calm'], [round(start[3] - 0.06, 2), 'build'],
                                                             [round(start[4] - 0.06, 2), 'dungeon'], [round(start[5] - 0.06, 2), 'hush'], [round(start[6] - 0.06, 2), 'build'], [round(start[7] - 0.06, 2), 'calm'],
                                                             [round(start[8] - 0.06, 2), 'hush'], [round(W(8, 2) - 0.08, 2), 'dungeon'], [round(start[9] - 0.06, 2), 'rise'], [round(W(9, 10) - 0.08, 2), 'hush'],
                                                             [round(start[10] - 0.06, 2), 'battle'], [round(KILL + 0.3, 2), 'hush'], [round(W(12, 7) - 0.08, 2), 'rise'], [round(start[13] - 0.06, 2), 'build'], [round(start[14] - 0.06, 2), 'rise'], [round(start[15] - 0.06, 2), 'end']]},
              'cave': [[round(start[2] - 0.06, 2), round(start[8] - 0.06, 2)], [round(start[9] - 0.06, 2), round(W(12, 7) - 0.08, 2)], [round(start[13] - 0.06, 2), D]],
              'sfx': sorted([s_ for s_ in sfx if s_[1]]), 'voice': [[f'voice/tight-{k:02d}.wav', start[k]] + ([VGAIN[k]] if k in VGAIN else []) for k in range(1, NT + 1)]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), f'· spectacle at {SPEC:.1f} s ({100 * SPEC / D:.0f}%)', '· takes', {k: start[k] for k in start})
