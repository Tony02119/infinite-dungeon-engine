"""Infinite Wood · Day 12 — "The Dragon", cut on the voice (10 ElevenLabs takes in episodes/day12/voice), built on the audience analysis (17-analyse-audience.md).
Numbers: 22,200 subscribers (+200), villagers 21,191 -> 21,391 -> 21,041 (350 dead), houses 21,405 -> 21,605, Dragon King 89 -> 88, 5 rules.
Top comment: @004488bin ("Bin"), 128 likes: "Tame Dragons for Royal Army and I will make it My Mount". The detachment of 350 dies, Bin with it.
The Purple Guard follows the elf to the city of the elves (north-east, 3/5 of the way to the dwarves).
Rules applied: bright, spectacular image at 0 s and no title; a first sentence a stranger understands; the counter between 3 and 8 s; spectacle before 15 s; one story; ending <= 3 s.
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'day12')
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
D10 = json.load(open(os.path.join(ROOT, 'data', 'day10.json'))); D11 = json.load(open(os.path.join(ROOT, 'data', 'day11.json'))); D12 = json.load(open(os.path.join(ROOT, 'data', 'day12.json'))); C12 = json.load(open(os.path.join(ROOT, 'data', 'c12.json')))
HALL = D10['hall']; HX, HY = HALL['x'], HALL['y']; AR = D11['arena']; AX, AY = AR['x'], AR['y']; CAGE = D11['cage']
RB = [h[:2] for h in C12['houses3'][C12['day11_count']:]]
NO, EL, NE = D12['north'], D12['elves'], D12['ne']
SUN = [1.0, 0.93, 0.80]; GOLD = [1.0, 0.72, 0.48]; DUSK = [0.85, 0.55, 0.50]; NIGHTV = [0.50, 0.56, 0.90]; UNDER = [0.62, 0.52, 0.92]
BASE = {'wallStone': 1, 'founderStone': 1, 'forgeStone': 1, 'kitchenStone': 1, 'campStone': 1, 'clouds': 0.5, 'cathedral': 1, 'rose': 1, 'crushN': 113, 'print3': 1,
        'built7': 900, 'built8': 600, 'lib': 1, 'glass': 1, 'tower': 1, 'scope': -0.9, 'doors': 1, 'runes': 1, 'wall2': 1, 'ballistas': 1, 'built9': 400, 'built10': 2000}
ALL = dict(BASE, built11=900, built12=300, nightTint=SUN, wallDead=1, candle12=1)
def HALLSET(**kw): s = dict(ALL, nightTint=UNDER, shaft10=1); s.update(kw); return s

GAP = {1: 0.3, 2: 0.3, 3: 0.3, 4: 0.3, 5: 0.35, 6: 0.3, 7: 0.4, 8: 0.35, 9: 0.3, 10: 0.0}
NT = 10
start, t = {}, 0.15
for k in range(1, NT + 1):
    start[k] = round(t, 3); t += PH[k]['dur'] + GAP[k]
VOICE_END = start[NT] + PH[NT]['dur']; D = round(VOICE_END + 1.6, 2)
S = lambda k, i: round(start[k] + PH[k]['phrases'][i][0], 3)
E = lambda k, i: round(start[k] + PH[k]['phrases'][i][1], 3)
TE = lambda k: start[k] + PH[k]['dur']

# ------------------------------------------------------------------ captions on the voice
caps = []
def words(s): return s.replace('*', ' ').replace('!', ' ').split()
def balanced(toks):
    st = None
    for w in toks:
        for i, ch in enumerate(w):
            if st is None and ch in '*!' and i == 0 and len(w) > 1: st = ch
            elif st == ch and i > 0: st = None
    return st is None
def split2(toks):
    n = len(toks); order = sorted(range(1, n), key=lambda h: abs(h - n / 2))
    for h in order:
        if balanced(toks[:h]): return h
    return (n + 1) // 2
SPLIT_AT = {(4, 1): 6}
for k in range(1, NT + 1):
    P = PH[k]['phrases']
    for i, (a, b, txt) in enumerate(P):
        t0 = start[k] + a - 0.04
        nxt = start[k] + P[i + 1][0] - 0.04 if i + 1 < len(P) else (start[k + 1] - 0.04 if k < NT else D - 1.5)
        t1 = min(nxt, start[k] + b + 0.7); toks = txt.split(' '); n = len(words(txt))
        if n > 6:
            h = SPLIT_AT.get((k, i)) or split2(toks); first, second = ' '.join(toks[:h]), ' '.join(toks[h:]); mid = t0 + (t1 - t0) * len(first) / len(txt)
            for (ta, tb, tx) in [(t0, mid, first), (mid, t1, second)]:
                tt = tx.split(' '); tx = ' '.join(tt[:split2(tt)]) + '\n' + ' '.join(tt[split2(tt):]) if len(tt) > 3 else tx
                caps.append({'t0': round(ta, 2), 't1': round(tb, 2), 'text': tx})
            continue
        if n > 3: h = split2(toks); txt = ' '.join(toks[:h]) + '\n' + ' '.join(toks[h:])
        caps.append({'t0': round(t0, 2), 't1': round(t1, 2), 'text': txt})

# ------------------------------------------------------------------ helpers
cuts, cards, sfx, flashes = [], [], [], []
def cut(t0, cam, **kw): cuts.append((round(t0, 3), cam, kw))
def cam(x, y, z0, z1, x1=None, y1=None, punch=None): return {'x': x, 'y': y, 'z0': z0, 'z1': z1, 'x1': x if x1 is None else x1, 'y1': y if y1 is None else y1, 'punch': punch}
def lab(x, y, h, text, sub=None, t0=0.15, size=14, t1=None):
    L = {'x': x, 'y': y, 'h': h, 'text': text, 'size': size, 't0': t0}
    if sub: L['sub'] = sub
    if t1: L['t1'] = t1
    return L
def g(t0, t1, v0, v1, ease='linear'): return ('ramp', t0, t1, v0, v1, ease)
def fx(t0, name): sfx.append([round(t0, 2), name])
def flash(t0, a=0.85): flashes.append([round(t0, 2), a])
def col(kind, n, path, p0, p1, d, width=2, spacing=8, **kw):
    c = {'kind': kind, 'shape': 'column', 'n': n, 'width': width, 'spacing': spacing, 'path': path, 'moving': True, 'keys': [[0, {'p': p0}], [d, {'p': p1}, 'linear']]}; c.update(kw); return c
def blk(kind, n, x, y, w, h, keys=None, **kw):
    c = {'kind': kind, 'shape': 'block', 'n': n, 'x': x, 'y': y, 'w': w, 'h': h}; c.update(kw)
    if keys: c['keys'] = keys
    return c
def pts(kind, P, **kw):
    c = {'kind': kind, 'shape': 'points', 'pts': P, 'n': len(P)}; c.update(kw); return c
def arc(kind, n, cx, cy, r, a0=0.0, a1=2 * math.pi, **kw):
    c = {'kind': kind, 'shape': 'arc', 'n': n, 'cx': cx, 'cy': cy, 'r': r, 'a0': a0, 'a1': a1}; c.update(kw); return c
def plen(path): return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(path, path[1:]))
def pat(path, u):
    L = plen(path) * u; s = 0
    for a, b in zip(path, path[1:]):
        d = math.hypot(b[0] - a[0], b[1] - a[1])
        if s + d >= L: v = (L - s) / d; return [a[0] + (b[0] - a[0]) * v, a[1] + (b[1] - a[1]) * v]
        s += d
    return path[-1]
def ramp_keys(t0, t1, k, v0, v1, base=None):                                        # crowd keys: parameter k from v0 to v1 between shot-relative t0..t1
    return [[round(t0, 2), dict(base or {}, **{k: v0})], [round(t1, 2), dict(base or {}, **{k: v1}), 'linear']]

# the green (founder's cabin at 0,0; tower at 0,-100; memorial at 36,-52): crowds of villagers in the day


# ------------------------------------------------------------------ places and helpers for Day 12
PI = math.pi
NIGHTV2 = [0.48, 0.54, 0.92]; DAWN = [1.0, 0.70, 0.62]; DUSKE = [0.98, 0.72, 0.60]; UNDER = [0.62, 0.52, 0.92]
def HALLSET(**kw): s = dict(ALL, nightTint=UNDER, shaft10=1); s.update(kw); return s
def K(*pairs): return ('keys', [list(p) for p in pairs])                               # multi-key value (global times)
DRB = dict(drag12=1, dk12=2.0, dx12=0, drot12=PI / 2)
def DR(**kw): d = dict(DRB); d.update(kw); return d
VAL = dict(ALL)                                                                       # the valley, afternoon sun
ARMY_Y = -5290
ARMY = blk('royalg', 350, 0, ARMY_Y, 300, 110)
BINP = [0, ARMY_Y - 85]
_ax = sum(math.atan2(p[1], p[0]) % (2 * math.pi) for p in RB[30:90]) / 60; rbx, rby = math.cos(_ax) * 2372, math.sin(_ax) * 2372   # between the wall and the new houses
near_rb = sorted(range(len(RB)), key=lambda i: math.hypot(RB[i][0] - rbx, RB[i][1] - rby))[:6]
CAVE_Y = NO['cave']['y']
TRK = NO['tracks']; BONE = min(NO['bones'], key=lambda b: (b[2] != 0, abs(b[0]) + abs(b[1] - (CAVE_Y + 150))))
EX, EY = EL['x'], EL['y']; GX, GY = EL['gate']
UX, UY = (EX - GX) / math.hypot(EX - GX, EY - GY), (EY - GY) / math.hypot(EX - GX, EY - GY); NX, NY = -UY, UX
homes = [q for q in EL['trees'] if q['type'] == 'home']
LANT = min(homes, key=lambda q: abs(math.hypot(q['x'] - EX, q['y'] - EY) - 650) + 2 * abs((q['x'] - GX) * NX + (q['y'] - GY) * NY))
TOWER = min([q for q in EL['trees'] if q['type'] == 'tower'], key=lambda q: math.hypot(q['x'] - EX, q['y'] - EY))
def brmid(b): a, c = EL['trees'][b[0]], EL['trees'][b[1]]; return ((a['x'] + c['x']) / 2, (a['y'] + c['y']) / 2, a, c)
BRG = min(EL['bridges'], key=lambda b: abs(math.hypot(brmid(b)[0] - EX, brmid(b)[1] - EY) - 900))
BMX, BMY, BA, BC = brmid(BRG)
def deckz(q, k=1): n = q['decks']; return q['h'] * (0.42 if n == 1 else 0.2 + 0.5 * min(k, n - 1) / (n - 1))
LIFTK = 0.6 / 0.86
SCORCH = []
NETS, CHAINS = [], None

# ================================================================== take 1 · 22,200 STRANGERS... / AND ONE OF THEM WANTS A DRAGON!   (0 s: the dragon in flight over the valley, full sun)
a, b = 0.0, S(1, 1) - 0.06
cut(a, cam(-120, -5560, 0.62, 0.70, x1=60, y1=-5520), night=0, set=dict(VAL, **DR(dx12=K((a, -260), (b, 120)), dy12=K((a, -5760), (b, -5600)), dz12=180, drot12=0.35, dwing12=1, dflap12=1.3, dneck12=0.4)))
fx(0.0, 'boom'); fx(0.0, 'wind'); fx(0.2, 'whoosh'); fx(0.9, 'whoosh'); flash(0.0, 0.4)
a = S(1, 1) - 0.06; b = start[2] - 0.06; FB = S(1, 1) + 0.9
cut(a, cam(0, -5560, 0.85, 1.05, punch=0.05), night=0, shake=5, set=dict(VAL, **DR(dy12=-5660, dwing12=1, dneck12=K((a, 0.4), (FB - 0.3, 1.0)), djaw12=K((a, 0), (FB - 0.2, 1)), dfire12=K((FB - 0.15, 0), (FB, 1)), dfireL12=320)))
fx(a, 'dragon'); fx(FB, 'fire'); flash(FB, 0.2)

# ================================================================== take 2 · EVERY FOLLOWER GETS A HOUSE. / 200 NEW ONES TODAY! / AND THE TOP COMMENT DECIDES WHAT WE BUILD.
cut(start[2] - 0.06, cam(rbx, rby, 2.3, 2.7, punch=0.05), night=0, set=dict(ALL, built12=g(start[2] + 0.2, E(2, 1), 0, 200)),
    labels=[lab(RB[i][0], RB[i][1], 16, 'YOUR NAME', size=16, t0=1.0 + 0.14 * k) for k, i in enumerate(near_rb[:5])])
cards.append({'type': 'stats', 't0': round(start[2], 2), 't1': round(E(2, 1) + 0.3, 2), 'y': 300, 'head': 'FOLLOWERS', 'count': 22200, 'roll': 1.4,
              'line1': '21,391 VILLAGERS', 'line2': '21,605 HOUSES', 'pill': '1 FOLLOWER = 1 HOUSE'})
fx(start[2], 'pops'); fx(start[2] + 0.9, 'chime'); fx(start[2] + 1.5, 'pops'); fx(start[2] + 2.2, 'pop')
cut(S(2, 2) - 0.06, cam(-100, 300, 0.2, 0.27, x1=-250, y1=550), night=0, set=dict(ALL, clouds=0.6))
cards.append({'type': 'mlc', 't0': round(S(2, 2) + 0.1, 2), 't1': round(start[3] - 0.1, 2), 'y': 300, 'text': 'TAME A DRAGON'}); fx(S(2, 2) + 0.1, 'pop')

# ================================================================== take 3 · 128 LIKES. / "TAME DRAGONS FOR THE ROYAL ARMY. / AND I'LL MAKE ONE MY MOUNT." / BIN... / TAKE YOUR MEN.
ARENA_ARMY = [blk('royalg', 150, AX, AY - 8, 150, 60), pts('binrider', [[AX, AY + 42]], rot=-PI / 2)]
cut(start[3] - 0.06, cam(AX, AY + 20, 1.2, 1.35), night=0, set=dict(ALL, cheer=0.4), crowds=ARENA_ARMY)
cards.append({'type': 'comment', 't0': round(start[3], 2), 't1': round(E(3, 2) + 0.4, 2), 'y': 330, 'user': '004488bin', 'likes': 128,
              'text': 'Tame Dragons for Royal Army and I will make it My Mount', 'typeAt': round(S(3, 1), 2), 'typing': round(E(3, 2) - 0.1 - S(3, 1), 2)})
fx(S(3, 0), 'pop'); fx(S(3, 1), 'creak'); fx(S(3, 2), 'chime')
cut(S(3, 3) - 0.06, cam(AX, AY + 34, 4.2, 4.8, punch=0.05), night=0, set=dict(ALL, cheer=0.6), crowds=ARENA_ARMY, labels=[lab(AX, AY + 42, 38, 'BIN', '@004488BIN', size=16)])
fx(S(3, 3), 'pop'); fx(S(3, 4), 'horn'); fx(S(3, 4) + 0.3, 'cheers'); flash(S(3, 4), 0.3)

# ================================================================== take 4 · DAWN. / 350 SOLDIERS ... MARCH OUT OF THE NORTH GATE. / ROPES. / NETS. / CHAINS. / BIN IN FRONT, / ON HIS HORSE. / THE WHOLE VILLAGE CHEERS.
GPATH = [[0, -1300], [0, -2345], [-30, -2700], [-110, -3100]]; GL = plen(GPATH)
CHEER = [blk('villager', 40, -95, -2402, 110, 36, moving=True), blk('villager', 40, 95, -2402, 110, 36, moving=True)]
def MARCH(t0, t1, p0, sp=26.0): return [col('royalg', 350, GPATH, p0, p0 + sp * (t1 - t0) / GL, t1 - t0 + 0.4, width=3, spacing=8, face='fwd'), col('binrider', 1, GPATH, p0 + 30 / GL, p0 + 30 / GL + sp * (t1 - t0) / GL, t1 - t0 + 0.4, width=1, spacing=8)]
P4 = (2400 - 1300) / GL
cut(start[4] - 0.06, cam(0, -2200, 0.36, 0.4), night=0.3, set=dict(ALL, nightTint=DAWN), crowds=MARCH(start[4], S(4, 1), P4 - 0.08) + CHEER); fx(start[4], 'horn'); fx(start[4] + 0.2, 'bells')
a, b = S(4, 1) - 0.06, S(4, 2) - 0.06
cut(a, cam(0, -2260, 0.85, 1.0, y1=-2330), night=0.22, set=dict(ALL, nightTint=DAWN), crowds=MARCH(a, b, P4 - 0.05) + CHEER); fx(a, 'march'); fx(a + 1.5, 'march')
GEAR = [pts('royalg', [[-9, -2436], [0, -2438], [9, -2436]])]
for k, (ix, nm) in enumerate([(-9, 'ropes'), (0, 'nets'), (9, 'chains')]):
    cut(S(4, 2 + k) - 0.06, cam(ix, -2444, 6.5, 7.2), night=0.2, set=dict(ALL, nightTint=DAWN), crowds=GEAR + CHEER); fx(S(4, 2 + k), 'clink')
a, b = S(4, 5) - 0.06, S(4, 7) - 0.06; ph = P4 + 0.02 + 30 / GL; hp = pat(GPATH, ph)
cut(a, cam(hp[0], hp[1] - 10, 3.6, 4.0, x1=pat(GPATH, ph + 26 * (b - a) / GL)[0], y1=pat(GPATH, ph + 26 * (b - a) / GL)[1] - 10), night=0.18, set=dict(ALL, nightTint=DAWN), crowds=MARCH(a, b, P4 + 0.02) + CHEER,
    labels=[lab(hp[0], hp[1], 40, 'BIN', '@004488BIN', size=16, t0=0.3)]); fx(a, 'hooves'); fx(a + 0.8, 'hooves')
a = S(4, 7) - 0.06
cut(a, cam(0, -2390, 0.75, 0.6), night=0.12, set=dict(ALL, nightTint=DAWN), crowds=MARCH(a, start[5], P4 + 0.06) + CHEER); fx(a, 'cheers'); fx(a + 0.4, 'cheers'); fx(a + 0.2, 'bells')

# ================================================================== take 5 · NORTH. / THE MOUNTAINS. / THEY FIND TRACKS. / BIG ONES. / THEN A CAVE... / AND BONES. / IT WAS NOT A DRAKE.
NPATH = NO['road']; NL = plen(NPATH)
cut(start[5] - 0.06, cam(-80, -3500, 0.14, 0.15, x1=-60, y1=-3900), night=0, set=dict(ALL, clouds=0.6), crowds=[col('royalg', 350, NPATH, 0.42, 0.46, 3, width=3, spacing=8, face='fwd')]); fx(start[5], 'wind')
cut(S(5, 1) - 0.06, cam(0, -4700, 0.17, 0.2, y1=-5300), night=0, set=VAL, crowds=[col('royalg', 350, NPATH, 0.8, 0.84, 3, width=3, spacing=8, face='fwd')]); fx(S(5, 1), 'whoosh')
ARM5 = blk('royalg', 350, 0, ARMY_Y + 40, 300, 110)
cut(S(5, 2) - 0.06, cam(0, ARMY_Y - 140, 1.3, 1.5), night=0, set=VAL, crowds=[ARM5]); fx(S(5, 2), 'hush')
tk = TRK[6]
cut(S(5, 3) - 0.06, cam(tk[0], tk[1] - 4, 3.6, 4.1, punch=0.05), night=0, set=VAL, crowds=[pts('royalg', [[tk[0] + 26, tk[1] + 6]])]); fx(S(5, 3), 'impact')
cut(S(5, 4) - 0.06, cam(0, CAVE_Y + 60, 0.85, 1.0), night=0, set=VAL, crowds=[ARM5]); fx(S(5, 4), 'wind')
cut(S(5, 5) - 0.06, cam(BONE[0], BONE[1] - 6, 3.2, 3.6), night=0, set=VAL); fx(S(5, 5), 'clink')
a = S(5, 6) - 0.06; EYE = a + 0.9
cut(a, cam(0, CAVE_Y - 30, 2.2, 2.7), night=0.05, set=dict(VAL, **DR(dy12=-6100, dneck12=0, ddark12=1, drag12=K((a, 0), (EYE - 0.01, 0), (EYE, 1))))); fx(EYE, 'growl')

# ================================================================== take 6 · THE DRAGON COMES OUT. / RED. / OLD. / THE SIZE OF OUR CATHEDRAL. / THE NETS BURN IN THE AIR. / THE CHAINS MELT. / THE FIRST LINE IS GONE BEFORE IT CAN SCREAM.
a, b = start[6] - 0.06, S(6, 1) - 0.06
cut(a, cam(0, -5740, 0.95, 0.75), night=0, shakes=[[0.4, 3], [1.0, 3]], set=dict(VAL, **DR(dy12=K((a, -6100), (b + 0.2, -5760)), dwalk12=1.1, dneck12=K((a, 0.1), (b, 0.5)), ddark12=K((a, 1), (a + 1.0, 0)))), crowds=[ARMY])
fx(a, 'dragon'); fx(a + 0.4, 'boom'); fx(a + 1.0, 'boom')
DS = DR(dy12=-5760, dneck12=0.5)
cut(S(6, 1) - 0.06, cam(-30, -5780, 2.0, 2.3), night=0, set=dict(VAL, **DS)); fx(S(6, 1), 'growl')
hy = -5760 + (44 + 70 * (1 - 0.32 * 0.5)) * 2.0; hz = (22 + 56 * 0.5) * 2.0
cut(S(6, 2) - 0.06, cam(0, hy - hz * LIFTK + 8, 4.6, 5.2), night=0, set=dict(VAL, **DS)); fx(S(6, 2), 'hush')
a = S(6, 3) - 0.06
cut(a, cam(0, -5560, 0.6, 0.4), night=0, shake=4, set=dict(VAL, **DR(dy12=-5760, dwing12=K((a, 0.15), (a + 1.0, 1)), dneck12=K((a, 0.5), (a + 0.9, 1)), djaw12=K((a + 0.5, 0), (a + 0.9, 1)))), crowds=[ARMY]); fx(a + 0.4, 'dragon')
a, b = S(6, 4) - 0.06, S(6, 5) - 0.06; NB = a + 0.75
for k in range(8):
    x0 = -120 + 34 * k; NETS.append([x0, ARMY_Y - 60, x0 * 0.4, -5450, round(a + 0.05 * k, 2), 1.1, round(NB + 0.04 * k, 2)])
cut(a, cam(0, -5520, 0.95, 1.05), night=0, set=dict(VAL, **DR(dy12=-5760, dwing12=1, dneck12=1, djaw12=1, dfire12=K((NB - 0.2, 0), (NB, 1), (b - 0.1, 1), (b, 0)), dfireL12=110, daim12=K((NB - 0.2, -0.2), (b, 0.2)))), crowds=[ARMY])
fx(a, 'whoosh'); fx(NB, 'fire')
a, b = S(6, 5) - 0.06, S(6, 6) - 0.06; CM = a + 0.35
CHAINS = {'a': [[-110, ARMY_Y - 58], [-60, ARMY_Y - 58], [-15, ARMY_Y - 58], [30, ARMY_Y - 58], [75, ARMY_Y - 58], [115, ARMY_Y - 58]], 'melt': round(CM, 2)}
cut(a, cam(0, -5500, 1.0, 1.1), night=0, set=dict(VAL, chains12=CHAINS, **DR(dy12=-5760, dwing12=1, dneck12=0.55, djaw12=0.7, dfire12=K((CM - 0.1, 0), (CM, 0.6), (b, 0.6)), dfireL12=150)), crowds=[ARMY]); fx(a, 'clink'); fx(CM, 'fire')
a = S(6, 6) - 0.06; b = start[7] - 0.06; FL = a + 0.25
SCORCH.append([0, ARMY_Y - 46, 165, 24, round(FL + 0.15, 2), 1.0])
cut(a, cam(0, -5520, 0.9, 1.0), night=0, shake=5, set=dict(VAL, **DR(dy12=-5760, dwing12=1, dneck12=0.5, djaw12=1, dfire12=K((FL - 0.1, 0), (FL, 1), (b - 0.2, 1), (b, 0)), dfireL12=300, daim12=K((FL, -0.3), (b - 0.2, 0.3)))), crowds=[ARMY])
fx(FL, 'fire'); fx(FL + 0.6, 'fire'); flash(FL, 0.4)

# ================================================================== take 7 · BIN CHARGES. / ALONE. / ONE BREATH OF FIRE. / NOBODY CAME BACK. / 350 DEAD. / RULE FIVE: / WE NEVER FORGET OUR DEAD.
BPATH = [[0, ARMY_Y - 85], [0, -5470]]
a, b = start[7] - 0.06, S(7, 2) - 0.06
RIDER = lambda t0, t1, p0, p1: col('binrider', 1, BPATH, p0, p1, t1 - t0 + 0.2, width=1, spacing=8, gallop=True)
cut(a, cam(0, ARMY_Y - 100, 2.2, 2.5, y1=ARMY_Y - 140), night=0, set=dict(VAL, **DR(dy12=-5760, dwing12=0.8, dneck12=0.6)), crowds=[ARMY, RIDER(a, S(7, 1), 0.0, 0.45)]); fx(a, 'hooves'); fx(a + 0.6, 'hooves'); fx(a + 0.1, 'horn')
a = S(7, 1) - 0.06
cut(a, cam(0, -5560, 0.6, 0.62), night=0, set=dict(VAL, **DR(dy12=-5760, dwing12=0.8, dneck12=K((a, 0.6), (b, 0.9)))), crowds=[ARMY, RIDER(a, b, 0.45, 0.9)]); fx(a, 'hooves')
a = S(7, 2) - 0.06; b = S(7, 3) - 0.06; BF = a + 0.25
SCORCH.append([0, -5470, 30, 24, round(BF + 0.1, 2), 0.3]); SCORCH.append([0, ARMY_Y, 190, 72, round(BF + 0.35, 2), 1.4])
cut(a, cam(0, -5480, 0.72, 0.62), night=0, shake=7, set=dict(VAL, **DR(dy12=-5760, dwing12=1, dneck12=0.9, djaw12=1, dfire12=K((BF - 0.1, 0), (BF, 1), (b, 1)), dfireL12=420, daim12=K((BF, -0.5), (b, 0.5)))), crowds=[ARMY, pts('binrider', [[0, -5470]], gallop=True)])
fx(BF, 'fire'); fx(BF + 0.1, 'dragon'); fx(BF + 0.9, 'fire'); flash(BF, 0.5)
a = S(7, 3) - 0.06; b = S(7, 4) - 0.06
cut(a, cam(0, -5520, 0.5, 0.42), night=0.15, set=dict(VAL, nightTint=GOLD, **DR(dx12=K((a, 0), (b + 1.5, 0)), dy12=K((a, -5700), (b + 1.5, -6200)), dz12=K((a, 0), (b + 1.5, 420)), drot12=K((a, PI / 2), (a + 0.8, 1.5 * PI)), dwing12=1, dflap12=1.3, dneck12=0.4)), crowds=[ARMY])
fx(a, 'wind'); fx(a + 0.3, 'whoosh')
a = S(7, 4) - 0.06; DEAD = a + 0.2
cut(a, cam(30, ARMY_Y - 10, 2.4, 2.7), night=0.15, set=dict(VAL, nightTint=GOLD), crowds=[ARMY]); fx(a, 'hush'); fx(DEAD, 'bell')
a = S(7, 5) - 0.06; b = start[8] - 0.06
cut(a, cam(36, -60, 4.2, 3.0, y1=-58), night=0.82, set=dict(ALL, nightTint=NIGHTV2, candle12=g(a + 0.6, a + 1.6, 0, 1)), crowds=[arc('villager', 34, 36, -52, 96, 0, 2 * PI)]); fx(a, 'bell'); fx(a + 1.5, 'bell')

# ================================================================== take 8 · SAME NIGHT. / THE HIDDEN HALL. / WE OPENED THE CAGE. / THE ELF LOOKS AT ZEMO AND SAYS: / "NORTH-EAST. / FOLLOW ME."
cut(start[8] - 0.06, cam(0, 120, 0.13, 0.145), night=0.82, set=dict(ALL, nightTint=NIGHTV2, candle12=1)); fx(start[8], 'wind')
GU = [blk('pguard', 12, HX - 62, HY + 50, 14, 150, spear=True), blk('pguard', 12, HX + 62, HY + 50, 14, 150, spear=True)]
cut(S(8, 1) - 0.06, cam(HX, HY - 20, 0.7, 0.8), night=0.72, set=HALLSET(), crowds=GU); fx(S(8, 1), 'whoosh')
TRIO = [pts('zemo', [[CAGE[0] - 40, CAGE[1] + 38]], sword='down'), pts('jscoredd', [[CAGE[0] - 64, CAGE[1] + 46]]), pts('helgikort', [[CAGE[0] - 16, CAGE[1] + 50]])]
a = S(8, 2) - 0.06
cut(a, cam(CAGE[0] - 10, CAGE[1] + 14, 3.0, 3.4), night=0.72, set=HALLSET(cageopen=g(a + 0.2, a + 1.0, 0, 1)), crowds=[pts('elf', [[CAGE[0], CAGE[1] - 2]], hood=0)] + TRIO); fx(a + 0.2, 'creak'); fx(a + 0.9, 'door')
ELF_OUT = [CAGE[0] - 6, CAGE[1] + 24]
cut(S(8, 3) - 0.06, cam(CAGE[0] - 22, CAGE[1] + 24, 4.6, 5.0), night=0.72, set=HALLSET(cageopen=1), crowds=[pts('elf', [ELF_OUT], hood=0)] + TRIO)
cut(S(8, 4) - 0.06, cam(ELF_OUT[0], ELF_OUT[1] - 8, 7.0, 7.6), night=0.74, set=HALLSET(cageopen=1), crowds=[pts('elf', [ELF_OUT], hood=0)] + TRIO); fx(S(8, 4), 'hush')
a = S(8, 5) - 0.06; b = start[9] - 0.06
cut(a, cam(CAGE[0] - 40, CAGE[1] + 60, 3.0, 2.6), night=0.72, set=HALLSET(cageopen=1), crowds=[col('elf', 1, [ELF_OUT, [CAGE[0] - 60, CAGE[1] + 110], [HALL['ladder'][0] + 30, HALL['ladder'][1]]], 0.05, 0.4, b - a + 0.3, width=1, spacing=8, hood=0)] + TRIO); fx(a, 'steps')

# ================================================================== take 9 · PAST THE RIVER. / PAST THE HILLS. / TWO DAYS OF FOREST. / THEN THE TREES GROW TALLER THAN OUR WALLS. / LANTERNS. / BRIDGES. / TOWERS OF LIVING WOOD. / THE CITY OF THE ELVES.
def PARTY(path, t0, t1, p0, sp=22.0):
    L = plen(path); d = t1 - t0 + 0.4; dp = sp * d / L
    return [col('elf', 1, path, p0 + 26 / L, p0 + 26 / L + dp, d, width=1, spacing=8, hood=0), col('zemo', 1, path, p0 + 12 / L, p0 + 12 / L + dp, d, width=1, spacing=8),
            col('jscoredd', 1, path, p0 + 2 / L, p0 + 2 / L + dp, d, width=1, spacing=8), col('helgikort', 1, path, p0 - 8 / L, p0 - 8 / L + dp, d, width=1, spacing=8),
            col('pguard', 30, path, p0 - 18 / L, p0 - 18 / L + dp, d, width=2, spacing=10, face='fwd')]
FPATH = [[2700, -2750], [3150, -3240], [3600, -3640]]
a, b = start[9] - 0.06, S(9, 1) - 0.06
cut(a, cam(3100, -3200, 1.6, 1.75, x1=3170, y1=-3270), night=0, set=dict(ALL, nightTint=SUN), crowds=PARTY(FPATH, a, b, 0.42)); fx(a, 'wind'); fx(a + 0.3, 'pour')
HPATH = [[3300, -3400], [3700, -3720], [4100, -4130]]
a, b = S(9, 1) - 0.06, S(9, 2) - 0.06
cut(a, cam(3640, -3700, 0.6, 0.66), night=0.1, set=dict(ALL, nightTint=GOLD), crowds=PARTY(HPATH, a, b, 0.36)); fx(a, 'steps')
a, b = S(9, 2) - 0.06, S(9, 3) - 0.06
cut(a, cam(3600, -3700, 0.1, 0.12, x1=4100, y1=-4200), night=g(a, b, 0.0, 0.55), set=dict(ALL, nightTint=DUSKE)); fx(a, 'whoosh'); fx(a + 0.5, 'wind')
WPATH = [[4250, -4250], [4520, -4520], [4800, -4800]]
a, b = S(9, 3) - 0.06, S(9, 4) - 0.06
cut(a, cam(4430, -4500, 0.75, 0.62), night=0.3, set=dict(ALL, nightTint=DUSKE), crowds=PARTY(WPATH, a, b, 0.25)); fx(a, 'hush')
lz = deckz(LANT, 1)
cut(S(9, 4) - 0.06, cam(LANT['x'], LANT['y'] - lz * LIFTK + 20, 2.4, 2.7), night=0.42, set=dict(ALL, nightTint=DUSKE)); fx(S(9, 4), 'chime')
bz = (deckz(BA, 1) + deckz(BC, 1)) / 2
cut(S(9, 5) - 0.06, cam(BMX, BMY - bz * LIFTK, 1.6, 1.8), night=0.42, set=dict(ALL, nightTint=DUSKE)); fx(S(9, 5), 'creak')
cut(S(9, 6) - 0.06, cam(TOWER['x'], TOWER['y'] - TOWER['h'] * 0.75 * LIFTK, 0.8, 0.95), night=0.45, set=dict(ALL, nightTint=DUSKE)); fx(S(9, 6), 'chime')
a, b = S(9, 7) - 0.06, start[10] - 0.06
ARCH = [blk('earcher', 18, GX + UX * 160 + NX * 40, GY + UY * 160 + NY * 40, 14, 200), blk('earcher', 18, GX + UX * 160 - NX * 40, GY + UY * 160 - NY * 40, 14, 200)]
cut(a, cam(GX + UX * 120, GY + UY * 120 - 60, 0.9, 0.17, x1=EX - 150, y1=EY + 150), night=0.45, set=dict(ALL, nightTint=DUSKE), crowds=ARCH + PARTY([[GX - UX * 200, GY - UY * 200], [GX, GY], [EX, EY]], a, b, 0.12))
fx(a, 'riser'); fx(a + 0.4, 'chime'); fx(a + 1.2, 'bells')

# ================================================================== take 10 · 21,041 OF US. / 88 DAYS LEFT. / FOLLOW... AND GET YOUR HOUSE!
TICK = S(10, 1) + 0.25
cut(start[10] - 0.06, cam(0, 100, 0.125, 0.17, y1=60), night=0.6, set=dict(ALL, nightTint=DUSKE, candle12=1)); fx(start[10], 'whoosh'); fx(TICK, 'tick')
cut(S(10, 2) - 0.06, cam(rbx, rby, 2.0, 2.6), night=0.1, set=dict(ALL, built12=200), labels=[lab(RB[i][0], RB[i][1], 16, 'YOUR NAME', size=16, t0=0.1 + 0.1 * k) for k, i in enumerate(near_rb[:5])])
fx(S(10, 2), 'pops'); fx(S(10, 2) + 0.4, 'pop')
cut(round(VOICE_END + 0.1, 2), cam(EX, EY + 200, 0.17, 0.165), night=0.45, noHud=True, set=dict(ALL, nightTint=DUSKE))
cards.append({'type': 'endcard', 't0': round(VOICE_END + 0.1, 2), 't1': D + 0.5, 'y': 330, 'text': 'DAY 12', 'pill': 'FOLLOW · GET YOUR HOUSE'})
fx(VOICE_END + 0.1, 'impact'); fx(round(D - 0.03, 2), 'cut')
for k in range(2, NT): fx(start[k] - 0.06, 'whoosh')
SPEC = FB
GLOBAL = {'scorch12': {'z': SCORCH}, 'nets12': {'n': NETS}}

cuts.sort(key=lambda c: c[0]); shots = []
def fix_ramp(v, t0):
    _, a0, a1, v0, v1, e = v
    if a0 < t0 and a1 > a0 and isinstance(v0, (int, float)): v0 = v0 + (v1 - v0) * min(1.0, (t0 - a0) / (a1 - a0)); a0 = t0
    return [[round(max(0, a0 - t0), 3), v0], [round(max(0.01, a1 - t0), 3), v1, e]]
def fix_obj(o, t0):                                                                   # ramps inside crowds (z, hood) and roof10 -> per-shot keys
    if isinstance(o, dict):
        ramps = {k: v for k, v in o.items() if isinstance(v, tuple) and v[0] == 'ramp'}
        if ramps:
            for k in ramps: del o[k]
            ks = sorted({0.0} | {round(max(0, r[1] - t0), 3) for r in ramps.values()} | {round(max(0.01, r[2] - t0), 3) for r in ramps.values()})
            def val(r, tt):
                _, a0, a1, v0, v1, e = r; u = 0 if a1 <= a0 else max(0.0, min(1.0, (t0 + tt - a0) / (a1 - a0))); return v0 + (v1 - v0) * u
            o['keys'] = (o.get('keys') or []) + [[tt, {k: round(val(r, tt), 3) for k, r in ramps.items()}] + (['linear'] if i else []) for i, tt in enumerate(ks)]
        for v in o.values(): fix_obj(v, t0)
    elif isinstance(o, list):
        for v in o: fix_obj(v, t0)
for i, (t0, c, kw) in enumerate(cuts):
    t1 = cuts[i + 1][0] if i + 1 < len(cuts) else D; d = round(t1 - t0, 3)
    if c['punch'] is None: keys = [[0, c['x'], c['y'], c['z0']], [d, c['x1'], c['y1'], c['z1']]]
    else:
        p = max(0.0, min(d - 0.15, c['punch'])); u = p / d if d else 0
        xp, yp, zp = c['x'] + (c['x1'] - c['x']) * u, c['y'] + (c['y1'] - c['y']) * u, c['z0'] + (c['z1'] - c['z0']) * u
        keys = [[0, c['x'], c['y'], c['z0']]] + ([[round(p, 3), xp, yp, zp, 'linear']] if p > 0.02 else []) + [[round(p + 0.14, 3), xp, yp, zp * 1.12, 'out'], [d, c['x1'], c['y1'], c['z1'] * 1.12]]
    s = {'t0': t0, 't1': round(t1, 3), 'cam': keys}; st = dict(kw.pop('set', {}))
    for k_, v in list(st.items()):
        if isinstance(v, tuple) and v[0] == 'ramp': st[k_] = fix_ramp(v, t0)
        elif isinstance(v, tuple) and v[0] == 'keys': st[k_] = [[round(max(0, a - t0), 3), val] + list(rest) for (a, val, *rest) in v[1]]
    nv = kw.get('night')
    if isinstance(nv, tuple) and nv[0] == 'ramp': kw['night'] = fix_ramp(nv, t0)
    for cr in kw.get('crowds', []): fix_obj(cr, t0)
    s['set'] = st; s.update(kw); shots.append(s)

for s_ in shots:                                                                      # the scorch zones and nets live in every shot (global times)
    s_['set'].update({k: v for k, v in GLOBAL.items()})
def _mins(l): h, m = l.split(' ')[0].split(':'); h = int(h) % 12 + (12 if l.endswith('PM') else 0); return h * 60 + int(m)
def _lab(m): m %= 1440; h = m // 60; return f"{(h % 12) or 12}:{m % 60:02d} {'PM' if h >= 12 else 'AM'}"
def holds(keys):
    out = []
    for i, (t, l) in enumerate(keys):
        out.append([round(t, 2), l])
        if i + 1 < len(keys):
            m0, m1 = _mins(l), _mins(keys[i + 1][1]); step = max(1, min(25, int((keys[i + 1][0] - t) * 2)))
            if m1 > m0: step = min(step, m1 - m0 - 1)
            if step > 0: out.append([round(keys[i + 1][0] - 0.03, 2), _lab(m0 + step)])
    return out
ep = {
    'name': 'Infinite Wood · Day 12 · The Dragon', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3,
    'data': {'close': '../data/c12.json', 'day4': '../data/day4.json', 'day5': '../data/day5.json', 'day6': '../data/day6.json', 'day7': '../data/day7.json', 'day8': '../data/day8.json', 'day9': '../data/day9.json', 'day10': '../data/day10.json', 'day11': '../data/day11.json', 'day12': '../data/day12.json'},
    'set': ALL,
    'hud': {'from': round(S(1, 1) - 0.06, 2), 'to': round(S(10, 2) - 0.1, 2), 'day': 12,
            'clock': holds([[S(1, 1), '3:40 PM'], [start[2], '5:20 AM'], [start[3], '5:35 AM'], [start[4], '6:05 AM'], [start[5], '1:10 PM'], [S(5, 2), '2:30 PM'], [start[6], '3:30 PM'], [start[7], '3:56 PM'],
                      [S(7, 3), '4:02 PM'], [S(7, 5), '10:00 PM'], [start[8], '11:30 PM'], [S(8, 1), '11:40 PM'], [start[9], '7:10 AM'], [S(9, 2), '8:00 PM'], [S(9, 7), '8:40 PM'], [start[10], '9:00 PM']]),
            'villagers': [[0, 21191], [start[2] + 0.3, 21191], [E(2, 1), 21391], [DEAD, 21391], [DEAD + 1.0, 21041]], 'houses': [[0, 21405], [start[2] + 0.3, 21405], [E(2, 1), 21605]],
            'dragon': [[0, 89], [TICK, 89], [TICK + 0.1, 88]], 'dragonPulse': [round(TICK + 0.1, 2)], 'rules': [[0, 5]],
            'deltas': [{'t0': round(start[2] + 0.4, 2), 'text': '+200', 'color': '#ffd43b'}, {'t0': round(DEAD, 2), 'text': '-350', 'color': '#ff4d4d'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 104, 'key': 'D', 'sections': [[0, 'battle'], [round(start[2] - 0.06, 2), 'rise'], [round(start[4] - 0.06, 2), 'build'], [round(start[5] - 0.06, 2), 'calm'], [round(S(5, 6) - 0.06, 2), 'silence'],
                                                              [round(start[6] - 0.06, 2), 'battle'], [round(S(7, 3) - 0.06, 2), 'sad'], [round(start[8] - 0.06, 2), 'silence'], [round(start[9] - 0.06, 2), 'rise'], [round(start[10] - 0.06, 2), 'end']]},
              'sfx': sorted([s_ for s_ in sfx if s_[1]]), 'voice': [[f'voice/tight-{k:02d}.wav', start[k]] for k in range(1, NT + 1)]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), f'· spectacle at {SPEC:.1f} s')
for k in range(1, NT + 1): print(f'take {k:2d} @ {start[k]:6.2f}')

