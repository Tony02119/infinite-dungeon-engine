"""Infinite Wood · Day 13 (11 Nov 2026): 200 houses outside the walls, THE SCHOOL OF MAGIC east of the walls (built by the dwarves),
the school of the elves inside the great tree.

Inputs : data/c12.json, data/day12.json
Output : data/c13.json  -- + 200 houses ('day12_count'), trees cleared around the school and the new houses
         data/day13.json -- numbers, credits, the school (moat, curtain wall, towers, gatehouse, hall, dome, spires, bridges, wings, court),
                            the elves' school (interior set at x 50,000)

Numbers: 22,400 subscribers (+200), no deaths, villagers 21,241, houses 21,805, Dragon King 87.
Top comment: @_0nlyforlrd, 86 likes (biggest university, supreme magic, with the help of the dwarves, contacts the university of the elves).
"""
import json, math, os, random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)
c12 = json.load(open(D('c12.json')))
rng = random.Random(13)
def angd(a, b): return abs((a - b + math.pi) % (2 * math.pi) - math.pi)

# ------------------------------------------------------------ 200 houses outside the walls: continue the two Day 12 rows (r 2384, 2406)
G = c12['wall']['gates']; river = c12['river']
def river_x(yy): return min(river, key=lambda p: abs(p[1] - yy))[0]
H3 = [h[:] for h in c12['houses3']]; d12n = len(H3)
roof_seq = [h[2] for h in c12['houses3'][:c12['day3_count']]]
day12 = H3[c12['day11_count']:]
new13 = []
for r in c12['rows12']:
    on_row = [math.atan2(h[1], h[0]) % (2 * math.pi) for h in day12 if abs(math.hypot(h[0], h[1]) - r) < 2]
    n = math.floor(2 * math.pi * r / 18.5); st = 2 * math.pi / n
    a = max(on_row); added = 0
    while added < 100:
        a += st; x, y = math.cos(a) * r, math.sin(a) * r
        if min(angd(a, g) for g in G) * r < 26 or abs(x - river_x(y)) < 60: continue
        new13.append([round(x, 1), round(y, 1)]); H3.append([round(x, 1), round(y, 1), roof_seq[len(H3) % len(roof_seq)]]); added += 1
assert len(new13) == 200

# ------------------------------------------------------------ the school of magic
SX, SY = 3000.0, -640.0
RW = 440                                                                              # curtain wall radius (towers on it)
NT = 12                                                                               # wall towers
TOWERS = []
for k in range(NT):
    a = math.pi / 2 + (k + 0.5) / NT * 2 * math.pi                                    # gate (south, +y) falls between towers 11 and 0
    TOWERS.append({'x': round(SX + math.cos(a) * RW, 1), 'y': round(SY + math.sin(a) * RW * 0.82, 1), 'r': 24, 'h': 118, 'k': k})
GATE = {'x': SX, 'y': SY + RW * 0.82, 'w': 64, 'h': 92, 'tr': 32, 'th': 150}
MOAT = {'x': SX, 'y': SY, 'rx': RW + 58, 'ry': RW * 0.82 + 58, 'w': 30}
HALL = {'x0': SX - 120, 'x1': SX + 120, 'y0': SY - 150, 'y1': SY - 40, 'h': 92, 'roof': 52, 'dome': {'x': SX, 'y': SY - 95, 'r': 62, 'base': 120}}
SPIRES = [
    {'id': 'great', 'x': SX, 'y': SY - 250, 'r': 42, 'h': 340, 'roof': 120, 'crystal': 1},
    {'id': 'nw', 'x': SX - 175, 'y': SY - 215, 'r': 28, 'h': 255, 'roof': 90},
    {'id': 'ne', 'x': SX + 175, 'y': SY - 215, 'r': 28, 'h': 255, 'roof': 90},
    {'id': 'w', 'x': SX - 205, 'y': SY - 60, 'r': 30, 'h': 200, 'roof': 80},
    {'id': 'e', 'x': SX + 205, 'y': SY - 60, 'r': 30, 'h': 200, 'roof': 80},
    {'id': 'sw', 'x': SX - 300, 'y': SY + 120, 'r': 22, 'h': 165, 'roof': 66},
    {'id': 'se', 'x': SX + 300, 'y': SY + 120, 'r': 22, 'h': 165, 'roof': 66},
]
BRIDGES = [['great', 'nw', 190], ['great', 'ne', 190], ['nw', 'w', 140], ['ne', 'e', 140]]
WINGS = [
    {'id': 'library', 'x0': SX - 330, 'x1': SX - 200, 'y0': SY - 10, 'y1': SY + 70, 'h': 64, 'roof': 34},
    {'id': 'dorms', 'x0': SX + 200, 'x1': SX + 330, 'y0': SY - 10, 'y1': SY + 70, 'h': 64, 'roof': 34},
]
COURT = {'x': SX, 'y': SY + 160, 'r': 92}
FORGES = [[SX - 110, SY + 300], [SX + 120, SY + 290], [SX + 360, SY - 200], [SX + 150, -185]]
# build order (0..1): walls and wall towers first, then the gatehouse, the hall, the spires, the wings, the bridges, the dome
order = {}
for k in range(NT): order[f't{k}'] = 0.02 + 0.30 * k / NT
order['gate'] = 0.30; order['hall'] = 0.40; order['dome'] = 0.95
for i, s in enumerate(SPIRES): order[s['id']] = 0.48 + 0.04 * i
for i, w in enumerate(WINGS): order[w['id']] = 0.62 + 0.04 * i
for i, b in enumerate(BRIDGES): order[f'b{i}'] = 0.78 + 0.01 * i
SCHOOL = {'x': SX, 'y': SY, 'rw': RW, 'towers': TOWERS, 'gate': GATE, 'moat': MOAT, 'hall': HALL, 'spires': SPIRES, 'bridges': BRIDGES, 'wings': WINGS,
          'court': COURT, 'forges': FORGES, 'order': order, 'avenue': [[SX, GATE['y'] + 90], [SX, 20]], 'wall_h': 72}

# ------------------------------------------------------------ trees: clear the school (and moat), the avenue and the new houses
def keep(t):
    if ((t[0] - SX) / (RW + 140)) ** 2 + ((t[1] - SY) / (RW * 0.82 + 140)) ** 2 < 1: return False
    if abs(t[0] - SX) < 60 and SY + RW * 0.82 < t[1] < 40: return False
    if any(abs(t[0] - h[0]) < 30 and abs(t[1] - h[1]) < 30 for h in new13): return False
    r, a = math.hypot(t[0], t[1]), math.atan2(t[1], t[0])
    return not (2340 < r < 2466 and any(angd(a, math.atan2(h[1], h[0])) < 0.012 for h in new13[::4]))
trees = [t for t in c12['trees'] if keep(t)]
print('trees removed', len(c12['trees']) - len(trees))

# ------------------------------------------------------------ the elves' school, inside the great tree (interior set)
EX, EY = 50000.0, 0.0
ELFS = {'x': EX, 'y': EY, 'r': 300, 'heart': {'x': EX, 'y': EY - 40, 'r': 54, 'h': 420},
        'rings': [[EX, EY - 40, 120 + 34 * k] for k in range(4)], 'elder': [EX, EY + 40]}

c13 = dict(c12); c13.update({'houses3': H3, 'day12_count': d12n, 'trees': trees, 'r_out': max(c12['r_out'], 2440)})
json.dump(c13, open(D('c13.json'), 'w'), separators=(',', ':'))
day13 = {'day': 13, 'subscribers': 22400, 'subscribers_new': 200, 'villagers': 21241, 'houses': 21805, 'dead': 0, 'dragonDays': 87, 'rules': 5,
         'school': SCHOOL, 'elfschool': ELFS, 'houses_outside': len(new13),
         'credits': {'comment': '@_0nlyforlrd', 'likes': 86,
                     'text': 'Day 12 build the biggest university like hogwarts and it teaches supreme magic with the help of dwarves and as the university has been built it contact other universities in the world like the university of elves and help each others in everything by i mean everything like technology, magic'}}
json.dump(day13, open(D('day13.json'), 'w'), indent=1)
print('houses', len(new13), new13[0], new13[-1])
