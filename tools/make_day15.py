"""Infinite Wood · Day 15 — "The Rot King", cut on the voice (16 ElevenLabs takes in episodes/day15/voice).
Numbers: 22,600 subscribers (+100), villagers 21,341 -> 21,441 -> 20,441 (1,000 dead: 60 soldiers of the expedition + 940 in the west), houses 21,905 -> 22,005,
Dragon King 86 -> 85, 5 rules. Top comment: @lmoffat2025, 26 likes: more archers who infuse magic into their arrows, arrows that grow, fire and lightning arrows.
The world gets bigger (nine new forests); the expedition of Day 7 comes home through the swamp and wakes the Rot King; the west is destroyed;
the magic archers (elves and villagers) wait for the dome of black water to fall; the shaman escapes into the Black Forest.
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'day15')
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
J = lambda n: json.load(open(os.path.join(ROOT, 'data', n)))
D4, D12, D13, D14, D15, C15 = J('day4.json'), J('day12.json'), J('day13.json'), J('day14.json'), J('day15.json'), J('c15.json')
SUN = [1.0, 0.93, 0.80]
BASE = {'wallStone': 1, 'founderStone': 1, 'forgeStone': 1, 'kitchenStone': 1, 'campStone': 1, 'clouds': 0.5, 'cathedral': 1, 'rose': 1, 'crushN': 113, 'print3': 1,
        'built7': 900, 'built8': 600, 'lib': 1, 'glass': 1, 'tower': 1, 'scope': -0.9, 'doors': 1, 'runes': 1, 'wall2': 1, 'ballistas': 1, 'built9': 400, 'built10': 2000}
GAP = {k: 0.3 for k in range(1, 16)}; GAP.update({7: 0.35, 13: 0.4, 14: 0.4, 16: 0.0})
NT = 16
start, t = {}, 0.15
for k in range(1, NT + 1):
    start[k] = round(t, 3); t += PH[k]['dur'] + GAP[k]
VOICE_END = start[NT] + PH[NT]['dur']; D = round(VOICE_END + 1.8, 2)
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
SPLIT_AT = {(4, 3): 3, (13, 1): 2, (10, 0): 4, (15, 0): 3}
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
def K(*pairs): return ('keys', [list(p) for p in pairs])

# ------------------------------------------------------------------ places for Day 15
PI = math.pi
SC = D13['school']; SX, SY = SC['x'], SC['y']; GT = SC['gate']; CT = SC['court']; CX, CY = CT['x'], CT['y']
G1 = D15['gate1']; G2 = D15['gate2']; KE = D15['king_end']; LX, LY = D15['lair']; MX, MY = D15['mine']; BX, BY = D15['black_spot']; EXP = D15['expedition']; TIDE = D15['tide']
MEM = D4['memorial']['center']
_tl = [0]
for a_, b_ in zip(TIDE, TIDE[1:]): _tl.append(_tl[-1] + math.hypot(b_[0] - a_[0], b_[1] - a_[1]))
def FR(i): k = int(i); u = i - k; return round((_tl[k] + (_tl[min(k + 1, len(_tl) - 1)] - _tl[k]) * u) / _tl[-1], 4)   # front of the tide at path point i (fractional)
RB = [h[:2] for h in C15['houses3'][C15['day14_count']:]]
rbx, rby = sum(p[0] for p in RB[10:40]) / 30, sum(p[1] for p in RB[10:40]) / 30
near_rb = sorted(range(len(RB)), key=lambda i: math.hypot(RB[i][0] - rbx, RB[i][1] - rby))[:5]
GOLDT = [1.0, 0.82, 0.62]; DUSKE = [0.98, 0.72, 0.60]; SWAMPT = [0.72, 0.92, 0.66]; MOON = [0.60, 0.70, 0.98]; VIOLET = [0.74, 0.60, 0.98]; GREY = [0.86, 0.92, 0.84]
ALL = dict(BASE, built11=900, built12=300, built13=300, built14=200, built15=200, build13=1.2, nightTint=SUN, wallDead=1, candle12=1, lant14=1)
def B(**kw): s = dict(ALL); s.update(kw); return s
def KING(x, y, **kw): d = dict(rkx15=x, rky15=y, rkdir15=1); d.update(kw); return d
WEST = dict(mine15=1, rotA15=1, fog15=0.8, tideN15=9000, tideL15=0.45)               # the west after the tide reached the second wall
INSIDE = dict(WEST, breach15=1, rotB15=1, tide15=1)                                    # ... and after it poured in
WZ = lambda a, z=58, r=1248: [round(math.cos(a) * r, 1), round(math.sin(a) * r, 1), z]   # a point on top of the Great Wall
ARC = [0, 0, 1248, PI - 0.17, PI + 0.17, 60]
def ARCHERS(aim=1, **kw): return arc('marcher', 46, 0, 0, 1250, PI - 0.17, PI + 0.17, z=58, aim=aim, face=-1, **kw)
SHIELDS = [blk('knight', 70, G1[0] - 52, G1[1], 26, 150), blk('spearman', 30, G1[0] - 26, G1[1], 16, 130)]
MAGES = blk('mage', 14, G1[0] + 40, G1[1], 30, 200)
def RATS(n, x0, x1, y=0, w=4, d=4.0, **kw): return col('rat', n, [[x0, y], [x1, y]], 0.0, 1.0, d, width=w, spacing=9, face=1, **kw)
KH = [KE[0] + 112, KE[1] - 60]                                                         # the head of the king on screen (lifted)

# ================================================================== take 1 · A RAT... / AS BIG AS A CASTLE! / THOUSANDS MORE BEHIND IT. / AND TODAY... / THEY ATTACK OUR VILLAGE!
cut(0.0, cam(-1890, -70, 0.9, 1.15, x1=-1800, punch=0.5), night=0, noHud=True,
    set=B(**KING(g(0, S(1, 2), -1990, -1900), -6, rkwalk15=1, rkroar15=K((0, 0.2), (0.5, 1), (S(1, 2), 1)), rkbreath15=g(0.6, 1.6, 0, 1)), **dict(INSIDE, rotB15=0.3, tide15=FR(8.4), fog15=0.25, tideN15=5000)))
flash(0.02, 0.5); fx(0.0, 'thunder'); fx(0.05, 'impact'); fx(0.4, 'roar')
a = S(1, 2) - 0.06
cut(a, cam(-2330, 0, 0.5, 0.6), night=0, noHud=True, set=B(**dict(INSIDE, rotB15=g(a, S(1, 3), 0.1, 0.5), tide15=g(a, S(1, 3), FR(6.3), FR(7.6)))))
fx(S(1, 2), 'whoosh'); fx(S(1, 2) + 0.1, 'crowd')
a = S(1, 3) - 0.06
cut(a, cam(-1500, 0, 0.2, 0.16, x1=-900), night=0, noHud=True, set=B(**KING(g(a, TE(1), -2000, -1800), -6, rkwalk15=1), **dict(INSIDE, rotB15=g(a, TE(1), 0.5, 0.9), tide15=g(a, TE(1), FR(7.6), FR(8.8)))))
fx(S(1, 3), 'riser'); fx(S(1, 4), 'bells')

# ================================================================== take 2 · EVERY FOLLOWER GETS A HOUSE. / 100 NEW ONES TODAY! / AND THE TOP COMMENT DECIDES WHAT HAPPENS.
cut(start[2] - 0.06, cam(rbx, rby, 2.3, 2.7, punch=0.05), night=0, set=B(built15=g(start[2] + 0.2, E(2, 1), 0, 100)),
    labels=[lab(RB[i][0], RB[i][1], 16, 'YOUR NAME', size=16, t0=1.0 + 0.14 * k) for k, i in enumerate(near_rb)])
cards.append({'type': 'stats', 't0': round(start[2], 2), 't1': round(E(2, 1) + 0.3, 2), 'y': 300, 'head': 'FOLLOWERS', 'count': 22600, 'roll': 1.4,
              'line1': '21,441 VILLAGERS', 'line2': '22,005 HOUSES', 'pill': '1 FOLLOWER = 1 HOUSE'})
fx(start[2], 'pops'); fx(start[2] + 0.9, 'chime'); fx(start[2] + 1.5, 'pops'); fx(start[2] + 2.2, 'pop')
cut(S(2, 2) - 0.06, cam(SX, SY + 80, 0.62, 0.72), night=0, set=B(flare13=0.4))
cards.append({'type': 'mlc', 't0': round(S(2, 2) + 0.1, 2), 't1': round(start[3] - 0.1, 2), 'y': 300, 'text': 'MAGIC ARCHERS'}); fx(S(2, 2) + 0.1, 'pop')

# ================================================================== take 3 · 26 LIKES. / "MORE ARCHERS... / WHO INFUSE MAGIC INTO THEIR ARROWS. / MAKE THE ARROWS GROW LARGER. / FIRE ARROWS. / LIGHTNING ARROWS." / DONE.
LINE = [[CX - 84 + 12 * k, CY + 30 + (k % 2) * 7] for k in range(15)]
TGT = [CX, CY - 165, 16]
COURT = [pts('marcher', LINE, aim=0, face=1), pts('oldwiz', [[CX - 110, CY + 40]]), arc('student', 20, CX, CY - 40, 150, 3.5, 5.9)]
a = start[3] - 0.06
cut(a, cam(CX, CY + 30, 1.9, 2.3), night=0, set=B(), crowds=COURT)
cards.append({'type': 'comment', 't0': round(start[3], 2), 't1': round(E(3, 5) + 0.25, 2), 'y': 330, 'user': 'lmoffat2025', 'likes': 26,
              'text': 'Day 9 of asking for more archers that can infuse magic into there arrows and make the arrows grow larger. Also have fire and lightning arrows.',
              'typeAt': round(S(3, 1), 2), 'typing': round(E(3, 5) - 0.3 - S(3, 1), 2)})
fx(S(3, 0), 'pop'); fx(S(3, 1), 'creak')
a = S(3, 6) - 0.06
cut(a, cam(CX - 12, CY + 56, 5.2, 6.2, punch=0.05), night=0, set=B(), crowds=[pts('marcher', LINE, aim=1, face=1)])
fx(S(3, 6), 'chime'); flash(S(3, 6), 0.3)

# ================================================================== take 4 · AT THE SCHOOL OF MAGIC, / THE ELVES BROUGHT THEIR BOWS. / THE OLD WIZARD BROUGHT THE FIRE. / ARROWS OF FLAME! ARROWS OF LIGHTNING! / AND ARROWS... / THAT GROW.
a = start[4] - 0.06; d = S(4, 2) - a
cut(a, cam(SX, GT['y'] + 140, 1.8, 2.1, y1=GT['y'] + 100), night=0, set=B(flare13=0.4),
    crowds=[col('marcher', 30, [[SX, 60], [SX, GT['y'] + 20], [SX, CY + 60]], 0.0, 0.85, round(d, 2), width=2, spacing=10, elf=True, aim=0, face=1), blk('student', 12, SX - 36, GT['y'] + 100, 12, 130), blk('student', 12, SX + 36, GT['y'] + 100, 12, 130)])
fx(start[4], 'march'); fx(S(4, 1), 'bells')
a = S(4, 2) - 0.06
cut(a, cam(CX - 40, CY + 20, 2.7, 3.1), night=0.05, set=B(nightTint=GOLDT, fire13=g(S(4, 2) + 0.4, E(4, 2), 0, 1)), crowds=[pts('marcher', LINE, aim=1, face=1), pts('oldwiz', [[CX - 47, CY - 6]], **{'raise': 1}), arc('student', 20, CX, CY - 40, 150, 3.5, 5.9)])
fx(S(4, 2) + 0.4, 'fire'); fx(S(4, 2) + 0.9, 'boom')
SRC = [[p[0], p[1], 13] for p in LINE]; m43 = (S(4, 3) + E(4, 3)) / 2
a = S(4, 3) - 0.06
cut(a, cam(CX, CY - 40, 2.3, 2.5), night=0.05, set=B(nightTint=GOLDT, volley15=g(a + 0.1, m43, 0, 1.15), arw15={'from': SRC, 'to': TGT, 'n': 30, 'kind': 'fire', 'spread': 40}), crowds=[pts('marcher', LINE, aim=1, face=1, el=0), pts('oldwiz', [[CX - 110, CY + 40]])])
fx(S(4, 3), 'arrows'); fx(S(4, 3) + 0.2, 'fire'); fx(m43 - 0.3, 'boom')
cut(m43, cam(CX, CY - 60, 2.5, 2.3), night=0.05, set=B(nightTint=GOLDT, volley15=g(m43 + 0.05, E(4, 3) + 0.2, 0, 1.15), arw15={'from': SRC, 'to': TGT, 'n': 30, 'kind': 'bolt', 'spread': 40}), crowds=[pts('marcher', LINE, aim=1, face=1, el=1), pts('oldwiz', [[CX - 110, CY + 40]])])
fx(m43, 'zap'); fx(m43 + 0.5, 'thunder'); flash(m43 + 0.55, 0.4)
a = S(4, 4) - 0.06
cut(a, cam(SX, SY + 10, 1.0, 0.72, y1=SY - 120), night=0.05, set=B(nightTint=GOLDT, flare13=0.5, giant15=g(S(4, 4) + 0.3, TE(4) + 0.2, 0, 0.97), ga15={'from': [CX, CY + 30, 13], 'to': [SX + 60, SY - 620, 520]}), crowds=[pts('marcher', LINE, aim=1, face=1, el=2)])
fx(S(4, 4), 'riser'); fx(S(4, 5), 'chime'); fx(S(4, 5) + 0.3, 'cheers')

# ================================================================== take 5 · BUT FAR AWAY... / OUR EXPEDITION WAS COMING HOME. / 200 LEFT ON DAY 7. / AND THE FOREST... / IS BIGGER THAN WE EVER KNEW.
E1 = [EXP[1], EXP[2]]; ex, ey = EXP[1][0] - 700, EXP[1][1] + 560
def MARCH(path, p0, p1, d, n=60): return [col('knight', n, path, p0 - 0.02, p1 - 0.02, d, width=3, spacing=10), col('rider', 1, path, p0, p1, d, width=1, spacing=1), col('banner', 1, path, p0 + 0.004, p1 + 0.004, d, width=1, spacing=1),
                                           col('cart', 5, path, p0 - 0.06, p1 - 0.06, d, width=1, spacing=30), col('mage', 6, path, p0 - 0.012, p1 - 0.012, d, width=2, spacing=9)]
a = start[5] - 0.06; d = S(5, 3) - a
cut(a, cam(ex + 200, ey - 40, 0.75, 1.5, x1=ex, y1=ey), night=0.1, set=B(nightTint=GOLDT), crowds=MARCH(E1, 0.18, 0.2, round(d, 2)), labels=[lab(ex, ey, 40, 'THE EXPEDITION', sub='DAY 7 · NORA & SHANTI', size=15, t0=S(5, 1) - a)])
fx(start[5], 'wind'); fx(S(5, 1), 'march')
a = S(5, 3) - 0.06
cut(a, cam(ex, ey, 0.16, 0.05, x1=6000, y1=1500), night=0.05, set=B(nightTint=GOLDT))
fx(S(5, 3), 'riser')
LBL = [('THE FOREST OF ICE', 0, -15500), ('THE BLACK FOREST', -11500, -10500), ('THE SWAMP', -8200, 500), ('THE FOREST OF BLOOD', 1000, 12000), ('THE CANYONS', 21300, -1500), ('THE FOREST OF STONE', 19300, 11500),
       ('THE MIRACLE FOREST', 14000, -13500), ('THE CELESTIAL FOREST', 5500, -30500), ('THE DIAMOND FOREST', 3500, 30000), ('INFINITE WOOD', 0, 0)]
def MAPLABELS(t0=0.2, step=0.12): return [lab(x, y, 0, n, size=17 if n != 'INFINITE WOOD' else 20, t0=t0 + step * k) for k, (n, x, y) in enumerate(LBL)]
a = S(5, 4) - 0.06
cut(a, cam(4500, -200, 0.026, 0.0124), night=0, set=B(), labels=MAPLABELS(0.5, 0.1))
fx(S(5, 4), 'impact'); fx(S(5, 4) + 0.4, 'chime'); flash(S(5, 4), 0.3)

# ================================================================== take 6 · A FOREST OF ICE IN THE NORTH. / A FOREST OF BLOOD IN THE SOUTH. / CANYONS. / TREES OF STONE. / A BLACK FOREST. / AND IN THE WEST... / A SWAMP.
cut(S(6, 0) - 0.06, cam(0, -12500, 0.2, 0.26, y1=-14500), night=0, set=B(nightTint=[0.9, 0.96, 1.0])); fx(S(6, 0), 'wind')
cut(S(6, 1) - 0.06, cam(-600, 10500, 0.26, 0.2, x1=1200), night=0.15, set=B(nightTint=[1.0, 0.7, 0.66])); fx(S(6, 1), 'boom')
cut(S(6, 2) - 0.06, cam(20600, -3200, 0.13, 0.16, x1=21400, y1=-1400), night=0, set=B(nightTint=GOLDT)); fx(S(6, 2), 'whoosh')
cut(S(6, 3) - 0.06, cam(19500, 10300, 0.5, 0.62), night=0, set=B(nightTint=GREY)); fx(S(6, 3), 'stone')
cut(S(6, 4) - 0.06, cam(-11500, -9700, 0.3, 0.38), night=0.35, set=B(nightTint=VIOLET)); fx(S(6, 4), 'hush')
a = S(6, 5) - 0.06; d = TE(6) + 0.35 - a
cut(a, cam(-5200, 1500, 0.2, 0.34, x1=LX + 200, y1=LY + 500), night=0.2, set=B(nightTint=SWAMPT), crowds=MARCH([EXP[6], EXP[7], EXP[8]], 0.35, 0.8, round(d, 2), n=50))
fx(S(6, 5), 'wind'); fx(S(6, 6), 'bell')

# ================================================================== take 7 · IN THE SWAMP... / SOMETHING WOKE UP. / THE ROT KING. / A RAT AS TALL AS OUR GREAT HALL. / A CROWN OF BONES. / A SHAMAN ON ITS BACK. / 60 SOLDIERS DIED... / SO ONE RIDER COULD ESCAPE.
SW = dict(nightTint=SWAMPT)
SOLD = [blk('knight', 60, LX + 60, LY + 330, 420, 46), blk('spearman', 30, LX + 60, LY + 372, 380, 24), pts('rider', [[LX + 300, LY + 356]]), pts('banner', [[LX + 20, LY + 318]])]
a = start[7] - 0.06
cut(a, cam(LX + 30, LY + 160, 0.95, 1.1), night=0.3, set=B(**KING(LX - 40, LY - 10, rkrise15=0), **SW), crowds=SOLD)
fx(start[7], 'hush'); fx(start[7] + 0.4, 'pour')
a = S(7, 1) - 0.06
cut(a, cam(LX + 20, LY - 30, 1.0, 1.25, punch=0.3), night=0.3, set=B(**KING(LX - 40, LY - 10, rkrise15=g(a + 0.1, E(7, 1) + 0.25, 0, 1)), **SW), crowds=SOLD)
fx(S(7, 1), 'boom'); fx(S(7, 1) + 0.4, 'riser')
a = S(7, 2) - 0.06
cut(a, cam(LX + 30, LY - 60, 0.9, 1.05, punch=0.6), night=0.25, set=B(**KING(LX - 40, LY - 10, rkroar15=g(a, a + 0.4, 0, 1)), **SW),
    labels=[lab(LX - 40, LY - 10, 300, 'THE ROT KING', sub='RANK B · MONSTER LORD', size=22, t0=0.2)])
flash(S(7, 2) + 0.03, 0.6); fx(S(7, 2), 'roar'); fx(S(7, 2) + 0.05, 'impact')
a = S(7, 3) - 0.06
cut(a, cam(LX + 40, LY + 110, 0.72, 0.8), night=0.25, set=B(**KING(LX - 40, LY - 10, rkroar15=0.3), **SW), crowds=SOLD)
fx(S(7, 3), 'thunder')
a = S(7, 4) - 0.06
cut(a, cam(LX + 100, LY - 62, 2.1, 2.5), night=0.25, set=B(**KING(LX - 40, LY - 10, rkroar15=0.5), **SW)); fx(S(7, 4), 'clink')
a = S(7, 5) - 0.06
cut(a, cam(LX - 52, LY - 150, 2.7, 3.2), night=0.25, set=B(**KING(LX - 40, LY - 10), **SW)); fx(S(7, 5), 'fire')
a = S(7, 6) - 0.06
cut(a, cam(LX + 240, LY + 150, 0.95, 1.1), night=0.25, set=B(**KING(LX - 40, LY + 60, rkroar15=1, rkbreath15=g(a, a + 0.7, 0, 1), rkwalk15=0.4), tideN15=1500, tide15=g(a, S(7, 7), 0.005, 0.05), tideL15=0.05, **SW),
    crowds=[blk('knight', 60, LX + 330, LY + 130, 300, 150), blk('spearman', 30, LX + 380, LY + 150, 260, 120)] + [RATS(120, LX + 60, LX + 520, LY + 140, w=10, d=3.0, moving=True)])
fx(S(7, 6), 'growl'); fx(S(7, 6) + 0.3, 'clash'); flash(S(7, 6) + 0.05, 0.3)
a = S(7, 7) - 0.06; d = TE(7) + 0.4 - a
RIDE = [TIDE[0], TIDE[1], TIDE[2]]
cut(a, cam(-6500, 380, 2.0, 2.3, x1=-6150, y1=365), night=0.3, set=B(tideN15=2500, tide15=g(a, a + d, 0.03, 0.09), tideL15=0.1, **SW), crowds=[col('rider', 1, RIDE, 0.19, 0.33, round(d, 2), width=1, spacing=1)])
fx(S(7, 7), 'hooves'); fx(S(7, 7) + 0.1, 'whoosh')

# ================================================================== take 8 · HE RODE ALL NIGHT. / "THEY'RE COMING! / FROM THE WEST!"
a = start[8] - 0.06; d = S(8, 1) - a
cut(a, cam(MX - 60, MY - 20, 1.25, 1.4, x1=MX + 60), night=0.7, set=B(nightTint=MOON), crowds=[col('rider', 1, [[MX - 420, MY + 30], [MX + 300, MY - 150]], 0.0, 1.0, round(d, 2), width=1, spacing=1)])
fx(start[8], 'hooves')
a = S(8, 1) - 0.06; d = TE(8) + 0.35 - a
cut(a, cam(G2[0] - 60, G2[1] - 20, 1.7, 2.1, x1=G2[0] - 20), night=0.3, set=B(nightTint=DUSKE), crowds=[col('rider', 1, [[G2[0] - 260, 0], [G2[0] - 30, 0]], 0.0, 1.0, round(d, 2), width=1, spacing=1)])
fx(S(8, 1), 'horn'); fx(S(8, 2), 'bells'); fx(S(8, 2) + 0.2, 'crowd')

# ================================================================== take 9 · FIRST... / THE GOLD MINE. / GONE. / THEN THE HOUSES OUTSIDE THE WALLS. / GONE. / ITS BREATH... / A GREEN CLOUD. / NOBODY BREATHES TWICE.
DAWN = dict(nightTint=GOLDT)
a = start[9] - 0.06
cut(a, cam(MX - 120, MY + 40, 0.7, 0.82, x1=MX + 40), night=0.1,
    set=B(**KING(g(a, S(9, 3), MX - 700, MX + 60), MY + 150, rkwalk15=1, rkroar15=0.4), tideN15=6000, tideL15=0.35, tide15=g(a, S(9, 3), FR(2.2), FR(4.2)), mine15=g(S(9, 2) - 0.25, S(9, 2) + 0.2, 0, 1), **DAWN))
fx(start[9], 'riser'); fx(S(9, 1), 'march'); fx(S(9, 2) - 0.2, 'boom'); fx(S(9, 2), 'stone'); flash(S(9, 2) - 0.2, 0.35)
a = S(9, 3) - 0.06
cut(a, cam(G2[0] - 150, 160, 0.52, 0.62), night=0.1, set=B(**KING(g(a, S(9, 5), -2880, -2600), 0, rkwalk15=1), tideN15=6000, tideL15=0.4, tide15=g(a, S(9, 5), FR(4.2), FR(5.6)), mine15=1, rotA15=g(a + 0.5, S(9, 4) + 0.3, 0, 1), fog15=g(a, S(9, 5), 0, 0.5), **DAWN))
fx(S(9, 3), 'crowd'); fx(S(9, 4), 'boom'); fx(S(9, 4) + 0.1, 'stone')
a = S(9, 5) - 0.06
cut(a, cam(G2[0] - 170, -70, 0.95, 1.1), night=0.1, set=B(**KING(-2640, 0, rkroar15=1, rkbreath15=g(a, a + 0.8, 0, 1)), **dict(WEST, tide15=FR(5.6), fog15=g(a, S(9, 7), 0.5, 1)), **DAWN))
fx(S(9, 5), 'roar'); fx(S(9, 6), 'hush')
a = S(9, 7) - 0.06
cut(a, cam(-2386, -250, 2.4, 2.8), night=0.15, set=B(**dict(WEST, tide15=FR(5.8), fog15=1), **DAWN), crowds=[RATS(60, -2440, -2350, -250, w=8, d=3.0, moving=True)])
fx(S(9, 7), 'wind')

# ================================================================== take 10 · THE WEST GATE OF THE SECOND WALL... BROKE! / AND THE RATS POURED IN.
tb = E(10, 0) - 0.55
a = start[10] - 0.06
cut(a, cam(G2[0] - 90, -60, 0.85, 1.05, punch=0.2), night=0.1, set=B(**KING(K((a, -2720), (tb, -2600), (tb + 0.15, -2545), (E(10, 0), -2530)), 0, rkwalk15=1, rkroar15=g(tb - 0.3, tb, 0.2, 1)), **dict(WEST, tide15=FR(5.9), breach15=g(tb, tb + 0.5, 0, 1)), **DAWN))
fx(start[10], 'riser'); fx(tb, 'impact'); fx(tb + 0.05, 'smash'); fx(tb + 0.1, 'stone'); flash(tb + 0.02, 0.7)
a = S(10, 1) - 0.06
cut(a, cam(-1950, 0, 0.5, 0.42, x1=-1800), night=0.1, set=B(**KING(g(a, TE(10) + 0.3, -2480, -2100), -4, rkwalk15=1), **dict(WEST, breach15=1, tide15=g(a, TE(10) + 0.3, FR(6.1), FR(8.2)), rotB15=g(a + 0.2, TE(10) + 0.3, 0, 0.7)), **DAWN))
fx(S(10, 1), 'crowd'); fx(S(10, 1) + 0.3, 'bells')

# ================================================================== take 11 · THE STONE SHIELDS HELD THE LAST GATE. / THE MAGES CALLED THE LIGHTNING! / BUT THE SHAMAN RAISED A DOME OF BLACK WATER... / AND THE LIGHTNING BOUNCED OFF.
FIGHT = dict(INSIDE, **DAWN)
a = start[11] - 0.06
cut(a, cam(G1[0] - 90, G1[1] - 10, 1.9, 2.2), night=0.1, set=B(**dict(FIGHT, rotB15=g(a, S(11, 1), 0.7, 1), tide15=g(a, S(11, 1), FR(8.2), 1))), crowds=SHIELDS + [RATS(160, G1[0] - 330, G1[0] - 84, 0, w=14, d=3.5, moving=True)])
fx(start[11], 'march'); fx(start[11] + 0.3, 'clash'); fx(start[11] + 1.0, 'clash')
a = S(11, 1) - 0.06
cut(a, cam(KE[0] + 60, -70, 0.85, 0.95), night=0.15, set=B(**KING(g(a, S(11, 2), KE[0] - 160, KE[0]), KE[1], rkwalk15=1, rkroar15=0.6), **FIGHT), crowds=SHIELDS + [MAGES],
    fx=[{'type': 'lightning', 't0': 0.25, 'dur': round(S(11, 2) - a - 0.3, 2), 'x0': KE[0] - 40, 'y0': KE[1], 'count': 6, 'every': 0.2, 'spread': 90}])
fx(S(11, 1) + 0.25, 'thunder'); fx(S(11, 1) + 0.7, 'zap'); flash(S(11, 1) + 0.3, 0.5)
a = S(11, 2) - 0.06
cut(a, cam(KE[0] - 10, KE[1] - 110, 1.2, 1.0), night=0.15, set=B(**KING(KE[0], KE[1], rkroar15=0.3), dome15=g(a + 0.5, E(11, 2) - 0.3, 0, 1), **FIGHT))
fx(S(11, 2), 'hush'); fx(S(11, 2) + 0.6, 'pour'); fx(E(11, 2) - 0.4, 'boom')
a = S(11, 3) - 0.06
cut(a, cam(KE[0] + 40, KE[1] - 190, 0.72, 0.8), night=0.2, set=B(**KING(KE[0], KE[1]), dome15=1, bounce15=g(a, a + 0.25, 0, 1), domehit15=K((a, 0), (a + 0.3, 1), (a + 0.8, 0.3), (a + 1.1, 1), (TE(11), 0.4)), **FIGHT), crowds=[MAGES])
fx(S(11, 3), 'thunder'); fx(S(11, 3) + 0.5, 'zap'); fx(S(11, 3) + 1.0, 'thunder'); flash(S(11, 3) + 0.05, 0.6); flash(S(11, 3) + 1.0, 0.4)

# ================================================================== take 12 · THEN THE ARCHERS CLIMBED THE WALL. / ELVES AND VILLAGERS. / SIDE BY SIDE. / "WAIT... / FOR THE SHIELD TO FALL."
DOME = dict(dome15=1, **FIGHT)
a = start[12] - 0.06
cut(a, cam(G1[0] - 40, -120, 1.7, 2.0, y1=20), night=0.15, set=B(**KING(KE[0], KE[1]), **DOME), crowds=[ARCHERS(0)] + SHIELDS)
fx(start[12], 'steps'); fx(start[12] + 0.5, 'creak')
a = S(12, 1) - 0.06
cut(a, cam(G1[0] - 4, -78, 5.6, 6.6, y1=-66), night=0.15, set=B(**DOME), crowds=[ARCHERS(1)])
fx(S(12, 1), 'chime'); fx(S(12, 2), 'creak')
a = S(12, 3) - 0.06
cut(a, cam(KE[0] + 10, KE[1] - 120, 1.0, 1.2), night=0.2, set=B(**KING(KE[0], KE[1]), **dict(DOME, dome15=K((a, 1), (E(12, 4) - 0.5, 1), (TE(12) + 0.25, 0.3)))))
fx(S(12, 3), 'hush'); fx(S(12, 4), 'pour'); fx(S(12, 4) + 0.6, 'riser')

# ================================================================== take 13 · NOW! / FIRE! LIGHTNING! AND ONE ARROW... / GREW AS TALL AS A TOWER! / IT WENT THROUGH THE CROWN.
m13 = S(13, 1) + (E(13, 1) - S(13, 1)) * 0.5; HIT = S(13, 3) + 0.05
GA = {'from': WZ(PI - 0.012), 'to': [KE[0] + 140, KE[1] + 8, 128]}
VOL = {'arc': ARC, 'to': [KE[0] + 20, KE[1], 70], 'n': 90, 'kind': 'mix', 'spread': 90}
a = start[13] - 0.06
cut(a, cam(G1[0] - 6, -74, 4.2, 3.4, punch=0.5), night=0.15, set=B(**FIGHT), crowds=[ARCHERS(1)])
flash(start[13] + 0.03, 0.55); fx(start[13], 'impact'); fx(start[13] + 0.1, 'cheers')
a = S(13, 1) - 0.06
cut(a, cam(KE[0] + 230, -70, 0.74, 0.8), night=0.15, set=B(**KING(KE[0], KE[1], rkroar15=1), volley15=g(a, m13 + 0.5, 0, 1.2), arw15=VOL, **FIGHT), crowds=[ARCHERS(1)] + SHIELDS)
fx(S(13, 1), 'arrows'); fx(S(13, 1) + 0.3, 'fire'); fx(S(13, 1) + 0.7, 'zap'); fx(S(13, 1) + 0.9, 'thunder')
cut(m13, cam(G1[0] - 40, -80, 2.4, 1.5, x1=G1[0] - 140), night=0.15, set=B(**KING(KE[0], KE[1], rkroar15=1), volley15=g(m13 - 0.6, m13 + 0.5, 0.7, 1.2), arw15=VOL, giant15=g(m13 + 0.1, HIT, 0, 1), ga15=GA, **FIGHT), crowds=[ARCHERS(1)])
fx(m13, 'riser')
a = S(13, 2) - 0.06
cut(a, cam(KE[0] + 250, -110, 0.8, 1.0, x1=KE[0] + 170), night=0.15, set=B(**KING(KE[0], KE[1], rkroar15=1), giant15=g(m13 + 0.1, HIT, 0, 1), ga15=GA, **FIGHT), crowds=[ARCHERS(1)])
fx(S(13, 2), 'whoosh'); SPEC = S(13, 2)
cut(HIT, cam(KE[0] + 120, KE[1] - 30, 1.3, 1.05, punch=0.6), night=0.15, set=B(**KING(KE[0], KE[1], rkstuck15=1, rkroar15=g(HIT, HIT + 0.5, 1, 0.2), rkdead15=g(HIT + 0.25, HIT + 1.1, 0, 1)), **FIGHT))
flash(HIT + 0.02, 0.85); fx(HIT, 'impact'); fx(HIT + 0.05, 'thunder'); fx(HIT + 0.3, 'roar'); fx(HIT + 0.9, 'boom')

# ================================================================== take 14 · THE ROT KING FELL. / THE RATS RAN. / BUT THE WEST IS GONE. / 1,000 DEAD. / RULE 5: / WE NEVER FORGET OUR DEAD.
DEAD = KING(KE[0], KE[1], rkstuck15=1, rkdead15=1, rknosham15=1)
a = start[14] - 0.06
cut(a, cam(KE[0] + 60, KE[1] - 40, 0.9, 0.78), night=0.2, set=B(**DEAD, **dict(FIGHT, tideN15=2500)), crowds=SHIELDS)
fx(start[14], 'boom'); fx(start[14] + 0.3, 'cheers')
a = S(14, 1) - 0.06
cut(a, cam(G2[0] + 120, 0, 0.55, 0.5), night=0.2, set=B(**DEAD, **dict(FIGHT, tideflow15=-1.6, tide15=g(a, S(14, 2), 1, 0.5), tideN15=5000)))
fx(S(14, 1), 'crowd'); fx(S(14, 1) + 0.2, 'whoosh')
AFTER = dict(mine15=1, rotA15=1, rotB15=1, breach15=1, fog15=0.7, tide15=1, tideN15=0, nightTint=DUSKE)
a = S(14, 2) - 0.06
cut(a, cam(-1900, 0, 0.3, 0.25, x1=-1750), night=0.3, set=B(**DEAD, **AFTER))
fx(S(14, 2), 'wind'); fx(S(14, 2) + 0.2, 'hush')
a = S(14, 3) - 0.06
cut(a, cam(-2180, 150, 1.5, 1.8), night=0.35, set=B(**AFTER))
fx(S(14, 3), 'bell'); DEADT = S(14, 3) + 0.15
a = S(14, 4) - 0.06
cut(a, cam(MEM[0], MEM[1] - 14, 2.8, 3.4), night=0.6, set=B(nightTint=MOON, candle12=1))
fx(S(14, 4), 'bell'); fx(S(14, 5), 'hush')

# ================================================================== take 15 · THE SHAMAN ESCAPED... INTO THE BLACK FOREST. / AND THERE... / SOMEONE WAS WAITING.
NIGHTB = dict(nightTint=VIOLET)
a = start[15] - 0.06; d = S(15, 1) - a
cut(a, cam(BX + 420, BY + 330, 1.5, 1.9, x1=BX + 150, y1=BY + 120), night=0.5, set=B(**NIGHTB), crowds=[col('shaman', 1, [[BX + 640, BY + 500], [BX + 30, BY + 20]], 0.0, 0.9, round(d, 2), width=1, spacing=1, face=-1)])
fx(start[15], 'steps'); fx(start[15] + 0.3, 'wind')
RING = arc('delf', 11, BX, BY, 96, 3.5, 5.95)
a = S(15, 1) - 0.06
cut(a, cam(BX, BY - 60, 1.3, 1.5), night=0.7, set=B(deyes15=g(a + 0.1, S(15, 2), 0, 1), **NIGHTB), crowds=[pts('shaman', [[BX, BY + 10]], face=-1)])
fx(S(15, 1), 'hush')
a = S(15, 2) - 0.06
cut(a, cam(BX, BY - 62, 3.0, 3.8, punch=0.1), night=0.6, set=B(deyes15=1, **NIGHTB), crowds=[RING, pts('shaman', [[BX, BY + 10]], face=-1), pts('spy14', [[BX + 118, BY - 62]])])   # the hidden clue: the black hood stands with the dark elves
fx(S(15, 2), 'impact'); fx(S(15, 2) + 0.3, 'bell'); flash(S(15, 2) + 0.03, 0.3)

# ================================================================== take 16 · 20,441 OF US. / 85 DAYS LEFT. / FOLLOW... AND GET YOUR HOUSE!
a = start[16] - 0.06
cut(a, cam(-500, 0, 0.19, 0.16), night=0.3, set=B(**DEAD, **AFTER))
fx(start[16], 'whoosh')
a = S(16, 1) - 0.06
cut(a, cam(4500, -200, 0.02, 0.0124), night=0, set=B(), labels=MAPLABELS(0.15, 0.05))
TICK = S(16, 1) + 0.25; fx(TICK, 'tick')
a = S(16, 2) - 0.06
cut(a, cam(rbx, rby, 2.4, 2.8), night=0.3, set=B(nightTint=DUSKE), labels=[lab(RB[i][0], RB[i][1], 16, 'YOUR NAME', size=16, t0=0.2 + 0.12 * k) for k, i in enumerate(near_rb)])
fx(S(16, 2), 'pops')
cut(round(VOICE_END + 0.1, 2), cam(-1830, -20, 0.95, 0.88), night=0.1, noHud=True, set=B(**KING(-1900, 60, rkroar15=1, rkbreath15=1), **dict(INSIDE, tide15=FR(8.4)), **DAWN))
cards.append({'type': 'endcard', 't0': round(VOICE_END + 0.1, 2), 't1': D + 0.5, 'y': 330, 'text': 'DAY 15', 'pill': 'FOLLOW · GET YOUR HOUSE'})
fx(VOICE_END + 0.1, 'impact'); fx(round(D - 0.03, 2), 'cut')
for k in range(2, NT): fx(start[k] - 0.06, 'whoosh')

GLOBAL = {}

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
    'name': 'Infinite Wood · Day 15 · The Rot King', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3,
    'data': {'close': '../data/c15.json', 'day4': '../data/day4.json', 'day5': '../data/day5.json', 'day6': '../data/day6.json', 'day7': '../data/day7.json', 'day8': '../data/day8.json', 'day9': '../data/day9.json',
             'day10': '../data/day10.json', 'day11': '../data/day11.json', 'day12': '../data/day12.json', 'day13': '../data/day13.json', 'day14': '../data/day14.json', 'day15': '../data/day15.json'},
    'set': ALL,
    'hud': {'from': round(start[2] - 0.06, 2), 'to': round(S(16, 2) - 0.1, 2), 'day': 15,
            'clock': holds([[start[2], '2:00 PM'], [start[3], '2:30 PM'], [start[4], '3:00 PM'], [S(4, 4), '3:20 PM'], [start[5], '4:00 PM'], [S(5, 4), '4:30 PM'], [start[6], '5:00 PM'], [start[7], '7:30 PM'], [S(7, 7), '8:00 PM'],
                            [start[8], '11:50 PM'], [S(8, 1), '5:10 AM'], [start[9], '5:30 AM'], [S(9, 3), '5:50 AM'], [start[10], '6:10 AM'], [start[11], '6:20 AM'], [start[12], '6:40 AM'], [start[13], '6:50 AM'],
                            [start[14], '7:00 AM'], [S(14, 2), '9:00 AM'], [S(14, 4), '8:00 PM'], [start[15], '11:00 PM']]) + [[round(start[16], 2), '11:59 PM']],
            'villagers': [[0, 21341], [start[2] + 0.3, 21341], [E(2, 1), 21441], [DEADT, 21441], [DEADT + 0.9, 20441]], 'houses': [[0, 21905], [start[2] + 0.3, 21905], [E(2, 1), 22005]],
            'dragon': [[0, 86], [TICK, 86], [TICK + 0.1, 85]], 'dragonPulse': [round(TICK + 0.1, 2)], 'rules': [[0, 5]],
            'deltas': [{'t0': round(start[2] + 0.4, 2), 'text': '+100', 'color': '#ffd43b'}, {'t0': round(DEADT, 2), 'text': '-1,000', 'color': '#ff4d4d'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 112, 'key': 'D', 'sections': [[0, 'battle'], [round(start[2] - 0.06, 2), 'build'], [round(start[5] - 0.06, 2), 'calm'], [round(start[7] - 0.06, 2), 'sad'], [round(S(7, 2) - 0.06, 2), 'battle'],
                                                              [round(start[14] - 0.06, 2), 'sad'], [round(start[16] - 0.06, 2), 'end']]},
              'sfx': sorted([s_ for s_ in sfx if s_[1]]), 'voice': [[f'voice/tight-{k:02d}.wav', start[k]] for k in range(1, NT + 1)]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), f'· spectacle at {SPEC:.1f} s')
