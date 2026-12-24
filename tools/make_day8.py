"""Infinite Wood · Day 8 — "The library / the hall of the dragon", cut on the voice (12 ElevenLabs takes in episodes/day8/voice).
Numbers: 19,800 subscribers (+600), villagers 18,391 -> 18,991, houses 18,605 -> 19,205, no deaths, Dragon King 93 -> 92, 5 rules.
Top comment: @nicolboyblue, 145 likes. Assistants: @macmitchell1234, @shreyanshu_2013. Captain @nora_mascaro, vice-captain @shanti.ry22, rider @miandvegas.
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'day8')
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
D7 = json.load(open(os.path.join(ROOT, 'data', 'day7.json')))
ROAD = D7['road']; BR = D7['bridge']; DOOR = D7['doors']; CL = D7['cliff']; MT = D7['mountain']
BX = BR['x']; DX = DOOR['x']
DAWN = [0.95, 0.70, 0.62]; GOLD = [1.0, 0.70, 0.46]; WARM = [1.0, 0.88, 0.74]; DUSK = [0.85, 0.55, 0.50]
BASE = {'wallStone': 1, 'founderStone': 1, 'forgeStone': 1, 'kitchenStone': 1, 'campStone': 1, 'clouds': 0.5, 'cathedral': 1, 'rose': 1, 'crushN': 113, 'print3': 1}
PRE = dict(BASE, built7=0)
BUILT = dict(BASE, built7=900)
CITY = dict(BUILT, doors=0, runes=0, sway=0.4)

GAP = {1: 0.25, 2: 0.3, 3: 0.3, 4: 0.35, 5: 0.45, 6: 0.3, 7: 0.25, 8: 0.25, 9: 0.3, 10: 0.3, 11: 0.35, 12: 0.0}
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
# the long take-4 phrase: three captions, one per material
_a = S(4, 3) - 0.04; _b = S(4, 4) - 0.04; caps[:] = [c for c in caps if not (_a - 0.01 <= c['t0'] < _b)]
for _i, _tx in enumerate(['THREE WINGS\nOF *STONE*...', 'A ROOF\nOF *COPPER*...', 'A PYRAMID\nOF *GLASS*...']):
    caps.append({'t0': round(_a + (_b - _a) * _i / 3, 2), 't1': round(_a + (_b - _a) * (_i + 1) / 3, 2), 'text': _tx})
caps.sort(key=lambda c: c['t0'])
D8 = json.load(open(os.path.join(ROOT, 'data', 'day8.json')))
LB = D8['library']; HA = D8['hall']; HX, HY = HA['x'], HA['y']
LA, LBB, LC = LB['A'], LB['B'], LB['C']; LCX, LCY = (LA[0] + LBB[0] + LC[0]) / 3, (LA[1] + LBB[1] + LC[1]) / 3
TW = LB['tower']
PORCH = [585, 772]                                  # outside the entrance porch (south-west face)
NIGHTV = [0.55, 0.62, 0.95]
B7 = dict(BASE, built7=900)
PRE8 = dict(B7, built8=0, lib=0, glass=0, tower=0, scope=-2.2)
B8 = dict(B7, built8=600)
LIBDONE = dict(B8, lib=1, glass=1, tower=1, scope=-0.9)
CITY8 = dict(B8, doors=1, runes=1, sway=0.4)
HALL = dict(B8, fresco=0, skullGlow=0, bookGlow=0.6, bookOn=1, runes8=1, torches=1, nightTint=[0.78, 0.52, 0.36])
SCH = lambda pts_, **kw: pts('scholar', pts_, **kw)
NICO = dict(robe=[0.16, 0.30, 0.66], bookCol=[0.70, 0.55, 0.20])
def librarians(lantern=False):
    return [SCH([[PORCH[0], PORCH[1]]], **NICO, lantern=lantern), SCH([[PORCH[0] - 14, PORCH[1] + 6]], robe=[0.42, 0.28, 0.16], lantern=lantern),
            SCH([[PORCH[0] + 13, PORCH[1] + 8]], robe=[0.20, 0.40, 0.26], lantern=lantern), pts('gbanner', [[PORCH[0] - 26, PORCH[1] - 4]])]
# the expedition at the dwarf gate (continuity with the end of Day 7: the king on the ledge, the dwarves on both sides, our people on the ledge)
KING0 = [DX, 26]
EXP_LEDGE = [blk('villager', 110, DX - 90, 64, 150, 36, moving=False), blk('villager', 60, DX + 110, 64, 110, 36, moving=False),
             pts('villager', [[DX - 12, 50]]), pts('villager', [[DX - 4, 52]]), pts('banner', [[DX - 22, 52]])]
DWARVES = [blk('dwarf', 70, DX - 75, 18, 70, 20, moving=False), blk('dwarf', 70, DX + 75, 18, 70, 20, moving=False)]
INTO = [[DX - 90, 72], [DX - 20, 56], [DX, 30], [DX, -40]]
HALLP = [[HX, 640], [HX, 460], [HX, -200]]
LINE_DW = [blk('dwarf', 44, HX - 92, 130, 12, 560, moving=False), blk('dwarf', 44, HX + 92, 130, 12, 560, moving=False)]
TOME_L = pts('tome', [[HA['lectern'][0], HA['lectern'][1] + 1]], z=26)

# ================================================================== take 1 · DAY 8. 19,800 OF YOU! TODAY... WE FINALLY LEARN... THE TRUTH ABOUT THE DRAGON.   (hook, no spoiler)
cut(0.0, cam(HA['skull'][0], HA['skull'][1] - 30, 2.6, 3.1), night=0.74, set=dict(HALL, skullGlow=g(0.2, 1.4, 0, 1), bookOn=0)); fx(0.0, 'impact'); fx(0.3, 'growl_low')
cut(S(1, 1) - 0.06, cam(300, 200, 0.16, 0.2, x1=450, y1=300), wide=True, night=0.25, set=dict(PRE8, nightTint=DAWN, clouds=0.9),
    fx=[{'type': 'birds', 't0': 0.0, 'dur': 3.0, 'x0': -600, 'y0': 500, 'x1': 900, 'y1': -400, 'h': 260, 'n': 9, 's': 4}])
cards.append({'type': 'mlc', 't0': round(S(1, 1) + 0.25, 2), 't1': round(S(1, 2) - 0.06, 2), 'y': 285, 'text': 'A LIBRARY'}); fx(S(1, 1) - 0.06, 'whoosh'); fx(S(1, 1) + 0.25, 'pop')
cut(S(1, 2) - 0.06, cam(LCX, LCY + 40, 0.9, 1.15), night=0.22, set=dict(PRE8, nightTint=DAWN)); fx(S(1, 2) - 0.06, 'whoosh')   # the empty lawn of the south-east
cut(S(1, 3) - 0.06, cam(DX, 20, 2.6, 3.0), night=0.2, set=dict(CITY8, nightTint=DAWN), crowds=DWARVES + [pts('king', [KING0])] + EXP_LEDGE)
cut(S(1, 4) - 0.06, cam(HX + 60, HY - 610, 1.7, 2.0, punch=0.06), night=0.72, set=dict(HALL, fresco=1)); fx(S(1, 4), 'boom'); flash(S(1, 4), 0.35)

# ================================================================== take 2 · THIS MORNING? 600 NEW VILLAGERS. 600 NEW HOUSES! AND A LOT OF BOOKS.
cut(start[2] - 0.06, cam(0, 200, 0.22, 0.26), night=0.18, set=dict(PRE8, nightTint=DAWN)); fx(start[2], 'crowd')
b0, b1 = S(2, 1) + 0.2, E(2, 1) - 0.2
cut(S(2, 1) - 0.06, cam(-1200, -1800, 0.55, 0.62, x1=-600, y1=-2050), night=0.12, set=dict(PRE8, nightTint=WARM, built8=g(b0, b1, 0, 600))); fx(S(2, 1), 'impact'); fx(S(2, 1) + 0.4, 'pops'); fx(S(2, 1) + 1.6, 'pops'); fx(S(2, 1) + 2.8, 'pops')
BOOKS = [[1060, 1060], [882, 882], [800, 830], [700, 790]]
cut(S(2, 2) - 0.06, cam(820, 860, 1.4, 1.6, x1=760, y1=820), night=0.1, set=dict(B8, lib=0, glass=0, tower=0),
    crowds=[col('cart', 4, BOOKS, 0.15, 0.55, 2.0, width=1, spacing=30, face='fwd'), col('scholar', 6, BOOKS, 0.05, 0.40, 2.0, width=2, spacing=8)]); fx(S(2, 2), 'creak'); fx(S(2, 2) + 0.3, 'hooves')

# ================================================================== take 3 · the comment, Nicolboyblue, Day 7? not anymore
cut(start[3] - 0.06, cam(LCX, LCY, 0.6, 0.66), night=0.06, set=dict(B8, lib=0), crowds=librarians())
cards.append({'type': 'mlc', 't0': round(S(3, 0) + 0.05, 2), 't1': round(S(3, 2) - 0.1, 2), 'y': 300, 'head': 'MOST LIKED COMMENT · @NICOLBOYBLUE · 145 LIKES', 'text': 'A LIBRARY'}); fx(S(3, 0) + 0.05, 'pop')
CTXT = "Day 7 of asking to be a librarian that studys the dragon and new technologies with a library and a librarian guild"
cut(S(3, 2) - 0.06, cam(LCX - 40, LCY + 40, 1.0, 1.12), night=0.06, set=dict(B8, lib=0), crowds=librarians())
cards.append({'type': 'comment', 't0': round(S(3, 2) - 0.06, 2), 't1': round(E(3, 4) + 0.35, 2), 'y': 330, 'user': 'nicolboyblue', 'likes': 145, 'text': CTXT,
              'typeAt': round(S(3, 2), 2), 'typing': round(E(3, 4) - 0.15 - S(3, 2), 2)})
cut(S(3, 5) - 0.06, cam(PORCH[0], PORCH[1] - 6, 4.6, 5.0), night=0.05, set=dict(B8, lib=0), crowds=librarians(), labels=[lab(PORCH[0], PORCH[1], 16, 'NICOLBOYBLUE', '@NICOLBOYBLUE', size=15)]); fx(S(3, 5), 'pop')
cut(S(3, 6) - 0.06, cam(PORCH[0], PORCH[1] - 6, 5.2, 5.4), night=0.05, set=dict(B8, lib=0), crowds=librarians())
cut(S(3, 7) - 0.06, cam(PORCH[0], PORCH[1] - 6, 3.0, 2.4, punch=0.06), night=0.05, set=dict(B8, lib=0), crowds=librarians()); fx(S(3, 7), 'impact'); flash(S(3, 7), 0.3)

# ================================================================== take 4 · we build a library, south-east, a triangle, stone / copper / glass, the tip, a telescope, pointed at the sky
a, b = start[4] - 0.06, S(4, 1) - 0.06
cut(a, cam(LCX, LCY + 30, 1.1, 1.0, punch=0.06), night=0.05, shake=3, set=dict(B8, lib=g(a + 0.3, b + 0.3, 0, 0.35), glass=0, tower=0),
    fx=[{'type': 'dust', 't0': 0.3, 'dur': 2.0, 'x0': LCX, 'y0': LCY, 'r': 120}]); fx(S(4, 0) + 0.8, 'hammer'); fx(S(4, 0) + 1.2, 'stone'); fx(S(4, 0), 'impact')
cut(S(4, 1) - 0.06, cam(200, 600, 0.3, 0.36, x1=420, y1=700), night=0.05, set=dict(B8, lib=g(S(4, 1), S(4, 2), 0.35, 0.45), glass=0, tower=0))
cut(S(4, 2) - 0.06, cam(LCX, LCY, 1.4, 1.2), night=0.05, set=dict(B8, lib=g(S(4, 2), S(4, 3), 0.45, 0.55), glass=0, tower=0)); fx(S(4, 2), 'stone')
w0, w1 = S(4, 3) - 0.06, S(4, 4) - 0.06; wm = w0 + (w1 - w0) * 0.4
cut(w0, cam(LCX, LCY + 20, 1.6, 1.3, x1=LCX + 10), night=0.05, set=dict(B8, lib=g(w0, wm, 0.55, 1.0), glass=g(wm + 0.4, w1 - 0.2, 0, 1), tower=0.0))
fx(w0 + 0.2, 'hammer'); fx(wm - 0.3, 'clink'); fx(wm + 0.5, 'chime'); fx(w1 - 0.6, 'sparkle' if False else 'chime')
cut(S(4, 4) - 0.06, cam(TW['x'], TW['y'], 2.2, 2.6), night=0.05, set=dict(B8, lib=1, glass=1, tower=g(S(4, 4), S(4, 5) + 0.2, 0, 1)), fx=[{'type': 'dust', 't0': 0.0, 'dur': 1.4, 'x0': TW['x'], 'y0': TW['y'], 'r': 40}]); fx(S(4, 4), 'stone')
cut(S(4, 5) - 0.06, cam(TW['x'], TW['y'] - 40, 3.6, 4.2, punch=0.06), night=0.05, set=dict(B8, lib=1, glass=1, tower=1, scope=-2.2)); fx(S(4, 5), 'impact'); fx(S(4, 5) + 0.1, 'creak')
cut(S(4, 6) - 0.06, cam(TW['x'], TW['y'] - 40, 3.4, 2.6), night=0.05, set=dict(LIBDONE, scope=g(S(4, 6), E(4, 6), -2.2, -0.9, 'inOut')),
    fx=[{'type': 'sparkle', 't0': 0.5, 'dur': 1.4, 'x0': TW['x'] + 20, 'y0': TW['y'] - 60, 'r': 24, 'n': 14}]); fx(S(4, 6) + 0.2, 'creak'); fx(E(4, 6) - 0.2, 'chime')

# ================================================================== take 5 · Nicolboyblue head librarian, Macmitchell, Shreyanshu, the Librarian Guild is born
cut(start[5] - 0.06, cam(PORCH[0], PORCH[1] - 6, 4.2, 4.6), night=0.05, set=LIBDONE, crowds=librarians(), labels=[lab(PORCH[0], PORCH[1], 16, 'NICOLBOYBLUE', '@NICOLBOYBLUE · HEAD LIBRARIAN', size=15)]); fx(start[5], 'pop')
cut(S(5, 2) - 0.06, cam(PORCH[0] - 14, PORCH[1], 5.0, 5.3), night=0.05, set=LIBDONE, crowds=librarians(), labels=[lab(PORCH[0] - 14, PORCH[1] + 6, 16, 'MACMITCHELL', '@MACMITCHELL1234 · ASSISTANT', size=14)]); fx(S(5, 2), 'pop')
cut(S(5, 3) - 0.06, cam(PORCH[0] + 13, PORCH[1] + 2, 5.0, 5.3), night=0.05, set=LIBDONE, crowds=librarians(), labels=[lab(PORCH[0] + 13, PORCH[1] + 8, 16, 'SHREYANSHU', '@SHREYANSHU_2013 · ASSISTANT', size=14)]); fx(S(5, 3), 'pop')
cut(S(5, 4) - 0.06, cam(PORCH[0], PORCH[1], 3.2, 3.0), night=0.05, set=LIBDONE, crowds=librarians(),
    labels=[lab(PORCH[0], PORCH[1], 16, 'NICOLBOYBLUE'), lab(PORCH[0] - 14, PORCH[1] + 6, 16, 'MACMITCHELL'), lab(PORCH[0] + 13, PORCH[1] + 8, 16, 'SHREYANSHU')])
cut(S(5, 5) - 0.06, cam(LCX - 20, LCY + 30, 1.6, 1.15, punch=0.06), night=0.05, set=LIBDONE, crowds=librarians() + [blk('scholar', 30, PORCH[0] - 30, PORCH[1] + 40, 90, 40, moving=False), blk('villager', 60, PORCH[0] + 20, PORCH[1] + 100, 160, 60, moving=False)],
    fx=[{'type': 'sparkle', 't0': 0.3, 'dur': 2.0, 'x0': PORCH[0] - 26, 'y0': PORCH[1] - 4, 'r': 40, 'n': 30}])
cards.append({'type': 'pill', 't0': round(S(5, 5) + 0.2, 2), 't1': round(start[6] - 0.1, 2), 'y': 300, 'sub': 'NEW GUILD FOUNDED', 'text': 'THE LIBRARIAN GUILD', 'color': '#ffd43b'})
fx(S(5, 5), 'cheers'); fx(S(5, 5), 'impact'); flash(S(5, 5), 0.3)

# ================================================================== take 6 · MEANWHILE... IN THE EAST. the dwarf king looks at us, turns around, and says: "Follow me."
cut(start[6] - 0.06, cam(DX, -700, 0.2, 0.26), night=0.18, set=dict(CITY8, nightTint=DAWN)); fx(start[6], 'whoosh'); fx(start[6] + 0.1, 'wind')
cut(S(6, 1) - 0.06, cam(DX, 20, 1.0, 1.15), night=0.18, set=dict(CITY8, nightTint=DAWN), crowds=DWARVES + [pts('king', [KING0])] + EXP_LEDGE)
cut(S(6, 2) - 0.06, cam(DX, 48, 4.4, 5.0), night=0.18, set=dict(CITY8, nightTint=DAWN), crowds=DWARVES + [pts('king', [KING0])] + EXP_LEDGE); fx(S(6, 2), 'hush')
k0 = S(6, 3) - 0.06
cut(k0, cam(DX, 40, 3.6, 3.4), night=0.18, set=dict(CITY8, nightTint=DAWN), crowds=DWARVES + [col('king', 1, [[DX, 26], [DX, 14]], 0, 1, 1.0, width=1, moving=True)] + EXP_LEDGE); fx(k0 + 0.1, 'march')
cut(S(6, 4) - 0.06, cam(DX, 30, 4.2, 4.6), night=0.2, set=dict(CITY8, nightTint=DAWN), crowds=DWARVES + [pts('king', [[DX, 14]])] + EXP_LEDGE)
cut(S(6, 5) - 0.06, cam(DX, 30, 2.6, 2.3, punch=0.05), night=0.2, set=dict(CITY8, nightTint=DAWN), crowds=DWARVES + [col('king', 1, [[DX, 14], [DX, -30]], 0, 0.6, 1.4, width=1, moving=True)] + EXP_LEDGE); fx(S(6, 5), 'horn')

# ================================================================== take 7 · inside the mountain (we see them go in), stairs of stone, rivers of fire, a hall so big we can't see the roof
a, b = start[7] - 0.06, S(7, 1) - 0.06
cut(a, cam(DX - 30, 40, 2.2, 2.5, x1=DX - 10), night=0.22, set=dict(CITY8, nightTint=DAWN), crowds=DWARVES + [col('villager', 120, INTO, 0.55, 1.0, b - a, width=3, spacing=8, moving=True), col('banner', 1, INTO, 0.7, 1.0, b - a, width=1, moving=True)])
fx(a, 'crowd'); fx(a + 0.4, 'door')
a, b = S(7, 1) - 0.06, S(7, 2) - 0.06
cut(a, cam(HX, 520, 1.6, 1.9, y1=470), night=0.72, set=HALL, crowds=[col('villager', 160, HALLP, 0.05, 0.25, b - a, width=4, spacing=8, moving=True), col('king', 1, HALLP, 0.28, 0.48, b - a, width=1, moving=True)]); fx(a, 'march')
a, b = S(7, 2) - 0.06, S(7, 3) - 0.06
cut(a, cam(HX + HA['lava'], 200, 2.4, 2.8, y1=120), night=0.72, set=HALL, shakes=[[0.1, 2]]); fx(a, 'pour'); fx(a + 0.1, 'roar')
a, b = S(7, 3) - 0.06, S(7, 5) - 0.06
cut(a, cam(HX, 200, 0.9, 0.5, y1=0), night=0.72, set=HALL, crowds=LINE_DW + [col('villager', 160, HALLP, 0.25, 0.45, b - a, width=4, spacing=8, moving=True), col('king', 1, HALLP, 0.5, 0.62, b - a, width=1, moving=True)]); fx(a, 'hush')
a, b = S(7, 5) - 0.06, start[8] - 0.06
cut(a, cam(HX - 190, 60, 2.2, 1.4, y1=-120), night=0.74, set=HALL, crowds=LINE_DW + [col('villager', 160, HALLP, 0.45, 0.55, b - a, width=4, spacing=8, moving=True)]); fx(a, 'growl_low')

# ================================================================== take 8 · on the wall: a painting, a city of dwarves, and the dragon burning it   (the spectacle)
FRY = HY - HA['n'] - 130
a = start[8] - 0.06
cut(a, cam(HX, FRY + 120, 0.8, 0.9), night=0.76, set=dict(HALL, fresco=0), crowds=LINE_DW)
a = S(8, 1) - 0.06
cut(a, cam(HX, FRY + 5, 1.2, 1.35), night=0.76, set=dict(HALL, fresco=g(a, a + 1.0, 0, 1)), spectacle=True); fx(a, 'whoosh'); fx(a + 0.2, 'pops')
a = S(8, 2) - 0.06
cut(a, cam(HX - 100, FRY + 10, 1.8, 2.0, x1=HX - 50), night=0.74, set=dict(HALL, fresco=1)); fx(a, 'anvil')
a = S(8, 3) - 0.06
cut(a, cam(HX + 100, FRY - 25, 2.0, 1.8, punch=0.06), night=0.74, shakes=[[0.1, 4]], set=dict(HALL, fresco=1)); fx(a, 'roar'); fx(a, 'impact')
a = S(8, 4) - 0.06
cut(a, cam(HX - 40, FRY + 5, 1.6, 1.3), night=0.72, shake=7, set=dict(HALL, fresco=1)); fx(a, 'boom'); fx(a + 0.05, 'thunder'); flash(a + 0.05, 0.6)

# ================================================================== take 9 · and in the rock... a skull. a dragon skull. and this one... was small.
SK = HA['skull']
cut(start[9] - 0.06, cam(SK[0], SK[1] - 120, 1.6, 2.0, y1=SK[1] - 60), night=0.74, set=dict(HALL, fresco=1)); fx(start[9], 'hush')
cut(S(9, 1) - 0.06, cam(SK[0], SK[1] - 30, 2.4, 2.7, punch=0.05), night=0.74, set=dict(HALL, fresco=1)); fx(S(9, 1), 'impact')
cut(S(9, 2) - 0.06, cam(SK[0], SK[1] + 60, 1.1, 0.95), night=0.72, set=dict(HALL, fresco=1), crowds=LINE_DW + [blk('villager', 140, SK[0] - 120, SK[1] + 300, 140, 160, moving=False), pts('king', [[SK[0] - 80, SK[1] + 190]])]); fx(S(9, 2), 'boom')
cut(S(9, 3) - 0.06, cam(SK[0], SK[1] - 20, 2.6, 3.6), night=0.76, set=dict(HALL, fresco=1)); fx(S(9, 3), 'growl_low')
cut(S(9, 4) - 0.06, cam(SK[0], SK[1] - 20, 4.2, 4.8, punch=0.06), night=0.76, shake=4, set=dict(HALL, fresco=1, skullGlow=g(S(9, 4), S(9, 4) + 0.4, 0, 1))); fx(S(9, 4), 'growl'); fx(S(9, 4), 'boom')

# ================================================================== take 10 · the king gives Nora and Shanti a book, very old, everything they know about the dragon. Miandvegas! Ride! Take it to the library!
LX, LY = HA['lectern']
GIVE = [pts('king', [[LX + 18, LY + 6]]), pts('villager', [[LX - 10, LY + 30]]), pts('villager', [[LX + 6, LY + 32]])]
cut(start[10] - 0.06, cam(LX, LY + 4, 3.4, 3.8), night=0.72, set=dict(HALL, fresco=1, bookGlow=1), crowds=GIVE,
    labels=[lab(LX - 10, LY + 30, 16, 'NORA', '@NORA_MASCARO · CAPTAIN', size=13, t0=0.6), lab(LX + 6, LY + 32, 16, 'SHANTI', '@SHANTI.RY22 · VICE-CAPTAIN', size=13, t0=1.0)])
cut(S(10, 1) - 0.06, cam(LX, LY + 4, 4.4, 4.8, punch=0.05), night=0.72, set=dict(HALL, fresco=1, bookGlow=1.2), crowds=GIVE); fx(S(10, 1), 'chime')
cut(S(10, 2) - 0.06, cam(LX, LY + 4, 4.8, 5.2), night=0.72, set=dict(HALL, fresco=1, bookGlow=1), crowds=GIVE)
cut(S(10, 3) - 0.06, cam(LX, LY + 10, 3.6, 3.0), night=0.72, set=dict(HALL, fresco=1, bookOn=0), crowds=[pts('king', [[LX + 18, LY + 6]]), pts('villager', [[LX - 10, LY + 30]]), pts('villager', [[LX + 6, LY + 32]]), pts('tome', [[LX - 2, LY + 31]], z=12)])
cut(S(10, 4) - 0.06, cam(SK[0], SK[1] - 20, 2.6, 3.0), night=0.76, set=dict(HALL, fresco=1, skullGlow=0.6)); fx(S(10, 4), 'growl_low')
RIDE = [[DX, 60], [DX, 84], [DX, 214], [DX, 262], [13840, 262], [13620, 190]]
cut(S(10, 5) - 0.06, cam(DX, 60, 4.0, 4.4), night=0.2, set=dict(CITY8, nightTint=DAWN), crowds=DWARVES + EXP_LEDGE[:2] + [pts('rider', [[DX + 6, 66]], dir=-1), pts('tome', [[DX + 4, 64]], z=24)],
    labels=[lab(DX + 6, 66, 30, 'MIANDVEGAS', '@MIANDVEGAS', size=14)]); fx(S(10, 5), 'horn')
a, b = S(10, 6) - 0.06, S(10, 7) - 0.06
cut(a, cam(DX, 120, 2.2, 1.8, y1=180), night=0.2, set=dict(CITY8, nightTint=DAWN, sway=1.2), crowds=[col('rider', 1, RIDE, 0.0, 0.5, b - a + 0.3, width=1, face='fwd', moving=True)]); fx(a, 'hooves'); fx(a + 0.2, 'creak')
a, b = S(10, 7) - 0.06, start[11] - 0.06
cut(a, cam(13300, 70, 2.6, 2.8, x1=13120, y1=50), night=0.18, set=dict(CITY8, nightTint=WARM), crowds=[col('rider', 1, ROAD, pfor(13350), pfor(13100), b - a, width=1, face='back', moving=True)]); fx(a, 'hooves')

# ================================================================== take 11 · he rides all day. night. the library. the book. the last page. it's us. it came here first. 18,991 of us. 92 days left.
a, b = start[11] - 0.06, S(11, 1) - 0.06
cut(a, cam(6960, 40, 2.4, 2.6, x1=6790), night=g(a, b, 0.15, 0.35), set=dict(B8, nightTint=GOLD), crowds=[col('rider', 1, ROAD, pfor(7050), pfor(6800), b - a, width=1, face='back', moving=True)]); fx(a, 'hooves')
cut(S(11, 1) - 0.06, cam(0, 300, 0.2, 0.22), night=0.7, set=dict(LIBDONE, windows=0.5, nightTint=NIGHTV)); fx(S(11, 1), 'hush')
cut(S(11, 2) - 0.06, cam(LCX, LCY + 20, 1.3, 1.5), night=0.72, set=dict(LIBDONE, windows=0.5), crowds=[pts('rider', [[PORCH[0] - 30, PORCH[1] + 30]], dir=1)] + librarians(True)); fx(S(11, 2), 'chime')
bk = S(11, 3) - 0.06
cut(bk, cam(PORCH[0], PORCH[1] - 4, 4.6, 5.0), night=0.72, set=dict(LIBDONE, windows=0.5), crowds=librarians(True) + [pts('tome', [[PORCH[0] + 4, PORCH[1] + 2]], z=8)],
    labels=[lab(PORCH[0], PORCH[1], 16, 'NICOLBOYBLUE', size=13)])
BOOK = {'type': 'book', 't0': round(S(11, 3) + 0.4, 2), 't1': round(E(11, 8) + 0.5, 2), 'y': 430, 'flipEnd': round(S(11, 4) + 0.6, 2), 'treesAt': round(S(11, 5) - 0.1, 2),
        'wallAt': round(S(11, 6) - 0.1, 2), 'usAt': round(S(11, 7) - 0.05, 2), 'dragonAt': round(S(11, 8) - 0.05, 2)}
cards.append(BOOK); fx(S(11, 3) + 0.4, 'whoosh'); fx(S(11, 4), 'pour'); fx(S(11, 6), 'creak'); fx(S(11, 7), 'impact'); fx(S(11, 8), 'boom'); fx(S(11, 8), 'growl')
cut(S(11, 8) - 0.06, cam(PORCH[0], PORCH[1] - 4, 5.2, 5.8), night=0.74, shake=5, set=dict(LIBDONE, windows=0.5), crowds=librarians(True)); flash(S(11, 8), 0.35)
cut(S(11, 9) - 0.06, cam(LCX, LCY - 200, 0.5, 0.36), night=0.74, set=dict(LIBDONE, windows=0.45, nightTint=NIGHTV)); fx(S(11, 9), 'hush')
TICK = S(11, 10) + 0.3
cut(S(11, 10) - 0.06, cam(0, 150, 0.2, 0.22), night=0.76, set=dict(LIBDONE, windows=0.4)); fx(TICK, 'tick')
W11 = dict(LIBDONE, windows=0.4)

# ================================================================== take 12 · same rules, you decide, Day 9 starts now + end card
NOW = round(E(12, 7) - 0.5, 2)
cut(start[12] - 0.06, cam(0, 150, 0.2, 0.235), night=0.6, noHud=True, set=dict(W11, windows=0.35))
cards.append({'type': 'rules', 't0': round(S(12, 0) - 0.05, 2), 't1': round(S(12, 5) - 0.06, 2), 'y': 300, 's2': 'MOST-LIKED COMMENT WINS · DAY 9'})
cut(S(12, 5) - 0.06, cam(LCX, LCY - 60, 0.6, 0.5), night=0.66, noHud=True, set=W11)
cards.append({'type': 'vote', 't0': round(S(12, 5) - 0.06, 2), 't1': round(VOICE_END + 0.05, 2), 'y': 330})
cut(S(12, 7) - 0.06, cam(SK[0], SK[1] - 20, 2.6, 3.2), night=0.76, noHud=True, set=dict(HALL, fresco=1, skullGlow=1))
fx(S(12, 0), 'pop'); fx(S(12, 5), 'impact'); fx(NOW, 'boom'); flash(NOW)
cut(round(VOICE_END + 0.1, 2), cam(LCX, LCY - 60, 0.5, 0.52), night=0.66, noHud=True, set=W11)
cards.append({'type': 'endcard', 't0': round(VOICE_END + 0.1, 2), 't1': D + 0.5, 'y': 330, 'text': 'DAY 9', 'pill': 'FOLLOW FOR DAY 9'})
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
    'name': 'Infinite Wood · Day 8 · The library and the hall of the dragon', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.5,
    'data': {'close': '../data/c8.json', 'day5': '../data/day5.json', 'day6': '../data/day6.json', 'day7': '../data/day7.json', 'day8': '../data/day8.json'}, 'set': dict(B8),
    'title': {'t0': 0.0, 'out': round(S(1, 1) - 0.1, 2), 'text': 'DAY 8', 'y': 300},
    'hud': {'from': round(S(1, 1) - 0.06, 2), 'to': round(start[12] - 0.06, 2), 'day': 8,
            'clock': [[S(1, 1), '6:00 AM'], [start[2], '6:20 AM'], [start[3], '7:00 AM'], [start[4], '7:30 AM'], [start[5], '11:00 AM'], [start[6], '11:20 AM'], [start[8], '11:50 AM'],
                      [start[10], '12:20 PM'], [start[11], '12:40 PM'], [S(11, 1), '10:10 PM'], [S(11, 9), '11:30 PM'], [start[12], '11:59 PM']],
            'villagers': [[0, 18391], [S(2, 1) + 0.3, 18391], [S(2, 1) + 1.0, 18991]], 'houses': [[0, 18605], [b0, 18605], [b1, 19205]],
            'dragon': [[0, 93], [TICK, 93], [TICK + 0.1, 92]], 'dragonPulse': [round(TICK + 0.1, 2)], 'rules': [[0, 5]],
            'deltas': [{'t0': round(S(2, 1) + 0.4, 2), 'text': '+600', 'color': '#ffd43b'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 100, 'key': 'D', 'sections': [[0, 'hook'], [round(start[2] - 0.06, 2), 'rise'], [round(start[6] - 0.06, 2), 'silence'], [round(start[7] - 0.06, 2), 'sad'],
                                                              [round(start[8] + 1.0, 2), 'battle'], [round(start[9] - 0.06, 2), 'silence'], [round(start[10] - 0.06, 2), 'rise'], [round(start[11] + 1.5, 2), 'sad'], [round(S(11, 7) - 0.06, 2), 'silence'], [round(start[12] - 0.06, 2), 'end']]},
              'sfx': sorted(sfx), 'voice': [[f'voice/tight-{k:02d}.wav', start[k]] for k in range(1, 13)]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), f'· spectacle at {SPEC:.1f} s ({100 * SPEC / D:.0f}%)')
for k in range(1, 13): print(f'take {k:2d} @ {start[k]:6.2f}')
