"""Infinite Wood · Day 20 (18 Nov 2026): the Sleeping Giant. 30 houses outside the walls. A girl found at dawn in the swamp, who remembers nothing.
Inputs : data/c19.json · Output : data/c19.json (+200 houses, 'day19_count'), data/day18.json
Numbers: 22,800 subscribers (+120), no deaths, villagers 20,641, houses 22,205, Dragon King 83.
Top comment: @sasecrete, 24 likes. The Chosen One (title agreed by the producer)."""
import json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)
c19 = json.load(open(D('c19.json'))); d16 = json.load(open(D('day19.json')))
def angd(a, b): return abs((a - b + math.pi) % (2 * math.pi) - math.pi)
Gt = c19['wall']['gates']; river = c19['river']
def river_x(yy): return min(river, key=lambda p: abs(p[1] - yy))[0]
H3 = [h[:] for h in c19['houses3']]; d19n = len(H3)
roof_seq = [h[2] for h in c19['houses3'][:c19['day3_count']]]
prev = H3[c19['day11_count']:]; new = []
for r in c19['rows12']:
    on_row = [math.atan2(h[1], h[0]) % (2 * math.pi) for h in prev + [[x, y] for x, y in new] if abs(math.hypot(h[0], h[1]) - r) < 2]
    n = math.floor(2 * math.pi * r / 18.5); st = 2 * math.pi / n; a = max(on_row); added = 0
    while added < 15:
        a += st; x, y = math.cos(a) * r, math.sin(a) * r
        if min(angd(a, g) for g in Gt) * r < 26 or abs(x - river_x(y)) < 60: continue
        new.append([round(x, 1), round(y, 1)]); H3.append([round(x, 1), round(y, 1), roof_seq[len(H3) % len(roof_seq)]]); added += 1
trees = [t for t in c19['trees'] if not any(abs(t[0] - h[0]) < 30 and abs(t[1] - h[1]) < 30 for h in new)]

SLEEP = [11500, -1450]                                                                 # where the giant lay for ages: a mountain at the western foot of the dwarves' range, north of the east road
KNEEL = [2375, 1484]; SIT = [2222, 1388]                                              # kneeling outside the south-east gate of the Second Wall (palm lands on (2635, 2004)); sitting against the wall at night
PATH = [SLEEP, [9200, -1350], [6600, -1150], [4300, -800], [4000, 600], [3100, 1600], KNEEL]
K = 26
LIE = [(-26, 0, 7), (-20, 0, 5), (-15, 0, 8), (-9, 0, 11), (-1, 0, 9), (6, 0, 7.5), (14, 0, 6.5), (22, 0, 5), (28, 0, 4)]
CLEAR = [[round(SLEEP[0] + dx * K), round(SLEEP[1] + dy * K), round(r * K * 1.25)] for dx, dy, r in LIE] + [[SLEEP[0] + 2 * K, SLEEP[1] + 9 * K, 320], [SLEEP[0] + 12 * K, SLEEP[1] + 20 * K, 300], [KNEEL[0], KNEEL[1] - 100, 480], [SIT[0], SIT[1] - 100, 480], [2635, 2060, 330]]
CLEAR += [[round(1655 + (2520 - 1655) * k / 7), round(1655 + (2030 - 1655) * k / 7), 150] for k in range(8)]      # a corridor from the south-east gate to his hand, for the girl, the carts and the folk
day20 = {'day': 20, 'subscribers': 23080, 'subscribers_new': 30, 'villagers': 20921, 'houses': 22485, 'dead': 0, 'dragonDays': 80, 'rules': 5, 'houses_outside': 30,
         'sleep': SLEEP, 'kneel': KNEEL, 'sit': SIT, 'path': PATH, 'clear': CLEAR, 'k': 26, 'palm': [2635, 2004], 'girl': [2635, 2184],
         'credits': {'comment': '@d4vi_4r4uj0', 'likes': 32, 'giant': '@d4vi_4r4uj0', 'tree': '@ediii_oddsockes', 'tree_approved': False, 'girl': '@sasecrete',
                     'text': "Day 16 of asking to be a slumbering (stone) giant mistaken for the mountain the dark magic wizards live on. And to be the protector of the village (when I wake up and make a deal with the villagers for food)."}}
trees = [t for t in trees if not any((t[0] - x) ** 2 + (t[1] - y) ** 2 < r * r for x, y, r in CLEAR)]
c20 = dict(c19); c20.update({'houses3': H3, 'day19_count': d19n, 'trees': trees})
json.dump(c20, open(D('c20.json'), 'w'), separators=(',', ':')); json.dump(day20, open(D('day20.json'), 'w'), indent=1)
print('houses', len(new), new[0], new[-1], '· trees removed', len(c19['trees']) - len(trees))
