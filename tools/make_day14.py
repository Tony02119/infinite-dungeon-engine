"""Infinite Wood · Day 14 — "The Leader of the Elf City", cut on the voice (8 ElevenLabs takes in episodes/day14/voice), built on the audience analysis (17-analyse-audience.md).
Numbers: 22,500 subscribers (+100), villagers 21,241 -> 21,341, houses 21,805 -> 21,905, Dragon King 87 -> 86, 5 rules, 0 dead.
Top comment: @iaco.guidi__11, 77 likes: leader of the elf city, an alliance with the village, the name Denji Heart.
The great tree chooses Denji Heart, a young elf, as LEADER of the elf city (not a king: there is a Queen of the elves). He keeps the book with us,
the alliance, a road of lanterns to the school of magic. At night the old elder leaves with the last page and carries it north to the Queen.
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'day14')
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
J = lambda n: json.load(open(os.path.join(ROOT, 'data', n)))
D8, D12, D13, D14, C14 = J('day8.json'), J('day12.json'), J('day13.json'), J('day14.json'), J('c14.json')
SUN = [1.0, 0.93, 0.80]
BASE = {'wallStone': 1, 'founderStone': 1, 'forgeStone': 1, 'kitchenStone': 1, 'campStone': 1, 'clouds': 0.5, 'cathedral': 1, 'rose': 1, 'crushN': 113, 'print3': 1,
        'built7': 900, 'built8': 600, 'lib': 1, 'glass': 1, 'tower': 1, 'scope': -0.9, 'doors': 1, 'runes': 1, 'wall2': 1, 'ballistas': 1, 'built9': 400, 'built10': 2000}
GAP = {1: 0.3, 2: 0.3, 3: 0.3, 4: 0.4, 5: 0.3, 6: 0.35, 7: 0.45, 8: 0.0}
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
SPLIT_AT = {(1, 0): 3, (3, 1): 5, (6, 1): 3}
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

# ------------------------------------------------------------------ places for Day 14
PI = math.pi
SC = D13['school']; SX, SY = SC['x'], SC['y']; GT = SC['gate']; CT = SC['court']
ES = D13['elfschool']; EXS, EYS = ES['x'], ES['y']; HX, HY = ES['heart']['x'], ES['heart']['y']
EL = D12['elves']; EX, EY = EL['x'], EL['y']; GX, GY = EL['gate']
DJ = D14['denji']; TH = D14['throne']; QX, QY = TH['x'], TH['y']
QS, QCOS = 0.27, 0.86
def Wy(py): return round(QY + (py - 600) * QS / QCOS, 2)                               # picture pixel row -> world y
def QF(w0, w1, cy0=None, cy1=None, cx=471):                                             # a camera move on the painting: frame widths in picture pixels; the top of the frame sits on row 334 unless a centre row is given
    def cy(w, c): return c if c is not None else 334 + w * 16 / 9 / 2
    a, b = cy(w0, cy0), cy(w1, cy1)
    for w, c in ((w0, a), (w1, b)): assert c - w * 8 / 9 >= 333.9 and c + w * 8 / 9 <= 1672.1, (w, c)
    return cam(QX + (cx - 471) * QS, Wy(a), round(540 / (w0 * QS), 3), round(540 / (w1 * QS), 3), y1=Wy(b))
ROAD = D14['road']
RB = [h[:2] for h in C14['houses3'][C14['day13_count']:]]
rbx, rby = sum(p[0] for p in RB[10:40]) / 30, sum(p[1] for p in RB[10:40]) / 30
near_rb = sorted(range(len(RB)), key=lambda i: math.hypot(RB[i][0] - rbx, RB[i][1] - rby))[:5]
GOLDT = [1.0, 0.80, 0.58]; DUSKE = [0.98, 0.72, 0.60]; INSIDE = [0.80, 0.95, 0.85]; MOON = [0.60, 0.70, 0.98]; NIGHTE = [0.55, 0.75, 0.80]
ALL = dict(BASE, built11=900, built12=300, built13=300, built14=200, build13=1.2, nightTint=SUN, wallDead=1, candle12=1, kneel14=0)
def B(**kw): s = dict(ALL); s.update(kw); return s
# the school of the elves: the students stand in rings round the heart (a gap where Denji stands), the elder, Zemo with the book, the Purple Guard
A0, A1 = 1.25, 2 * PI + 0.65
def RINGS(kind='elfkneel'): return [arc(kind, 30, HX, HY, 176, A0, A1), arc(kind, 22, HX, HY, 130, A0 + 0.1, A1 - 0.1), arc(kind, 34, HX, HY, 215, A0 - 0.1, A1 + 0.1)]
ELD_AT = [EXS - 14, EYS + 96]; ZEMO_AT = [EXS + 22, EYS + 150]; BOOK_AT = [EXS + 29, EYS + 149]
ELDER = pts('elfelder', [ELD_AT]); ZEMO = pts('zemo', [ZEMO_AT]); BOOK = pts('book14', [BOOK_AT], h=9)
PG = blk('pguard', 10, EXS - 10, EYS + 190, 120, 26)
DENJI = pts('denji', [DJ])
DJ2 = [ZEMO_AT[0] + 22, ZEMO_AT[1] - 2]                                                # where Denji stands in front of Zemo
def INS(**kw): d = dict(nightTint=INSIDE); d.update(kw); return B(**d)
DIM = dict(hveins13=0.12)

# ================================================================== take 1 · THE GREAT TREE JUST CHOSE A NEW LEADER! / AND FAR AWAY... / A QUEEN IS WATCHING.
# 0 s: the heart of the great tree explodes with light (the brightest image, no title), then the whole city lights up
cut(0.0, cam(HX, HY - 120, 1.55, 1.2), night=0, noHud=True, set=INS(veins14=1, heart14=K((0, 1.0), (1.4, 0.85)), beam14=1, chosen14=1, kneel14=1), crowds=RINGS() + [DENJI])
flash(0.02, 0.6); fx(0.0, 'thunder'); fx(0.05, 'riser'); fx(0.3, 'bells')
a = 1.45
cut(a, cam(EX, EY + 420, 0.40, 0.50, y1=EY + 250), night=0.4, noHud=True, set=B(nightTint=NIGHTE, glow14=g(a, a + 1.0, 0.1, 1)))
fx(a, 'whoosh'); fx(a + 0.2, 'chime'); flash(a + 0.02, 0.35)
a = S(1, 1) - 0.06
cut(a, cam(EX + 300, EY - 2300, 0.2, 0.16, y1=EY - 3300), night=0.55, noHud=True, set=B(nightTint=MOON, glow14=1))
fx(S(1, 1), 'wind')
a = S(1, 2) - 0.06
cut(a, QF(270, 215), night=0, noHud=True, set=B(qdark14=1, qeyes14=g(a + 0.2, a + 0.9, 0, 1)))
fx(S(1, 2), 'hush'); fx(S(1, 2) + 0.3, 'bell')

# ================================================================== take 2 · EVERY FOLLOWER GETS A HOUSE. / 100 NEW ONES TODAY! / AND THE TOP COMMENT DECIDES WHAT HAPPENS.
cut(start[2] - 0.06, cam(rbx, rby, 2.3, 2.7, punch=0.05), night=0, set=B(built14=g(start[2] + 0.2, E(2, 1), 0, 100)),
    labels=[lab(RB[i][0], RB[i][1], 16, 'YOUR NAME', size=16, t0=1.0 + 0.14 * k) for k, i in enumerate(near_rb)])
cards.append({'type': 'stats', 't0': round(start[2], 2), 't1': round(E(2, 1) + 0.3, 2), 'y': 300, 'head': 'FOLLOWERS', 'count': 22500, 'roll': 1.4,
              'line1': '21,341 VILLAGERS', 'line2': '21,905 HOUSES', 'pill': '1 FOLLOWER = 1 HOUSE'})
fx(start[2], 'pops'); fx(start[2] + 0.9, 'chime'); fx(start[2] + 1.5, 'pops'); fx(start[2] + 2.2, 'pop')
cut(S(2, 2) - 0.06, cam(EX - 500, EY + 900, 0.36, 0.46, x1=EX - 200, y1=EY + 500), night=0, set=B(nightTint=GOLDT))
cards.append({'type': 'mlc', 't0': round(S(2, 2) + 0.1, 2), 't1': round(start[3] - 0.1, 2), 'y': 300, 'text': 'LEADER OF THE ELF CITY'}); fx(S(2, 2) + 0.1, 'pop')

# ================================================================== take 3 · 77 LIKES. / "I WANT TO BE THE LEADER OF THE ELF CITY... / AND FORM AN ALLIANCE WITH THE VILLAGE. / CALL ME DENJI HEART." / DONE.
a = start[3] - 0.06
cut(a, cam(HX + 20, HY + 40, 1.5, 1.9, x1=HX + 50, y1=HY + 60), night=0, set=INS(**DIM), crowds=RINGS() + [DENJI, ELDER, PG, ZEMO, BOOK])
cards.append({'type': 'comment', 't0': round(start[3], 2), 't1': round(E(3, 3) + 0.25, 2), 'y': 330, 'user': 'iaco.guidi__11', 'likes': 77,
              'text': 'i would like to be the leader of the elf city and form an alliance with the village please i would like to be name denji heart',
              'typeAt': round(S(3, 1), 2), 'typing': round(E(3, 3) - 0.3 - S(3, 1), 2)})
fx(S(3, 0), 'pop'); fx(S(3, 1), 'creak')
a = S(3, 3) - 0.06
cut(a, cam(DJ[0] - 10, DJ[1] - 30, 3.4, 4.0), night=0, set=INS(**DIM), crowds=RINGS() + [DENJI, ELDER, PG, ZEMO, BOOK])
a = S(3, 4) - 0.06
cut(a, cam(DJ[0], DJ[1] + 16, 6.2, 7.0, punch=0.05), night=0, set=INS(**DIM), crowds=RINGS() + [DENJI])
fx(S(3, 4), 'chime'); flash(S(3, 4), 0.3)

# ================================================================== take 4 · THE ELDER REACHED FOR OUR BOOK. / BUT THE TREE... / WOKE UP. / ONE LIGHT. / THEN A THOUSAND! / AND IT STOPPED... / ON A YOUNG ELF. / DENJI HEART.
a = start[4] - 0.06
cut(a, cam(EXS + 6, EYS + 152, 4.0, 4.5), night=0.1, set=INS(**DIM), crowds=[ELDER, ZEMO, BOOK, PG] + RINGS())
fx(start[4], 'hush'); fx(start[4] + 0.6, 'creak')
a = S(4, 1) - 0.06
cut(a, cam(HX, HY - 170, 2.0, 2.3), night=0.25, set=INS(hveins13=g(S(4, 2), E(4, 2), 0.12, 0.3), heart14=g(S(4, 2), E(4, 2), 0, 0.1)), crowds=RINGS())
fx(S(4, 1), 'wind'); fx(S(4, 2), 'boom')
a = S(4, 3) - 0.06
cut(a, cam(HX, HY - 150, 3.0, 3.3), night=0.25, set=INS(hveins13=0.3, heart14=0.1, veins14=g(S(4, 3), E(4, 3) + 0.1, 0, 0.066)), crowds=RINGS())
fx(S(4, 3), 'zap'); fx(S(4, 3) + 0.2, 'chime')
a = S(4, 4) - 0.06
cut(a, cam(HX, HY - 120, 1.45, 1.2, punch=0.55), night=0.1, set=INS(veins14=g(a, a + 0.7, 0.066, 1), hveins13=g(a, a + 0.5, 0.3, 1), heart14=K((a, 0.1), (a + 0.55, 0.3), (a + 0.75, 1.0), (S(4, 5), 0.9))), crowds=RINGS() + [DENJI, ELDER])
fx(S(4, 4), 'riser'); fx(S(4, 4) + 0.6, 'thunder'); fx(S(4, 4) + 0.65, 'bells'); flash(S(4, 4) + 0.62, 0.75); SPEC = S(4, 4) + 0.62
a = S(4, 5) - 0.06
cut(a, cam(HX + 40, HY + 60, 2.1, 2.5, x1=DJ[0] - 20, y1=DJ[1] - 20), night=0.1, set=INS(veins14=1, heart14=0.5, beam14=g(a, E(4, 5) + 0.25, 0, 0.75)), crowds=RINGS() + [DENJI, ELDER])
fx(S(4, 5), 'whoosh'); fx(S(4, 5) + 0.3, 'wind')
a = S(4, 6) - 0.06
cut(a, cam(DJ[0], DJ[1] + 18, 5.2, 6.2), night=0.1, set=INS(veins14=1, heart14=0.3, beam14=g(a, E(4, 6), 0.75, 1.0)), crowds=RINGS() + [DENJI])
fx(S(4, 6), 'chime'); fx(E(4, 6) - 0.2, 'zap')
a = S(4, 7) - 0.06
cut(a, cam(DJ[0], DJ[1] + 16, 7.0, 7.8, punch=0.12), night=0.1, set=INS(veins14=1, heart14=0.15, beam14=1, chosen14=g(a, a + 0.5, 0, 1)), crowds=RINGS() + [DENJI],
    labels=[lab(DJ[0], DJ[1], 34, 'DENJI HEART', sub='@iaco.guidi__11', size=16, t0=0.25)])
flash(S(4, 7) + 0.06, 0.45); fx(S(4, 7), 'impact'); fx(S(4, 7) + 0.2, 'bells')

# ================================================================== take 5 · LEADER OF THE ELF CITY. / NOT A KING. / A LEADER. / HIS FIRST ORDER? / "KEEP YOUR BOOK."
CH = dict(veins14=1, heart14=0.12, beam14=1, chosen14=1)
a = start[5] - 0.06
cut(a, cam(DJ[0] - 40, DJ[1] - 40, 2.5, 2.2), night=0.05, set=INS(kneel14=g(a + 0.1, a + 0.9, 0, 1), **CH), crowds=RINGS() + [DENJI, PG, ZEMO])
fx(start[5], 'cheers'); fx(start[5] + 0.2, 'steps')
a = S(5, 1) - 0.06
cut(a, cam(DJ[0], DJ[1] + 14, 8.0, 8.6), night=0.05, set=INS(kneel14=1, **CH), crowds=RINGS() + [DENJI])
a = S(5, 2) - 0.06
cut(a, cam(EX, EY + 380, 0.46, 0.54), night=0.3, set=B(nightTint=NIGHTE, glow14=1))
fx(S(5, 2), 'chime')
a = S(5, 3) - 0.06; d = E(5, 3) + 0.15 - a
CH2 = dict(veins14=1, heart14=0.1, beam14=0, chosen14=1, kneel14=1)
cut(a, cam(DJ[0] - 20, DJ[1] + 20, 4.2, 4.8, x1=DJ2[0] - 10, y1=DJ2[1] - 8), night=0.05, set=INS(**CH2), crowds=RINGS() + [col('denji', 1, [DJ, DJ2], 0.0, 1.0, round(d, 2), width=1, spacing=1), ZEMO, BOOK, PG, ELDER])
fx(S(5, 3), 'steps')
a = S(5, 4) - 0.06
cut(a, cam((DJ2[0] + ZEMO_AT[0]) / 2 + 2, DJ2[1] + 15, 7.0, 7.8, punch=0.5), night=0.05, set=INS(**CH2), crowds=[pts('denji', [DJ2]), ZEMO, BOOK, PG])
fx(S(5, 4), 'chime'); fx(S(5, 4) + 0.5, 'pop')

# ================================================================== take 6 · AN ALLIANCE! / OUR VILLAGE... AND THE CITY OF THE ELVES. / A ROAD OF LANTERNS. / AND THEIR STUDENTS... / WALK INTO OUR SCHOOL.
a = start[6] - 0.06
cut(a, cam((DJ2[0] + ZEMO_AT[0]) / 2, DJ2[1] + 22, 4.6, 5.4, punch=0.08), night=0, set=INS(veins14=1, heart14=K((a, 0.1), (a + 0.25, 0.7), (S(6, 1), 0.45)), chosen14=1, kneel14=0),
    crowds=RINGS() + [pts('denji', [DJ2]), ZEMO, PG])
flash(start[6] + 0.05, 0.55); fx(start[6], 'impact'); fx(start[6] + 0.1, 'cheers'); fx(start[6] + 0.2, 'bells')
a = S(6, 1) - 0.06
cut(a, cam(2500, -1900, 0.125, 0.11, x1=3900, y1=-3700), night=0.4, set=B(nightTint=NIGHTE, glow14=1, lant14=g(a + 0.2, E(6, 1) - 0.1, 0, 1)))
fx(S(6, 1), 'whoosh'); fx(S(6, 1) + 0.4, 'chime'); fx(S(6, 1) + 1.2, 'chime')
a = S(6, 2) - 0.06; d = E(6, 2) + 0.3 - a
WALK = [ROAD[6], ROAD[7], ROAD[8]]
cut(a, cam(3640, -1250, 1.5, 1.8, y1=-1000), night=0.5, set=B(nightTint=NIGHTE, lant14=1), crowds=[col('elfc', 26, WALK, 0.2, 0.42, round(d, 2), width=2, spacing=11)])
fx(S(6, 2), 'march'); fx(S(6, 2) + 0.3, 'chime')
a = S(6, 3) - 0.06; d = TE(6) + 0.35 - a
IN = [[SX, -40], [SX, GT['y'] + 20], [SX, CT['y'] + 40]]
cut(a, cam(SX, GT['y'] + 130, 1.9, 2.3, y1=GT['y'] + 90), night=0.35, set=B(nightTint=GOLDT, lant14=1, flare13=0.5),
    crowds=[col('elfc', 26, IN, 0.0, 0.9, round(d, 2), width=2, spacing=10), blk('student', 12, SX - 36, GT['y'] + 100, 12, 130), blk('student', 12, SX + 36, GT['y'] + 100, 12, 130)])
fx(S(6, 3), 'steps'); fx(S(6, 4), 'cheers'); fx(S(6, 4) + 0.2, 'bells')

# ================================================================== take 7 · BUT THAT NIGHT... / THE OLD ELDER LEFT. / HE DIDN'T TAKE THE BOOK. / HE TOOK... / THE LAST PAGE. / AND HE CARRIED IT NORTH. /
#                                   TO A THRONE OF WHITE ROOTS. / TO THE QUEEN OF THE ELVES. / SHE LOOKED AT OUR VILLAGE... / AND SMILED.
a = start[7] - 0.06
cut(a, cam(EX - 300, EY + 700, 0.5, 0.58), night=0.75, set=B(nightTint=MOON, glow14=0.75))
fx(start[7], 'hush'); fx(start[7] + 0.2, 'wind')
a = S(7, 1) - 0.06; d = E(7, 1) + 0.3 - a
OUT = [[GX + 170, GY - 170], [GX - 260, GY + 260]]
cut(a, cam(GX - 20, GY + 20, 2.3, 2.6, x1=GX - 60, y1=GY + 60), night=0.55, set=B(nightTint=MOON, glow14=0),
    crowds=[col('elfelder', 1, OUT, 0.42, 0.62, round(d, 2), width=1, spacing=1), col('hood', 7, OUT, 0.26, 0.46, round(d, 2), width=2, spacing=11, torch=True)])
fx(S(7, 1), 'steps'); fx(S(7, 1) + 0.2, 'door')
a = S(7, 2) - 0.06
cut(a, cam(BOOK_AT[0] + 2, BOOK_AT[1] + 16, 6.4, 7.0), night=0.3, set=INS(veins14=1, heart14=0.08, chosen14=1), crowds=[pts('denji', [DJ2]), ZEMO, BOOK, PG])
fx(S(7, 2), 'chime')
a = S(7, 3) - 0.06
EP_AT = [GX - 190, GY + 190]
cut(a, cam(EP_AT[0] + 3, EP_AT[1] + 16, 6.6, 7.6), night=0.5, set=B(nightTint=MOON, glow14=0), crowds=[pts('elfelder', [EP_AT]), pts('page14', [[EP_AT[0] + 8, EP_AT[1] + 1]], h=13),
                                                                                              pts('hood', [[EP_AT[0] - 18, EP_AT[1] + 16], [EP_AT[0] + 22, EP_AT[1] + 20]], torch=True)])
fx(S(7, 3), 'creak')
cards.append({'type': 'tornpage', 't0': round(S(7, 4) - 0.05, 2), 't1': round(S(7, 5) - 0.1, 2), 'y': 400, 'usAt': round(S(7, 4) + 0.3, 2)})
fx(S(7, 4) - 0.05, 'creak'); fx(S(7, 4), 'impact')
a = S(7, 5) - 0.06; d = E(7, 5) + 0.35 - a
NORTH = [[QX, Wy(1760)], [QX, Wy(1200)]]
cut(a, QF(322, 318, 1385, 1389), night=0, set=B(),
    crowds=[col('elfelder', 1, NORTH, 0.357, 0.571, round(d, 2), width=1, spacing=1), col('page14', 1, [[QX + 8, Wy(1760)], [QX + 8, Wy(1200)]], 0.357, 0.571, round(d, 2), width=1, spacing=1, h=13),
            col('hood', 4, NORTH, 0.26, 0.474, round(d, 2), width=2, spacing=11, torch=True),
            col('spy14', 1, [[QX - 12, Wy(1760)], [QX - 12, Wy(1200)]], 0.10, 0.314, round(d, 2), width=1, spacing=1)])     # the hidden clue: a black hood at the tail (never explained)
fx(S(7, 5), 'march'); fx(S(7, 5) + 0.3, 'wind')
GUARDS = pts('qguard', [[QX - 62, QY + 150 + k * 95] for k in range(5)] + [[QX + 62, QY + 150 + k * 95] for k in range(5)])
ARRIVED = [pts('elfelder', [[QX, QY + 122]]), pts('page14', [[QX + 8, QY + 123]], h=13), blk('hood', 6, QX, QY + 170, 60, 30)]
a = S(7, 6) - 0.06
cut(a, QF(320, 750, 1387, 1003), night=0, set=B())
fx(S(7, 6), 'riser'); fx(S(7, 6) + 0.5, 'bell')
a = S(7, 7) - 0.06
cut(a, QF(520, 440), night=0, set=B(qeyes14=0.2))
flash(S(7, 7) + 0.04, 0.3); fx(S(7, 7), 'impact'); fx(S(7, 7) + 0.3, 'bells')
a = S(7, 8) - 0.06
cut(a, QF(585, 560), night=0, set=B(qeyes14=0.2, qpage14=g(a + 0.1, E(7, 8) + 0.1, 0, 1)))
fx(S(7, 8), 'creak'); fx(S(7, 8) + 0.4, 'chime')
a = S(7, 9) - 0.12
cut(a, QF(300, 215), night=0, set=B(qpage14=0, qeyes14=g(S(7, 9) + 0.1, E(7, 9) + 0.3, 0.05, 0.55)))
fx(S(7, 9), 'hush'); fx(S(7, 9) + 0.3, 'bell')

# ================================================================== take 8 · 21,341 OF US. / 86 DAYS LEFT. / FOLLOW... AND GET YOUR HOUSE!
a = start[8] - 0.06
cut(a, cam(1500, -250, 0.17, 0.15, x1=1700), night=0.4, set=B(nightTint=NIGHTE, flare13=0.5, lant14=1))
fx(start[8], 'whoosh')
a = S(8, 1) - 0.06
cut(a, cam(3250, -760, 0.52, 0.6), night=0.4, set=B(nightTint=NIGHTE, flare13=0.8, lant14=1))
a = S(8, 2) - 0.06
cut(a, cam(rbx, rby, 2.4, 2.8), night=0.35, set=B(nightTint=DUSKE), labels=[lab(RB[i][0], RB[i][1], 16, 'YOUR NAME', size=16, t0=0.2 + 0.12 * k) for k, i in enumerate(near_rb)])
fx(S(8, 2), 'pops')
TICK = S(8, 1) + 0.25; fx(TICK, 'tick')
cut(round(VOICE_END + 0.1, 2), cam(EX, EY + 380, 0.46, 0.42), night=0.35, noHud=True, set=B(nightTint=NIGHTE, glow14=1))
cards.append({'type': 'endcard', 't0': round(VOICE_END + 0.1, 2), 't1': D + 0.5, 'y': 330, 'text': 'DAY 14', 'pill': 'FOLLOW · GET YOUR HOUSE'})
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
    'name': 'Infinite Wood · Day 14 · The Leader of the Elf City', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3,
    'data': {'close': '../data/c14.json', 'day4': '../data/day4.json', 'day5': '../data/day5.json', 'day6': '../data/day6.json', 'day7': '../data/day7.json', 'day8': '../data/day8.json', 'day9': '../data/day9.json',
             'day10': '../data/day10.json', 'day11': '../data/day11.json', 'day12': '../data/day12.json', 'day13': '../data/day13.json', 'day14': '../data/day14.json', 'queen14': '../assets/queen14.jpg'},
    'set': ALL,
    'hud': {'from': round(start[2] - 0.06, 2), 'to': round(S(8, 2) - 0.1, 2), 'day': 14,
            'clock': holds([[start[2], '8:10 AM'], [start[3], '9:00 AM'], [start[4], '9:30 AM'], [S(4, 4), '9:45 AM'], [start[5], '10:00 AM'], [start[6], '11:00 AM'], [S(6, 1), '6:30 PM'],
                            [S(6, 3), '7:30 PM'], [start[7], '11:00 PM'], [S(7, 5), '11:40 PM']]) + [[round(start[8], 2), '11:59 PM']],
            'villagers': [[0, 21241], [start[2] + 0.3, 21241], [E(2, 1), 21341]], 'houses': [[0, 21805], [start[2] + 0.3, 21805], [E(2, 1), 21905]],
            'dragon': [[0, 87], [TICK, 87], [TICK + 0.1, 86]], 'dragonPulse': [round(TICK + 0.1, 2)], 'rules': [[0, 5]],
            'deltas': [{'t0': round(start[2] + 0.4, 2), 'text': '+100', 'color': '#ffd43b'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 104, 'key': 'D', 'sections': [[0, 'rise'], [round(start[2] - 0.06, 2), 'build'], [round(start[4] - 0.06, 2), 'calm'], [round(S(4, 4) - 0.06, 2), 'battle'],
                                                              [round(start[5] - 0.06, 2), 'build'], [round(start[7] - 0.06, 2), 'sad'], [round(start[8] - 0.06, 2), 'end']]},
              'sfx': sorted([s_ for s_ in sfx if s_[1]]), 'voice': [[f'voice/tight-{k:02d}.wav', start[k]] for k in range(1, NT + 1)]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), f'· spectacle at {SPEC:.1f} s')
for k in range(1, NT + 1): print(f'take {k:2d} @ {start[k]:6.2f}')
