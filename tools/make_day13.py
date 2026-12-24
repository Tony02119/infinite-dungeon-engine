"""Infinite Wood · Day 13 — "The School of Magic", cut on the voice (8 ElevenLabs takes in episodes/day13/voice), built on the audience analysis (17-analyse-audience.md).
Numbers: 22,400 subscribers (+200), villagers 21,041 -> 21,241, houses 21,605 -> 21,805, Dragon King 88 -> 87, 5 rules, 0 dead.
Top comment: @_0nlyforlrd, 86 likes: the biggest university, supreme magic, with the help of the dwarves; contact the other universities (the elves).
The dwarves build the school east of the walls; the old wizard teaches the first lesson (fire, ice, lightning). The Purple Guard in the city of the elves:
another school inside the great tree; the elves will teach us for our library and the dwarves' tools, for a price: the dwarves' old book.
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'day13')
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
J = lambda n: json.load(open(os.path.join(ROOT, 'data', n)))
D8, D12, D13, C13 = J('day8.json'), J('day12.json'), J('day13.json'), J('c13.json')
SUN = [1.0, 0.93, 0.80]
BASE = {'wallStone': 1, 'founderStone': 1, 'forgeStone': 1, 'kitchenStone': 1, 'campStone': 1, 'clouds': 0.5, 'cathedral': 1, 'rose': 1, 'crushN': 113, 'print3': 1,
        'built7': 900, 'built8': 600, 'lib': 1, 'glass': 1, 'tower': 1, 'scope': -0.9, 'doors': 1, 'runes': 1, 'wall2': 1, 'ballistas': 1, 'built9': 400, 'built10': 2000}
GAP = {1: 0.3, 2: 0.3, 3: 0.3, 4: 0.35, 5: 0.45, 6: 0.3, 7: 0.35, 8: 0.0}
NT = 8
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
SPLIT_AT = {(6, 2): 4, (7, 6): 4}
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

# ------------------------------------------------------------------ places for Day 13
PI = math.pi
SC = D13['school']; SX, SY = SC['x'], SC['y']; CT = SC['court']; GT = SC['gate']; FG = SC['forges']; HL = SC['hall']
GREAT = [s for s in SC['spires'] if s['id'] == 'great'][0]
ES = D13['elfschool']; EXS, EYS = ES['x'], ES['y']; ELD = ES['elder']
EL = D12['elves']; EX, EY = EL['x'], EL['y']; GX, GY = EL['gate']
LIB = D8['library']; LBX, LBY = LIB['C'][0], (LIB['A'][1] + LIB['C'][1]) / 2
RB = [h[:2] for h in C13['houses3'][C13['day12_count']:]]
_ax = sum(math.atan2(p[1], p[0]) % (2 * PI) for p in RB[60:140]) / 80; rbx, rby = math.cos(_ax) * 2395, math.sin(_ax) * 2395
near_rb = sorted(range(len(RB)), key=lambda i: math.hypot(RB[i][0] - rbx, RB[i][1] - rby))[:5]
GOLDT = [1.0, 0.80, 0.58]; DUSKE = [0.98, 0.72, 0.60]; INSIDE = [0.80, 0.95, 0.85]
ALL = dict(BASE, built11=900, built12=300, built13=300, build13=1.2, nightTint=SUN, wallDead=1, candle12=1)
def B(**kw): s = dict(ALL); s.update(kw); return s
WIZ_AT = [CT['x'] - 47, CT['y'] - 6]
STUD = arc('student', 26, CT['x'], CT['y'] - 50, 112, 3.5, 5.95)
STUD2 = arc('student', 18, CT['x'], CT['y'], 140, 3.6, 5.8)
def WIZ(x=None, y=None, **kw): return pts('oldwiz', [[x or WIZ_AT[0], y or WIZ_AT[1]]], **kw)
DWF = [blk('dwarf', 8, f[0], f[1] + 26, 60, 18) for f in FG[:3]]
ROAD_IN = [[SX, 200], [SX, GT['y'] + 20], [SX, CT['y'] + 60]]
ELFRING = arc('elfc', 30, EXS, EYS - 40, 175, 0.0, 2 * PI)
ELFRING2 = arc('elfc', 22, EXS, EYS - 40, 128, 0.25, 2 * PI - 0.25)
PG = blk('pguard', 10, EXS, EYS + 165, 110, 34)
ZEMO = pts('zemo', [[EXS + 70, EYS + 150]])
ELDER = pts('elfelder', [[ELD[0], ELD[1] + 40]])

# ================================================================== take 1 · 22,400 PEOPLE. / ONE FOREST. / AND TODAY... / THEY BUILD A SCHOOL OF MAGIC!
# 0 s: the finished school, bright, the crystal flares and lightning strikes the court (no title, the brightest image)
cut(0.0, cam(SX, SY + 40, 0.82, 0.62, y1=SY + 60), night=0, set=B(flare13=K((0, 1.0), (1.2, 0.2)), nightTint=SUN),
    crowds=[STUD2], fx=[{'type': 'lightning', 't0': 0.0, 'dur': 1.2, 'x0': CT['x'], 'y0': CT['y'], 'count': 2, 'every': 0.45, 'spread': 30}])
flash(0.02, 0.55); fx(0.0, 'thunder'); fx(0.05, 'riser')
cut(S(1, 1) - 0.06, cam(1900, -320, 0.15, 0.12, x1=2000), night=0, set=B())
fx(S(1, 1), 'whoosh')
cut(S(1, 2) - 0.06, cam(SX, SY + 120, 0.9, 1.25, y1=SY + 40), night=0, set=B())
a = S(1, 3) - 0.06
cut(a, cam(SX, GREAT['y'] - 330, 2.0, 2.5, punch=0.9), night=0, set=B(flare13=g(a + 0.6, E(1, 3), 0, 1.2)),
    fx=[{'type': 'lightning', 't0': round(E(1, 3) - a - 0.35, 2), 'dur': 0.6, 'x0': GREAT['x'] + 20, 'y0': GREAT['y'] + 60, 'count': 1, 'every': 1, 'spread': 1}])
fx(S(1, 3) + 0.4, 'chime'); fx(E(1, 3) - 0.35, 'thunder'); flash(E(1, 3) - 0.33, 0.6)

# ================================================================== take 2 · EVERY FOLLOWER GETS A HOUSE. / 200 NEW ONES TODAY! / AND THE TOP COMMENT DECIDES WHAT WE BUILD.
cut(start[2] - 0.06, cam(rbx, rby, 2.3, 2.7, punch=0.05), night=0, set=B(built13=g(start[2] + 0.2, E(2, 1), 0, 200)),
    labels=[lab(RB[i][0], RB[i][1], 16, 'YOUR NAME', size=16, t0=1.0 + 0.14 * k) for k, i in enumerate(near_rb)])
cards.append({'type': 'stats', 't0': round(start[2], 2), 't1': round(E(2, 1) + 0.3, 2), 'y': 300, 'head': 'FOLLOWERS', 'count': 22400, 'roll': 1.4,
              'line1': '21,241 VILLAGERS', 'line2': '21,805 HOUSES', 'pill': '1 FOLLOWER = 1 HOUSE'})
fx(start[2], 'pops'); fx(start[2] + 0.9, 'chime'); fx(start[2] + 1.5, 'pops'); fx(start[2] + 2.2, 'pop')
cut(S(2, 2) - 0.06, cam(SX - 200, SY + 260, 0.42, 0.55, x1=SX, y1=SY + 150), night=0, set=B(build13=0, forge13=0))
cards.append({'type': 'mlc', 't0': round(S(2, 2) + 0.1, 2), 't1': round(start[3] - 0.1, 2), 'y': 300, 'text': 'A SCHOOL OF MAGIC'}); fx(S(2, 2) + 0.1, 'pop')

# ================================================================== take 3 · 86 LIKES. / "BUILD THE BIGGEST UNIVERSITY... / THAT TEACHES SUPREME MAGIC... / WITH THE HELP OF THE DWARVES." / DONE.
DW_COL = col('dwarf', 60, ROAD_IN, 0.2, 1.0, round(TE(3) - start[3] + 0.4, 2), width=3, spacing=9)
cut(start[3] - 0.06, cam(SX, -40, 1.6, 1.75, y1=-110), night=0, set=B(build13=0, forge13=0), crowds=[DW_COL])
cards.append({'type': 'comment', 't0': round(start[3], 2), 't1': round(E(3, 3) + 0.3, 2), 'y': 330, 'user': '_0nlyforlrd', 'likes': 86,
              'text': 'build the biggest university ... and it teaches supreme magic with the help of dwarves ...', 'typeAt': round(S(3, 1), 2), 'typing': round(E(3, 3) - 0.2 - S(3, 1), 2)})
fx(S(3, 0), 'pop'); fx(S(3, 1), 'creak'); fx(S(3, 3), 'march')
a = S(3, 4) - 0.06
cut(a, cam(SX, SY + 160, 0.55, 0.62, punch=0.05), night=0, set=B(build13=g(a, a + 0.5, 0, 0.12), forge13=1), crowds=[blk('dwarf', 40, SX, SY + 260, 300, 70, moving=True)])
fx(S(3, 4), 'anvil'); flash(S(3, 4), 0.3)

# ================================================================== take 4 · EAST OF THE WALLS. / THE DWARVES CAME WITH STONE AND FIRE. / TOWERS. / BRIDGES. / A DOME OF GLASS. / AND THE OLD WIZARD CAME DOWN FROM HIS MOUNTAIN... / TO TEACH.
a = start[4] - 0.06
cut(a, cam(2350, -420, 0.36, 0.46, x1=2700, y1=-480), night=0, set=B(build13=g(a, S(4, 1), 0.02, 0.14), forge13=1))
fx(start[4], 'whoosh'); fx(start[4] + 0.3, 'hammer')
a = S(4, 1) - 0.06
cut(a, cam(SX - 60, SY + 230, 1.5, 1.8, x1=SX, y1=SY + 200), night=0, set=B(build13=g(a, S(4, 2), 0.14, 0.40), forge13=1), crowds=DWF + [blk('dwarf', 20, SX, SY + 120, 300, 80, moving=True)])
fx(S(4, 1), 'stone'); fx(S(4, 1) + 0.7, 'anvil'); fx(S(4, 1) + 1.4, 'hammer'); fx(S(4, 1) + 2.0, 'fire')
a = S(4, 2) - 0.06
cut(a, cam(SX, SY - 120, 1.0, 1.15), night=0, set=B(build13=g(a, S(4, 3) - 0.1, 0.42, 0.76), forge13=1))
fx(S(4, 2), 'stone'); fx(S(4, 2) + 0.3, 'boom')
a = S(4, 3) - 0.06
cut(a, cam(SX, SY - 330, 1.25, 1.4), night=0, set=B(build13=g(a, S(4, 4) - 0.2, 0.76, 0.94), forge13=1))
fx(S(4, 3), 'stone'); fx(S(4, 3) + 0.3, 'clink')
a = S(4, 4) - 0.06
cut(a, cam(HL['dome']['x'], HL['dome']['y'] - 110, 2.6, 3.0, punch=0.8), night=0, set=B(build13=g(a, E(4, 4) - 0.2, 0.94, 1.1), forge13=0))
fx(S(4, 4), 'pour'); fx(S(4, 4) + 0.6, 'chime'); flash(E(4, 4) - 0.2, 0.25)
a = S(4, 5) - 0.06; d5 = TE(4) - a + 0.3
WALK = col('oldwiz', 1, [[SX + 40, 80], [SX, GT['y'] + 60]], 0.0, 1.0, round(d5, 2), width=1, spacing=1)
cut(a, cam(SX + 40, 110, 2.2, 2.4, x1=SX, y1=GT['y'] + 90), night=0.1, set=B(nightTint=GOLDT), crowds=[WALK, blk('student', 14, SX - 34, -120, 14, 150), blk('student', 14, SX + 34, -120, 14, 150)])
fx(S(4, 5), 'steps'); fx(S(4, 5) + 0.2, 'bells'); fx(S(4, 6), 'cheers')

# ================================================================== take 5 · FIRST LESSON. / FIRE! / ICE. / LIGHTNING!!
a = start[5] - 0.06
LES = B(nightTint=GOLDT, fire13=g(S(5, 1), S(5, 1) + 0.75, 0, 1), ice13=g(S(5, 2) - 0.05, S(5, 2) + 0.7, 0, 1))
cut(a, cam(CT['x'], CT['y'] - 55, 2.9, 3.2), night=0.1, set=LES, crowds=[WIZ(**{'raise': 1}), STUD],
    fx=[{'type': 'lightning', 't0': round(S(5, 3) - a, 2), 'dur': 1.4, 'x0': CT['x'] + 22, 'y0': CT['y'] - 62, 'count': 4, 'every': 0.22, 'spread': 36}])
fx(start[5], 'bell'); fx(S(5, 1), 'fire'); fx(S(5, 1) + 0.35, 'boom'); fx(S(5, 2), 'zap'); fx(S(5, 2) + 0.2, 'clink'); fx(S(5, 3), 'thunder'); fx(S(5, 3) + 0.3, 'cheers')
flash(S(5, 1) + 0.38, 0.35); flash(S(5, 3) + 0.02, 0.7); SPEC = S(5, 3)

# ================================================================== take 6 · FAR AWAY, / NORTH-EAST... / THE PURPLE GUARD STANDS IN THE CITY OF THE ELVES. / INSIDE THE GREAT TREE... / ANOTHER SCHOOL. / OLDER THAN OUR WALLS.
a = start[6] - 0.06
cut(a, cam(2600, -2200, 0.11, 0.09, x1=4600, y1=-4300), night=0.0, set=B(nightTint=DUSKE))
fx(start[6], 'whoosh'); fx(start[6] + 0.2, 'wind')
a = S(6, 2) - 0.06
PGW = col('pguard', 12, [[GX - 140, GY + 140], [GX + 120, GY - 120], [EX - 300, EY + 300]], 0.06, 0.16, 3.0, width=3, spacing=10)
cut(a, cam(GX + 40, GY - 40, 1.7, 1.9, x1=GX + 90, y1=GY - 90), night=0.15, set=B(nightTint=DUSKE), crowds=[PGW, blk('elfc', 24, GX + 260, GY - 200, 160, 120)])
fx(S(6, 2), 'march'); fx(S(6, 2) + 0.8, 'chime')
a = S(6, 3) - 0.06
cut(a, cam(EX, EY + 120, 0.5, 1.1, y1=EY - 40), night=0.2, set=B(nightTint=DUSKE))
fx(S(6, 3), 'riser')
a = S(6, 4) - 0.06
cut(a, cam(EXS, EYS - 120, 1.2, 1.4, y1=EYS - 170), night=0.0, set=B(nightTint=INSIDE), crowds=[ELFRING, ELFRING2])
flash(a + 0.03, 0.5); fx(S(6, 4), 'bells')
a = S(6, 5) - 0.06
cut(a, cam(EXS - 120, EYS - 230, 2.2, 2.6, x1=EXS - 60), night=0.0, set=B(nightTint=INSIDE), crowds=[ELFRING, ELFRING2])

# ================================================================== take 7 · THE ELVES AGREE TO TEACH US. / THEIR MAGIC... / FOR OUR LIBRARY / AND THE DWARVES' TOOLS. / BUT THEY WANT A PRICE. / "THE DWARVES' OLD BOOK. / THE ONE WITH YOUR VILLAGE ON THE LAST PAGE."
a = start[7] - 0.06
cut(a, cam(ELD[0] + 20, ELD[1] + 110, 3.6, 4.0), night=0.0, set=B(nightTint=INSIDE), crowds=[ELDER, PG, ZEMO, ELFRING],
    labels=[lab(EXS + 70, EYS + 150, 30, 'ZEMO', size=14, t0=0.4)])
fx(start[7], 'chime')
a = S(7, 1) - 0.06
cut(a, cam(EXS, EYS - 20, 1.9, 2.2), night=0.0, set=B(nightTint=INSIDE), crowds=[ELFRING, ELFRING2, ELDER],
    fx=[{'type': 'lightning', 't0': 0.15, 'dur': 0.8, 'x0': EXS - 90, 'y0': EYS + 30, 'count': 2, 'every': 0.3, 'spread': 120}])
fx(S(7, 1), 'zap')
a = S(7, 2) - 0.06
cut(a, cam(LBX, LBY + 40, 1.7, 2.0), night=0.1, set=B(nightTint=GOLDT))
fx(S(7, 2), 'door')
a = S(7, 3) - 0.06
cut(a, cam(FG[3][0], FG[3][1] - 40, 3.6, 4.0), night=0.1, set=B(nightTint=GOLDT, forge13=1), crowds=[blk('dwarf', 9, FG[3][0] - 10, FG[3][1] - 28, 80, 22)])
fx(S(7, 3), 'anvil'); fx(S(7, 3) + 0.5, 'hammer')
a = S(7, 4) - 0.06
cut(a, cam(ELD[0], ELD[1] + 60, 4.4, 5.0, punch=0.6), night=0.45, set=B(nightTint=[0.55, 0.62, 0.8]), crowds=[ELDER, PG, ZEMO])
fx(S(7, 4), 'hush'); fx(S(7, 4) + 0.6, 'bell')
a = S(7, 5) - 0.12
cut(a, cam(EXS, EYS + 20, 1.6, 1.75), night=0.55, set=B(nightTint=[0.55, 0.62, 0.8]), crowds=[ELDER, PG])
BK = round(a + 0.1, 2)
cards.append({'type': 'book', 't0': BK, 't1': round(TE(7) + 0.25, 2), 'y': 405, 'flipEnd': round(BK + 1.2, 2), 'treesAt': round(S(7, 6) - 0.2, 2), 'wallAt': round(S(7, 6) + 0.3, 2),
              'usAt': round(S(7, 6) + 1.2, 2), 'dragonAt': round(TE(7) - 0.05, 2)})
fx(S(7, 5), 'creak'); fx(S(7, 5) + 0.4, 'creak'); fx(S(7, 6) + 1.2, 'tick')

# ================================================================== take 8 · 21,241 OF US. / 87 DAYS LEFT. / FOLLOW... AND GET YOUR HOUSE!
a = start[8] - 0.06
cut(a, cam(2000, -420, 0.2, 0.17, x1=2150, y1=-450), night=0.25, set=B(nightTint=DUSKE, flare13=0.5))
fx(start[8], 'whoosh')
TICK = S(8, 1) + 0.25; fx(TICK, 'tick')
cut(round(VOICE_END + 0.1, 2), cam(SX, SY + 60, 0.6, 0.55), night=0.35, noHud=True, set=B(nightTint=DUSKE, flare13=0.4))
cards.append({'type': 'endcard', 't0': round(VOICE_END + 0.1, 2), 't1': D + 0.5, 'y': 330, 'text': 'DAY 13', 'pill': 'FOLLOW · GET YOUR HOUSE'})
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
    'name': 'Infinite Wood · Day 13 · The School of Magic', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3,
    'data': {'close': '../data/c13.json', 'day4': '../data/day4.json', 'day5': '../data/day5.json', 'day6': '../data/day6.json', 'day7': '../data/day7.json', 'day8': '../data/day8.json', 'day9': '../data/day9.json',
             'day10': '../data/day10.json', 'day11': '../data/day11.json', 'day12': '../data/day12.json', 'day13': '../data/day13.json'},
    'set': ALL,
    'hud': {'from': round(S(1, 1) - 0.06, 2), 'to': round(S(8, 2) - 0.1, 2), 'day': 13,
            'clock': holds([[S(1, 1), '7:40 AM'], [start[2], '8:05 AM'], [start[3], '8:20 AM'], [start[4], '9:00 AM'], [S(4, 1), '10:10 AM'], [S(4, 2), '1:00 PM'], [S(4, 4), '4:10 PM'],
                            [S(4, 5), '5:30 PM'], [start[5], '6:00 PM'], [start[6], '6:20 PM'], [start[7], '6:45 PM'], [S(7, 4), '7:30 PM'], [start[8], '9:00 PM']]),
            'villagers': [[0, 21041], [start[2] + 0.3, 21041], [E(2, 1), 21241]], 'houses': [[0, 21605], [start[2] + 0.3, 21605], [E(2, 1), 21805]],
            'dragon': [[0, 88], [TICK, 88], [TICK + 0.1, 87]], 'dragonPulse': [round(TICK + 0.1, 2)], 'rules': [[0, 5]],
            'deltas': [{'t0': round(start[2] + 0.4, 2), 'text': '+200', 'color': '#ffd43b'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 108, 'key': 'D', 'sections': [[0, 'rise'], [round(start[2] - 0.06, 2), 'build'], [round(start[4] - 0.06, 2), 'build'], [round(start[5] - 0.06, 2), 'battle'],
                                                              [round(start[6] - 0.06, 2), 'calm'], [round(S(7, 4) - 0.06, 2), 'sad'], [round(start[8] - 0.06, 2), 'end']]},
              'sfx': sorted([s_ for s_ in sfx if s_[1]]), 'voice': [[f'voice/tight-{k:02d}.wav', start[k]] for k in range(1, NT + 1)]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), f'· spectacle at {SPEC:.1f} s')
for k in range(1, NT + 1): print(f'take {k:2d} @ {start[k]:6.2f}')
