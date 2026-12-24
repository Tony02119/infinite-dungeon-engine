"""Infinite Wood · Day 12 (9 Nov 2026): 200 houses rebuilt on the burned plots of Day 2, the dragon hunt in the north, the city of the elves.

Inputs : data/c11.json
Output : data/c12.json  -- 200 Day 2 burned plots rebuilt ('rebuilt12'), forest extended north and north-east
         data/day12.json -- numbers, credits, the north road and dragon valley (cliff, cave, peaks, tracks, bones),
                            the north-east road (river, ford, hills) and the city of the elves (giant trees, bridges, gate)

Numbers: 22,200 subscribers (+200). 350 dead (the Royal Army detachment, Bin among them). Villagers 21,391 - 350 = 21,041. Houses 21,605. Dragon King 88.
Top comment: @004488bin, 128 likes: "Tame Dragons for Royal Army and I will make it My Mount".
The city of the elves: north-east, 3/5 of the distance to the dwarves (14,000) -> 8,400 from the founder's cabin.
"""
import json, math, os, random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)
c11 = json.load(open(D('c11.json')))
rng = random.Random(12)

# ------------------------------------------------------------ 200 houses OUTSIDE the walls: two new rows just beyond the second wall (west-south-west)
G = c11['wall']['gates']; river = c11['river']
def angd(a, b): return abs((a - b + math.pi) % (2 * math.pi) - math.pi)
def river_x(yy): return min(river, key=lambda p: abs(p[1] - yy))[0]
H3 = [h[:] for h in c11['houses3']]; d11n = len(H3)
roof_seq = [h[2] for h in c11['houses3'][:c11['day3_count']]]
ROWS12 = [2384, 2406]; A0 = math.radians(150)                                         # start west-south-west, run clockwise towards the west
new12 = []
for r in ROWS12:
    n = math.floor(2 * math.pi * r / 18.5); st = 2 * math.pi / n; ph = st * 0.5 if r == ROWS12[1] else 0.0
    for j in range(n):
        if len(new12) >= 200 or len(new12) >= 100 * (ROWS12.index(r) + 1): break
        a = (A0 + ph + j * st) % (2 * math.pi); x, y = math.cos(a) * r, math.sin(a) * r
        if min(angd(a, g) for g in G) * r < 26 or abs(x - river_x(y)) < 60: continue
        new12.append([round(x, 1), round(y, 1)]); H3.append([round(x, 1), round(y, 1), roof_seq[len(H3) % len(roof_seq)]])
assert len(new12) == 200, len(new12)
rebuilt = []

# ------------------------------------------------------------ geography
def seg_d(px, py, a, b):
    ax, ay = a; bx, by = b; dx, dy = bx - ax, by - ay; L2 = dx * dx + dy * dy
    u = max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / L2)) if L2 else 0
    return math.hypot(px - ax - u * dx, py - ay - u * dy)
def poly_d(px, py, P): return min(seg_d(px, py, P[i], P[i + 1]) for i in range(len(P) - 1))

NROAD = [[0, -2345], [-30, -2700], [-110, -3100], [-60, -3600], [-150, -4100], [-70, -4600], [0, -5000], [0, -5230]]
VALLEY = {'x': 0, 'y': -5420, 'rx': 820, 'ry': 470}
CLIFF = {'x0': -680, 'x1': 680, 'y': -5860, 'h': 230}
CAVE = {'x': 0, 'y': -5858, 'w': 210, 'h': 175}
PEAKS = [[-380, -6250, 520, 860], [320, -6330, 600, 1040], [-1020, -6150, 460, 700], [1000, -6200, 480, 760], [0, -6700, 700, 1250],
         [-1600, -6000, 420, 600], [1650, -6050, 440, 640], [-700, -6800, 560, 980], [800, -6850, 600, 1060]]
TRACKS = []
for k in range(14):                                                                   # four-clawed prints from the cave to the middle of the valley
    y = CAVE['y'] + 70 + k * 34; x = (14 if k % 2 else -14) + 6 * math.sin(k * 0.7)
    TRACKS.append([round(x, 1), round(y, 1), 1 if k % 2 else -1])
BONES = [[round(rng.uniform(-420, 420), 1), round(rng.uniform(CAVE['y'] + 60, CAVE['y'] + 360), 1), rng.randrange(4), round(rng.uniform(0, 6.28), 2)] for _ in range(46)]

NE_GATE = [1655, -1655]
ELF = {'x': 5940.0, 'y': -5940.0, 'r': 1750}
gate_dir = (-math.sqrt(0.5), math.sqrt(0.5))
ELF_GATE = [round(ELF['x'] + gate_dir[0] * 1720, 1), round(ELF['y'] + gate_dir[1] * 1720, 1)]
NEROAD = [NE_GATE, [2300, -2350], [2800, -2850], [3150, -3240], [3600, -3640], [4000, -4060], [4380, -4400], ELF_GATE]
RIVER = []                                                                            # a river across the north-east road (from north-west to south-east)
for k in range(60):
    u = k / 59; x = 2050 + u * 2400; y = -4650 + u * 2700
    nx, ny = 0.75, 0.66; m = 70 * math.sin(u * 9.0) + 40 * math.sin(u * 23 + 1)
    RIVER.append([round(x + nx * m, 1), round(y + ny * m, 1)])
FORD = [3150, -3240]
HILLS = [[3420, -3990, 300, 150], [3930, -3420, 330, 170], [3150, -4300, 240, 120], [4320, -3200, 260, 130], [3700, -4450, 200, 110], [4560, -3650, 220, 120]]

# ------------------------------------------------------------ the city of the elves: giant trees, a great tree, towers of living wood, bridges
def poisson(cx, cy, R, mind, tries=4000, fixed=()):
    pts = list(fixed)
    for _ in range(tries):
        a = rng.uniform(0, 2 * math.pi); r = R * math.sqrt(rng.random()); x, y = cx + math.cos(a) * r, cy + math.sin(a) * r
        md = mind(x, y)
        if all(math.hypot(x - p[0], y - p[1]) > max(md, p[2] * 2.2 + 40) for p in pts): pts.append([x, y, 0])
    return pts
def size_at(x, y):                                                                    # trees get bigger towards the great tree
    d = math.hypot(x - ELF['x'], y - ELF['y']) / ELF['r']; return max(0.0, 1 - d)
fixed = [[ELF['x'], ELF['y'], 150]]
P = poisson(ELF['x'], ELF['y'], ELF['r'], lambda x, y: 190 + 90 * (1 - size_at(x, y)), fixed=fixed)
TREES12 = []
for i, (x, y, _) in enumerate(P):
    s = size_at(x, y)
    if i == 0: TREES12.append({'x': ELF['x'], 'y': ELF['y'], 'w': 95, 'h': 980, 'cr': 360, 'type': 'great', 'decks': 5}); continue
    gx, gy = ELF_GATE
    if math.hypot(x - gx, y - gy) < 170 or poly_d(x, y, [ELF_GATE, [ELF['x'], ELF['y']]]) < 70: continue          # keep the avenue from the gate free
    h = 380 + 420 * s + rng.uniform(-40, 60); w = 26 + 26 * s + rng.uniform(-3, 4)
    typ = 'tower' if rng.random() < 0.13 else 'home'
    TREES12.append({'x': round(x, 1), 'y': round(y, 1), 'w': round(w, 1), 'h': round(h), 'cr': round(h * 0.34 + rng.uniform(-10, 20)), 'type': typ,
                    'decks': 2 + (1 if s > 0.45 else 0) + (1 if s > 0.75 else 0), 'seed': rng.randrange(1000)})
# wild giants on the way in (no houses): from 1,750 to 2,700 from the centre, smaller further out
WILD = []
for _ in range(9000):
    a = rng.uniform(0, 2 * math.pi); r = rng.uniform(ELF['r'] + 40, ELF['r'] + 950); x, y = ELF['x'] + math.cos(a) * r, ELF['y'] + math.sin(a) * r
    if poly_d(x, y, NEROAD) < 110 or math.hypot(x - ELF_GATE[0], y - ELF_GATE[1]) < 260: continue
    if all(math.hypot(x - q['x'], y - q['y']) > 170 for q in WILD) and all(math.hypot(x - q['x'], y - q['y']) > 230 for q in TREES12):
        f = 1 - (r - ELF['r']) / 950
        WILD.append({'x': round(x, 1), 'y': round(y, 1), 'w': round(16 + 14 * f, 1), 'h': round(190 + 220 * f), 'cr': round(80 + 90 * f), 'type': 'wild', 'decks': 0, 'seed': rng.randrange(1000)})
    if len(WILD) > 120: break
# bridges: each giant to its 2 nearest giants (houses and towers only)
G = [t for t in TREES12]
BR = set()
for i, a in enumerate(G):
    near = sorted(((math.hypot(a['x'] - b['x'], a['y'] - b['y']), j) for j, b in enumerate(G) if j != i), key=lambda q: q[0])[:2]
    for d, j in near:
        if d < 520: BR.add((min(i, j), max(i, j)))
BRIDGES = [[i, j] for i, j in sorted(BR)]
STREAMS = [[[ELF['x'] - 1500, ELF['y'] - 300], [ELF['x'] - 900, ELF['y'] - 420], [ELF['x'] - 420, ELF['y'] - 160], [ELF['x'] - 160, ELF['y'] + 160], [ELF['x'] + 300, ELF['y'] + 520], [ELF['x'] + 900, ELF['y'] + 700], [ELF['x'] + 1550, ELF['y'] + 560]]]
POND = [ELF['x'] + 380, ELF['y'] + 420, 160, 90]

# ------------------------------------------------------------ normal forest: north corridor and north-east corridor (outside the old forest box)
old_box = (min(t[0] for t in c11['trees']), max(t[0] for t in c11['trees']), min(t[1] for t in c11['trees']), max(t[1] for t in c11['trees']))
def in_old(x, y): return old_box[0] <= x <= old_box[1] and old_box[2] <= y <= old_box[3]
NEW = []
def add_tree(x, y, big=1.0):
    NEW.append([round(x, 1), round(y, 1), round(rng.uniform(11, 19) * big, 2), round(rng.uniform(0.55, 1.0), 3), rng.randrange(36), round(rng.uniform(0, 6.28), 2), 0])
SP = 26
for gy in range(-5300, -2600, SP):                                                    # north
    for gx in range(-1900, 1900, SP):
        x, y = gx + rng.uniform(-9, 9), gy + rng.uniform(-9, 9)
        if in_old(x, y) or math.hypot(x, y) < 2470: continue
        if poly_d(x, y, NROAD) < 85: continue
        if ((x - VALLEY['x']) / VALLEY['rx']) ** 2 + ((y - VALLEY['y']) / VALLEY['ry']) ** 2 < 1.15: continue
        if rng.random() < 0.08: continue
        add_tree(x, y)
for gy in range(-7900, -1500, SP):                                                    # north-east corridor up to the city
    for gx in range(1300, 8200, SP):
        x, y = gx + rng.uniform(-9, 9), gy + rng.uniform(-9, 9)
        if in_old(x, y) or math.hypot(x, y) < 2470: continue
        if seg_d(x, y, NE_GATE, [ELF['x'], ELF['y']]) > 1500 and math.hypot(x - ELF['x'], y - ELF['y']) > 2900: continue
        if poly_d(x, y, NEROAD) < 85 or poly_d(x, y, RIVER) < 42 or math.hypot(x - ELF_GATE[0], y - ELF_GATE[1]) < 170: continue
        if any(math.hypot(x - h[0], y - h[1]) < h[2] * 0.9 for h in HILLS) and rng.random() < 0.75: continue
        dc = math.hypot(x - ELF['x'], y - ELF['y'])
        if dc < ELF['r'] + 60:                                                        # inside the city: sparse low trees between the giants
            if rng.random() < 0.82 or any(math.hypot(x - q['x'], y - q['y']) < q['w'] * 2.2 + 30 for q in TREES12) or poly_d(x, y, STREAMS[0]) < 40: continue
        elif any(math.hypot(x - q['x'], y - q['y']) < q['w'] * 2 + 16 for q in WILD): continue
        if rng.random() < 0.08: continue
        add_tree(x, y, 1.0 + 0.5 * max(0, 1 - abs(dc - ELF['r'] - 400) / 900))
print('new trees', len(NEW), '· giants', len(TREES12), '· wild', len(WILD), '· bridges', len(BRIDGES))

c12 = dict(c11)
A1 = math.atan2(new12[-1][1], new12[-1][0]); AMID = A0 + angd(A0, A1) / 2; AHALF = angd(A0, A1) / 2 + 0.015
def cleared(t):
    r, a = math.hypot(t[0], t[1]), math.atan2(t[1], t[0])
    return (2340 < r < 2466 and angd(a, AMID) <= AHALF) or any(abs(t[0] - h[0]) < 30 and abs(t[1] - h[1]) < 30 for h in new12)
trees12 = [t for t in c11['trees'] + NEW if not cleared(t)]
c12.update({'trees': trees12, 'rebuilt12': rebuilt, 'houses3': H3, 'day11_count': d11n, 'rows12': ROWS12, 'r_out': max(c11['r_out'], 2440)})
json.dump(c12, open(D('c12.json'), 'w'), separators=(',', ':'))
day12 = {'day': 12, 'subscribers': 22200, 'subscribers_new': 200, 'villagers': 21041, 'houses': 21605, 'dead': 350, 'dragonDays': 88, 'rules': 5,
         'north': {'road': NROAD, 'valley': VALLEY, 'cliff': CLIFF, 'cave': CAVE, 'peaks': PEAKS, 'tracks': TRACKS, 'bones': BONES},
         'ne': {'road': NEROAD, 'river': RIVER, 'ford': FORD, 'hills': HILLS, 'gate': NE_GATE},
         'elves': {'x': ELF['x'], 'y': ELF['y'], 'r': ELF['r'], 'gate': ELF_GATE, 'trees': TREES12, 'wild': WILD, 'bridges': BRIDGES, 'streams': STREAMS, 'pond': POND},
         'memorial_candles': 350,
         'credits': {'comment': '@004488bin', 'name': 'Bin', 'likes': 128, 'text': 'Tame Dragons for Royal Army and I will make it My Mount', 'dead': 350}}
json.dump(day12, open(D('day12.json'), 'w'), separators=(',', ':'))
