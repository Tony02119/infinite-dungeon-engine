"""Infinite Wood · Day 23 — "Game Over", cut on the voice (23 ElevenLabs takes in episodes/day23/voice).
Story chosen by the producer: the goblin @digby_ker25 was a traitor, broke the sorcerer's hourglass, the dome fell, the countdown went to zero and the
Dragon King burned everything. Everyone died, even the founder. Then the real world: a city, one window, a man takes off a VR headset.
Vote: RESTART or NEW GAME. Numbers: 23,090 shown (22,990 real; the village never loses followers), 20,931 dead.
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'day23')
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
J = lambda n: json.load(open(os.path.join(ROOT, 'data', n)))
D4, D12, D13, D14, D15, D16, D17, D18, D19, D20, D21, D22, D23, C23 = J('day4.json'), J('day12.json'), J('day13.json'), J('day14.json'), J('day15.json'), J('day16.json'), J('day17.json'), J('day18.json'), J('day19.json'), J('day20.json'), J('day21.json'), J('day22.json'), J('day23.json'), J('c23.json')
SUN = [1.0, 0.93, 0.80]
BASE = {'wallStone': 1, 'founderStone': 1, 'forgeStone': 1, 'kitchenStone': 1, 'campStone': 1, 'clouds': 0.5, 'cathedral': 1, 'rose': 1, 'crushN': 113, 'print3': 1,
        'built7': 900, 'built8': 600, 'lib': 1, 'glass': 1, 'tower': 1, 'scope': -0.9, 'doors': 1, 'runes': 1, 'wall2': 1, 'ballistas': 1, 'built9': 400, 'built10': 2000}
GAP = {k: 0.3 for k in range(1, 23)}; GAP.update({1: 0.35, 2: 0.35, 4: 0.4, 7: 0.25, 8: 0.35, 11: 0.4, 12: 0.5, 13: 0.5, 14: 0.4, 15: 0.3, 16: 1.3, 17: 0.4, 18: 0.4, 20: 0.4, 21: 0.4, 22: 0.4, 23: 0.0})
NT = 23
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
KE = D15['king_end']; CR = D23['credits']; HGX, HGY = D23['hourglass']; TX, TY = D22['tower']; WX, WY = D21['wall_spot']
RB = [h[:2] for h in C23['houses3'][C23['day20_count']:]]
rbx, rby = sum(p[0] for p in RB) / len(RB), sum(p[1] for p in RB) / len(RB)
near_rb = sorted(range(len(RB)), key=lambda i: math.hypot(RB[i][0] - rbx, RB[i][1] - rby))[:5]
SUNRISE = [1.0, 0.84, 0.70]; GOLDT = [1.0, 0.88, 0.74]; DUSKE = [0.98, 0.72, 0.60]; MOON = [0.60, 0.68, 0.98]; COLD = [0.86, 0.92, 1.0]
ALL = dict(BASE, built11=900, built12=300, built13=300, built14=200, built15=200, built16=80, built17=120, built18=200, built19=50, built20=30, built21=10, built22=0, built23=0, build13=1.2, nightTint=SUN, wallDead=1, candle12=1, lant14=1,
           mine15=1, rotA15=1, rotB15=0, breach15=0, rkx15=900000, rky15=KE[1], rkdir15=1, rkstuck15=1, rkdead15=1, rknosham15=1, fog15=0, yard16=1, tame16=1, rune16=0.35, nests16=5, clean19=1,
           guild19=1, gold19=1, wall19=1, wall219=1, town19=1, founder19=1,
           gx20=D20['sit'][0], gy20=D20['sit'][1], gpose20=4, geyes20=1, gcrack20=0.4, gwater20=0, gmist20=0, gpool20=1, ghole20=1, gclue20=0, gwarm20=1, gtree20=0,
           lake21=0.3, arch21=1, archel21=1, archaim21=0, vil21=1, bless21=0.3, beam21=0, isbless21=0, watch21=0, snow21=0, isk21=1,
           freeze22=0, things22=0, rip22=0, tow22=0, rew22=0, dome22=1, dglow22=1, arrows22=0, eyes22=0, look22=0, ring22=1,
           hg23=0, crack23=0, fall23=0, raze23=0, rzx23=0, rzy23=0, fire23=0, ash23=0, smoke23=0, arch23=0, pass23=0, real23=0, black23=0, wake23=0, phone23=0, choice23=0, wing23=0, hgdesk23=1)
def CY(y, z, f=0.085): return round(y + f * 1116 / z, 1)
def one(kind, x, y, **kw): return blk(kind, 1, x, y, 1, 1, jit=0.01, **kw)
LBL = [('THE FOREST OF ICE', 0, -15500), ('THE BLACK FOREST', -11500, -10500), ('THE SWAMP', -8200, 500), ('THE FOREST OF BLOOD', 1000, 12000), ('THE CANYONS', 21300, -1500), ('THE FOREST OF STONE', 19300, 11500),
       ('THE MIRACLE FOREST', 14000, -13500), ('THE CELESTIAL FOREST', 5500, -30500), ('THE DIAMOND FOREST', 3500, 30000), ('INFINITE WOOD', 0, 0)]
def MAPLABELS(t0=0.2, step=0.12): return [lab(x, y, 0, n, size=17 if n != 'INFINITE WOOD' else 20, t0=t0 + step * k) for k, (n, x, y) in enumerate(LBL)]
SK = 4.2                                                                                  # spirit unit (day21.js: K = 4.2 * isk21)
def head_y(y, z, k=1): return y - 0.7 * z - 26.6 * SK * k                                 # screen y of the spirit's face

def one(kind, x, y, **kw): c = {'kind': kind, 'shape': 'points', 'pts': [[x, y]], 'n': 1}; c.update(kw); return c
GOLD = [1.0, 0.90, 0.70]


def one(kind, x, y, **kw): c = {'kind': kind, 'shape': 'points', 'pts': [[x, y]], 'n': 1}; c.update(kw); return c
NI = dict(nightTint=MOON)
GOB = dict(hood=1, cloak=1, torn=1, scar=1, k=1.7)
ROOM = (30, -520, 40, 30)
def RP(lx, ly): return (ROOM[0] + lx * ROOM[2] / 400, ROOM[1] + ly * ROOM[3] / 300)          # a point of the room drawing -> world
REAL = dict(real23=1)
def RC(lx, ly, z0, z1): x, y = RP(lx, ly); return cam(x, CY(y, z0, 0.07), z0, z1)
DRAG = lambda **kw: dict(dict(dkx23=0, dky23=0, dkz23=900, dka23=PI / 2, dks23=1, dkfire23=0), **kw)

# ================================================================== take 1 · 23 DAYS. / 20,000 PEOPLE. / AND IN ONE NIGHT... / IT WAS ALL GONE.
a = 0.0; c = S(1, 3) - 0.06
cut(0.0, cam(0, -200, 0.11, 0.12), night=0.65, noHud=True, set=dict(NI, dome22=0, raze23=3800, fire23=1, smoke23=1, **DRAG(dkx23=g(0, c, -2600, 2400), dky23=-600, dka23=0.1, dkfire23=1, dkz23=700)))
fx(0.0, 'dragon'); fx(0.1, 'fire'); flash(0.02, 0.3)
cut(c, cam(0, -200, 0.12, 0.11), night=0.2, noHud=True, set=dict(nightTint=DUSKE, dome22=0, raze23=3800, ash23=1, fire23=0.1, smoke23=0.8)); fx(c, 'wind')

# ================================================================== take 2 · 23,000 STRANGERS... / ONE FOLLOWER... / ONE HOUSE. / EVERY COMMENT... / UNTIL A GOBLIN KNOCKED ON OUR GATE.
a = start[2] - 0.06; b = S(2, 3) - 0.06; c = S(2, 4) - 0.06
cut(a, cam(0, -300, 0.2, 0.24, punch=0.05), night=0, set=dict(nightTint=GOLDT), labels=[lab(RB[i][0], RB[i][1], 16, 'YOUR NAME', size=16, t0=1.6 + 0.14 * k) for k, i in enumerate(near_rb)])
cards.append({'type': 'stats', 't0': round(start[2], 2), 't1': round(b - 0.1, 2), 'y': 300, 'head': 'FOLLOWERS', 'count': 23090, 'roll': 1.4, 'line1': '20,931 VILLAGERS', 'line2': '22,495 HOUSES', 'pill': '1 FOLLOWER = 1 HOUSE'})
fx(start[2], 'pops'); fx(start[2] + 0.9, 'chime')
cut(b, cam(0, -800, 0.095, 0.085), night=0.3, set=dict(nightTint=DUSKE))
cut(c, cam(0, CY(2400, 4.5), 4.5, 5.2), night=0.7, set=dict(NI), crowds=[one('gob', 0, 2420, face=-1, lantern=1, **GOB)]); fx(c + 0.4, 'door'); fx(c + 0.9, 'door')

# ================================================================== take 3 · HE SAID HE SURVIVED THE CAVES. / ... JOIN US. / AND THE DOME OF TIME... / LET HIM THROUGH.
a = start[3] - 0.06; b = S(3, 2) - 0.06
cut(a, cam(0, CY(2380, 1.1), 1.1, 1.2), night=0.65, set=dict(NI, arch23=1, archaim21=1), crowds=[one('gob', 0, 2420, face=-1, lantern=1, **GOB)],
    labels=[lab(0, 2370, 0, CR['goblin'], sub='THE LAST GOBLIN', size=14, t0=0.3)]); fx(a, 'creak'); fx(a + 0.4, 'pop')
cut(b, cam(0, CY(3470, 2.6), 2.6, 2.9), night=0.6, set=dict(NI, pass23=g(S(3, 3) - 0.3, S(3, 3) + 0.9, 0, 1), px23=0, py23=3500), crowds=[one('gob', 0, 3560, face=-1, lantern=1, moving=1, keys=[[0, {'y': 3580}], [round(start[4] - b, 2), {'y': 3420}, 'linear']], **GOB)])
fx(S(3, 3) - 0.2, 'chime'); fx(S(3, 3), 'zap')

# ================================================================== take 4 · IT ONLY STOPS THOSE WHO WANT TO HURT US. / THAT'S WHAT WE THOUGHT.
a = start[4] - 0.06; b = S(4, 1) - 0.06
cut(a, cam(0, -900, 0.095, 0.1), night=0.7, set=dict(NI, dglow22=1.5)); fx(a, 'hush')
cut(b, cam(0, CY(1200, 3.6), 3.6, 3.9), night=0.7, set=dict(NI), crowds=[one('gob', 0, 1240, face=-1, moving=1, blade=1, keys=[[0, {'y': 1260}], [round(start[5] - b, 2), {'y': 1180}, 'linear']], **GOB)]); fx(b + 0.3, 'growl')

# ================================================================== take 5 · AT MIDNIGHT, HE WALKED TO THE HEART OF THE CITY. / TO THE SORCERER'S HOURGLASS. / AND HE BROKE IT.
a = start[5] - 0.06; b = S(5, 1) - 0.06; c = S(5, 2) - 0.06; br = S(5, 2) + 0.4
cut(a, cam(HGX + 20, CY(HGY + 60, 3.2), 3.2, 3.5), night=0.7, set=dict(NI), crowds=[one('gob', HGX + 40, HGY + 150, face=-1, moving=1, blade=1, keys=[[0, {'x': HGX + 40, 'y': HGY + 160}], [round(b - a, 2), {'x': HGX + 28, 'y': HGY + 14}, 'linear']], **GOB)]); fx(a, 'bell')
cut(b, cam(HGX, CY(HGY - 30, 6.5), 6.5, 7.2), night=0.7, set=dict(NI), crowds=[one('gob', HGX + 28, HGY + 14, face=-1, blade=1, **GOB)]); fx(b, 'tick'); fx(b + 0.5, 'tick')
cut(c, cam(HGX, CY(HGY - 30, 6.0), 6.0, 5.0, punch=br - c), night=0.7, shake=4, set=dict(NI, hg23=g(br - 0.1, br + 0.5, 0, 1)), crowds=[one('gob', HGX + 28, HGY + 14, face=-1, blade=1, **GOB)],
    labels=[lab(HGX + 28, HGY - 30, 0, CR['goblin'], sub='THE TRAITOR', size=14, t0=round(br - c + 0.2, 2))])
fx(br - 0.05, 'smash'); fx(br, 'clash'); flash(br, 0.6); SPEC = br

# ================================================================== take 6 · THE DOME CRACKED. / THE CLOCK IN THE SKY STOPPED... / AND FELL APART.
a = start[6] - 0.06; b = S(6, 2) - 0.06
cut(a, cam(0, -900, 0.09, 0.095), night=0.7, shakes=[[0.1, 6]], set=dict(NI, hg23=1, crack23=g(a, b, 0.3, 1))); fx(a, 'thunder'); fx(a + 0.2, 'smash')
cut(b, cam(0, -900, 0.095, 0.1), night=0.75, shake=4, set=dict(NI, hg23=1, crack23=1, fall23=g(b, start[7], 0, 1), dome22=g(b + 0.4, start[7], 1, 0), ring22=g(b + 0.4, start[7], 1, 0))); fx(b, 'boom'); fx(b + 0.5, 'impact')

# ================================================================== take 7 · AND THE COUNTDOWN... / WENT TO ZERO.
NOD = dict(NI, hg23=1, dome22=0, ring22=0)
a = start[7] - 0.06; z0 = S(7, 1)
cut(a, cam(0, -5600, 0.16, 0.2, punch=z0 - a), night=0.8, set=NOD); fx(a, 'tick'); fx(a + 1.0, 'tick'); fx(a + 2.0, 'tick'); fx(z0, 'boom'); flash(z0, 0.4); TICK = z0

# ================================================================== take 8 · THE DRAGON KING. / NOT IN 77 DAYS. / TONIGHT.
a = start[8] - 0.06; c = S(8, 2) - 0.06
cut(a, cam(0, -5200, 0.15, 0.13), night=0.8, shake=3, set=dict(NOD, **DRAG(dkx23=0, dky23=g(a, start[9], -6000, -4300), dkz23=g(a, start[9], 200, 900), dka23=PI / 2)))
fx(a, 'roar'); fx(a + 0.3, 'dragon')
cut(c, cam(0, -4500, 0.35, 0.42), night=0.8, set=dict(NOD, **DRAG(dky23=-4300, dkz23=900, dka23=PI / 2, dkfire23=g(c, c + 0.4, 0, 1), dfx23=0, dfy23=-3500))); fx(c, 'roar'); fx(c + 0.2, 'fire'); flash(c + 0.2, 0.3)

# ================================================================== take 9 · HE WAS BIGGER THAN THE MOUNTAIN... / HIS WINGS COVERED THE MOON.
a = start[9] - 0.06; b = S(9, 1) - 0.06
GX, GY = D20['sit']
cut(a, cam(GX - 300, GY - 700, 0.14, 0.16), night=0.75, set=dict(NOD, **DRAG(dkx23=g(a, b, GX - 3000, GX + 600), dky23=GY - 600, dkz23=700, dka23=0.2)))
fx(a, 'whoosh'); fx(a + 0.4, 'wind')
cut(b, cam(-300, -2600, 0.45, 0.38), night=0.85, set=dict(NOD, **DRAG(dkx23=-300, dky23=-2400, dkz23=900, dka23=PI / 2, dkflap23=g(b, start[10], 0, 3)))); fx(b, 'whoosh'); fx(b + 0.6, 'roar')

# ================================================================== take 10 · HIS FIRST BREATH TOOK THE NORTH WALL. / THE BLUE ARROWS MELTED IN THE AIR.
a = start[10] - 0.06; b = S(10, 1) - 0.06
cut(a, cam(0, -2700, 0.2, 0.22), night=0.75, shake=5, set=dict(NOD, raze23=g(a + 0.3, b + 0.3, 0, 800), rzx23=0, rzy23=-2340, fire23=1, smoke23=1, **DRAG(dky23=-3400, dkz23=900, dka23=PI / 2, dkfire23=1, dfx23=0, dfy23=-2400)))
fx(a, 'fire'); fx(a + 0.3, 'boom'); flash(a + 0.3, 0.5)
cut(b, cam(-150, -2316 - 0.7 * 112 + 22, 3.2, 3.6), night=0.7, set=dict(NOD, arch21=1, archel21=1, archaim21=1, raze23=900, rzx23=0, rzy23=-2340, fire23=1, smoke23=0.6)); fx(b, 'arrows'); fx(b + 0.3, 'fire')

# ================================================================== take 11 · THE GIANT STOOD UP... / THE GRIFFINS TOOK OFF. / THE ICE SPIRIT FROZE THE SKY. / IT WASN'T ENOUGH.
a = start[11] - 0.06; b = S(11, 1) - 0.06; c = S(11, 2) - 0.06; d = S(11, 3) - 0.06
FB = dict(NOD, raze23=1400, rzx23=0, rzy23=-2000, fire23=1, smoke23=1)
cut(a, cam(GX, GY - 650, 0.32, 0.3), night=0.7, shake=5, set=dict(FB, gx20=GX, gy20=GY, gpose20=g(a + 0.2, b, 4, 2), geyes20=1, gcrack20=1)); fx(a + 0.2, 'stone'); fx(a + 0.9, 'boom')
cut(b, cam(1655, CY(1600, 0.9), 0.9, 0.8), night=0.7, set=FB, crowds=[one('griffin', 1500 + 70 * k, 1660 + 30 * k, z=g(b, b + 1.4, 0, 220), rider=1, face=1, k=1.6, flap=10) for k in range(3)]); fx(b, 'whoosh'); fx(b + 0.3, 'horn')
cut(c, cam(0, -2700, 1.0, 0.9), night=0.7, set=dict(FB, isx21=0, isy21=-2640, isz21=40, iswake21=1, isbless21=1, snow21=1)); fx(c, 'wind'); fx(c + 0.2, 'zap')
cut(d, cam(0, -1500, 0.16, 0.14), night=0.75, shake=6, set=dict(NOD, raze23=g(d, start[12], 1400, 2600), rzx23=0, rzy23=-800, fire23=1, smoke23=1, **DRAG(dkx23=g(d, start[12], -1800, 1800), dky23=-1500, dkz23=800, dka23=0, dkfire23=1)))
fx(d, 'roar'); fx(d + 0.2, 'fire'); flash(d + 0.2, 0.3)

# ================================================================== take 12 · THE GREAT WALL. / THE SECOND WALL. / THE SCHOOL. / THE CATHEDRAL. / THE GUILD. / EVERY HOUSE. / EVERY NAME.
BURN = dict(NOD, raze23=4200, rzx23=0, rzy23=0, fire23=1, smoke23=1)
spots = [(0, -1248, 0.5), (0, -1248, 0.5), (1655, -1655, 0.5), (TX, TY - 100, 0.5), (-20, 760, 1.0), (-210, 905, 1.6), (500, 600, 1.2), (RB[near_rb[0]][0], RB[near_rb[0]][1], 2.2)]
for i_, (x_, y_, z_) in enumerate(spots):
    if i_ == 0: continue
    t_ = start[12] - 0.06 if i_ == 1 else S(12, i_) - 0.06
    lb = [lab(RB[i][0], RB[i][1], 16, 'YOUR NAME', size=16, t0=0.1 + 0.1 * k) for k, i in enumerate(near_rb)] if i_ == 7 else []
    cut(t_, cam(x_, y_ - 80 / z_, z_, z_ * 1.1), night=0.7, set=BURN, labels=lb); fx(t_, 'fire' if i_ % 2 else 'smash')

# ================================================================== take 13 · BY MORNING, / THERE WAS NOTHING LEFT... / BUT ASH.
ASH = dict(nightTint=DUSKE, hg23=1, dome22=0, ring22=0, raze23=4200, rzx23=0, rzy23=0, fire23=0.08, ash23=1, smoke23=0.7, gx20=99999, gy20=99999)
a = start[13] - 0.06
cut(a, cam(0, -300, 0.14, 0.1), night=0.25, set=ASH); fx(a, 'wind'); fx(a + 0.5, 'hush')

# ================================================================== take 14 · 20,931 VILLAGERS. / EVERYONE.
a = start[14] - 0.06
cut(a, cam(36, CY(-52, 4.5), 4.5, 4.0), night=0.3, set=ASH)
cards.append({'type': 'stats', 't0': round(start[14], 2), 't1': round(start[15] - 0.15, 2), 'y': 300, 'head': 'THE DEAD', 'count': 20931, 'roll': 2.0, 'line1': 'RULE 5', 'line2': 'WE NEVER FORGET', 'pill': 'EVERYONE'})
fx(a, 'bell'); fx(S(14, 1), 'impact')

# ================================================================== take 15 · EVEN THE FOUNDER. / THE ONE WHO BUILT THE VERY FIRST HOUSE. / THE FIRE TOOK HIM TOO.
a = start[15] - 0.06; c = S(15, 2) - 0.06
FD = dict(NI, hg23=1, dome22=0, ring22=0, raze23=4200, rzx23=0, rzy23=0, fire23=1, smoke23=0.8)
cut(a, cam(20, CY(30, 5.0), 5.0, 5.6), night=0.6, set=FD, crowds=[one('founder', 30, 50, face=-1, k=1.7)], labels=[lab(30, 20, 0, 'THE FOUNDER', sub='DAY 1 · THE FIRST HOUSE', size=14, t0=0.3)]); fx(a, 'fire')
cut(c, cam(20, CY(30, 5.6), 5.6, 7.0), night=0.6, set=FD, crowds=[]); fx(c, 'fire'); flash(c + 0.3, 0.7)

# ================================================================== take 16 · AND THEN... EVERYTHING WENT BLACK.  (the burning village seen from high above, fading to black on "WENT BLACK")
a = start[16] - 0.06
cut(a, cam(0, -300, 0.105, 0.092), night=0.7, noHud=True, set=dict(BURN, black23=g(start[16] + 1.5, start[16] + 2.35, 0, 1, 'in'))); fx(start[16] + 2.3, 'hush')

# ================================================================== the real world · true isometric 2.5D (engine/parts/real23.js)
# camera: the ground point with the height folded in (x - z, y - z), zoom = pixels per metre; logz dollies, drift and shakes in pixels
HB0 = (-4.5, -3.0, 15.0)
def RW(u, w, z): return [round(HB0[0] + u - (HB0[2] + z), 3), round(HB0[1] + w - (HB0[2] + z), 3)]       # a point of his studio
def CW(x, y, z=0.0): return [round(x - z, 3), round(y - z, 3)]                                           # a point of the city
def K3(*ks): return [[round(t_, 3), p_[0], p_[1], z_] + ([e_] if e_ else []) for t_, p_, z_, e_ in ks]    # (shot time, point, zoom, ease)
RL = dict(real23=1, build23=1, lights23=1)
RO = dict(RL, open23=1, visor23=1, mon23=0)
def rcut(t0, keys, st, **kw): cut(t0, keys, night=0, noHud=True, logz=True, px=True, drift=kw.pop('drift', 2.0), push=kw.pop('push', 0.0), set=st, **kw)
WIN = CW(0, 3, 16.5)

# ================================================================== take 17 · THEN... / A CITY. / THOUSANDS OF TOWERS. / MILLIONS OF LIGHTS. / AND BEHIND ONE SMALL WINDOW... / A MAN OPENED HIS EYES.
a = start[17] - 0.06; b = S(17, 1) - 0.06; c = S(17, 2) - 0.06; d = S(17, 3) - 0.06; e5 = S(17, 4) - 0.06; f6 = S(17, 5) - 0.06; h6 = f6 + 0.95
cut(start[16] + 3.0, cam(0, 0, 3, 3), night=0, noHud=True, drift=0, set=dict(real23=1, black23=1, grid23=0))
rcut(a, K3((0, CW(0, 0), 3.3, None), (b - a, CW(0, 0), 3.1, 'linear'), (d - a, CW(-40, -50), 2.6, 'inout'), (e5 - a, CW(-110, -120), 2.25, 'inout')),
     dict(real23=1, grid23=g(a + 0.1, b + 0.6, 0, 1, 'out'), build23=g(b, d + 0.9, 0, 1, 'linear'), lights23=g(d + 0.05, e5 + 0.3, 0, 1, 'linear'), tilt23=g(c, d, 0, 2.4), fg23='bokeh', fgn23=g(d, e5, 0, 1)), drift=1.5)
fx(a + 0.15, 'zap'); fx(b, 'boom'); fx(b + 0.05, 'pops'); fx(b + 0.6, 'pops'); fx(b + 1.2, 'pops'); fx(c, 'whoosh'); fx(d + 0.1, 'chime'); fx(d + 0.6, 'chime')
rcut(e5, K3((0, CW(-110, -120), 2.25, None), (f6 - e5 - 0.12, WIN, 13.5, 'inout')), dict(RL, tilt23=g(e5, f6 - 0.2, 2.4, 0.8), fg23='bokeh', fgn23=0.8), drift=1.5); fx(e5 + 0.1, 'whoosh'); fx(e5 + 0.4, 'riser')
rcut(f6, K3((0, WIN, 13.5, None), (h6 - f6, RW(4.2, 2.6, 1.2), 34, 'inout')), dict(RL, open23=g(f6 + 0.05, h6 - 0.1, 0, 1, 'inout'), visor23=0, mon23=0, tilt23=0.8), drift=1.5); fx(f6 + 0.1, 'stone'); fx(f6 + 0.3, 'whoosh')
rcut(h6, K3((0, RW(0.95, 0.75, 0.78), 150, None), (start[18] - 0.06 - h6, RW(0.95, 0.75, 0.78), 172, 'out')), dict(RO, visor23=K((h6, 0), (h6 + 0.3, 1, 'linear')), tilt23=1.2), drift=2); fx(h6 + 0.3, 'zap'); flash(h6 + 0.3, 0.25)

# ================================================================== take 18 · A SMALL APARTMENT. / THE LIGHTS OF A CITY AT NIGHT. / AND ON HIS HEAD... / A VIRTUAL REALITY HEADSET.
a = start[18] - 0.06; b = S(18, 1) - 0.06; c = S(18, 2) - 0.06
rcut(a, K3((0, RW(4.0, 2.7, 1.2), 46, None), (b - a, RW(4.0, 2.7, 1.2), 50, 'sine'), (c - a - 0.1, CW(0, 0, 20), 8.5, 'inout')), dict(RO, tilt23=1.4, fg23='dust', fgn23=0.8), drift=2.5); fx(a + 0.2, 'hush'); fx(b + 0.1, 'whoosh')
rcut(c, K3((0, RW(0.95, 0.75, 0.8), 160, None), (start[19] - 0.06 - c, RW(0.95, 0.75, 0.8), 235, 'sine')), dict(RO, tilt23=1.2), drift=2); fx(S(18, 3), 'zap')

# ================================================================== take 19 · 23 DAYS. / HE HAD BEEN INSIDE FOR 23 DAYS.
a = start[19] - 0.06; b = S(19, 1) - 0.06
rcut(a, K3((0, RW(1.1, 1.3, 0.95), 92, None), (b - a, RW(1.1, 1.3, 0.95), 100, 'sine')), dict(RO, wake23=g(a + 0.1, b - 0.1, 0, 1, 'inout'), tilt23=1.2, fg23='dust', fgn23=0.7)); fx(a + 0.2, 'creak'); fx(a + 0.9, 'hush')
rcut(b, K3((0, RW(3.04, 0.0, 1.05), 250, None), (start[20] - 0.06 - b, RW(3.04, 0.0, 1.05), 285, 'sine')), dict(RO, wake23=1, cal23=g(b + 0.1, b + 2.4, 0, 1, 'linear'), tilt23=1.0))
for k in range(5): fx(b + 0.15 + 0.5 * k, 'tick')

# ================================================================== take 20 · ON HIS PHONE, / A NOTIFICATION. / 23,000 FOLLOWERS. / 23,000 PEOPLE... / WHO WERE IN THERE WITH HIM.
a = start[20] - 0.06; b = S(20, 1) - 0.06; d = S(20, 3) - 0.06; e5 = S(20, 4) - 0.06
RS = dict(RO, wake23=1, hold23=0)
rcut(a, K3((0, RW(2.12, 0.58, 0.62), 230, None), (b - a, RW(2.12, 0.58, 0.62), 238, 'sine'), (d - a, RW(2.12, 0.58, 1.05), 205, 'inout')),
     dict(RS, phone23=g(a + 0.15, a + 0.35, 0, 1), buzz23=K((a, 0), (a + 0.15, 1, 'linear'), (a + 0.85, 1, 'linear'), (a + 0.9, 0, 'linear')), note23=g(b, b + 3.0, 0, 1, 'linear'), tilt23=1.0)); fx(a + 0.2, 'chime'); fx(b + 0.1, 'pop'); fx(S(20, 2), 'pops')
rcut(d, K3((0, RW(2.12, 0.58, 1.0), 205, None), (e5 - d + 0.35, CW(0, 0, 10), 3.2, 'inout'), (start[21] - 0.06 - d, CW(0, 0, 10), 2.9, 'sine')),
     dict(RS, phone23=1, vr23=g(d + 1.2, e5 + 0.8, 0, 1, 'linear'), tilt23=g(d + 1.0, e5, 0.8, 2.6), fg23='bokeh', fgn23=g(d + 1.0, e5, 0, 1)), drift=1.5); fx(d + 0.1, 'whoosh'); fx(e5 + 0.2, 'chime'); fx(e5 + 0.6, 'zap')

# ================================================================== take 21 · ON HIS DESK, / ... GOLDEN HOURGLASS. / BROKEN. / AND OUTSIDE HIS WINDOW... / SOMETHING WITH WINGS FLEW ACROSS THE MOON.
a = start[21] - 0.06; b = S(21, 1) - 0.06; c = S(21, 2) - 0.06; d = S(21, 3) - 0.06; e5 = S(21, 4) - 0.06
RS = dict(RO, wake23=1, phone23=1)
rcut(a, K3((0, RW(5.7, 0.8, 1.05), 108, None), (b - a, RW(5.5, 0.8, 1.0), 120, 'sine'), (c - a, RW(4.78, 0.6, 0.9), 400, 'inout')), dict(RS, hgglow23=g(b, c, 0.3, 1), tilt23=1.0)); fx(b + 0.3, 'clink')
rcut(c, K3((0, RW(4.78, 0.6, 0.9), 470, None), (d - c, RW(4.78, 0.6, 0.9), 500, 'out')), dict(RS, hgglow23=1, tilt23=1.0), shakes=[[0.06, 7]]); fx(c + 0.04, 'smash'); flash(c + 0.06, 0.2)
rcut(d, K3((0, RW(0, 4.05, 1.7), 150, None), (e5 - d, RW(0, 4.05, 1.75), 160, 'sine'), (start[22] - 0.06 - d, RW(0, 4.05, 1.85), 200, 'inout')), dict(RS, wing23=g(e5 + 0.3, start[22] - 0.4, 0, 1, 'linear'), tilt23=0.8, fg23='dust', fgn23=0.6)); fx(e5 + 0.5, 'whoosh'); fx(e5 + 1.1, 'growl')

# ================================================================== take 22 · HE PICKED UP THE HEADSET. / ON THE SCREEN, / TWO CHOICES. / RESTART THE GAME... / AND REBUILD... / OR... / START A NEW GAME. / A NEW WORLD.
a = start[22] - 0.06; b = S(22, 1) - 0.06; c = S(22, 2) - 0.06; d = S(22, 3) - 0.06; e4 = S(22, 4) - 0.06; f5 = S(22, 5) - 0.06; g6 = S(22, 6) - 0.06; h7 = S(22, 7) - 0.06
RS = dict(RO, wake23=1, phone23=1)
rcut(a, K3((0, RW(1.0, 1.7, 1.15), 115, None), (b - a, RW(1.0, 1.7, 1.2), 128, 'sine')), dict(RS, hold23=g(a + 0.15, b - 0.2, 0, 1, 'inout'), tilt23=1.0)); fx(a + 0.5, 'pop')
rcut(b, K3((0, RW(5.8, 0.5, 1.35), 165, None), (c - b, RW(5.8, 0.5, 1.35), 178, 'sine')), dict(RS, hold23=1, mon23=g(b + 0.15, b + 0.45, 0, 1, 'linear'), tilt23=1.0), shakes=[[0.2, 3]]); fx(b + 0.15, 'zap'); flash(b + 0.2, 0.15)
P22 = dict(RS, hold23=1, mon23=1, holo23=g(c, c + 1.1, 0, 1, 'linear'), pickR23=K((d, 0), (d + 0.5, 1, 'out'), (g6, 1), (g6 + 0.6, 0.25, 'inout')), pickN23=K((g6, 0), (g6 + 0.5, 1, 'out')),
           miniR23=g(e4 + 0.05, e4 + 1.6, 0, 1, 'linear'), miniN23=g(h7 + 0.05, h7 + 1.1, 0, 1, 'linear'), tilt23=1.0, fg23='dust', fgn23=0.6)
rcut(c, K3((0, RW(2.1, 2.7, 1.1), 70, None), (d - c, RW(2.1, 2.7, 1.1), 74, 'sine'), (e4 - c, RW(1.0, 3.3, 1.2), 108, 'inout'), (f5 - c, RW(1.0, 3.8, -0.55), 128, 'sine'),
          (g6 - c, RW(2.0, 3.3, 1.1), 92, 'inout'), (h7 - c, RW(3.0, 3.3, 1.2), 108, 'inout'), (start[23] - 0.06 - c, RW(3.0, 3.8, -0.55), 130, 'sine')), P22)
fx(c + 0.05, 'zap'); fx(c + 0.6, 'chime'); fx(d + 0.05, 'chime'); fx(e4 + 0.1, 'pops'); fx(e4 + 0.8, 'pops'); fx(g6, 'whoosh'); fx(g6 + 0.05, 'chime'); fx(h7 + 0.1, 'zap')

# ================================================================== take 23 · 20,931 NAMES ON THE WALL OF THE DEAD. / YOU DECIDE. / COMMENT... / RESTART... / OR... / NEW GAME. / THE MOST LIKED COMMENT WINS.
a = start[23] - 0.06; b = S(23, 1) - 0.06; d = S(23, 3) - 0.06; f5 = S(23, 5) - 0.06; h6 = S(23, 6) - 0.06
cut(a, cam(36, CY(-52, 5.5), 5.5, 4.5), night=0.4, noHud=True, set=dict(ASH, fg23='ash', fgn23=1.0, tilt23=1.4))
RV = dict(RS, hold23=1, mon23=1, holo23=1, miniR23=1, miniN23=1, pickR23=K((b, 0.35), (d, 0.35), (d + 0.4, 1, 'out'), (f5, 1), (f5 + 0.4, 0.3, 'inout'), (h6 + 0.8, 0.3), (h6 + 1.2, 0.7)),
          pickN23=K((b, 0.35), (f5, 0.35), (f5 + 0.4, 1, 'out'), (h6 + 0.8, 1), (h6 + 1.2, 0.7)), tilt23=g(h6, VOICE_END, 1.0, 2.4), fg23='dust', fgn23=0.7)
rcut(b, K3((0, RW(1.9, 2.9, 1.0), 74, None), (h6 - b, RW(1.9, 2.9, 1.0), 82, 'sine'), (VOICE_END + 0.05 - b, CW(0, 0, 15), 4.0, 'inout')), RV); fx(b, 'impact'); fx(d + 0.05, 'chime'); fx(f5 + 0.05, 'chime'); fx(h6 + 0.3, 'whoosh')
e0 = round(VOICE_END + 0.1, 2)
rcut(e0, K3((0, CW(0, 0, 15), 4.0, None), (D - e0, CW(0, 0, 15), 3.6, 'sine')), dict(RV, tilt23=3.0, fg23='bokeh', fgn23=1.0, dim23=0), drift=1.5)
cards.append({'type': 'vote', 't0': round(e0 + 0.05, 2), 't1': D + 0.5, 'y': 330, 'head': 'YOU DECIDE', 'a': 'RESTART', 'b': 'NEW GAME', 'pill': 'COMMENT · MOST LIKED WINS'})
fx(e0, 'impact'); fx(round(D - 0.03, 2), 'cut')
for k in range(2, NT + 1):
    if k not in (16, 17, 18, 19, 20, 21, 22, 23): fx(start[k] - 0.06, 'whoosh')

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
    if isinstance(c, list): keys = [k[:4] + ([k[4]] if len(k) > 4 else (['linear'] if i else [])) for i, k in enumerate(c)]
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

FG = [(0, S(1, 3) - 0.06, 'embers', 1.2), (S(1, 3) - 0.06, start[2] - 0.06, 'ash', 1.0), (start[2] - 0.06, S(2, 3) - 0.06, 'dust', 0.8), (S(2, 3) - 0.06, start[8] - 0.06, 'mist', 1.0),
      (start[8] - 0.06, start[13] - 0.06, 'embers', 1.3), (start[13] - 0.06, start[15] - 0.06, 'ash', 1.0), (start[15] - 0.06, start[17] - 0.06, 'embers', 1.0)]
for s_ in shots:                                                                      # village shots: foreground layers anchored to the shot's first camera, tilt-shift by zoom
    st_ = s_['set']
    if st_.get('real23'): continue
    for f0, f1, kind, n_ in FG:
        if f0 - 0.01 <= s_['t0'] < f1 and 'fg23' not in st_: st_['fg23'] = kind; st_['fgn23'] = n_
    z0_ = s_['cam'][0][3]
    if 'tilt23' not in st_: st_['tilt23'] = 2.4 if z0_ < 0.5 else (1.6 if z0_ < 2 else 0)
for s_ in shots:
    st_ = s_['set']
    if 'fg23' in st_: st_.update({'fgx23': s_['cam'][0][1], 'fgy23': s_['cam'][0][2], 'fgs23': s_['cam'][0][3]})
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
    'name': 'Infinite Wood · Day 23 · Game Over', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3,
    'data': {'close': '../data/c23.json', 'day4': '../data/day4.json', 'day5': '../data/day5.json', 'day6': '../data/day6.json', 'day7': '../data/day7.json', 'day8': '../data/day8.json', 'day9': '../data/day9.json',
             'day10': '../data/day10.json', 'day11': '../data/day11.json', 'day12': '../data/day12.json', 'day13': '../data/day13.json', 'day14': '../data/day14.json', 'day15': '../data/day15.json', 'day16': '../data/day16.json', 'day17': '../data/day17.json', 'day18': '../data/day18.json', 'day19': '../data/day19.json', 'day20': '../data/day20.json', 'day21': '../data/day21.json', 'day22': '../data/day22.json', 'day23': '../data/day23.json'},
    'set': ALL,
    'hud': {'from': round(start[2] - 0.06, 2), 'to': round(start[16] - 0.1, 2), 'day': 23,
            'clock': [[round(start[2], 2), '9:40 PM'], [round(start[5], 2), '11:50 PM'], [round(start[7] - 0.05, 2), '11:59 PM'], [round(start[7], 2), '12:00 AM'], [round(start[12], 2), '12:40 AM'], [round(start[13] - 0.05, 2), '2:50 AM'], [round(start[13], 2), '6:10 AM'], [round(start[16], 2), '6:25 AM']],
            'villagers': [[0, 20931], [round(start[14], 2), 20931], [round(start[15] - 0.3, 2), 0]], 'houses': [[0, 22495], [round(start[12], 2), 22495], [round(start[13], 2), 0]],
            'dragon': [[0, 77], [round(start[7], 2), 77], [TICK, 0]], 'dragonPulse': [round(TICK + 0.1, 2)], 'rules': [[0, 5]],
            'deltas': []},
    'shots': shots, 'captions': caps, 'kinetic': 1, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 104, 'key': 'D', 'sections': [[0, 'battle'], [round(start[2] - 0.06, 2), 'build'], [round(start[3] - 0.06, 2), 'calm'], [round(start[5] - 0.06, 2), 'rise'], [round(SPEC, 2), 'battle'], [round(TICK, 2), 'battle'],
                                                             [round(start[13] - 0.06, 2), 'sad'], [round(start[16] + 1.5, 2), 'silence'], [round(S(17, 1) - 0.06, 2), 'rise'], [round(S(17, 5) - 0.06, 2), 'calm'], [round(start[22] - 0.06, 2), 'rise'],
                                                             [round(start[23] - 0.06, 2), 'sad'], [round(S(23, 1) - 0.06, 2), 'end']]},
              'sfx': sorted([s_ for s_ in sfx if s_[1]]), 'voice': [[f'voice/tight-{k:02d}.wav', start[k]] for k in range(1, NT + 1)]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), f'· spectacle at {SPEC:.1f} s', '· takes', {k: start[k] for k in start})
