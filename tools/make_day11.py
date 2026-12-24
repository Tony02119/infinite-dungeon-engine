"""Infinite Wood · Day 11 — "The Arena", cut on the voice (8 ElevenLabs takes in episodes/day11/voice), built on the audience analysis (17-analyse-audience.md).
Numbers: 22,000 subscribers (+700), villagers 20,491 -> 21,191, houses 20,705 -> 21,405, no deaths, Dragon King 90 -> 89, 5 rules.
Top comment: @004488bin ("Bin"), 156 likes: a royal army of 1,000. Second in command: @crainee27. 312 winners. The elf offers the city of the elves.
Rules applied: bright, spectacular image at 0 s and no title; a first sentence a stranger understands; the counter between 3 and 8 s; spectacle before 15 s; one story; ending <= 3 s.
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'day11')
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
D10 = json.load(open(os.path.join(ROOT, 'data', 'day10.json'))); D11 = json.load(open(os.path.join(ROOT, 'data', 'day11.json'))); C11 = json.load(open(os.path.join(ROOT, 'data', 'c11.json')))
HALL = D10['hall']; HX, HY = HALL['x'], HALL['y']; AR = D11['arena']; AX, AY = AR['x'], AR['y']; CAGE = D11['cage']
H11 = C11['houses3'][C11['day10_count']:]
SUN = [1.0, 0.93, 0.80]; GOLD = [1.0, 0.72, 0.48]; DUSK = [0.85, 0.55, 0.50]; NIGHTV = [0.50, 0.56, 0.90]; UNDER = [0.62, 0.52, 0.92]
BASE = {'wallStone': 1, 'founderStone': 1, 'forgeStone': 1, 'kitchenStone': 1, 'campStone': 1, 'clouds': 0.5, 'cathedral': 1, 'rose': 1, 'crushN': 113, 'print3': 1,
        'built7': 900, 'built8': 600, 'lib': 1, 'glass': 1, 'tower': 1, 'scope': -0.9, 'doors': 1, 'runes': 1, 'wall2': 1, 'ballistas': 1, 'built9': 400, 'built10': 2000}
ALL = dict(BASE, built11=900, nightTint=SUN)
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
SPLIT_AT = {(2, 0): 5, (7, 4): 5}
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


# ------------------------------------------------------------------ places
UNDER = [0.62, 0.52, 0.92]
def HALLSET(**kw): s = dict(ALL, nightTint=UNDER, shaft10=1); s.update(kw); return s
BX, BY = AR['balcony'][0], AR['balcony'][1] - 6                                      # Bin's place on the balcony (drawn in front of its back wall)
GW, GE = AR['gates']['west'], AR['gates']['east']
DUEL = lambda k1, k2, ph=0.0, **kw: dict({'x': AX, 'y': AY, 'a': 0.15, 'k1': k1, 'k2': k2, 'ph': ph}, **kw)
BIN = lambda up=0: pts('bin', [[BX, BY]], **({'raise': 1} if up else {}))
CRA = lambda **kw: pts('crainee', [[BX + 16, BY + 2]], **kw)
QUEUE = col('villager', 50, [[GE[0] + 16, GE[1]], [GE[0] + 160, GE[1] - 100], [GE[0] + 360, GE[1] - 190]], 0.0, 0.0, 1, width=2, spacing=9)            # the volunteers' queue at the east gate
ROYALS = blk('royal', 36, GE[0] + 80, GE[1] + 70, 90, 40)                                                                    # today's winners mustering outside the east gate
ARENA_DAY = dict(ALL, cheer=0.6)
hx, hy = H11[300][0], H11[300][1]

# ================================================================== take 1 · 22,000 STRANGERS... / BUILT AN ARENA!   (0 s: a duel in full sun, the crowd roaring)
cut(0.0, cam(AX, AY - 4, 4.2, 4.6), night=0, set=dict(ARENA_DAY, cheer=0.9, duel=DUEL('axeman', 'spearman', 0.4)))
fx(0.0, 'boom'); fx(0.0, 'crowd'); fx(0.3, 'clink'); fx(0.9, 'clink'); fx(1.5, 'clink'); flash(0.0, 0.4)
cut(S(1, 1) - 0.06, cam(AX, AY, 2.4, 1.3, punch=0.0), night=0, set=dict(ARENA_DAY, cheer=1.0, duel=DUEL('axeman', 'spearman', 0.4)), crowds=[BIN(), CRA(), QUEUE, ROYALS], shake=3)
fx(S(1, 1), 'impact'); fx(S(1, 1) + 0.1, 'cheers'); flash(S(1, 1), 0.6)

# ================================================================== take 2 · EVERY FOLLOWER GETS A HOUSE. 700 NEW ONES TODAY! / AND THE TOP COMMENT DECIDES WHAT WE BUILD.
cut(start[2] - 0.06, cam(hx, hy, 1.3, 1.6, punch=0.05), night=0, set=dict(ALL, built11=g(start[2] + 0.2, E(2, 0), 0, 900)),
    labels=[lab(H11[i][0], H11[i][1], 16, 'YOUR NAME', size=16, t0=0.5 + 0.14 * k) for k, i in enumerate((296, 299, 302, 305, 308))])
cards.append({'type': 'stats', 't0': round(start[2], 2), 't1': round(E(2, 0) + 0.3, 2), 'y': 300, 'head': 'FOLLOWERS', 'count': 22000, 'roll': 1.6,
              'line1': '21,191 VILLAGERS', 'line2': '21,405 HOUSES', 'pill': '1 FOLLOWER = 1 HOUSE'})
fx(start[2], 'pops'); fx(start[2] + 0.9, 'chime'); fx(start[2] + 1.6, 'pops'); fx(start[2] + 2.3, 'pop')
cut(S(2, 1) - 0.06, cam(-100, 500, 0.22, 0.30, x1=-250, y1=650), night=0, set=dict(ALL, clouds=0.6))
cards.append({'type': 'mlc', 't0': round(S(2, 1) + 0.1, 2), 't1': round(start[3] - 0.1, 2), 'y': 300, 'text': 'A ROYAL ARMY'}); fx(S(2, 1) + 0.1, 'pop')

# ================================================================== take 3 · 156 LIKES. / "A ROYAL ARMY OF ONE THOUSAND. / AND I'M THE LEADER." / BIN... / FILL IT.
cut(start[3] - 0.06, cam(AX, AY + 30, 1.1, 1.2), night=0, set=dict(ARENA_DAY, cheer=0.3), crowds=[BIN(), CRA(), QUEUE, ROYALS])
cards.append({'type': 'comment', 't0': round(start[3], 2), 't1': round(E(3, 2) + 0.4, 2), 'y': 330, 'user': '004488bin', 'likes': 156,
              'text': 'I want to make royal army of 1000 and be leader of that', 'typeAt': round(S(3, 1), 2), 'typing': round(E(3, 2) - 0.1 - S(3, 1), 2)})
fx(S(3, 0), 'pop'); fx(S(3, 1), 'creak'); fx(S(3, 2), 'chime')
cut(S(3, 3) - 0.06, cam(BX, BY - 10, 3.6, 4.2, punch=0.05), night=0, set=dict(ARENA_DAY, cheer=0.5), crowds=[BIN(1), CRA()], labels=[lab(BX, BY, 34, 'BIN', '@004488BIN', size=16)])
fx(S(3, 3), 'pop'); fx(S(3, 4), 'horn'); fx(S(3, 4) + 0.3, 'cheers'); flash(S(3, 4), 0.35)

# ================================================================== take 4 · SOUTH-WEST. / BY THE RIVER. / TWO GATES. / ONE AGAINST ONE. / WIN... / AND YOU'RE IN.
cut(start[4] - 0.06, cam(0, 200, 0.17, 0.36, x1=AX + 200, y1=AY - 60), night=0, set=dict(ALL, clouds=0.6))                    # the drone dives from the village to the arena, river in frame
fx(start[4], 'whoosh'); fx(S(4, 1), 'wind')
cut(S(4, 2) - 0.06, cam(GW[0] + 10, GW[1] - 10, 2.6, 2.8), night=0, set=dict(ARENA_DAY, cheer=0.5), crowds=[QUEUE, ROYALS]); fx(S(4, 2), 'door')
cut(S(4, 2) + 0.42, cam(GE[0] - 10, GE[1] - 10, 2.6, 2.8), night=0, set=dict(ARENA_DAY, cheer=0.5), crowds=[QUEUE, ROYALS]); fx(S(4, 2) + 0.45, 'door')
a, b = S(4, 3) - 0.06, S(4, 4) - 0.06
cut(a, cam(AX, AY, 1.6, 1.9), night=0, set=dict(ARENA_DAY, cheer=0.7), crowds=[col('farmer', 1, [[GW[0] + 60, GW[1]], [AX - 14, AY - 2]], 0.0, 1.0, b - a + 0.2, width=1, spacing=8), col('knight2', 1, [[GE[0] - 60, GE[1]], [AX + 14, AY + 2]], 0.0, 1.0, b - a + 0.2, width=1, spacing=8), QUEUE, ROYALS, BIN(), CRA()])
fx(a, 'steps'); fx(a + 0.4, 'horn')
cut(S(4, 4) - 0.06, cam(GE[0] + 40, GE[1] + 40, 1.8, 2.1, punch=0.05), night=0, set=ARENA_DAY, crowds=[QUEUE, ROYALS, pts('royal', [[GE[0] + 30, GE[1] + 30]], k=1.2)], labels=[lab(GE[0] + 80, GE[1] + 70, 26, 'THE ROYAL ARMY', size=15, t0=0.3)])
fx(S(4, 4), 'clink'); fx(S(4, 5), 'cheers')

# ================================================================== take 5 · FIRST FIGHT. / A FARMER... / AGAINST A KNIGHT. / THE FARMER WINS!
D1 = DUEL('farmer', 'knight2', 0.0, duelwin=0)
cut(start[5] - 0.06, cam(AX, AY, 2.2, 2.5, punch=0.05), night=0, set=dict(ARENA_DAY, cheer=0.8, duel=D1), crowds=[BIN(), CRA()]); fx(start[5], 'horn'); fx(start[5] + 0.4, 'crowd')
cut(S(5, 1) - 0.06, cam(AX - 12, AY - 6, 5.0, 5.4), night=0, set=dict(ARENA_DAY, cheer=0.8, duel=D1)); fx(S(5, 1), 'clink')
cut(S(5, 2) - 0.06, cam(AX + 12, AY - 6, 5.0, 5.4), night=0, set=dict(ARENA_DAY, cheer=0.8, duel=D1)); fx(S(5, 2), 'clink'); fx(S(5, 2) + 0.4, 'clink')
WIN = S(5, 3) + 0.15
cut(S(5, 3) - 0.06, cam(AX, AY - 4, 3.6, 4.2, punch=0.05), night=0, shakes=[[round(WIN - S(5, 3) + 0.06, 2), 4]], set=dict(ARENA_DAY, cheer=1.0, duel=DUEL('farmer', 'knight2', 0.0), duelwin=g(WIN, WIN + 0.35, 0, 1)),
    fx=[{'type': 'dust', 't0': round(WIN - S(5, 3) + 0.06, 2), 'dur': 0.8, 'x0': AX + 10, 'y0': AY, 'r': 18}])
fx(WIN, 'impact'); fx(WIN + 0.1, 'cheers'); fx(WIN + 0.3, 'crowd'); flash(WIN, 0.55)

# ================================================================== take 6 · SWORD! / AXE! SPEAR! / 312 WINNERS BY SUNSET. / BIN COMMANDS. / CRAINEE IS HIS SECOND.
cut(start[6] - 0.06, cam(AX, AY - 4, 3.2, 3.5), night=0, set=dict(ARENA_DAY, cheer=0.9, duel=DUEL('royal', 'knight2', 1.1, speed=1.3))); fx(start[6], 'clink'); fx(start[6] + 0.25, 'clink')
cut(S(6, 1) - 0.06, cam(AX, AY - 4, 3.0, 3.3), night=0.1, set=dict(ARENA_DAY, cheer=0.9, nightTint=GOLD, duel=DUEL('axeman', 'spearman', 2.2, speed=1.3))); fx(S(6, 1), 'clink'); fx(S(6, 1) + 0.3, 'clink'); fx(S(6, 1) + 0.6, 'clink')
cut(S(6, 2) - 0.06, cam(AX, AY - 20, 1.5, 1.8, punch=0.05), night=0.35, set=dict(ALL, cheer=0.7, nightTint=DUSK),
    crowds=[blk('royal', 312, AX, AY + 8, 150, 76, spear=True), BIN(1), CRA()])                                          # the 312 winners mustered on the sand, facing the balcony; fx(S(6, 2), 'whoosh'); fx(S(6, 2) + 0.6, 'march')
cut(S(6, 3) - 0.06, cam(BX, BY - 10, 3.8, 4.3, punch=0.05), night=0.35, set=dict(ALL, cheer=0.6, nightTint=DUSK), crowds=[BIN(1), CRA()], labels=[lab(BX, BY, 34, 'BIN', '@004488BIN', size=16)]); fx(S(6, 3), 'pop'); fx(S(6, 3) + 0.2, 'horn')
cut(S(6, 4) - 0.06, cam(BX + 16, BY - 8, 3.8, 4.3, punch=0.05), night=0.35, set=dict(ALL, cheer=0.6, nightTint=DUSK), crowds=[BIN(), CRA()], labels=[lab(BX + 16, BY + 2, 36, 'CRAINEE', '@CRAINEE27', size=16)]); fx(S(6, 4), 'pop'); fx(S(6, 4) + 0.3, 'cheers')

# ================================================================== take 7 · MIDNIGHT. / UNDER THE HALL... / THE ELF SPEAKS FROM HER CAGE. / "OPEN THE CAGE... / AND I'LL SHOW YOU THE CITY OF THE ELVES."
cut(start[7] - 0.06, cam(0, 120, 0.13, 0.15), night=0.8, set=dict(ALL, nightTint=NIGHTV, clouds=0.5)); fx(start[7], 'bell'); fx(start[7] + 0.9, 'bell')
cut(S(7, 1) - 0.06, cam(HX, HY - 30, 0.7, 0.85), night=0.72, set=HALLSET(), crowds=[blk('pguard', 12, HX - 62, HY + 50, 14, 150, spear=True), blk('pguard', 12, HX + 62, HY + 50, 14, 150, spear=True)]); fx(S(7, 1), 'whoosh')
ELF = pts('elf', [[CAGE[0], CAGE[1] - 2]], hood=0)
TRIO = [pts('zemo', [[CAGE[0] - 40, CAGE[1] + 34]], sword='down'), pts('jscoredd', [[CAGE[0] - 10, CAGE[1] + 42]]), pts('helgikort', [[CAGE[0] + 22, CAGE[1] + 40]])]
cut(S(7, 2) - 0.06, cam(CAGE[0] - 6, CAGE[1] + 10, 3.0, 3.4, punch=0.05), night=0.72, set=HALLSET(), crowds=[ELF] + TRIO); fx(S(7, 2), 'door'); fx(S(7, 2) + 0.3, 'steps')
cut(S(7, 3) - 0.06, cam(CAGE[0], CAGE[1] - 2, 5.4, 6.0), night=0.74, set=HALLSET(), crowds=[ELF] + TRIO); fx(S(7, 3), 'wind')
cut(S(7, 4) - 0.06, cam(CAGE[0], CAGE[1] - 3, 6.0, 6.8), night=0.76, set=HALLSET(), crowds=[ELF] + TRIO); fx(S(7, 4), 'growl_low'); flash(E(7, 4) - 0.3, 0.25)

# ================================================================== take 8 · 21,191 OF US. / 89 DAYS LEFT. / FOLLOW... AND GET YOUR HOUSE!
TICK = S(8, 1) + 0.25
cut(start[8] - 0.06, cam(0, 100, 0.125, 0.17, y1=60), night=0.78, set=dict(ALL, nightTint=NIGHTV, clouds=0.5)); fx(start[8], 'whoosh'); fx(TICK, 'tick')
cut(S(8, 2) - 0.06, cam(hx, hy, 1.1, 1.6), night=0.1, set=ALL, labels=[lab(H11[i][0], H11[i][1], 16, 'YOUR NAME', size=16, t0=0.1 + 0.1 * k) for k, i in enumerate((296, 299, 302, 305, 308))])
fx(S(8, 2), 'pops'); fx(S(8, 2) + 0.4, 'pop')
cut(round(VOICE_END + 0.1, 2), cam(AX, AY, 1.2, 1.25), night=0.1, noHud=True, set=dict(ARENA_DAY, clouds=0.5))
cards.append({'type': 'endcard', 't0': round(VOICE_END + 0.1, 2), 't1': D + 0.5, 'y': 330, 'text': 'DAY 11', 'pill': 'FOLLOW · GET YOUR HOUSE'})
fx(VOICE_END + 0.1, 'impact'); fx(round(D - 0.03, 2), 'cut')
for k in range(2, 8): fx(start[k] - 0.06, 'whoosh')
SPEC = WIN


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
    'name': 'Infinite Wood · Day 11 · The Arena', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3,
    'data': {'close': '../data/c11.json', 'day4': '../data/day4.json', 'day5': '../data/day5.json', 'day6': '../data/day6.json', 'day7': '../data/day7.json', 'day8': '../data/day8.json', 'day9': '../data/day9.json', 'day10': '../data/day10.json', 'day11': '../data/day11.json'},
    'set': ALL,
    'hud': {'from': round(S(1, 1) - 0.06, 2), 'to': round(S(8, 2) - 0.1, 2), 'day': 11,
            'clock': [[S(1, 1), '11:00 AM'], [start[2], '11:20 AM'], [start[3], '11:40 AM'], [start[4], '12:10 PM'], [start[5], '12:30 PM'], [start[6], '2:00 PM'], [S(6, 2), '6:30 PM'], [S(6, 4), '7:10 PM'], [start[7] - 0.05, '11:59 PM'],
                      [start[7], '12:00 AM'], [start[8], '12:04 AM']],
            'villagers': [[0, 20491], [start[2] + 0.3, 20491], [E(2, 0), 21191]], 'houses': [[0, 20705], [start[2] + 0.3, 20705], [E(2, 0), 21405]],
            'dragon': [[0, 90], [TICK, 90], [TICK + 0.1, 89]], 'dragonPulse': [round(TICK + 0.1, 2)], 'rules': [[0, 5]],
            'deltas': [{'t0': round(start[2] + 0.4, 2), 'text': '+700', 'color': '#ffd43b'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 108, 'key': 'D', 'sections': [[0, 'battle'], [round(start[2] - 0.06, 2), 'rise'], [round(start[4] - 0.06, 2), 'build'], [round(start[5] - 0.06, 2), 'battle'], [round(S(6, 2) - 0.06, 2), 'rise'],
                                                              [round(start[7] - 0.06, 2), 'silence'], [round(S(7, 2) - 0.06, 2), 'sad'], [round(start[8] - 0.06, 2), 'end']]},
              'sfx': sorted([s_ for s_ in sfx if s_[1]]), 'voice': [[f'voice/tight-{k:02d}.wav', start[k]] for k in range(1, 9)]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), f'· spectacle at {SPEC:.1f} s ({100 * SPEC / D:.0f}%)')
for k in range(1, 9): print(f'take {k:2d} @ {start[k]:6.2f}')
