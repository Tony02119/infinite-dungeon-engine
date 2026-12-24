"""Infinite Wood · Day 18 — "The Shadow Clan", cut on the voice (10 ElevenLabs takes in episodes/day18/voice).
Numbers: 23,000 subscribers (+200), villagers 20,641 -> 20,841 (no deaths), houses 22,205 -> 22,405, Dragon King 83 -> 82, 5 rules.
Top comment: @its__shivansh_here, 56 likes ("day 15 of asking"). Credits agreed by the producer: leader @its__shivansh_here, seconds @bynrapz and @zak5him,
advisor @jeppie1604, first shadows @xgroeneveld2026 @blakemcdonald__ @saulsseguraa @jamesehrwen.
Hidden clue: an empty cage in the camp of the dark elves, for half a second.
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'day18')
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
J = lambda n: json.load(open(os.path.join(ROOT, 'data', n)))
D4, D12, D13, D14, D15, D16, D17, D18, C18 = J('day4.json'), J('day12.json'), J('day13.json'), J('day14.json'), J('day15.json'), J('day16.json'), J('day17.json'), J('day18.json'), J('c18.json')
SUN = [1.0, 0.93, 0.80]
BASE = {'wallStone': 1, 'founderStone': 1, 'forgeStone': 1, 'kitchenStone': 1, 'campStone': 1, 'clouds': 0.5, 'cathedral': 1, 'rose': 1, 'crushN': 113, 'print3': 1,
        'built7': 900, 'built8': 600, 'lib': 1, 'glass': 1, 'tower': 1, 'scope': -0.9, 'doors': 1, 'runes': 1, 'wall2': 1, 'ballistas': 1, 'built9': 400, 'built10': 2000}
GAP = {k: 0.3 for k in range(1, 10)}; GAP.update({1: 0.15, 5: 0.4, 7: 0.4, 8: 0.6, 9: 0.45, 10: 0.0})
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
SPLIT_AT = {(2, 1): 4}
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

# ------------------------------------------------------------------ places for Day 18
PI = math.pi
KE = D15['king_end']; PL = D16['places']; ED = PL['edge']; BE = PL['beast']; TRAIL = D16['trail']
CX, CY0 = D18['camp']; CR = D18['credits']
RB = [h[:2] for h in C18['houses3'][C18['day17_count']:]]
rbx, rby = sum(p[0] for p in RB[60:120]) / 60, sum(p[1] for p in RB[60:120]) / 60
near_rb = sorted(range(len(RB)), key=lambda i: math.hypot(RB[i][0] - rbx, RB[i][1] - rby))[:5]
MOON = [0.60, 0.70, 0.98]; VIOLET = [0.74, 0.60, 0.98]; DAWN = [1.0, 0.80, 0.70]; DUSKE = [0.98, 0.72, 0.60]
ALL = dict(BASE, built11=900, built12=300, built13=300, built14=200, built15=200, built16=80, built17=120, built18=200, build13=1.2, nightTint=SUN, wallDead=1, candle12=1, lant14=1,
           mine15=1, rotA15=1, rotB15=1, breach15=1, rkx15=KE[0], rky15=KE[1], rkdir15=1, rkstuck15=1, rkdead15=1, rknosham15=1, fog15=0.25, yard16=1, tame16=1, rune16=0.35, nests16=5)
def CY(y, z, f=0.085): return round(y + f * 1116 / z, 1)
def one(kind, x, y, **kw): return blk(kind, 1, x, y, 1, 1, jit=0.01, **kw)
LBL = [('THE FOREST OF ICE', 0, -15500), ('THE BLACK FOREST', -11500, -10500), ('THE SWAMP', -8200, 500), ('THE FOREST OF BLOOD', 1000, 12000), ('THE CANYONS', 21300, -1500), ('THE FOREST OF STONE', 19300, 11500),
       ('THE MIRACLE FOREST', 14000, -13500), ('THE CELESTIAL FOREST', 5500, -30500), ('THE DIAMOND FOREST', 3500, 30000), ('INFINITE WOOD', 0, 0)]
def MAPLABELS(t0=0.2, step=0.12): return [lab(x, y, 0, n, size=17 if n != 'INFINITE WOOD' else 20, t0=t0 + step * k) for k, (n, x, y) in enumerate(LBL)]
NIGHT = dict(nightTint=MOON); FOREST = dict(nightTint=VIOLET, beast16=1, sleep16=1, deyes15=0.6, fog15=0.3)
SQ = (0, 1155)                                                                          # the market square
ROOF = 1318.5; RZ = 17                                                                  # the roofs of the south row, height of a roof
LX = 14; S1X, S2X, AX = -23, 32, 51
def LORDS(**kw): return [one('shadowlord', LX, ROOF, z=RZ, hero=1, face=1, k=1.5), one('shadowlord', S1X, ROOF, z=RZ, hero=2, face=1, k=1.4), one('shadowlord', S2X, ROOF, z=RZ, hero=2, face=-1, k=1.4), one('shadowlord', AX, ROOF, z=RZ, hero=3, face=-1, k=1.4)]
FOLK = [[SQ[0] - 60 + 17 * k + 6 * (k % 3), SQ[1] - 14 + 13 * (k % 4)] for k in range(8)]
STREAM = [[SQ[0] + 160, SQ[1] - 20], [SQ[0] + 20, SQ[1] + 10], [SQ[0] - 140, SQ[1] - 30]]

# ================================================================== take 1 · FIFTEEN DAYS HE ASKED. / TODAY... / THE ANSWER IS YES.
a1 = S(1, 1) - 0.06
cut(0.0, cam(SQ[0], SQ[1] - 10, 3.0, 3.4, punch=0.05), night=0.55, noHud=True, set=NIGHT,
    crowds=[pts('folk', FOLK, face=1, moving=False), col('shade', 46, STREAM, 0.0, 1.0, a1 + 0.5, width=8, spacing=9, face=-1, moving=True)])
flash(0.02, 0.3); fx(0.0, 'whoosh'); fx(0.1, 'hush'); fx(0.6, 'wind')
b = S(1, 2) - 0.06
cut(a1, cam(LX, CY(ROOF - RZ * 0.7 - 8, 7.0), 7.0, 7.6), night=0.5, noHud=True, set=NIGHT, crowds=LORDS()[:1])
fx(a1, 'creak')
RING = [[SQ[0] + 60 * math.cos(k / 12 * 2 * PI), SQ[1] + 34 * math.sin(k / 12 * 2 * PI)] for k in range(12)]
cut(b, cam(SQ[0], SQ[1] - 20, 2.4, 2.8, punch=0.35), night=0.5, noHud=True, set=NIGHT,
    crowds=[pts('shade', RING, face=1, rise=g(b + 0.2, b + 0.9, 0, 1)), one('shadowlord', SQ[0], SQ[1] + 4, hero=1, face=1, k=1.6)])
fx(b + 0.3, 'riser'); fx(b + 0.35, 'impact'); flash(b + 0.35, 0.3)

# ================================================================== take 2 · EVERY FOLLOWER GETS A HOUSE. / 200 NEW ONES TODAY! / AND THE TOP COMMENT DECIDES WHAT HAPPENS.
cut(start[2] - 0.06, cam(rbx, rby, 1.9, 2.3, punch=0.05), night=0.2, set=dict(nightTint=DUSKE, built18=g(start[2] + 0.2, S(2, 1) + 1.6, 0, 200)),
    labels=[lab(RB[i][0], RB[i][1], 16, 'YOUR NAME', size=16, t0=1.0 + 0.14 * k) for k, i in enumerate(near_rb)])
cards.append({'type': 'stats', 't0': round(start[2], 2), 't1': round((S(2, 1) + 1.7) - 0.1, 2), 'y': 300, 'head': 'FOLLOWERS', 'count': 23000, 'roll': 1.4,
              'line1': '20,841 VILLAGERS', 'line2': '22,405 HOUSES', 'pill': '1 FOLLOWER = 1 HOUSE'})
fx(start[2], 'pops'); fx(start[2] + 0.9, 'chime'); fx(start[2] + 1.5, 'pops'); fx(start[2] + 2.2, 'pop')
a = (S(2, 1) + 1.7) - 0.06
cut(a, cam(SQ[0], SQ[1] - 30, 1.4, 1.6), night=0.55, set=NIGHT, crowds=[pts('shade', RING, face=1, rise=1), one('shadowlord', SQ[0], SQ[1] + 4, hero=1, face=1, k=1.6)])
cards.append({'type': 'mlc', 't0': round((S(2, 1) + 1.7) + 0.1, 2), 't1': round(start[3] - 0.1, 2), 'y': 300, 'text': 'THE SHADOW CLAN'}); fx((S(2, 1) + 1.7) + 0.1, 'pop')

# ================================================================== take 3 · 56 LIKES. / DAY 15 OF ASKING... / FOR A CLAN OF SHADOW ASSASSINS.
a = start[3] - 0.06
cut(a, cam(SQ[0], SQ[1] - 150, 2.0, 2.3, y1=SQ[1] - 120), night=0.55, set=NIGHT, crowds=[pts('shade', RING, face=1, rise=1), one('shadowlord', SQ[0], SQ[1] + 4, hero=1, face=1, k=1.6)])
cards.append({'type': 'comment', 't0': round(start[3], 2), 't1': round(start[4] - 0.12, 2), 'y': 330, 'user': 'its__shivansh_here', 'likes': 56, 'text': CR['text'],
              'typeAt': round(S(3, 1), 2), 'typing': round(E(3, 2) - 0.3 - S(3, 1), 2)})
fx(S(3, 0), 'pop'); fx(S(3, 1), 'creak')

# ================================================================== take 4 · TONIGHT, / ON THE ROOFS... / THEIR LEADER. / TWO SECONDS IN COMMAND. / AN ADVISOR. / AND THE FIRST SHADOWS.
a = start[4] - 0.06; b = S(4, 2) - 0.06
cut(a, cam(15, CY(ROOF - 30, 2.4), 2.6, 3.0), night=0.5, set=NIGHT, crowds=LORDS())
fx(a, 'wind')
c = S(4, 3) - 0.06
cut(b, cam(LX + 2, CY(ROOF - RZ * 0.7 - 8, 6.5), 6.5, 7.0), night=0.45, set=NIGHT, crowds=LORDS(),
    labels=[lab(LX, ROOF - RZ * 0.7 - 22, 0, CR['leader'], sub='LEADER OF THE SHADOW CLAN', size=15, t0=0.1)])
fx(b, 'clash')
d = S(4, 4) - 0.06; mx = (S1X + S2X) / 2
cut(c, cam(mx, CY(ROOF - RZ * 0.7 - 8, 4.2), 4.2, 4.5), night=0.45, set=NIGHT, crowds=LORDS(),
    labels=[lab(S1X - 6, ROOF - RZ * 0.7 - 24, 0, CR['seconds'][0], sub='SECOND IN COMMAND', size=14, t0=0.1), lab(S2X + 8, ROOF - RZ * 0.7 - 40, 0, CR['seconds'][1], sub='SECOND IN COMMAND', size=14, t0=0.3)])
fx(c, 'clink'); fx(c + 0.3, 'clink')
e_ = S(4, 5) - 0.06
cut(d, cam(AX, CY(ROOF - RZ * 0.7 - 8, 6.5), 6.5, 7.0), night=0.45, set=NIGHT, crowds=LORDS(),
    labels=[lab(AX, ROOF - RZ * 0.7 - 22, 0, CR['advisor'], sub='ADVISOR', size=15, t0=0.05)])
fx(d, 'creak')
SH4 = [[SQ[0] - 51 + 34 * k, SQ[1] + (k % 2) * 16] for k in range(4)]
cut(e_, cam(SQ[0], CY(SQ[1] - 14, 3.0), 3.0, 3.3), night=0.5, set=NIGHT, crowds=[pts('shade', SH4, face=1, rise=g(e_, e_ + 0.5, 0, 1), k=1.3)],
    labels=[lab(p[0], p[1] - 22 - 14 * (k % 2), 0, CR['shadows'][k], size=12, t0=0.3 + 0.12 * k) for k, p in enumerate(SH4)])
fx(e_ + 0.2, 'riser')

# ================================================================== take 5 · THEY CAN BE ANYONE'S SHADOW. / EVEN YOURS.
a = start[5] - 0.06; b = S(5, 1) - 0.06; GX0, GX1, GYY = SQ[0] - 60, SQ[0] + 40, SQ[1] + 20
cut(a, cam(GX0 + 20, CY(GYY - 6, 4.2), 4.2, 4.6, x1=GX1 - 10), night=0.5, set=NIGHT,
    crowds=[one('knight', g(a, start[6], GX0, GX1), GYY, moving=True, face=1), one('shade', g(a, start[6], GX0 - 4, GX1 - 4), GYY - 1, moving=True, face=1, k=1.3, rise=0)])
fx(a, 'steps')
cut(b, cam(GX1 - 36, CY(GYY - 4, 7.5), 7.5, 8.5, punch=0.2), night=0.55, set=NIGHT, crowds=[one('knight', GX1 - 30, GYY, face=1), one('shade', GX1 - 42, GYY - 3, face=1, k=1.3, rise=g(b + 0.2, b + 0.6, 0, 0.75))])
fx(b + 0.2, 'hush'); flash(b + 0.3, 0.15)

# ================================================================== take 6 · THEIR FIRST MISSION... / WHERE THE WOLVES WOULD NOT GO. / THE BLACK FOREST.
a = start[6] - 0.06
cut(a, cam(-5200, -2400, 0.06, 0.07), night=0.4, set=dict(NIGHT, trail16=1), labels=[lab(-11500, -8200, 0, 'THE BLACK FOREST', size=17, t0=0.2), lab(0, 0, 0, 'INFINITE WOOD', size=18, t0=0.1)])
fx(a, 'riser')
b = S(6, 1) - 0.06; c = S(6, 2) - 0.06
EW = [[ED[0] - 90 + 30 * k, ED[1] + 40 + 16 * (k % 2)] for k in range(6)]
cut(b, cam(ED[0], ED[1] - 20, 1.6, 1.8, y1=ED[1] - 60), night=0.55, set=dict(nightTint=VIOLET, trail16=1),
    crowds=[pts('wolf', EW, face=1, sit=1, tame=1, k=1.0, growl=0.5), col('shade', 26, [[ED[0] - 10, ED[1] + 140], [ED[0], ED[1] - 60], [ED[0] + 20, ED[1] - 260]], 0.2, 1.0, c - b + 0.4, width=5, spacing=11, face=1, moving=True)])
fx(b, 'growl'); fx(b + 0.5, 'wind')
cut(c, cam(ED[0] - 40, ED[1] - 300, 1.0, 1.2, y1=ED[1] - 340), night=0.62, set=dict(FOREST, beast16=0), crowds=[col('shade', 22, [[ED[0] + 20, ED[1] - 120], [ED[0] - 40, ED[1] - 300], [CX - 200, CY0 + 120]], 0.0, 0.8, start[7] - c, width=5, spacing=11, face=1, moving=True)])
fx(c, 'hush')

# ================================================================== take 7 · THEY PASSED THE CAMP OF THE DARK ELVES. / THEY WALKED UNDER THE BEASTS. / NOBODY SAW THEM.
a = start[7] - 0.06; b = S(7, 1) - 0.06; c = S(7, 2) - 0.06
ELF = [one('darkelf', CX - 70, CY0 + 40, face=1), one('darkelf', CX + 60, CY0 + 30, face=-1), one('darkelf', CX - 20, CY0 + 70, face=1, weapon='bow'), one('darkelf', CX + 110, CY0 - 30, face=-1), one('darkelf', CX - 130, CY0 - 10, face=1)]
SPATH = [[CX - 260, CY0 + 150], [CX - 40, CY0 + 140], [CX + 220, CY0 + 120]]
cut(a, cam(CX - 20, CY0 + 40, 2.0, 2.3, x1=CX + 30), night=0.5, set=dict(FOREST, cage18=K((a + 0.9, 0), (a + 1.0, 1), (a + 1.5, 1), (a + 1.6, 0))),
    crowds=ELF + [col('shade', 18, SPATH, 0.0, 1.0, b - a + 0.3, width=4, spacing=10, face=1, moving=True)])
fx(a, 'hush'); fx(a + 0.4, 'fire')
cut(b, cam(BE[0], BE[1] + 120, 0.72, 0.8), night=0.55, set=FOREST, crowds=[col('shade', 30, [[CX - 300, CY0 + 120], [BE[0], BE[1] + 280], [BE[0] + 400, BE[1] + 260]], 0.2, 0.9, c - b + 0.4, width=6, spacing=12, face=1, moving=True)])
fx(b, 'wind'); fx(b + 0.6, 'growl')
cut(c, cam(CX + 70, CY(CY0 + 30, 5.6, 0.05), 5.6, 6.0), night=0.5, set=FOREST,
    crowds=[one('darkelf', CX + 60, CY0 + 30, face=-1, look=g(c + 0.3, c + 0.4, 0, 1)), one('darkelf', CX + 110, CY0 - 30, face=-1), pts('shade', [[CX + 30 + 14 * k, CY0 + 60 + 6 * (k % 2)] for k in range(4)], face=1, moving=False)])
fx(c + 0.35, 'creak')

# ================================================================== take 8 · THEN... / ONE EYE OPENED. / AND CLOSED AGAIN.
a = start[8] - 0.06; op = S(8, 1) + 0.05; cl = S(8, 2) + 0.4
cut(a, cam(BE[0] - 40, BE[1] - 120, 1.1, 1.25, punch=op - a), night=0.55, shakes=[[op - a + 0.1, 5]],
    set=dict(FOREST, eye16=K((op, 0), (op + 0.25, 1), (cl, 1), (cl + 0.35, 0))), crowds=[pts('shade', [[BE[0] - 60 + 18 * k, BE[1] + 240 + 8 * (k % 2)] for k in range(7)], face=1)])
fx(op, 'growl'); fx(op + 0.05, 'impact'); flash(op + 0.05, 0.25); fx(cl + 0.3, 'hush'); SPEC = op

# ================================================================== take 9 · AT DAWN, / EVERY SHADOW CAME HOME. / EVERY ONE. / BUT SOMEONE IN OUR VILLAGE... / HAS NO SHADOW.
DAWNS = dict(nightTint=DAWN, dawn18=1)
MK = [[SQ[0] - 70 + 15 * k + 5 * (k % 3), SQ[1] - 18 + 12 * (k % 4)] for k in range(11)]
NS = [SQ[0] + 24, SQ[1] + 12]
a = start[9] - 0.06; b = S(9, 1) - 0.06
cut(a, cam(SQ[0], SQ[1] - 20, 1.6, 1.8), night=0.2, set=dict(DAWNS, dawn18=g(a, a + 1, 0.3, 1)), crowds=[col('shade', 30, [[SQ[0] - 400, SQ[1] - 40], [SQ[0] - 120, SQ[1] - 10], [SQ[0], SQ[1]]], 0.2, 1.0, b - a + 0.3, width=8, spacing=9, face=1, moving=True)])
fx(a, 'chime'); fx(a + 0.3, 'whoosh')
c = S(9, 3) - 0.06
cut(b, cam(SQ[0], CY(SQ[1], 3.0), 3.0, 3.3), night=0.15, set=DAWNS, crowds=[pts('folk', MK, face=1)])
fx(b, 'bell'); fx(b + 0.4, 'crowd')
d = S(9, 4) - 0.06
cut(c, cam(SQ[0] - 30, CY(SQ[1] + 10, 3.6), 3.6, 3.8, x1=SQ[0] + 20), night=0.15, set=DAWNS, crowds=[pts('folk', MK, face=1, moving=True), one('folk', NS[0], NS[1], face=-1, noshadow=1, hood=1, moving=True)])
fx(c, 'hush')
cut(d, cam(NS[0], CY(NS[1] - 6, 6.0), 6.0, 7.6, punch=0.25), night=0.18, set=DAWNS, crowds=[pts('folk', MK[6:], face=1), one('folk', NS[0], NS[1], face=-1, noshadow=1, hood=1)])
fx(d + 0.25, 'impact'); fx(d + 0.3, 'riser')

# ================================================================== take 10 · 20,841 OF US. / 82 DAYS LEFT. / FOLLOW... AND GET YOUR HOUSE!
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
cut(e0, cam(NS[0], CY(NS[1] - 6, 5.0, -0.1), 5.0, 5.4), night=0.18, noHud=True, set=DAWNS, crowds=[pts('folk', MK[6:], face=1), one('folk', NS[0], NS[1], face=-1, noshadow=1, hood=1)])
cards.append({'type': 'endcard', 't0': e0, 't1': D + 0.5, 'y': 330, 'text': 'DAY 18', 'pill': 'FOLLOW · GET YOUR HOUSE'})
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
    'name': 'Infinite Wood · Day 18 · The Shadow Clan', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3,
    'data': {'close': '../data/c18.json', 'day4': '../data/day4.json', 'day5': '../data/day5.json', 'day6': '../data/day6.json', 'day7': '../data/day7.json', 'day8': '../data/day8.json', 'day9': '../data/day9.json',
             'day10': '../data/day10.json', 'day11': '../data/day11.json', 'day12': '../data/day12.json', 'day13': '../data/day13.json', 'day14': '../data/day14.json', 'day15': '../data/day15.json', 'day16': '../data/day16.json', 'day17': '../data/day17.json', 'day18': '../data/day18.json'},
    'set': ALL,
    'hud': {'from': round(start[2] - 0.06, 2), 'to': round(e0 - 0.02, 2), 'day': 18,
            'clock': holds([[start[2], '7:00 PM'], [start[3], '8:30 PM'], [start[4], '11:00 PM'], [start[5], '11:40 PM'], [start[6], '12:30 AM'], [start[7], '2:00 AM'], [start[8], '2:40 AM'],
                            [start[9], '6:00 AM'], [S(9, 3), '6:40 AM'], [start[10], '7:00 AM']]) + [[round(S(10, 2), 2), '7:30 AM']],
            'villagers': [[0, 20641], [start[2] + 0.3, 20641], [S(2, 1) + 1.6, 20841]], 'houses': [[0, 22205], [start[2] + 0.3, 22205], [S(2, 1) + 1.6, 22405]],
            'dragon': [[0, 83], [TICK, 83], [TICK + 0.1, 82]], 'dragonPulse': [round(TICK + 0.1, 2)], 'rules': [[0, 5]],
            'deltas': [{'t0': round(start[2] + 0.4, 2), 'text': '+200', 'color': '#ffd43b'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 104, 'key': 'D', 'sections': [[0, 'build'], [round(start[2] - 0.06, 2), 'rise'], [round(start[4] - 0.06, 2), 'build'], [round(start[6] - 0.06, 2), 'sad'], [round(start[7] - 0.06, 2), 'calm'],
                                                              [round(start[9] - 0.06, 2), 'calm'], [round(S(9, 3) - 0.06, 2), 'sad'], [round(start[10] - 0.06, 2), 'end']]},
              'sfx': sorted([s_ for s_ in sfx if s_[1]]), 'voice': [[f'voice/tight-{k:02d}.wav', start[k]] for k in range(1, NT + 1)]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), f'· spectacle at {SPEC:.1f} s', '· takes', {k: start[k] for k in start})
