"""Infinite Wood · Day 7 world (4 Nov 2026): the expedition to the east and the dwarf city.

Inputs : data/c6.json, data/day6.json
Output : data/c7.json  -- + 900 Day 7 houses ('day6_count'), a new field band, the forest extended to the east (x 2,750 -> 5,250)
         data/day7.json -- the east road, a river, hills, the chasm and its rope bridge, the mountain, the carved cliff of the dwarf city

Numbers (from the producer): 19,200 subscribers -> 900 new houses (18,300 at the end of Day 6). The expedition: 200 people. No deaths.
The ring continues where Day 6 stopped: row 2140 is completed, then the next triple starts at 2212 (period 90 after 2122).
"""
import json, math, os, random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)
c6 = json.load(open(D('c6.json')))
NEW = 900
G = c6['wall']['gates']; river = c6['river']; R = c6['wall']['r']


def angd(a, b): return abs((a - b + math.pi) % (2 * math.pi) - math.pi)
def river_x(yy): return min(river, key=lambda p: abs(p[1] - yy))[0]
def keep(a, r):
    x, y = math.cos(a) * r, math.sin(a) * r
    return min(angd(a, g) for g in G) * r >= 13.5 and abs(x - river_x(y)) >= 54


houses = [h[:] for h in c6['houses3']]
roof_seq = [h[2] for h in c6['houses3'][:c6['day3_count']]]
d6 = len(houses)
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


r_last = c6['rows6'][-1]                                            # 2140, unfinished
k_last = 2                                                          # +36 row of the 2122 triple
fill(r_last, (2 * math.pi / math.floor(2 * math.pi * r_last / 18.5)) * 0.5 * (k_last % 2), a_start); rows.append(r_last)
R0 = c6['rows6'][1] + 90; k = 0
while added < NEW:
    r = R0 + 18 * k; fill(r, (2 * math.pi / math.floor(2 * math.pi * r / 18.5)) * 0.5 * (k % 2), a_start); rows.append(r); k += 1

fields = [f[:] for f in c6['fields']]
r0 = rows[-1] + 3; r1 = r0 + 30; rm = (r0 + r1) / 2; n = math.floor(2 * math.pi * rm / 70); st = 2 * math.pi / n; w = 0.9 * st; j = 0
for s in range(n):
    a0 = (0.23 * st + s * st) % (2 * math.pi); a1 = a0 + w
    if all(keep(a0 + u * w, rr) for u in (0, 0.5, 1) for rr in (r0, r1)):
        fields.append([float(r0), float(r1), round(a0, 4), round(a1, 4), (2 + 2 * j) % 5, 1 - j % 2]); j += 1
r_out = r1

# ------------------------------------------------------------ the east (v2, 5 Nov 2026: the dwarf city 5x further: x 14,000)
DX = 14000
ROAD = [[1248, 0], [1700, 0], [2250, 12], [2700, 28], [3300, 20], [3700, 0], [4300, -60], [5200, -120], [6100, -60], [6800, 40], [7600, 120], [8500, 60],
        [9600, -40], [10800, 30], [12000, 90], [12800, 60], [13160, 40], [13400, 96], [13620, 190], [13840, 262], [DX, 262], [DX, 214]]
SX = 3700
STREAM = [[SX + 60 * math.sin(y / 420.0) + 25 * math.sin(y / 133.0), y] for y in range(-2400, 2401, 70)]
FORD = [SX + 60 * math.sin(0) + 0, 0]
HILLS = [[6500, -260, 190, 70], [6900, 330, 160, 60], [7300, -200, 150, 55], [7700, 380, 130, 50], [6200, 280, 120, 45], [5600, -420, 140, 50]]   # x, y, r, h
CHASM = {'x0': DX - 260, 'x1': DX + 800, 'y0': 92, 'y1': 200, 'depth': 260}
BRIDGE = {'x': DX, 'y0': 214, 'y1': 84, 'w': 16}
CLIFF = {'x0': DX - 260, 'x1': DX + 260, 'y': 0, 'h': 170}
LEDGE = {'x0': DX - 260, 'x1': DX + 260, 'y0': 0, 'y1': 92}
DOORS = {'x': DX, 'w': 64, 'h': 86}
STATUES = [[DX - 88, 4, 140], [DX + 88, 4, 140]]
# the range: faceted peaks [x, y, r, h]; the city is carved in the foot of the central one
PEAKS_ = [[DX, -470, 470, 520], [DX - 560, -330, 330, 360], [DX + 600, -380, 380, 420], [DX - 950, -620, 400, 380], [DX + 1000, -700, 440, 460],
         [DX - 220, -980, 480, 560], [DX + 420, -1120, 520, 600], [DX - 1300, -330, 280, 240], [DX + 1350, -300, 300, 280], [DX - 680, -1250, 420, 480], [DX + 1150, -1300, 460, 520]]
PEAKS = [[x, y, r, round(h * 1.5)] for x, y, r, h in PEAKS_]
MOUNT = {'x': DX, 'y': -600, 'r': 1500, 'h': 600}
VENTS = [[DX - 200, -300], [DX + 230, -280], [DX - 520, -260], [DX + 560, -300]]

# forest of the east: a jittered grid at the density of the village forest, attributes sampled from it
src = [t for t in c6['trees'] if 2400 <= t[0] < 2750 and 1500 <= abs(t[1]) <= 2800]
rnd = random.Random(707)
east = []
S_ = 25.3; x = 2750.0
while x < 15600:
    y = -2200.0
    while y < 2200:
        t = rnd.choice(src); xx, yy = x + rnd.uniform(-10, 10), y + rnd.uniform(-10, 10)
        if math.hypot(xx, yy) > c6['r_out'] + 160 + 0:
            east.append([round(xx, 1), round(yy, 1), t[2], t[3], t[4], round(rnd.uniform(0, 6.283), 2), 0])
        y += S_
    x += S_


def seg_dist(x, y, P):
    best = 1e9
    for (ax, ay), (bx, by) in zip(P, P[1:]):
        dx, dy = bx - ax, by - ay; L2 = dx * dx + dy * dy or 1; u = max(0, min(1, ((x - ax) * dx + (y - ay) * dy) / L2))
        best = min(best, math.hypot(x - ax - u * dx, y - ay - u * dy))
    return best


def cut_east(t):
    x, y, r = t[0], t[1], t[2]
    if seg_dist(x, y, ROAD) < 26 + r * 0.6: return True
    if seg_dist(x, y, STREAM) < 34 + r * 0.6: return True
    if any(math.hypot(x - hx, y - hy) < hr + 10 for hx, hy, hr, _ in HILLS): return True
    if CHASM['x0'] - 30 < x < CHASM['x1'] + 30 and CHASM['y0'] - 40 < y < CHASM['y1'] + 50: return True
    if any(math.hypot(x - px, y - py) < pr * 1.12 for px, py, pr, _ in PEAKS): return True
    if DX - 420 < x < DX + 420 and -700 < y < 10: return True
    if LEDGE['x0'] - 40 < x < LEDGE['x1'] + 40 and -60 < y < LEDGE['y1'] + 10: return True
    if DX - 240 < x < DX + 100 and 205 < y < 330: return True                                           # the camp by the bridge
    return False


trees = [t for t in c6['trees'] if not (c6['r_out'] + 20 <= math.hypot(t[0], t[1]) < r_out + 35) and not (t[0] > 1700 and seg_dist(t[0], t[1], ROAD) < 22 + t[2] * 0.6)]
trees = [t for t in trees if t[0] <= 2750] + [t for t in east if not cut_east(t)]
box = list(c6['box']); box[1] = 15600

c7 = dict(c6)
c7.update({'houses3': houses, 'day6_count': d6, 'fields': fields, 'r_out': r_out, 'trees': trees, 'rows7': rows, 'band7': [r0, r1], 'box': box})
json.dump(c7, open(D('c7.json'), 'w'), separators=(',', ':'))
day7 = {'day': 7, 'subscribers': 19200, 'subscribers_new': NEW, 'villagers': 17491 + NEW, 'houses': 17705 + NEW, 'dead': 0, 'dragonDays': 93, 'rules': 5,
        'expedition': 200, 'road': ROAD, 'stream': STREAM, 'hills': HILLS, 'chasm': CHASM, 'bridge': BRIDGE, 'cliff': CLIFF, 'ledge': LEDGE,
        'doors': DOORS, 'statues': STATUES, 'mountain': MOUNT, 'vents': VENTS, 'peaks': PEAKS, 'ford': FORD,
        'credits': {'comment': '@shanti.ry22', 'likes': 164, 'captain': 'nora_mascaro', 'rider': '@miandvegas', 'mage': '@dzientonic', 'guards': '@rudradei'}}
json.dump(day7, open(D('day7.json'), 'w'), separators=(',', ':'))
print(f'Day 7 houses {added}, rows {rows}, band {r0}..{r1}, trees {len(trees)} (east {sum(1 for t in trees if t[0] > 2750)})')
