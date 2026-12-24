"""Infinite Wood · Day 18 (16 Nov 2026): the Shadow Clan. 200 houses outside the walls. A girl found at dawn in the swamp, who remembers nothing.
Inputs : data/c18.json · Output : data/c18.json (+200 houses, 'day18_count'), data/day18.json
Numbers: 22,800 subscribers (+120), no deaths, villagers 20,641, houses 22,205, Dragon King 83.
Top comment: @sasecrete, 24 likes. The Chosen One (title agreed by the producer)."""
import json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)
c18 = json.load(open(D('c18.json'))); d16 = json.load(open(D('day18.json')))
def angd(a, b): return abs((a - b + math.pi) % (2 * math.pi) - math.pi)
Gt = c18['wall']['gates']; river = c18['river']
def river_x(yy): return min(river, key=lambda p: abs(p[1] - yy))[0]
H3 = [h[:] for h in c18['houses3']]; d18n = len(H3)
roof_seq = [h[2] for h in c18['houses3'][:c18['day3_count']]]
prev = H3[c18['day11_count']:]; new = []
for r in c18['rows12']:
    on_row = [math.atan2(h[1], h[0]) % (2 * math.pi) for h in prev + [[x, y] for x, y in new] if abs(math.hypot(h[0], h[1]) - r) < 2]
    n = math.floor(2 * math.pi * r / 18.5); st = 2 * math.pi / n; a = max(on_row); added = 0
    while added < 25:
        a += st; x, y = math.cos(a) * r, math.sin(a) * r
        if min(angd(a, g) for g in Gt) * r < 26 or abs(x - river_x(y)) < 60: continue
        new.append([round(x, 1), round(y, 1)]); H3.append([round(x, 1), round(y, 1), roof_seq[len(H3) % len(roof_seq)]]); added += 1
trees = [t for t in c18['trees'] if not any(abs(t[0] - h[0]) < 30 and abs(t[1] - h[1]) < 30 for h in new)]
GUILD = {'x': -210, 'y': 905}                                                        # the guild hall on the market square
day19 = {'day': 19, 'subscribers': 23050, 'subscribers_new': 50, 'villagers': 20891, 'houses': 22455, 'dead': 0, 'dragonDays': 81, 'rules': 5, 'houses_outside': 50, 'guild': GUILD,
         'credits': {'comment': '@shlo_k09', 'likes': 51, 'master': '@shlo_k09', 'second': '@sahibjot_brar29', 'cashier': '@ediii_oddsockes',
                     'text': "18th day saying can we build a merchant guild so that we can increase towns economy. I will aid the army and every scout by giving supplies like potions , magic scrolls, food , weapons etc ."}}
c19 = dict(c18); c19.update({'houses3': H3, 'day18_count': d18n, 'trees': trees})
json.dump(c19, open(D('c19.json'), 'w'), separators=(',', ':')); json.dump(day19, open(D('day19.json'), 'w'), indent=1)
print('houses', len(new), new[0], new[-1], '· trees removed', len(c18['trees']) - len(trees))
