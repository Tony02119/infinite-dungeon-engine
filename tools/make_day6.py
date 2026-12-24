"""Infinite Wood · Day 6 — "The cathedral and the trolls", cut on the voice (12 ElevenLabs takes in episodes/day6/voice).
Numbers: 18,300 subscribers (+1,300), villagers 16,191 -> 17,491, houses 16,405 -> 17,705 (the crushed houses are not counted off: no number given),
no deaths, Dragon King 95 -> 94, 5 rules. Top comment: @jude_rag, 452 likes, a cathedral to heal people (no exact text: never quoted).
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'day6')
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
C6 = json.load(open(os.path.join(ROOT, 'data', 'c6.json'))); D6 = json.load(open(os.path.join(ROOT, 'data', 'day6.json')))
R = C6['wall']['r']; CAT = D6['cathedral']; CX, CY = CAT['x'], CAT['y']; FAC = CY + CAT['len'] / 2   # façade line (south)
WG = (-R, 0.0)                                                                                         # the west gate
TOW = [(-1205, -323, 92), (-1248, -29, 92), (-1248, 29, 92), (-1205, 323, 92)]
PRINT3 = D6['print3']; ROAD = D6['caravan_road']
DAWN = [0.95, 0.70, 0.62]; GOLD = [1.0, 0.72, 0.50]; WARM = [1.0, 0.88, 0.74]
BASE = {'wallStone': 1, 'founderStone': 1, 'forgeStone': 1, 'kitchenStone': 1, 'campStone': 1, 'clouds': 0.5}
PRE = dict(BASE, built6=0, cathedral=0, crushN=0, print3=0)
BUILT = dict(BASE, built6=1300, cathedral=0, crushN=0, print3=0)
CATH = dict(BUILT, cathedral=1, rose=1)
WAR = dict(CATH, print3=1)

GAP = {1: 0.25, 2: 0.3, 3: 0.3, 4: 0.35, 5: 0.6, 6: 0.35, 7: 0.15, 8: 0.2, 9: 0.3, 10: 0.45, 11: 0.35, 12: 0.0}
start, t = {}, 0.15
for k in range(1, 13):
    start[k] = round(t, 3); t += PH[k]['dur'] + GAP[k]
VOICE_END = start[12] + PH[12]['dur']; D = round(VOICE_END + 1.6, 2)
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
for k in range(1, 13):
    P = PH[k]['phrases']
    for i, (a, b, txt) in enumerate(P):
        t0 = start[k] + a - 0.04
        nxt = start[k] + P[i + 1][0] - 0.04 if i + 1 < len(P) else (start[k + 1] - 0.04 if k < 12 else D - 1.6)
        t1 = min(nxt, start[k] + b + 0.7); toks = txt.split(' '); n = len(words(txt))
        if n > 6:                                                   # long line -> two captions
            h = split2(toks); first, second = ' '.join(toks[:h]), ' '.join(toks[h:]); mid = t0 + (t1 - t0) * len(first) / len(txt)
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
def pfor(x, path=ROAD):
    L = 0; seg = []
    for a, b in zip(path, path[1:]): d = math.hypot(b[0] - a[0], b[1] - a[1]); seg.append((a, b, d)); L += d
    s = 0
    for a, b, d in seg:
        if (a[0] - x) * (b[0] - x) <= 0: return round((s + d * (x - a[0]) / (b[0] - a[0])) / L, 4)
        s += d
    return 1.0
FLEE = [[-2150, 40], [-1763, -8], [-1300, 0], [-1120, 0]]
WOUND = [[-1150, 0], [-900, 260], [-560, 560], [-200, 860], [CX, FAC + 50], [CX, FAC + 8]]

# ================================================================== take 1 · DAY 6. / 18,300 OF YOU! / TODAY... WE BUILD THE BIGGEST THING... / AND BY MIDNIGHT... WE'D NEED IT.
cut(0.0, cam(0, -40, 0.42, 0.5), night=0.3, set=dict(PRE, nightTint=DAWN)); fx(0.0, 'impact')
cut(S(1, 1) - 0.06, cam(0, -60, 0.165, 0.2), wide=True, night=0.3, set=dict(PRE, nightTint=DAWN, clouds=0.9),
    fx=[{'type': 'birds', 't0': 0.0, 'dur': 3.0, 'x0': -900, 'y0': 600, 'x1': 200, 'y1': -400, 'h': 260, 'n': 9, 's': 4}])
cards.append({'type': 'mlc', 't0': round(S(1, 1) + 0.25, 2), 't1': round(S(1, 2) - 0.06, 2), 'y': 285, 'text': 'A CATHEDRAL'}); fx(S(1, 1) - 0.06, 'whoosh'); fx(S(1, 1) + 0.25, 'pop')
cut(S(1, 2) - 0.06, cam(CX, CY + 40, 0.75, 1.0), night=0.18, set=dict(PRE, nightTint=WARM)); fx(S(1, 2) - 0.06, 'whoosh')
cut(S(1, 4) - 0.06, cam(-2420, 80, 1.05, 1.2, x1=-2460), night=0.58, set=dict(PRE)); fx(S(1, 4), 'hush'); fx(S(1, 5), 'growl_low')

# ================================================================== take 2 · the caravan of the west road, the ring grows
d2 = TE(2) - start[2]
cut(start[2] - 0.06, cam(-2620, 40, 0.95, 1.1, x1=-2500), night=0.2, set=dict(PRE, nightTint=DAWN),
    crowds=[col('cart', 10, ROAD, pfor(-2720), pfor(-2420), 3.0, width=1, spacing=30), col('villager', 70, ROAD, pfor(-2790), pfor(-2540), 3.0, width=3, spacing=8)])
fx(start[2] - 0.06, 'whoosh'); fx(start[2], 'hooves')
cut(S(2, 1) - 0.06, cam(-2380, 0, 1.5, 1.65), night=0.16, set=dict(PRE, nightTint=DAWN),
    crowds=[col('cart', 10, ROAD, pfor(-2300), pfor(-2200), 2.0, width=1, spacing=30), col('villager', 70, ROAD, pfor(-2480), pfor(-2380), 2.0, width=3, spacing=8)],
    fx=[{'type': 'dust', 't0': 0.0, 'dur': 2.0, 'x0': -2380, 'y0': 0, 'r': 120, 'seed': 6}])
fx(S(2, 1), 'hooves')
for i_, (x0, pp) in enumerate([(-2130, (pfor(-2100), pfor(-2050))), (-1900, (pfor(-1830), pfor(-1790)))]):
    cut(S(2, 2 + i_) - 0.06, cam(x0, -6, 2.6, 2.85), night=0.12, set=dict(PRE, nightTint=WARM),
        crowds=[col('cart', 10, ROAD, pp[0], pp[1], 1.2, width=1, spacing=30), col('villager', 70, ROAD, pp[0] - 0.12, pp[1] - 0.12, 1.2, width=3, spacing=8)])
    fx(S(2, 2 + i_), 'creak')
cut(S(2, 4) - 0.06, cam(-1300, 0, 1.25, 1.4, punch=0.08), night=0.1, set=dict(PRE, nightTint=WARM),
    crowds=[col('cart', 10, ROAD + [[-1100, 0]], pfor(-1300, ROAD + [[-1100, 0]]), pfor(-1150, ROAD + [[-1100, 0]]), 1.6, width=1, spacing=30), col('villager', 90, ROAD + [[-1100, 0]], pfor(-1480, ROAD + [[-1100, 0]]), pfor(-1330, ROAD + [[-1100, 0]]), 1.6, width=3, spacing=8)])
fx(S(2, 4), 'impact'); fx(S(2, 4) + 0.1, 'crowd')
cut(S(2, 5) - 0.06, cam(-2100, 120, 0.95, 1.1), night=0.08, set=dict(PRE, built6=g(S(2, 5), TE(2) + 0.2, 0, 1300)))
fx(S(2, 5), 'pops'); fx(S(2, 6), 'pops'); fx(TE(2), 'chime')

# ================================================================== take 3 · the comment (never quoted: no exact text)
cut(start[3] - 0.06, cam(CX, CY + 40, 0.58, 0.66), night=0.05, set=dict(BUILT))
cards.append({'type': 'mlc', 't0': round(S(3, 0) + 0.05, 2), 't1': round(S(3, 2) - 0.06, 2), 'y': 300, 'head': 'MOST LIKED COMMENT · @JUDE_RAG · 452 LIKES', 'text': 'A CATHEDRAL'})
fx(start[3] - 0.06, 'whoosh'); fx(S(3, 0) + 0.05, 'pop')
cut(S(3, 2) - 0.06, cam(CX, CY + 20, 1.35, 1.5), night=0.05, set=dict(BUILT), labels=[lab(CX, CY, 30, 'JUDE', '@JUDE_RAG', size=16)])
cut(S(3, 3) - 0.06, cam(215, 900, 2.0, 2.2), night=0.05, set=dict(BUILT), labels=[lab(215, 850, 40, 'THE HOSPITAL', '@_BASSMAN_THE_THIRD_', size=12)])
cut(S(3, 4) - 0.06, cam(CX, CY + 30, 1.2, 1.35, punch=S(3, 5) - S(3, 4) + 0.06), night=0.05, set=dict(BUILT, cathedral=g(S(3, 5), E(3, 5) + 0.3, 0, 0.1)),
    labels=[lab(CX, CY, 30, 'JUDE', '@JUDE_RAG', size=16)])
fx(S(3, 5), 'impact'); fx(S(3, 5) + 0.05, 'chime'); flash(S(3, 5), 0.35)

# ================================================================== take 4 · the cathedral rises
cut(start[4] - 0.06, cam(CX, CY + 20, 0.72, 0.8), night=0.06, set=dict(BUILT, cathedral=g(start[4], S(4, 1), 0.1, 0.16)),
    crowds=[blk('villager', 40, CX, FAC + 40, 160, 30, moving=True)])
fx(start[4] - 0.06, 'whoosh'); fx(start[4] + 0.1, 'hammer')
cut(S(4, 1) - 0.06, cam(CX, CY + 30, 1.35, 1.5), night=0.07, set=dict(BUILT, cathedral=g(S(4, 1), S(4, 2), 0.16, 0.3)),
    crowds=[blk('villager', 30, CX - 70, CY + 20, 20, 160, moving=True), blk('villager', 30, CX + 70, CY + 20, 20, 160, moving=True)],
    fx=[{'type': 'dust', 't0': 0, 'dur': 1.4, 'x0': CX, 'y0': CY, 'r': 120, 'seed': 2}])
fx(S(4, 1), 'stone'); fx(S(4, 1) + 0.5, 'hammer')
cut(S(4, 2) - 0.06, cam(CX, CY + 10, 2.1, 2.35, punch=0.06), night=0.08, shakes=[[0.06, 4]], set=dict(BUILT, cathedral=g(S(4, 2), S(4, 3), 0.3, 0.44)))
fx(S(4, 2), 'impact'); fx(S(4, 2) + 0.05, 'stone')
cut(S(4, 3) - 0.06, cam(CX - 30, CY + 30, 1.9, 2.1, punch=0.06), night=0.09, shakes=[[0.06, 4]], set=dict(BUILT, cathedral=g(S(4, 3), S(4, 4), 0.44, 0.6)))
fx(S(4, 3), 'impact'); fx(S(4, 3) + 0.05, 'stone')
cut(S(4, 4) - 0.06, cam(CX, CY + 60, 1.5, 1.05), night=0.12, shakes=[[0.3, 5]], set=dict(BUILT, nightTint=WARM, cathedral=g(S(4, 4), S(4, 5) - 0.1, 0.6, 0.9)),
    fx=[{'type': 'dust', 't0': 0.2, 'dur': 1.2, 'x0': CX, 'y0': CY, 'r': 140, 'seed': 4}])
fx(S(4, 4), 'boom'); fx(S(4, 4) + 0.1, 'stone'); fx(S(4, 5) - 0.3, 'riser')
cut(S(4, 5) - 0.06, cam(CX, FAC - 4, 3.0, 3.3), night=0.2, set=dict(BUILT, nightTint=WARM, cathedral=1, rose=g(S(4, 6), E(4, 6), 0, 1)))
fx(S(4, 6), 'chime'); fx(S(4, 6) + 0.02, 'impact'); flash(S(4, 6), 0.55)

# ================================================================== take 5 · the bells, safe
b5 = S(5, 0) + 0.15
cut(start[5] - 0.06, cam(CX, CY + 60, 0.95, 1.05), night=0.34, set=dict(CATH, nightTint=GOLD, windows=1, bells=[round(b5, 2)]),
    crowds=[blk('villager', 90, CX, FAC + 50, 140, 50)], fx=[{'type': 'wave', 't0': round(b5 - start[5] + 0.06, 2), 'dur': 3.0, 'x0': CX, 'y0': CY, 'r': 1700}])
fx(b5, 'bells')
cut(S(5, 1) - 0.06, cam(0, 200, 0.22, 0.25), night=0.4, set=dict(CATH, nightTint=GOLD, windows=0.7), fx=[{'type': 'wave', 't0': 0.0, 'dur': 2.0, 'x0': CX, 'y0': CY, 'r': 2600}])
cut(S(5, 2) - 0.06, cam(CX, FAC + 50, 2.5, 2.75), night=0.42, set=dict(CATH, nightTint=GOLD, windows=1), crowds=[blk('villager', 70, CX, FAC + 55, 120, 40)])

# ================================================================== take 6 · the western forest, goblins, trolls
GB = [[0, {'x': -2420}], [5, {'x': -2250}, 'linear']]
cut(start[6] - 0.06, cam(-2380, 120, 1.15, 1.25), night=0.6, set=dict(CATH), crowds=[blk('goblin', 60, -2420, 140, 80, 240, torch=True, fewTorches=True, moving=True)])
fx(start[6], 'hush')
cut(S(6, 1) - 0.06, cam(-2240, 160, 1.7, 1.85), night=0.6, set=dict(CATH),
    crowds=[blk('goblin', 70, -2290, 170, 70, 200, keys=[[0, {'x': -2320}], [2.0, {'x': -2270}, 'linear']], torch=True, fewTorches=True, moving=True)])
fx(S(6, 1), 'growl')
cut(S(6, 2) - 0.06, cam(-2300, 120, 1.25, 1.4), night=0.6, shakes=[[0.4, 3], [1.0, 4]], set=dict(CATH),
    crowds=[blk('goblin', 70, -2270, 170, 70, 200, torch=True, fewTorches=True, moving=True)])
fx(S(6, 2) + 0.4, 'boom'); fx(S(6, 2) + 1.0, 'boom')
cut(S(6, 3) - 0.06, cam(-2280, 60, 2.0, 2.25, punch=0.25), night=0.6, shakes=[[0.25, 7]], set=dict(CATH),
    crowds=[blk('troll', 3, -2330, 60, 90, 120, keys=[[0, {'x': -2360}], [2.0, {'x': -2300}, 'linear']], moving=True), blk('goblin', 50, -2260, 170, 50, 180, torch=True, fewTorches=True, moving=True)])
fx(S(6, 3) + 0.2, 'roar'); flash(S(6, 3) + 0.25, 0.25)

# ================================================================== take 7 · SPECTACLE: trolls smash the new houses, everybody runs to the west gate
c0 = S(7, 0) - 0.06
cut(c0, cam(-2090, -350, 2.0, 2.2, punch=0.06), night=0.6, spectacle=True, shake=8, set=dict(CATH, crushN=g(S(7, 0), S(7, 1), 0, 10)),
    crowds=[blk('troll', 3, -2125, -380, 90, 110, smash=True, moving=True)])
fx(S(7, 0), 'roar'); fx(S(7, 0) + 0.1, 'smash'); flash(S(7, 0), 0.4)
cut(S(7, 1) - 0.06, cam(-2080, -200, 1.6, 1.75, y1=-20), night=0.6, shakes=[[0.2, 6], [0.9, 6], [1.5, 6]], set=dict(CATH, crushN=g(S(7, 1), S(7, 2), 10, 70)),
    crowds=[blk('troll', 4, -2140, -250, 80, 160, keys=[[0, {'y': -300}], [2.0, {'y': -60}, 'linear']], smash=True, moving=True),
            blk('goblin', 60, -2200, -100, 60, 300, torch=True, fewTorches=True, moving=True)])
fx(S(7, 1) + 0.2, 'smash'); fx(S(7, 1) + 0.9, 'smash'); fx(S(7, 1) + 1.5, 'smash')
cut(S(7, 2) - 0.06, cam(-1900, 0, 1.4, 1.55, x1=-1820), night=0.6, set=dict(CATH, crushN=g(S(7, 2), TE(7), 70, 100)),
    crowds=[col('villager', 160, FLEE, 0.15, 0.4, 2.5, width=4, spacing=7)])
fx(S(7, 2), 'crowd')
cut(S(7, 3) - 0.06, cam(-1330, 0, 1.4, 1.55), night=0.6, set=dict(CATH, crushN=100), crowds=[col('villager', 200, FLEE, 0.62, 0.86, 2.0, width=4, spacing=7)])
cut(S(7, 4) - 0.06, cam(-1180, 0, 2.0, 2.2), night=0.6, set=dict(CATH, crushN=g(S(7, 4), TE(7) + 0.3, 100, 113)), crowds=[col('villager', 200, FLEE, 0.82, 1.0, 1.4, width=4, spacing=7)])
fx(S(7, 4), 'crowd')

# ================================================================== take 8 · archers, Marc and the shields, mages
W8 = dict(WAR, crushN=113)
GOB_GATE = lambda a: blk('goblin', 70, -1400, 0, 70, 200, keys=[[0, {'x': -1430, 'alive': a[0]}], [2.0, {'x': -1360, 'alive': a[1]}, 'linear']], torch=True, fewTorches=True, moving=True)
TROLL_GATE = lambda x0, x1, **kw: blk('troll', 3, x0, 0, 60, 150, keys=[[0, {'x': x0}], [2.0, {'x': x1}, 'linear']], moving=True, smash=True, **kw)
SHIELDS = {'kind': 'knight', 'shape': 'arc', 'n': 140, 'cx': -1248, 'cy': 0, 'r': 34, 'a0': 2.55, 'a1': 3.73, 'rows': 4, 'gap': 8}
cut(start[8] - 0.06, cam(-1215, -300, 2.2, 2.4), night=0.62, set=W8)
fx(start[8], 'creak')
fire = S(8, 1) - 0.06
cut(fire, cam(-1330, 0, 1.0, 1.1, punch=0.06), night=0.7, shake=5, set=W8, crowds=[GOB_GATE((1, 0.7)), TROLL_GATE(-1520, -1480)],
    fx=[{'type': 'arrows', 't0': 0.0, 'dur': 2.0, 'count': 60, 'every': 0.025, 'fly': 0.7, 'from': [list(p) for p in TOW], 'to': [-1400, 0], 'spread': 90}])
fx(S(8, 1), 'arrows'); fx(S(8, 1) + 0.6, 'arrows'); flash(S(8, 1), 0.3)
cut(S(8, 2) - 0.06, cam(-1272, 0, 2.3, 2.5), night=0.6, set=W8, crowds=[SHIELDS, GOB_GATE((0.7, 0.6))], labels=[lab(-1290, 0, 30, 'MARC', '@ISTHATMARC_', size=16, t0=0.05)])
fx(S(8, 2), 'march')
cut(S(8, 3) - 0.06, cam(-1290, 0, 1.8, 2.0, punch=0.06), night=0.6, shakes=[[0.06, 5]], set=W8, crowds=[dict(SHIELDS, keys=[[0, {'r': 50}], [0.6, {'r': 30}]]), GOB_GATE((0.6, 0.45))])
fx(S(8, 3), 'clash')
cut(S(8, 4) - 0.06, cam(-1320, 0, 1.5, 1.6), night=0.6, shakes=[[0.3, 8], [0.9, 8]], set=W8, crowds=[SHIELDS, GOB_GATE((0.45, 0.3)), TROLL_GATE(-1420, -1330)])
fx(S(8, 4) + 0.3, 'smash'); fx(S(8, 4) + 0.35, 'clash'); fx(S(8, 4) + 0.9, 'roar')
cut(S(8, 5) - 0.06, cam(-1160, 0, 2.3, 2.5), night=0.62, set=W8, crowds=[blk('mage', 40, -1165, 0, 40, 120, moving=False)])
fx(S(8, 5), 'zap')
now = S(8, 6)
cut(now - 0.06, cam(-1380, 0, 1.25, 1.4, punch=0.06), night=0.62, shake=9, set=W8,
    crowds=[SHIELDS, TROLL_GATE(-1340, -1400, hit=1), GOB_GATE((0.3, 0.1))],
    fx=[{'type': 'lightning', 't0': 0.06, 'dur': 1.6, 'count': 6, 'every': 0.22, 'x0': -1360, 'y0': 0, 'spread': 60}])
fx(now, 'thunder'); fx(now + 0.45, 'thunder'); fx(now + 0.05, 'roar'); flash(now + 0.06); flash(now + 0.5, 0.5)

# ================================================================== take 9 · the wounded, the bells, they stand up (hidden clue: the spy on the roof)
cut(start[9] - 0.06, cam(-640, 520, 0.6, 0.66, x1=-520, y1=600), night=0.62, set=W8, crowds=[col('wounded', 80, WOUND, 0.2, 0.55, 2.4, width=3, spacing=8)])
cut(S(9, 1) - 0.06, cam(CX, FAC + 30, 1.8, 2.0), night=0.72, set=dict(W8, windows=1), crowds=[col('wounded', 80, WOUND, 0.82, 1.0, 1.6, width=3, spacing=8)])
bel = S(9, 2) + 0.05
cut(S(9, 2) - 0.06, cam(CX, CY + 20, 2.2, 2.35), night=0.72, set=dict(W8, windows=1, roofSpy=True, bells=[round(bel, 2)]))   # the spy stands on the roof
fx(bel, 'bells')
cut(S(9, 3) - 0.06, cam(CX, FAC + 36, 2.6, 2.9), night=0.72, set=dict(W8, windows=1, bells=[round(bel, 2)]),
    crowds=[blk('wounded', 40, CX, FAC + 40, 110, 40, keys=[[0, {'glow': 0}], [1.2, {'glow': 1}]], moving=False)],
    fx=[{'type': 'heal', 't0': 0.0, 'dur': 2.2, 'x0': CX, 'y0': FAC + 40, 'r': 110, 'n': 40}])
fx(S(9, 3), 'chime')

# ================================================================== take 10 · the trolls fall back, the west is crushed, nobody died
cut(start[10] - 0.06, cam(-1700, 0, 1.0, 1.1), night=0.62, set=W8, crowds=[blk('troll', 3, -1650, 0, 30, 130, keys=[[0, {'x': -1600}], [2.5, {'x': -1900}, 'linear']], moving=True)])
fx(start[10], 'roar')
cut(S(10, 1) - 0.06, cam(-2300, 0, 1.2, 1.3), night=0.66, set=W8, crowds=[blk('troll', 3, -2340, 0, 30, 130, keys=[[0, {'x': -2300}], [1.5, {'x': -2420}, 'linear']], moving=True)])
cut(S(10, 2) - 0.06, cam(-2085, -120, 1.9, 2.1), night=0.6, set=W8, fx=[{'type': 'dust', 't0': 0, 'dur': 2.0, 'x0': -2125, 'y0': -120, 'r': 120, 'seed': 9}])
cut(S(10, 3) - 0.06, cam(CX, CY + 40, 0.95, 1.05), night=0.6, set=dict(W8, windows=1))
cut(S(10, 4) - 0.06, cam(CX, FAC + 50, 2.2, 2.45), night=0.62, set=dict(W8, windows=1), crowds=[blk('villager', 90, CX, FAC + 55, 130, 50)])
fx(S(10, 4), 'bell')

# ================================================================== take 11 · the third footprint, the spy, 94 days
cut(start[11] - 0.06, cam(-1270, 40, 1.6, 1.75), night=0.66, set=W8)
cut(S(11, 1) - 0.06, cam(PRINT3[0], PRINT3[1], 2.4, 2.8), night=0.64, set=W8)
cut(S(11, 2) - 0.06, cam(PRINT3[0], PRINT3[1], 3.2, 3.5), night=0.62, set=W8)
fx(S(11, 2), 'growl_low')
cut(S(11, 3) - 0.06, cam(PRINT3[0], PRINT3[1], 3.6, 3.9, punch=0.05), night=0.62, set=W8, shakes=[[0.05, 3]])
fx(S(11, 3), 'impact')
A = 0.296; ex, ey = math.cos(A) * (R - 140), math.sin(A) * (R - 140)
cut(S(11, 4) - 0.06, cam(ex, ey, 1.8, 2.0), night=0.84, set=dict(W8, windows=0.2))
cut(S(11, 5) - 0.06, cam(60, 120, 0.9, 1.0, x1=140), night=0.8, set=dict(W8, windows=0.3))
fx(S(11, 5), 'hush')
cut(S(11, 6) - 0.06, cam(0, 150, 0.2, 0.22), night=0.72, set=dict(W8, windows=0.4))
TICK = S(11, 7) + 0.3
cut(S(11, 7) - 0.06, cam(0, 150, 0.21, 0.24), night=0.72, set=dict(W8, windows=0.4)); fx(TICK, 'tick')

# ================================================================== take 12 · same rules, you decide, Day 7 starts now + end card
cut(start[12] - 0.06, cam(0, 150, 0.2, 0.235), night=0.6, noHud=True, set=dict(W8, windows=0.35))
cards.append({'type': 'rules', 't0': round(S(12, 0) - 0.05, 2), 't1': round(S(12, 5) - 0.06, 2), 'y': 300, 's2': 'MOST-LIKED COMMENT WINS · DAY 7'})
cut(S(12, 5) - 0.06, cam(0, -120, 0.26, 0.24), night=0.62, noHud=True, set=dict(W8, windows=0.35))
cards.append({'type': 'vote', 't0': round(S(12, 5) - 0.06, 2), 't1': round(VOICE_END + 0.05, 2), 'y': 330})
cut(S(12, 8) - 0.06, cam(-2300, 0, 1.4, 1.6), night=0.84, noHud=True, set=dict(W8))
fx(S(12, 0), 'pop'); fx(S(12, 5), 'impact'); fx(S(12, 9), 'boom'); flash(S(12, 9))
cut(round(VOICE_END + 0.1, 2), cam(0, 150, 0.235, 0.25), night=0.65, noHud=True, set=dict(W8, windows=0.35))
cards.append({'type': 'endcard', 't0': round(VOICE_END + 0.1, 2), 't1': D + 0.5, 'y': 330, 'text': 'DAY 7', 'pill': 'FOLLOW FOR DAY 7'})
fx(VOICE_END + 0.1, 'impact'); fx(round(D - 0.03, 2), 'cut')
for k in range(2, 12): fx(start[k] - 0.06, 'whoosh')

# ------------------------------------------------------------------ assemble
cuts.sort(key=lambda c: c[0]); shots = []
for i, (t0, c, kw) in enumerate(cuts):
    t1 = cuts[i + 1][0] if i + 1 < len(cuts) else D; d = round(t1 - t0, 3)
    if c['punch'] is None: keys = [[0, c['x'], c['y'], c['z0']], [d, c['x1'], c['y1'], c['z1']]]
    else:
        p = max(0.0, min(d - 0.15, c['punch'])); u = p / d if d else 0
        xp, yp, zp = c['x'] + (c['x1'] - c['x']) * u, c['y'] + (c['y1'] - c['y']) * u, c['z0'] + (c['z1'] - c['z0']) * u
        keys = [[0, c['x'], c['y'], c['z0']]] + ([[round(p, 3), xp, yp, zp, 'linear']] if p > 0.02 else []) + [[round(p + 0.14, 3), xp, yp, zp * 1.12, 'out'], [d, c['x1'], c['y1'], c['z1'] * 1.12]]
    s = {'t0': t0, 't1': round(t1, 3), 'cam': keys}; st = dict(kw.pop('set', {}))
    for k_, v in list(st.items()):
        if isinstance(v, tuple) and v[0] == 'ramp':
            _, a0, a1, v0, v1, e = v; st[k_] = [[round(max(0, a0 - t0), 3), v0], [round(max(0.01, a1 - t0), 3), v1, e]]
    s['set'] = st; s.update(kw); shots.append(s)
SPEC = [s['t0'] for s in shots if s.get('spectacle')][0]

ep = {
    'name': 'Infinite Wood · Day 6 · The cathedral and the trolls', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.5,
    'data': {'close': '../data/c6.json', 'day5': '../data/day5.json', 'day6': '../data/day6.json'}, 'set': dict(WAR),
    'title': {'t0': 0.0, 'out': round(S(1, 1) - 0.1, 2), 'text': 'DAY 6', 'y': 300},
    'hud': {'from': round(S(1, 1) - 0.06, 2), 'to': round(start[12] - 0.06, 2), 'day': 6,
            'clock': [[S(1, 1), '5:40 AM'], [start[2], '6:20 AM'], [start[3], '9:30 AM'], [start[4], '11:00 AM'], [start[5], '7:40 PM'], [start[6], '11:15 PM'],
                      [start[7], '11:32 PM'], [start[9], '11:44 PM'], [start[11], '11:52 PM'], [start[12], '11:59 PM']],
            'villagers': [[0, 16191], [S(2, 4), 16191], [S(2, 4) + 1.4, 17491]], 'houses': [[0, 16405], [S(2, 4), 16405], [S(2, 4) + 1.4, 17705]],
            'dragon': [[0, 95], [TICK, 95], [TICK + 0.1, 94]], 'dragonPulse': [round(TICK + 0.1, 2)], 'rules': [[0, 5]],
            'deltas': [{'t0': round(S(2, 4) + 0.1, 2), 'text': '+1,300', 'color': '#ffd43b'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 104, 'key': 'D', 'sections': [[0, 'hook'], [round(start[2] - 0.06, 2), 'rise'], [round(start[5] - 0.06, 2), 'end'], [round(start[6] - 0.06, 2), 'silence'],
                                                              [round(c0, 2), 'battle'], [round(start[9] - 0.06, 2), 'end'], [round(start[11] - 0.06, 2), 'silence'], [round(start[12] - 0.06, 2), 'end']]},
              'sfx': sorted(sfx), 'voice': [[f'voice/tight-{k:02d}.wav', start[k]] for k in range(1, 13)]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), f'· spectacle at {SPEC:.1f} s ({100 * SPEC / D:.0f}%)')
for k in range(1, 13): print(f'take {k:2d} @ {start[k]:6.2f}')
