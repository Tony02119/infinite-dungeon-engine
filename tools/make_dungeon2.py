"""Infinite Dungeon · Day 2 — "The treasure room", cut on the voice (13 ElevenLabs takes in episodes/dungeon2/voice).
Vote of Day 1: @stompie_abrahams, "We gotta have a treasure room first to honour each kill" (129 likes, liked by the author); 170 new followers since Day 1.
Producer's choices (23 Nov 2026): "each kill" = the dead of the village burned by the Dragon King in Infinite Wood; a door behind the Heart, a staircase going
even deeper, a treasure room twice the size of the Heart's, built by Zero; at dawn carts of gold wait at the cave (22,990 coins, one for every follower who was
there); the skeletons carry it down; a thief comes at midnight, the patrol kills him in the tunnel; new rule: every 100 shares, one more skeleton on patrol.
Rules: 1 follower = +1 XP for Zero (170 / 1,000), top comment = 1 build a day (BUILDS 1), heroes every night, Legendary Hero on day 100 (98 days left).
"""
import json, math, os, sys
def M(*ds, **kw):                                                                 # merge dicts
    o = {}
    for d_ in ds: o.update(d_)
    o.update(kw); return o

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'dungeon2'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from dg_path import U as PU, at as PAT, CU, cp_at as CPAT, CPL                        # the heroes' way (cave, coils) and the carriers' way (carts to the gold)
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
WD = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'words.json'))).items()}
E23 = json.load(open(os.path.join(ROOT, 'episodes', 'day23', 'episode.json'))); ALL, DATA = E23['set'], E23['data']     # the village of Infinite Wood, for the memories
GAP = {1: 0.3, 2: 0.3, 3: 0.3, 4: 0.35, 5: 0.3, 6: 0.3, 7: 0.3, 8: 0.25, 9: 0.25, 10: 0.35, 11: 0.35, 12: 0.3, 13: 0.0}
NT = 13
VGAIN = {4: 1.85, 5: 1.15, 10: 1.4, 11: 1.25}
start, t = {}, 0.15
for k in range(1, NT + 1):
    start[k] = round(t, 3); t += PH[k]['dur'] + GAP[k]
W = lambda k, i: round(start[k] + WD[k][i][1], 3)
WE = lambda k, i: round(start[k] + WD[k][i][2], 3)
VOICE_END = start[NT] + PH[NT]['dur']; D = round(VOICE_END + 2.0, 2)
PI = math.pi

# ------------------------------------------------------------------ captions: (text, number of spoken words)
CAPS = {
    1: [("THIS GOBLIN\nIS *ZERO*,", 4), ("AND *YOU* BUILD\nHIS DUNGEON.", 5), ("EVERY DAY,", 2), ("THE MOST LIKED\nCOMMENT", 4), ("BUILDS\n*ONE THING*.", 3), ("TODAY,\nYOU GAVE HIM", 4), ("A ROOM\nFULL OF *GOLD*...", 5), ("AND TONIGHT,", 2), ("SOMEONE'S COMING", 2), ("TO !STEAL! IT.", 3)],
    2: [("YOU *VOTED*.", 2), ("STOMPIE WROTE:", 2), ("\"WE GOTTA HAVE\nA *TREASURE ROOM*", 6), ("FIRST,", 1), ("TO *HONOUR*\nEACH KILL.\"", 4), ("*129* OF YOU", 7), ("AGREED.", 1), ("SO, STOMPIE...", 2), ("THIS ONE'S\n*YOURS*.", 3)],
    3: [("ZERO GOT\nTO *WORK*.", 4), ("BEHIND\nTHE HEART,", 3), ("HE DUG\nA *DOOR*...", 4), ("A *STAIRCASE*", 2), ("GOING\nEVEN *DEEPER*...", 3), ("AND AT\nTHE BOTTOM,", 4), ("A *TREASURE ROOM*.", 3), ("*TWICE* THE SIZE", 3), ("OF THE HEART'S.", 3)],
    4: [("WHY A\nTREASURE ROOM?", 4), ("TO HONOUR\nOUR !DEAD!.", 4)],
    5: [("AT *DAWN*,", 2), ("CARTS WERE\nWAITING", 3), ("AT THE CAVE.", 3), ("FULL OF *GOLD*.", 3), ("*22,990*\nCOINS...", 8), ("ONE FOR\nEVERY ONE OF YOU", 6), ("WHO WAS *THERE*.", 3)],
    6: [("SO THE\n*SKELETONS*", 3), ("CARRIED IT DOWN", 3), ("THE SPIRAL,", 2), ("BEHIND\nTHE HEART,", 3), ("COIN\nAFTER *COIN*,", 3), ("WITH THE\nHEROES' GOLD", 4), ("ON TOP.", 2), ("REMEMBER\nRULE *#5*?", 4), ("WE NEVER FORGET\nOUR !DEAD!.", 5)],
    7: [("AND WHILE\nTHEY WORKED,", 4), ("*170* OF YOU\nJOINED.", 7), ("THAT'S *170 XP*", 7), ("FOR *ZERO*.", 2), ("*830* TO GO.", 6)],
    8: [("THEN...", 1), ("!MIDNIGHT!.", 1), ("JUST ONE HERO", 3), ("THIS TIME.", 2), ("NO ARMOR.", 2), ("NO SWORD.", 2), ("JUST A *HOOD*...", 3), ("AND VERY\nQUIET FEET.", 4), ("A !THIEF!.", 2)],
    9: [("HE'D SEEN\nTHE CARTS", 4), ("BY CHANCE.", 2), ("HE PICKED UP\n*ONE COIN*", 5), ("THEY LEFT BEHIND...", 3), ("AND CAME BACK\nFOR *MORE*.", 5), ("BUT IN\nTHE TUNNEL,", 4), ("THE *SKELETONS*\nWERE ON PATROL.", 5)],
    10: [("ONE STEP\n*TOO LOUD*...", 4), ("AND THEY\n!SAW HIM!.", 4), ("HE *RAN*,", 2), ("BUT THE SKELETONS\nWERE !FASTER!.", 5), ("THE THIEF\nNEVER MADE IT", 5), ("!OUT!.", 1)],
    11: [("ZERO TOOK\nTHE *COIN* BACK", 5), ("FROM HIS HAND...", 3), ("AND PUT IT", 3), ("RIGHT WHERE\nIT *BELONGS*.", 4)],
    12: [("TWO NIGHTS.", 2), ("*4* HEROES.", 2), ("!NONE! CAME OUT.", 3), ("BUT NOW THERE'S\n*GOLD* DOWN HERE...", 6), ("AND MORE\nWILL !COME!.", 4), ("*98 DAYS*", 3), ("UNTIL THE\n!LEGENDARY HERO!.", 4)],
    13: [("SAME *RULES*,", 2), ("PLUS A *NEW* ONE:", 4), ("EVERY *100* SHARES,", 3), ("ONE MORE\n*SKELETON*", 3), ("JOINS THE PATROL.", 3), ("SO, WHAT DO WE\n*BUILD NEXT*?", 6), ("A *TRAP*\nAT THE DOOR?", 5), ("A *MONSTER*\nIN THE TUNNEL?", 5), ("YOU *DECIDE*.", 2), ("DAY 3 STARTS...", 3), ("!NOW!!", 1)],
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

# ================================================================== take 1 · THIS GOBLIN IS ZERO, AND YOU BUILD HIS DUNGEON. EVERY DAY, THE MOST LIKED COMMENT BUILDS ONE THING. TODAY, YOU GAVE HIM A ROOM FULL OF GOLD... AND TONIGHT, SOMEONE'S COMING TO STEAL IT.
t1b = W(1, 4) - 0.08; t1c = W(1, 9) - 0.08; t1d = W(1, 18) - 0.08; t1e = W(1, 27) - 0.08
dcut(0.0, K3((0, A(*ZHH, 270, 600, 96), 96, None), (t1b, A(*ZHH, 270, 600, 108), 108, 'sine')), M(FULL, ZHEAP, dgCoin1=1, zmouth=2, zears=0.9, zglow=1, tilt23=0.4,
     dgLab=[{'x': ZHH[0], 'y': ZHH[1], 'z': ZHH[2] + 0.4, 'text': 'ZERO', 'sub': 'THE GOBLIN', 't0': round(W(1, 3) - 0.03, 2), 'dx': 92, 'dy': -40, 'size': 40, 'col': '#8fd45a'}]), cy=830, hud=False)
fx(0.0, 'impact'); fx(0.0, 'coins'); fx(W(1, 3), 'pop')
dcut(t1b, K3((0, A(*ZHH, 270, 600, 108), 108, None), (t1c - t1b, A(0, 0, -6, 270, 250, 6.3), 6.3, 'inout')), M(FULL, ZHEAP, dgCoin1=1, zmouth=2, zears=0.9, tilt23=g(t1b, t1c, 0.4, 2.2)), cy=780, hud=False)
fx(t1b, 'whoosh'); fx(t1b + 0.3, 'wind')
dcut(t1c, K3((0, WIDE, 6.3, None), (t1d - t1c, A(0, 0, -6, 270, 250, 6.7), 6.7, 'sine')), M(FULL, ZHEAP, dgGhost=g(W(1, 14), W(1, 16) + 0.3, 0, 3), dgQ=1, dgGmax=3, dgOrd=1, tilt23=2.2), cy=790, hud=False, wide=True)
fx(W(1, 15), 'pops')
scut(t1d, t1e, -8, -4.5, -80, 270, 560, 22, 26, M(FULL, ZHEAP, zmouth=2, zears=0.8, tilt23=1.0), cy=780, hud=False); fx(t1d, 'coins'); flash(t1d, 0.25)
TC = cw(0.7, 2.7)                                                                   # the thief, in the mouth of the cave
scut(t1e, start[2] - 0.06, TC[0], TC[1], 1.0, 270, 470, 46, 56, dict(dgCarts=1, dgCartGold=0, tx=TC[0], ty=TC[1], tz=0, tf=-1, tsneak=1, tlook=K((t1e, 0), (W(1, 31), 0), (W(1, 31) + 0.3, 1, 'out')), ta=g(t1e, t1e + 0.5, 0, 1), dgTorch=0.6, tilt23=0.8), cy=760, hud=False)
fx(t1e, 'hush'); fx(W(1, 32), 'squeak')

# ================================================================== take 2 · YOU VOTED. STOMPIE WROTE: "WE GOTTA HAVE A TREASURE ROOM FIRST, TO HONOUR EACH KILL." 129 OF YOU AGREED. SO, STOMPIE... THIS ONE'S YOURS.
a = start[2] - 0.06; b = W(2, 23) - 0.08
scut(a, b, *ZEH, 270, 560, 70, 80, M(PRE, ZE, zlooky=-1, zears=0.6, zlook=0.2, tilt23=0.4), cy=700, hud=False)
cards.append({'type': 'mlc', 't0': round(start[2], 2), 't1': round(W(2, 2) - 0.1, 2), 'y': 230, 'text': 'A TREASURE ROOM', 'head': 'MOST LIKED COMMENT'})
cards.append({'type': 'comment', 't0': round(W(2, 2) - 0.08, 2), 't1': round(b - 0.1, 2), 'y': 228, 'user': 'stompie_abrahams', 'badge': 'LIKED BY AUTHOR', 'text': 'We gotta have a treasure room first to honour each kill \U0001F525', 'likes': 129})
fx(start[2] + 0.3, 'pop'); fx(W(2, 2), 'pop'); fx(W(2, 16), 'chime')
scut(b, start[3] - 0.06, *ZEH, 270, 560, 118, 132, M(PRE, ZE, zmouth=K((b, 0), (W(2, 25), 0), (W(2, 25) + 0.02, 2)), zears=1, zwig=1, zpick=g(W(2, 26), W(2, 27), 0, 1), zsw=0.8, tilt23=0.4), cy=830, hud=False)
fx(W(2, 25), 'chime'); fx(W(2, 27), 'shing')

# ================================================================== take 3 · ZERO GOT TO WORK. BEHIND THE HEART, HE DUG A DOOR... A STAIRCASE GOING EVEN DEEPER... AND AT THE BOTTOM, A TREASURE ROOM. TWICE THE SIZE OF THE HEART'S.
a = start[3] - 0.06; b = W(3, 11) - 0.08; c = W(3, 16) - 0.08; d = W(3, 23) - 0.08; e3 = start[4] - 0.06
DOORZ = dict(zx=K((a, -0.7), (a + 0.9, -2.0, 'inout')), zy=K((a, -4.0), (a + 0.9, -5.75, 'inout')), zz=ZF, zrun=K((a, 0.8), (a + 0.9, 0.8), (a + 1.0, 0)), zf=1)
scut(a, b, -2.4, -5.2, -64, 270, 560, 44, 50, M(PRE, DOORZ, zpick=1, zsw=g(a + 1.1, b, 0, (b - a - 1.1) / 0.42), dgDoor=g(W(3, 7), W(3, 10) + 0.4, 0, 1), dgDust=0.6, tilt23=0.6), cy=760,
     shakes=[[round(a + 1.1 + 0.33 + 0.42 * i - a, 2), 3] for i in range(int((b - a - 1.1) / 0.42))])
for i in range(int((b - a - 1.1) / 0.42)): fx(a + 1.1 + 0.33 + 0.42 * i, 'stone' if i % 3 == 0 else 'thud')
STAIRZ = dict(PRE, dgDoor=1, zx=-2.0, zy=-5.75, zz=ZF, zpick=1, zsw=0.9, zf=-1)
dcut(b, K3((0, A(-2.2, -7.6, -65.5, 270, 540, 50), 50, None), (c - b, A(-2.2, -12.4, -70.0, 270, 560, 42), 42, 'inout')), dict(STAIRZ, dgStair=g(b, c - 0.1, 0, 1), tilt23=1.2), cy=780)
fx(b, 'stone'); fx(b + 0.5, 'stone'); fx(b + 1.0, 'thud')
dcut(c, K3((0, A(-6, -5, -76, 270, 520, 20), 20, None), (d - c, A(-6, -5, -76, 270, 520, 22.5), 22.5, 'sine')),
     dict(PRE, dgDoor=1, dgStair=1, dgVault=g(c, d - 0.15, 0, 1), zx=-4.0, zy=-6.2, zz=VZ, zpick=1, zsw=g(c, d, 0, (d - c) / 0.4), zf=1, tilt23=1.2), cy=790)
fx(c, 'boom'); fx(c + 0.4, 'stone'); fx(c + 1.0, 'hammer'); fx(c + 1.7, 'hammer'); fx(d - 0.5, 'ignite'); fx(d - 0.35, 'ignite')
dcut(d, K3((0, A(-4, -4, -72, 270, 470, 13.5), 13.5, None), (e3 - d, A(-4, -4, -72, 270, 470, 14.5), 14.5, 'sine')), M(PRE, BUILT, zx=-4.7, zy=-8.2, zz=-77, zpick=1, zsw=0.9, zf=1, tilt23=1.6,
     dgLab=[{'x': -2.3, 'y': -3.3, 'z': -59.5, 'text': 'THE HEART', 't0': round(d + 0.1, 2), 'dx': 88, 'dy': 6, 'size': 24, 'col': '#ff5a68'},
            {'x': -8.5, 'y': -4.5, 'z': -71, 'text': 'THE TREASURE ROOM', 'sub': '@stompie_abrahams', 'subSize': 15, 't0': round(W(3, 23), 2), 'dx': 0, 'dy': 150, 'size': 30}]), cy=800)
cards.append({'type': 'pill', 't0': round(W(3, 23), 2), 't1': round(e3 - 0.1, 2), 'y': 250, 'text': '2X', 'sub': 'TWICE THE SIZE', 'border': '#ffd43b', 'color': '#ffd43b'})
fx(d, 'impact'); fx(W(3, 23), 'chime'); flash(d, 0.3)

# ================================================================== take 4 · WHY A TREASURE ROOM? / TO HONOUR OUR DEAD.   (the room, still empty; the memory of the village burning)
a = start[4] - 0.06; b = W(4, 4) - 0.08
scut(a, b, -8, -4.5, -81, 270, 560, 30, 33, M(PRE, BUILT, zx=-6.0, zy=-3.0, zz=VZ, zf=-1, zlook=-0.6, zears=-0.2, dgAmb=0.8, tilt23=0.8), cy=790)
fx(a, 'hush')
cut(b, cam(0, -200, 0.11, 0.12), night=0.65, noHud=True, set=dict(nightTint=MOON, dome22=0, raze23=3800, fire23=1, smoke23=1, tilt23=2.4, fg23='embers', fgn23=1.3,
    dkx23=g(b, start[5], -2200, 1800), dky23=-600, dkz23=700, dka23=0.1, dks23=1, dkfire23=1))
fx(b, 'fire'); flash(b + 0.02, 0.3)

# ================================================================== take 5 · AT DAWN, CARTS WERE WAITING AT THE CAVE. FULL OF GOLD. 22,990 COINS... ONE FOR EVERY ONE OF YOU WHO WAS THERE.
a = start[5] - 0.06; b = W(5, 8) - 0.08; c = W(5, 19) - 0.08
DAWN = dict(BUILT, dgGold=1, dgDawn=1, dgCarts=1, dgCartGold=1, dgTorch=0.7)
dcut(a, K3((0, A(-11.5, -11.5, 0, 270, 640, 8.0), 8.0, None), (b - a, A(-10.5, -8.5, 0, 270, 620, 14), 14, 'inout')), dict(DAWN, tilt23=2.2), cy=820, hud=True)
fx(a, 'wind'); fx(a + 0.3, 'bell'); fx(W(5, 2), 'hooves')
scut(b, c, CART2[0] + 1.5, CART2[1] - 0.2, 1.2, 270, 560, 34, 40, dict(DAWN, tilt23=1.0), cy=800); fx(b, 'coins')
cards.append({'type': 'count', 't0': round(W(5, 11) - 0.05, 2), 't1': round(c - 0.1, 2), 'y': 300, 'n': 22990, 'dur': 1.9, 'sub': 'COINS'})
fx(W(5, 11), 'coins'); fx(W(5, 18), 'chime'); flash(W(5, 18), 0.2)
cut(c, cam(0, -300, 0.2, 0.24), night=0, noHud=True, wide=True, set=dict(nightTint=GOLDT, tilt23=1.6, fg23='dust', fgn23=0.7)); flash(c, 0.4); fx(c, 'chime'); fx(c + 0.2, 'crowd')

# ================================================================== take 6 · SO THE SKELETONS CARRIED IT DOWN THE SPIRAL, BEHIND THE HEART, COIN AFTER COIN, WITH THE HEROES' GOLD ON TOP. REMEMBER RULE #5? WE NEVER FORGET OUR DEAD.
a = start[6] - 0.06; b = W(6, 5) - 0.08; c = W(6, 8) - 0.08; d = W(6, 11) - 0.08; e = W(6, 14) - 0.08; f6 = W(6, 20) - 0.08; e6 = start[7] - 0.06
CARRY = dict(BUILT, dgGold=1, cN=5, cGap=1.9, dgTorch=1)
dcut(a, K3((0, A(-11, -9, 0, 270, 560, 24), 24, None), (b - a, A(-11.3, -10.5, 0, 270, 560, 26), 26, 'sine')), dict(CARRY, dgDawn=0.7, dgCarts=1, dgCartGold=g(a, b, 1, 0.6), cu=g(a, b, 1.5, 7.2), tilt23=1.2), cy=800)
fx(a, 'bones'); fx(a + 0.3, 'march')
dcut(b, K3((0, A(0, 0, -30, 270, 470, 12.5), 12.5, None), (c - b, A(0, 0, -36, 270, 470, 12.5), 12.5, 'sine')), dict(CARRY, cu=g(b, c, 113, 120), cN=12, cGap=8.5, tilt23=1.6), cy=800)
fx(b, 'whoosh'); fx(b + 0.2, 'steps')
dcut(c, K3((0, A(-1.5, -4.5, -64, 270, 470, 30), 30, None), (d - c, A(-1.5, -5.5, -65, 270, 480, 32), 32, 'sine')), dict(CARRY, cu=g(c, d, 183.0, 186.6), cGap=1.6, tilt23=1.0), cy=800)
fx(c, 'steps')
dcut(d, K3((0, A(-6, -5, -79, 270, 500, 24), 24, None), (e - d, A(-6, -5, -79, 270, 500, 25.5), 25.5, 'sine')), dict(CARRY, cu=g(d, e, 211.5, 216.0), cGap=1.5, dgVGold=g(d, e, 0.15, 0.9), tilt23=1.0), cy=800)
for i in range(4): fx(d + 0.15 + 0.32 * i, 'coins')
TOPZ = dict(BUILT, dgVGold=1, dgGold=0, **ZHEAP)
dcut(e, K3((0, A(*ZHH, 270, 600, 62), 62, None), (f6 - e, A(*ZHH, 270, 600, 70), 70, 'sine')), dict(TOPZ, dgVTop=g(W(6, 17), W(6, 19), 0, 1), zcoin=K((e, 0), (W(6, 16), 0), (W(6, 16) + 0.2, 1), (W(6, 18), 1), (W(6, 18) + 0.2, 0)), zmouth=2, zears=0.8, tilt23=0.6), cy=780)
fx(W(6, 18), 'coins'); fx(W(6, 19), 'chime')
dcut(f6, K3((0, A(-17, -4.0, -77.2, 270, 470, 30), 30, None), (e6 - f6, A(-17, -4.0, -77.2, 270, 470, 36), 36, 'sine')), M(FULL, ZHEAP, dgEngr=g(W(6, 20), W(6, 23), 0, 1), tilt23=1.0), cy=760)
cards.append({'type': 'rule', 't0': round(W(6, 21) - 0.03, 2), 't1': round(e6 - 0.1, 2), 'y': 250, 'n': 5, 'text': 'WE NEVER FORGET OUR DEAD'})
fx(f6, 'hush'); fx(W(6, 21), 'bell')

# ================================================================== take 7 · AND WHILE THEY WORKED, 170 OF YOU JOINED. THAT'S 170 XP FOR ZERO. 830 TO GO.
a = start[7] - 0.06; b = W(7, 11) - 0.08; c = W(7, 20) - 0.08; e7 = start[8] - 0.06
dcut(a, K3((0, A(0, 0, -6, 270, 250, 6.3), 6.3, None), (b - a, A(0, 0, -6, 270, 260, 6.9), 6.9, 'sine')), M(FULL, ZHEAP, cu=g(a, b, 100, 112), cN=12, cGap=8.5, dgDawn=g(a, b, 0.4, 0), tilt23=2.2), cy=800)
fx(a, 'march'); fx(W(7, 4), 'pops')
cards.append({'type': 'count', 't0': round(W(7, 4) - 0.05, 2), 't1': round(b - 0.1, 2), 'y': 300, 'n': 170, 'dur': 1.0, 'suffix': '', 'sub': 'NEW FOLLOWERS', 'color': '#8fd45a'})
dcut(b, K3((0, A(*ZHH, 270, 600, 84), 84, None), (c - b, A(*ZHH, 270, 600, 96), 96, 'sine')), M(FULL, ZHEAP, zmouth=2, zears=1, zwig=1, zglow=1, zpop=K((b, 1), (W(7, 15), 1), (W(7, 15) + 0.05, 0.9), (W(7, 15) + 0.35, 1.06, 'back'), (W(7, 15) + 0.7, 1, 'sine')), tilt23=0.4,
     dgLab=[{'x': ZHH[0], 'y': ZHH[1], 'z': ZHH[2] + 0.5, 'text': '+170 XP', 't0': round(W(7, 13) - 0.03, 2), 'dx': 0, 'dy': -96, 'size': 46, 'col': '#8fd45a'}]), cy=760)
fx(W(7, 13), 'evolve'); fx(W(7, 15), 'chime'); flash(W(7, 15), 0.2)
scut(c, e7, -8, -4.5, -80, 270, 600, 20, 21.5, M(FULL, ZHEAP, zmouth=2, zears=0.8, tilt23=1.0), cy=800)
cards.append({'type': 'evo', 't0': round(c + 0.02, 2), 't1': round(e7 - 0.1, 2), 'y': 280, 'head': 'NEXT EVOLUTION', 'sub': '830 XP TO GO', 'count': '170 / 1,000 XP', 'frac': 0.17})
fx(c, 'pop')

# ================================================================== take 8 · THEN... MIDNIGHT. JUST ONE HERO THIS TIME. NO ARMOR. NO SWORD. JUST A HOOD... AND VERY QUIET FEET. A THIEF.
a = start[8] - 0.06; b = W(8, 2) - 0.08; c = W(8, 7) - 0.08; d = W(8, 11) - 0.08; e = W(8, 14) - 0.08; f = W(8, 18) - 0.08; e8 = start[9] - 0.06
NIGHT = M(FULL, ZHEAP, dgTorch=1)
dcut(a, K3((0, A(-20, -20, 8, 270, 600, 7.0), 7.0, None), (b - a, A(-20, -20, 8, 270, 600, 7.6), 7.6, 'sine')), dict(NIGHT, tilt23=2.0), cy=800)
fx(W(8, 1) - 0.02, 'bell'); fx(W(8, 1), 'impact'); flash(W(8, 1), 0.2)
TU0 = 26.0; TSP = 1.05                                                              # the thief on the path: metres, metres per second (sneaking)
def tu(t_): return TU0 + TSP * (t_ - b)
THIEF = lambda t0, t1: dict(NIGHT, tu=g(t0, t1, tu(t0), tu(t1)), tsneak=1, tdir=1)
p = PZ(tu(b)); p1 = PZ(tu(c))
scut(b, c, p[0], p[1], p[2] + 0.8, 270, 500, 26, 30, THIEF(b, c), cy=800, end=(p1[0], p1[1], 0.8, 270, 500)); fx(b, 'steps')
p = PAT(tu(c)); scut(c, d, p[0], p[1], 0.9, 270, 470, 72, 80, THIEF(c, d), cy=760, end=(PAT(tu(d))[0], PAT(tu(d))[1], 0.9, 270, 470))
p = PAT(tu(d)); scut(d, e, p[0], p[1], 1.55, 270, 470, 140, 158, THIEF(d, e), cy=760, end=(PAT(tu(e))[0], PAT(tu(e))[1], 1.55, 270, 470)); fx(d + 0.1, 'hush')
p = PAT(tu(e)); scut(e, f, p[0], p[1], 0.1, 270, 470, 150, 160, THIEF(e, f), cy=760, end=(PAT(tu(f))[0], PAT(tu(f))[1], 0.1, 270, 470)); fx(e + 0.1, 'steps')
p = PAT(tu(f)); scut(f, e8, p[0], p[1], 0.9, 270, 480, 52, 58, dict(THIEF(f, e8), tlook=K((f, 0), (f + 0.2, 1, 'out')),
     dgLab=[{'x': p[0], 'y': p[1], 'z': 2.1, 'text': 'THE THIEF', 't0': round(W(8, 19) - 0.03, 2), 'dx': 70, 'dy': -50, 'size': 34, 'col': '#c9a6ff'}]), cy=760, end=(PAT(tu(e8))[0], PAT(tu(e8))[1], 0.9, 270, 480))
fx(W(8, 19), 'impact'); flash(W(8, 19), 0.2)

# ================================================================== take 9 · HE'D SEEN THE CARTS BY CHANCE. HE PICKED UP ONE COIN THEY LEFT BEHIND... AND CAME BACK FOR MORE. BUT IN THE TUNNEL, THE SKELETONS WERE ON PATROL.
a = start[9] - 0.06; b = W(9, 6) - 0.08; c = W(9, 14) - 0.08; d = W(9, 19) - 0.08; e9 = start[10] - 0.06
HIDE = (-17.0, -3.6, 0); PICK = (CART2[0] + 0.9, CART2[1] + 0.9, 0)
MEM = dict(BUILT, dgVGold=1, dgDawn=1, dgCarts=1, dgCartGold=0, cu=-50, tilt23=1.0)
scut(a, b, (HIDE[0] + CART2[0]) / 2, (HIDE[1] + CART2[1]) / 2 + 0.6, 0.6, 270, 500, 30, 34, dict(MEM, tx=HIDE[0], ty=HIDE[1], tz=0, tf=1, tsneak=1, tlook=0, dgCartGold=1, cu=g(a, b, 2, 7.5), cN=5, cGap=1.9), cy=800, hud=False)
fx(a, 'whoosh'); flash(a, 0.3)
scut(b, c, PICK[0], PICK[1], 0.6, 270, 480, 64, 72, dict(MEM, tx=g(b, b + 0.8, HIDE[0] + 2.5, PICK[0], 'out'), ty=g(b, b + 0.8, HIDE[1] + 0.2, PICK[1], 'out'), tz=0, tf=1, tsneak=1, tcoin=K((b, 0), (W(9, 8), 0), (W(9, 8) + 0.25, 1)), tlook=K((b, 0), (W(9, 11), 0), (W(9, 11) + 0.25, 1))), cy=780, hud=False)
fx(W(9, 9), 'coins'); fx(W(9, 10), 'chime')
p = PAT(42.0); scut(c, d, p[0], p[1], 1.0, 270, 470, 40, 46, dict(NIGHT, tu=g(c, d, 40.5, 43.6), tsneak=1, tdir=1, tcoin=1), cy=780); fx(c, 'whoosh'); fx(c + 0.3, 'drip')
PU5 = PU(4, 30)                                                                     # the patrol comes up coil 4, the thief comes down coil 5
dcut(d, K3((0, A(0, 0, -14, 270, 470, 17), 17, None), (e9 - d, A(0, 0, -16, 270, 470, 18), 18, 'sine')), dict(NIGHT, tu=g(d, e9, 60.5, 66.5), tsneak=1, tdir=1, pu=g(d, e9, 95.5, 91.0), pdir=-1, pN=2, pGap=1.4), cy=800)
fx(d, 'bones'); fx(d + 0.6, 'steps')

# ================================================================== take 10 · ONE STEP TOO LOUD... AND THEY SAW HIM. HE RAN, BUT THE SKELETONS WERE FASTER. THE THIEF NEVER MADE IT OUT.
a = start[10] - 0.06; b = W(10, 4) - 0.08; c = W(10, 8) - 0.08; d = W(10, 10) - 0.08; e = W(10, 15) - 0.08; e10 = start[11] - 0.06; KILL = W(10, 20)
TA, PA, TK = 84.5, 90.2, 60.0                                                         # the thief steps on coil 4, the patrol stands at its corner, he dies at the corner of coil 5
IN4, OUT5 = 82.6, 68.7                                                                # between them, the back of the spiral (hidden)
TKEYS = K((a, TA - 1.2), (W(10, 1), TA, 'out'), (c, TA), (c + 0.45, IN4 - 0.3, 'linear'), (c + 1.15, OUT5, 'linear'), (KILL, TK, 'out'))
PKEYS = K((a, 91.0), (b, PA, 'out'), (c + 0.25, PA), (c + 1.05, IN4 - 0.3, 'linear'), (c + 1.85, OUT5, 'linear'), (KILL, TK + 0.8, 'out'))
CH = dict(NIGHT, tu=TKEYS, pu=PKEYS, pdir=-1, pN=2, pGap=1.3)
p = PZ(TA, 0.25); scut(a, b, *p, 270, 540, 118, 130, dict(CH, tsneak=1, tdir=1, tcoin=1, pwalk=K((a, 1), (b, 1), (b + 0.05, 0))), cy=780)
fx(W(10, 1) - 0.02, 'clink'); fx(W(10, 1), 'thud'); flash(W(10, 1), 0.15)
q = PZ(PA, 1.35); scut(b, c, *q, 270, 520, 78, 92, dict(CH, tsneak=1, tdir=1, tfear=1, tcoin=1, pwalk=0, pflare=g(W(10, 5), W(10, 6) + 0.2, 0, 1)), cy=780)
fx(W(10, 6), 'impact'); fx(W(10, 6) + 0.05, 'growl'); flash(W(10, 6), 0.25)
p = PZ(TA, 0.9); p1 = PZ(IN4 + 0.4, 0.9); scut(c, d, *p, 270, 470, 50, 46, dict(CH, trun=1, tfear=1, tdir=-1, tcoin=1, padv=1, pflare=1), cy=780, end=(*p1, 270, 470))
fx(c, 'steps'); fx(c + 0.2, 'whoosh')
WC = A(0, 0, -11.5, 270, 470, 17)
dcut(d, K3((0, WC, 17, None), (e - d, A(0, 0, -10.5, 270, 470, 19), 19, 'sine')), dict(CH, trun=1, tfear=1, tdir=-1, tcoin=1, padv=1, pflare=1), cy=800)
fx(d, 'march'); fx(d + 0.5, 'bones')
PK = PAT(TK)
p = PZ(TK + 1.2, 1.0); p1 = PZ(TK + 0.3, 1.0)
scut(e, e10, *p, 270, 480, 50, 58, dict(CH, trun=K((e, 1), (KILL, 1), (KILL + 0.1, 0)), tfear=1, tdir=-1, tcoin=1, ta=K((e, 1), (KILL + 0.18, 1), (KILL + 0.2, 0)), padv=1, pflare=1, pGap=K((e, 1.3), (KILL, 0.8)),
     tpoof=K((e, 0), (KILL - 0.12, 0), (KILL + 0.9, 1)), tcl=[PK[0], PK[1], PK[2]], tclv=K((e, 0), (KILL + 0.28, 0), (KILL + 0.3, 1)), tclc=K((e, 0), (KILL + 0.35, 0), (KILL + 0.6, 1))), cy=780, shakes=[[round(KILL - e, 2), 9]], end=(*p1, 270, 480))
fx(KILL - 0.1, 'clash'); fx(KILL, 'smash'); fx(KILL + 0.05, 'bones'); flash(KILL, 0.5)
SPEC = KILL

# ================================================================== take 11 · ZERO TOOK THE COIN BACK FROM HIS HAND... AND PUT IT RIGHT WHERE IT BELONGS.
a = start[11] - 0.06; b = W(11, 5) - 0.08; b2 = b + 0.55; c = W(11, 8) - 0.08; e11 = start[12] - 0.06
ZU = TK + 1.2                                                                        # Zero, next to the cloak
CLK = dict(tcl=[PK[0], PK[1], PK[2]], pu=TK + 3.4, pdir=-1, pN=2, pGap=1.0, pwalk=0)
p = PZ(TK + 1.9, 0.6); scut(a, b, *p, 270, 500, 62, 70, M(NIGHT, CLK, zu=ZU, zcoin=K((a, 0), (W(11, 2), 0), (W(11, 2) + 0.25, 1)), zmouth=0, zears=0.4, zlook=0.4,
     tclc=K((a, 1), (W(11, 2), 1), (W(11, 2) + 0.05, 0))), cy=780)
fx(W(11, 2), 'coins')
cut(b, [[0, 0, 0, 1.0], [round(b2 - b, 3), 0, 0, 1.08, 'sine']], night=0, noHud=True, drift=2, push=0, set=dict(dg=1, coinCU=1, tilt23=0, fg23='dust', fgn23=0.5), cy=800)     # the hidden clue: coin no. 1, half a second
fx(b, 'chime')
p = PZ(TK + 1.9, 0.7); scut(b2, c, *p, 270, 500, 52, 50, M(NIGHT, CLK, zu=ZU, zcoin=1, zmouth=2, zears=0.8, tclc=0), cy=780)
scut(c, e11, -9.5, -4.6, -80, 270, 560, 44, 50, M(FULL, ZHEAP, zcoin=K((c, 1), (W(11, 10), 1), (W(11, 10) + 0.1, 0)), dgCoin1=g(W(11, 10), W(11, 13), 0, 1), zmouth=2, zears=0.8, tilt23=0.6), cy=780)
fx(W(11, 10), 'coins'); fx(W(11, 13), 'chime'); flash(W(11, 13), 0.2)

# ================================================================== take 12 · TWO NIGHTS. 4 HEROES. NONE CAME OUT. BUT NOW THERE'S GOLD DOWN HERE... AND MORE WILL COME. 98 DAYS UNTIL THE LEGENDARY HERO.
a = start[12] - 0.06; b = W(12, 7) - 0.08; c = W(12, 13) - 0.08; d = W(12, 17) - 0.08; e12 = start[13] - 0.06
AFT = M(FULL, ZHEAP, dgCoin1=1, tcl=[PK[0], PK[1], PK[2]], tclc=0)
dcut(a, K3((0, WIDE, 6.3, None), (b - a, A(0, 0, -6, 270, 260, 6.8), 6.8, 'sine')), dict(AFT, tilt23=2.2), cy=800)
cards.append({'type': 'pill', 't0': round(W(12, 2) - 0.03, 2), 't1': round(b - 0.1, 2), 'y': 250, 'text': '4 HEROES', 'sub': 'NONE CAME OUT', 'border': '#ef5a4a', 'color': '#ffd43b'})
fx(W(12, 2), 'pop'); fx(W(12, 4), 'impact')
scut(b, c, -8, -4.5, -80, 270, 560, 20, 23, dict(AFT, tilt23=1.0), cy=800); fx(b, 'coins')
dcut(c, K3((0, A(-4, -30, 0, 270, 520, 11), 11, None), (d - c, A(-4, -26, 0, 270, 520, 12.5), 12.5, 'sine')), dict(AFT, hordeU=g(c, d, 2, 9), tilt23=2.0), cy=820)
fx(c, 'march'); fx(c + 0.4, 'horn')
VST = dict(dg=1, dgVista=1, tilt23=0, fg23='dust', fgn23=0.5)
cut(d, [[0, 0, 0, 1.1], [round(e12 - d, 3), 0, 20, 1.2, 'sine']], night=0, noHud=True, drift=5, push=0, set=dict(VST, lgGlow=1, lgEyes=g(d + 0.3, d + 0.6, 0, 1)), cy=775)
hb0 = round(W(12, 17) - 0.05, 2)
cards.append({'type': 'herobox', 't0': hb0, 't1': round(e12 - 0.15, 2), 'y': 205, 'from': 99, 'to': 98, 'flipAt': round(W(12, 18) - hb0, 2)})
fx(d, 'wind'); fx(W(12, 18), 'tick'); fx(W(12, 18) + 0.02, 'impact'); flash(W(12, 18), 0.2)

# ================================================================== take 13 · SAME RULES, PLUS A NEW ONE: EVERY 100 SHARES, ONE MORE SKELETON JOINS THE PATROL. SO, WHAT DO WE BUILD NEXT? A TRAP AT THE DOOR? A MONSTER IN THE TUNNEL? YOU DECIDE. DAY 3 STARTS... NOW!
a = start[13] - 0.06; b = W(13, 6) - 0.08; c = W(13, 15) - 0.08; d = W(13, 31) - 0.08; e = W(13, 33) - 0.05
dcut(a, K3((0, WIDE, 6.3, None), (b - a, A(0, 0, -6, 270, 250, 6.6), 6.6, 'sine')), dict(AFT, tilt23=2.2, dgAmb=0.8), cy=820)
cards.append({'type': 'rules', 't0': round(a + 0.1, 2), 't1': round(b - 0.08, 2), 'y': 300, 'head': 'SAME RULES', 'r1': '1 FOLLOWER = +1 XP FOR ZERO', 's1': 'AT 1,000 XP, ZERO EVOLVES', 'r2': 'TOP COMMENT = 1 BUILD A DAY', 's2': 'A TRAP, A ROOM, A MONSTER...',
              'r3': 'EVERY NIGHT, THE HEROES COME', 's3': 'IF THE HEART BREAKS: GAME OVER', 'at2': 0.12, 'at3': 0.24, 'r4': '100 SHARES = +1 SKELETON', 's4': 'ONE MORE ON PATROL', 'at4': round(W(13, 2) - a - 0.1, 2), 'new4': True})
fx(a, 'pop'); fx(W(13, 2), 'impact'); fx(W(13, 2) + 0.05, 'chime')
dcut(b, K3((0, A(0, 0, -11, 270, 520, 24), 24, None), (c - b, A(0, 0, -11, 270, 520, 26), 26, 'sine')), dict(AFT, pu=g(b, c, 62.0, 60.0), pdir=-1, pN=3, pGap=1.4, prise=g(W(13, 9), W(13, 11) + 0.2, 0, 1), tilt23=1.0), cy=800)
fx(W(13, 9), 'bones'); fx(W(13, 11), 'chime')
V13 = lambda s: A(0, 0, -30, 270, 520, s)
dcut(c, K3((0, V13(11.2), 11.2, None), (d - c, V13(12.4), 12.4, 'sine')), dict(AFT, dgGhost=g(c + 0.1, c + 0.9, 0, 2), dgQ=1, dgGmax=2, dgNames=['A TRAP?', 'A MONSTER?'], dgKinds=[0, 1], tilt23=2.2,
     dgIcons=K((c, 0), (W(13, 22) - 0.05, 0), (W(13, 22) + 0.28, 1, 'linear'), (W(13, 27) - 0.05, 1), (W(13, 27) + 0.28, 2, 'linear'))), cy=820)
fx(c, 'pops'); fx(W(13, 22), 'pop'); fx(W(13, 22) + 0.1, 'chime'); fx(W(13, 27), 'pop'); fx(W(13, 27) + 0.1, 'chime')
cards.append({'type': 'vote', 't0': round(W(13, 15) - 0.02, 2), 't1': round(e - 0.08, 2), 'y': 300, 'l1': 'WHAT DO WE', 'l2': '*BUILD NEXT?*', 'pill': 'YOU DECIDE'})
dcut(d, K3((0, A(*ZHH, 270, 600, 110), 110, None), (e - d, A(*ZHH, 270, 600, 130), 130, 'sine')), dict(AFT, zmouth=2, zears=1, zwig=1, zglow=1, tilt23=0.4), cy=760); fx(d, 'impact')
dcut(e, K3((0, A(-8, -4.5, -80, 270, 640, 20), 20, None), (D - e, A(-8, -4.5, -80, 270, 640, 22.5), 22.5, 'sine')), dict(AFT, tilt23=0.6), cy=790)
cards.append({'type': 'endcard', 't0': round(e + 0.02, 2), 't1': D + 0.5, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 3', 'pill': 'FOLLOW FOR DAY 3'})
flash(e, 0.7); fx(e, 'impact'); fx(e, 'boom'); fx(round(D - 0.03, 2), 'cut')
for k in (2, 3, 5, 7, 9, 12): fx(start[k] - 0.06, 'whoosh')

# ------------------------------------------------------------------ the heartbeat
BEAT = 60 / 104; beats = []
anchors = [(0.0, 2 * BEAT), (start[4] - 0.06, 2 * BEAT), (start[6] - 0.06, 2 * BEAT), (start[10] - 0.06, None), (start[11] - 0.06, 2 * BEAT), (start[13] - 0.06, 2 * BEAT)]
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
AUD = [(start[4] - 0.06, start[5] - 0.4), (W(6, 20) - 0.1, start[7] - 0.3), (start[10] - 0.06, KILL)]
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
    'name': 'Infinite Dungeon · Day 2 · The treasure room', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'title': {'text': 'DAY 2', 'word': 'DUNGEON', 'out': round(t1b - 0.22, 2), 'y': 285},
    'hud': {'from': H0, 'to': round(e, 2), 'day': 2, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN', 'evoMax': 1000, 'evoUnit': 'XP', 'builds': 1, 'labels': ['MONSTERS', 'BUILDS'],
            'evo': [[0, 0], [round(W(7, 13), 2), 0], [round(W(7, 16) + 0.3, 2), 170]],
            'clock': holds([[H0, '1:10 AM'], [round(start[5] - 0.1, 2), '5:58 AM'], [round(start[5] - 0.06, 2), '6:02 AM'], [round(start[7] - 0.06, 2), '9:00 AM'], [round(W(7, 11), 2), '6:40 PM'], [round(start[8] - 0.1, 2), '11:59 PM'], [round(W(8, 1) - 0.02, 2), '12:00 AM'], [D, '12:40 AM']]),
            'villagers': [[0, 6]], 'houses': [[0, 0], [round(W(3, 23) - 0.02, 2), 0], [round(W(3, 23) + 0.3, 2), 1]], 'dragon': [[0, 98]], 'dragonPulse': [round(W(12, 18), 2)], 'rules': [[0, 3], [round(W(13, 2), 2), 3], [round(W(13, 2) + 0.05, 2), 4]],
            'deltas': [{'t0': round(W(3, 23), 2), 'text': '+1 BUILD', 'color': '#ffd43b'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 104, 'key': 'C', 'sections': [[0, 'hook'], [round(t1c, 2), 'build'], [round(t1e, 2), 'hush'], [round(start[2] - 0.06, 2), 'calm'], [round(start[3] - 0.06, 2), 'build'],
                                                             [round(start[4] - 0.06, 2), 'hush'], [round(W(4, 4) - 0.08, 2), 'sad'], [round(start[5] - 0.06, 2), 'calm'], [round(W(5, 19) - 0.08, 2), 'rise'], [round(start[6] - 0.06, 2), 'dungeon'],
                                                             [round(W(6, 20) - 0.08, 2), 'hush'], [round(start[7] - 0.06, 2), 'build'], [round(start[8] - 0.06, 2), 'hush'], [round(W(8, 2) - 0.08, 2), 'dungeon'], [round(start[9] - 0.06, 2), 'calm'],
                                                             [round(W(9, 19) - 0.08, 2), 'rise'], [round(start[10] - 0.06, 2), 'hush'], [round(W(10, 8) - 0.08, 2), 'battle'], [round(start[11] - 0.06, 2), 'hush'], [round(W(11, 8) - 0.08, 2), 'calm'],
                                                             [round(start[12] - 0.06, 2), 'dungeon'], [round(W(12, 13) - 0.08, 2), 'rise'], [round(W(12, 17) - 0.08, 2), 'battle'], [round(start[13] - 0.06, 2), 'end']]},
              'cave': [[round(start[2] - 0.06, 2), round(W(4, 4) - 0.08, 2)], [round(start[6] + 0.8, 2), round(start[7] - 0.06, 2)], [round(W(7, 11), 2), round(start[8] - 0.06, 2)], [round(W(9, 14), 2), round(W(12, 13) - 0.08, 2)], [round(start[13] - 0.06, 2), D]],
              'sfx': sorted([s_ for s_ in sfx if s_[1]]), 'voice': [[f'voice/tight-{k:02d}.wav', start[k]] + ([VGAIN[k]] if k in VGAIN else []) for k in range(1, NT + 1)]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), f'· spectacle at {SPEC:.1f} s ({100 * SPEC / D:.0f}%)', '· takes', {k: start[k] for k in start})
