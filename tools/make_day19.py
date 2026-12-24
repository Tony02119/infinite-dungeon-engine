"""Infinite Wood · Day 19 — "The Merchant Guild", cut on the voice (12 ElevenLabs takes in episodes/day19/voice).
Numbers: 23,050 subscribers (+50), villagers 20,841 -> 20,891 (no deaths), houses 22,405 -> 22,455, Dragon King 82 -> 81, 5 rules.
Top comment: @shlo_k09, 51 likes ("18th day saying"). Credits agreed by the producer: master @shlo_k09, second @sahibjot_brar29, the boy at the register @ediii_oddsockes.
The gold rebuilds the Great Wall and the broken Second Wall, every house inside the Second Wall in stone and tiles, and the founder's cabin.
Hidden clue: the coin of the one with no shadow carries a violet glow.
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'day19')
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
J = lambda n: json.load(open(os.path.join(ROOT, 'data', n)))
D4, D12, D13, D14, D15, D16, D17, D18, D19, C19 = J('day4.json'), J('day12.json'), J('day13.json'), J('day14.json'), J('day15.json'), J('day16.json'), J('day17.json'), J('day18.json'), J('day19.json'), J('c19.json')
SUN = [1.0, 0.93, 0.80]
BASE = {'wallStone': 1, 'founderStone': 1, 'forgeStone': 1, 'kitchenStone': 1, 'campStone': 1, 'clouds': 0.5, 'cathedral': 1, 'rose': 1, 'crushN': 113, 'print3': 1,
        'built7': 900, 'built8': 600, 'lib': 1, 'glass': 1, 'tower': 1, 'scope': -0.9, 'doors': 1, 'runes': 1, 'wall2': 1, 'ballistas': 1, 'built9': 400, 'built10': 2000}
GAP = {k: 0.3 for k in range(1, 12)}; GAP.update({1: 0.15, 6: 0.45, 8: 0.5, 9: 0.45, 11: 0.45, 12: 0.0})
NT = 12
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
for k in range(1, NT + 1):
    P = PH[k]['phrases']
    for i, (a, b, txt) in enumerate(P):
        t0 = start[k] + a - 0.04
        nxt = start[k] + P[i + 1][0] - 0.04 if i + 1 < len(P) else (start[k + 1] - 0.04 if k < NT else D - 1.5)
        t1 = min(nxt, start[k] + b + 0.7); toks = txt.split(' '); n = len(words(txt))
        if n > 6:
            nch = math.ceil(n / 4); per = math.ceil(len(toks) / nch); chunks = [toks[j:j + per] for j in range(0, len(toks), per)]; tot = sum(len(' '.join(c)) for c in chunks); ta = t0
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

# ------------------------------------------------------------------ places for Day 19
PI = math.pi
KE = D15['king_end']; Y = D16['yard']; G = D19['guild']; GX, GY = G['x'], G['y']; CR = D19['credits']
RB = [h[:2] for h in C19['houses3'][C19['day18_count']:]]
rbx, rby = sum(p[0] for p in RB) / len(RB), sum(p[1] for p in RB) / len(RB)
near_rb = sorted(range(len(RB)), key=lambda i: math.hypot(RB[i][0] - rbx, RB[i][1] - rby))[:5]
GOLDT = [1.0, 0.84, 0.66]; DUSK = [1.0, 0.72, 0.56]; DUSKE = [0.98, 0.72, 0.60]; MOON = [0.62, 0.70, 0.96]
ALL = dict(BASE, built11=900, built12=300, built13=300, built14=200, built15=200, built16=80, built17=120, built18=200, built19=50, build13=1.2, nightTint=SUN, wallDead=1, candle12=1, lant14=1,
           mine15=1, rotA15=1, rotB15=1, breach15=1, rkx15=KE[0], rky15=KE[1], rkdir15=1, rkstuck15=1, rkdead15=1, rknosham15=1, fog15=0.2, yard16=1, tame16=1, rune16=0.35, nests16=5, guild19=1)
AFTER = dict(wall19=1, wall219=1, town19=1, founder19=1, breach15=0, rotB15=0, clean19=1, rkx15=900000, gold19=1, fog15=0)
def CY(y, z, f=0.085): return round(y + f * 1116 / z, 1)
def one(kind, x, y, **kw): return blk(kind, 1, x, y, 1, 1, jit=0.01, **kw)
LBL = [('THE FOREST OF ICE', 0, -15500), ('THE BLACK FOREST', -11500, -10500), ('THE SWAMP', -8200, 500), ('THE FOREST OF BLOOD', 1000, 12000), ('THE CANYONS', 21300, -1500), ('THE FOREST OF STONE', 19300, 11500),
       ('THE MIRACLE FOREST', 14000, -13500), ('THE CELESTIAL FOREST', 5500, -30500), ('THE DIAMOND FOREST', 3500, 30000), ('INFINITE WOOD', 0, 0)]
def MAPLABELS(t0=0.2, step=0.12): return [lab(x, y, 0, n, size=17 if n != 'INFINITE WOOD' else 20, t0=t0 + step * k) for k, (n, x, y) in enumerate(LBL)]
MX, SX, CXr = GX - 12, GX + 12, GX + 30                                                # master, second, cashier behind the counter
CREW = [one('merchant', MX, GY + 2, hero=1, face=1, k=1.5), one('merchant', SX, GY + 2, hero=2, face=-1, k=1.45), one('merchant', CXr, GY + 3, hero=3, face=-1, k=1.4)]
CROWD = [[GX - 70 + 14 * k + 5 * (k % 3), GY + 40 + 10 * (k % 4)] for k in range(12)]
ROADIN = [[0, 1500], [0, 1250], [-60, 1100], [-150, 980], [GX + 30, GY + 60]]

# ================================================================== take 1 · WAGONS OF GOLD, POTIONS AND STEEL... ROLLING THROUGH OUR GATES! / TODAY... / THE MERCHANTS ARRIVE.
a1 = S(1, 1) - 0.06
cut(0.0, cam(-10, CY(1400, 2.6, 0.12), 2.6, 2.9, y1=CY(1250, 2.9, 0.12), punch=0.05), night=0.12, noHud=True, set=dict(nightTint=GOLDT, guild19=0),
    crowds=[col('cart', 6, ROADIN, 0.05, 0.62, a1 + 0.8, width=1, spacing=34, dir=-1, rot=-1.57), col('spearman', 8, ROADIN, 0.02, 0.58, a1 + 0.8, width=2, spacing=16)])
flash(0.02, 0.35); fx(0.0, 'horn'); fx(0.1, 'hooves'); fx(0.6, 'bells'); fx(1.4, 'cheers')
b = S(1, 2) - 0.06
cut(a1, cam(GX, GY - 30, 1.0, 1.25), night=0.1, noHud=True, set=dict(nightTint=GOLDT, guild19=g(a1, b, 0.05, 1)), crowds=[pts('folk', CROWD, face=-1)])
fx(a1, 'hammer'); fx(a1 + 0.3, 'pops'); fx(a1 + 0.6, 'hammer')
cut(b, cam(GX + 8, CY(GY - 6, 4.6, 0.11), 4.6, 5.0, punch=0.2), night=0.08, noHud=True, set=dict(nightTint=GOLDT), crowds=CREW)
fx(b, 'chime'); fx(b + 0.2, 'clink')

# ================================================================== take 2 · EVERY FOLLOWER GETS A HOUSE. / 50 NEW ONES TODAY! / AND THE TOP COMMENT DECIDES WHAT HAPPENS.
cut(start[2] - 0.06, cam(rbx, rby, 1.6, 2.0, punch=0.05), night=0.05, set=dict(nightTint=GOLDT, built19=g(start[2] + 0.2, E(2, 1), 0, 50)),
    labels=[lab(RB[i][0], RB[i][1], 16, 'YOUR NAME', size=16, t0=1.0 + 0.14 * k) for k, i in enumerate(near_rb)])
cards.append({'type': 'stats', 't0': round(start[2], 2), 't1': round(E(2, 1) + 0.3, 2), 'y': 300, 'head': 'FOLLOWERS', 'count': 23050, 'roll': 1.4,
              'line1': '20,891 VILLAGERS', 'line2': '22,455 HOUSES', 'pill': '1 FOLLOWER = 1 HOUSE'})
fx(start[2], 'pops'); fx(start[2] + 0.9, 'chime'); fx(start[2] + 1.5, 'pop')
a = S(2, 2) - 0.06
cut(a, cam(GX, GY - 60, 0.7, 0.85), night=0.05, set=dict(nightTint=GOLDT), crowds=CREW + [pts('folk', CROWD, face=-1)])
cards.append({'type': 'mlc', 't0': round(S(2, 2) + 0.1, 2), 't1': round(start[3] - 0.1, 2), 'y': 300, 'text': 'THE MERCHANT GUILD'}); fx(S(2, 2) + 0.1, 'pop')

# ================================================================== take 3 · 51 LIKES. / 18 DAYS HE ASKED... / FOR A GUILD OF MERCHANTS. / TODAY, / HE GETS IT.
a = start[3] - 0.06
cut(a, cam(GX, GY - 150, 1.4, 1.7, y1=GY - 110), night=0.05, set=dict(nightTint=GOLDT), crowds=CREW + [pts('folk', CROWD, face=-1)])
cards.append({'type': 'comment', 't0': round(start[3], 2), 't1': round(S(3, 3) - 0.1, 2), 'y': 330, 'user': 'shlo_k09', 'likes': 51, 'text': CR['text'],
              'typeAt': round(S(3, 1), 2), 'typing': round(E(3, 2) - 0.3 - S(3, 1), 2)})
fx(S(3, 0), 'pop'); fx(S(3, 1), 'creak')
a = S(3, 3) - 0.06
cut(a, cam(MX + 4, CY(GY - 6, 6.0, 0.11), 6.0, 6.6, punch=0.3), night=0.05, set=dict(nightTint=GOLDT, gold19=0.3), crowds=[one('merchant', MX, GY + 2, hero=1, face=1, k=1.5, hand=g(a + 0.3, a + 0.6, 0, 1))])
fx(a + 0.35, 'clink'); fx(a + 0.4, 'cheers')

# ================================================================== take 4 · ON THE MARKET SQUARE... / A COUNTER, / A WAREHOUSE, / AND GOLDEN SCALES. / THE MASTER OF THE GUILD. / HIS SECOND. / AND THE BOY AT THE REGISTER.
a = start[4] - 0.06; b = S(4, 1) - 0.06; c = S(4, 2) - 0.06; d = S(4, 3) - 0.06; e_ = S(4, 4) - 0.06
cut(a, cam(GX, GY - 40, 0.9, 1.1), night=0.05, set=dict(nightTint=GOLDT), crowds=CREW + [pts('folk', CROWD, face=-1, moving=True)])
fx(a, 'crowd')
cut(b, cam(GX + 4, CY(GY + 4, 3.2, 0.09), 3.2, 3.4, x1=GX - 10), night=0.05, set=dict(nightTint=GOLDT), crowds=CREW)
cut(c, cam(GX - 74, CY(GY, 3.4, 0.09), 3.4, 3.6), night=0.05, set=dict(nightTint=GOLDT))
fx(c, 'creak')
cut(d, cam(GX - 18, CY(GY - 10, 7.0, 0.1), 7.0, 7.6), night=0.05, set=dict(nightTint=GOLDT, gold19=0.4))
fx(d, 'clink')
f_ = S(4, 5) - 0.06; h_ = S(4, 6) - 0.06
cut(e_, cam(MX + 2, CY(GY - 8, 5.2, 0.11), 5.2, 5.6), night=0.05, set=dict(nightTint=GOLDT), crowds=CREW,
    labels=[lab(MX, GY - 26, 0, '@shlo_k09', sub='MASTER OF THE GUILD', size=15, t0=0.05)])
cut(f_, cam(SX, CY(GY - 8, 5.2, 0.11), 5.2, 5.6), night=0.05, set=dict(nightTint=GOLDT), crowds=CREW,
    labels=[lab(SX, GY - 26, 0, CR['second'], sub='SECOND OF THE GUILD', size=15, t0=0.05)])
cut(h_, cam(CXr, CY(GY - 8, 5.2, 0.11), 5.2, 5.6), night=0.05, set=dict(nightTint=GOLDT), crowds=CREW[:2] + [one('merchant', CXr, GY + 3, hero=3, face=-1, k=1.4, hand=1)],
    labels=[lab(CXr, GY - 24, 0, CR['cashier'], sub='THE BOY AT THE REGISTER', size=15, t0=0.05)])
fx(e_, 'pop'); fx(f_, 'pop'); fx(h_, 'pop'); fx(h_ + 0.4, 'clink')

# ================================================================== take 5 · POTIONS FOR THE SCOUTS. / SCROLLS FOR THE MAGES. / MEAT FOR THE WOLVES. / BLACK DAGGERS FOR THE SHADOWS. / EVERY ARMY NEEDS A MERCHANT.
a = start[5] - 0.06; b = S(5, 1) - 0.06; c = S(5, 2) - 0.06; d = S(5, 3) - 0.06; e_ = S(5, 4) - 0.06
NG = [[0, -900], [0, -1200], [0, -1450]]
cut(a, cam(0, -1180, 1.5, 1.7), night=0.05, set=dict(nightTint=GOLDT), crowds=[col('rider', 5, NG, 0.15, 0.8, b - a, width=2, spacing=20), col('cart', 1, NG, 0.05, 0.6, b - a, width=1, dir=1, rot=1.57)])
fx(a, 'hooves')
SCH = (3000, -480)
cut(b, cam(SCH[0], SCH[1] - 10, 2.4, 2.6), night=0.1, set=dict(nightTint=GOLDT), crowds=[pts('student', [[SCH[0] - 40 + 16 * k, SCH[1] + (k % 2) * 12] for k in range(6)], face=1), one('cart', SCH[0] + 70, SCH[1] + 10, dir=1)])
fx(b, 'chime')
cut(c, cam(Y['x'] - 150, Y['y'] + 140, 2.6, 2.8), night=0.05, set=dict(nightTint=GOLDT), crowds=[pts('wolf', [[Y['x'] - 190 + 22 * k, Y['y'] + 150 + (k % 2) * 12] for k in range(7)], face=1, tame=1, k=1.0), one('cart', Y['x'] - 90, Y['y'] + 160, dir=-1)])
fx(c, 'growl')
cut(d, cam(GX + 40, CY(GY + 30, 4.4), 4.4, 4.8), night=0.75, set=dict(nightTint=MOON), crowds=[pts('shade', [[GX + 20 + 16 * k, GY + 34 + (k % 2) * 6] for k in range(4)], rise=1, face=-1), one('merchant', GX + 4, GY + 30, hero=2, face=1, k=1.45, hand=1)])
fx(d, 'hush'); fx(d + 0.3, 'clink')
cut(e_, cam(GX, GY - 30, 1.2, 1.0), night=0.05, set=dict(nightTint=GOLDT), crowds=CREW + [pts('folk', CROWD, face=-1, moving=True), pts('knight', [[GX - 60 + 20 * k, GY + 70] for k in range(6)], face=-1)])
fx(e_, 'crowd')

# ================================================================== take 6 · AND BY THE END OF THE FIRST DAY... THE CHESTS OF THE TOWN WERE FULL.
a = start[6] - 0.06; b = start[7] - 0.06
cut(a, cam(GX, GY - 40, 1.1, 1.5, punch=E(6, 0) - a - 0.4), night=0.18, set=dict(nightTint=DUSK, coinrain19=g(a, a + 1.5, 0, 1), gold19=g(a + 1, E(6, 0), 0.3, 1)), crowds=CREW + [pts('folk', CROWD, face=-1)])
fx(a, 'pops'); fx(a + 0.8, 'clink'); fx(a + 1.6, 'clink'); fx(E(6, 0) - 0.3, 'impact'); flash(E(6, 0) - 0.3, 0.3)

# ================================================================== take 7 · SO WE SPENT IT. / ON THE WALLS FIRST. / THE GREAT WALL... / IN NEW STONE. / THE BROKEN SECOND WALL... / REBUILT. / IRON GATES. / FIRE ON EVERY TOWER.
a = start[7] - 0.06; b = S(7, 2) - 0.06; c = S(7, 4) - 0.06; d = S(7, 6) - 0.06; e_ = S(7, 7) - 0.06
cut(a, cam(0, -1170, 1.1, 1.3), night=0.05, set=dict(nightTint=GOLDT, wall19=g(a + 1.2, b + 0.4, 0, 0.08)), crowds=[pts('folk', [[-50 + 20 * k, -1150 + (k % 2) * 12] for k in range(6)], face=1)])
fx(a, 'hammer'); fx(a + 0.6, 'stone')
cut(b, cam(0, -300, 0.24, 0.2), night=0.05, set=dict(nightTint=GOLDT, wall19=g(b, c, 0.08, 1)))
fx(b, 'riser'); fx(b + 0.3, 'stone'); fx(b + 1.2, 'stone')
cut(c, cam(-2340, 0, 1.2, 1.35), night=0.05, set=dict(nightTint=GOLDT, wall19=1, clean19=1, rkx15=900000, rotB15=g(c, d, 1, 0), breach15=g(c + 0.5, c + 1.2, 1, 0), wall219=g(c + 1.2, d, 0, 1)),
    shakes=[[1.2, 4]])
fx(c, 'hammer'); fx(c + 1.2, 'boom'); fx(c + 1.25, 'stone'); flash(c + 1.25, 0.25)
cut(d, cam(0, -1248, 3.4, 3.7), night=0.15, set=dict(nightTint=DUSK, wall19=1, wall219=1, rotB15=0, breach15=0, clean19=1, rkx15=900000))
fx(d, 'anvil')
cut(e_, cam(800, -1000, 0.55, 0.48), night=0.75, set=dict(AFTER, town19=0, founder19=0, nightTint=DUSK))
fx(e_, 'fire')

# ================================================================== take 8 · THEN THE HOUSES. WOOD BECAME STONE. STRAW BECAME TILES. AND EVERY CHIMNEY... / BEGAN TO SMOKE.
a = start[8] - 0.06; b = S(8, 1) - 0.06
cut(a, cam(-400, 0, 0.17, 0.2, punch=0.05), night=0.08, set=dict(AFTER, founder19=0, nightTint=GOLDT, town19=g(a + 0.3, b, 0, 1)))
fx(a, 'riser'); fx(a + 0.5, 'hammer'); fx(a + 1.5, 'pops'); fx(a + 2.5, 'hammer'); fx(a + 3.5, 'pops'); SPEC = a + 2.5
cut(b, cam(-300, 520, 2.0, 2.2), night=0.25, set=dict(AFTER, founder19=0, nightTint=DUSK))
fx(b, 'chime'); flash(b, 0.2)

# ================================================================== take 9 · AND THE CABIN WHERE IT ALL BEGAN... / THE FOUNDER'S CABIN... / GOT A LITTLE BETTER TOO.
a = start[9] - 0.06; b = S(9, 2) - 0.06
cut(a, cam(-14, 0, 2.6, 3.0, punch=b - a), night=0.15, set=dict(AFTER, nightTint=DUSK, founder19=g(b - 0.2, b + 1.0, 0, 1)))
fx(a, 'hush'); fx(b - 0.2, 'hammer'); fx(b + 0.3, 'pops'); fx(b + 1.0, 'chime')

# ================================================================== take 10 · AT CLOSING TIME... / ONE LAST CUSTOMER. / THE ONE WITH NO SHADOW.
NIGHT = dict(AFTER, nightTint=MOON, dawn18=0)
HX0, HY = GX - 140, GY + 30
a = start[10] - 0.06; b = S(10, 1) - 0.06; c = S(10, 2) - 0.06
cut(a, cam(GX, GY - 30, 1.4, 1.6), night=0.92, set=NIGHT, crowds=[one('merchant', CXr, GY + 3, hero=3, face=-1, k=1.4), pts('folk', [[GX + 60, GY + 70], [GX + 90, GY + 80]], face=1, moving=True)])
fx(a, 'bell')
cut(b, cam(GX - 60, CY(HY, 3.4), 3.4, 3.6, x1=GX - 10), night=0.92, set=NIGHT, crowds=[one('folk', g(b, start[11], HX0, GX - 4), HY, face=1, moving=True, noshadow=1, hood=1), one('merchant', CXr, GY + 3, hero=3, face=-1, k=1.4)])
fx(b, 'steps')
cut(c, cam(GX - 4, CY(HY - 6, 6.0), 6.0, 6.8, punch=0.2), night=0.92, set=NIGHT, crowds=[one('folk', GX - 4, HY, face=1, noshadow=1, hood=1)])
fx(c, 'riser')

# ================================================================== take 11 · A COIN THAT NOBODY KNOWS. / AND ONE THING BOUGHT... / A MAP OF THE BLACK FOREST.
a = start[11] - 0.06; b = S(11, 1) - 0.06; c = S(11, 2) - 0.06
cut(a, cam(GX + 6, CY(GY + 6, 8.0, 0.08), 8.0, 8.6), night=0.92, set=dict(NIGHT, map19=g(a, a + 0.4, 0, 0.35)), crowds=[one('merchant', CXr, GY + 3, hero=3, face=-1, k=1.4), one('folk', GX - 4, HY, face=1, noshadow=1, hood=1)])
fx(a, 'clink'); fx(a + 0.3, 'hush')
cut(b, cam(GX + 14, CY(GY + 6, 5.0, 0.08), 5.0, 5.4), night=0.92, set=dict(NIGHT, map19=g(b, c, 0.35, 1)), crowds=[one('merchant', CXr, GY + 3, hero=3, face=-1, k=1.4), one('folk', GX - 4, HY, face=1, noshadow=1, hood=1)])
cut(c, cam(GX - 60, CY(HY, 2.6), 2.6, 2.3, x1=GX - 140), night=0.92, set=dict(NIGHT, map19=0), crowds=[one('folk', g(c, start[12], GX - 4, GX - 170), HY, face=-1, moving=True, noshadow=1, hood=1)])
fx(c, 'steps'); fx(c + 0.6, 'growl')

# ================================================================== take 12 · 20,891 OF US. / 81 DAYS LEFT. / FOLLOW... AND GET YOUR HOUSE!
a = start[12] - 0.06
cut(a, cam(0, 0, 0.13, 0.11), night=0.3, set=dict(AFTER, nightTint=DUSKE))
fx(start[12], 'whoosh')
a = S(12, 1) - 0.06
cut(a, cam(4500, -200, 0.02, 0.0124), night=0, set=dict(AFTER), labels=MAPLABELS(0.15, 0.05))
TICK = S(12, 1) + 0.25; fx(TICK, 'tick')
a = S(12, 2) - 0.06
cut(a, cam(rbx, rby, 2.2, 2.6), night=0.3, set=dict(AFTER, nightTint=DUSKE), labels=[lab(RB[i][0], RB[i][1], 16, 'YOUR NAME', size=16, t0=0.2 + 0.12 * k) for k, i in enumerate(near_rb)])
fx(S(12, 2), 'pops')
e0 = round(VOICE_END + 0.1, 2)
cut(e0, cam(GX, CY(GY - 20, 2.0, -0.12), 2.0, 2.2), night=0.35, noHud=True, set=dict(AFTER, nightTint=DUSK), crowds=CREW + [pts('folk', CROWD, face=-1)])
cards.append({'type': 'endcard', 't0': e0, 't1': D + 0.5, 'y': 330, 'text': 'DAY 19', 'pill': 'FOLLOW · GET YOUR HOUSE'})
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
    'name': 'Infinite Wood · Day 19 · The Merchant Guild', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3,
    'data': {'close': '../data/c19.json', 'day4': '../data/day4.json', 'day5': '../data/day5.json', 'day6': '../data/day6.json', 'day7': '../data/day7.json', 'day8': '../data/day8.json', 'day9': '../data/day9.json',
             'day10': '../data/day10.json', 'day11': '../data/day11.json', 'day12': '../data/day12.json', 'day13': '../data/day13.json', 'day14': '../data/day14.json', 'day15': '../data/day15.json', 'day16': '../data/day16.json', 'day17': '../data/day17.json', 'day18': '../data/day18.json', 'day19': '../data/day19.json'},
    'set': ALL,
    'hud': {'from': round(start[2] - 0.06, 2), 'to': round(e0 - 0.02, 2), 'day': 19,
            'clock': holds([[start[2], '9:00 AM'], [start[3], '9:30 AM'], [start[4], '10:00 AM'], [start[5], '11:00 AM'], [start[6], '6:00 PM'], [start[7], '6:30 PM'], [start[8], '7:00 PM'],
                            [start[9], '7:40 PM'], [start[10], '10:00 PM'], [start[11], '10:10 PM'], [start[12], '11:00 PM']]) + [[round(S(12, 2), 2), '11:59 PM']],
            'villagers': [[0, 20841], [start[2] + 0.3, 20841], [E(2, 1), 20891]], 'houses': [[0, 22405], [start[2] + 0.3, 22405], [E(2, 1), 22455]],
            'dragon': [[0, 82], [TICK, 82], [TICK + 0.1, 81]], 'dragonPulse': [round(TICK + 0.1, 2)], 'rules': [[0, 5]],
            'deltas': [{'t0': round(start[2] + 0.4, 2), 'text': '+50', 'color': '#ffd43b'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 104, 'key': 'D', 'sections': [[0, 'rise'], [round(start[2] - 0.06, 2), 'build'], [round(start[6] - 0.06, 2), 'rise'], [round(start[7] - 0.06, 2), 'build'], [round(start[9] - 0.06, 2), 'calm'],
                                                              [round(start[10] - 0.06, 2), 'sad'], [round(start[12] - 0.06, 2), 'end']]},
              'sfx': sorted([s_ for s_ in sfx if s_[1]]), 'voice': [[f'voice/tight-{k:02d}.wav', start[k]] for k in range(1, NT + 1)]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), f'· spectacle at {SPEC:.1f} s', '· takes', {k: start[k] for k in start})
