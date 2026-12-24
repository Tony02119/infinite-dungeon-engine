"""Infinite Wood · Day 9 world (6 Nov 2026): 400 houses and the SECOND RING OF WALLS around everything.

Inputs : data/c8.json, data/day8.json
Output : data/c9.json  -- + 400 Day 9 houses ('day8_count'), the forest cleared up to the new wall, r_out pushed out, 'wall2'
         data/day9.json -- numbers, credits, the second wall (radius, gates, towers, water gates), the ballistas

Numbers (from the producer): 20,200 subscribers -> 400 new houses (19,800 at the end of Day 8). No deaths. Dragon King 91.
Top comment: @_verena.schi_, 207 likes: "Lets build a second Ring of walls". Ballistas: @rudradei (2 at each gate).
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)
c8 = json.load(open(D('c8.json')))
NEW = 400
G = c8['wall']['gates']; river = c8['river']


def angd(a, b): return abs((a - b + math.pi) % (2 * math.pi) - math.pi)
def river_x(yy): return min(river, key=lambda p: abs(p[1] - yy))[0]
def keep(a, r):
    x, y = math.cos(a) * r, math.sin(a) * r
    if x > 1100 and abs(y) < 40: return False
    return min(angd(a, g) for g in G) * r >= 13.5 and abs(x - river_x(y)) >= 54


houses = [h[:] for h in c8['houses3']]
roof_seq = [h[2] for h in c8['houses3'][:c8['day3_count']]]
d8n = len(houses)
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


r_last = c8['rows8'][-1]                                            # 2266, started on Day 8
fill(r_last, (2 * math.pi / math.floor(2 * math.pi * r_last / 18.5)) * 0.5, a_start); rows.append(r_last)
assert added == NEW, added

# ------------------------------------------------------------ the second ring of walls
R2 = 2340.0
W1 = c8['wall']
# water gates where the river crosses the new ring
def cross(sign):
    best = None
    for p in river:
        r = math.hypot(p[0], p[1])
        if (p[1] > 0) == (sign > 0) and (best is None or abs(r - R2) < best[0]): best = (abs(r - R2), math.atan2(p[1], p[0]))
    return round(best[1], 4)
water2 = [cross(-1), cross(1)]
towers2 = []
n_t = 48
for k in range(n_t):
    a = (-math.pi + 2 * math.pi * (k + 0.5) / n_t)
    if min(angd(a, g) for g in G) < 0.05 or min(angd(a, w) for w in water2) < 0.05: continue
    towers2.append([round(a, 4), 0])
WALL2 = {'r': R2, 'h': W1['h'], 'gates': W1['gates'], 'main': W1['main'], 'gate_half': W1['gate_half'], 'water': water2, 'towers': towers2, 'tower_h': W1['tower_h']}
BALL = [[g, sd] for g in W1['gates'] for sd in (-1, 1)]                 # two ballistas per gate, on the wall walk either side

r_out = 2420
trees = [t for t in c8['trees'] if math.hypot(t[0], t[1]) >= r_out + 20 or math.hypot(t[0], t[1]) < c8['r_out'] - 400]
c9 = dict(c8)
c9.update({'houses3': houses, 'day8_count': d8n, 'r_out': r_out, 'trees': trees, 'rows9': rows, 'wall2': WALL2})
json.dump(c9, open(D('c9.json'), 'w'), separators=(',', ':'))
day9 = {'day': 9, 'subscribers': 20200, 'subscribers_new': 400, 'villagers': 19391, 'houses': 19605, 'dead': 0, 'dragonDays': 91, 'rules': 5,
        'wall2': WALL2, 'ballistas': BALL,
        'credits': {'comment': '@_verena.schi_', 'likes': 207, 'text': 'Lets build a second Ring of walls', 'ballistas': '@rudradei'}}
json.dump(day9, open(D('day9.json'), 'w'), indent=1)
print('Day 9 houses', added, 'rows', rows, 'wall2 r', R2, 'towers', len(towers2), 'water', water2, 'trees', len(trees))
