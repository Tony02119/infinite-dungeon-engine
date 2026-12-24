"""Infinite Wood · Day 5 world (2 Nov 2026), same generator rules as Day 3 and Day 4 (see tools/build_day4.py).

Inputs : data/c4.json (world at the end of Day 4)
Output : data/c5.json  -- houses3 = Day 3 + Day 4 + Day 5 houses ('day4_count' marks where Day 5 starts),
                          one more field band, r_out pushed out, forest cleared to r_out + 35
         data/day5.json -- the two bars in the cleared south, stone upgrades, counters, credits

Day 5 numbers (from the producer): 17,000 subscribers -> 1,600 new houses (15,400 at the end of Day 4).
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)
c4 = json.load(open(D('c4.json')))
wd = json.load(open(D('wd.json')))
NEW = 1600
G = c4['wall']['gates']
river = c4['river']


def angd(a, b):
    return abs((a - b + math.pi) % (2 * math.pi) - math.pi)


def river_x(yy):
    return min(river, key=lambda p: abs(p[1] - yy))[0]


def keep(a, r):
    x, y = math.cos(a) * r, math.sin(a) * r
    return min(angd(a, g) for g in G) * r >= 13.5 and abs(x - river_x(y)) >= 54


houses = [h[:] for h in c4['houses3']]
roof_seq = [h[2] for h in c4['houses3'][:c4['day3_count']]]
d4 = len(houses)
rows4 = c4['rows4']
# the next triple of rows after the last complete Day 4 triple (period 90: +0, +18, +36)
R0 = rows4[-3] + 90
added, rows, k = 0, [], 0
while added < NEW:
    r = R0 + 18 * k
    n = math.floor(2 * math.pi * r / 18.5); st = 2 * math.pi / n
    for j in range(n):
        if added >= NEW:
            break
        a = (st * 0.5 * (k % 2) + j * st) % (2 * math.pi)
        if keep(a, r):
            houses.append([round(math.cos(a) * r, 1), round(math.sin(a) * r, 1), roof_seq[len(houses) % len(roof_seq)]]); added += 1
    rows.append(r); k += 1

# a new field band 3 after the last row (same rule as the last Day 4 band)
fields = [f[:] for f in c4['fields']]
r0 = rows[-1] + 3; r1 = r0 + 30; rm = (r0 + r1) / 2; n = math.floor(2 * math.pi * rm / 70); st = 2 * math.pi / n; w = 0.9 * st; j = 0
for s in range(n):
    a0 = (0.37 * st + s * st) % (2 * math.pi); a1 = a0 + w
    if all(keep(a0 + u * w, r) for u in (0, 0.5, 1) for r in (r0, r1)):
        fields.append([float(r0), float(r1), round(a0, 4), round(a1, 4), (3 + 2 * j) % 5, 1 - j % 2]); j += 1
r_out = r1

# ------------------------------------------------------------ the two bars in the cleared south (burned on Day 2, lawn since Day 4)
CLUE = [130.0, 2186.0]   # a second giant print at the forest edge, south of the new ring (episode clue, ~0.5 s)
BARS = [
    {'id': 'west', 'x': -470.0, 'y': 905.0, 'w': 118.0, 'd': 74.0, 'h': 30.0, 'by': '@walczakcolin', 'roof': [0.62, 0.20, 0.16], 'sign': 'left'},
    {'id': 'east', 'x': 480.0, 'y': 885.0, 'w': 118.0, 'd': 74.0, 'h': 30.0, 'by': '@tobias_rs123', 'roof': [0.22, 0.42, 0.30], 'sign': 'right'},
]


def clear_tree(t):
    x, y, r = t[0], t[1], t[2]
    rr = math.hypot(x, y)
    if c4['r_out'] + 20 <= rr < r_out + 35:
        return False                       # cut for the new ring
    for b in BARS:
        if abs(x - b['x']) < b['w'] / 2 + 46 and abs(y - b['y']) < b['d'] / 2 + 56:
            return False                   # cut for the bars and their yards
    if math.hypot(x - CLUE[0], y - CLUE[1]) < 44 + r * 0.5:
        return False
    if len(t) > 6 and t[6] and any(math.hypot(x - b['x'], y - b['y']) < 270 for b in BARS):
        return False                       # the last charred trees around the bars are cleared
    for (kx, ky), rad in ((wd['day2']['kitchen'], 40), (wd['day2']['forge'], 36)):
        if abs(x - kx) < rad + r * 0.4 and -34 < y - ky < 40 + r * 0.4:
            return False                   # room for the bigger stone kitchen and forge
    return True


trees = [t for t in c4['trees'] if clear_tree(t)]
# the goblin path started at the old edge of the clearing: move its first point out
gob = dict(c4['goblin']); gob['path'] = [[0, r_out]] + [p for p in gob['path'] if p[1] > r_out + 20]

c5 = dict(c4)
c5.update({'houses3': houses, 'day4_count': d4, 'fields': fields, 'r_out': r_out, 'trees': trees, 'rows5': rows, 'band5': [r0, r1], 'goblin': gob})
json.dump(c5, open(D('c5.json'), 'w'), separators=(',', ':'))

day5 = {
    'day': 5, 'subscribers': 17000, 'subscribers_new': NEW, 'villagers': 14591 + NEW, 'houses': 14805 + NEW, 'dead': 0,
    'dragonDays': 95, 'rules': 5,
    'bars': BARS,
    'stone': ['wall', 'gates', 'towers', 'founder', 'forge', 'kitchen', 'camp'],
    'clue': {'print2': CLUE},   # a second giant print, at the forest edge south of the new ring (episode clue)
    'credits': {'comment': '@walczakcolin & @tobias_rs123', 'likes': 242, 'bar_west': '@walczakcolin', 'bar_east': '@tobias_rs123'},
}
json.dump(day5, open(D('day5.json'), 'w'), separators=(',', ':'))
print(f'Day 5 houses added {added} (total small houses {len(houses)}), rows {rows}, band {r0}..{r1}, fields {len(fields)}, trees {len(trees)} (was {len(c4["trees"])})')
