"""Infinite Wood · Day 8 — "The library / the hall of the dragon", cut on the voice (12 ElevenLabs takes in episodes/day8/voice).
Numbers: 19,800 subscribers (+600), villagers 18,391 -> 18,991, houses 18,605 -> 19,205, no deaths, Dragon King 93 -> 92, 5 rules.
Top comment: @nicolboyblue, 145 likes. Assistants: @macmitchell1234, @shreyanshu_2013. Captain @nora_mascaro, vice-captain @shanti.ry22, rider @miandvegas.
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'day9')
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
D7 = json.load(open(os.path.join(ROOT, 'data', 'day7.json')))
ROAD = D7['road']; BR = D7['bridge']; DOOR = D7['doors']; CL = D7['cliff']; MT = D7['mountain']
BX = BR['x']; DX = DOOR['x']
DAWN = [0.95, 0.70, 0.62]; GOLD = [1.0, 0.70, 0.46]; WARM = [1.0, 0.88, 0.74]; DUSK = [0.85, 0.55, 0.50]
BASE = {'wallStone': 1, 'founderStone': 1, 'forgeStone': 1, 'kitchenStone': 1, 'campStone': 1, 'clouds': 0.5, 'cathedral': 1, 'rose': 1, 'crushN': 113, 'print3': 1}
PRE = dict(BASE, built7=0)
BUILT = dict(BASE, built7=900)
CITY = dict(BUILT, doors=0, runes=0, sway=0.4)

GAP = {1: 0.3, 2: 0.3, 3: 0.3, 4: 0.3, 5: 0.3, 6: 0.35, 7: 0.3, 8: 0.0}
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
# ================================================================== DAY 9 · the second ring of walls, built on the audience analysis (17-analyse-audience.md)
D9 = json.load(open(os.path.join(ROOT, 'data', 'day9.json'))); C9 = json.load(open(os.path.join(ROOT, 'data', 'c9.json')))
W2 = D9['wall2']; R2 = W2['r']; GATES = W2['gates']; MAINA = W2['main']; R1 = C9['wall']['r']
H9 = C9['houses3'][C9['day8_count']:]
SUN = [1.0, 0.93, 0.80]; GOLD = [1.0, 0.72, 0.48]; DUSK = [0.85, 0.55, 0.50]; NIGHTV = [0.50, 0.56, 0.90]
ALL = dict(BASE, built7=900, built8=600, lib=1, glass=1, tower=1, scope=-0.9, doors=1, runes=1, clouds=0.4)
gp = lambda a, r=R2: (math.cos(a) * r, math.sin(a) * r)
NG = gp(MAINA); SG = gp(MAINA + math.pi); EG = gp(0.0); NEG = gp(-math.pi / 4); SEG_ = gp(math.pi / 4)
def ballistaPos_py(g, sd):
    i = min(range(len(GATES)), key=lambda k: abs(GATES[k] - g)); hw = W2['gate_half'][i]; a = g + sd * (hw + 46) / R2
    return (math.cos(a) * R2, math.sin(a) * R2)
def ring_at(f, sd=1):                                       # point on the ring at sweep fraction f (0 main gate -> 1 south gate), side sd
    return gp(MAINA + sd * f * math.pi)
# one clock for the ring: 6% built at 0 s, closed at "IS CLOSED!" (take 6, phrase 2)
T_CLOSE = E(6, 1) - 0.25
def W2S(**kw):
    d = dict(ALL, wall2=g(0.0, T_CLOSE, 0.06, 1.0), built9=400); d.update(kw); return d
def frontf(t): return 0.06 + (1.0 - 0.06) * max(0.0, min(1.0, t / T_CLOSE))
def front_f(t): return max(0.0, min(1.0, frontf(t) * 1.12 - 0.06))      # where the ring is rising right now (0 main gate .. 1 south gate)
def sweep_for(f): return (f + 0.06) / 1.12                              # the wall2 value that puts the rising front at f
CREW = lambda x, y, n=24: blk('villager', n, x, y, 70, 40, moving=True)
def crews(t, n=24):
    out = []
    for sd in (-1, 1):
        f = min(0.98, front_f(t) + 0.02); x, y = ring_at(f, sd); out.append(CREW(x, y, n)); out.append(blk('cart', 2, x, y + 30, 60, 10))
    return out

# ================================================================== take 1 · 20,200 STRANGERS... ARE BUILDING THIS!   (0 s: a stone gate rising out of the ground, in full sun)
fx0, fy0 = NG
cut(0.0, cam(fx0, fy0 + 10, 2.6, 2.1, x1=fx0 + 40), night=0, set=dict(W2S(nightTint=SUN, wall2=g(0.0, 3.0, 0.0, 0.09))), crowds=[CREW(fx0 - 70, fy0 + 30, 20), CREW(fx0 + 70, fy0 + 30, 20), blk('cart', 3, fx0, fy0 + 60, 90, 10)],
    fx=[{'type': 'dust', 't0': 0.0, 'dur': 3.2, 'x0': fx0, 'y0': fy0, 'r': 110}])
fx(0.0, 'impact'); fx(0.05, 'stone'); fx(0.9, 'hammer'); fx(1.8, 'stone'); fx(2.6, 'hammer')
THIS = start[1] + 3.1
cut(THIS, cam(0, 80, 1.2, 0.135), night=0, set=dict(W2S(nightTint=SUN, clouds=0.6)), wide=True,
    fx=[{'type': 'birds', 't0': 0.0, 'dur': 3.0, 'x0': -900, 'y0': 600, 'x1': 700, 'y1': -500, 'h': 260, 'n': 9, 's': 4}])
fx(THIS, 'boom'); fx(THIS, 'riser'); flash(THIS, 0.8)

# ================================================================== take 2 · EVERY FOLLOWER... GETS A HOUSE. / 400 NEW ONES TODAY! / AND THE TOP COMMENT... / DECIDES WHAT WE BUILD.
cut(start[2] - 0.06, cam(0, 120, 0.135, 0.15), night=0, set=dict(W2S(nightTint=SUN, clouds=0.6)))
cards.append({'type': 'stats', 't0': round(start[2], 2), 't1': round(E(2, 0) + 0.5, 2), 'y': 300, 'head': 'FOLLOWERS', 'count': 20200, 'roll': 1.6,
              'line1': '19,391 VILLAGERS', 'line2': '19,605 HOUSES', 'pill': '1 FOLLOWER = 1 HOUSE'})
fx(start[2], 'pops'); fx(start[2] + 0.9, 'chime')
hx, hy = H9[200][0], H9[200][1]
cut(S(2, 1) - 0.06, cam(hx, hy, 1.6, 1.9, punch=0.05), night=0, set=dict(W2S(nightTint=SUN, built9=g(S(2, 1), E(2, 1) + 0.2, 0, 400))),
    labels=[lab(H9[i][0], H9[i][1], 16, 'YOUR NAME', size=16, t0=0.5 + 0.12 * k) for k, i in enumerate((196, 199, 202, 205, 208))])
fx(S(2, 1), 'impact'); fx(S(2, 1) + 0.1, 'pops'); fx(S(2, 1) + 0.9, 'pops'); fx(S(2, 1) + 1.3, 'pop'); fx(S(2, 1) + 1.55, 'pop'); fx(S(2, 1) + 1.8, 'pop')
cut(S(2, 2) - 0.06, cam(0, 60, 0.15, 0.17), night=0, set=dict(W2S(nightTint=SUN, clouds=0.6)))
cards.append({'type': 'mlc', 't0': round(S(2, 2) + 0.1, 2), 't1': round(start[3] - 0.1, 2), 'y': 300, 'text': 'A SECOND RING OF WALLS'}); fx(S(2, 2) + 0.1, 'pop')

# ================================================================== take 3 · 207 LIKES. / "LET'S BUILD A SECOND RING OF WALLS." / VERENA... / LET'S BUILD IT!
f3 = front_f(start[3] + 1.0); vx, vy = ring_at(f3, -1)
cut(start[3] - 0.06, cam(vx, vy, 1.1, 1.25), night=0, set=W2S(nightTint=SUN), crowds=crews(start[3] + 1.5, 30))
cards.append({'type': 'comment', 't0': round(start[3], 2), 't1': round(E(3, 1) + 0.4, 2), 'y': 330, 'user': '_verena.schi_', 'likes': 207, 'text': D9['credits']['text'],
              'typeAt': round(S(3, 1), 2), 'typing': round(E(3, 1) - 0.1 - S(3, 1), 2)})
fx(S(3, 0), 'pop'); fx(S(3, 1), 'creak')
f3b = front_f(S(3, 2) + 0.5); vx, vy = ring_at(f3b - 0.01, -1)
cut(S(3, 2) - 0.06, cam(vx, vy - 6, 3.4, 3.7), night=0, set=W2S(nightTint=SUN), crowds=[pts('villager', [[vx, vy - 14]]), CREW(vx + 30, vy + 10, 16)],
    labels=[lab(vx, vy - 14, 16, 'VERENA', '@_VERENA.SCHI_', size=15)]); fx(S(3, 2), 'pop')
cut(S(3, 3) - 0.06, cam(vx, vy, 2.2, 1.5, punch=0.06), night=0, shake=4, set=W2S(nightTint=SUN), crowds=crews(S(3, 3) + 1, 30),
    fx=[{'type': 'dust', 't0': 0.0, 'dur': 1.5, 'x0': vx, 'y0': vy, 'r': 80}]); fx(S(3, 3), 'impact'); fx(S(3, 3) + 0.1, 'cheers'); fx(S(3, 3) + 0.2, 'hammer'); flash(S(3, 3), 0.3)

# ================================================================== take 4 · ONE WALL... AROUND EVERYTHING. / EVERY HOUSE. EVERY FIELD. / EVERY ONE OF YOU. / GATE AFTER GATE... / TOWER AFTER TOWER... BEFORE NIGHTFALL!
cut(start[4] - 0.06, cam(0, 60, 0.15, 0.135), night=0, set=W2S(nightTint=SUN, clouds=0.6)); fx(start[4], 'whoosh'); fx(start[4] + 0.6, 'riser')
a, b = S(4, 1) - 0.06, S(4, 2) - 0.06; ax, ay = ring_at(front_f(a) - 0.03, 1); bx, by = ring_at(front_f(b) + 0.01, 1)
cut(a, cam(ax, ay, 0.9, 0.95, x1=bx, y1=by), night=0, set=W2S(nightTint=SUN), crowds=crews(a + 0.4, 30) + crews(b - 0.2, 20)); fx(a, 'stone'); fx(a + 0.9, 'hammer')
a, b = S(4, 2) - 0.06, S(4, 3) - 0.06
LINE = [{'kind': 'villager', 'shape': 'arc', 'n': 160, 'cx': 0, 'cy': 0, 'r': R2 - 40, 'a0': -0.55, 'a1': 0.55, 'rows': 2, 'gap': 9, 'moving': False}]
cut(a, cam(R2 - 60, 0, 1.0, 0.8, x1=R2 - 100), night=0, set=W2S(nightTint=SUN), crowds=LINE + crews((a + b) / 2, 30)); fx(a, 'crowd')
a, b = S(4, 3) - 0.06, S(4, 4) - 0.06
fg = min([0.25, 0.5, 0.75], key=lambda f: abs(f - front_f(a))); gx, gy = ring_at(fg, 1)
cut(a, cam(gx, gy, 2.0, 2.3, punch=0.05), night=0.08, shake=4, set=W2S(nightTint=GOLD, wall2=g(a, b, sweep_for(fg) - 0.03, sweep_for(fg) + 0.11)), crowds=[CREW(gx - 60, gy + 20, 16), CREW(gx + 60, gy + 20, 16)], fx=[{'type': 'dust', 't0': 0.0, 'dur': 1.4, 'x0': gx, 'y0': gy, 'r': 90}])
fx(a, 'impact'); fx(a + 0.05, 'stone')
a, b = S(4, 4) - 0.06, start[5] - 0.06; ft = front_f(a) + 0.02; tx_, ty_ = ring_at(ft, -1)
cut(a, cam(tx_, ty_, 1.7, 1.3, x1=tx_ - 40, y1=ty_ - 40), night=g(a, b, 0.1, 0.3), shakes=[[0.05, 3], [0.9, 3]], set=W2S(nightTint=GOLD, wall2=g(a, b, sweep_for(ft) - 0.04, sweep_for(ft) + 0.10)), crowds=crews(a + 0.6, 30),
    fx=[{'type': 'dust', 't0': 0.0, 'dur': 2.0, 'x0': tx_, 'y0': ty_, 'r': 90}]); fx(a, 'stone'); fx(a + 0.8, 'stone'); fx(S(4, 4) + 1.4, 'tick'); fx(S(4, 4) + 1.9, 'tick')

# ================================================================== take 5 · AND AT EVERY GATE... / RUDRADEI... / TWO BALLISTAS!
ex, ey = EG
BP = lambda sd: (math.cos(sd * 76 / R2) * R2, math.sin(sd * 76 / R2) * R2)
cut(start[5] - 0.06, cam(ex, ey, 1.4, 1.7), night=0.28, set=W2S(nightTint=GOLD)); fx(start[5], 'whoosh')
b1 = BP(-1)
cut(S(5, 1) - 0.06, cam(b1[0] + 6, b1[1] - 4, 3.0, 3.4), night=0.3, set=W2S(nightTint=GOLD, ballistas=1, aim=g(S(5, 1), E(5, 1), 0.1, 0.5)), labels=[lab(b1[0], b1[1], 36, 'RUDRADEI', '@RUDRADEI', size=15)]); fx(S(5, 1), 'pop'); fx(S(5, 1), 'creak')
cut(S(5, 2) - 0.06, cam(ex, ey, 2.4, 1.8, punch=0.06), night=0.32, shake=4, set=W2S(nightTint=GOLD, ballistas=1, aim=0.5)); fx(S(5, 2), 'impact'); fx(S(5, 2) + 0.05, 'clink'); fx(S(5, 2) + 0.3, 'pop'); flash(S(5, 2), 0.3)

# ================================================================== take 6 · SUNSET... / THE RING IS CLOSED! / TWO WALLS OF STONE. / NOBODY GETS IN.
cut(start[6] - 0.06, cam(0, 200, 0.14, 0.15), night=0.38, set=W2S(nightTint=DUSK, clouds=0.7, ballistas=1)); fx(start[6], 'hush')
sx, sy = SG
cut(S(6, 1) - 0.06, cam(sx, sy, 1.1, 1.3), night=0.4, set=W2S(nightTint=DUSK, ballistas=1, wall2=g(S(6, 1) - 0.06, T_CLOSE, 0.93, 1.0)), crowds=[CREW(sx - 80, sy + 30, 24), CREW(sx + 80, sy + 30, 24)], fx=[{'type': 'dust', 't0': 0.0, 'dur': 1.6, 'x0': sx, 'y0': sy, 'r': 100}])
fx(S(6, 1), 'riser')
CL = T_CLOSE - 0.5
cut(CL, cam(sx, sy, 1.6, 1.2, punch=0.06), night=0.42, shake=8, set=W2S(nightTint=DUSK, ballistas=1, wall2=g(CL, T_CLOSE, 0.985, 1.0)), crowds=[blk('villager', 120, sx, sy + 70, 200, 50, moving=False)],
    fx=[{'type': 'sparkle', 't0': 0.3, 'dur': 1.6, 'x0': sx, 'y0': sy, 'r': 70, 'n': 30}, {'type': 'dust', 't0': 0.0, 'dur': 1.2, 'x0': sx, 'y0': sy, 'r': 100}])
fx(T_CLOSE, 'boom'); fx(T_CLOSE + 0.1, 'cheers'); fx(T_CLOSE + 0.2, 'bells'); flash(T_CLOSE, 0.7)
cut(S(6, 2) - 0.06, cam(0, 0, 0.125, 0.12), night=0.5, set=W2S(nightTint=DUSK, clouds=0.5, ballistas=1)); fx(S(6, 2), 'whoosh')
cut(S(6, 3) - 0.06, cam(R1 * 0.707, R1 * 0.707, 0.45, 0.55, x1=R2 * 0.6, y1=R2 * 0.6), night=g(S(6, 3), start[7], 0.55, 0.74), set=W2S(nightTint=NIGHTV, windows=0.5, ballistas=1)); fx(S(6, 3), 'hush'); fx(E(6, 3) - 0.3, 'impact')

# ================================================================== take 7 · MIDNIGHT. SOMETHING... ABOVE THE CLOUDS. / BALLISTAS! FIRE! / IT FLEW AWAY. AND IT WASN'T ALONE.
# From the ground: the founder in the square, lantern in hand, looks up. (ST.sky scene: times are GLOBAL in bats/bolts/shake)
N7 = dict(W2S(nightTint=NIGHTV, windows=0.45, ballistas=1, aim=0.9, clouds=1.0))
a, b = start[7] - 0.06, S(7, 3) - 0.06
SOMETHING = S(7, 1) - a
BAT1 = {'t0': round(a + SOMETHING, 2), 't1': round(b + 0.2, 2), 'x0': 1.25, 'y0': 0.05, 'x1': 0.42, 'y1': 0.30, 's0': 30, 's1': 330, 'ph': 0}
cut(a, cam(0, 0, 1, 1), night=0.8, set=dict(N7, sky={'lantern': 1}, skyLook=g(a + SOMETHING - 0.1, a + SOMETHING + 0.9, 0.12, 0.92, 'inOut'), bats=[BAT1]))
fx(a, 'hush'); fx(a + SOMETHING, 'growl_low'); fx(a + SOMETHING + 0.6, 'whoosh'); fx(a + SOMETHING + 1.4, 'whoosh')
a, b = S(7, 3) - 0.06, S(7, 5) - 0.06; T_FIRE = S(7, 4) + 0.05; HITT = round(T_FIRE + 0.85, 2)
BAT2 = {'t0': round(a, 2), 't1': round(b + 0.3, 2), 'x0': 0.28, 'y0': 0.22, 'x1': 0.70, 'y1': 0.26, 's0': 300, 's1': 340, 'ph': 0.4, 'hit': HITT}
bx_at = lambda tt: 0.28 + (0.70 - 0.28) * (tt - a) / (b + 0.3 - a)
BOLTS = []
for k in range(10):
    tk = round(T_FIRE + 0.07 * k, 2); BOLTS.append({'t': tk, 'x': 0.04 if k % 2 == 0 else 0.96, 'tx': round(bx_at(tk + 0.85) + (0.06 if k % 3 == 0 else -0.04 if k % 3 == 1 else 0.0), 3), 'ty': round(0.24 + 0.03 * ((k * 7) % 3), 3), 'fly': 0.85})
cut(a, cam(0, 0, 1, 1), night=0.8, set=dict(N7, sky={'lantern': 1}, skyLook=0.95, bats=[BAT2], skyBolts=BOLTS, skyShake=[round(T_FIRE + 0.07 * k, 2) for k in range(0, 10, 2)] + [HITT]))
fx(S(7, 3), 'horn'); fx(T_FIRE, 'arrows'); fx(T_FIRE, 'impact'); fx(T_FIRE + 0.3, 'arrows'); fx(HITT, 'clink'); fx(HITT + 0.05, 'roar'); flash(T_FIRE, 0.3); flash(HITT, 0.25)
a, b = S(7, 5) - 0.06, start[8] - 0.06
ALONE = S(7, 6) - a
BAT3 = {'t0': round(a, 2), 't1': round(a + 1.4, 2), 'x0': 0.70, 'y0': 0.26, 'x1': 0.95, 'y1': 0.04, 's0': 340, 's1': 30, 'ph': 0.4}
MORE = [{'t0': round(a + ALONE, 2), 't1': round(b + 0.3, 2), 'x0': 0.12, 'y0': 0.10, 'x1': 0.30, 'y1': 0.24, 's0': 20, 's1': 150, 'ph': 1.3},
        {'t0': round(a + ALONE + 0.25, 2), 't1': round(b + 0.3, 2), 'x0': 0.62, 'y0': 0.06, 'x1': 0.55, 'y1': 0.22, 's0': 20, 's1': 170, 'ph': 2.4},
        {'t0': round(a + ALONE + 0.5, 2), 't1': round(b + 0.3, 2), 'x0': 0.88, 'y0': 0.14, 'x1': 0.80, 'y1': 0.30, 's0': 20, 's1': 130, 'ph': 3.1}]
cut(a, cam(0, 0, 1, 1), night=0.82, set=dict(N7, sky={'lantern': 1}, skyLook=g(a, b, 0.95, 0.8), bats=[BAT3] + MORE))
fx(a, 'whoosh'); fx(a + ALONE, 'growl_low'); fx(a + ALONE + 0.4, 'growl'); fx(a + ALONE + 0.9, 'roar')

# ================================================================== take 8 · 19,391 OF US. / 91 DAYS LEFT. / FOLLOW... AND GET YOUR HOUSE!
TICK = S(8, 1) + 0.25
cut(start[8] - 0.06, cam(0, 100, 0.125, 0.13), night=0.76, set=dict(N7, clouds=0.5)); fx(TICK, 'tick')
cut(S(8, 2) - 0.06, cam(hx, hy, 1.1, 1.6), night=0.1, set=W2S(nightTint=SUN, ballistas=1), labels=[lab(H9[i][0], H9[i][1], 16, 'YOUR NAME', size=16, t0=0.1 + 0.1 * k) for k, i in enumerate((196, 199, 202, 205, 208))])
fx(S(8, 2), 'pops'); fx(S(8, 2) + 0.4, 'pop')
cut(round(VOICE_END + 0.1, 2), cam(0, 100, 0.13, 0.135), night=0.1, noHud=True, set=W2S(nightTint=SUN, ballistas=1, clouds=0.5))
cards.append({'type': 'endcard', 't0': round(VOICE_END + 0.1, 2), 't1': D + 0.5, 'y': 330, 'text': 'DAY 9', 'pill': 'FOLLOW · GET YOUR HOUSE'})
fx(VOICE_END + 0.1, 'impact'); fx(round(D - 0.03, 2), 'cut')
for k in range(2, 8): fx(start[k] - 0.06, 'whoosh')
SPEC = S(6, 2) - 0.06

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
    'name': 'Infinite Wood · Day 9 · The second ring of walls', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3,
    'data': {'close': '../data/c9.json', 'day4': '../data/day4.json', 'day5': '../data/day5.json', 'day6': '../data/day6.json', 'day7': '../data/day7.json', 'day8': '../data/day8.json', 'day9': '../data/day9.json'}, 'set': dict(ALL, wall2=1, built9=400),
    'hud': {'from': round(start[2] - 0.06, 2), 'to': round(start[8] + 0.2, 2), 'day': 9,
            'clock': [[start[2], '6:10 AM'], [start[3], '7:00 AM'], [start[4], '9:30 AM'], [S(4, 2), '1:00 PM'], [S(4, 3), '4:30 PM'], [S(4, 4), '6:10 PM'], [start[5], '6:40 PM'],
                      [start[6], '7:20 PM'], [S(6, 3), '9:00 PM'], [start[7], '11:40 PM'], [S(7, 3), '11:48 PM'], [start[8], '11:59 PM']],
            'villagers': [[0, 18991], [S(2, 1) + 0.2, 18991], [E(2, 1) + 0.2, 19391]], 'houses': [[0, 19205], [S(2, 1) + 0.2, 19205], [E(2, 1) + 0.2, 19605]],
            'dragon': [[0, 92], [TICK, 92], [TICK + 0.1, 91]], 'dragonPulse': [round(TICK + 0.1, 2)], 'rules': [[0, 5]],
            'deltas': [{'t0': round(S(2, 1) + 0.3, 2), 'text': '+400', 'color': '#ffd43b'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 112, 'key': 'D', 'sections': [[0, 'hook'], [round(start[2] - 0.06, 2), 'rise'], [round(start[4] - 0.06, 2), 'build'], [round(start[6] - 0.06, 2), 'rise'],
                                                              [round(S(6, 3) - 0.06, 2), 'calm'], [round(start[7] - 0.06, 2), 'silence'], [round(S(7, 1) - 0.06, 2), 'battle'], [round(S(7, 2) - 0.06, 2), 'silence'], [round(start[8] - 0.06, 2), 'end']]},
              'sfx': sorted(sfx), 'voice': [[f'voice/tight-{k:02d}.wav', start[k]] for k in range(1, 9)]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), f'· spectacle at {SPEC:.1f} s ({100 * SPEC / D:.0f}%)')
for k in range(1, 9): print(f'take {k:2d} @ {start[k]:6.2f}')
