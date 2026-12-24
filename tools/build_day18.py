"""Infinite Wood · Day 18 (16 Nov 2026): the Shadow Clan. 200 houses outside the walls. A girl found at dawn in the swamp, who remembers nothing.
Inputs : data/c17.json · Output : data/c18.json (+200 houses, 'day17_count'), data/day18.json
Numbers: 22,800 subscribers (+120), no deaths, villagers 20,641, houses 22,205, Dragon King 83.
Top comment: @sasecrete, 24 likes. The Chosen One (title agreed by the producer)."""
import json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)
c17 = json.load(open(D('c17.json'))); d16 = json.load(open(D('day17.json')))
def angd(a, b): return abs((a - b + math.pi) % (2 * math.pi) - math.pi)
Gt = c17['wall']['gates']; river = c17['river']
def river_x(yy): return min(river, key=lambda p: abs(p[1] - yy))[0]
H3 = [h[:] for h in c17['houses3']]; d17n = len(H3)
roof_seq = [h[2] for h in c17['houses3'][:c17['day3_count']]]
prev = H3[c17['day11_count']:]; new = []
for r in c17['rows12']:
    on_row = [math.atan2(h[1], h[0]) % (2 * math.pi) for h in prev + [[x, y] for x, y in new] if abs(math.hypot(h[0], h[1]) - r) < 2]
    n = math.floor(2 * math.pi * r / 18.5); st = 2 * math.pi / n; a = max(on_row); added = 0
    while added < 100:
        a += st; x, y = math.cos(a) * r, math.sin(a) * r
        if min(angd(a, g) for g in Gt) * r < 26 or abs(x - river_x(y)) < 60: continue
        new.append([round(x, 1), round(y, 1)]); H3.append([round(x, 1), round(y, 1), roof_seq[len(H3) % len(roof_seq)]]); added += 1
trees = [t for t in c17['trees'] if not any(abs(t[0] - h[0]) < 30 and abs(t[1] - h[1]) < 30 for h in new)]
CAMP = [-10300, -5520]                                                                  # the camp of the dark elves, inside the Black Forest, in front of their beasts
day18 = {'day': 18, 'subscribers': 23000, 'subscribers_new': 200, 'villagers': 20841, 'houses': 22405, 'dead': 0, 'dragonDays': 82, 'rules': 5, 'houses_outside': 200,
         'camp': CAMP, 'clear': [[CAMP[0], CAMP[1], 280]],
         'credits': {'comment': '@its__shivansh_here', 'likes': 56, 'leader': '@its__shivansh_here', 'seconds': ['@bynrapz', '@zak5him'], 'advisor': '@jeppie1604',
                     'shadows': ['@xgroeneveld2026', '@blakemcdonald__', '@saulsseguraa', '@jamesehrwen'],
                     'text': "day 15 of asking to start a shadow assassin clan. they can be anyone's shadow and are top tier assassin and i will be their leader"}}
c18 = dict(c17); c18.update({'houses3': H3, 'day17_count': d17n, 'trees': trees})
json.dump(c18, open(D('c18.json'), 'w'), separators=(',', ':')); json.dump(day18, open(D('day18.json'), 'w'), indent=1)
print('houses', len(new), new[0], new[-1], '· trees removed', len(c17['trees']) - len(trees))
