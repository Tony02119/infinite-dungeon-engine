"""Infinite Wood · Day 10 world (7 Nov 2026): 1,100 houses and the Purple Guard's hidden hall under the village.

Inputs : data/c9.json
Output : data/c10.json  -- + 1,100 Day 10 houses ('day9_count'), a new field band, forest pushed out
         data/day10.json -- numbers, credits, the trapdoors (surface), the hidden hall (interior set at x 40,000), the rooftop chase path

Numbers: 21,300 subscribers -> 1,100 new houses (20,200 at the end of Day 9). No deaths. Dragon King 90.
Top comment: @il_muccio_ ("Zemo"), 196 likes. Seconds: @jscoredd_ (big sword, horned helmet), @helgikort (golden armour).
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)
c9 = json.load(open(D('c9.json')))
NEW = 1100
G = c9['wall']['gates']; river = c9['river']
R2 = c9['wall2']['r']


def angd(a, b): return abs((a - b + math.pi) % (2 * math.pi) - math.pi)
def river_x(yy): return min(river, key=lambda p: abs(p[1] - yy))[0]
def keep(a, r):
    x, y = math.cos(a) * r, math.sin(a) * r
    if x > 1100 and abs(y) < 40: return False
    return min(angd(a, g) for g in G) * r >= 13.5 and abs(x - river_x(y)) >= 54


houses = [h[:] for h in c9['houses3']]
roof_seq = [h[2] for h in c9['houses3'][:c9['day3_count']]]
d9n = len(houses)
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


# Day 9 completed row 2266; the ring now grows between the Day 8 fields (2299) and the second wall (2340): rows 2284, 2302, 2320 would hit the wall.
# So the Day 10 houses go INSIDE the second wall where there is room: a new row at 2284 (between the field band and the wall), then... not enough.
# -> They fill the glacis rows 2284 and 2302 first, then start a ring just OUTSIDE the second wall? No: nobody lives outside the walls.
# -> Instead: the glacis rows + the free arcs along the inner wall. Check capacity, then fall back to the burned south (595 plots) being rebuilt? Decided: glacis rows only if enough.
r_glacis = [2284, 2302, 2320]
for r in r_glacis:
    if added >= NEW: break
    fill(r, (2 * math.pi / math.floor(2 * math.pi * r / 18.5)) * 0.5 * (len(rows) % 2), a_start); rows.append(r)
print('after glacis', added)
# remaining houses: the old burned south is rebuilt (the 595 burned plots of Day 2 become houses again, in order)
rebuilt = []
if added < NEW:
    for i, h in enumerate(c9['houses2']):
        if added >= NEW: break
        if h[2]: rebuilt.append(i); added += 1
assert added == NEW, added

fields = [f[:] for f in c9['fields']]
r_out = c9['r_out']
trees = c9['trees']
c10 = dict(c9)
c10.update({'houses3': houses, 'day9_count': d9n, 'fields': fields, 'r_out': r_out, 'trees': trees, 'rows10': rows, 'rebuilt10': rebuilt})
json.dump(c10, open(D('c10.json'), 'w'), separators=(',', ':'))

# ------------------------------------------------------------ the surface: three trapdoors around the central square, and the rooftop chase
TRAPS = [[-46, 30], [30, 98], [122, 30]]                                              # x, y of the trapdoors (square, by the kitchen path, by the tower)
HALL = {'x': 40000.0, 'y': 0.0, 'w': 210, 'n': 190, 's': 170,
        'pillars': [[40000 + sx * 105, yy] for sx in (-1, 1) for yy in (-120, -10, 95)],
        'tunnels': [[-1.0, -0.05], [-0.85, 0.5], [0.75, -0.4], [1.0, 0.4], [0.0, -1.0]],      # directions of the tunnel mouths (unit-ish, scaled by w/n)
        'table': [40000, -30], 'banner': [40000, -180], 'ladder': [40000, 158], 'armoury': [40000 - 165, 110], 'forge': [40000 + 165, 115]}
CHASE = [[320, -170], [275, -140], [235, -110], [198, -75], [165, -40], [135, 0], [108, 36]]      # the spy's rooftop path towards the square, ending at the square
day10 = {'day': 10, 'subscribers': 21300, 'subscribers_new': 1100, 'villagers': 20491, 'houses': 20705, 'dead': 0, 'dragonDays': 90, 'rules': 5,
         'traps': TRAPS, 'hall': HALL, 'chase': CHASE,
         'credits': {'comment': '@il_muccio_', 'name': 'Zemo', 'likes': 196, 'text': "day 8 of asking if i can be the leader of the special guards of the village? (you) we'll be the elite unit in the army for the defence of the village also, and can the principal color of us be purple?",
                     'seconds': ['@jscoredd_', '@helgikort']}}
json.dump(day10, open(D('day10.json'), 'w'), indent=1)
print('Day 10 houses', added, 'rows', rows, 'rebuilt', len(rebuilt))
