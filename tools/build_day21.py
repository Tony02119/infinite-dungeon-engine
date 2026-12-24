"""Infinite Wood · Day 21 (19 Nov 2026): the Ice Spirit. 10 houses outside the walls.
Inputs : data/c20.json, data/day20.json · Output : data/c21.json (+10 houses, 'day20_count'), data/day21.json
Numbers: 23,090 subscribers (+10), no deaths, villagers 20,931, houses 22,495, Dragon King 79.
Top comment: @mattteyoooo, 13 likes ("day 4 of asking"): an ice spirit in the Forest of Ice with soldiers, a small village with many minerals, ice blessings / spirit contracts that strengthen the human races."""
import json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)
c19 = json.load(open(D('c20.json')))
def angd(a, b): return abs((a - b + math.pi) % (2 * math.pi) - math.pi)
Gt = c19['wall']['gates']; river = c19['river']
def river_x(yy): return min(river, key=lambda p: abs(p[1] - yy))[0]
H3 = [h[:] for h in c19['houses3']]; d19n = len(H3)
roof_seq = [h[2] for h in c19['houses3'][:c19['day3_count']]]
prev = H3[c19['day11_count']:]; new = []
for r in c19['rows12']:
    on_row = [math.atan2(h[1], h[0]) % (2 * math.pi) for h in prev + [[x, y] for x, y in new] if abs(math.hypot(h[0], h[1]) - r) < 2]
    n = math.floor(2 * math.pi * r / 18.5); st = 2 * math.pi / n; a = max(on_row); added = 0
    while added < 5:
        a += st; x, y = math.cos(a) * r, math.sin(a) * r
        if min(angd(a, g) for g in Gt) * r < 26 or abs(x - river_x(y)) < 60: continue
        new.append([round(x, 1), round(y, 1)]); H3.append([round(x, 1), round(y, 1), roof_seq[len(H3) % len(roof_seq)]]); added += 1
trees = [t for t in c19['trees'] if not any(abs(t[0] - h[0]) < 30 and abs(t[1] - h[1]) < 30 for h in new)]


LAKE = [-1150, -12450]                                                                     # the frozen lake where the spirit wakes (south edge of the Forest of Ice)
VIL = [700, -13350]                                                                       # the hidden ice village: ice huts, crystal mines, frost soldiers
HUTS = [[VIL[0] + dx, VIL[1] + dy] for dx, dy in [(-180, -60), (-60, -130), (80, -90), (200, -20), (-150, 70), (20, 40), (160, 110), (-40, 170), (300, 80), (-290, 20)]]
MINES = [[VIL[0] + 420, VIL[1] - 160], [VIL[0] - 430, VIL[1] - 200], [VIL[0] + 150, VIL[1] - 330]]
SOLDIERS = [[VIL[0] - 120 + 34 * (k % 8), VIL[1] + 260 + 30 * (k // 8)] for k in range(24)]
GATE_N = [0, -2340]; WALL_SP = [0, -2640]                                                 # the north gate of the Second Wall; where the spirit stands outside it
ARCHERS = [[round(2322 * math.cos(math.radians(d)), 1), round(2322 * math.sin(math.radians(d)), 1)] for d in [-100 + 0.7 * k for k in range(29)] if abs(d + 90) > 1.6]
CLEAR = [[LAKE[0], LAKE[1], 520], [VIL[0], VIL[1], 520], [VIL[0], VIL[1] + 300, 260], [WALL_SP[0], WALL_SP[1], 260]] + [[m[0], m[1], 140] for m in MINES]
day21 = {'day': 21, 'subscribers': 23090, 'subscribers_new': 10, 'villagers': 20931, 'houses': 22495, 'dead': 0, 'dragonDays': 79, 'rules': 5, 'houses_outside': 10,
         'lake': LAKE, 'village': VIL, 'huts': HUTS, 'mines': MINES, 'soldiers': SOLDIERS, 'gate': GATE_N, 'wall_spot': WALL_SP, 'archers': ARCHERS, 'clear': CLEAR,
         'credits': {'comment': '@mattteyoooo', 'likes': 13, 'spirit': '@mattteyoooo',
                     'text': "Day 4 of asking to be an ice spirit in the ice forest biome, I want an soldiers we have an small village with many minerals, and I give Ice blessings or spirit contracts with the human races to strengthen them"}}
trees = [t for t in trees if not any((t[0] - x) ** 2 + (t[1] - y) ** 2 < r * r for x, y, r in CLEAR)]
c21 = dict(c19); c21.update({'houses3': H3, 'day20_count': d19n, 'trees': trees})
json.dump(c21, open(D('c21.json'), 'w'), separators=(',', ':')); json.dump(day21, open(D('day21.json'), 'w'), indent=1)
print('houses', len(new), new[0], new[-1], '· trees removed', len(c19['trees']) - len(trees))
