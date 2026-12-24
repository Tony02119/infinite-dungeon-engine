"""Infinite Wood · Day 17 (15 Nov 2026): the Chosen One. 120 houses outside the walls. A girl found at dawn in the swamp, who remembers nothing.
Inputs : data/c16.json, data/day16.json · Output : data/c17.json (+120 houses, 'day16_count'), data/day17.json
Numbers: 22,800 subscribers (+120), no deaths, villagers 20,641, houses 22,205, Dragon King 83.
Top comment: @sasecrete, 24 likes. The Chosen One (title agreed by the producer)."""
import json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)
c16 = json.load(open(D('c16.json'))); d16 = json.load(open(D('day16.json')))
def angd(a, b): return abs((a - b + math.pi) % (2 * math.pi) - math.pi)
Gt = c16['wall']['gates']; river = c16['river']
def river_x(yy): return min(river, key=lambda p: abs(p[1] - yy))[0]
H3 = [h[:] for h in c16['houses3']]; d16n = len(H3)
roof_seq = [h[2] for h in c16['houses3'][:c16['day3_count']]]
prev = H3[c16['day11_count']:]; new = []
for r in c16['rows12']:
    on_row = [math.atan2(h[1], h[0]) % (2 * math.pi) for h in prev + [[x, y] for x, y in new] if abs(math.hypot(h[0], h[1]) - r) < 2]
    n = math.floor(2 * math.pi * r / 18.5); st = 2 * math.pi / n; a = max(on_row); added = 0
    while added < 60:
        a += st; x, y = math.cos(a) * r, math.sin(a) * r
        if min(angd(a, g) for g in Gt) * r < 26 or abs(x - river_x(y)) < 60: continue
        new.append([round(x, 1), round(y, 1)]); H3.append([round(x, 1), round(y, 1), roof_seq[len(H3) % len(roof_seq)]]); added += 1
trees = [t for t in c16['trees'] if not any(abs(t[0] - h[0]) < 30 and abs(t[1] - h[1]) < 30 for h in new)]
GIRL = [-6150, -520]                                                                    # in the swamp, on the shaman's trail, where the wolves found her
day17 = {'day': 17, 'subscribers': 22800, 'subscribers_new': 120, 'villagers': 20641, 'houses': 22205, 'dead': 0, 'dragonDays': 83, 'rules': 5, 'houses_outside': 120,
         'girl': GIRL, 'beasts_night': [-3650, -60], 'clear': [[GIRL[0], GIRL[1], 230]],
         'credits': {'comment': '@sasecrete', 'likes': 24, 'title': 'THE CHOSEN ONE',
                     'text': "can i be a lost person who still don't know that she us chosen by the Gods,but eventually will gain her true power who heals and manipulates saintly powers after witnessing loss in the kingdom, and will aid in the final war and one of the key to defeat the dragon"}}
c17 = dict(c16); c17.update({'houses3': H3, 'day16_count': d16n, 'trees': trees})
json.dump(c17, open(D('c17.json'), 'w'), separators=(',', ':')); json.dump(day17, open(D('day17.json'), 'w'), indent=1)
print('houses', len(new), new[0], new[-1], '· trees removed', len(c16['trees']) - len(trees))
