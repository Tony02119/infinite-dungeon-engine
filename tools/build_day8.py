"""Infinite Wood · Day 8 world (5 Nov 2026): the triangle library in the south-east, 600 houses, and the dwarves' hall inside the mountain.

Inputs : data/c7.json, data/day7.json
Output : data/c8.json  -- + 600 Day 8 houses ('day7_count'), a new field band, trees cleared under the library
         data/day8.json -- numbers, credits, the library, the hall of the dragon (placed far east, x 30,000: a separate 'interior' set)

Numbers (from the producer): 19,800 subscribers -> 600 new houses (19,200 at the end of Day 7). No deaths.
Top comment: @nicolboyblue, 145 likes. Assistants (replies, credited by the producer): @macmitchell1234, @shreyanshu_2013.
The ring: row 2212 (started on Day 7) is completed, then new rows start just outside the Day 7 field band (2266, 2284...).
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)
c7 = json.load(open(D('c7.json'))); d7 = json.load(open(D('day7.json')))
NEW = 600
G = c7['wall']['gates']; river = c7['river']


def angd(a, b): return abs((a - b + math.pi) % (2 * math.pi) - math.pi)
def river_x(yy): return min(river, key=lambda p: abs(p[1] - yy))[0]
def keep(a, r):
    x, y = math.cos(a) * r, math.sin(a) * r
    if x > 1100 and abs(y) < 40: return False                       # the east road
    return min(angd(a, g) for g in G) * r >= 13.5 and abs(x - river_x(y)) >= 54


houses = [h[:] for h in c7['houses3']]
roof_seq = [h[2] for h in c7['houses3'][:c7['day3_count']]]
d7n = len(houses)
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
        if keep(a, r) and all(abs(x - ox) + abs(y - oy) > 6 for ox, oy in [(round(x), round(y))] if (round(x), round(y)) in occupied) and (round(x), round(y)) not in occupied:
            houses.append([x, y, roof_seq[len(houses) % len(roof_seq)]]); occupied.add((round(x), round(y))); added += 1


r_last = c7['rows7'][-1]                                            # 2212, started on Day 7
fill(r_last, 0.0, a_start); rows.append(r_last)
R0 = c7['band7'][1] + 21; k = 0
while added < NEW:
    r = R0 + 18 * k; fill(r, (2 * math.pi / math.floor(2 * math.pi * r / 18.5)) * 0.5 * (k % 2), a_start); rows.append(r); k += 1

fields = [f[:] for f in c7['fields']]
r0 = rows[-1] + 3; r1 = r0 + 30; rm = (r0 + r1) / 2; n = math.floor(2 * math.pi * rm / 70); st = 2 * math.pi / n; w = 0.9 * st; j = 0
if len(rows) > 1:
    for s in range(n):
        a0 = (0.31 * st + s * st) % (2 * math.pi); a1 = a0 + w
        if all(keep(a0 + u * w, rr) for u in (0, 0.5, 1) for rr in (r0, r1)):
            fields.append([float(r0), float(r1), round(a0, 4), round(a1, 4), (1 + 2 * j) % 5, j % 2]); j += 1
    r_out = r1
else:
    r_out = c7['r_out']

# ------------------------------------------------------------ the library (south-east lawn, inside the wall)
A, B, C = [530.0, 630.0], [810.0, 630.0], [670.0, 880.0]
LIB = {'A': A, 'B': B, 'C': C, 'wing': 40, 'h': 24, 'ridge': 36, 'glass': 30,
       'tower': {'x': 670.0, 'y': 900.0, 'r': 24, 'h': 64}, 'by': '@nicolboyblue'}
def side(a, b, p): return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
def in_tri(p, m=0):
    s = [side(A, B, p), side(B, C, p), side(C, A, p)]; L = [math.dist(A, B), math.dist(B, C), math.dist(C, A)]
    return all(v / l >= -m for v, l in zip(s, L)) or all(v / l <= m for v, l in zip(s, L))

# ------------------------------------------------------------ the hall of the dragon (inside the mountain), far east: x 30,000
HX, HY = 30000.0, 0.0
HALL = {'x': HX, 'y': HY, 'w': 420, 'n': 460, 's': 460, 'stairs': 150, 'lava': 160, 'lavaW': 30, 'lavaY': [-280, 440],
        'cols': [[HX + sx * 300, HY + yy] for sx in (-1, 1) for yy in range(0, 361, 120)], 'colR': 20, 'colH': 320,
        'statues': [[HX + sx * 392, HY + yy] for sx in (-1, 1) for yy in (-150, 30, 210, 390)],
        'banners': [[HX + sx * 300, HY + yy] for sx in (-1, 1) for yy in (-60, 60, 180, 300)],
        'chandeliers': [[HX, HY + 80], [HX, HY + 320]], 'medallion': [HX, HY + 40, 92],
        'wallH': 380, 'fresco': [-240, 240, 60, 310], 'giants': [[HX - 330, HY - 460], [HX + 330, HY - 460]],
        'throne': [HX, HY - 400], 'forge': [HX - 300, HY - 380], 'skull': [HX + 205, HY - 372], 'lectern': [HX, HY - 290]}

trees = [t for t in c7['trees'] if not (c7['r_out'] + 20 <= math.hypot(t[0], t[1]) < r_out + 35) and not in_tri((t[0], t[1]), 26)
         and not (math.hypot(t[0] - 670, t[1] - 900) < 50)]
c8 = dict(c7)
c8.update({'houses3': houses, 'day7_count': d7n, 'fields': fields, 'r_out': r_out, 'trees': trees, 'rows8': rows, 'band8': [r0, r1] if len(rows) > 1 else None})
json.dump(c8, open(D('c8.json'), 'w'), separators=(',', ':'))
day8 = {'day': 8, 'subscribers': 19800, 'subscribers_new': 600, 'villagers': 18991, 'houses': 19205, 'dead': 0, 'dragonDays': 92, 'rules': 5,
        'library': LIB, 'hall': HALL,
        'credits': {'comment': '@nicolboyblue', 'likes': 145, 'librarian': '@nicolboyblue', 'assistants': ['@macmitchell1234', '@shreyanshu_2013'],
                    'captain': '@nora_mascaro', 'vicecaptain': '@shanti.ry22', 'rider': '@miandvegas'}}
json.dump(day8, open(D('day8.json'), 'w'), indent=1)
print('Day 8 houses', added, 'rows', rows, 'band', [r0, r1] if len(rows) > 1 else None, 'trees', len(trees), 'cols', len(HALL['cols']))
