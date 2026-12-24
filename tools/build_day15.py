"""Infinite Wood · Day 15 (13 Nov 2026): the world gets 3-4x bigger (new biomes), the Rot King and his tide of toxic rats attack from the west,
the magic archers (elves + villagers) answer the top comment. 100 houses outside the walls.

Inputs : data/c14.json, data/day7.json, data/day12.json, data/day13.json, data/day14.json
Output : data/c15.json  -- + 100 houses ('day14_count')
         data/day15.json -- numbers, credits, the biomes (lobes), the occupancy grid of the old world, the swamp lair, the tide path,
                            the expedition's way home, the destroyed west, the battle places

Numbers: 22,600 subscribers (+100); 1,000 dead (60 soldiers of the expedition + 940 in the west; decided by Claude, the producer set the cap at 1/10);
villagers 21,341 + 100 - 1,000 = 20,441; houses 22,005 (the counter is not lowered for destroyed houses, as on Day 6); Dragon King 85.
Top comment: @lmoffat2025, 26 likes.
"""
import json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)
J = lambda n: json.load(open(D(n)))
c14, d7, d12, d13, d14 = J('c14.json'), J('day7.json'), J('day12.json'), J('day13.json'), J('day14.json')
def angd(a, b): return abs((a - b + math.pi) % (2 * math.pi) - math.pi)

# ------------------------------------------------------------ 100 houses outside the walls: continue the two rows (50 each), north side
G = c14['wall']['gates']; river = c14['river']
def river_x(yy): return min(river, key=lambda p: abs(p[1] - yy))[0]
H3 = [h[:] for h in c14['houses3']]; d14n = len(H3)
roof_seq = [h[2] for h in c14['houses3'][:c14['day3_count']]]
prev = H3[c14['day11_count']:]; new15 = []
for r in c14['rows12']:
    on_row = [math.atan2(h[1], h[0]) % (2 * math.pi) for h in prev if abs(math.hypot(h[0], h[1]) - r) < 2]
    n = math.floor(2 * math.pi * r / 18.5); st = 2 * math.pi / n; a = max(on_row); added = 0
    while added < 50:
        a += st; x, y = math.cos(a) * r, math.sin(a) * r
        if min(angd(a, g) for g in G) * r < 26 or abs(x - river_x(y)) < 60: continue
        new15.append([round(x, 1), round(y, 1)]); H3.append([round(x, 1), round(y, 1), roof_seq[len(H3) % len(roof_seq)]]); added += 1
trees = [t for t in c14['trees'] if not any(abs(t[0] - h[0]) < 30 and abs(t[1] - h[1]) < 30 for h in new15)]

# ------------------------------------------------------------ occupancy of the old world (cells of 250): where real trees or places already are
OX0, OY0, CELL, OW, OH = -4000, -10000, 250, 84, 62
occ = [[0] * OW for _ in range(OH)]; plc = [[0] * OW for _ in range(OH)]
def mark(x, y):
    i, j = int((x - OX0) // CELL), int((y - OY0) // CELL)
    if 0 <= i < OW and 0 <= j < OH: occ[j][i] = 1
for t in c14['trees']: mark(t[0], t[1])
for t in d12['elves']['trees'] + d12['elves']['wild']: mark(t['x'], t['y'])
def disc(x, y, r):
    for j in range(OH):
        for i in range(OW):
            cx, cy = OX0 + (i + 0.5) * CELL, OY0 + (j + 0.5) * CELL
            if math.hypot(cx - x, cy - y) < r + CELL * 0.6: occ[j][i] = 1; plc[j][i] = 1
def corridor(path, w):
    for (x0, y0), (x1, y1) in zip(path, path[1:]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / 100))
        for k in range(n + 1): disc(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n, w)
disc(0, 0, 2560); disc(5940, -5940, 2800); disc(14000, -600, 1800); disc(-760, -4150, 760); disc(-3150, 165, 300); disc(3000, -640, 620)
for p in d12['north']['peaks']: disc(p[0], p[1], p[2])
disc(0, -5420, 900); disc(-340, 2800, 800)
corridor(d12['north']['road'], 90); corridor(d12['ne']['road'], 90); corridor(d14['road'], 90); corridor([p[:2] for p in d7['road']], 90)
corridor([[-3400, 160], [-2800, 0], [-2340, 0]], 90)
OCC = {'x0': OX0, 'y0': OY0, 'cell': CELL, 'w': OW, 'h': OH, 'rows': [''.join(map(str, r)) for r in occ], 'prows': [''.join(map(str, r)) for r in plc]}

# ------------------------------------------------------------ the biomes: id, name, lobes [x, y, r]
BIOMES = [
    {'id': 1, 'key': 'swamp', 'name': 'THE SWAMP', 'lobes': [[-7500, 300, 3600], [-10500, -1500, 3200], [-9500, 3200, 3000], [-5600, 2500, 1700]]},
    {'id': 2, 'key': 'black', 'name': 'THE BLACK FOREST', 'lobes': [[-11500, -9500, 4200], [-8500, -13500, 3400], [-14000, -6500, 2600], [-12500, -18000, 3000]]},
    {'id': 3, 'key': 'ice', 'name': 'THE FOREST OF ICE', 'lobes': [[0, -14000, 5000], [-4500, -18500, 4200], [4500, -18000, 4400], [0, -23000, 4200]]},
    {'id': 4, 'key': 'blood', 'name': 'THE FOREST OF BLOOD', 'lobes': [[1000, 11000, 5000], [-4500, 9200, 3200], [6500, 9800, 3400], [1500, 16000, 3800]]},
    {'id': 5, 'key': 'canyon', 'name': 'THE CANYONS', 'lobes': [[21000, -1500, 4400], [23500, 2500, 3200], [19800, -5600, 2600]]},
    {'id': 6, 'key': 'stone', 'name': 'THE FOREST OF STONE', 'lobes': [[19500, 10500, 4000], [15500, 8400, 2400], [20500, 16500, 3000]]},
    {'id': 7, 'key': 'miracle', 'name': 'THE MIRACLE FOREST', 'lobes': [[13500, -13500, 3800], [16000, -10000, 2500], [12000, -18500, 2600]]},
    {'id': 8, 'key': 'celeste', 'name': 'THE CELESTIAL FOREST', 'lobes': [[5000, -31000, 4400], [9500, -27500, 3200], [0, -29500, 2600]]},
    {'id': 9, 'key': 'diamond', 'name': 'THE DIAMOND FOREST', 'lobes': [[3500, 30000, 4400], [-2000, 27500, 2800], [8500, 27000, 2600]]},
    {'id': 10, 'key': 'plain', 'name': 'THE PLAINS', 'lobes': [[-11500, 10000, 3400], [-9500, -25500, 3400], [19500, -21000, 3600], [11000, 18000, 2800], [-10500, 27000, 3200]]},
]
LAIR = [-7200, 400]
TIDE = [[-7200, 400, 320], [-5400, 330, 230], [-3900, 200, 200], [-3150, 165, 300], [-2780, 0, 240], [-2430, 0, 1320], [-2340, 0, 70], [-2120, 0, 470], [-1700, 0, 400], [-1310, 0, 300]]
EXPED = [[14000, 320], [15600, 6200], [11500, 9500], [6500, 8600], [1500, 8300], [-3500, 7600], [-6800, 5200], [-7900, 2600], [-7350, 1050]]
BLACK_SPOT = [-10400, -7600]

# ------------------------------------------------------------ the destroyed west
def zone(x, y):
    r, a = math.hypot(x, y), math.degrees(math.atan2(y, x)) % 360
    if r > 2360 and 150 <= a <= 215: return 'A'
    if 1300 < r < 2338 and abs(a - 180) <= 12: return 'B'
    return None
allh = [h[:2] for h in c14['houses3']] + [h[:2] for h in c14['houses2']]
nA = sum(1 for h in allh if zone(*h) == 'A'); nB = sum(1 for h in allh if zone(*h) == 'B')

day15 = {'day': 15, 'subscribers': 22600, 'subscribers_new': 100, 'villagers': 20441, 'houses': 22005, 'dead': 1000, 'dead_expedition': 60, 'dead_west': 940,
         'dragonDays': 85, 'rules': 5, 'houses_outside': 100, 'destroyed': {'outside_walls': nA, 'between_walls': nB, 'total': nA + nB, 'rule': 'A: r > 2360 and angle 150..215 deg; B: 1300 < r < 2338 and |angle - 180| <= 12 deg'},
         'bounds': [-18000, 27000, -36000, 35500], 'occ': OCC, 'biomes': BIOMES, 'lair': LAIR, 'tide': TIDE, 'expedition': EXPED, 'black_spot': BLACK_SPOT,
         'mine': [-3150, 165], 'gate2': [-2340, 0], 'gate1': [-1248, 0], 'king_end': [-1720, -6],
         'credits': {'comment': '@lmoffat2025', 'likes': 26, 'text': 'Day 9 of asking for more archers that can infuse magic into there arrows and make the arrows grow larger. Also have fire and lightning arrows.'}}
c15 = dict(c14); c15.update({'houses3': H3, 'day14_count': d14n, 'trees': trees})
json.dump(c15, open(D('c15.json'), 'w'), separators=(',', ':')); json.dump(day15, open(D('day15.json'), 'w'), separators=(',', ':'))
print('houses', len(new15), new15[0], new15[-1], '· destroyed A', nA, 'B', nB, '· occupied cells', sum(map(sum, occ)), 'of', OW * OH)
