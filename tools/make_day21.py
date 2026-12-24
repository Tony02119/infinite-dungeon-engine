"""Infinite Wood · Day 21 — "The Ice Spirit", cut on the voice (8 ElevenLabs takes in episodes/day21/voice).
Numbers: 23,090 subscribers (+10), villagers 20,921 -> 20,931 (no deaths), houses 22,485 -> 22,495, Dragon King 80 -> 79, 5 rules.
Top comment: @mattteyoooo, 13 likes ("day 4 of asking"): an ice spirit of the Forest of Ice, frost soldiers, a small village with many minerals, ice blessings for the humans.
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'day21')
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
J = lambda n: json.load(open(os.path.join(ROOT, 'data', n)))
D4, D12, D13, D14, D15, D16, D17, D18, D19, D20, D21, C21 = J('day4.json'), J('day12.json'), J('day13.json'), J('day14.json'), J('day15.json'), J('day16.json'), J('day17.json'), J('day18.json'), J('day19.json'), J('day20.json'), J('day21.json'), J('c21.json')
SUN = [1.0, 0.93, 0.80]
BASE = {'wallStone': 1, 'founderStone': 1, 'forgeStone': 1, 'kitchenStone': 1, 'campStone': 1, 'clouds': 0.5, 'cathedral': 1, 'rose': 1, 'crushN': 113, 'print3': 1,
        'built7': 900, 'built8': 600, 'lib': 1, 'glass': 1, 'tower': 1, 'scope': -0.9, 'doors': 1, 'runes': 1, 'wall2': 1, 'ballistas': 1, 'built9': 400, 'built10': 2000}
GAP = {k: 0.3 for k in range(1, 8)}; GAP.update({1: 0.25, 3: 0.35, 4: 0.4, 5: 0.35, 6: 0.6, 7: 0.7, 8: 0.0})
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
SPLIT_AT = {(2, 4): 3, (7, 1): 4}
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

# ------------------------------------------------------------------ places for Day 21
PI = math.pi
KE = D15['king_end']; CR = D21['credits']; LX, LY = D21['lake']; VX, VY = D21['village']; WX, WY = D21['wall_spot']; AR = D21['archers']; SOLD = D21['soldiers']; MN = D21['mines']
RB = [h[:2] for h in C21['houses3'][C21['day20_count']:]]
rbx, rby = sum(p[0] for p in RB) / len(RB), sum(p[1] for p in RB) / len(RB)
near_rb = sorted(range(len(RB)), key=lambda i: math.hypot(RB[i][0] - rbx, RB[i][1] - rby))[:5]
SUNRISE = [1.0, 0.84, 0.70]; GOLDT = [1.0, 0.88, 0.74]; DUSKE = [0.98, 0.72, 0.60]; MOON = [0.60, 0.68, 0.98]; COLD = [0.86, 0.92, 1.0]
ALL = dict(BASE, built11=900, built12=300, built13=300, built14=200, built15=200, built16=80, built17=120, built18=200, built19=50, built20=30, built21=10, build13=1.2, nightTint=SUN, wallDead=1, candle12=1, lant14=1,
           mine15=1, rotA15=1, rotB15=0, breach15=0, rkx15=900000, rky15=KE[1], rkdir15=1, rkstuck15=1, rkdead15=1, rknosham15=1, fog15=0, yard16=1, tame16=1, rune16=0.35, nests16=5, clean19=1,
           guild19=1, gold19=1, wall19=1, wall219=1, town19=1, founder19=1,
           gx20=D20['sit'][0], gy20=D20['sit'][1], gpose20=4, geyes20=1, gcrack20=0.4, gwater20=0, gmist20=0, gpool20=1, ghole20=1, gclue20=0, gwarm20=1, gtree20=0,
           lake21=0, arch21=0, vil21=1, bless21=0, beam21=0, isbless21=0, watch21=0, snow21=0.6, isk21=1)
def CY(y, z, f=0.085): return round(y + f * 1116 / z, 1)
def one(kind, x, y, **kw): return blk(kind, 1, x, y, 1, 1, jit=0.01, **kw)
LBL = [('THE FOREST OF ICE', 0, -15500), ('THE BLACK FOREST', -11500, -10500), ('THE SWAMP', -8200, 500), ('THE FOREST OF BLOOD', 1000, 12000), ('THE CANYONS', 21300, -1500), ('THE FOREST OF STONE', 19300, 11500),
       ('THE MIRACLE FOREST', 14000, -13500), ('THE CELESTIAL FOREST', 5500, -30500), ('THE DIAMOND FOREST', 3500, 30000), ('INFINITE WOOD', 0, 0)]
def MAPLABELS(t0=0.2, step=0.12): return [lab(x, y, 0, n, size=17 if n != 'INFINITE WOOD' else 20, t0=t0 + step * k) for k, (n, x, y) in enumerate(LBL)]
SK = 4.2                                                                                  # spirit unit (day21.js: K = 4.2 * isk21)
def head_y(y, z, k=1): return y - 0.7 * z - 26.6 * SK * k                                 # screen y of the spirit's face
SOLDIERS = pts('frost', SOLD, face=1)
def ARCH(el=0, aim=1): return {'arch21': 1, 'archel21': el, 'archaim21': aim}

# ================================================================== take 1 · SOMETHING IN THE FROZEN NORTH... / JUST OPENED ITS EYES.
ey = S(1, 1) + 1.0
cut(0.0, cam(LX, CY(head_y(LY, 20) + 50, 2.1), 2.1, 2.5, y1=CY(head_y(LY, 20) + 20, 2.5), punch=ey), night=0, noHud=True,
    set=dict(nightTint=COLD, lake21=K((0, 0.5), (1.0, 1)), isx21=LX, isy21=LY, isz21=K((0, 0), (ey - 0.3, 20)), isrise21=K((0, 0.55), (ey - 0.3, 1)), iswake21=K((ey - 0.05, 0), (ey + 0.25, 1)), snow21=1))
flash(0.02, 0.25); fx(0.0, 'hush'); fx(0.3, 'wind'); fx(0.9, 'zap'); fx(ey, 'chime'); flash(ey, 0.35)

# ================================================================== take 2 · 23,000 STRANGERS BUILT THIS CITY. / ONE FOLLOWER... / ONE HOUSE. / AND TODAY, / THE TOP COMMENT WOKE UP THE FROZEN NORTH.
a = start[2] - 0.06; b = S(2, 3) - 0.06
cut(a, cam(0, -300, 0.2, 0.24, punch=0.05), night=0, set=dict(nightTint=GOLDT), labels=[lab(RB[i][0], RB[i][1], 16, 'YOUR NAME', size=16, t0=1.6 + 0.14 * k) for k, i in enumerate(near_rb)])
cards.append({'type': 'stats', 't0': round(start[2], 2), 't1': round(b - 0.1, 2), 'y': 300, 'head': 'FOLLOWERS', 'count': 23090, 'roll': 1.4, 'line1': '20,931 VILLAGERS', 'line2': '22,495 HOUSES', 'pill': '1 FOLLOWER = 1 HOUSE'})
fx(start[2], 'pops'); fx(start[2] + 0.9, 'chime'); fx(start[2] + 1.6, 'pop')
cut(b, cam(LX + 300, LY - 200, 0.2, 0.3, x1=LX, y1=CY(LY - 60, 0.3), punch=0.3), night=0, set=dict(nightTint=COLD, lake21=1, isx21=LX, isy21=LY, isz21=20, iswake21=1))
cards.append({'type': 'mlc', 't0': round(b + 0.1, 2), 't1': round(start[3] - 0.1, 2), 'y': 300, 'text': 'THE ICE SPIRIT'}); fx(b, 'riser'); fx(b + 0.1, 'pop')

# ================================================================== take 3 · PAST THE DRAGON'S VALLEY... / LIES THE FOREST OF ICE. / A HIDDEN VILLAGE. / SOLDIERS MADE OF FROST. / MINES FULL OF CRYSTALS.
a = start[3] - 0.06; b = S(3, 2) - 0.06; c = S(3, 3) - 0.06; d = S(3, 4) - 0.06
cut(a, cam(0, -5200, 0.13, 0.13, y1=-10600), night=0, set=dict(nightTint=COLD), labels=[lab(0, -11200, 0, 'THE FOREST OF ICE', size=20, t0=round(S(3, 1) - a, 2))])
fx(a, 'whoosh'); fx(a + 0.4, 'wind'); fx(S(3, 1), 'chime')
cut(b, cam(VX, CY(VY - 60, 0.42), 0.42, 0.5), night=0, set=dict(nightTint=COLD), crowds=[SOLDIERS]); fx(b, 'bells')
cut(c, cam(VX + 20, CY(VY + 250, 1.9), 1.9, 2.1, x1=VX + 60), night=0, set=dict(nightTint=COLD), crowds=[SOLDIERS]); fx(c, 'march'); fx(c + 0.4, 'clink')
cut(d, cam(MN[0][0], CY(MN[0][1] - 40, 1.5), 1.5, 1.7, x1=MN[0][0] - 30), night=0, set=dict(nightTint=COLD), crowds=[SOLDIERS]); fx(d, 'clink'); fx(d + 0.3, 'chime')

# ================================================================== take 4 · AND AT ITS HEART... / AN ICE SPIRIT. / THIS MORNING, / HE WALKED TO OUR WALLS.
a = start[4] - 0.06; b = S(4, 2) - 0.06
cut(a, cam(LX, CY(head_y(LY, 20) + 70, 1.15), 1.15, 1.3), night=0, set=dict(nightTint=COLD, lake21=1, isx21=LX, isy21=LY, isz21=20, iswake21=1, snow21=1),
    labels=[lab(LX, head_y(LY, 20) - 40, 0, CR['spirit'], sub='THE ICE SPIRIT', size=16, t0=round(S(4, 1) - a, 2))])
fx(a, 'hush'); fx(S(4, 1), 'chime'); fx(S(4, 1) + 0.1, 'pop')
W0 = (0, -4300); dw = start[5] - b
cut(b, [[0, 0, CY(head_y(W0[1], 30) + 60, 0.95), 0.95], [round(dw, 2), WX, CY(head_y(WY, 30) + 60, 0.95), 0.95]], night=0,
    set=dict(nightTint=SUNRISE, isx21=WX, isy21=g(b, start[5] - 0.2, W0[1], WY), isz21=30, iswake21=1, snow21=0.8, **ARCH(0)),
    crowds=[col('frost', 8, [[-40, W0[1] - 300], [-40, WY - 60]], 0.0, 0.75, dw + 0.5, width=2, spacing=26, face=1)])
fx(b, 'march'); fx(b + 0.6, 'horn'); fx(b + 1.4, 'wind')

# ================================================================== take 5 · HE DIDN'T COME TO FIGHT. / HE CAME TO MAKE A CONTRACT.
a = start[5] - 0.06; b = S(5, 1) - 0.06
cut(a, cam(WX, CY(head_y(WY, 30) + 60, 1.6), 1.6, 1.8, punch=b - a + 0.15), night=0, set=dict(nightTint=SUNRISE, isx21=WX, isy21=WY, isz21=30, iswake21=1, isbless21=g(b + 0.2, b + 1.0, 0, 0.35), snow21=0.8))
fx(a, 'hush'); fx(b, 'chime'); flash(b + 0.3, 0.2)

# ================================================================== take 6 · ONE BLESSING... / FOR EVERY SOLDIER ON THE WALL. / THEIR ARROWS TURNED BLUE. / THEIR ARMOR TURNED TO FROST.
a = start[6] - 0.06; b = S(6, 1) - 0.06; c = S(6, 2) - 0.06; d = S(6, 3) - 0.06
BL = dict(nightTint=SUNRISE, isx21=WX, isy21=WY, isz21=30, iswake21=1, snow21=1)
cut(a, cam(0, CY(-2560, 0.75), 0.75, 0.85), night=0, shakes=[[b - a, 4]], set=dict(BL, isbless21=g(a, a + 0.6, 0.35, 1), beam21=g(a + 0.4, b + 0.3, 0, 1), bless21=g(b, c, 0, 1), **ARCH(0)),
    crowds=[])
fx(a, 'riser'); fx(b - 0.1, 'zap'); fx(b, 'boom'); flash(b, 0.55); fx(b + 0.5, 'chime'); fx(b + 1.0, 'cheers'); SPEC = b
cut(c, cam(-150, -2316 - 0.7 * 112 + 45, 3.0, 3.4), night=0, set=dict(BL, isbless21=1, beam21=0.4, bless21=1, **ARCH(1))); fx(c, 'arrows'); fx(c + 0.2, 'zap')
cut(d, cam(250, -2315 - 0.7 * 112 + 22, 5.5, 5.0), night=0, set=dict(BL, isbless21=1, beam21=0, bless21=1, **ARCH(1, 0))); fx(d, 'clink'); fx(d + 0.2, 'wind')

# ================================================================== take 7 · TONIGHT, / OUR SOLDIERS SLEEP / WITH ICE ON THEIR BLADES. / AND SOMEWHERE IN THE NORTH... / SOMETHING ELSE IS STILL WATCHING.
NT_ = dict(nightTint=MOON, bless21=0.4, beam21=0, isbless21=0)
a = start[7] - 0.06; b = S(7, 3) - 0.06; c = S(7, 4) - 0.06
cut(a, cam(0, CY(-2400, 0.6), 0.6, 0.7), night=0.72, set=dict(NT_, **ARCH(1, 0)))
fx(a, 'hush'); fx(a + 0.5, 'bell'); fx(a + 1.5, 'wind')
cut(b, cam(0, -3200, 0.18, 0.15, y1=-6200), night=0.75, set=dict(NT_)); fx(b, 'wind')
cut(c, cam(0, CY(-8000, 0.3), 0.26, 0.34, punch=0.6), night=0.8, set=dict(NT_, watch21=g(c + 0.3, c + 1.2, 0, 1), wx21=0, wy21=-8000)); fx(c + 0.3, 'riser'); fx(c + 1.2, 'growl'); fx(c + 1.6, 'thunder')

# ================================================================== take 8 · 20,931 OF US. / 79 DAYS LEFT. / FOLLOW... / AND GET YOUR HOUSE!
a = start[8] - 0.06
cut(a, cam(300, -600, 0.13, 0.11), night=0.35, set=dict(NT_, nightTint=DUSKE)); fx(start[8], 'whoosh')
a = S(8, 1) - 0.06
cut(a, cam(4500, -200, 0.02, 0.0124), night=0, set=dict(NT_, nightTint=SUN), labels=MAPLABELS(0.15, 0.05))
TICK = S(8, 1) + 0.25; fx(TICK, 'tick')
a = S(8, 2) - 0.06
cut(a, cam(rbx, rby, 2.2, 2.6), night=0.3, set=dict(NT_, nightTint=DUSKE), labels=[lab(RB[i][0], RB[i][1], 16, 'YOUR NAME', size=16, t0=0.2 + 0.12 * k) for k, i in enumerate(near_rb)])
fx(S(8, 2), 'pops')
e0 = round(VOICE_END + 0.1, 2)
cut(e0, cam(WX, CY(head_y(WY, 30) + 120, 0.9), 0.9, 1.0), night=0.6, noHud=True, set=dict(NT_, isx21=WX, isy21=WY, isz21=30, iswake21=1, bless21=0.4))
cards.append({'type': 'endcard', 't0': e0, 't1': D + 0.5, 'y': 330, 'text': 'DAY 21', 'pill': 'FOLLOW · GET YOUR HOUSE'})
fx(VOICE_END + 0.1, 'impact'); fx(round(D - 0.03, 2), 'cut')
for k in range(2, NT + 1): fx(start[k] - 0.06, 'whoosh')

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
    'name': 'Infinite Wood · Day 21 · The Ice Spirit', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3,
    'data': {'close': '../data/c21.json', 'day4': '../data/day4.json', 'day5': '../data/day5.json', 'day6': '../data/day6.json', 'day7': '../data/day7.json', 'day8': '../data/day8.json', 'day9': '../data/day9.json',
             'day10': '../data/day10.json', 'day11': '../data/day11.json', 'day12': '../data/day12.json', 'day13': '../data/day13.json', 'day14': '../data/day14.json', 'day15': '../data/day15.json', 'day16': '../data/day16.json', 'day17': '../data/day17.json', 'day18': '../data/day18.json', 'day19': '../data/day19.json', 'day20': '../data/day20.json', 'day21': '../data/day21.json'},
    'set': ALL,
    'hud': {'from': round(start[2] - 0.06, 2), 'to': round(e0 - 0.02, 2), 'day': 21,
            'clock': holds([[start[2], '6:10 AM'], [start[3], '6:30 AM'], [start[4], '7:40 AM'], [start[5], '8:20 AM'], [start[6], '8:30 AM'], [start[7], '10:00 PM'], [start[8], '11:00 PM']]) + [[round(S(8, 2), 2), '11:59 PM']],
            'villagers': [[0, 20921], [start[2] + 0.3, 20921], [E(2, 1), 20931]], 'houses': [[0, 22485], [start[2] + 0.3, 22485], [E(2, 1), 22495]],
            'dragon': [[0, 80], [TICK, 80], [TICK + 0.1, 79]], 'dragonPulse': [round(TICK + 0.1, 2)], 'rules': [[0, 5]],
            'deltas': [{'t0': round(start[2] + 0.4, 2), 'text': '+10', 'color': '#ffd43b'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 104, 'key': 'D', 'sections': [[0, 'rise'], [round(start[2] - 0.06, 2), 'build'], [round(start[3] - 0.06, 2), 'rise'], [round(start[4] - 0.06, 2), 'build'], [round(start[5] - 0.06, 2), 'calm'], [round(start[6] - 0.06, 2), 'battle'],
                                                              [round(start[7] - 0.06, 2), 'sad'], [round(start[8] - 0.06, 2), 'end']]},
              'sfx': sorted([s_ for s_ in sfx if s_[1]]), 'voice': [[f'voice/tight-{k:02d}.wav', start[k]] for k in range(1, NT + 1)]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), f'· spectacle at {SPEC:.1f} s', '· takes', {k: start[k] for k in start})
