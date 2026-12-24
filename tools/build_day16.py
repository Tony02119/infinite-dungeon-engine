"""Infinite Wood · Day 16 (14 Nov 2026): the Beast Tamers. 80 houses outside the walls. The beasts tamed in the new forests (white wolves, a griffin,
a golem, a stag of light), the yard of the guild east of the walls, the rat nests in the ruins of the west, the trail to the edge of the Black Forest.

Inputs : data/c15.json, data/day15.json, the biome grid of the Day 15 site package
Output : data/c16.json (+ 80 houses, 'day15_count', trees cleared for the yard), data/day16.json

Numbers: 22,680 subscribers (+80), no deaths, villagers 20,521, houses 22,085, Dragon King 84.
Top comment: @dikiek_, 85 likes. Replies credited with the producer's agreement: @lmoffat2025 (the griffin, commands the archers), @jeetsthere (his second),
@elioftheland (the golem).
"""
import json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)
c15 = json.load(open(D('c15.json'))); d15 = json.load(open(D('day15.json')))
G = json.load(open(os.path.join(os.path.dirname(ROOT), 'site15', 'data', 'day15-biomes.json')))
def biome(x, y): return '0123456789a'.index(G['rows'][int((y - G['y0']) // G['cell'])][int((x - G['x0']) // G['cell'])])
def angd(a, b): return abs((a - b + math.pi) % (2 * math.pi) - math.pi)
Gt = c15['wall']['gates']; river = c15['river']
def river_x(yy): return min(river, key=lambda p: abs(p[1] - yy))[0]
H3 = [h[:] for h in c15['houses3']]; d15n = len(H3)
roof_seq = [h[2] for h in c15['houses3'][:c15['day3_count']]]
prev = H3[c15['day11_count']:]; new16 = []
for r in c15['rows12']:
    on_row = [math.atan2(h[1], h[0]) % (2 * math.pi) for h in prev if abs(math.hypot(h[0], h[1]) - r) < 2]
    n = math.floor(2 * math.pi * r / 18.5); st = 2 * math.pi / n; a = max(on_row); added = 0
    while added < 40:
        a += st; x, y = math.cos(a) * r, math.sin(a) * r
        if min(angd(a, g) for g in Gt) * r < 26 or abs(x - river_x(y)) < 60: continue
        new16.append([round(x, 1), round(y, 1)]); H3.append([round(x, 1), round(y, 1), roof_seq[len(H3) % len(roof_seq)]]); added += 1
YARD = {'x': 3000, 'y': 760, 'rx': 330, 'ry': 250, 'gate': [3000, 510], 'path': [[3000, 30], [3000, 510]]}
def keep(t):
    if ((t[0] - YARD['x']) / (YARD['rx'] + 70)) ** 2 + ((t[1] - YARD['y']) / (YARD['ry'] + 60)) ** 2 < 1: return False
    if abs(t[0] - 3000) < 40 and 20 < t[1] < 520: return False
    return not any(abs(t[0] - h[0]) < 30 and abs(t[1] - h[1]) < 30 for h in new16)
trees = [t for t in c15['trees'] if keep(t)]
ex = -10400; ey = next(y for y in range(-3500, -8000, -50) if biome(ex, y) == 2) + 110          # the edge of the Black Forest, on the swamp side
P = {'wolves': [-500, -12600], 'griffin': [20600, -2300], 'golem': [19300, 10300], 'stag': [13400, -13300], 'edge': [ex, ey], 'beast': [ex - 160, ey - 620]}
print({k: (v, biome(*v)) for k, v in P.items()})
TRAIL = [[-4300, 280], [-6500, -700], [-8700, -2500], [-9900, ey + 900], [ex + 40, ey + 60]]
CLEAR = [[P['wolves'][0], P['wolves'][1], 280], [P['griffin'][0], P['griffin'][1], 360], [P['golem'][0], P['golem'][1], 250], [P['stag'][0], P['stag'][1], 270], [ex, ey + 40, 210]]
for (x0, y0), (x1, y1) in zip(TRAIL, TRAIL[1:]):
    n = int(math.hypot(x1 - x0, y1 - y0) / 150)
    CLEAR += [[round(x0 + (x1 - x0) * k / n), round(y0 + (y1 - y0) * k / n), 120] for k in range(n + 1)]
NESTS = [[-2150, -250], [-1990, 240], [-1560, -250], [-1480, 215], [-2240, 70]]
day16 = {'day': 16, 'subscribers': 22680, 'subscribers_new': 80, 'villagers': 20521, 'houses': 22085, 'dead': 0, 'dragonDays': 84, 'rules': 5, 'houses_outside': 80,
         'yard': YARD, 'places': P, 'trail': TRAIL, 'clear': CLEAR, 'nests': NESTS, 'rock': {'r': 170, 'h': 190},
         'credits': {'comment': '@dikiek_', 'likes': 85, 'text': "Couldn't we tame animals and use them as aids during combat, so that you fight alongside them?",
                     'griffin': '@lmoffat2025', 'second': '@jeetsthere', 'golem': '@elioftheland'}}
c16 = dict(c15); c16.update({'houses3': H3, 'day15_count': d15n, 'trees': trees})
json.dump(c16, open(D('c16.json'), 'w'), separators=(',', ':')); json.dump(day16, open(D('day16.json'), 'w'), indent=1)
print('houses', len(new16), new16[0], new16[-1], '· trees removed', len(c15['trees']) - len(trees))
