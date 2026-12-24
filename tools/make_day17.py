"""Infinite Wood · Day 17 — "The Chosen One", cut on the voice (10 ElevenLabs takes in episodes/day17/voice).
Numbers: 22,800 subscribers (+120), villagers 20,521 -> 20,641 (no deaths), houses 22,085 -> 22,205, Dragon King 84 -> 83, 5 rules.
Top comment: @sasecrete, 24 likes. Title agreed by the producer: THE CHOSEN ONE. The beasts of the Black Forest came to the walls at night and went back.
At dawn the wolves found a girl in the swamp who remembers nothing; the stag of light knelt; her hands glowed for a second over a hurt wolf;
the oldest book about the dragon has her face and four words, ONE OF THE KEYS. Hidden clue: another figure on the page, for half a second.
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'day17')
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
J = lambda n: json.load(open(os.path.join(ROOT, 'data', n)))
D4, D12, D13, D14, D15, D16, D17, C17 = J('day4.json'), J('day12.json'), J('day13.json'), J('day14.json'), J('day15.json'), J('day16.json'), J('day17.json'), J('c17.json')
SUN = [1.0, 0.93, 0.80]
BASE = {'wallStone': 1, 'founderStone': 1, 'forgeStone': 1, 'kitchenStone': 1, 'campStone': 1, 'clouds': 0.5, 'cathedral': 1, 'rose': 1, 'crushN': 113, 'print3': 1,
        'built7': 900, 'built8': 600, 'lib': 1, 'glass': 1, 'tower': 1, 'scope': -0.9, 'doors': 1, 'runes': 1, 'wall2': 1, 'ballistas': 1, 'built9': 400, 'built10': 2000}
GAP = {k: 0.3 for k in range(1, 10)}; GAP.update({1: 0.15, 4: 0.6, 8: 0.45, 9: 0.45, 10: 0.0})
NT = 10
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
SPLIT_AT = {(1, 1): 4}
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

# ------------------------------------------------------------------ places for Day 17
PI = math.pi
G1 = D15['gate1']; G2 = D15['gate2']; KE = D15['king_end']
PL = D16['places']; Y = D16['yard']; GR = PL['griffin']
GX, GY = D17['girl']; BN = D17['beasts_night']
RB = [h[:2] for h in C17['houses3'][C17['day16_count']:]]
rbx, rby = sum(p[0] for p in RB[40:80]) / 40, sum(p[1] for p in RB[40:80]) / 40
near_rb = sorted(range(len(RB)), key=lambda i: math.hypot(RB[i][0] - rbx, RB[i][1] - rby))[:5]
GOLDT = [1.0, 0.82, 0.62]; DAWN = [1.0, 0.80, 0.70]; VIOLET = [0.74, 0.60, 0.98]; DUSKE = [0.98, 0.72, 0.60]; MOON = [0.60, 0.70, 0.98]
ALL = dict(BASE, built11=900, built12=300, built13=300, built14=200, built15=200, built16=80, built17=120, build13=1.2, nightTint=SUN, wallDead=1, candle12=1, lant14=1,
           mine15=1, rotA15=1, rotB15=1, breach15=1, rkx15=KE[0], rky15=KE[1], rkdir15=1, rkstuck15=1, rkdead15=1, rknosham15=1, fog15=0.25, yard16=1, tame16=1, rune16=0.35, nests16=5,
           bx16=BN[0], by16=BN[1])
def CY(y, z, f=0.085): return round(y + f * 1116 / z, 1)
def one(kind, x, y, **kw): return blk(kind, 1, x, y, 1, 1, jit=0.01, **kw)
LBL = [('THE FOREST OF ICE', 0, -15500), ('THE BLACK FOREST', -11500, -10500), ('THE SWAMP', -8200, 500), ('THE FOREST OF BLOOD', 1000, 12000), ('THE CANYONS', 21300, -1500), ('THE FOREST OF STONE', 19300, 11500),
       ('THE MIRACLE FOREST', 14000, -13500), ('THE CELESTIAL FOREST', 5500, -30500), ('THE DIAMOND FOREST', 3500, 30000), ('INFINITE WOOD', 0, 0)]
def MAPLABELS(t0=0.2, step=0.12): return [lab(x, y, 0, n, size=17 if n != 'INFINITE WOOD' else 20, t0=t0 + step * k) for k, (n, x, y) in enumerate(LBL)]
def VEE(x, y0, z, n=3, face=1, k=1.5, dx=62, dy=46, aim=1, **kw):
    out = [one('griffin', x, y0, z=z, rider=1, face=face, k=k * 1.2, aim=aim, **kw)]
    for j in range(1, n + 1):
        for sd in (-1, 1):
            xx = ('ramp', x[1], x[2], x[3] - face * dx * j, x[4] - face * dx * j, x[5]) if isinstance(x, tuple) else x - face * dx * j
            out.append(one('griffin', xx, y0 + sd * dy * j, z=z - 8 * j, rider=3, face=face, k=k, aim=aim, flap=7.5 + 0.4 * j * sd, **kw))
    return out
NIGHT = dict(nightTint=VIOLET, fog15=0.35)
RUIN_W = [[-2560 - 40 * k, -60 + 26 * k + (k % 2) * 14] for k in range(7)]                # the wolves on the ruins, facing the forest
GOLEM = one('golem', G2[0] - 50, G2[1] + 6, k=1.8, face=-1); MASTER = one('tamer', G2[0] + 6, G2[1] + 24, hero=4, face=-1)
WOLVES_R = pts('wolf', RUIN_W, face=-1, growl=1, tame=1, k=1.05)
FOUND = [[GX + 44, GY + 6], [GX - 40, GY + 18], [GX + 20, GY + 36], [GX - 12, GY - 26], [GX + 52, GY - 20]]

# ================================================================== take 1 · LAST NIGHT... / THE BEASTS OF THE BLACK FOREST CAME TO OUR WALLS. / AND THIS MORNING... / WE FOUND HER.
cut(0.0, cam(BN[0] + 40, BN[1] + 120, 0.82, 0.92, x1=BN[0] + 110, punch=0.05), night=0.5, noHud=True, shake=4,
    set=dict(NIGHT, beast16=1, deyes15=1, volley15=g(0, S(1, 1) + 0.3, 0.2, 1.25), arw15={'arc': [-2500, -60, 300, PI * 0.75, PI * 1.25, 200], 'to': [BN[0] + 60, BN[1] + 160, 10], 'n': 44, 'kind': 'fire', 'spread': 260}))
flash(0.02, 0.4); fx(0.0, 'roar'); fx(0.05, 'thunder'); fx(0.4, 'fire'); fx(0.9, 'arrows')
a = S(1, 1) - 0.06
cut(a, cam(-3380, 60, 0.46, 0.52, x1=-3260), night=0.5, noHud=True, shakes=[[0.5, 4]],
    set=dict(NIGHT, beast16=1, deyes15=1),
    crowds=[WOLVES_R, GOLEM, MASTER] + VEE(g(a, S(1, 2), -2300, -2700), -330, 210, n=2, face=-1))
fx(a, 'growl'); fx(a + 0.5, 'impact'); fx(a + 1.2, 'horn')
a = S(1, 2) - 0.06; b = S(1, 3) - 0.06
cut(a, cam(GX + 6, CY(GY - 6, 2.2), 2.2, 3.4, punch=b - a + 0.05), night=0.22, noHud=True, set=dict(nightTint=DAWN, bloom17=g(b, b + 1.0, 0, 0.6)),
    crowds=[one('girl', GX, GY, sit=1, face=1), pts('wolf', FOUND[:3], face=-1, tame=1, k=1.0, sit=1)])
fx(a, 'hush'); fx(b, 'chime'); flash(b, 0.25)

# ================================================================== take 2 · EVERY FOLLOWER GETS A HOUSE. / 120 NEW ONES TODAY! / AND THE TOP COMMENT DECIDES WHAT HAPPENS.
cut(start[2] - 0.06, cam(rbx, rby, 2.0, 2.4, punch=0.05), night=0.15, set=dict(nightTint=DAWN, built17=g(start[2] + 0.2, E(2, 1), 0, 120)),
    labels=[lab(RB[i][0], RB[i][1], 16, 'YOUR NAME', size=16, t0=1.0 + 0.14 * k) for k, i in enumerate(near_rb)])
cards.append({'type': 'stats', 't0': round(start[2], 2), 't1': round(E(2, 1) + 0.3, 2), 'y': 300, 'head': 'FOLLOWERS', 'count': 22800, 'roll': 1.4,
              'line1': '20,641 VILLAGERS', 'line2': '22,205 HOUSES', 'pill': '1 FOLLOWER = 1 HOUSE'})
fx(start[2], 'pops'); fx(start[2] + 0.9, 'chime'); fx(start[2] + 1.5, 'pops'); fx(start[2] + 2.2, 'pop')
a = S(2, 2) - 0.06
cut(a, cam(GX, GY - 40, 0.5, 0.62), night=0.22, set=dict(nightTint=DAWN, bloom17=0.6), crowds=[one('girl', GX, GY, sit=1, face=1)])
cards.append({'type': 'mlc', 't0': round(S(2, 2) + 0.1, 2), 't1': round(start[3] - 0.1, 2), 'y': 300, 'text': 'THE CHOSEN ONE'}); fx(S(2, 2) + 0.1, 'pop')

# ================================================================== take 3 · 24 LIKES. / A LOST GIRL... / CHOSEN BY THE GODS... / WHO DOESN'T KNOW IT YET. / LET'S BEGIN.
a = start[3] - 0.06
cut(a, cam(GX + 8, GY - 140, 1.5, 1.8, y1=GY - 110), night=0.22, set=dict(nightTint=DAWN, bloom17=0.6), crowds=[one('girl', GX, GY, sit=1, face=1, look=g(a + 2, a + 4, 0, 1))])
cards.append({'type': 'comment', 't0': round(start[3], 2), 't1': round(E(3, 3) + 0.25, 2), 'y': 330, 'user': 'sasecrete', 'likes': 24, 'text': D17['credits']['text'],
              'typeAt': round(S(3, 1), 2), 'typing': round(E(3, 3) - 0.3 - S(3, 1), 2)})
fx(S(3, 0), 'pop'); fx(S(3, 1), 'creak')
a = S(3, 4) - 0.06
cut(a, cam(GX, GY - 10, 5.5, 6.2), night=0.22, set=dict(nightTint=DAWN, bloom17=0.6), crowds=[one('girl', GX, GY, sit=1, face=1, look=1)])
fx(a, 'chime')

# ================================================================== take 4 · IN THE NIGHT, / THEIR EYES CAME OUT OF THE DARK. / THE WOLVES HOWLED. / THE GOLEM HELD THE GATE. / THE GRIFFINS CIRCLED THE SKY. / AND THE BEASTS... / WENT BACK INTO THE FOREST.
a = start[4] - 0.06; b = S(4, 2) - 0.06
cut(a, cam(BN[0] + 60, BN[1] + 260, 0.95, 0.8, y1=BN[1] + 200), night=0.62, set=dict(NIGHT, deyes15=1, beast16=g(a + 0.6, b, 0, 0.3)))
fx(a, 'hush'); fx(a + 0.9, 'growl')
c = S(4, 3) - 0.06
cut(b, cam(RUIN_W[3][0] + 20, CY(RUIN_W[3][1], 2.4), 2.4, 2.7), night=0.55, set=dict(NIGHT), crowds=[pts('wolf', RUIN_W, face=-1, howl=1, tame=1, k=1.05)])
fx(b, 'growl'); fx(b + 0.2, 'wind')
d = S(4, 4) - 0.06
cut(c, cam(G2[0] - 40, CY(G2[1] - 20, 2.6), 2.6, 3.0, punch=0.3), night=0.5, shakes=[[0.3, 7]], set=dict(NIGHT),
    crowds=[one('golem', G2[0] - 50, G2[1] + 6, k=1.8, face=-1, keys=[[0, {'smash': 0.2}], [0.25, {'smash': 1}, 'linear'], [0.4, {'smash': 2}, 'linear']]), MASTER])
fx(c + 0.3, 'smash'); fx(c + 0.32, 'boom')
e_ = S(4, 5) - 0.06
cut(d, cam(-2600, CY(-80 - 0.7 * 210, 1.3, 0.03), 1.3, 1.15, x1=-2900), night=0.5, set=dict(NIGHT, volley15=g(d + 0.2, e_, 0, 1.0), arw15={'arc': [-2600, -150, 260, PI * 0.7, PI * 1.3, 200], 'to': [BN[0] + 300, BN[1] + 200, 10], 'n': 30, 'kind': 'fire', 'spread': 300}),
    crowds=VEE(g(d, e_, -2500, -2850), -80, 210, n=3, face=-1, aim=1))
fx(d, 'whoosh'); fx(d + 0.3, 'wind'); fx(d + 0.8, 'arrows')
cut(e_, cam(BN[0], BN[1] + 160, 0.66, 0.6), night=0.62, set=dict(NIGHT, deyes15=1, beast16=g(e_ + 0.5, start[5] - 0.2, 1, 0)), shakes=[[0.2, 4]])
fx(e_, 'roar'); fx(e_ + 1.2, 'wind'); fx(e_ + 2.0, 'hush')

# ================================================================== take 5 · AT DAWN, / IN THE SWAMP... / THE WOLVES FOUND A GIRL. / ALONE. / SHE DIDN'T KNOW HER NAME. / SHE DIDN'T KNOW WHERE SHE CAME FROM.
a = start[5] - 0.06; b = S(5, 2) - 0.06
cut(a, cam(GX + 1300, GY + 900, 0.16, 0.28, x1=GX + 300, y1=GY + 200), night=0.22, set=dict(nightTint=DAWN), labels=[lab(-8200, 500, 0, 'THE SWAMP', size=17, t0=0.2)])
fx(a, 'chime'); fx(a + 0.4, 'wind')
c = S(5, 3) - 0.06
cut(b, cam(GX + 30, GY - 10, 2.0, 2.3), night=0.22, set=dict(nightTint=DAWN),
    crowds=[one('girl', GX, GY, sit=1, face=1)] + [one('wolf', g(b, c, p[0] + 260, p[0]), g(b, c, p[1] + 60, p[1]), face=-1, tame=1, k=1.0, moving=True) for p in FOUND])
fx(b, 'steps'); fx(b + 0.5, 'growl')
d = S(5, 4) - 0.06
cut(c, cam(GX + 8, CY(GY - 6, 6.0), 6.0, 6.5), night=0.22, set=dict(nightTint=DAWN), crowds=[one('girl', GX, GY, sit=1, face=1), pts('wolf', FOUND, face=-1, tame=1, k=1.0, sit=1)])
fx(c, 'hush')
cut(d, cam(GX + 6, CY(GY - 8, 4.6), 4.6, 5.2), night=0.22, set=dict(nightTint=DAWN), crowds=[one('girl', GX, GY, sit=1, face=1, look=g(d, d + 1.2, 0, 1)), pts('wolf', FOUND, face=-1, tame=1, k=1.0, sit=1)],
    labels=[lab(GX, GY - 18, 0, '@sasecrete', sub='THE LOST GIRL', size=15, t0=0.3)])
fx(d + 0.3, 'pop')

# ================================================================== take 6 · THEN THE STAG OF LIGHT WALKED TO HER... / AND IT / KNELT.
a = start[6] - 0.06; kt = S(6, 2) - 0.25; SX, SY = GX + 34, GY + 2
cut(a, cam(GX + 30, CY(GY - 12, 3.4), 3.4, 4.2, punch=kt - a + 0.2), night=0.22, set=dict(nightTint=DAWN, bloom17=g(kt, kt + 1.0, 0, 1)),
    crowds=[one('girl', GX, GY, face=1, look=1), one('stag', g(a, kt - 0.1, SX + 160, SX), SY, face=-1, k=1.4, moving=g(a, kt - 0.1, 1, 0), kneel=g(kt, kt + 0.4, 0, 1)),
            pts('wolf', FOUND[1:], face=-1, tame=1, k=1.0, sit=1)])
fx(a, 'chime'); fx(kt + 0.3, 'bell'); flash(kt + 0.35, 0.3); fx(kt + 0.35, 'riser')

# ================================================================== take 7 · A WOLF WAS HURT IN THE NIGHT. / SHE TOUCHED IT... / AND HER HANDS BEGAN TO GLOW. / JUST FOR A SECOND. / THEN NOTHING.
a = start[7] - 0.06; b = S(7, 1) - 0.06; gw = S(7, 2); off = S(7, 4) - 0.1
WX, WY = GX + 30, GY - 2
cut(a, cam(WX - 4, CY(WY - 6, 5.0), 5.0, 5.6), night=0.25, set=dict(nightTint=DAWN), crowds=[one('wolf', WX, WY, face=-1, k=1.1, tame=1, sit=1, hurt=1)])
fx(a, 'growl')
cut(b, cam(WX - 14, CY(WY - 6, 6.6), 6.6, 7.2, punch=gw - b), night=0.25, set=dict(nightTint=DAWN),
    crowds=[one('girl', GX, GY, face=1, kneel=1, keys=[[0, {'glow': 0, 'reach': 0}], [0.8, {'glow': 0, 'reach': 1}, 'linear'], [round(gw - 0.1 - b, 2), {'glow': 0, 'reach': 1}], [round(gw + 0.25 - b, 2), {'glow': 1, 'reach': 1}, 'linear'], [round(off - b, 2), {'glow': 1, 'reach': 1}, 'linear'], [round(off + 0.15 - b, 2), {'glow': 0, 'reach': 1}, 'linear']]), one('wolf', WX, WY, face=-1, k=1.1, tame=1, sit=1, hurt=g(gw, off, 1, 0.45))])
fx(gw, 'chime'); fx(gw + 0.05, 'riser'); flash(gw + 0.05, 0.5); fx(off, 'hush'); SPEC = gw

# ================================================================== take 8 · IN THE LIBRARY, / THE OLDEST BOOK ABOUT THE DRAGON... / HAD A DRAWING. / HER FACE. / AND 4 WORDS. / ONE OF THE KEYS.
a = start[8] - 0.06
cut(a, cam(670, 760, 1.3, 1.6), night=0.62, set=dict(nightTint=MOON))
cards.append({'type': 'keypage', 't0': round(S(8, 1) - 0.1, 2), 't1': round(start[9] - 0.12, 2), 'y': 330, 'faceAt': round(S(8, 2), 2), 'markAt': round(S(8, 3) + 0.3, 2),
              'wordsAt': round(S(8, 5), 2), 'clueAt': round(E(8, 3) + 0.05, 2)})
fx(a, 'hush'); fx(S(8, 1) - 0.1, 'creak'); fx(S(8, 3) + 0.3, 'chime'); fx(S(8, 5), 'boom')

# ================================================================== take 9 · THE CHOSEN ONE IS HERE. / SHE JUST DOESN'T KNOW IT YET.
a = start[9] - 0.06; b = S(9, 1) - 0.06
cut(a, cam(GX, CY(GY - 12, 5.6), 5.6, 6.0, punch=0.1), night=0.22, set=dict(nightTint=DAWN, bloom17=1),
    crowds=[one('girl', GX, GY, face=1, look=1, mark=g(a + 0.2, a + 0.8, 0, 1)), one('stag', GX + 34, GY + 2, face=-1, k=1.4, kneel=1), pts('wolf', FOUND[1:], face=-1, tame=1, k=1.0, sit=1)],
    labels=[lab(GX, GY - 20, 0, '@sasecrete', sub='THE CHOSEN ONE', size=16, t0=0.15)])
fx(a, 'impact'); fx(a + 0.3, 'chime')
cut(b, cam(GX, GY - 30, 1.6, 0.45, y1=GY - 400), night=0.3, set=dict(nightTint=DAWN, bloom17=1),
    crowds=[one('girl', GX, GY, face=1, look=1, mark=g(b, b + 1.5, 1, 0)), one('stag', GX + 34, GY + 2, face=-1, k=1.4, kneel=1), pts('wolf', FOUND[1:], face=-1, tame=1, k=1.0, sit=1)])
fx(b, 'wind')

# ================================================================== take 10 · 20,641 OF US. / 83 DAYS LEFT. / FOLLOW... AND GET YOUR HOUSE!
a = start[10] - 0.06
cut(a, cam(1500, 300, 0.14, 0.12), night=0.25, set=dict(nightTint=DUSKE))
fx(start[10], 'whoosh')
a = S(10, 1) - 0.06
cut(a, cam(4500, -200, 0.02, 0.0124), night=0, labels=MAPLABELS(0.15, 0.05))
TICK = S(10, 1) + 0.25; fx(TICK, 'tick')
a = S(10, 2) - 0.06
cut(a, cam(rbx, rby, 2.4, 2.8), night=0.3, set=dict(nightTint=DUSKE), labels=[lab(RB[i][0], RB[i][1], 16, 'YOUR NAME', size=16, t0=0.2 + 0.12 * k) for k, i in enumerate(near_rb)])
fx(S(10, 2), 'pops')
e0 = round(VOICE_END + 0.1, 2)
cut(e0, cam(GX, CY(GY - 6, 4.0, -0.1), 4.0, 4.4), night=0.22, noHud=True, set=dict(nightTint=DAWN, bloom17=1),
    crowds=[one('girl', GX, GY, face=1, look=1, mark=0.6), one('stag', GX + 34, GY + 2, face=-1, k=1.4, kneel=1)])
cards.append({'type': 'endcard', 't0': e0, 't1': D + 0.5, 'y': 330, 'text': 'DAY 17', 'pill': 'FOLLOW · GET YOUR HOUSE'})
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
    'name': 'Infinite Wood · Day 17 · The Chosen One', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3,
    'data': {'close': '../data/c17.json', 'day4': '../data/day4.json', 'day5': '../data/day5.json', 'day6': '../data/day6.json', 'day7': '../data/day7.json', 'day8': '../data/day8.json', 'day9': '../data/day9.json',
             'day10': '../data/day10.json', 'day11': '../data/day11.json', 'day12': '../data/day12.json', 'day13': '../data/day13.json', 'day14': '../data/day14.json', 'day15': '../data/day15.json', 'day16': '../data/day16.json', 'day17': '../data/day17.json'},
    'set': ALL,
    'hud': {'from': round(start[2] - 0.06, 2), 'to': round(e0 - 0.02, 2), 'day': 17,
            'clock': holds([[start[2], '7:00 AM'], [start[3], '7:20 AM'], [start[4], '2:10 AM'], [S(4, 3), '2:40 AM'], [S(4, 5), '3:30 AM'], [start[5], '6:10 AM'], [start[6], '6:25 AM'], [start[7], '6:40 AM'],
                            [start[8], '8:30 PM'], [start[9], '9:00 PM'], [start[10], '11:00 PM']]) + [[round(S(10, 2), 2), '11:59 PM']],
            'villagers': [[0, 20521], [start[2] + 0.3, 20521], [E(2, 1), 20641]], 'houses': [[0, 22085], [start[2] + 0.3, 22085], [E(2, 1), 22205]],
            'dragon': [[0, 84], [TICK, 84], [TICK + 0.1, 83]], 'dragonPulse': [round(TICK + 0.1, 2)], 'rules': [[0, 5]],
            'deltas': [{'t0': round(start[2] + 0.4, 2), 'text': '+120', 'color': '#ffd43b'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 104, 'key': 'D', 'sections': [[0, 'build'], [round(S(1, 2) - 0.06, 2), 'calm'], [round(start[2] - 0.06, 2), 'rise'], [round(start[3] - 0.06, 2), 'calm'], [round(start[4] - 0.06, 2), 'battle'],
                                                              [round(start[5] - 0.06, 2), 'calm'], [round(start[6] - 0.06, 2), 'rise'], [round(start[7] - 0.06, 2), 'calm'], [round(start[8] - 0.06, 2), 'sad'],
                                                              [round(start[9] - 0.06, 2), 'rise'], [round(start[10] - 0.06, 2), 'end']]},
              'sfx': sorted([s_ for s_ in sfx if s_[1]]), 'voice': [[f'voice/tight-{k:02d}.wav', start[k]] for k in range(1, NT + 1)]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), f'· spectacle at {SPEC:.1f} s', '· takes', {k: start[k] for k in start})
