"""Infinite Wood · Day 10 — "The Purple Guard", cut on the voice (8 ElevenLabs takes in episodes/day10/voice), built on the audience analysis (17-analyse-audience.md).
Numbers: 21,300 subscribers (+1,100), villagers 19,391 -> 20,491, houses 19,605 -> 20,705, no deaths, Dragon King 91 -> 90, 5 rules.
Top comment: @il_muccio_ ("Zemo"), 196 likes. Seconds: @jscoredd_ (big sword, horned helmet), @helgikort (golden armour). The spy of Day 5 is caught: an elf.
Rules applied: bright, spectacular image at 0 s and no title; a first sentence a stranger understands; the counter between 3 and 8 s; spectacle before 15 s; one story; ending <= 3 s.
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'day10')
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
D10 = json.load(open(os.path.join(ROOT, 'data', 'day10.json'))); C10 = json.load(open(os.path.join(ROOT, 'data', 'c10.json')))
HALL = D10['hall']; HX, HY = HALL['x'], HALL['y']; TRAPS = D10['traps']; CHASE = D10['chase']
H10 = C10['houses3'][C10['day9_count']:]
SUN = [1.0, 0.93, 0.80]; GOLD = [1.0, 0.72, 0.48]; DUSK = [0.85, 0.55, 0.50]; NIGHTV = [0.50, 0.56, 0.90]; UNDER = [0.62, 0.52, 0.92]
BASE = {'wallStone': 1, 'founderStone': 1, 'forgeStone': 1, 'kitchenStone': 1, 'campStone': 1, 'clouds': 0.5, 'cathedral': 1, 'rose': 1, 'crushN': 113, 'print3': 1,
        'built7': 900, 'built8': 600, 'lib': 1, 'glass': 1, 'tower': 1, 'scope': -0.9, 'doors': 1, 'runes': 1, 'wall2': 1, 'ballistas': 1, 'built9': 400}
PRE = dict(BASE, built10=0, nightTint=SUN)
ALL = dict(BASE, built10=1200, nightTint=SUN)
def HALLSET(**kw): s = dict(ALL, nightTint=UNDER, shaft10=1); s.update(kw); return s

GAP = {1: 0.3, 2: 0.3, 3: 0.3, 4: 0.3, 5: 0.35, 6: 0.3, 7: 0.3, 8: 0.0}
start, t = {}, 0.15
for k in range(1, 9):
    start[k] = round(t, 3); t += PH[k]['dur'] + GAP[k]
VOICE_END = start[8] + PH[8]['dur']; D = round(VOICE_END + 1.6, 2)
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
SPLIT_AT = {(2, 0): 5}
for k in range(1, 9):
    P = PH[k]['phrases']
    for i, (a, b, txt) in enumerate(P):
        t0 = start[k] + a - 0.04
        nxt = start[k] + P[i + 1][0] - 0.04 if i + 1 < len(P) else (start[k + 1] - 0.04 if k < 8 else D - 1.5)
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

# the green (founder's cabin at 0,0; tower at 0,-100; memorial at 36,-52): crowds of villagers in the day
def STROLL(t_len, n=14): return blk('villager', n, 0, 20, 160, 90, moving=True, keys=[[0, {'x': 0}], [round(t_len, 2), {'x': 14}, 'linear']])
# the mouths of the hall, as the engine computes them (keep in step with day10.js day10Data)
TUN_L = 1100
MOUTHS = []
for sx, oy, dx, dy, lad in [[-1, -90, -1, 0, True], [-1, 70, -1, 0.3, True], [1, -90, 1, 0, True], [1, 70, 1, 0.3, False]]:
    L = math.hypot(dx, dy); dx /= L; dy /= L; x = HX + sx * HALL['w']; y = HY + oy
    MOUTHS.append({'x': x, 'y': y, 'dx': dx, 'dy': dy, 'ladder': [x + dx * TUN_L, y + dy * TUN_L] if lad else None})
M0 = MOUTHS[0]; TUNNEL0 = [[M0['x'], M0['y']], M0['ladder']]
GUARD_BLOCK = [blk('pguard', 12, HX - 62, HY + 50, 14, 150, spear=True), blk('pguard', 12, HX + 62, HY + 50, 14, 150, spear=True)]
TRIO = lambda y: [pts('zemo', [[HX, y]], sword='down'), pts('jscoredd', [[HX - 32, y + 10]]), pts('helgikort', [[HX + 32, y + 10]])]
DAIS_Y = HY - HALL['n'] + 30

# ================================================================== take 1 · 21,300 STRANGERS BUILT THIS VILLAGE... / AND SOME OF THEM... / HAVE A SECRET.   (0 s: the whole village in full sun)
cut(0.0, cam(0, 420, 0.21, 0.14, y1=150), night=0, set=dict(ALL, clouds=0.6), wide=True,
    fx=[{'type': 'birds', 't0': 0.0, 'dur': 3.5, 'x0': -900, 'y0': 700, 'x1': 800, 'y1': -500, 'h': 260, 'n': 9, 's': 4}])
fx(0.0, 'boom'); fx(0.0, 'riser'); flash(0.0, 0.5)
cut(S(1, 1) - 0.06, cam(20, -10, 1.3, 1.5), night=0, set=ALL, crowds=[STROLL(2.5)]); fx(S(1, 1), 'whoosh'); fx(S(1, 1) + 0.2, 'crowd')
tx, ty = TRAPS[0]
cut(S(1, 2) - 0.06, cam(tx, ty, 3.0, 3.4, punch=0.05), night=0, set=dict(ALL, trap0=g(S(1, 2), S(1, 2) + 0.4, 0, 0.35)), crowds=[pts('pguard', [[tx, ty]], z=-14, spear=False)])
fx(S(1, 2), 'creak'); fx(S(1, 2) + 0.05, 'door')

# ================================================================== take 2 · EVERY FOLLOWER GETS A HOUSE. 1,100 NEW ONES TODAY! / AND THE TOP COMMENT... / DECIDES WHAT WE BUILD.
cut(start[2] - 0.06, cam(0, 120, 0.135, 0.15), night=0, set=dict(ALL, clouds=0.6))
cards.append({'type': 'stats', 't0': round(start[2], 2), 't1': round(E(2, 0) + 0.3, 2), 'y': 300, 'head': 'FOLLOWERS', 'count': 21300, 'roll': 1.6,
              'line1': '20,491 VILLAGERS', 'line2': '20,705 HOUSES', 'pill': '1 FOLLOWER = 1 HOUSE'})
fx(start[2], 'pops'); fx(start[2] + 0.9, 'chime')
hx, hy = H10[300][0], H10[300][1]
cut(start[2] + 2.3, cam(hx, hy, 1.5, 1.8, punch=0.05), night=0, set=dict(ALL, built10=g(start[2] + 2.3, E(2, 0) + 0.3, 0, 1200)),
    labels=[lab(H10[i][0], H10[i][1], 16, 'YOUR NAME', size=16, t0=0.4 + 0.12 * k) for k, i in enumerate((296, 299, 302, 305, 308))])
fx(start[2] + 2.3, 'impact'); fx(start[2] + 2.4, 'pops'); fx(start[2] + 3.2, 'pops'); fx(start[2] + 3.7, 'pop'); fx(start[2] + 3.95, 'pop')
cut(S(2, 1) - 0.06, cam(0, 60, 0.15, 0.21, y1=30), night=0, set=dict(ALL, clouds=0.6))
cards.append({'type': 'mlc', 't0': round(S(2, 1) + 0.1, 2), 't1': round(start[3] - 0.1, 2), 'y': 300, 'text': 'THE SPECIAL GUARDS'}); fx(S(2, 1) + 0.1, 'pop')

# ================================================================== take 3 · 196 LIKES. / "CAN I BE THE LEADER OF THE SPECIAL GUARDS OF THE VILLAGE? OUR COLOR... PURPLE." / ZEMO... YOU'RE IN CHARGE.
cut(start[3] - 0.06, cam(10, -20, 1.2, 1.35), night=0, set=ALL, crowds=[STROLL(6)])
cards.append({'type': 'comment', 't0': round(start[3], 2), 't1': round(E(3, 3) + 0.4, 2), 'y': 330, 'user': 'il_muccio_', 'likes': 196,
              'text': 'can i be the leader of the special guards of the village? the elite unit for the defence of the village. and can the principal color of us be purple?',
              'typeAt': round(S(3, 1), 2), 'typing': round(E(3, 3) - 0.1 - S(3, 1), 2)})
fx(S(3, 0), 'pop'); fx(S(3, 1), 'creak'); fx(S(3, 3), 'chime'); flash(S(3, 3), 0.35)
ZX, ZY = 10, 24
cut(S(3, 4) - 0.06, cam(ZX, ZY - 8, 3.2, 3.6, punch=0.05), night=0, set=ALL, crowds=[pts('zemo', [[ZX, ZY]], sword='up'), pts('jscoredd', [[ZX - 26, ZY + 8]]), pts('helgikort', [[ZX + 26, ZY + 8]]), arc('villager', 14, ZX, ZY, 52, 0.3, 2.85)],
    labels=[lab(ZX, ZY, 26, 'ZEMO', '@IL_MUCCIO_', size=16)]); fx(S(3, 4), 'pop'); fx(S(3, 5), 'cheers'); fx(S(3, 5) + 0.1, 'clink')

# ================================================================== take 4 · BUT THIS GUARD... / WORKS IN THE DARK. / UNDER THE STREETS. / UNDER THE HOUSES. / A HIDDEN HALL... / AND TUNNELS EVERYWHERE. / THE PURPLE GUARD!
tx, ty = TRAPS[0]
cut(start[4] - 0.06, cam(tx, ty, 2.6, 3.4, punch=0.04), night=g(start[4], S(4, 1), 0.0, 0.25), set=dict(ALL, nightTint=DUSK, trap0=g(start[4] + 0.3, S(4, 1), 0, 1)),
    crowds=[pts('pguard', [[tx, ty]], z=-14, spear=False), pts('pguard', [[tx - 22, ty + 12], [tx + 22, ty + 12]], spear=True)]); fx(start[4] + 0.3, 'creak'); fx(start[4] + 0.6, 'door')
LX, LY = HALL['ladder']
cut(S(4, 1) - 0.06, cam(LX, LY - 40, 2.2, 2.0, y1=LY - 70), night=0.74, set=HALLSET(hatch10=1), crowds=[pts('pguard', [[LX, LY + 14]], spear=False, z=g(S(4, 1), E(4, 1), 60, 0))]); fx(S(4, 1), 'whoosh'); flash(S(4, 1), 0.25)
a, b = S(4, 2) - 0.06, S(4, 3) - 0.06
cut(a, cam(HX - 380, HY - 90, 2.6, 2.7, x1=HX - 520), night=0.55, set=HALLSET(nightTint=[0.72, 0.62, 0.98]), crowds=[col('pguard', 10, [[HX - 220, HY - 90], [HX - 760, HY - 90]], 0.3, 0.56, b - a + 0.3, width=2, spacing=13, torch=True, fewTorches=True, face='fwd')]); fx(a, 'steps')
a, b = S(4, 3) - 0.06, S(4, 4) - 0.06
cut(a, cam(HX, HY - 40, 0.62, 0.72, y1=HY - 20), night=0.72, set=HALLSET(), crowds=GUARD_BLOCK + TRIO(DAIS_Y - 2), wide=True); fx(a, 'whoosh'); fx(a + 0.2, 'riser')
a, b = S(4, 4) - 0.06, S(4, 5) - 0.06
cut(a, cam(HX, HY + 10, 1.2, 1.6, punch=0.05), night=0.72, set=HALLSET(), crowds=GUARD_BLOCK + TRIO(DAIS_Y - 2)); fx(a, 'chime'); flash(a, 0.3)
a, b = S(4, 5) - 0.06, S(4, 6) - 0.06
cut(a, cam(HX, HY - 20, 0.7, 0.42), night=0.72, set=HALLSET(), crowds=GUARD_BLOCK + TRIO(DAIS_Y - 2) + [col('pguard', 6, [[m['x'], m['y']], [m['x'] + m['dx'] * 700, m['y'] + m['dy'] * 700]], 0.1, 0.6, b - a + 0.3, width=2, spacing=10, torch=True, face='fwd') for m in MOUTHS]); fx(a, 'whoosh')
a, b = S(4, 6) - 0.06, start[5] - 0.06
cut(a, cam(HX, HY - 60, 1.9, 2.3, punch=0.06), night=0.72, shake=4, set=HALLSET(), crowds=GUARD_BLOCK + TRIO(DAIS_Y - 2)); fx(a, 'impact'); fx(a + 0.1, 'clink'); fx(a + 0.2, 'cheers'); flash(a, 0.45)
cards.append({'type': 'mlc', 't0': round(a + 0.1, 2), 't1': round(b - 0.1, 2), 'y': 300, 'text': 'THE PURPLE GUARD'})

# ================================================================== take 5 · JSCOREDD... THE BIG SWORD, THE HORNED HELMET. / HELGIKORT... THE GOLDEN ARMOUR. / ZEMO'S TWO SECONDS. / NOBODY ABOVE KNOWS THEY EXIST.
TBX, TBY = HALL['table']
JX, JY = TBX - 40, TBY + 44; KX, KY = TBX + 40, TBY + 44
AT_TABLE = [pts('zemo', [[TBX, TBY - 34]], sword='down'), pts('jscoredd', [[JX, JY]]), pts('helgikort', [[KX, KY]]), pts('pguard', [[TBX - 90, TBY + 10], [TBX + 90, TBY + 10]], torch=True, spear=False)]
cut(start[5] - 0.06, cam(JX, JY - 7, 5.0, 5.6, punch=0.05), night=0.72, set=HALLSET(), crowds=AT_TABLE, labels=[lab(JX, JY, 30, 'JSCOREDD', '@JSCOREDD_', size=15)]); fx(start[5], 'pop'); fx(S(5, 1), 'clink')
cut(S(5, 2) - 0.06, cam(KX, KY - 7, 5.0, 5.6, punch=0.05), night=0.72, set=HALLSET(), crowds=AT_TABLE, labels=[lab(KX, KY, 30, 'HELGIKORT', '@HELGIKORT', size=15)]); fx(S(5, 2), 'pop'); fx(S(5, 3), 'chime')
cut(S(5, 4) - 0.06, cam(TBX, TBY + 10, 3.0, 3.3), night=0.72, set=HALLSET(), crowds=AT_TABLE); fx(S(5, 4), 'whoosh')
cut(S(5, 5) - 0.06, cam(0, 0, 0.55, 0.45, y1=20), night=0.35, set=dict(ALL, nightTint=DUSK, trap0=0), crowds=[STROLL(2.2, 10)]); fx(S(5, 5), 'wind')

# ================================================================== take 6 · MIDNIGHT. / REMEMBER THE SPY... / WHO CLIMBED OUR WALL ON DAY 5? / HE'S BACK ON THE ROOFS. / AND TONIGHT... / WE FOLLOW HIM FROM BELOW.
cut(start[6] - 0.06, cam(0, 120, 0.13, 0.14), night=0.8, set=dict(ALL, nightTint=NIGHTV, clouds=0.5)); fx(start[6], 'bell'); fx(start[6] + 0.9, 'bell')
a, b = S(6, 1) - 0.06, S(6, 3) - 0.06; r0 = pat(CHASE, 0.05); r1 = pat(CHASE, 0.45)
cut(a, cam(r0[0], r0[1], 2.6, 2.8, x1=r1[0], y1=r1[1]), night=0.8, set=dict(ALL, nightTint=NIGHTV, roof10u=g(a, b, 0.05, 0.45))); fx(a, 'whoosh'); fx(a + 0.5, 'steps'); fx(a + 1.6, 'steps')
a, b = S(6, 3) - 0.06, S(6, 4) - 0.06; r0 = pat(CHASE, 0.45); r1 = pat(CHASE, 0.78)
cut(a, cam(r0[0], r0[1] + 10, 3.2, 3.0, x1=r1[0], y1=r1[1] + 10), night=0.8, set=dict(ALL, nightTint=NIGHTV, roof10u=g(a, b, 0.45, 0.78))); fx(a, 'whoosh'); fx(a + 0.4, 'steps'); fx(a + 1.0, 'steps')
a, b = S(6, 4) - 0.06, S(6, 5) - 0.06; r0 = pat(CHASE, 0.78); r1 = pat(CHASE, 0.9)
cut(a, cam(r0[0], r0[1], 2.2, 2.4, x1=r1[0], y1=r1[1]), night=0.8, set=dict(ALL, nightTint=NIGHTV, roof10u=g(a, b, 0.78, 0.9))); fx(a, 'wind')
a, b = S(6, 5) - 0.06, start[7] - 0.06
cut(a, cam(M0['x'] - 300, M0['y'], 2.4, 2.5, x1=M0['x'] - 720), night=0.55, set=HALLSET(nightTint=[0.72, 0.62, 0.98]), crowds=[col('pguard', 12, TUNNEL0, 0.3, 0.68, b - a + 0.3, width=2, spacing=13, torch=True, fewTorches=True, face='fwd')]); fx(a, 'whoosh'); fx(a + 0.1, 'steps'); fx(a + 0.7, 'steps'); fx(a + 1.3, 'steps')

# ================================================================== take 7 · THREE TRAPDOORS. NOW! / SURROUNDED. / THE HOOD FALLS... / POINTED EARS. / AN ELF.
EX, EY = 74, 60                                                                       # where the elf lands, between the three trapdoors
NOW = S(7, 0) + 1.1                                                                   # "NOW!"
a, b = start[7] - 0.06, S(7, 1) - 0.06
RISE = lambda i: pts('pguard', [[TRAPS[i][0], TRAPS[i][1]]], spear=False, z=g(NOW + 0.1 * i, NOW + 0.8 + 0.1 * i, -16, 0))
OUT = [arc('pguard', 8, TRAPS[i][0], TRAPS[i][1], 1, 0, 6.2, spear=True, keys=[[round(NOW + 0.5 - a, 2), {'r': 1}], [round(NOW + 1.6 - a, 2), {'r': 26}, 'out']], moving=True) for i in range(3)]
cut(a, cam(45, 58, 1.8, 2.2, punch=0.05), night=0.8, shakes=[[round(NOW - a, 2), 5]], set=dict(ALL, nightTint=NIGHTV, trap0=g(NOW, NOW + 0.25, 0, 1), trap1=g(NOW + 0.08, NOW + 0.33, 0, 1), trap2=g(NOW + 0.16, NOW + 0.41, 0, 1), roof10u=g(a, NOW - 0.1, 0.9, 1.0), roof10a=g(NOW - 0.1, NOW + 0.2, 1, 0)),
    crowds=[RISE(0), RISE(1), RISE(2)] + OUT + [pts('elf', [[EX, EY]], hood=1, moving=True)],
    fx=[{'type': 'dust', 't0': round(NOW - a, 2), 'dur': 1.0, 'x0': TRAPS[i][0], 'y0': TRAPS[i][1], 'r': 40} for i in range(3)])
fx(a + 0.3, 'horn'); fx(NOW, 'impact'); fx(NOW + 0.08, 'door'); fx(NOW + 0.16, 'door'); fx(NOW + 0.3, 'steps'); fx(NOW + 0.5, 'crowd'); flash(NOW, 0.55); flash(NOW + 0.16, 0.3)
a, b = S(7, 1) - 0.06, S(7, 2) - 0.06
RING = [arc('pguard', 18, EX, EY, 34, 0, 6.28, spear=True), pts('zemo', [[EX, EY - 40]], sword='up'), pts('jscoredd', [[EX - 36, EY - 26]]), pts('helgikort', [[EX + 36, EY - 26]]), pts('elf', [[EX, EY]], hood=1)]
cut(a, cam(EX, EY, 1.5, 1.9, punch=0.05), night=0.8, set=dict(ALL, nightTint=NIGHTV, trap0=1, trap1=1, trap2=1), crowds=RING); fx(a, 'clink'); fx(a + 0.1, 'impact')
a, b = S(7, 2) - 0.06, S(7, 3) - 0.06
cut(a, cam(EX, EY - 6, 5.0, 5.6), night=0.8, set=dict(ALL, nightTint=NIGHTV, trap0=1, trap1=1, trap2=1), crowds=RING[:-1] + [pts('elf', [[EX, EY]], hood=g(S(7, 2) + 0.4, E(7, 2), 1.0, 0.0))]); fx(S(7, 2) + 0.4, 'whoosh')
a, b = S(7, 3) - 0.06, S(7, 4) - 0.06
cut(a, cam(EX, EY - 7, 6.0, 6.6), night=0.8, set=dict(ALL, nightTint=NIGHTV, trap0=1, trap1=1, trap2=1), crowds=RING[:-1] + [pts('elf', [[EX, EY]], hood=0)])
a, b = S(7, 4) - 0.06, start[8] - 0.06
cut(a, cam(EX, EY - 7, 5.2, 5.6, punch=0.05), night=0.8, set=dict(ALL, nightTint=NIGHTV, trap0=1, trap1=1, trap2=1), crowds=RING[:-1] + [pts('elf', [[EX, EY]], hood=0)], labels=[lab(EX, EY, 24, 'AN ELF', size=18, t0=0.1)]); fx(a, 'chime'); flash(a, 0.4)

# ================================================================== take 8 · SHE LOOKS AT OUR BANNER... / AND SAYS: / "WE'VE WATCHED YOU SINCE THE FIRST HOUSE." / "THIS FOREST WAS NEVER YOURS." / 20,491 OF US. / 90 DAYS LEFT. / FOLLOW... / AND GET YOUR HOUSE!
BX, BY = EX, EY - 56
cut(start[8] - 0.06, cam(EX, EY - 30, 2.6, 2.9, y1=EY - 40), night=0.8, set=dict(ALL, nightTint=NIGHTV, trap0=1, trap1=1, trap2=1), crowds=RING[:-1] + [pts('elf', [[EX, EY]], hood=0), pts('banner', [[BX, BY]])]); fx(start[8], 'wind')
cut(S(8, 1) - 0.06, cam(EX, EY - 7, 5.0, 5.3), night=0.8, set=dict(ALL, nightTint=NIGHTV, trap0=1, trap1=1, trap2=1), crowds=RING[:-1] + [pts('elf', [[EX, EY]], hood=0)])
cut(S(8, 2) - 0.06, cam(EX, EY - 8, 5.6, 6.2), night=0.84, set=dict(ALL, nightTint=NIGHTV, trap0=1, trap1=1, trap2=1), crowds=RING[:-1] + [pts('elf', [[EX, EY]], hood=0)]); fx(S(8, 2), 'growl_low')
cut(S(8, 3) - 0.06, cam(EX, EY - 8, 6.2, 7.0), night=0.86, set=dict(ALL, nightTint=NIGHTV, trap0=1, trap1=1, trap2=1), crowds=RING[:-1] + [pts('elf', [[EX, EY]], hood=0)]); fx(S(8, 3), 'wind')
TICK = S(8, 5) + 0.25
cut(S(8, 4) - 0.06, cam(0, 100, 0.125, 0.175, y1=60), night=0.78, set=dict(ALL, nightTint=NIGHTV, clouds=0.5)); fx(S(8, 4), 'whoosh'); fx(TICK, 'tick')
cut(S(8, 6) - 0.06, cam(hx, hy, 1.1, 1.6), night=0.1, set=ALL, labels=[lab(H10[i][0], H10[i][1], 16, 'YOUR NAME', size=16, t0=0.1 + 0.1 * k) for k, i in enumerate((296, 299, 302, 305, 308))])
fx(S(8, 6), 'pops'); fx(S(8, 6) + 0.4, 'pop')
cut(round(VOICE_END + 0.1, 2), cam(0, 100, 0.13, 0.135), night=0.1, noHud=True, set=dict(ALL, clouds=0.5))
cards.append({'type': 'endcard', 't0': round(VOICE_END + 0.1, 2), 't1': D + 0.5, 'y': 330, 'text': 'DAY 10', 'pill': 'FOLLOW · GET YOUR HOUSE'})
fx(VOICE_END + 0.1, 'impact'); fx(round(D - 0.03, 2), 'cut')
for k in range(2, 8): fx(start[k] - 0.06, 'whoosh')
SPEC = S(4, 3) - 0.06

# ------------------------------------------------------------------ assemble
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
    nv = kw.get('night')
    if isinstance(nv, tuple) and nv[0] == 'ramp': kw['night'] = fix_ramp(nv, t0)
    for cr in kw.get('crowds', []): fix_obj(cr, t0)
    s['set'] = st; s.update(kw); shots.append(s)

ep = {
    'name': 'Infinite Wood · Day 10 · The Purple Guard', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3,
    'data': {'close': '../data/c10.json', 'day4': '../data/day4.json', 'day5': '../data/day5.json', 'day6': '../data/day6.json', 'day7': '../data/day7.json', 'day8': '../data/day8.json', 'day9': '../data/day9.json', 'day10': '../data/day10.json'},
    'set': ALL,
    'hud': {'from': round(S(1, 1) - 0.06, 2), 'to': round(S(8, 6) - 0.1, 2), 'day': 10,
            'clock': [[S(1, 1), '9:00 AM'], [start[2], '9:30 AM'], [start[3], '10:10 AM'], [start[4], '6:40 PM'], [S(4, 1), '7:10 PM'], [start[5], '7:30 PM'], [S(5, 5), '8:20 PM'], [start[6] - 0.05, '11:59 PM'],
                      [start[6], '12:00 AM'], [start[7], '12:06 AM'], [start[8], '12:09 AM']],
            'villagers': [[0, 19391], [start[2] + 2.5, 19391], [E(2, 0) + 0.3, 20491]], 'houses': [[0, 19605], [start[2] + 2.5, 19605], [E(2, 0) + 0.3, 20705]],
            'dragon': [[0, 91], [TICK, 91], [TICK + 0.1, 90]], 'dragonPulse': [round(TICK + 0.1, 2)], 'rules': [[0, 5]],
            'deltas': [{'t0': round(start[2] + 2.6, 2), 'text': '+1,100', 'color': '#ffd43b'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 108, 'key': 'D', 'sections': [[0, 'hook'], [round(start[2] - 0.06, 2), 'rise'], [round(start[4] - 0.06, 2), 'build'], [round(S(4, 3) - 0.06, 2), 'rise'], [round(start[5] - 0.06, 2), 'calm'],
                                                              [round(start[6] - 0.06, 2), 'silence'], [round(S(6, 5) - 0.06, 2), 'build'], [round(start[7] - 0.06, 2), 'battle'], [round(S(7, 2) - 0.06, 2), 'silence'], [round(S(8, 4) - 0.06, 2), 'end']]},
              'sfx': sorted([s_ for s_ in sfx if s_[1]]), 'voice': [[f'voice/tight-{k:02d}.wav', start[k]] for k in range(1, 9)]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), f'· spectacle at {SPEC:.1f} s ({100 * SPEC / D:.0f}%)')
for k in range(1, 9): print(f'take {k:2d} @ {start[k]:6.2f}')
