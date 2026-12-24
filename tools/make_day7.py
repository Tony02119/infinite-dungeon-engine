"""Infinite Wood · Day 7 — "The expedition / the dwarf city", cut on the voice (12 ElevenLabs takes in episodes/day7/voice).
Numbers: 19,200 subscribers (+900), villagers 17,491 -> 18,391, houses 17,705 -> 18,605, no deaths, Dragon King 94 -> 93, 5 rules.
Top comment: @shanti.ry22, 164 likes: "Day 2 of asking if we can make a team of exploration. I'm the vicecaptain and nora_mascaro the captain".
Expedition: 200 people, carts; @miandvegas on horseback, @dzientonic (tracking spells), @rudradei and his guards.
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'day7')
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
D7 = json.load(open(os.path.join(ROOT, 'data', 'day7.json')))
ROAD = D7['road']; BR = D7['bridge']; DOOR = D7['doors']; CL = D7['cliff']; MT = D7['mountain']
BX = BR['x']; DX = DOOR['x']
DAWN = [0.95, 0.70, 0.62]; GOLD = [1.0, 0.70, 0.46]; WARM = [1.0, 0.88, 0.74]; DUSK = [0.85, 0.55, 0.50]
BASE = {'wallStone': 1, 'founderStone': 1, 'forgeStone': 1, 'kitchenStone': 1, 'campStone': 1, 'clouds': 0.5, 'cathedral': 1, 'rose': 1, 'crushN': 113, 'print3': 1}
PRE = dict(BASE, built7=0)
BUILT = dict(BASE, built7=900)
CITY = dict(BUILT, doors=0, runes=0, sway=0.4)

GAP = {1: 0.25, 2: 0.3, 3: 0.3, 4: 0.35, 5: 0.35, 6: 0.3, 7: 0.3, 8: 0.25, 9: 0.2, 10: 0.3, 11: 0.35, 12: 0.0}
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
        if k == 3 and 2 <= i <= 4: continue                          # the comment is on screen (typed card): no caption under it
        t0 = start[k] + a - 0.04
        nxt = start[k] + P[i + 1][0] - 0.04 if i + 1 < len(P) else (start[k + 1] - 0.04 if k < 12 else D - 1.6)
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
CPATH = [[150, 0], [1248, 0]] + ROAD[1:]                                         # the caravan forms up on the main street, then takes the east road
CL_ = plen(CPATH)
def cp(x): return pfor(x, CPATH)
def cpos(x, off=0): return pat(CPATH, cp(x) - off / CL_)
def caravan(xh, dx, d, full=True):
    """the expedition, head at road x = xh, moving dx (world units) over d seconds. Shanti and Nora lead, then the rider, the guards, the mage and our banner, carts, villagers, rear guard."""
    h0 = cp(xh); h1 = cp(xh + dx) if dx else h0; o = lambda w: w / CL_; d = max(d, 0.01); mv = dx != 0
    C = [col('villager', 2, CPATH, h0 + o(16), h1 + o(16), d, width=2, spacing=7, moving=mv),
         col('rider', 1, CPATH, h0, h1, d, width=1, spacing=10, dir=1, moving=mv),
         col('knight', 12, CPATH, h0 - o(22), h1 - o(22), d, width=2, spacing=9, moving=mv),
         col('mage', 1, CPATH, h0 - o(80), h1 - o(80), d, width=1, spacing=10, moving=mv),
         col('banner', 1, CPATH, h0 - o(92), h1 - o(92), d, width=1, spacing=10, moving=mv),
         col('cart', 6, CPATH, h0 - o(112), h1 - o(112), d, width=1, spacing=30, moving=mv),
         col('villager', 70, CPATH, h0 - o(300), h1 - o(300), d, width=3, spacing=8, moving=mv)]
    if full: C += [col('cart', 6, CPATH, h0 - o(500), h1 - o(500), d, width=1, spacing=30, moving=mv), col('villager', 98, CPATH, h0 - o(700), h1 - o(700), d, width=3, spacing=8, moving=mv),
                   col('knight', 8, CPATH, h0 - o(1060), h1 - o(1060), d, width=2, spacing=9, moving=mv)]
    return C
LEDGE_Y = 48
# one clock for the departure: the column waits at the east gate, starts on "JUST AS WE WALK OUT", then walks at V units/s (no jumps back)
GATE = 1236; V = 6.0
def H(t): return GATE if t < S(2, 2) else GATE + V * (t - S(2, 2))
def walk(t0, t1, full=True): return caravan(H(t0), H(t1) - H(t0), t1 - t0, full)
def sh(t0, t1, x_off, y, z0, z1, **kw):                          # a shot that follows the head of the column (x_off from the head)
    cut(t0, cam(H(t0) + x_off, y, z0, z1, x1=H(t1) + x_off), **kw)

# ================================================================== take 1 · DAY 7. / 19,200 OF YOU! / TODAY... WE LEAVE THE VILLAGE. FOR THE FIRST TIME.   (the column waits at the gate)
cut(0.0, cam(1160, 0, 1.25, 1.45), night=0.3, set=dict(PRE, nightTint=DAWN), crowds=caravan(GATE, 0, 1)); fx(0.0, 'impact')
cut(S(1, 1) - 0.06, cam(400, -40, 0.16, 0.2, x1=600), wide=True, night=0.3, set=dict(PRE, nightTint=DAWN, clouds=0.9),
    fx=[{'type': 'birds', 't0': 0.0, 'dur': 3.0, 'x0': -600, 'y0': 500, 'x1': 900, 'y1': -400, 'h': 260, 'n': 9, 's': 4}])
cards.append({'type': 'mlc', 't0': round(S(1, 1) + 0.25, 2), 't1': round(S(1, 2) - 0.06, 2), 'y': 285, 'text': 'A TEAM OF EXPLORATION'}); fx(S(1, 1) - 0.06, 'whoosh'); fx(S(1, 1) + 0.25, 'pop')
cut(S(1, 2) - 0.06, cam(2600, 0, 0.26, 0.34, x1=4200), night=0.28, set=dict(PRE, nightTint=DAWN)); fx(S(1, 2) - 0.06, 'whoosh')   # the east: forest to the horizon
cut(S(1, 3) - 0.06, cam(1180, 0, 0.9, 1.05, punch=0.06), night=0.24, set=dict(PRE, nightTint=DAWN), crowds=caravan(GATE, 0, 1)); fx(S(1, 3), 'impact'); fx(S(1, 3) + 0.1, 'horn')
cut(S(1, 4) - 0.06, cam(GATE - 30, 0, 2.6, 3.0, x1=GATE - 10), night=0.22, set=dict(PRE, nightTint=DAWN), crowds=caravan(GATE, 0, 1))

# ================================================================== take 2 · THIS MORNING? 900 NEW VILLAGERS WALK IN THROUGH THE EAST GATE... JUST AS WE WALK OUT.
IN = [[2600, 40], [2250, 30], [1700, 18], [1300, 16], [1180, 16], [1000, 30]]
cut(start[2] - 0.06, cam(1900, 30, 0.7, 0.8), night=0.18, set=dict(PRE, nightTint=DAWN), crowds=[col('villager', 120, IN, 0.0, 0.2, 2.0, width=2, spacing=8)]); fx(start[2], 'crowd')
cut(S(2, 1) - 0.06, cam(1300, 10, 1.25, 1.45, punch=0.06), night=0.14, set=dict(PRE, nightTint=WARM), crowds=[col('villager', 160, IN, 0.55, 0.8, 3.2, width=2, spacing=8)] + caravan(GATE, 0, 1, full=False))
fx(S(2, 1), 'impact'); fx(S(2, 1) + 0.2, 'cheers')
cut(S(2, 1) + 1.7, cam(2180, 40, 0.75, 0.8), night=0.12, set=dict(PRE, built7=g(S(2, 1) + 1.7, E(2, 1) + 0.3, 0, 900)))
fx(S(2, 1) + 1.75, 'pops'); fx(S(2, 1) + 2.3, 'pops')
t2 = S(2, 2) - 0.06
sh(t2, start[3] - 0.06, 40, 0, 1.4, 1.55, night=0.1, set=dict(BUILT, nightTint=WARM), crowds=[col('villager', 60, IN, 0.82, 0.95, 1.6, width=2, spacing=8)] + walk(t2, start[3]))
fx(S(2, 2), 'hooves'); fx(S(2, 2), 'horn')

# ================================================================== take 3 · the comment (exact text typed), Shanti, Nora, you lead
sh(start[3] - 0.06, S(3, 2) - 0.06, -60, 0, 0.75, 0.82, night=0.06, set=dict(BUILT), crowds=walk(start[3], S(3, 2), False))
cards.append({'type': 'mlc', 't0': round(S(3, 0) + 0.05, 2), 't1': round(S(3, 2) - 0.1, 2), 'y': 300, 'head': 'MOST LIKED COMMENT · @SHANTI.RY22 · 164 LIKES', 'text': 'A TEAM OF EXPLORATION'})
fx(S(3, 0) + 0.05, 'pop')
CTXT = "Day 2 of asking if we can make a team of exploration. I'm the vicecaptain and nora_mascaro the captain"
sh(S(3, 2) - 0.06, S(3, 5) - 0.06, -40, 30, 1.0, 1.1, night=0.06, set=dict(BUILT), crowds=walk(S(3, 2), S(3, 5), False))
cards.append({'type': 'comment', 't0': round(S(3, 2) - 0.06, 2), 't1': round(E(3, 4) + 0.35, 2), 'y': 330, 'user': 'shanti.ry22', 'likes': 164, 'text': CTXT,
              'typeAt': round(S(3, 2), 2), 'typing': round(E(3, 4) - 0.15 - S(3, 2), 2)})
def lead(t0, t1):                                      # where Shanti (left) and Nora (right) walk, mid-shot
    q = cpos(H((t0 + t1) / 2) + 16); return [q[0], q[1] - 3.5], [q[0], q[1] + 3.5]
a5, b5 = S(3, 5) - 0.06, S(3, 6) - 0.06; sp, np_ = lead(a5, b5)
sh(a5, b5, 16, 0, 4.4, 4.8, night=0.05, set=dict(BUILT), crowds=walk(a5, b5, False), labels=[lab(sp[0], sp[1], 14, 'SHANTI', '@SHANTI.RY22 · VICE-CAPTAIN', size=15)]); fx(S(3, 5), 'pop')
a6, b6 = b5, S(3, 7) - 0.06; sp, np_ = lead(a6, b6)
sh(a6, b6, 16, 0, 4.8, 5.2, night=0.05, set=dict(BUILT), crowds=walk(a6, b6, False), labels=[lab(np_[0], np_[1], 14, 'NORA', 'NORA_MASCARO · CAPTAIN', size=15)]); fx(S(3, 6), 'pop')
a7, b7 = b6, start[4] - 0.06; sp, np_ = lead(a7, b7)
sh(a7, b7, 0, 0, 2.6, 2.0, night=0.05, set=dict(BUILT), crowds=walk(a7, b7, False), labels=[lab(sp[0], sp[1] - 4, 14, 'SHANTI'), lab(np_[0], np_[1] + 4, 14, 'NORA')])
fx(S(3, 7), 'horn'); fx(S(3, 7), 'impact'); flash(S(3, 7), 0.3)

# ================================================================== take 4 · everybody can join, 200, the rider, the mage, the guards, the carts
a, b = start[4] - 0.06, S(4, 1) - 0.06
sh(a, b, -320, 0, 0.62, 0.7, night=0.06, set=dict(BUILT), crowds=walk(a, b)); fx(start[4], 'crowd')
a, b = b, S(4, 2) - 0.06
sh(a, b, -560, 0, 0.42, 0.36, night=0.06, set=dict(BUILT), crowds=walk(a, b)); fx(S(4, 1), 'impact'); fx(S(4, 1) + 0.1, 'cheers')
a, b = b, S(4, 4) - 0.06; m = cpos(H((a + b) / 2))
sh(a, b, -4, 0, 4.6, 5.0, night=0.06, set=dict(BUILT), crowds=walk(a, b, False), labels=[lab(m[0], m[1], 30, 'MIANDVEGAS', '@MIANDVEGAS · ON HORSEBACK', size=14)]); fx(S(4, 2), 'hooves')
a, b = b, S(4, 6) - 0.06; m = cpos(H((a + b) / 2), 80)
sh(a, b, -80, 0, 4.4, 4.8, night=0.1, set=dict(BUILT), crowds=walk(a, b, False),
   fx=[{'type': 'sparkle', 't0': 0.3, 'dur': 2.2, 'x0': m[0], 'y0': m[1], 'r': 50, 'n': 26}], labels=[lab(m[0], m[1], 26, 'DZIENTONIC', '@DZIENTONIC · TRACKING SPELLS', size=14)]); fx(S(4, 5), 'zap')
a, b = b, S(4, 8) - 0.06; m = cpos(H((a + b) / 2), 40)
sh(a, b, -40, 0, 3.6, 3.9, night=0.06, set=dict(BUILT), crowds=walk(a, b, False), labels=[lab(m[0], m[1], 26, 'RUDRADEI', '@RUDRADEI · THE GUARDS', size=14)]); fx(S(4, 7), 'march')
a, b = b, start[5] - 0.06
sh(a, b, -150, 0, 3.0, 2.6, night=0.06, set=dict(BUILT), crowds=walk(a, b, False)); fx(S(4, 8), 'creak'); fx(S(4, 9), 'clink')

# ================================================================== take 5 · EAST. across the river, over the hills, the deep forest, hours and hours   (time jumps forward, never back)
FX_ = D7['ford'][0]
cut(start[5] - 0.06, cam(2400, 0, 0.3, 0.34, x1=2700, punch=0.06), night=0.08, set=dict(BUILT, nightTint=WARM), crowds=caravan(2500, 150, 1.0)); fx(start[5], 'impact'); fx(start[5], 'horn')
cut(S(5, 1) - 0.06, cam(FX_ - 20, 0, 1.4, 1.6, x1=FX_ + 30), night=0.1, set=dict(BUILT, nightTint=WARM), crowds=caravan(FX_ + 20, 90, 1.5)); fx(S(5, 1), 'pour')
cut(S(5, 2) - 0.06, cam(6700, 30, 0.75, 0.85, x1=6850, y1=60), night=0.14, set=dict(BUILT, nightTint=GOLD), crowds=caravan(6800, 110, 1.4)); fx(S(5, 2), 'hooves')
cut(S(5, 3) - 0.06, cam(10300, 0, 2.0, 1.8, x1=10420), night=0.2, set=dict(BUILT, nightTint=GOLD), crowds=caravan(10450, 70, 1.9),
    fx=[{'type': 'birds', 't0': 0.2, 'dur': 2.2, 'x0': 10200, 'y0': 200, 'x1': 10700, 'y1': -200, 'h': 140, 'n': 6, 's': 3}]); fx(S(5, 3), 'growl_low')
cut(S(5, 4) - 0.06, cam(11300, 60, 0.2, 0.24, x1=12300), night=g(S(5, 4), TE(5) + 0.3, 0.22, 0.4), set=dict(BUILT, nightTint=GOLD, clouds=1), crowds=caravan(11500, 600, 2.6))
fx(S(5, 4), 'tick'); fx(S(5, 5), 'tick')

# ================================================================== take 6 · THEN... A MOUNTAIN. and between us and the mountain... NOTHING.
cut(start[6] - 0.06, cam(13250, 160, 1.4, 1.3), night=0.36, set=dict(CITY, nightTint=DUSK), crowds=caravan(13250, 40, 1.0)); fx(start[6], 'hush')
cut(S(6, 1) - 0.06, cam(DX, -700, 0.2, 0.3), night=0.34, shakes=[[0.05, 3]], set=dict(CITY, nightTint=DUSK)); fx(S(6, 1), 'boom'); flash(S(6, 1), 0.25)
cut(S(6, 2) - 0.06, cam(DX - 250, 230, 0.9, 1.1, x1=DX - 180, y1=200), night=0.38, set=dict(CITY, nightTint=DUSK), crowds=caravan(13860, 60, 1.6)); fx(S(6, 2), 'wind')
cut(S(6, 3) - 0.06, cam(DX + 100, 145, 2.4, 2.9, punch=0.06), night=0.4, set=dict(CITY, nightTint=DUSK)); fx(S(6, 3), 'impact')

# ================================================================== take 7 · A BRIDGE. rope and wood, over the abyss. one cart... two... don't look down   (carts turned to face the bridge)
BPATH = [[BX, 262], [BX, 214], [BX, 84], [BX, LEDGE_Y]]
WAIT = caravan(DX - 1, 0, 0.1)
ROT = -math.pi / 2
cut(start[7] - 0.06, cam(BX, 150, 1.25, 1.4, punch=0.06), night=0.42, set=dict(CITY, nightTint=DUSK, sway=0.6), crowds=WAIT); fx(start[7], 'impact'); fx(start[7] + 0.1, 'creak')
cut(S(7, 1) - 0.06, cam(BX, 150, 2.8, 3.1, y1=130), night=0.42, set=dict(CITY, nightTint=DUSK, sway=0.8)); fx(S(7, 1), 'creak')
cut(S(7, 2) - 0.06, cam(BX + 120, 150, 1.5, 1.2, x1=BX + 40), night=0.46, set=dict(CITY, nightTint=DUSK, sway=0.8), crowds=WAIT); fx(S(7, 2), 'wind')
cut(S(7, 3) - 0.06, cam(BX, 200, 2.0, 2.2), night=0.46, set=dict(CITY, nightTint=DUSK, sway=1.0), crowds=[col('cart', 1, BPATH, 0.12, 0.3, 1.2, width=1, rot=ROT)] + WAIT); fx(S(7, 3), 'creak')
cut(S(7, 4) - 0.06, cam(BX, 160, 2.2, 2.4), night=0.46, set=dict(CITY, nightTint=DUSK, sway=1.0), crowds=[col('cart', 2, BPATH, 0.42, 0.6, 1.0, width=1, spacing=40, rot=ROT)]); fx(S(7, 4), 'creak')
cut(S(7, 5) - 0.06, cam(BX, 150, 3.4, 1.6), night=0.5, shakes=[[0.1, 4]], set=dict(CITY, nightTint=DUSK, sway=1.4), crowds=[col('cart', 2, BPATH, 0.6, 0.66, 1.0, width=1, spacing=40, rot=ROT)]); fx(S(7, 5), 'whoosh'); fx(S(7, 5) + 0.1, 'wind')

# ================================================================== take 8 · on the other side: doors of iron, fires inside the rock, a city carved in the mountain
ARR = [[BX, 84], [BX, 70], [BX, 40]]
LEDGE_CROWD = [blk('villager', 120, BX - 90, 62, 160, 40, moving=False), blk('villager', 70, BX + 110, 62, 120, 40, moving=False), blk('cart', 8, BX + 200, 70, 70, 30, rot=ROT)]
cut(start[8] - 0.06, cam(BX, 120, 1.0, 0.9), night=0.5, set=dict(CITY, nightTint=DUSK), crowds=[col('villager', 30, BPATH, 0.5, 0.95, 2.0, width=2, spacing=8)] + LEDGE_CROWD[:1])
cut(S(8, 1) - 0.06, cam(DX, -12, 3.0, 3.4, punch=0.06), night=0.54, set=dict(CITY, nightTint=DUSK)); fx(S(8, 1), 'impact'); fx(S(8, 1) + 0.1, 'anvil')
cut(S(8, 2) - 0.06, cam(DX + 110, -30, 2.4, 2.6, x1=DX - 110), night=0.62, set=dict(CITY, nightTint=DUSK)); fx(S(8, 2), 'anvil')
cut(S(8, 3) - 0.06, cam(DX, 10, 1.3, 1.0, y1=40), night=0.62, set=dict(CITY, nightTint=DUSK), crowds=LEDGE_CROWD)
cut(S(8, 4) - 0.06, cam(DX, -420, 0.3, 0.42, y1=-200), night=0.6, set=dict(CITY, nightTint=DUSK)); fx(S(8, 4), 'boom')

# ================================================================== take 9 · on the walls: crossbows, hundreds, all pointed at us
XB = [blk('xbow', 60, DX, 2, 500, 2, z=92, aim=1, moving=False), blk('xbow', 40, DX, 2, 360, 2, z=82, aim=1, moving=False)]
cut(start[9] - 0.06, cam(DX - 160, -60, 2.6, 2.8, x1=DX - 60), night=0.64, set=dict(CITY, nightTint=DUSK), crowds=XB)
cut(S(9, 1) - 0.06, cam(DX - 60, -66, 4.4, 5.0, punch=0.05), night=0.64, shakes=[[0.05, 3]], set=dict(CITY, nightTint=DUSK), crowds=XB); fx(S(9, 1), 'crossbow'); fx(S(9, 1), 'impact')
cut(S(9, 2) - 0.06, cam(DX, -10, 1.3, 1.45, punch=0.05), night=0.64, set=dict(CITY, nightTint=DUSK), crowds=XB + LEDGE_CROWD); fx(S(9, 2), 'crossbow')
cut(S(9, 3) - 0.06, cam(DX, -40, 1.8, 2.4, y1=20), night=0.64, set=dict(CITY, nightTint=DUSK), crowds=XB + LEDGE_CROWD); fx(S(9, 3), 'hush')
cut(S(9, 4) - 0.06, cam(BX - 90, 62, 3.6, 4.2), night=0.64, set=dict(CITY, nightTint=DUSK), crowds=XB + LEDGE_CROWD); fx(S(9, 4), 'growl_low')

# ================================================================== take 10 · SHIELDS! wait... the doors are opening! dwarves! a whole people of the forge! (the spectacle)
SHIELD = blk('knight', 20, DX, 36, 180, 8, moving=False)
cut(start[10] - 0.06, cam(DX, 30, 3.0, 3.3, punch=0.05), night=0.64, spectacle=True, shake=5, set=dict(CITY, nightTint=DUSK), crowds=XB + [SHIELD] + LEDGE_CROWD)
fx(start[10], 'clash'); fx(start[10] + 0.05, 'impact'); flash(start[10] + 0.02, 0.35)
cut(S(10, 1) - 0.06, cam(DX, -6, 2.6, 2.8), night=0.66, set=dict(CITY, nightTint=DUSK), crowds=XB + [SHIELD]); fx(S(10, 1), 'hush')
op0 = S(10, 2) - 0.06
cut(op0, cam(DX, -12, 2.8, 2.0), night=0.66, shakes=[[0.1, 5], [1.0, 3]], set=dict(CITY, nightTint=DUSK, doors=g(op0, S(10, 3), 0, 1, 'inOut'), runes=g(op0, S(10, 3), 0, 1)), crowds=XB + [SHIELD])
fx(op0, 'door'); fx(op0 + 0.05, 'riser')
DW = [[DX, 4], [DX, 30], [DX, 60]]
cut(S(10, 3) - 0.06, cam(DX, 0, 2.4, 2.7, punch=0.05), night=0.66, shake=6, set=dict(CITY, nightTint=DUSK, doors=1, runes=1), crowds=XB + [SHIELD, col('dwarf', 40, [[DX, -6], [DX, 30]], 0.0, 0.9, 1.6, width=4, spacing=7)])
fx(S(10, 3), 'boom'); fx(S(10, 3) + 0.05, 'horn'); flash(S(10, 3), 0.7)
DW_SPREAD = [blk('dwarf', 90, DX - 70, 20, 90, 20, moving=True), blk('dwarf', 90, DX + 70, 20, 90, 20, moving=True)]
cut(S(10, 4) - 0.06, cam(DX, 20, 1.3, 1.0, y1=-10), night=0.66, set=dict(CITY, nightTint=DUSK, doors=1, runes=1), crowds=XB + DW_SPREAD + LEDGE_CROWD,
    fx=[{'type': 'sparkle', 't0': 0, 'dur': 2.0, 'x0': DX, 'y0': 10, 'r': 60, 'n': 30}])
fx(S(10, 4), 'anvil'); fx(S(10, 4) + 0.1, 'crowd')

# ================================================================== take 11 · the king, our banner, "Dragon.", they've been waiting for us, 18,391 of us, 93 days left
KING = [pts('king', [[DX, 26]])]; BANNER = [pts('banner', [[DX - 8, 50]])]
W11 = dict(CITY, nightTint=DUSK, doors=1, runes=1)
cut(start[11] - 0.06, cam(DX, 50, 4.0, 4.6), night=0.68, set=W11, crowds=KING + BANNER + DW_SPREAD, labels=[lab(DX, 26, 34, 'THE DWARF KING', size=14)]); fx(start[11], 'horn')
cut(S(11, 1) - 0.06, cam(DX - 4, 62, 6.0, 6.6), night=0.68, set=W11, crowds=KING + BANNER); fx(S(11, 1), 'whoosh')
cut(S(11, 2) - 0.06, cam(DX, 46, 7.0, 7.8), night=0.7, set=W11, crowds=KING + BANNER); fx(S(11, 2), 'hush')
dr = S(11, 3) - 0.06
cut(dr, cam(DX, 34, 3.2, 3.6, punch=0.06), night=0.7, shake=6, set=dict(W11, runes=g(dr, dr + 0.4, 1, 1.0)), crowds=KING + BANNER); fx(S(11, 3), 'boom'); fx(S(11, 3), 'growl'); flash(S(11, 3), 0.5)
cut(S(11, 4) - 0.06, cam(DX, -20, 2.0, 1.4), night=0.72, set=W11, crowds=KING + BANNER + DW_SPREAD); fx(S(11, 4), 'growl_low')
cut(S(11, 5) - 0.06, cam(DX, 40, 0.5, 0.42), night=0.74, set=W11, crowds=KING + BANNER + DW_SPREAD + LEDGE_CROWD); fx(S(11, 5), 'hush')
TICK = S(11, 6) + 0.3
cut(S(11, 6) - 0.06, cam(0, 150, 0.2, 0.22), night=0.76, set=dict(W11, windows=0.4)); fx(TICK, 'tick')

# ================================================================== take 12 · same rules, you decide, Day 8 starts now + end card
cut(start[12] - 0.06, cam(0, 150, 0.2, 0.235), night=0.6, noHud=True, set=dict(W11, windows=0.35))
cards.append({'type': 'rules', 't0': round(S(12, 0) - 0.05, 2), 't1': round(S(12, 5) - 0.06, 2), 'y': 300, 's2': 'MOST-LIKED COMMENT WINS · DAY 8'})
cut(S(12, 5) - 0.06, cam(DX, -150, 0.42, 0.38), night=0.66, noHud=True, set=W11)
cards.append({'type': 'vote', 't0': round(S(12, 5) - 0.06, 2), 't1': round(VOICE_END + 0.05, 2), 'y': 330})
cut(S(12, 8) - 0.06, cam(DX, 10, 2.6, 3.0), night=0.72, noHud=True, set=W11, crowds=KING + DW_SPREAD)
fx(S(12, 0), 'pop'); fx(S(12, 5), 'impact'); fx(S(12, 9), 'boom'); flash(S(12, 9))
cut(round(VOICE_END + 0.1, 2), cam(DX, -150, 0.38, 0.4), night=0.66, noHud=True, set=W11)
cards.append({'type': 'endcard', 't0': round(VOICE_END + 0.1, 2), 't1': D + 0.5, 'y': 330, 'text': 'DAY 8', 'pill': 'FOLLOW FOR DAY 8'})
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
    nv = kw.get('night')
    if isinstance(nv, tuple) and nv[0] == 'ramp':
        _, a0, a1, v0, v1, e = nv; kw['night'] = [[round(max(0, a0 - t0), 3), v0], [round(max(0.01, a1 - t0), 3), v1, e]]
    s['set'] = st; s.update(kw); shots.append(s)
SPEC = [s['t0'] for s in shots if s.get('spectacle')][0]

ep = {
    'name': 'Infinite Wood · Day 7 · The expedition', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.5,
    'data': {'close': '../data/c7.json', 'day5': '../data/day5.json', 'day6': '../data/day6.json', 'day7': '../data/day7.json'}, 'set': dict(BUILT),
    'title': {'t0': 0.0, 'out': round(S(1, 1) - 0.1, 2), 'text': 'DAY 7', 'y': 300},
    'hud': {'from': round(S(1, 1) - 0.06, 2), 'to': round(start[12] - 0.06, 2), 'day': 7,
            'clock': [[S(1, 1), '5:50 AM'], [start[2], '6:10 AM'], [start[3], '6:40 AM'], [start[4], '7:00 AM'], [start[5], '9:00 AM'], [S(5, 4), '2:00 PM'], [TE(5), '6:30 PM'],
                      [start[6], '6:50 PM'], [start[8], '7:40 PM'], [start[10], '8:05 PM'], [start[11], '8:20 PM'], [start[12], '11:59 PM']],
            'villagers': [[0, 17491], [S(2, 1) + 0.3, 17491], [S(2, 1) + 1.7, 18391]], 'houses': [[0, 17705], [S(2, 1) + 1.7, 17705], [E(2, 1) + 0.3, 18605]],
            'dragon': [[0, 94], [TICK, 94], [TICK + 0.1, 93]], 'dragonPulse': [round(TICK + 0.1, 2)], 'rules': [[0, 5]],
            'deltas': [{'t0': round(S(2, 1) + 0.4, 2), 'text': '+900', 'color': '#ffd43b'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 100, 'key': 'D', 'sections': [[0, 'hook'], [round(start[2] - 0.06, 2), 'rise'], [round(start[5] - 0.06, 2), 'calm'], [round(start[6] - 0.06, 2), 'silence'],
                                                              [round(start[8] - 0.06, 2), 'sad'], [round(start[10] - 0.06, 2), 'battle'], [round(start[11] - 0.06, 2), 'silence'], [round(start[12] - 0.06, 2), 'end']]},
              'sfx': sorted(sfx), 'voice': [[f'voice/tight-{k:02d}.wav', start[k]] for k in range(1, 13)]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), f'· spectacle at {SPEC:.1f} s ({100 * SPEC / D:.0f}%)')
for k in range(1, 13): print(f'take {k:2d} @ {start[k]:6.2f}')
