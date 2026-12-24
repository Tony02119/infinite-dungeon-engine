"""Infinite Wood · Day 6 world (3 Nov 2026).

Inputs : data/c5.json (end of Day 5), data/wd.json
Output : data/c6.json  -- houses3 + 1,300 Day 6 houses ('day5_count' marks where Day 6 starts), a new field band, forest pushed back
         data/day6.json -- the cathedral (@jude_rag), the crushed houses of the west, the third footprint, the caravan road, counters

Day 6 numbers (from the producer): 18,300 subscribers -> 1,300 new houses (17,000 at the end of Day 5). No deaths.
The caravan arrives by the west road. The ring continues where Day 5 stopped (south-west, then west and north): the unfinished
row 2068 is completed first, then the next triple (2122, 2140, ...) is filled from the same angle, so the ring grows westward.
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)
c5 = json.load(open(D('c5.json')))
wd = json.load(open(D('wd.json')))
NEW = 1300
G = c5['wall']['gates']; river = c5['river']; R = c5['wall']['r']


def angd(a, b): return abs((a - b + math.pi) % (2 * math.pi) - math.pi)
def river_x(yy): return min(river, key=lambda p: abs(p[1] - yy))[0]
def keep(a, r):
    x, y = math.cos(a) * r, math.sin(a) * r
    return min(angd(a, g) for g in G) * r >= 13.5 and abs(x - river_x(y)) >= 54


houses = [h[:] for h in c5['houses3']]
roof_seq = [h[2] for h in c5['houses3'][:c5['day3_count']]]
d5 = len(houses)
occupied = {(round(h[0]), round(h[1])) for h in houses}
last = houses[-1]; a_start = math.atan2(last[1], last[0]) % (2 * math.pi)       # where Day 5 stopped (south-west)
added, rows = 0, []


def fill(r, phase, from_angle):
    global added
    n = math.floor(2 * math.pi * r / 18.5); st = 2 * math.pi / n
    slots = sorted(((phase + j * st) % (2 * math.pi)) for j in range(n))
    slots = [a for a in slots if a > from_angle] + [a for a in slots if a <= from_angle]   # start at from_angle, go round
    for a in slots:
        if added >= NEW: return
        x, y = round(math.cos(a) * r, 1), round(math.sin(a) * r, 1)
        if keep(a, r) and (round(x), round(y)) not in occupied:
            houses.append([x, y, roof_seq[len(houses) % len(roof_seq)]]); occupied.add((round(x), round(y))); added += 1


r_last = c5['rows5'][-1]
fill(r_last, 0.0, a_start); rows.append(r_last)                 # 1) finish row 2068 (same grid as Day 5: phase 0 for k = 2)
R0 = c5['rows5'][0] + 90; k = 0
while added < NEW:                                               # 2) next triple, from the same angle so the ring grows westward
    r = R0 + 18 * k; fill(r, (2 * math.pi / math.floor(2 * math.pi * r / 18.5)) * 0.5 * (k % 2), a_start); rows.append(r); k += 1

fields = [f[:] for f in c5['fields']]
r0 = rows[-1] + 3; r1 = r0 + 30; rm = (r0 + r1) / 2; n = math.floor(2 * math.pi * rm / 70); st = 2 * math.pi / n; w = 0.9 * st; j = 0
for s in range(n):
    a0 = (0.61 * st + s * st) % (2 * math.pi); a1 = a0 + w
    if all(keep(a0 + u * w, rr) for u in (0, 0.5, 1) for rr in (r0, r1)):
        fields.append([float(r0), float(r1), round(a0, 4), round(a1, 4), (1 + 2 * j) % 5, 1 - j % 2]); j += 1
r_out = r1

# ------------------------------------------------------------ the cathedral (@jude_rag) on the lawn of the old burned south, between market and hospital
CAT = {'x': -20.0, 'y': 760.0, 'nave_w': 56.0, 'len': 190.0, 'aisle': 22.0, 'trans_w': 128.0, 'trans_d': 42.0, 'trans_y': -50.0, 'h': 48.0, 'tower_h': 104.0, 'spire_h': 200.0}
cat_box = (CAT['x'] - CAT['trans_w'] / 2 - 30, CAT['x'] + CAT['trans_w'] / 2 + 30, CAT['y'] - CAT['len'] / 2 - 50, CAT['y'] + CAT['len'] / 2 + 70)
PRINT3 = [-1286.0, 64.0]                                         # the third footprint, in the mud by the west gate

def clear_tree(t):
    x, y, r = t[0], t[1], t[2]; rr = math.hypot(x, y)
    if c5['r_out'] + 20 <= rr < r_out + 35: return False
    if cat_box[0] < x < cat_box[1] and cat_box[2] < y < cat_box[3]: return False
    if math.hypot(x - PRINT3[0], y - PRINT3[1]) < 30 + r * 0.5: return False
    return True
trees = [t for t in c5['trees'] if clear_tree(t)]

# ------------------------------------------------------------ the west: houses crushed by the trolls (Day 6 houses of the outer rows, around the west road)
crushed = []
for idx in range(d5, len(houses)):
    x, y, _ = houses[idx]; a = math.atan2(y, x) % (2 * math.pi); rr = math.hypot(x, y)
    if 2.86 <= a <= 3.36 and rr > 2100:
        crushed.append([idx, a])
crushed.sort(key=lambda c: -c[1])                                 # the trolls walk south along the ring
crushed_n = [5000 + c[0] for c in crushed]

c6 = dict(c5)
gob = dict(c5['goblin']); gob['path'] = [[0, r_out]] + [p for p in c5['goblin']['path'] if p[1] > r_out + 20]
c6.update({'houses3': houses, 'day5_count': d5, 'fields': fields, 'r_out': r_out, 'trees': trees, 'rows6': rows, 'band6': [r0, r1], 'goblin': gob})
json.dump(c6, open(D('c6.json'), 'w'), separators=(',', ':'))

day6 = {
    'day': 6, 'subscribers': 18300, 'subscribers_new': NEW, 'villagers': 16191 + NEW, 'houses': 16405 + NEW, 'dead': 0,
    'dragonDays': 94, 'rules': 5,
    'cathedral': CAT, 'print3': PRINT3, 'crushed': crushed_n,
    'caravan_road': [[-3100, 150], [-2800, 0], [-2400, -4], [-1763, -8], [-1262, 0]],
    'credits': {'cathedral': '@jude_rag', 'likes': 452},
}
json.dump(day6, open(D('day6.json'), 'w'), separators=(',', ':'))
print(f'Day 6 houses {added}, rows {rows}, band {r0}..{r1}, crushed {len(crushed_n)} houses, trees {len(trees)} (was {len(c5["trees"])})')
xs = [h for h in c5['houses2'] if cat_box[0] < h[0] < cat_box[1] and cat_box[2] < h[1] < cat_box[3]]
print('Day 2 plots under the cathedral:', len(xs), 'burned:', sum(1 for h in xs if h[2]))
