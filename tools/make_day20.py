"""Infinite Wood · Day 20 — "The Sleeping Giant", cut on the voice (8 ElevenLabs takes in episodes/day20/voice).
Numbers: 23,080 subscribers (+30), villagers 20,891 -> 20,921 (no deaths), houses 22,455 -> 22,485, Dragon King 81 -> 80, 5 rules.
Top comment: @d4vi_4r4uj0, 32 likes ("day 16 of asking"): the slumbering stone giant mistaken for a mountain (east of the walls, next to the dwarves), protector of the village for food.
The Chosen One (@sasecrete, Day 17) brings him the apple. Hidden clue: a second face, asleep, in the hollow he left behind.
Built for reach: a hook a stranger understands in 3 s, the concept at 3-8 s, under 60 s, no "DAY 20" and no lore before 10 s.
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'day20')
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
J = lambda n: json.load(open(os.path.join(ROOT, 'data', n)))
D4, D12, D13, D14, D15, D16, D17, D18, D19, D20, C20 = J('day4.json'), J('day12.json'), J('day13.json'), J('day14.json'), J('day15.json'), J('day16.json'), J('day17.json'), J('day18.json'), J('day19.json'), J('day20.json'), J('c20.json')
SUN = [1.0, 0.93, 0.80]
BASE = {'wallStone': 1, 'founderStone': 1, 'forgeStone': 1, 'kitchenStone': 1, 'campStone': 1, 'clouds': 0.5, 'cathedral': 1, 'rose': 1, 'crushN': 113, 'print3': 1,
        'built7': 900, 'built8': 600, 'lib': 1, 'glass': 1, 'tower': 1, 'scope': -0.9, 'doors': 1, 'runes': 1, 'wall2': 1, 'ballistas': 1, 'built9': 400, 'built10': 2000}
GAP = {k: 0.3 for k in range(1, 8)}; GAP.update({1: 0.2, 3: 0.35, 4: 0.5, 6: 0.4, 7: 0.9, 8: 0.0})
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
SPLIT_AT = {(1, 0): 2, (2, 4): 3, (3, 0): 4, (7, 0): 8}
for (k, i), h in sorted(SPLIT_AT.items(), reverse=True):                                   # split a spoken phrase in two at a word index (time by character share)
    a_, b_, txt = PH[k]['phrases'][i]; toks = txt.split(' '); first, second = ' '.join(toks[:h]), ' '.join(toks[h:]); mid = round(a_ + (b_ - a_) * (len(first) + 0.5) / (len(txt) + 0.5), 2)
    PH[k]['phrases'][i:i + 1] = [[a_, mid, first], [round(mid + 0.08, 2), b_, second]]
for k in range(1, NT + 1):
    P = PH[k]['phrases']
    for i, (a, b, txt) in enumerate(P):
        t0 = start[k] + a - 0.04
        nxt = start[k] + P[i + 1][0] - 0.04 if i + 1 < len(P) else (start[k + 1] - 0.04 if k < NT else D - 1.5)
        t1 = min(nxt, start[k] + b + 0.7); toks = txt.split(' '); n = len(words(txt))
        if n > 6:
            chunks = []; cur = []
            for w in toks:
                cur.append(w)
                if w.rstrip('*!').endswith((',', '.', '...', '?', '!')) and len(cur) >= 2: chunks.append(cur); cur = []
            if cur: chunks.append(cur)
            if any(len(words(' '.join(c))) > 5 for c in chunks) or len(chunks) == 1: nch = math.ceil(n / 4); per = math.ceil(len(toks) / nch); chunks = [toks[j:j + per] for j in range(0, len(toks), per)]
            tot = sum(len(' '.join(c)) for c in chunks); ta = t0
            for c in chunks:
                tx = ' '.join(c); tb = ta + (t1 - ta if c is chunks[-1] else (t1 - t0) * len(tx) / tot)
                tt = tx.split(' '); tx = ' '.join(tt[:split2(tt)]) + '\n' + ' '.join(tt[split2(tt):]) if len(tt) > 2 else tx
                caps.append({'t0': round(ta, 2), 't1': round(tb, 2), 'text': tx}); ta = tb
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

# ------------------------------------------------------------------ places for Day 20
PI = math.pi
KE = D15['king_end']; SX, SY = D20['sleep']; KX, KY = D20['kneel']; TX, TY = D20['sit']; GKU = D20['k']; CR = D20['credits']
RB = [h[:2] for h in C20['houses3'][C20['day19_count']:]]
rbx, rby = sum(p[0] for p in RB) / len(RB), sum(p[1] for p in RB) / len(RB)
near_rb = sorted(range(len(RB)), key=lambda i: math.hypot(RB[i][0] - rbx, RB[i][1] - rby))[:5]
SUNRISE = [1.0, 0.82, 0.60]; GOLDT = [1.0, 0.86, 0.68]; DUSKE = [0.98, 0.72, 0.60]; MOON = [0.60, 0.68, 0.98]
ALL = dict(BASE, built11=900, built12=300, built13=300, built14=200, built15=200, built16=80, built17=120, built18=200, built19=50, built20=30, build13=1.2, nightTint=SUN, wallDead=1, candle12=1, lant14=1,
           mine15=1, rotA15=1, rotB15=0, breach15=0, rkx15=900000, rky15=KE[1], rkdir15=1, rkstuck15=1, rkdead15=1, rknosham15=1, fog15=0, yard16=1, tame16=1, rune16=0.35, nests16=5, clean19=1,
           guild19=1, gold19=1, wall19=1, wall219=1, town19=1, founder19=1,
           gx20=SX, gy20=SY, gpose20=0, geyes20=0, gcrack20=0, gwater20=0, gmist20=0, gpool20=0, ghole20=0, gclue20=0, gwarm20=1, gtree20=1 if CR.get('tree_approved') else 0)
def CY(y, z, f=0.085): return round(y + f * 1116 / z, 1)
def one(kind, x, y, **kw): return blk(kind, 1, x, y, 1, 1, jit=0.01, **kw)
LBL = [('THE FOREST OF ICE', 0, -15500), ('THE BLACK FOREST', -11500, -10500), ('THE SWAMP', -8200, 500), ('THE FOREST OF BLOOD', 1000, 12000), ('THE CANYONS', 21300, -1500), ('THE FOREST OF STONE', 19300, 11500),
       ('THE MIRACLE FOREST', 14000, -13500), ('THE CELESTIAL FOREST', 5500, -30500), ('THE DIAMOND FOREST', 3500, 30000), ('INFINITE WOOD', 0, 0)]
def MAPLABELS(t0=0.2, step=0.12): return [lab(x, y, 0, n, size=17 if n != 'INFINITE WOOD' else 20, t0=t0 + step * k) for k, (n, x, y) in enumerate(LBL)]
def VEE(x, y0, z, n=3, face=1, k=1.5, dx=62, dy=46, aim=1, **kw):
    out = [one('griffin', x, y0, z=z, rider=1, face=face, k=k * 1.2, aim=aim, **kw)]
    for j in range(1, n + 1):
        for sd in (-1, 1): out.append(one('griffin', x - face * dx * j, y0 + sd * dy * j, z=z - 8 * j if not isinstance(z, tuple) else z, rider=3, face=face, k=k, aim=aim, flap=7.5 + 0.4 * j * sd, **kw))
    return out
# the giant's geometry (same numbers as GPOSE in day20.js)
HEAD_LIE = (SX - 26 * GKU, SY, 7); HEAD_KNEEL = (KX, KY + 3 * GKU, 35 * GKU); HEAD_SIT = (TX, TY, 29 * GKU); HEAD_STAND = (SX, SY, 45 * GKU)
CHEST_LIE = (SX - 9 * GKU, SY, 12 * GKU)
def scr(p): return (p[0], p[1] - 0.7 * p[2])                                            # screen position of a lifted world point (what the camera must aim at)
HG = (10, 20, 1); HS = (12, 1, 30)
def palm(u): return (KX + (HG[0] + (HS[0] - HG[0]) * u) * GKU, KY + (HG[1] + (HS[1] - HG[1]) * u) * GKU, (HG[2] + (HS[2] - HG[2]) * u) * GKU + 14)
PALM = D20['palm']; GATE_SE = (1655, 1655)                                                 # the south-east gate of the Second Wall (angle 45 deg, r 2340)
GIRL0 = (PALM[0] - 180, PALM[1] + 112); GIRL1 = (PALM[0] - 112, PALM[1] + 112)             # she walks in from the gate side and stops at the fingertips
WALK = [[4300, -800], [4000, 600], [3100, 1600], [KX, KY]]                                  # the last part of his walk: east of the school, over the east road, to the gate
ARCHERS = [[round(2345 * math.cos(math.radians(d)), 1), round(2345 * math.sin(math.radians(d)), 1)] for d in (38, 39.5, 41, 42.5, 47.5, 49, 50.5, 52)]
LIE = dict(nightTint=SUNRISE, gx20=SX, gy20=SY, gpose20=0, geyes20=0, gwalk20=0, ghole20=0, gpool20=0)

# ================================================================== take 1 · THIS MOUNTAIN... / JUST OPENED ITS EYES.
a1 = S(1, 1) - 0.06; op = 0.9
h = scr(HEAD_LIE)
cut(0.0, cam(h[0] + 10, h[1] + 40, 1.3, 1.5, y1=h[1] + 20, punch=op), night=0, noHud=True, set=dict(LIE, gcrack20=K((0, 0.35), (op - 0.1, 1)), geyes20=K((op - 0.05, 0), (op + 0.45, 1)), gmist20=0.6), shakes=[[op - 0.3, 2], [op, 3]])
flash(0.02, 0.25); fx(0.0, 'hush'); fx(op - 0.1, 'stone'); fx(op + 0.15, 'chime'); flash(op + 0.1, 0.35)

# ================================================================== take 2 · 23,000 STRANGERS BUILT THIS CITY. / ONE FOLLOWER... / ONE HOUSE. / AND TODAY, THE TOP COMMENT WOKE UP A GIANT.
a = start[2] - 0.06; b = S(2, 3) - 0.06
cut(a, cam(0, -300, 0.2, 0.24, punch=0.05), night=0, set=dict(LIE, nightTint=GOLDT),
    labels=[lab(RB[i][0], RB[i][1], 16, 'YOUR NAME', size=16, t0=1.6 + 0.14 * k) for k, i in enumerate(near_rb)])
cards.append({'type': 'stats', 't0': round(start[2], 2), 't1': round(b - 0.1, 2), 'y': 300, 'head': 'FOLLOWERS', 'count': 23080, 'roll': 1.4,
              'line1': '20,921 VILLAGERS', 'line2': '22,485 HOUSES', 'pill': '1 FOLLOWER = 1 HOUSE'})
fx(start[2], 'pops'); fx(start[2] + 0.9, 'chime'); fx(start[2] + 1.6, 'pop')
# the mountain by the dwarves' range, trembling, the cracks starting to glow
cut(b, cam(SX + 560, SY + 260, 0.21, 0.24, x1=SX + 440, punch=0.3), night=0, shakes=[[0.9, 3], [1.9, 4]], set=dict(LIE, gcrack20=g(b + 0.6, start[3] + 0.5, 0, 0.55), gmist20=0.5))
fx(b, 'riser'); fx(b + 0.9, 'stone'); fx(b + 1.9, 'stone')
cards.append({'type': 'mlc', 't0': round(b + 0.1, 2), 't1': round(start[3] - 0.1, 2), 'y': 300, 'text': 'THE SLEEPING GIANT'}); fx(b + 0.1, 'pop')

# ================================================================== take 3 · EAST OF THE WALLS, RIGHT NEXT TO THE DWARVES... / A MOUNTAIN THAT NOBODY EVER CLIMBED. / THIS MORNING, / THE CRACKS BEGAN TO GLOW. / AND THE MOUNTAIN... / STOOD UP.
a = start[3] - 0.06; b = S(3, 2) - 0.06; c = S(3, 4) - 0.06; up0, up1 = c + 0.1, S(3, 5) + 0.75
gl0, gl1 = S(3, 3) - 0.1, S(3, 3) + 0.7; ey = S(3, 3) + 0.95
# a slow travelling from the city's east wall to the mountain and the dwarves' range behind it
b2 = S(3, 1) - 0.06
cut(a, cam(14000, CY(-800, 0.24), 0.24, 0.26, x1=SX + 300, y1=CY(SY - 100, 0.26)), night=0, set=dict(LIE, gcrack20=0.55, gmist20=0.5), shakes=[[1.2, 2]])
fx(a + 0.2, 'wind'); fx(a + 1.2, 'stone')
cut(b2, cam(SX - 150, CY(SY - 200, 0.34), 0.34, 0.38, x1=SX - 300, punch=0.1), night=0, set=dict(LIE, gcrack20=0.55, gmist20=0.5), shakes=[[0.7, 3]])
fx(b2 + 0.7, 'stone')
# the cracks glow on his chest, then the eyes open on "GLOW"
ch = scr(CHEST_LIE)
cut(b, cam(ch[0] - 40, ch[1] - 20, 0.75, 0.85, x1=ch[0] - 180, punch=ey - b + 0.1), night=0, shakes=[[gl0 - b, 4], [gl1 - b, 5], [ey - b, 4]], set=dict(LIE, gcrack20=g(gl0, gl1, 0.55, 1), geyes20=K((ey - 0.05, 0), (ey + 0.35, 1)), gmist20=0.7))
fx(b, 'hush'); fx(gl0, 'riser'); fx(gl1, 'zap'); fx(ey, 'chime'); flash(ey, 0.3)
# AND THE MOUNTAIN... STOOD UP: he rises in one go, water pouring off him, dust and mist
cut(c, cam(SX, CY(SY - 300, 0.36), 0.36, 0.45, y1=CY(SY - 520, 0.45), punch=up0 - c), night=0, shake=6,
    set=dict(LIE, gcrack20=1, geyes20=1, gpose20=g(up0, up1, 0, 2), ghole20=g(up0 + 0.5, up1, 0, 1), gwater20=g(up0 + 0.3, up1, 0, 1), gmist20=g(up0, up1, 0.7, 1), gpool20=g(up1 - 0.3, up1 + 0.3, 0, 1)),
    labels=[lab(SX, SY - 0.7 * 54 * GKU, 0, CR['giant'], sub='THE SLEEPING GIANT', size=16, t0=round(up1 - c, 2))])
fx(up0 - 0.1, 'riser'); fx(up0, 'boom'); fx(up0 + 0.1, 'stone'); fx(up0 + 0.8, 'stone'); fx(up0 + 1.3, 'smash'); fx(up1 - 0.2, 'pour'); fx(up1 + 0.3, 'pop'); flash(up0, 0.3); flash(up1, 0.3)

# ================================================================== take 4 · EVERY ARCHER AIMED. / EVERY GRIFFIN TOOK OFF. / AND HE KNELT... / AT OUR GATE.
a = start[4] - 0.06; b = S(4, 1) - 0.06; c = S(4, 2) - 0.06; kn = S(4, 3) - 0.1
w0, w1 = a, c - 0.1
STEPS = [w0 + 0.5 + k * ((w1 - w0 - 0.5) / 4) for k in range(5)]
dw = c - 0.1 - a
WK = dict(nightTint=SUNRISE, gcrack20=1, geyes20=1, gpose20=2, ghole20=1, gpool20=1, gwater20=0.7, gmist20=0.5, gwalk20=g(w0, w1, 0, 8 * PI),
          gx20=K((w0, WALK[0][0]), (w0 + (w1 - w0) * 0.38, WALK[1][0], 'linear'), (w0 + (w1 - w0) * 0.76, WALK[2][0], 'linear'), (w1, WALK[3][0], 'linear')),
          gy20=K((w0, WALK[0][1]), (w0 + (w1 - w0) * 0.38, WALK[1][1], 'linear'), (w0 + (w1 - w0) * 0.76, WALK[2][1], 'linear'), (w1, WALK[3][1], 'linear')))
# the giant walks down on the city, the archers on the south-east wall aim at him; the camera rides with him
cut(a, [[0, WALK[0][0] + 60, WALK[0][1] - 520, 0.3], [round(dw * 0.38, 2), WALK[1][0] + 60, WALK[1][1] - 520, 0.3], [round(dw * 0.76, 2), WALK[2][0] + 60, WALK[2][1] - 520, 0.3], [round(dw, 2), WALK[3][0] + 60, WALK[3][1] - 520, 0.3], [round(c - a, 2), WALK[3][0] + 60, WALK[3][1] - 520, 0.3]], night=0, shakes=[[s_ - a, 6] for s_ in STEPS[:3]],
    set=WK, crowds=[pts('marcher', ARCHERS, face=1, aim=1, z=58)])
fx(STEPS[0], 'stone'); fx(STEPS[1], 'stone'); fx(STEPS[2], 'stone')
cl = b - 0.52                                                                                                 # the hidden clue: a second face asleep in the hollow he left behind
# (hollow clue shot removed at the producer's request)
# the griffins take off from the south-east gate
cut(b, cam(GATE_SE[0] + 170, GATE_SE[1] + 130, 1.1, 0.95, y1=GATE_SE[1] + 50), night=0, set=WK,
    crowds=[one('griffin', GATE_SE[0] + 190, GATE_SE[1] + 170, z=g(b, c, 0, 240), rider=1, face=1, k=1.8, flap=10), one('griffin', GATE_SE[0] + 50, GATE_SE[1] + 210, z=g(b + 0.2, c, 0, 200), rider=3, face=1, k=1.5, flap=10), one('griffin', GATE_SE[0] + 300, GATE_SE[1] + 220, z=g(b + 0.35, c, 0, 180), rider=3, face=-1, k=1.5, flap=10),
            pts('marcher', ARCHERS, face=1, aim=1, z=58)])
fx(b + 0.5, 'horn')
# AND HE KNELT... AT OUR GATE
cut(c, cam(KX - 80, CY(KY - 380, 0.42), 0.42, 0.44, punch=kn - c), night=0, shakes=[[kn - c, 9]], set=dict(nightTint=SUNRISE, gcrack20=1, geyes20=1, gx20=KX, gy20=KY, gwalk20=0, gpose20=g(c, kn, 2, 3), ghole20=1, gpool20=1, gwater20=0.6, gmist20=0.5),
    crowds=VEE(KX - 700, KY + 60, 230, n=2, face=1, aim=1) + [pts('marcher', ARCHERS, face=1, aim=1, z=58)])
fx(kn, 'boom'); flash(kn, 0.35)

# ================================================================== take 5 · HE WASN'T HERE TO FIGHT. / HE WAS HUNGRY.
a = start[5] - 0.06; b = S(5, 1) - 0.06
hk = scr(HEAD_KNEEL)
KN = dict(nightTint=SUNRISE, gcrack20=1, gx20=KX, gy20=KY, gpose20=3, geyes20=1, ghole20=1, gpool20=1, gwater20=0.5, gmist20=0.4)
cut(a, cam(hk[0] - 10, hk[1] + 18, 1.15, 1.3, punch=b - a + 0.1), night=0, set=dict(KN, geyes20=K((a, 1), (a + 0.6, 1), (a + 0.85, 0.25), (a + 1.1, 1))))
fx(a, 'hush'); fx(b, 'growl'); fx(b + 0.1, 'creak')

# ================================================================== take 6 · ONE GIRL WALKED UP... / WITH AN APPLE. / SO WE MADE A DEAL. / WE FEED HIM. / HE PROTECTS US.
a = start[6] - 0.06; b = S(6, 2) - 0.06; c = S(6, 4) - 0.06; hd0 = start[6] + 0.1; hd1 = S(6, 1) + 0.3
cut(a, cam(PALM[0] - 110, CY(PALM[1] + 60, 2.4), 2.4, 2.7, x1=PALM[0] - 70), night=0, set=dict(KN, ghand20=g(hd0, hd1, 0, 1)),
    crowds=[one('girl', GIRL0[0], GIRL0[1], face=1, apple=1, keys=[[0, {'x': GIRL0[0], 'moving': 1, 'reach': 0}], [round(hd1 - 0.4 - a, 2), {'x': GIRL1[0], 'moving': 1, 'reach': 0}, 'linear'], [round(hd1 - 0.3 - a, 2), {'x': GIRL1[0], 'moving': 0, 'reach': 0}], [round(hd1 + 0.4 - a, 2), {'x': GIRL1[0], 'moving': 0, 'reach': 1}, 'linear']]),
            one('merchant', GIRL0[0] - 60, GIRL0[1] + 40, hero=3, face=1, k=1.3)])
fx(a, 'steps'); fx(hd0, 'stone'); fx(hd1 - 0.1, 'hush'); fx(hd1, 'chime')
# the carts and the folk come out of the south-east gate with food, THE CHOSEN ONE
GIN = (1420, 1420); GOUT = (1840, 1840)
cut(b, cam(1900, 1700, 1.3, 1.4, x1=2100, y1=1800), night=0, set=dict(KN, nightTint=GOLDT, ghand20=1),
    crowds=[col('cart', 6, [list(GIN), list(GATE_SE), list(GOUT), [2300, 2010], [2440, 2060]], 0.25, 0.92, c - b + 0.5, width=1, spacing=40, dir=1, rot=0.78), col('folk', 14, [[GIN[0] + 24, GIN[1] - 24], [GATE_SE[0] + 24, GATE_SE[1] - 24], [GOUT[0] + 24, GOUT[1] - 24], [2300, 1975], [2470, 2030]], 0.2, 0.95, c - b + 0.5, width=2, spacing=22, face=1),
            one('girl', GIRL1[0], GIRL1[1], face=1, apple=0, reach=0)],
    labels=[lab(GIRL1[0], GIRL1[1], 0, '@sasecrete', sub='THE CHOSEN ONE', size=13, t0=0.1)])
fx(b, 'hooves'); fx(b + 0.3, 'bells'); fx(b + 1.0, 'cheers')
lf0, lf1 = c, c + 1.6
P0, P1 = palm(0), palm(1)
cut(c, [[0, P0[0], P0[1] - 0.7 * P0[2] - 30, 1.1], [round(lf1 - c, 2), P1[0], P1[1] - 0.7 * P1[2] - 30, 1.0], [round(start[7] - c, 2), P1[0], P1[1] - 0.7 * P1[2] - 30, 0.9]], night=0, set=dict(KN, nightTint=GOLDT, ghand20=1, glift20=g(lf0, lf1, 0, 1)),
    crowds=[one('girl', P0[0], P0[1], z=P0[2], face=1, keys=[[0, {'x': P0[0], 'y': P0[1], 'z': P0[2]}], [round(lf1 - c, 2), {'x': P1[0], 'y': P1[1], 'z': P1[2]}, 'linear']])],
    labels=[lab(P1[0] - 40, P1[1] - 0.7 * P1[2] - 70, 0, CR['giant'], sub='PROTECTOR OF THE VILLAGE', size=15, t0=1.3)])
fx(c, 'riser'); fx(c + 0.3, 'stone'); fx(lf1, 'chime'); fx(lf1 + 0.1, 'cheers')

# ================================================================== take 7 · TONIGHT, FOR THE FIRST TIME IN 20 DAYS... / NOBODY IS ON WATCH. / HE SAT AGAINST OUR WALL... / AND LOOKED NORTH. / HE KNOWS WHAT'S COMING.
NIGHT = dict(nightTint=MOON, gcrack20=0.6, gx20=TX, gy20=TY, gpose20=4, geyes20=1, ghand20=0, glift20=0, ghole20=1, gpool20=1, gwater20=0.35, gmist20=0.45)
a = start[7] - 0.06; b = S(7, 2) - 0.06; c = S(7, 4) - 0.06
cut(a, cam(1800, CY(700, 0.27), 0.27, 0.3, x1=1900, y1=CY(850, 0.3)), night=0.72, set=NIGHT)
fx(a, 'wind'); fx(a + 1.2, 'bell'); fx(a + 2.4, 'hush')
hs = scr(HEAD_SIT)
cut(b, cam(TX, TY - 0.7 * 14 * GKU, 0.5, 0.56, y1=TY - 0.7 * 17 * GKU), night=0.72, set=NIGHT)
fx(b, 'stone')
cut(c, cam(hs[0] + 10, hs[1] + 20, 1.15, 1.3, punch=0.2), night=0.72, set=dict(NIGHT, glook20=g(c + 0.1, c + 1.0, 0, 1)))
fx(c, 'riser'); fx(c + 0.5, 'stone'); fx(c + 1.0, 'thunder'); SPEC = kn

# ================================================================== take 8 · 20,921 OF US. / 80 DAYS LEFT. / FOLLOW... AND GET YOUR HOUSE!
a = start[8] - 0.06
cut(a, cam(300, -600, 0.13, 0.11), night=0.35, set=dict(NIGHT, nightTint=DUSKE))
fx(start[8], 'whoosh')
a = S(8, 1) - 0.06
cut(a, cam(4500, -200, 0.02, 0.0124), night=0, set=dict(NIGHT), labels=MAPLABELS(0.15, 0.05))
TICK = S(8, 1) + 0.25; fx(TICK, 'tick')
a = S(8, 2) - 0.06
cut(a, cam(rbx, rby, 2.2, 2.6), night=0.3, set=dict(NIGHT, nightTint=DUSKE), labels=[lab(RB[i][0], RB[i][1], 16, 'YOUR NAME', size=16, t0=0.2 + 0.12 * k) for k, i in enumerate(near_rb)])
fx(S(8, 2), 'pops')
e0 = round(VOICE_END + 0.1, 2)
cut(e0, cam(TX, TY - 0.7 * 14 * GKU + 60, 0.42, 0.46), night=0.72, noHud=True, set=dict(NIGHT, glook20=0))
cards.append({'type': 'endcard', 't0': e0, 't1': D + 0.5, 'y': 330, 'text': 'DAY 20', 'pill': 'FOLLOW · GET YOUR HOUSE'})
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
    if isinstance(c, list): keys = [k[:4] + (['linear'] if i else []) for i, k in enumerate(c)]
    elif c['punch'] is None: keys = [[0, c['x'], c['y'], c['z0']], [d, c['x1'], c['y1'], c['z1']]]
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
    'name': 'Infinite Wood · Day 20 · The Sleeping Giant', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3,
    'data': {'close': '../data/c20.json', 'day4': '../data/day4.json', 'day5': '../data/day5.json', 'day6': '../data/day6.json', 'day7': '../data/day7.json', 'day8': '../data/day8.json', 'day9': '../data/day9.json',
             'day10': '../data/day10.json', 'day11': '../data/day11.json', 'day12': '../data/day12.json', 'day13': '../data/day13.json', 'day14': '../data/day14.json', 'day15': '../data/day15.json', 'day16': '../data/day16.json', 'day17': '../data/day17.json', 'day18': '../data/day18.json', 'day19': '../data/day19.json', 'day20': '../data/day20.json'},
    'set': ALL,
    'hud': {'from': round(start[2] - 0.06, 2), 'to': round(e0 - 0.02, 2), 'day': 20,
            'clock': holds([[start[2], '6:20 AM'], [start[3], '6:40 AM'], [start[4], '7:30 AM'], [start[5], '8:00 AM'], [start[6], '8:10 AM'], [start[7], '10:00 PM'], [start[8], '11:00 PM']]) + [[round(S(8, 2), 2), '11:59 PM']],
            'villagers': [[0, 20891], [start[2] + 0.3, 20891], [E(2, 1), 20921]], 'houses': [[0, 22455], [start[2] + 0.3, 22455], [E(2, 1), 22485]],
            'dragon': [[0, 81], [TICK, 81], [TICK + 0.1, 80]], 'dragonPulse': [round(TICK + 0.1, 2)], 'rules': [[0, 5]],
            'deltas': [{'t0': round(start[2] + 0.4, 2), 'text': '+30', 'color': '#ffd43b'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 104, 'key': 'D', 'sections': [[0, 'rise'], [round(start[2] - 0.06, 2), 'build'], [round(start[3] - 0.06, 2), 'rise'], [round(start[4] - 0.06, 2), 'battle'], [round(start[5] - 0.06, 2), 'calm'],
                                                              [round(start[7] - 0.06, 2), 'sad'], [round(start[8] - 0.06, 2), 'end']]},
              'sfx': sorted([s_ for s_ in sfx if s_[1]]), 'voice': [[f'voice/tight-{k:02d}.wav', start[k]] for k in range(1, NT + 1)]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), f'· spectacle at {SPEC:.1f} s', '· takes', {k: start[k] for k in start})
