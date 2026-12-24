"""Infinite Wood · Day 8 — "The library / the hall of the dragon", cut on the voice (12 ElevenLabs takes in episodes/day8/voice).
Numbers: 19,800 subscribers (+600), villagers 18,391 -> 18,991, houses 18,605 -> 19,205, no deaths, Dragon King 93 -> 92, 5 rules.
Top comment: @nicolboyblue, 145 likes. Assistants: @macmitchell1234, @shreyanshu_2013. Captain @nora_mascaro, vice-captain @shanti.ry22, rider @miandvegas.
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'recap8')
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
D7 = json.load(open(os.path.join(ROOT, 'data', 'day7.json')))
ROAD = D7['road']; BR = D7['bridge']; DOOR = D7['doors']; CL = D7['cliff']; MT = D7['mountain']
BX = BR['x']; DX = DOOR['x']
DAWN = [0.95, 0.70, 0.62]; GOLD = [1.0, 0.70, 0.46]; WARM = [1.0, 0.88, 0.74]; DUSK = [0.85, 0.55, 0.50]
BASE = {'wallStone': 1, 'founderStone': 1, 'forgeStone': 1, 'kitchenStone': 1, 'campStone': 1, 'clouds': 0.5, 'cathedral': 1, 'rose': 1, 'crushN': 113, 'print3': 1}
PRE = dict(BASE, built7=0)
BUILT = dict(BASE, built7=900)
CITY = dict(BUILT, doors=0, runes=0, sway=0.4)

GAP = {1: 0.15, 2: 0.25, 3: 0.25, 4: 0.25, 5: 0.25, 6: 0.25, 7: 0.25, 8: 0.0}
start, t = {}, 0.15
for k in range(1, 9):
    start[k] = round(t, 3); t += PH[k]['dur'] + GAP[k]
VOICE_END = start[8] + PH[8]['dur']; D = round(VOICE_END + 1.5, 2)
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
for k in range(1, 9):
    P = PH[k]['phrases']
    for i, (a, b, txt) in enumerate(P):
        t0 = start[k] + a - 0.04
        nxt = start[k] + P[i + 1][0] - 0.04 if i + 1 < len(P) else (start[k + 1] - 0.04 if k < 8 else D - 1.5)
        t1 = min(nxt, start[k] + b + 0.7); toks = txt.split(' '); n = len(words(txt))
        if n > 6:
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
def pts(kind, P, **kw):
    c = {'kind': kind, 'shape': 'points', 'pts': P, 'n': len(P)}; c.update(kw); return c
def plen(path):
    return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(path, path[1:]))
def pfor(x, path=ROAD):
    L = plen(path); s = 0
    for a, b in zip(path, path[1:]):
        d = math.hypot(b[0] - a[0], b[1] - a[1])
        if (a[0] - x) * (b[0] - x) <= 0 and a[0] != b[0]: return round((s + d * (x - a[0]) / (b[0] - a[0])) / L, 4)
        s += d
    return 1.0
def pat(path, u):
    L = plen(path) * u; s = 0
    for a, b in zip(path, path[1:]):
        d = math.hypot(b[0] - a[0], b[1] - a[1])
        if s + d >= L: v = (L - s) / d; return [a[0] + (b[0] - a[0]) * v, a[1] + (b[1] - a[1]) * v]
        s += d
    return path[-1]
RL = plen(ROAD)
# ================================================================== RECAP · 8 days, built on the audience analysis (17-analyse-audience.md):
# bright moving image at 0 s, a sentence for strangers, the counter before 8 s, one beat per day, no big "DAY N", a 3 s end.
D8 = json.load(open(os.path.join(ROOT, 'data', 'day8.json'))); D6 = json.load(open(os.path.join(ROOT, 'data', 'day6.json'))); D4 = json.load(open(os.path.join(ROOT, 'data', 'day4.json')))
C8 = json.load(open(os.path.join(ROOT, 'data', 'c8.json')))
LB = D8['library']; HA = D8['hall']; HX = HA['x']; TW = LB['tower']
LCX, LCY = (LB['A'][0] + LB['B'][0] + LB['C'][0]) / 3, (LB['A'][1] + LB['B'][1] + LB['C'][1]) / 3
CAT = D6['cathedral']; CX, CY = CAT['x'], CAT['y']; FAC = CY + CAT['len'] / 2
MEM = D4['memorial']['center']; HILL = [-330, 2600]
R = C8['wall']['r']; DX = DOOR['x']
H8 = C8['houses3'][C8['day7_count']:]
SUN = [1.0, 0.93, 0.80]; GOLD = [1.0, 0.74, 0.52]; DUSK = [0.85, 0.55, 0.50]
ALL = dict(BASE, built7=900, built8=600, lib=1, glass=1, tower=1, scope=-0.9, doors=1, runes=1, sway=0.4, cut_west=0, cut_east=0)
PRE2 = dict(BASE, wallStone=0, founderStone=0, forgeStone=0, kitchenStone=0, campStone=0, built4=0, built5=0, built6=0, built7=0, built8=0,
            cathedral=0, crushN=0, print3=0, lib=-1, bar_west=0, bar_east=0)
HALLS = dict(ALL, fresco=1, skullGlow=0, bookGlow=0.8, bookOn=1, runes8=1, torches=1, nightTint=[0.78, 0.52, 0.36])
def chap(k, t0, t1, txt):
    cards.append({'type': 'label', 't0': round(t0, 2), 't1': round(t1, 2), 'y': 170, 'text': txt, 'bg': 'rgba(14,14,16,0.88)', 'border': '#ffd43b'})
SOLO = dict(solo=True, campfire=1)
GOB_RING = pts('goblin', [[round(math.cos(a) * 66, 1), round(math.sin(a) * 56 + 10, 1)] for a in [i * 0.52 + 0.2 for i in range(12)]])

# ================================================================== take 1 · 8 DAYS AGO... THIS WAS ONE HOUSE. / NOW LOOK!
cut(0.0, cam(0, 4, 4.6, 3.2), night=0, set=dict(SOLO, nightTint=SUN), fx=[{'type': 'birds', 't0': 0.0, 'dur': 3.0, 'x0': -160, 'y0': 140, 'x1': 160, 'y1': -160, 'h': 90, 'n': 6, 's': 3}])
fx(0.0, 'impact'); fx(0.05, 'whoosh')
now = S(1, 1) - 0.06
cut(now, cam(0, 120, 1.2, 0.17), night=0, set=dict(ALL, clouds=0.6), wide=True,
    fx=[{'type': 'birds', 't0': 0.0, 'dur': 3.0, 'x0': -900, 'y0': 600, 'x1': 600, 'y1': -500, 'h': 260, 'n': 9, 's': 4}])
fx(now, 'boom'); fx(now, 'riser'); flash(now, 0.8)

# ================================================================== take 2 · 19,800 OF YOU! / EVERY FOLLOWER... GETS A HOUSE. WITH THEIR NAME ON IT. / AND THE TOP COMMENT... DECIDES WHAT WE BUILD.
cut(start[2] - 0.06, cam(0, 160, 0.17, 0.21), night=0, set=dict(ALL, clouds=0.6))
cards.append({'type': 'stats', 't0': round(start[2], 2), 't1': round(S(2, 1) + 0.6, 2), 'y': 300, 'head': 'FOLLOWERS', 'count': 19800, 'roll': 1.8,
              'line1': '18,991 VILLAGERS', 'line2': '19,205 HOUSES', 'pill': '1 FOLLOWER = 1 HOUSE'})
fx(start[2], 'pops'); fx(start[2] + 0.8, 'pops'); fx(start[2] + 1.6, 'chime')
hx, hy = H8[300][0], H8[300][1]
cut(S(2, 1) - 0.06, cam(hx + 10, hy - 30, 1.5, 1.8), night=0, set=dict(ALL, built8=g(S(2, 1), E(2, 2) + 0.4, 300, 600)))
fx(S(2, 1), 'pops'); fx(S(2, 2), 'pops')
NAMES = [H8[i] for i in (380, 382, 384, 386, 388, 390)]
cut(S(2, 3) - 0.06, cam(NAMES[2][0], NAMES[2][1], 2.6, 2.9), night=0, set=ALL, labels=[lab(h[0], h[1], 16, 'YOUR NAME', size=17, t0=0.1 + 0.12 * i) for i, h in enumerate(NAMES)])
fx(S(2, 3) + 0.1, 'pop'); fx(S(2, 3) + 0.4, 'pop'); fx(S(2, 3) + 0.7, 'pop')
cut(S(2, 4) - 0.06, cam(LCX, LCY + 10, 1.2, 1.3), night=0, set=dict(ALL, lib=0, glass=0, tower=0))
cards.append({'type': 'mlc', 't0': round(S(2, 4) + 0.1, 2), 't1': round(S(2, 5) + 0.4, 2), 'y': 300, 'text': 'A LIBRARY'}); fx(S(2, 4) + 0.1, 'pop')
b0 = S(2, 5) - 0.06
cut(b0, cam(LCX, LCY + 30, 1.25, 1.05, punch=0.06), night=0, shake=3, set=dict(ALL, lib=g(b0, b0 + 1.0, 0, 1), glass=g(b0 + 0.9, b0 + 1.5, 0, 1), tower=g(b0 + 0.5, b0 + 1.4, 0, 1), scope=g(b0 + 1.4, start[3], -2.2, -0.9)),
    fx=[{'type': 'dust', 't0': 0.0, 'dur': 1.6, 'x0': LCX, 'y0': LCY, 'r': 120}])
fx(b0, 'impact'); fx(b0 + 0.2, 'stone'); fx(b0 + 1.2, 'chime')

# ================================================================== take 3 · DAY 1. ONE CABIN. RED EYES IN THE DARK. / DAY 2... 2,975 OF YOU... ARRIVED BY BOAT! / THAT NIGHT... GOBLINS BURNED 595 HOUSES.
chap(1, start[3] - 0.05, S(3, 3) - 0.1, 'DAY 1')
cut(start[3] - 0.06, cam(0, 10, 3.6, 4.2), night=0.15, set=dict(SOLO, nightTint=GOLD)); fx(start[3], 'whoosh')
cut(S(3, 2) - 0.06, cam(0, 20, 2.6, 2.3), night=0.78, set=dict(SOLO, eyes=g(S(3, 2), S(3, 2) + 0.6, 0, 1))); fx(S(3, 2), 'growl_low'); fx(S(3, 2), 'hush')
d2 = S(3, 3) - 0.06; d2m = d2 + (E(3, 3) - d2) * 0.45
chap(2, d2, start[4] - 0.1, 'DAY 2')
# the boats are moored on the river; people step onto the west bank at three landings and walk into the streets (never along the water)
LAND = [[[291, -59], [262, -60], [236, -60], [200, -58], [150, -52], [90, -40], [30, -20]],
        [[287, -207], [258, -206], [232, -205], [195, -190], [150, -160], [100, -120], [50, -80]],
        [[246, -351], [228, -350], [214, -350], [180, -320], [140, -280], [100, -230], [60, -180]]]
def landing(p0, p1, d, n=40):
    return [col('villager', n, P_, p0, p1, d, width=3, spacing=7) for P_ in LAND]
cut(d2, cam(200, -200, 1.15, 1.3, x1=180), night=0, set=dict(PRE2, nightTint=SUN), crowds=landing(0.05, 0.55, d2m - d2 + 0.3))
fx(d2, 'crowd'); fx(d2 + 0.3, 'creak')
cut(d2m, cam(190, -70, 2.4, 2.7, x1=170), night=0, set=dict(PRE2, nightTint=SUN), crowds=landing(0.45, 0.95, S(3, 4) - d2m, 60))
fx(d2m, 'cheers')
SOUTHG = blk('goblin', 60, 90, 600, 260, 120, torch=True, fewTorches=True, moving=True, keys=[[0, {'y': 660}], [3.0, {'y': 590}, 'linear']])
cut(S(3, 4) - 0.06, cam(90, 470, 1.1, 1.25), night=0.72, set=dict(PRE2, ruins=True), crowds=[SOUTHG]); fx(S(3, 4), 'growl')
cut(S(3, 5) - 0.06, cam(90, 560, 1.7, 1.45, punch=0.06), night=0.66, shake=4, set=dict(PRE2, ruins=True), crowds=[SOUTHG],
    fx=[{'type': 'fire', 't0': 0, 'dur': 4, 'x0': 60 + 70 * (k % 4), 'y0': 520 + 30 * (k // 4), 'r': 70, 'a': 1} for k in range(12)] + [{'type': 'dust', 't0': 0.2, 'dur': 2.4, 'x0': 90, 'y0': 560, 'r': 140}])
fx(S(3, 5), 'boom'); fx(S(3, 5) + 0.1, 'smash'); flash(S(3, 5), 0.3)

# ================================================================== take 4 · DAY 3? A WALL. 8 GATES. 32 TOWERS. / DAY 4... WE HUNTED THEM! / 214 OF US... DIDN'T COME BACK.
chap(3, start[4] - 0.05, S(4, 4) - 0.1, 'DAY 3')
W3 = dict(ALL, wallStone=0)
cut(start[4] - 0.06, cam(0, -R + 40, 1.6, 1.9), night=0.1, set=dict(W3, nightTint=GOLD)); fx(start[4], 'whoosh')
cut(S(4, 1) - 0.06, cam(0, -R, 2.6, 2.3, punch=0.05), night=0.1, shake=3, set=dict(W3, nightTint=GOLD)); fx(S(4, 1), 'impact'); fx(S(4, 1) + 0.05, 'hammer')
cut(S(4, 2) - 0.06, cam(R * 0.707, R * 0.707, 1.4, 1.6), night=0.12, set=dict(W3, nightTint=GOLD)); fx(S(4, 2), 'stone')
cut(S(4, 3) - 0.06, cam(0, 60, 0.22, 0.19), night=0.2, set=dict(W3, nightTint=GOLD)); fx(S(4, 3), 'boom')
chap(4, S(4, 4) - 0.05, start[5] - 0.1, 'DAY 4')
ARMY = [{'kind': 'mage', 'shape': 'arc', 'n': 100, 'cx': HILL[0], 'cy': HILL[1], 'r': 270, 'a0': 3.55, 'a1': 5.87, 'rows': 2, 'gap': 12, 'squash': 0.9},
        {'kind': 'knight', 'shape': 'arc', 'n': 300, 'cx': HILL[0], 'cy': HILL[1], 'r': 190, 'a0': 3.75, 'a1': 5.67, 'rows': 5, 'gap': 9, 'keys': [[0, {'r': 230}], [2.0, {'r': 150}, 'linear']]},
        {'kind': 'goblin', 'shape': 'block', 'n': 80, 'x': HILL[0], 'y': HILL[1], 'w': 170, 'h': 50, 'torch': True, 'fewTorches': True}]
cut(S(4, 4) - 0.06, cam(HILL[0], HILL[1] + 20, 0.9, 1.0), night=0.35, set=ALL, crowds=ARMY); fx(S(4, 4), 'march')
hu = S(4, 5) - 0.06
cut(hu, cam(HILL[0], HILL[1] + 10, 1.5, 1.7, punch=0.05), night=0.38, shake=6, spectacle=True, set=ALL, crowds=ARMY,
    fx=[{'type': 'volley', 'count': 14, 'every': 0.13, 'dur': 0.45, 't0': 0.1, 'from': [HILL[0], HILL[1] - 270], 'to': list(HILL)}, {'type': 'burst', 'x0': HILL[0], 'y0': HILL[1], 't0': 0.6, 'dur': 0.7}])
fx(hu, 'clash'); fx(hu + 0.1, 'zap'); fx(hu + 0.4, 'zap'); flash(hu + 0.05, 0.4)
cut(S(4, 6) - 0.06, cam(MEM[0], MEM[1], 3.0, 3.4), night=0.78, set=dict(ALL, windows=0.3)); fx(S(4, 6), 'hush')

# ================================================================== take 5 · DAY 5. TWO BARS... AND A PARTY. AND A SPY CLIMBED IN. / DAY 6. A CATHEDRAL! THEN... TROLLS. NOBODY DIED.
BW, BE = [-470, 905], [480, 885]
chap(5, start[5] - 0.05, S(5, 4) - 0.1, 'DAY 5')
cut(start[5] - 0.06, cam(0, 900, 0.75, 0.85), night=0.62, set=dict(ALL, windows=1, cut_west=0, cut_east=0)); fx(start[5], 'whoosh')
pa = S(5, 2) - 0.06
cut(pa, cam(BW[0], BW[1] + 4, 3.4, 3.8, punch=0.08), night=0.62, set=dict(ALL, windows=1, cut_west=1, cheers=[round(pa + 0.15, 2)])); fx(pa + 0.1, 'clink'); fx(pa + 0.15, 'cheers'); flash(pa + 0.1, 0.25)
A = 0.2; ex, ey = math.cos(A) * R, math.sin(A) * R
SPY = lambda u: {'a': A, 'u': u, 'eyes': True}
sp = S(5, 3) - 0.06
cut(sp, cam(ex + 10, ey, 3.2, 3.5), night=0.8, set=dict(ALL, windows=0.25, spy=g(sp, S(5, 4) - 0.1, SPY(0.25), SPY(0.78)))); fx(sp, 'hush'); fx(sp + 0.4, 'growl_low')
chap(6, S(5, 4) - 0.05, start[6] - 0.1, 'DAY 6')
ca = S(5, 4) - 0.06
cut(ca, cam(CX, CY + 20, 1.1, 1.25), night=0, set=dict(ALL, cathedral=g(ca, S(5, 6) - 0.1, 0.05, 1.0), nightTint=SUN), fx=[{'type': 'dust', 't0': 0, 'dur': 2.0, 'x0': CX, 'y0': CY, 'r': 140}])
fx(ca, 'stone'); fx(S(5, 5), 'impact'); fx(S(5, 5) + 0.1, 'bells')
SHIELDS = {'kind': 'knight', 'shape': 'arc', 'n': 140, 'cx': -1248, 'cy': 0, 'r': 34, 'a0': 2.55, 'a1': 3.73, 'rows': 4, 'gap': 8}
TROLLS = blk('troll', 3, -1440, 0, 60, 150, keys=[[0, {'x': -1470}], [2.0, {'x': -1380}, 'linear']], moving=True, smash=True)
GOBW = blk('goblin', 60, -1430, 0, 70, 200, torch=True, fewTorches=True, moving=True)
tr = S(5, 6) - 0.06
cut(tr, cam(-1360, 0, 1.4, 1.6, punch=0.06), night=0.62, shake=7, set=dict(ALL, windows=1), crowds=[SHIELDS, TROLLS, GOBW],
    fx=[{'type': 'lightning', 't0': S(5, 7) - tr, 'dur': 1.2, 'count': 4, 'every': 0.25, 'x0': -1400, 'y0': 0, 'spread': 60}])
fx(S(5, 7), 'roar'); fx(S(5, 7) + 0.05, 'thunder'); flash(S(5, 7), 0.5)
cut(S(5, 8) - 0.06, cam(CX, FAC + 36, 2.6, 2.9), night=0.6, set=dict(ALL, windows=1, bells=[round(S(5, 8), 2)]),
    crowds=[blk('wounded', 40, CX, FAC + 40, 110, 40, keys=[[0, {'glow': 0}], [1.0, {'glow': 1}]], moving=False)], fx=[{'type': 'heal', 't0': 0.0, 'dur': 2.0, 'x0': CX, 'y0': FAC + 40, 'r': 110, 'n': 40}])
fx(S(5, 8), 'chime')

# ================================================================== take 6 · DAY 7. 200 OF US LEFT... FOR THE MOUNTAINS. WE FOUND A CITY OF DWARVES. / DAY 8. A LIBRARY... AND AN OLD BOOK ABOUT THE DRAGON.
chap(7, start[6] - 0.05, S(6, 3) - 0.1, 'DAY 7')
def cara(xh, dx, d):
    h0, h1 = pfor(xh), pfor(xh + dx); o = lambda w: w / RL
    return [col('rider', 1, ROAD, h0, h1, d, width=1, face='fwd'), col('knight', 12, ROAD, h0 - o(22), h1 - o(22), d, width=2, spacing=9),
            col('banner', 1, ROAD, h0 - o(80), h1 - o(80), d, width=1), col('cart', 6, ROAD, h0 - o(100), h1 - o(100), d, width=1, spacing=30, face='fwd', dir=1),
            col('villager', 120, ROAD, h0 - o(290), h1 - o(290), d, width=3, spacing=8)]
c1 = S(6, 1) - 0.06
cut(start[6] - 0.06, cam(5900, -60, 0.9, 1.0, x1=6000), night=0.08, set=dict(ALL, nightTint=SUN), crowds=cara(6000, 60, c1 - start[6] + 0.06)); fx(start[6], 'hooves')
cut(c1, cam(DX, -500, 0.2, 0.28), night=0.2, set=dict(ALL, nightTint=GOLD)); fx(c1, 'horn'); fx(c1 + 0.1, 'whoosh')
dw = S(6, 2) - 0.06
cut(dw, cam(DX, 0, 2.4, 1.6), night=0.6, shakes=[[0.1, 4]], set=dict(ALL, nightTint=DUSK, doors=g(dw, dw + 1.3, 0, 1, 'inOut'), runes=g(dw, dw + 1.3, 0, 1)),
    crowds=[col('dwarf', 40, [[DX, -6], [DX, 40]], 0.0, 0.9, 1.8, width=4, spacing=7), blk('xbow', 60, DX, 2, 500, 2, z=92, aim=1, moving=False)])
fx(dw, 'door'); fx(dw + 1.2, 'boom'); fx(dw + 1.25, 'horn'); flash(dw + 1.2, 0.5)
chap(8, S(6, 3) - 0.05, start[7] - 0.1, 'DAY 8')
cut(S(6, 3) - 0.06, cam(LCX, LCY + 20, 1.2, 1.45), night=0.7, set=dict(ALL, windows=0.6)); fx(S(6, 3), 'chime')
bk = S(6, 5) - 0.06
cut(bk, cam(HA['lectern'][0], HA['lectern'][1] + 4, 4.6, 5.2), night=0.72, set=dict(HALLS, bookGlow=1.2), crowds=[pts('king', [[HA['lectern'][0] + 18, HA['lectern'][1] + 6]])])
fx(bk, 'chime'); fx(bk + 0.6, 'growl_low')

# ================================================================== take 7 · ON THE LAST PAGE... A FOREST. A ROUND WALL. US. / THE DRAGON COMES ON DAY 100. / 92 DAYS LEFT.
cut(start[7] - 0.06, cam(LCX, LCY - 20, 1.6, 1.8), night=0.72, set=dict(ALL, windows=0.6))
cards.append({'type': 'book', 't0': round(start[7] + 0.05, 2), 't1': round(E(7, 3) + 0.6, 2), 'y': 430, 'flipEnd': round(start[7] + 0.7, 2), 'treesAt': round(S(7, 1) - 0.1, 2),
              'wallAt': round(S(7, 2) - 0.1, 2), 'usAt': round(S(7, 3) - 0.05, 2), 'dragonAt': round(S(7, 3) + 0.3, 2)})
fx(start[7] + 0.05, 'whoosh'); fx(S(7, 1), 'pour'); fx(S(7, 2), 'creak'); fx(S(7, 3), 'impact'); flash(S(7, 3), 0.25)
sk = S(7, 4) - 0.06
cut(sk, cam(HA['skull'][0], HA['skull'][1] - 20, 2.4, 3.4), night=0.76, shake=4, set=dict(HALLS, skullGlow=g(sk + 0.3, sk + 0.9, 0, 1))); fx(sk + 0.3, 'growl'); fx(sk + 0.3, 'boom'); flash(sk + 0.35, 0.3)
cut(S(7, 5) - 0.06, cam(0, 150, 0.2, 0.22), night=0.7, set=dict(ALL, windows=0.45))
cards.append({'type': 'pill', 't0': round(S(7, 5), 2), 't1': round(start[8] - 0.05, 2), 'y': 300, 'sub': 'THE DRAGON KING ARRIVES ON DAY 100', 'text': '92 DAYS LEFT', 'color': '#ff5a4e'})
fx(S(7, 5) + 0.3, 'tick')

# ================================================================== take 8 · FOLLOW... AND GET YOUR HOUSE. YOUR NAME COULD BE NEXT!  (3-4 s, then the end card)
cut(start[8] - 0.06, cam(NAMES[2][0], NAMES[2][1], 1.3, 2.4), night=0, set=dict(ALL, clouds=0.5), labels=[lab(h[0], h[1], 16, 'YOUR NAME', size=17, t0=0.1 + 0.1 * i) for i, h in enumerate(NAMES)])
fx(start[8], 'pops'); fx(start[8] + 0.5, 'pop')
cut(round(VOICE_END + 0.1, 2), cam(0, 150, 0.19, 0.2), night=0, set=dict(ALL, clouds=0.5))
cards.append({'type': 'endcard', 't0': round(VOICE_END + 0.1, 2), 't1': D + 0.5, 'y': 330, 'text': '8 DAYS', 'pill': 'FOLLOW · GET YOUR HOUSE'})
fx(VOICE_END + 0.1, 'impact'); fx(round(D - 0.03, 2), 'cut')
for k in range(2, 8): fx(start[k] - 0.06, 'whoosh')
SPEC = hu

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
            _, a0, a1, v0, v1, e = v
            if a0 < t0 and a1 > a0 and isinstance(v0, (int, float)): v0 = v0 + (v1 - v0) * min(1.0, (t0 - a0) / (a1 - a0)); a0 = t0
            st[k_] = [[round(max(0, a0 - t0), 3), v0], [round(max(0.01, a1 - t0), 3), v1, e]]
    nv = kw.get('night')
    if isinstance(nv, tuple) and nv[0] == 'ramp':
        _, a0, a1, v0, v1, e = nv
        if a0 < t0 and a1 > a0: v0 = v0 + (v1 - v0) * min(1.0, (t0 - a0) / (a1 - a0)); a0 = t0
        kw['night'] = [[round(max(0, a0 - t0), 3), v0], [round(max(0.01, a1 - t0), 3), v1, e]]
    s['set'] = st; s.update(kw); shots.append(s)
SPEC = ([s['t0'] for s in shots if s.get('spectacle')] or [SPEC])[0]

ep = {
    'name': 'Infinite Wood · 8 days in 60 seconds', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3,
    'data': {'close': '../data/c8.json', 'day4': '../data/day4.json', 'day5': '../data/day5.json', 'day6': '../data/day6.json', 'day7': '../data/day7.json', 'day8': '../data/day8.json'}, 'set': dict(ALL),
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 112, 'key': 'D', 'sections': [[0, 'hook'], [round(start[2] - 0.06, 2), 'rise'], [round(start[3] + 1.5, 2), 'build'], [round(S(4, 4) - 0.06, 2), 'battle'],
                                                              [round(S(4, 6) - 0.06, 2), 'sad'], [round(start[5] - 0.06, 2), 'tavern'], [round(S(5, 4) - 0.06, 2), 'battle'], [round(start[6] - 0.06, 2), 'rise'],
                                                              [round(start[7] - 0.06, 2), 'silence'], [round(start[8] - 0.06, 2), 'end']]},
              'sfx': sorted(sfx), 'voice': [[f'voice/tight-{k:02d}.wav', start[k]] for k in range(1, 9)]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), f'· spectacle at {SPEC:.1f} s ({100 * SPEC / D:.0f}%)')
for k in range(1, 9): print(f'take {k:2d} @ {start[k]:6.2f}')
