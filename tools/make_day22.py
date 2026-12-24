"""Infinite Wood · Day 22 — "The Supreme Sorcerer", cut on the voice (8 ElevenLabs takes in episodes/day22/voice).
Numbers: 23,090 subscribers (+0), villagers 20,931 (no deaths), houses 22,495, Dragon King 79 -> 78, 5 rules.
Top comment: @ali_aldarwish_15, 28 likes ("day 17 of asking"). Protégé: @shuvra65187.
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'day22')
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
J = lambda n: json.load(open(os.path.join(ROOT, 'data', n)))
D4, D12, D13, D14, D15, D16, D17, D18, D19, D20, D21, D22, C22 = J('day4.json'), J('day12.json'), J('day13.json'), J('day14.json'), J('day15.json'), J('day16.json'), J('day17.json'), J('day18.json'), J('day19.json'), J('day20.json'), J('day21.json'), J('day22.json'), J('c22.json')
SUN = [1.0, 0.93, 0.80]
BASE = {'wallStone': 1, 'founderStone': 1, 'forgeStone': 1, 'kitchenStone': 1, 'campStone': 1, 'clouds': 0.5, 'cathedral': 1, 'rose': 1, 'crushN': 113, 'print3': 1,
        'built7': 900, 'built8': 600, 'lib': 1, 'glass': 1, 'tower': 1, 'scope': -0.9, 'doors': 1, 'runes': 1, 'wall2': 1, 'ballistas': 1, 'built9': 400, 'built10': 2000}
GAP = {k: 0.3 for k in range(1, 8)}; GAP.update({1: 0.25, 3: 0.3, 4: 0.35, 5: 0.35, 6: 0.4, 7: 0.7, 8: 0.0})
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
SPLIT_AT = {}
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

# ------------------------------------------------------------------ places for Day 22
PI = math.pi
KE = D15['king_end']; CR = D22['credits']; TX, TY = D22['tower']; AX, AY = D22['arrive']; FR = D22['frozen']; WX, WY = D21['wall_spot']
RB = [h[:2] for h in C22['houses3'][C22['day20_count']:]]
rbx, rby = sum(p[0] for p in RB) / len(RB), sum(p[1] for p in RB) / len(RB)
near_rb = sorted(range(len(RB)), key=lambda i: math.hypot(RB[i][0] - rbx, RB[i][1] - rby))[:5]
SUNRISE = [1.0, 0.84, 0.70]; GOLDT = [1.0, 0.88, 0.74]; DUSKE = [0.98, 0.72, 0.60]; MOON = [0.60, 0.68, 0.98]; COLD = [0.86, 0.92, 1.0]
ALL = dict(BASE, built11=900, built12=300, built13=300, built14=200, built15=200, built16=80, built17=120, built18=200, built19=50, built20=30, built21=10, built22=0, build13=1.2, nightTint=SUN, wallDead=1, candle12=1, lant14=1,
           mine15=1, rotA15=1, rotB15=0, breach15=0, rkx15=900000, rky15=KE[1], rkdir15=1, rkstuck15=1, rkdead15=1, rknosham15=1, fog15=0, yard16=1, tame16=1, rune16=0.35, nests16=5, clean19=1,
           guild19=1, gold19=1, wall19=1, wall219=1, town19=1, founder19=1,
           gx20=D20['sit'][0], gy20=D20['sit'][1], gpose20=4, geyes20=1, gcrack20=0.4, gwater20=0, gmist20=0, gpool20=1, ghole20=1, gclue20=0, gwarm20=1, gtree20=0,
           lake21=0.3, arch21=1, archel21=1, archaim21=0, vil21=1, bless21=0.3, beam21=0, isbless21=0, watch21=0, snow21=0, isk21=1,
           freeze22=0, things22=0, rip22=0, tow22=0, rew22=0, ring22=0, dome22=0, dglow22=1, arrows22=0, eyes22=0, look22=0)
def CY(y, z, f=0.085): return round(y + f * 1116 / z, 1)
def one(kind, x, y, **kw): return blk(kind, 1, x, y, 1, 1, jit=0.01, **kw)
LBL = [('THE FOREST OF ICE', 0, -15500), ('THE BLACK FOREST', -11500, -10500), ('THE SWAMP', -8200, 500), ('THE FOREST OF BLOOD', 1000, 12000), ('THE CANYONS', 21300, -1500), ('THE FOREST OF STONE', 19300, 11500),
       ('THE MIRACLE FOREST', 14000, -13500), ('THE CELESTIAL FOREST', 5500, -30500), ('THE DIAMOND FOREST', 3500, 30000), ('INFINITE WOOD', 0, 0)]
def MAPLABELS(t0=0.2, step=0.12): return [lab(x, y, 0, n, size=17 if n != 'INFINITE WOOD' else 20, t0=t0 + step * k) for k, (n, x, y) in enumerate(LBL)]
SK = 4.2                                                                                  # spirit unit (day21.js: K = 4.2 * isk21)
def head_y(y, z, k=1): return y - 0.7 * z - 26.6 * SK * k                                 # screen y of the spirit's face

def one(kind, x, y, **kw): c = {'kind': kind, 'shape': 'points', 'pts': [[x, y]], 'n': 1}; c.update(kw); return c
GOLD = [1.0, 0.90, 0.70]

# ================================================================== take 1 · AT SIX O'CLOCK THIS MORNING... / TIME STOPPED.
st = S(1, 1)
fxp = FR[0]
cut(0.0, cam(fxp[0] - 20, fxp[1] - 0.7 * fxp[2] + 20, 2.4, 2.9, punch=st), night=0, noHud=True, set=dict(nightTint=SUNRISE, freeze22=K((0, 0), (st, 0), (st + 0.15, 1)), rip22=g(st, st + 1.0, 0, 1), fx22=fxp[0], fy22=fxp[1] - 60, things22=1, ft22=0))
fx(0.0, 'wind'); fx(0.4, 'tick'); fx(1.0, 'tick'); fx(st - 0.05, 'zap'); fx(st, 'hush'); flash(st, 0.4)

# ================================================================== take 2 · 23,000 STRANGERS... / ONE FOLLOWER... / ONE HOUSE. / AND TODAY, / SOMEONE LEARNED TO STOP TIME.
a = start[2] - 0.06; b = S(2, 3) - 0.06
cut(a, cam(0, -300, 0.2, 0.24, punch=0.05), night=0, set=dict(nightTint=GOLDT, freeze22=1, fx22=0, fy22=-300, rip22=0), labels=[lab(RB[i][0], RB[i][1], 16, 'YOUR NAME', size=16, t0=1.6 + 0.14 * k) for k, i in enumerate(near_rb)])
cards.append({'type': 'stats', 't0': round(start[2], 2), 't1': round(b - 0.1, 2), 'y': 300, 'head': 'FOLLOWERS', 'count': 23090, 'roll': 1.4, 'line1': '20,931 VILLAGERS', 'line2': '22,495 HOUSES', 'pill': '1 FOLLOWER = 1 HOUSE'})
fx(start[2], 'pops'); fx(start[2] + 0.9, 'chime')
cut(b, cam(fxp[0], fxp[1] - 60, 1.0, 1.4, punch=0.3), night=0, set=dict(nightTint=GOLDT, freeze22=1, fx22=fxp[0], fy22=fxp[1] - 60, things22=1, rip22=g(b + 0.3, b + 1.3, 0, 1)))
cards.append({'type': 'mlc', 't0': round(b + 0.1, 2), 't1': round(start[3] - 0.1, 2), 'y': 300, 'text': 'THE SUPREME SORCERER'}); fx(b, 'riser'); fx(b + 0.1, 'pop')

# ================================================================== take 3 · HE ASKED 17 DAYS IN A ROW. / TODAY, / HE ARRIVED. / THE SUPREME SORCERER.
a = start[3] - 0.06; b = S(3, 2) - 0.06; c = S(3, 3) - 0.06
cut(a, cam(TX, TY - 120, 0.5, 0.6), night=0, set=dict(nightTint=GOLD), crowds=[pts('student', [[TX - 60 + 24 * k, TY + 60] for k in range(6)], face=-1)]); fx(a, 'bell'); fx(a + 0.6, 'crowd')
SC0, SC1 = (AX + 10, AY + 190), (AX + 10, AY + 10)
cut(b, cam(AX + 40, CY(AY - 10, 2.6), 2.6, 2.9), night=0, set=dict(nightTint=GOLD), crowds=[one('sorc', SC0[0], SC0[1], face=-1, keys=[[0, {'x': SC0[0], 'y': SC0[1], 'moving': 1}], [round(c - b + 0.3, 2), {'x': SC1[0], 'y': SC1[1], 'moving': 0}, 'linear']])])
fx(b, 'steps'); fx(b + 0.5, 'tick')
cut(c, cam(SC1[0], CY(SC1[1] - 22, 4.2), 4.2, 4.8), night=0, set=dict(nightTint=GOLD, ft22=1), crowds=[one('sorc', SC1[0], SC1[1], face=-1, cast=g(c, c + 1.0, 0, 1))],
    labels=[lab(SC1[0], SC1[1] - 60, 0, CR['sorcerer'], sub='THE SUPREME SORCERER', size=13, t0=0.4)])
fx(c, 'chime'); fx(c + 0.4, 'pop'); flash(c + 0.3, 0.25)

# ================================================================== take 4 · EVEN OUR OLD WIZARD... / BOWED. / A TOWER FELL. / AND HE PUT IT BACK... / STONE BY STONE.
a = start[4] - 0.06; b = S(4, 2) - 0.06; d = S(4, 3) - 0.06; bw = S(4, 1)
cut(a, cam(SC1[0] - 20, CY(SC1[1] - 22, 3.6), 3.6, 3.9), night=0, set=dict(nightTint=GOLD), crowds=[one('sorc', SC1[0], SC1[1], face=-1), one('oldbow', SC1[0] - 40, SC1[1] - 5, face=1, bow=g(bw - 0.3, bw + 0.3, 0, 1))])
fx(bw, 'hush')
fall0, fall1 = b + 0.1, S(4, 2) + 1.0; rw0, rw1 = d + 0.2, VOICE_END if False else S(4, 4) + 1.2
cut(b, cam(TX, CY(TY - 90, 1.25), 1.25, 1.35), night=0, shakes=[[0.4, 5]], set=dict(nightTint=GOLD, tow22=K((b, 0), (fall1, 1)), rew22=0), crowds=[one('sorc', TX + 20, TY + 85, face=-1)])
fx(b + 0.1, 'creak'); fx(b + 0.5, 'smash'); fx(b + 0.8, 'stone')
cut(d, cam(TX, CY(TY - 90, 1.25), 1.3, 1.45), night=0, set=dict(nightTint=GOLD, tow22=K((d, 1), (rw0, 1), (rw1, 0)), rew22=K((d, 0), (rw0, 1), (rw1 + 0.2, 1), (rw1 + 0.5, 0)), freeze22=0), crowds=[one('sorc', TX + 20, TY + 85, face=-1, cast=1), one('protege', TX + 55, TY + 95, face=-1)])
fx(d + 0.2, 'riser'); fx(rw0 + 0.4, 'tick'); fx(rw0 + 0.8, 'tick'); fx(rw1, 'chime'); fx(rw1 + 0.1, 'cheers')

# ================================================================== take 5 · THEN HE DREW A CIRCLE AROUND THE WHOLE CITY... / AND THE SKY CLOSED OVER US.
a = start[5] - 0.06; b = S(5, 1) - 0.06
cut(a, cam(0, -300, 0.11, 0.095), night=0, set=dict(nightTint=GOLD, ring22=g(a + 0.2, b, 0, 1)))
fx(a, 'riser'); fx(a + 1.0, 'tick'); fx(a + 2.0, 'tick'); fx(b - 0.1, 'chime')
cut(b, cam(0, -900, 0.095, 0.085), night=0, shake=2, set=dict(nightTint=GOLD, ring22=1, dome22=g(b, start[6] + 0.2, 0, 1)))
fx(b, 'rise' if False else 'riser'); fx(b + 0.6, 'boom'); fx(start[6] - 0.2, 'impact'); flash(start[6] - 0.15, 0.5); SPEC = start[6] - 0.15

# ================================================================== take 6 · A DOME OF TIME. / EVERY ARROW FIRED AT IT... / JUST STOPS. / NOTHING CAN ATTACK US NOW.
a = start[6] - 0.06; b = S(6, 1) - 0.06; c = S(6, 3) - 0.06
DM = dict(nightTint=GOLD, ring22=1, dome22=1)
cut(a, cam(1400, -2400, 0.16, 0.19, x1=600, y1=-1800), night=0, set=DM); fx(a, 'chime')
cut(b, cam(0, -4250, 0.32, 0.36), night=0, set=dict(DM, arrows22=g(b, S(6, 2) + 0.4, 0, 1))); fx(b, 'arrows'); fx(S(6, 2) - 0.1, 'zap'); fx(S(6, 2), 'hush')
cut(c, cam(0, -300, 0.085, 0.1), night=0, set=dict(DM, arrows22=1)); fx(c, 'cheers')

# ================================================================== take 7 · HE HAS A PROTÉGÉ NOW. / TONIGHT, / THE DOME IS GLOWING. / AND IN THE NORTH... / THE EYES THAT WERE WATCHING US... / LOOKED AWAY.
a = start[7] - 0.06; b = S(7, 1) - 0.06; d = S(7, 3) - 0.06; e5 = S(7, 5)
cut(a, cam(SC1[0] + 15, CY(SC1[1] - 22, 3.6), 3.6, 3.9), night=0.2, set=dict(DM, nightTint=DUSKE), crowds=[one('sorc', SC1[0], SC1[1], face=1), one('protege', SC1[0] + 36, SC1[1] + 8, face=-1)],
    labels=[lab(SC1[0] + 36, SC1[1] - 30, 0, CR['protege'], sub='THE PROTÉGÉ', size=13, t0=0.3)])
fx(a, 'chime'); fx(a + 0.4, 'pop')
cut(b, cam(0, -500, 0.1, 0.09), night=0.72, set=dict(DM, nightTint=MOON, dglow22=1.6)); fx(b, 'hush'); fx(b + 0.6, 'bell')
cut(d, cam(0, CY(-8000, 0.3), 0.26, 0.32, punch=0.4), night=0.8, set=dict(DM, nightTint=MOON, dglow22=1.6, eyes22=1, ex22=0, ey22=-8000, look22=g(e5 - 0.1, e5 + 0.8, 0, 1)))
fx(d, 'wind'); fx(d + 1.0, 'growl'); fx(e5, 'whoosh')

# ================================================================== take 8 · 20,931 OF US. / 78 DAYS LEFT. / FOLLOW... / AND GET YOUR HOUSE!
NT_ = dict(DM, nightTint=MOON, dglow22=1.4)
a = start[8] - 0.06
cut(a, cam(300, -600, 0.13, 0.11), night=0.35, set=dict(NT_, nightTint=DUSKE)); fx(start[8], 'whoosh')
a = S(8, 1) - 0.06
cut(a, cam(4500, -200, 0.02, 0.0124), night=0, set=dict(NT_, nightTint=SUN), labels=MAPLABELS(0.15, 0.05))
TICK = S(8, 1) + 0.25; fx(TICK, 'tick')
a = S(8, 2) - 0.06
cut(a, cam(rbx, rby, 2.2, 2.6), night=0.3, set=dict(NT_, nightTint=DUSKE), labels=[lab(RB[i][0], RB[i][1], 16, 'YOUR NAME', size=16, t0=0.2 + 0.12 * k) for k, i in enumerate(near_rb)])
fx(S(8, 2), 'pops')
e0 = round(VOICE_END + 0.1, 2)
cut(e0, cam(0, -900, 0.1, 0.11), night=0.6, noHud=True, set=dict(NT_))
cards.append({'type': 'endcard', 't0': e0, 't1': D + 0.5, 'y': 330, 'text': 'DAY 22', 'pill': 'FOLLOW · GET YOUR HOUSE'})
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
    'name': 'Infinite Wood · Day 22 · The Supreme Sorcerer', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3,
    'data': {'close': '../data/c22.json', 'day4': '../data/day4.json', 'day5': '../data/day5.json', 'day6': '../data/day6.json', 'day7': '../data/day7.json', 'day8': '../data/day8.json', 'day9': '../data/day9.json',
             'day10': '../data/day10.json', 'day11': '../data/day11.json', 'day12': '../data/day12.json', 'day13': '../data/day13.json', 'day14': '../data/day14.json', 'day15': '../data/day15.json', 'day16': '../data/day16.json', 'day17': '../data/day17.json', 'day18': '../data/day18.json', 'day19': '../data/day19.json', 'day20': '../data/day20.json', 'day21': '../data/day21.json', 'day22': '../data/day22.json'},
    'set': ALL,
    'hud': {'from': round(start[2] - 0.06, 2), 'to': round(e0 - 0.02, 2), 'day': 22,
            'clock': holds([[start[2], '6:00 AM'], [start[3], '6:00 AM'], [start[4], '9:10 AM'], [start[5], '11:30 AM'], [start[6], '11:45 AM'], [start[7], '10:00 PM'], [start[8], '11:00 PM']]) + [[round(S(8, 2), 2), '11:59 PM']],
            'villagers': [[0, 20931]], 'houses': [[0, 22495]],
            'dragon': [[0, 79], [TICK, 79], [TICK + 0.1, 78]], 'dragonPulse': [round(TICK + 0.1, 2)], 'rules': [[0, 5]],
            'deltas': []},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 104, 'key': 'D', 'sections': [[0, 'rise'], [round(start[2] - 0.06, 2), 'build'], [round(start[3] - 0.06, 2), 'rise'], [round(start[4] - 0.06, 2), 'build'], [round(start[5] - 0.06, 2), 'calm'], [round(start[6] - 0.06, 2), 'battle'],
                                                              [round(start[7] - 0.06, 2), 'sad'], [round(start[8] - 0.06, 2), 'end']]},
              'sfx': sorted([s_ for s_ in sfx if s_[1]]), 'voice': [[f'voice/tight-{k:02d}.wav', start[k]] for k in range(1, NT + 1)]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), f'· spectacle at {SPEC:.1f} s', '· takes', {k: start[k] for k in start})
