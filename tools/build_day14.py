"""Infinite Wood · Day 14 (12 Nov 2026): 100 houses outside the walls, Denji Heart chosen by the great tree as LEADER OF THE ELF CITY (not king),
the alliance, the road of lanterns from the city of the elves to the school of magic, the old elder leaves with the last page,
the Queen of the elves on her throne of white roots (set at x 60,000).

Inputs : data/c13.json, data/day12.json, data/day13.json
Output : data/c14.json  -- + 100 houses ('day13_count'), trees cleared along the lantern road
         data/day14.json -- numbers, credits, lantern road, Denji's place in the school of the elves, the throne set

Numbers: 22,500 subscribers (+100), no deaths, villagers 21,341, houses 21,905, Dragon King 86.
Top comment: @iaco.guidi__11, 77 likes.
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)
c13 = json.load(open(D('c13.json'))); d12 = json.load(open(D('day12.json'))); d13 = json.load(open(D('day13.json')))
def angd(a, b): return abs((a - b + math.pi) % (2 * math.pi) - math.pi)

# ------------------------------------------------------------ 100 houses outside the walls: continue the two rows (50 each)
G = c13['wall']['gates']; river = c13['river']
def river_x(yy): return min(river, key=lambda p: abs(p[1] - yy))[0]
H3 = [h[:] for h in c13['houses3']]; d13n = len(H3)
roof_seq = [h[2] for h in c13['houses3'][:c13['day3_count']]]
prev = H3[c13['day11_count']:]
new14 = []
for r in c13['rows12']:
    on_row = [math.atan2(h[1], h[0]) % (2 * math.pi) for h in prev if abs(math.hypot(h[0], h[1]) - r) < 2]
    n = math.floor(2 * math.pi * r / 18.5); st = 2 * math.pi / n
    a = max(on_row); added = 0
    while added < 50:
        a += st; x, y = math.cos(a) * r, math.sin(a) * r
        if min(angd(a, g) for g in G) * r < 26 or abs(x - river_x(y)) < 60: continue
        new14.append([round(x, 1), round(y, 1)]); H3.append([round(x, 1), round(y, 1), roof_seq[len(H3) % len(roof_seq)]]); added += 1
assert len(new14) == 100

# ------------------------------------------------------------ the road of lanterns: the elf gate -> the ford -> round the moat -> the avenue of the school
S = d13['school']; NE = d12['ne']['road']
ROAD = [list(p) for p in reversed(NE[3:])] + [[3330, -2520], [3640, -1560], [3660, -680], [3500, -160], [3000, -120]]
def dense(path, step):
    out = []
    for (x0, y0), (x1, y1) in zip(path, path[1:]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / step))
        out += [[x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n] for k in range(n)]
    return out + [path[-1]]
pts = dense(ROAD, 20)
def near_road(t, d=46): return any(abs(t[0] - p[0]) < d and abs(t[1] - p[1]) < d for p in pts[len(dense(ROAD[:5], 20)):])
def keep(t):
    if near_road(t): return False
    if any(abs(t[0] - h[0]) < 30 and abs(t[1] - h[1]) < 30 for h in new14): return False
    r, a = math.hypot(t[0], t[1]), math.atan2(t[1], t[0])
    return not (2340 < r < 2466 and any(angd(a, math.atan2(h[1], h[0])) < 0.012 for h in new14[::4]))
trees = [t for t in c13['trees'] if keep(t)]
print('trees removed', len(c13['trees']) - len(trees))
LANT = []; side = 1
for i, p in enumerate(dense(ROAD, 64)):
    q = dense(ROAD, 64)[min(i + 1, len(dense(ROAD, 64)) - 1)]; pp = dense(ROAD, 64)[max(i - 1, 0)]
    dx, dy = q[0] - pp[0], q[1] - pp[1]; L = math.hypot(dx, dy) or 1
    LANT.append([round(p[0] - dy / L * 17 * side, 1), round(p[1] + dx / L * 17 * side, 1)]); side = -side

ES = d13['elfschool']; EX, EY = ES['x'], ES['y']
QX, QY = 60000.0, 0.0
day14 = {'day': 14, 'subscribers': 22500, 'subscribers_new': 100, 'villagers': 21341, 'houses': 21905, 'dead': 0, 'dragonDays': 86, 'rules': 5,
         'houses_outside': len(new14), 'road': [[round(a, 1), round(b, 1)] for a, b in ROAD], 'lanterns': LANT,
         'denji': [EX + 96, EY + 92], 'zemo': [EX + 30, EY + 150],
         'throne': {'x': QX, 'y': QY, 'path': [[QX, QY + 1100], [QX, QY + 60]], 'seat': [QX, QY - 10], 'r': 520},
         'credits': {'comment': '@iaco.guidi__11', 'likes': 77,
                     'text': 'i would like to be the leader of the elf city and form an alliance with the village please i would like to be name denji heart'}}
c14 = dict(c13); c14.update({'houses3': H3, 'day13_count': d13n, 'trees': trees})
json.dump(c14, open(D('c14.json'), 'w'), separators=(',', ':'))
json.dump(day14, open(D('day14.json'), 'w'), indent=1)
print('houses', len(new14), new14[0], new14[-1], '· lanterns', len(LANT), '· road', len(ROAD))
