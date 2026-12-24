"""Infinite Wood · Day 11 (8 Nov 2026): 700 houses, the Arena south-west of the south gate (west of the river), the Royal Army.

Inputs : data/c10.json
Output : data/c11.json  -- + 700 Day 11 houses ('day10_count'), trees cleared around the arena
         data/day11.json -- numbers, credits, the arena geometry, the road from the south gate, the cage in the hidden hall

Numbers: 22,000 subscribers -> 700 new houses (21,300 at the end of Day 10). No deaths. Dragon King 89.
Top comment: @004488bin ("Bin"), 156 likes: a royal army of 1,000. Second in command: @crainee27.
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)
c10 = json.load(open(D('c10.json')))
NEW = 700
G = c10['wall']['gates']; river = c10['river']


def angd(a, b): return abs((a - b + math.pi) % (2 * math.pi) - math.pi)
def river_x(yy): return min(river, key=lambda p: abs(p[1] - yy))[0]
def keep(a, r):
    x, y = math.cos(a) * r, math.sin(a) * r
    if x > 1100 and abs(y) < 40: return False
    return min(angd(a, g) for g in G) * r >= 13.5 and abs(x - river_x(y)) >= 54


houses = [h[:] for h in c10['houses3']]
roof_seq = [h[2] for h in c10['houses3'][:c10['day3_count']]]
d10n = len(houses)
occupied = {(round(h[0]), round(h[1])) for h in houses}
last = houses[-1]; a_start = math.atan2(last[1], last[0]) % (2 * math.pi)
added, rows = 0, []


def fill(r, phase, from_angle):
    global added
    n = math.floor(2 * math.pi * r / 18.5); st = 2 * math.pi / n
    slots = sorted(((phase + j * st) % (2 * math.pi)) for j in range(n))
    slots = [a for a in slots if a > from_angle] + [a for a in slots if a <= from_angle]
    for a in slots:
        if added >= NEW: return
        x, y = round(math.cos(a) * r, 1), round(math.sin(a) * r, 1)
        if keep(a, r) and (round(x), round(y)) not in occupied:
            houses.append([x, y, roof_seq[len(houses) % len(roof_seq)]]); occupied.add((round(x), round(y))); added += 1


for r in [2302, 2320]:                                                               # finish row 2302, then the last row before the second wall
    if added >= NEW: break
    fill(r, (2 * math.pi / math.floor(2 * math.pi * r / 18.5)) * (0.5 if r == 2302 else 0), a_start); rows.append(r)
assert added == NEW, added

# ------------------------------------------------------------ the arena: south-west of the south gate, west of the river
AX, AY = -380.0, 735.0                                                              # on the lawn just north of the market and the tavern (market at -210,905)
RX, RY, TW, TH = 95, 60, 20, 10
ARENA = {'x': AX, 'y': AY, 'rx': RX, 'ry': RY, 'tiers': 3, 'tier_w': TW, 'tier_h': TH,
         'gates': {'west': [AX - RX - 3 * TW - 5, AY], 'east': [AX + RX + 3 * TW + 5, AY]},
         'balcony': [AX, AY - RY - 3 * TW - 3], 'grate': [AX, AY + RY - 8],
         'palisade_r': [RX + 3 * TW + 30, RY + 3 * TW + 30], 'palisade': 0, 'clear': 200}
SOUTH_GATE = [0.0, 2340.0]
ROAD = []
CLEAR_R = 190
trees = [t for t in c10['trees'] if math.hypot(t[0] - AX, t[1] - AY) > CLEAR_R and not any(abs(t[0] - p[0]) < 40 and abs(t[1] - p[1]) < 40 for p in ROAD)]
print('trees removed', len(c10['trees']) - len(trees))

c11 = dict(c10)
c11.update({'houses3': houses, 'day10_count': d10n, 'trees': trees, 'rows11': rows, 'arena': ARENA})
json.dump(c11, open(D('c11.json'), 'w'), separators=(',', ':'))

day11 = {'day': 11, 'subscribers': 22000, 'subscribers_new': 700, 'villagers': 21191, 'houses': 21405, 'dead': 0, 'dragonDays': 89, 'rules': 5,
         'arena': ARENA, 'road': ROAD, 'south_gate': SOUTH_GATE, 'cage': [40000 + 168, 10],
         'credits': {'comment': '@004488bin', 'name': 'Bin', 'likes': 156, 'text': 'I want to make royal army of 1000 and be leader of that', 'second': '@crainee27', 'winners': 312}}
json.dump(day11, open(D('day11.json'), 'w'), indent=1)
print('Day 11 houses', added, 'rows', rows)
