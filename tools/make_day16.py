"""Infinite Wood · Day 16 — "The Beast Tamers", cut on the voice (13 ElevenLabs takes in episodes/day16/voice).
Numbers: 22,680 subscribers (+80), villagers 20,441 -> 20,521 (no deaths), houses 22,005 -> 22,085, Dragon King 85 -> 84, 5 rules.
Top comment: @dikiek_, 85 likes: "Couldn't we tame animals and use them as aids during combat, so that you fight alongside them?"
Credits agreed by the producer: @dikiek_ tames the white wolves and founds the guild; @lmoffat2025 rides the griffin and commands the archers from the sky;
@jeetsthere is his second; @elioftheland wakes the golem. A stag of light heals. The last rat nests are cleaned out of the west; the trail of the shaman
leads to the edge of the Black Forest, where bigger beasts are waiting.
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'day16')
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
J = lambda n: json.load(open(os.path.join(ROOT, 'data', n)))
D4, D12, D13, D14, D15, D16, C16 = J('day4.json'), J('day12.json'), J('day13.json'), J('day14.json'), J('day15.json'), J('day16.json'), J('c16.json')
SUN = [1.0, 0.93, 0.80]
BASE = {'wallStone': 1, 'founderStone': 1, 'forgeStone': 1, 'kitchenStone': 1, 'campStone': 1, 'clouds': 0.5, 'cathedral': 1, 'rose': 1, 'crushN': 113, 'print3': 1,
        'built7': 900, 'built8': 600, 'lib': 1, 'glass': 1, 'tower': 1, 'scope': -0.9, 'doors': 1, 'runes': 1, 'wall2': 1, 'ballistas': 1, 'built9': 400, 'built10': 2000}
GAP = {k: 0.3 for k in range(1, 13)}; GAP.update({1: 0.15, 9: 0.35, 11: 0.35, 12: 1.0, 13: 0.0})
NT = 13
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
SPLIT_AT = {(1, 3): 4, (4, 0): 5, (6, 4): 5}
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

# ------------------------------------------------------------------ places for Day 16
PI = math.pi
G1 = D15['gate1']; G2 = D15['gate2']; KE = D15['king_end']; MEM = D4['memorial']['center']
PL = D16['places']; W = PL['wolves']; GR = PL['griffin']; GO = PL['golem']; SG = PL['stag']; ED = PL['edge']; BE = PL['beast']; Y = D16['yard']; NESTS = D16['nests']; TRAIL = D16['trail']; RH = D16['rock']['h']
RB = [h[:2] for h in C16['houses3'][C16['day15_count']:]]
rbx, rby = sum(p[0] for p in RB[8:32]) / 24, sum(p[1] for p in RB[8:32]) / 24
near_rb = sorted(range(len(RB)), key=lambda i: math.hypot(RB[i][0] - rbx, RB[i][1] - rby))[:5]
GOLDT = [1.0, 0.82, 0.62]; DUSKE = [0.98, 0.72, 0.60]; MOON = [0.60, 0.70, 0.98]; VIOLET = [0.74, 0.60, 0.98]; GREY = [0.86, 0.92, 0.84]; SNOWT = [0.56, 0.69, 0.94]; NI = 0.42
ALL = dict(BASE, built11=900, built12=300, built13=300, built14=200, built15=200, built16=100, build13=1.2, nightTint=SUN, wallDead=1, candle12=1, lant14=1,
           mine15=1, rotA15=1, rotB15=1, breach15=1, rkx15=KE[0], rky15=KE[1], rkdir15=1, rkstuck15=1, rkdead15=1, rknosham15=1, fog15=0.25, yard16=0, tame16=0, rune16=0.35)
def CY(y, z, f=0.085): return round(y + f * 1116 / z, 1)                               # camera y that puts world y above the captions
def one(kind, x, y, **kw): return blk(kind, 1, x, y, 1, 1, jit=0.01, **kw)
def rel(a, *keys): return [[round(max(0, t_ - a), 2), v] + ([] if i == 0 else ['linear']) for i, (t_, v) in enumerate(keys)]
LBL = [('THE FOREST OF ICE', 0, -15500), ('THE BLACK FOREST', -11500, -10500), ('THE SWAMP', -8200, 500), ('THE FOREST OF BLOOD', 1000, 12000), ('THE CANYONS', 21300, -1500), ('THE FOREST OF STONE', 19300, 11500),
       ('THE MIRACLE FOREST', 14000, -13500), ('THE CELESTIAL FOREST', 5500, -30500), ('THE DIAMOND FOREST', 3500, 30000), ('INFINITE WOOD', 0, 0)]
def MAPLABELS(t0=0.2, step=0.12): return [lab(x, y, 0, n, size=17 if n != 'INFINITE WOOD' else 20, t0=t0 + step * k) for k, (n, x, y) in enumerate(LBL)]
DRB = dict(drag12=1, dk12=2.0, dx12=0, drot12=PI / 2)
YARD = dict(yard16=1, tame16=1)
HK, HZ = 1.9, 250                                                                      # the griffin of the commander: size, height of flight
gy = GR[1] + 14
def GRIF(x, z, rider=1, face=1, k=HK, **kw): return one('griffin', x, kw.pop('y', gy), z=z, rider=rider, face=face, k=k, **kw)
def VEE(x, y0, z, n=4, face=1, lead=1, k=1.5, dx=70, dy=52, **kw):                    # a flight of griffins in a V; x may be a ramp
    out = [one('griffin', x, y0, z=z, rider=lead, face=face, k=k * 1.2, **kw)] if lead else []
    for j in range(1, n + 1):
        for sd in (-1, 1):
            xx = ('ramp', x[1], x[2], x[3] - face * dx * j, x[4] - face * dx * j, x[5]) if isinstance(x, tuple) else x - face * dx * j
            out.append(one('griffin', xx, y0 + sd * dy * j, z=z - 8 * j, rider=3, face=face, k=k, flap=7.5 + 0.4 * j * sd, **kw))
    return out

# ================================================================== take 1 · A GRIFFIN... / WITH A RIDER ON ITS BACK! / TODAY... / WE TAME THE BEASTS OF THE FOREST. / AND WE TAKE THEM TO WAR!
a1 = S(1, 2) - 0.06; hx0, hx1 = GR[0] + 20, GR[0] + 330; tcross = a1 * (GR[0] + 128 - hx0) / (hx1 - hx0)
cut(0.0, cam(hx0 + 10, CY(gy - 0.7 * HZ, 4.2, 0.04), 4.2, 4.6, x1=hx1 + 10, punch=S(1, 1) - 0.05), night=0, noHud=True, drift=1.5, push=0.0,
    crowds=[GRIF(g(0, a1, hx0, hx1), HZ, sz=g(tcross - 0.04, tcross + 0.04, RH, 0), flap=8.5)])
flash(0.02, 0.45); fx(0.0, 'whoosh'); fx(0.05, 'horn'); fx(0.5, 'wind'); fx(S(1, 1), 'impact')
PACK = [[W[0] + 40 + 30 * (k % 4) + 9 * (k // 4), W[1] + 6 + 15 * (k // 4) + 5 * (k % 2)] for k in range(8)]
a = a1
cut(a, cam(W[0] - 60, CY(W[1] + 14, 4.2), 4.2, 4.6, x1=W[0] + 40), night=NI, noHud=True, drift=2, set=dict(tame16=1, nightTint=SNOWT),
    crowds=[blk('wolf', 9, g(a, S(1, 3), W[0] - 70, W[0] + 30), W[1] + 16, 104, 40, moving=True, face=1, k=1.15)])
fx(a, 'whoosh'); fx(a + 0.1, 'growl')
a = S(1, 3) - 0.06; m = (S(1, 3) + S(1, 4)) / 2
cut(a, cam(GO[0] + 8, CY(GO[1] - 26, 3.9), 3.9, 4.3, punch=0.5), night=0, noHud=True, drift=2, shakes=[[0.45, 4]], set=dict(rune16=g(a, a + 0.5, 0.3, 1)),
    crowds=[one('golem', GO[0], GO[1] + 6, k=1.5, face=1, wake=g(a - 0.2, a + 0.55, 0.25, 1)), one('tamer', GO[0] + 52, GO[1] + 22, hero=4, face=-1)])
fx(a, 'stone'); fx(a + 0.45, 'boom')
cut(m, cam(SG[0] + 34, CY(SG[1] - 16, 4.4), 4.4, 4.9), night=0, noHud=True, drift=2, crowds=[one('stag', SG[0] + 30, SG[1] - 4, k=1.4, face=1), one('tamer', SG[0] + 78, SG[1] + 4, face=-1, hand=1, kneel=1)])
fx(m, 'chime')
# ... TO WAR: the ruins of the west, the pack, the golem, the griffins, fire from the sky
WARSET = dict(fog15=0.3, nightTint=GOLDT)
def WAR(a, b, x0=-1900, x1=-2140):
    return [col('wolf', 40, [[G1[0] - 30, 30], [-1700, 90], [-2300, 120]], 0.25, 0.75, b - a, width=4, spacing=24, face=1, tame=1, k=0.95),
            col('rat', 46, [[-1700, 96], [-2330, 30], [-2700, 60]], 0.3, 0.9, b - a, width=5, spacing=11, face=1)] + VEE(g(a, b, x0, x1), -150, 170, n=2, face=-1, aim=1, k=1.7)
a = S(1, 4) - 0.06
cut(a, cam(-1930, 20, 1.1, 1.25, x1=-2020), night=0.05, noHud=True, shakes=[[0.75, 5], [1.45, 6]],
    set=dict(WARSET, nests16=K((a, 0), (a + 0.62, 0), (a + 0.9, 1), (a + 1.3, 1), (a + 1.6, 2.2)), volley15=g(a + 0.2, start[2], 0, 1.25), arw15={'arc': [-1750, -200, 260, PI * 0.7, PI * 1.3, 190], 'to': [NESTS[4][0], NESTS[4][1], 12], 'n': 46, 'kind': 'fire', 'spread': 200}),
    crowds=WAR(a, start[2]) + [one('golem', NESTS[1][0] - 96, NESTS[1][1] + 10, k=1.7, face=1, keys=rel(a, (a, {'smash': 0.3}), (a + 0.55, {'smash': 1}), (a + 0.75, {'smash': 2}), (a + 1.25, {'smash': 3}), (a + 1.45, {'smash': 4})))])
fx(a, 'horn'); fx(a + 0.1, 'growl'); fx(a + 0.3, 'fire'); fx(a + 0.75, 'smash'); fx(a + 1.45, 'boom'); flash(a + 1.45, 0.4)

# ================================================================== take 2 · EVERY FOLLOWER GETS A HOUSE. / 80 NEW ONES TODAY! / AND THE TOP COMMENT DECIDES WHAT HAPPENS.
cut(start[2] - 0.06, cam(rbx, rby, 2.3, 2.7, punch=0.05), night=0, set=dict(built16=g(start[2] + 0.2, E(2, 1), 0, 80)),
    labels=[lab(RB[i][0], RB[i][1], 16, 'YOUR NAME', size=16, t0=1.0 + 0.14 * k) for k, i in enumerate(near_rb)])
cards.append({'type': 'stats', 't0': round(start[2], 2), 't1': round(E(2, 1) + 0.3, 2), 'y': 300, 'head': 'FOLLOWERS', 'count': 22680, 'roll': 1.4,
              'line1': '20,521 VILLAGERS', 'line2': '22,085 HOUSES', 'pill': '1 FOLLOWER = 1 HOUSE'})
fx(start[2], 'pops'); fx(start[2] + 0.9, 'chime'); fx(start[2] + 1.5, 'pops'); fx(start[2] + 2.2, 'pop')
a = S(2, 2) - 0.06
cut(a, cam(W[0], W[1] - 60, 0.62, 0.8), night=NI, set=dict(nightTint=SNOWT), crowds=[pts('wolf', [[W[0] - 30 + 34 * k, W[1] - 40 + 22 * (k % 3)] for k in range(7)], face=-1, howl=1, k=1.0)])
cards.append({'type': 'mlc', 't0': round(S(2, 2) + 0.1, 2), 't1': round(start[3] - 0.1, 2), 'y': 300, 'text': 'BEAST TAMERS'}); fx(S(2, 2) + 0.1, 'pop')

# ================================================================== take 3 · 85 LIKES. / "COULDN'T WE TAME ANIMALS... / USE THEM IN COMBAT... / AND FIGHT ALONGSIDE THEM?" / YES. / WE CAN.
a = start[3] - 0.06; b = S(3, 4) - 0.06
cut(a, cam(GR[0] + 20, GR[1] - 120, 0.95, 1.15), night=0,
    crowds=[one('griffin', GR[0] + 44, gy, z=RH, perch=1, face=1, k=HK), one('griffin', g(a, b, GR[0] - 330, GR[0] + 250), GR[1] + 210, z=120, face=1, k=1.5), one('griffin', g(a, b, GR[0] + 300, GR[0] - 200), GR[1] - 250, z=260, face=-1, k=1.5)])
cards.append({'type': 'comment', 't0': round(start[3], 2), 't1': round(E(3, 3) + 0.25, 2), 'y': 330, 'user': 'dikiek_', 'likes': 85,
              'text': "Couldn't we tame animals and use them as aids during combat, so that you fight alongside them?",
              'typeAt': round(S(3, 1), 2), 'typing': round(E(3, 3) - 0.3 - S(3, 1), 2)})
fx(S(3, 0), 'pop'); fx(S(3, 1), 'creak')
TX, TYY = W[0] - 46, W[1] + 22                                                         # the tamer and the alpha in the clearing of the wolves
cut(b, cam(TX + 22, CY(TYY - 6, 6.2), 6.2, 6.8), night=NI, drift=1, set=dict(nightTint=SNOWT),
    crowds=[one('tamer', TX, TYY, hero=1, hand=1, face=1), one('wolf', g(b, S(3, 5), TX + 40, TX + 27), TYY, face=-1, k=1.2, bow=g(b + 0.3, S(3, 5), 0, 0.6))])
fx(S(3, 4), 'chime')
a = S(3, 5) - 0.06
cut(a, cam(GR[0] + 60, CY(gy - 0.7 * (RH + 30), 3.0, 0.05), 3.0, 3.5, punch=0.12), night=0, drift=1.5,
    crowds=[GRIF(GR[0] + 44, g(a, start[4], RH + 16, RH + 44), sz=RH, rider=0, flap=10)])
fx(a, 'whoosh'); fx(a + 0.1, 'impact'); flash(a + 0.1, 0.35)

# ================================================================== take 4 · THE LAST TIME WE TRIED TO TAME A BEAST... / 350 SOLDIERS NEVER CAME HOME. / SO THIS TIME... / WE START SMALLER.
a = start[4] - 0.06; FB = a + 1.25
cut(a, cam(0, -5560, 0.85, 1.05, punch=0.05), night=0, shake=5, set=dict(DRB, dy12=-5660, dwing12=1, dneck12=K((a, 0.4), (FB - 0.3, 1.0)), djaw12=K((a, 0), (FB - 0.2, 1)), dfire12=K((FB - 0.15, 0), (FB, 1)), dfireL12=320))
fx(a + 0.1, 'dragon'); fx(FB, 'fire')
a = S(4, 1) - 0.06
cut(a, cam(MEM[0], MEM[1] - 14, 2.8, 3.4), night=0.6, set=dict(nightTint=MOON, candle12=1))
fx(a, 'bell'); fx(a + 0.2, 'hush')
a = S(4, 2) - 0.06
cut(a, cam(W[0] - 10, W[1] - 70, 0.9, 1.25), night=NI, set=dict(nightTint=SNOWT), crowds=[pts('wolf', [[W[0] - 30 + 34 * k, W[1] - 40 + 22 * (k % 3)] for k in range(7)], face=-1, sit=1, k=1.0)])
fx(a, 'wind')
a = S(4, 3) - 0.06
cut(a, cam(W[0] + 8, CY(W[1] + 14, 6.4), 6.4, 7.2), night=NI, drift=1, set=dict(nightTint=SNOWT), crowds=[one('wolf', W[0] + 10, W[1] + 20, sit=1, face=-1, k=1.3, breath=1), one('wolf', W[0] + 46, W[1] + 6, sit=1, face=-1, k=0.7), one('wolf', W[0] - 30, W[1] + 34, face=1, k=0.6, moving=True)])
fx(a, 'pop')

# ================================================================== take 5 · IN THE FOREST OF ICE... / THE WHITE WOLVES. / NO CHAINS. / NO WHIPS. / JUST AN OPEN HAND... / AND PATIENCE.
a = start[5] - 0.06
cut(a, cam(W[0] + 600, W[1] - 1400, 0.1, 0.17, x1=W[0], y1=W[1] - 300), night=NI, set=dict(nightTint=SNOWT), labels=[lab(W[0], W[1] - 900, 0, 'THE FOREST OF ICE', size=18, t0=0.2)])
fx(a, 'wind')
a = S(5, 1) - 0.06
DEN = [[W[0] - 150 + 36 * k + 8 * (k % 2), W[1] - 30 + 18 * (k % 3)] for k in range(9)]
cut(a, cam(W[0] - 30, W[1] - 50, 1.9, 2.3), night=NI, set=dict(nightTint=SNOWT), crowds=[pts('wolf', DEN, face=-1, howl=1, k=1.0, breath=1)])
fx(a, 'growl')
RING = [[TX + 62 + 26 * math.cos(q), TYY + 4 + 44 * math.sin(q)] for q in (-1.25, -0.75, -0.25, 0.3, 0.8, 1.25)]
a = S(5, 2) - 0.06; b = S(5, 4) - 0.06
cut(a, cam(TX + 26, CY(TYY - 4, 3.3), 3.3, 3.7), night=NI, drift=2, set=dict(nightTint=SNOWT),
    crowds=[one('tamer', g(a, b - 0.5, TX - 70, TX), TYY, hero=1, face=1, moving=True), one('wolf', TX + 48, TYY, face=-1, k=1.2, growl=1), pts('wolf', RING, face=-1, growl=1, k=1.0)])
fx(S(5, 2) - 0.2, 'growl')
c = S(5, 5) - 0.06
cut(b, cam(TX + 20, CY(TYY - 6, 5.6), 5.6, 6.2), night=NI, drift=1, set=dict(nightTint=SNOWT),
    crowds=[one('tamer', TX, TYY, hero=1, face=1, hand=g(b, b + 0.7, 0, 1)), one('wolf', g(b + 0.5, c, TX + 48, TX + 27), TYY, face=-1, k=1.2, growl=g(b + 0.3, c - 0.2, 1, 0)), pts('wolf', RING[2:4], face=-1, growl=g(b + 0.5, c, 1, 0.2), k=1.0)],
    labels=[lab(TX, TYY - 15, 0, '@dikiek_', sub='FIRST BEAST TAMER', size=15, t0=0.25)])
fx(b + 0.2, 'hush')
cut(c, cam(TX + 30, CY(TYY - 6, 3.7), 3.7, 4.0, punch=0.45), night=NI, drift=1.5, set=dict(nightTint=SNOWT, tame16=g(c + 0.35, c + 0.75, 0, 1)),
    crowds=[one('tamer', TX, TYY, hero=1, face=1, hand=1), one('wolf', TX + 27, TYY, face=-1, k=1.2, bow=g(c, c + 0.45, 0, 1)), pts('wolf', RING, face=-1, sit=1, k=1.0)],
    labels=[lab(TX, TYY - 16, 0, '@dikiek_', sub='FIRST BEAST TAMER', size=15, t0=0.0)])
fx(c + 0.4, 'chime'); fx(c + 0.45, 'pop')

# ================================================================== take 6 · IN THE CANYONS... / A GRIFFIN. / HE JUMPED ON ITS BACK... / AND IT FLEW! / NOW HE COMMANDS THE ARCHERS... FROM THE SKY. / HIS SECOND... / RIGHT BEHIND HIM.
a = start[6] - 0.06
cut(a, cam(GR[0] + 900, GR[1] + 1500, 0.09, 0.16, x1=GR[0], y1=GR[1] + 100), night=0, labels=[lab(GR[0], GR[1] - 900, 0, 'THE CANYONS', size=18, t0=0.15)])
fx(a, 'wind')
a = S(6, 1) - 0.06; PX = GR[0] + 44
cut(a, cam(PX - 6, CY(gy - 0.7 * RH - 14, 2.5, 0.04), 2.5, 3.1, punch=0.3), night=0, drift=2,
    crowds=[one('griffin', PX, gy, z=RH, perch=1, face=1, k=HK, keys=rel(a, (a, {'n': 1}), (a + 0.3, {'n': 1}), (a + 0.31, {'n': 0}))),
            one('griffin', PX, gy, z=RH + 12, sz=RH, face=1, k=HK, flap=6, keys=rel(a, (a, {'n': 0}), (a + 0.3, {'n': 0}), (a + 0.31, {'n': 1})))])
fx(a + 0.3, 'impact'); fx(a + 0.35, 'horn')
a = S(6, 2) - 0.06; j0 = a + 0.75; b = S(6, 3) - 0.06
cut(a, cam(PX - 30, CY(gy - 0.7 * RH - 8, 4.0, 0.05), 4.0, 4.3), night=0, drift=1.5, set=dict(egg16=K((a + 0.35, 0), (a + 0.9, 1))),
    crowds=[one('griffin', PX, gy, z=RH, perch=1, face=1, k=HK, keys=rel(a, (a, {'n': 1}), (j0 + 0.2, {'n': 1}), (j0 + 0.21, {'n': 0}))),
            one('griffin', PX, gy, z=RH, perch=1, face=1, k=HK, rider=1, aim=0, keys=rel(a, (a, {'n': 0}), (j0 + 0.2, {'n': 0}), (j0 + 0.21, {'n': 1}))),
            one('tamer', PX - 70, gy + 1, hero=2, face=1, moving=True, keys=rel(a, (a, {'x': PX - 78, 'z': RH, 'n': 1}), (j0, {'x': PX - 22, 'z': RH, 'n': 1}), (j0 + 0.1, {'x': PX - 10, 'z': RH + 16, 'n': 1}), (j0 + 0.2, {'x': PX - 3, 'z': RH + 12, 'n': 1}), (j0 + 0.21, {'x': PX - 3, 'z': RH + 12, 'n': 0})))])
fx(a, 'steps'); fx(j0, 'whoosh')
c = S(6, 4) - 0.06
cut(b, cam(PX + 10, CY(gy - 0.7 * (RH + 10), 2.9, 0.05), 2.9, 2.5, x1=PX + 150, y1=CY(gy - 0.7 * 330, 2.5, 0.05)), night=0, drift=1.5, shake=5,
    crowds=[GRIF(g(b, c, PX, PX + 150), g(b, c, RH + 6, 340), sz=g(b + 0.5, b + 0.6, RH, 0), aim=0, flap=11)])
flash(b + 0.05, 0.4); fx(b, 'whoosh'); fx(b + 0.1, 'riser'); fx(b + 0.2, 'cheers')
d = S(6, 5) - 0.06; fx0, fx1, fy = GR[0] + 420, GR[0] + 1040, GR[1] + 140
cut(c, cam(fx0 - 80, CY(fy - 0.7 * 220, 1.7, 0.04), 1.7, 1.55, x1=fx1 - 80), night=0, crowds=VEE(g(c, d, fx0, fx1), fy, 220, n=4, aim=1, dx=58, dy=42),
    labels=[dict(lab(fx0, fy - 0.7 * 220 - 34, 0, '@lmoffat2025', sub='COMMANDS THE ARCHERS', size=15, t0=0.5), x1=fx1)])
fx(c, 'horn'); fx(c + 0.3, 'wind'); fx(c + 1.4, 'arrows')
sx0, sx1 = fx1 - 150, fx1 + 130
cut(d, cam(sx0 + 20, CY(fy + 52 - 0.7 * 212, 3.3, 0.05), 3.3, 3.6, x1=sx1 + 20), night=0, drift=1.5,
    crowds=[one('griffin', g(d, start[7], sx0, sx1), fy + 52, z=212, rider=2, face=1, k=1.8, aim=1), one('griffin', g(d, start[7], sx0 + 84, sx1 + 84), fy, z=220, rider=1, face=1, k=1.8)],
    labels=[dict(lab(sx0, fy + 52 - 0.7 * 212 - 30, 0, '@jeetsthere', sub='SECOND IN COMMAND', size=15, t0=0.25), x1=sx1)])
fx(d, 'whoosh'); fx(d + 0.3, 'pop')

# ================================================================== take 7 · IN THE FOREST OF STONE... / SOMETHING OLDER. / A GOLEM. / IT WOKE UP... / AND FOLLOWED HIM HOME.
GX, GY = GO[0], GO[1] + 6; MX, MY = GO[0] + 60, GO[1] + 24
a = start[7] - 0.06
cut(a, cam(GO[0] - 700, GO[1] - 1300, 0.1, 0.17, x1=GO[0], y1=GO[1] - 200), night=0, labels=[lab(GO[0], GO[1] - 900, 0, 'THE FOREST OF STONE', size=18, t0=0.15)])
fx(a, 'wind')
a = S(7, 1) - 0.06
cut(a, cam(GO[0], GO[1] - 20, 1.5, 1.9), night=0, set=dict(rune16=g(a, S(7, 2), 0.1, 0.5)), crowds=[one('golem', GX, GY, k=1.5, face=1, wake=0), one('tamer', g(a, S(7, 2), MX + 80, MX), MY, hero=4, face=-1, moving=True)])
fx(a, 'hush'); fx(a + 0.2, 'steps')
a = S(7, 2) - 0.06; b = S(7, 3) - 0.06
cut(a, cam(GX + 8, CY(GY - 26, 3.2), 3.2, 3.5), night=0, drift=1.5, shakes=[[0.2, 3], [b - a - 0.25, 6]], set=dict(rune16=g(a, b - 0.2, 0.5, 1)),
    crowds=[one('golem', GX, GY, k=1.5, face=1, wake=g(a + 0.1, b - 0.15, 0, 1), tame=0), one('tamer', MX, MY, hero=4, face=-1)])
fx(a, 'stone'); fx(a + 0.4, 'creak'); fx(b - 0.25, 'boom'); flash(b - 0.22, 0.45)
c = S(7, 4) - 0.06
cut(b, cam(GX + 16, CY(GY - 28, 2.9), 2.9, 3.3, punch=0.55), night=0, drift=1.5, set=dict(rune16=1),
    crowds=[one('golem', GX, GY, k=1.5, face=1, tame=g(b + 0.45, b + 0.6, 0, 1)), one('tamer', MX, MY, hero=4, face=-1, hand=g(b + 0.1, b + 0.45, 0, 1))],
    labels=[lab(MX + 4, MY - 22, 0, '@elioftheland', sub='MASTER OF THE GOLEM', size=15, t0=0.1)])
fx(b + 0.5, 'chime'); fx(b + 0.55, 'pop')
wx0, wx1 = GO[0] + 30, GO[0] - 110
cut(c, cam(wx0 - 30, CY(GO[1] + 14, 2.3), 2.3, 2.5, x1=wx1 - 30), night=0, shakes=[[0.3, 2], [0.85, 2], [1.4, 2]], set=dict(rune16=0.8),
    crowds=[one('golem', g(c, start[8], wx0, wx1), GO[1] + 30, k=1.5, face=-1, moving=True), one('tamer', g(c, start[8], wx0 - 58, wx1 - 58), GO[1] + 46, hero=4, face=-1, moving=True)],
    labels=[dict(lab(wx0 - 58, GO[1] + 24, 0, '@elioftheland', sub='MASTER OF THE GOLEM', size=15, t0=0.0), x1=wx1 - 58)])
fx(c + 0.3, 'stone'); fx(c + 0.85, 'stone'); fx(c + 1.4, 'stone')

# ================================================================== take 8 · AND IN THE MIRACLE FOREST... / A STAG OF LIGHT. / IT HEALS WHOEVER WALKS BESIDE IT.
a = start[8] - 0.06
cut(a, cam(SG[0] - 800, SG[1] + 1300, 0.1, 0.17, x1=SG[0], y1=SG[1] + 150), night=0, labels=[lab(SG[0], SG[1] - 800, 0, 'THE MIRACLE FOREST', size=18, t0=0.15)])
fx(a, 'chime')
a = S(8, 1) - 0.06; STX, STY = SG[0] + 30, SG[1] - 4
cut(a, cam(STX + 6, CY(STY - 14, 4.4), 4.4, 5.0, punch=0.35), night=0.3, drift=1.5, set=dict(nightTint=[0.70, 0.90, 0.78]), crowds=[one('stag', STX, STY, k=1.5, face=1), one('tamer', STX + 54, STY + 8, face=-1, hand=1, kneel=1)])
fx(a + 0.3, 'chime'); fx(a + 0.35, 'riser')
a = S(8, 2) - 0.06; hx_0, hx_1 = SG[0] - 20, SG[0] + 120
SOLD = [[-34, 16], [-52, 4], [-70, 18], [-90, 6], [-110, 16], [-28, -10], [-64, -12]]
cut(a, cam(hx_0 - 30, CY(SG[1] + 86, 2.5), 2.5, 2.8, x1=hx_1 - 30), night=0.3, drift=2, set=dict(nightTint=[0.70, 0.90, 0.78]),
    crowds=[one('stag', g(a, start[9], hx_0, hx_1), SG[1] + 96, k=1.5, face=1, moving=True, heal=1)] +
           [one(['spearman', 'knight', 'royal'][j % 3], g(a, start[9], hx_0 + dx_, hx_1 + dx_), SG[1] + 96 + dy_, moving=True) for j, (dx_, dy_) in enumerate(SOLD)])
fx(a, 'chime'); fx(a + 0.6, 'riser'); fx(a + 1.2, 'chime')

# ================================================================== take 9 · A NEW GUILD IS BORN. / THE BEAST TAMERS!
a = start[9] - 0.06; b = S(9, 1) - 0.06
cut(a, cam(Y['x'], Y['y'] - 40, 0.74, 0.84), night=0, set=dict(yard16=g(a + 0.1, b - 0.1, 0, 1)))
fx(a, 'hammer'); fx(a + 0.5, 'pops'); fx(a + 1.0, 'hammer'); fx(a + 1.3, 'pops')
YC = [pts('wolf', [[Y['x'] - 150 + 26 * k, Y['y'] + 150 + (k % 2) * 14] for k in range(12)], face=1, sit=1, k=1.0), one('griffin', Y['x'] + 214, Y['y'] - 18, z=96, perch=1, face=-1, k=1.6, rider=0),
      one('golem', Y['x'] + 196, Y['y'] + 96, face=-1, k=1.5), one('stag', Y['x'] - 150, Y['y'] + 118, face=1, k=1.4), pts('tamer', [[Y['x'] - 44 + 22 * k, Y['y'] + 78 + (k % 2) * 14] for k in range(5)], hand=1),
      one('tamer', Y['x'] - 2, Y['y'] + 96, hero=1, hand=1, face=1), one('tamer', Y['x'] + 150, Y['y'] + 124, hero=4, face=1), one('tamer', Y['x'] + 178, Y['y'] + 8, hero=2, face=-1)]
cut(b, cam(Y['x'], Y['y'] + 10, 0.88, 1.0, punch=0.1), night=0, set=dict(YARD), crowds=YC + VEE(g(b, start[10], Y['x'] - 500, Y['x'] + 300), Y['y'] - 200, 230, n=2, lead=2),
    labels=[lab(Y['x'], Y['y'] - 124, 0, 'THE BEAST TAMERS', sub='FOUNDED BY @dikiek_', size=18, t0=0.15)])
fx(b, 'cheers'); fx(b + 0.1, 'horn'); flash(b + 0.1, 0.3)

# ================================================================== take 10 · IN THE RUINS OF THE WEST... / THE LAST RATS WERE STILL HIDING. / THE WOLVES WENT IN FIRST. / THE GOLEM CRUSHED THE NESTS. / AND FROM THE SKY... / ARROWS OF FIRE!
RUIN = dict(YARD, fog15=0.45, nightTint=GREY)
def NRATS(k, n=7, r=46): return pts('rat', [[NESTS[k][0] + r * math.cos(j * 2.4 + k), NESTS[k][1] + 34 + r * 0.4 * math.sin(j * 1.7 + k)] for j in range(n)], face=1 if k % 2 else -1)
a = start[10] - 0.06
cut(a, cam(-1640, 0, 0.36, 0.46, x1=-1840), night=0.2, set=RUIN, crowds=[NRATS(k) for k in range(5)])
fx(a, 'wind'); fx(a + 0.4, 'hush')
a = S(10, 1) - 0.06; N1 = NESTS[1]
cut(a, cam(N1[0] + 6, N1[1] - 8, 2.3, 2.8), night=0.2, drift=2, set=RUIN, crowds=[NRATS(1, 9, 70), col('rat', 8, [[N1[0] + 150, N1[1] + 46], [N1[0] + 20, N1[1] + 30]], 0.2, 1.0, 2.0, width=2, spacing=12, face=-1)])
fx(a + 0.2, 'growl'); fx(a + 1.0, 'hush')
a = S(10, 2) - 0.06; b = S(10, 3) - 0.06
WP = [[G1[0] + 60, 20], [-1500, 70], [-1800, 150], [-2100, 150]]
cut(a, cam(-1450, 70, 1.5, 1.7, x1=-1640, y1=110), night=0.1, set=dict(YARD, fog15=0.3, nightTint=GOLDT),
    crowds=[col('wolf', 44, WP, 0.42, 0.72, b - a, width=4, spacing=24, face=1, tame=1, k=1.0), col('rat', 30, [[-1560, 80], [-1900, 160], [-2300, 120]], 0.1, 0.55, b - a, width=4, spacing=11, face=1),
            col('tamer', 6, WP, 0.30, 0.60, b - a, width=2, spacing=18, face=1)])
fx(a, 'horn'); fx(a + 0.2, 'growl'); fx(a + 0.7, 'growl')
c = S(10, 4) - 0.06; N0 = NESTS[0]; s1, s2 = b + 0.62, b + 1.42
GOLX, GOLY = N1[0] - 86, N1[1] + 12
cut(b, cam(N1[0] - 46, CY(N1[1] - 30, 2.7, 0.07), 2.7, 3.0), night=0.1, drift=2, shakes=[[s1 - b, 8], [s2 - b, 8]],
    set=dict(YARD, fog15=0.3, nightTint=GOLDT, nests16=K((b, 1), (s1 - 0.02, 1), (s1 + 0.3, 2), (b + 9, 2))),
    crowds=[one('golem', GOLX, GOLY, k=1.7, face=1, keys=rel(b, (b, {'smash': 0.2}), (s1 - 0.14, {'smash': 1}), (s1, {'smash': 2}), (s2 - 0.14, {'smash': 3}), (s2, {'smash': 4}))),
            one('tamer', GOLX - 44, GOLY + 22, hero=4, face=1), pts('wolf', [[N1[0] + 120, N1[1] + 46], [N1[0] + 150, N1[1] + 14], [N1[0] - 170, N1[1] + 50]], face=-1, growl=1, tame=1, k=1.0),
            col('rat', 12, [[N1[0] + 30, N1[1] + 40], [N1[0] + 260, N1[1] + 90]], 0.2, 1.0, c - b, width=3, spacing=11, face=1)])
fx(b, 'stone'); fx(s1, 'smash'); fx(s1 + 0.02, 'boom'); fx(s2, 'smash'); fx(s2 + 0.02, 'boom'); flash(s1, 0.35); flash(s2, 0.3)
d = S(10, 5) - 0.06
cut(c, cam(-1370, CY(-60 - 0.7 * 210, 1.5, 0.03), 1.5, 1.35, x1=-1710), night=0.1, set=dict(YARD, fog15=0.3, nightTint=GOLDT, nests16=2),
    crowds=VEE(g(c, d, -1470, -1810), -60, 210, n=4, face=-1, aim=1))
fx(c, 'whoosh'); fx(c + 0.2, 'horn'); fx(c + 0.5, 'wind')
N4 = NESTS[4]; IMP = d + 0.95
cut(d, cam(N4[0] + 200, N4[1] - 70, 0.78, 0.9, x1=N4[0] + 160, punch=IMP - d), night=0.15, shakes=[[IMP - d, 9]],
    set=dict(YARD, fog15=0.3, nightTint=GOLDT, nests16=K((d, 2), (IMP - 0.05, 2), (IMP + 0.5, 5), (IMP + 9, 5)), volley15=g(d + 0.1, IMP + 0.35, 0, 1.25),
             arw15={'from': [[N4[0] + 300 + 70 * j, N4[1] - 60 + sd * 52 * j, 205 - 8 * j] for j in range(4) for sd in (-1, 1)], 'to': [N4[0], N4[1], 14], 'n': 60, 'kind': 'fire', 'spread': 110}),
    crowds=VEE(N4[0] + 300, N4[1] - 60, 210, n=3, face=-1, aim=1) + [NRATS(4, 9, 70), pts('wolf', [[N4[0] + 200 + 30 * k, N4[1] + 120 + 16 * (k % 2)] for k in range(8)], face=-1, growl=1, tame=1, k=1.0)])
fx(d, 'arrows'); fx(d + 0.3, 'fire'); fx(IMP, 'boom'); fx(IMP + 0.05, 'fire'); flash(IMP, 0.6); SPEC = IMP

# ================================================================== take 11 · THEN THEY FOLLOWED THE SHAMAN'S TRAIL. / THROUGH THE SWAMP. / TO THE EDGE... / OF THE BLACK FOREST.
a = start[11] - 0.06; b = S(11, 1) - 0.06
cut(a, cam(-6400, -1500, 0.085, 0.075, x1=-7600, y1=-2700), night=0.1, set=dict(YARD, nightTint=GOLDT, trail16=g(a + 0.15, b, 0, 0.8)),
    labels=[lab(-8200, 500, 0, 'THE SWAMP', size=17, t0=0.3), lab(-11500, -8200, 0, 'THE BLACK FOREST', size=17, t0=0.9)])
fx(a, 'riser'); fx(a + 0.4, 'march')
c = S(11, 2) - 0.06; T2 = TRAIL[2]; T3 = TRAIL[3]
SWP = [TRAIL[1], T2, T3]
cut(b, cam(pat(SWP, 0.36)[0], pat(SWP, 0.36)[1] + 30, 1.25, 1.4, x1=pat(SWP, 0.52)[0], y1=pat(SWP, 0.52)[1] + 30), night=0.2, set=dict(YARD, nightTint=DUSKE, trail16=1),
    crowds=[col('wolf', 30, SWP, 0.40, 0.56, c - b, width=3, spacing=24, face=1, tame=1, k=1.0), col('tamer', 8, SWP, 0.33, 0.49, c - b, width=2, spacing=18, face=1), col('golem', 1, SWP, 0.28, 0.44, c - b, width=1, face=1, k=1.6)])
fx(b, 'march'); fx(b + 0.3, 'growl')
EDW = [[ED[0] - 96 + 32 * k + 6 * (k % 2), ED[1] + 26 + 18 * (k % 3)] for k in range(8)]
cut(c, cam(ED[0] + 10, ED[1] + 90, 0.9, 1.15, y1=ED[1] - 40), night=g(c, start[12], 0.3, 0.55), set=dict(YARD, nightTint=VIOLET, trail16=1),
    crowds=[col('wolf', 24, [TRAIL[3], [ED[0] + 60, ED[1] + 170], [ED[0], ED[1] + 60]], 0.6, 1.0, S(11, 3) - c + 0.4, width=3, spacing=26, face=1, tame=1, k=1.0),
            col('tamer', 6, [TRAIL[3], [ED[0] + 70, ED[1] + 200], [ED[0] + 20, ED[1] + 130]], 0.55, 0.97, S(11, 3) - c + 0.6, width=2, spacing=18, face=1)])
fx(c, 'wind'); fx(S(11, 3), 'hush'); fx(S(11, 3) + 0.3, 'bell')

# ================================================================== take 12 · THE WOLVES STOPPED. / THEY WOULD NOT GO IN. / BECAUSE IN THE DARK... / THE ONES WHO WERE WAITING... / HAVE BEASTS TOO. / AND THEIRS... / ARE BIGGER.
NIGHT = dict(YARD, nightTint=VIOLET, trail16=1)
EW = [pts('wolf', [p for k, p in enumerate(EDW) if k % 2 == 0], face=1, growl=1, tame=1, k=1.0), pts('wolf', [p for k, p in enumerate(EDW) if k % 2], face=-1, growl=1, tame=1, k=1.0)]
ETAM = [one('tamer', ED[0] - 10, ED[1] + 84, hero=1, face=1), one('tamer', ED[0] + 60, ED[1] + 96, hero=4, face=-1), one('golem', ED[0] + 150, ED[1] + 110, k=1.6, face=-1), pts('tamer', [[ED[0] - 80, ED[1] + 104], [ED[0] + 20, ED[1] + 118]])]
a = start[12] - 0.06
cut(a, cam(ED[0] - 14, CY(ED[1] + 34, 3.6), 3.6, 4.0), night=0.5, drift=2, set=NIGHT, crowds=EW + ETAM)
fx(a - 0.1, 'growl')
a = S(12, 1) - 0.06
cut(a, cam(ED[0], ED[1] - 30, 1.5, 1.3, y1=ED[1] - 80), night=0.55, set=NIGHT, crowds=EW + ETAM)
fx(a, 'hush')
DELF = [[BE[0] - 230 + 58 * k, BE[1] + 300 + 16 * (k % 2)] for k in range(9)]
a = S(12, 2) - 0.06
cut(a, cam(ED[0] - 40, ED[1] - 150, 1.2, 1.0, x1=BE[0], y1=BE[1] + 250), night=0.62, set=dict(NIGHT, deyes15=1), crowds=EW + ETAM + [pts('delf', DELF)])
fx(a, 'riser')
a = S(12, 3) - 0.06; b = S(12, 4) - 0.06
cut(a, cam(BE[0], BE[1] + 250, 1.5, 1.25, y1=BE[1] + 170), night=0.62, set=dict(NIGHT, deyes15=1, beast16=g(a + 0.5, b, 0, 0.17)), crowds=[pts('delf', DELF)])
fx(a, 'hush'); fx(a + 0.6, 'growl')
c = S(12, 5) - 0.06
cut(b, cam(BE[0], BE[1] + 60, 0.84, 0.76), night=0.62, set=dict(NIGHT, deyes15=1, beast16=g(b, c, 0.17, 0.5)), crowds=[pts('delf', DELF)], shakes=[[0.45, 3], [0.95, 3]])
fx(b + 0.45, 'impact')
d = S(12, 6) - 0.06
cut(c, cam(BE[0], BE[1] - 20, 0.8, 0.72), night=0.62, set=dict(NIGHT, deyes15=1, beast16=g(c, d + 0.15, 0.5, 0.86)), crowds=[pts('delf', DELF)], shakes=[[0.2, 4], [0.6, 5]])
fx(c, 'riser'); fx(c + 0.2, 'stone')
cut(d, cam(BE[0], BE[1] + 130, 0.6, 0.5, y1=BE[1] + 220, punch=0.2), night=0.62, shake=9, set=dict(NIGHT, deyes15=1, beast16=g(d, d + 0.3, 0.84, 1)), crowds=EW + ETAM + [pts('delf', DELF)])
fx(d + 0.15, 'roar'); fx(d + 0.2, 'thunder'); flash(d + 0.2, 0.5)

# ================================================================== take 13 · 20,521 OF US. / 84 DAYS LEFT. / FOLLOW... AND GET YOUR HOUSE!
a = start[13] - 0.06
cut(a, cam(1500, 300, 0.14, 0.12), night=0.25, set=dict(YARD, nightTint=DUSKE), crowds=YC)
fx(start[13], 'whoosh')
a = S(13, 1) - 0.06
cut(a, cam(4500, -200, 0.02, 0.0124), night=0, set=dict(YARD), labels=MAPLABELS(0.15, 0.05))
TICK = S(13, 1) + 0.25; fx(TICK, 'tick')
a = S(13, 2) - 0.06
cut(a, cam(rbx, rby, 2.4, 2.8), night=0.3, set=dict(YARD, nightTint=DUSKE), labels=[lab(RB[i][0], RB[i][1], 16, 'YOUR NAME', size=16, t0=0.2 + 0.12 * k) for k, i in enumerate(near_rb)])
fx(S(13, 2), 'pops')
e0 = round(VOICE_END + 0.1, 2)
cut(e0, cam(GR[0] + 440, CY(fy - 0.7 * 220, 2.4, -0.13), 2.4, 2.6, x1=GR[0] + 620), night=0, noHud=True, crowds=VEE(g(e0, D + 0.3, GR[0] + 480, GR[0] + 660), fy, 220, n=2, aim=1, dx=58, dy=40))
cards.append({'type': 'endcard', 't0': e0, 't1': D + 0.5, 'y': 330, 'text': 'DAY 16', 'pill': 'FOLLOW · GET YOUR HOUSE'})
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
    'name': 'Infinite Wood · Day 16 · The Beast Tamers', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3,
    'data': {'close': '../data/c16.json', 'day4': '../data/day4.json', 'day5': '../data/day5.json', 'day6': '../data/day6.json', 'day7': '../data/day7.json', 'day8': '../data/day8.json', 'day9': '../data/day9.json',
             'day10': '../data/day10.json', 'day11': '../data/day11.json', 'day12': '../data/day12.json', 'day13': '../data/day13.json', 'day14': '../data/day14.json', 'day15': '../data/day15.json', 'day16': '../data/day16.json'},
    'set': ALL,
    'hud': {'from': round(start[2] - 0.06, 2), 'to': round(e0 - 0.02, 2), 'day': 16,
            'clock': holds([[start[2], '7:00 AM'], [start[3], '7:30 AM'], [start[4], '8:00 AM'], [S(4, 2), '8:30 AM'], [start[5], '9:00 AM'], [S(5, 4), '9:40 AM'], [start[6], '11:00 AM'], [S(6, 4), '11:40 AM'],
                            [start[7], '1:00 PM'], [S(7, 4), '1:40 PM'], [start[8], '2:30 PM'], [start[9], '3:30 PM'], [start[10], '4:30 PM'], [S(10, 4), '5:10 PM'], [start[11], '6:00 PM'], [S(11, 2), '8:30 PM'],
                            [start[12], '9:30 PM'], [S(12, 4), '10:10 PM'], [start[13], '11:00 PM']]) + [[round(S(13, 2), 2), '11:59 PM']],
            'villagers': [[0, 20441], [start[2] + 0.3, 20441], [E(2, 1), 20521]], 'houses': [[0, 22005], [start[2] + 0.3, 22005], [E(2, 1), 22085]],
            'dragon': [[0, 85], [TICK, 85], [TICK + 0.1, 84]], 'dragonPulse': [round(TICK + 0.1, 2)], 'rules': [[0, 5]],
            'deltas': [{'t0': round(start[2] + 0.4, 2), 'text': '+80', 'color': '#ffd43b'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 112, 'key': 'D', 'sections': [[0, 'battle'], [round(start[2] - 0.06, 2), 'build'], [round(start[4] - 0.06, 2), 'sad'], [round(S(4, 2) - 0.06, 2), 'calm'], [round(start[6] - 0.06, 2), 'rise'],
                                                              [round(start[7] - 0.06, 2), 'calm'], [round(start[9] - 0.06, 2), 'build'], [round(start[10] - 0.06, 2), 'battle'], [round(start[11] - 0.06, 2), 'calm'],
                                                              [round(start[12] - 0.06, 2), 'sad'], [round(start[13] - 0.06, 2), 'end']]},
              'sfx': sorted([s_ for s_ in sfx if s_[1]]), 'voice': [[f'voice/tight-{k:02d}.wav', start[k]] for k in range(1, NT + 1)]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), f'· spectacle at {SPEC:.1f} s', '· takes', {k: start[k] for k in start})
