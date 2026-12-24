"""Infinite Wood · Day 4 world, rebuilt with the generator rules measured in the Day 3 data (2 Nov 2026).

Inputs : data/c3.json (Day 3 world recovered from the site)
Output : data/c4.json  -- same format as c3.json, the world at the end of Day 4
         (houses3 = Day 3 + Day 4 houses, 'day3_count' marks where Day 4 starts; new field bands; r_out;
          forest cleared to r_out + 26 and extended south; river extended south)

Rules recovered from Day 3 (see README):
  house rows   R = 1318 + 90*floor(k/3) + 18*(k%3), n = floor(2*pi*R/18.5) slots, filled by increasing angle from 0
               a slot is skipped if its arc distance to a gate < 13.5 or its distance to the river < 54
  field bands  [R0+39, R0+69] after each triple of rows, n = floor(2*pi*r_mid/70) slots, field = 90 % of the slot,
               crops step by 2 (mod 5), rotation alternates; the last band sits 15 after the last row
  forest       starts at r_out + 26
"""
import json, math, os, random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)
c3 = json.load(open(D('c3.json')))
NEW = 5360
G = c3['wall']['gates']
rnd = random.Random(404)


def angd(a, b):
    return abs((a - b + math.pi) % (2 * math.pi) - math.pi)


# ------------------------------------------------------------ river: recovered data, then the course measured in the Day 4 video
river = [p[:] for p in c3['river']]
measured = json.load(open(D('river_south_measured.json')))          # world points measured in the video, y 2311..3870
tail = [p for p in measured if p[1] > river[-1][1] + 20]
step = river[-1][1] - river[-2][1]
yy = river[-1][1]
import numpy as _np
mx = _np.array([p[0] for p in tail]); my = _np.array([p[1] for p in tail])
while yy < min(my.max(), 4400):
    yy += step; river.append([round(float(_np.interp(yy, my, mx)), 1), round(yy, 1)])
while yy < 4600:
    yy += step; river.append([river[-1][0], round(yy, 1)])

def river_x(yy):
    return min(river, key=lambda p: abs(p[1] - yy))[0]


def keep(a, r):
    x, y = math.cos(a) * r, math.sin(a) * r
    return min(angd(a, g) for g in G) * r >= 13.5 and abs(x - river_x(y)) >= 54


# ------------------------------------------------------------ houses
h3 = c3['houses3']
houses = [h[:] for h in h3]
last = h3[-1]; r_last = round(math.hypot(last[0], last[1]))          # 1696, partial
a_last = math.atan2(last[1], last[0]) % (2 * math.pi)
roof_seq = [h[2] for h in h3]


def ring_slots(r, phase):
    n = math.floor(2 * math.pi * r / 18.5); st = 2 * math.pi / n
    out = []
    for j in range(n):
        a = (phase + j * st) % (2 * math.pi)
        out.append(a)
    return sorted(out)


added = 0
# 1) finish the partial ring with its own grid (phase from the houses already there)
ang = sorted(math.atan2(y, x) % (2 * math.pi) for x, y, _ in h3 if abs(math.hypot(x, y) - r_last) < 0.3)
for a in ring_slots(r_last, ang[0]):
    if a <= a_last + 1e-6 or not keep(a, r_last) or added >= NEW:
        continue
    houses.append([round(math.cos(a) * r_last, 1), round(math.sin(a) * r_last, 1), roof_seq[(len(houses)) % len(roof_seq)]]); added += 1
# 2) the Day 3 field band (1711-1741) stays; new rows resume after it: triples at 1762, 1852, 1942 ... (period 90, rows +0/+18/+36)
MODE = os.environ.get('IW_RING_MODE', 'B')     # A: rows continue at 1714 and the last Day 3 band moves; B: Day 3 band kept, rows resume at 1762
k = 0
rows = []
while added < NEW:
    r = 1678 + 90 * ((k + 2) // 3) + 18 * ((k + 2) % 3) if MODE == 'A' else 1762 + 90 * (k // 3) + 18 * (k % 3)
    n = math.floor(2 * math.pi * r / 18.5); st = 2 * math.pi / n
    for a in ring_slots(r, st * 0.5 * (k % 2)):
        if added >= NEW:
            break
        if keep(a, r):
            houses.append([round(math.cos(a) * r, 1), round(math.sin(a) * r, 1), roof_seq[len(houses) % len(roof_seq)]]); added += 1
    rows.append(r); k += 1
last_r = rows[-1]

# ------------------------------------------------------------ fields: all Day 3 bands kept, a band after each new complete triple, the last 15 after the last row
if MODE == 'A':
    fields = [f[:] for f in c3['fields'] if f[0] < 1700]
    band_starts = [R0 + 39 for R0 in range(1678, last_r, 90) if R0 + 36 in rows and R0 + 36 != last_r]
else:
    fields = [f[:] for f in c3['fields']]
    band_starts = [R0 + 39 for R0 in range(1762, last_r, 90) if R0 + 36 in rows and R0 + 36 != last_r]
band_starts.append(last_r + int(os.environ.get('IW_LAST_GAP', '3')))
for bi, r0 in enumerate(band_starts):
    r1 = r0 + 30; rm = (r0 + r1) / 2; n = math.floor(2 * math.pi * rm / 70); st = 2 * math.pi / n; w = 0.9 * st
    phase = rnd.random() * st; j = 0; start = (4 + 2 * (4 + bi)) % 5
    for s in range(n):
        a0 = (phase + s * st) % (2 * math.pi); a1 = a0 + w
        ok = all(keep(a0 + u * w, r) for u in (0, 0.5, 1) for r in (r0, r1))
        if not ok:
            continue
        fields.append([float(r0), float(r1), round(a0, 4), round(a1, 4), (start + 2 * j) % 5, 1 - j % 2]); j += 1
r_out = band_starts[-1] + 30

# ------------------------------------------------------------ Day 3 features drawn on the site map but missing from the close-up data
# measured on the zoom-2 tiles: world x = 3.2*px - 6000, y = 3.7209*py - 7000 (checked on the river and the tower)
EXTRA = {
    'roads': [[[0, -1248], [-19, -1701], [-99, -2073], [-195, -2445], [-291, -2818], [-419, -3190]],        # north gate -> the mountain
              [[-1248, 0], [-1763, -8], [-2400, -4], [-2800, 0]]],                                         # west gate -> the gold mine
    'streams': [[[333, -2241], [553.6, -2259], [793.6, -2315], [1033.6, -2398], [1273.6, -2482], [1372.8, -2519], [1613, -2613], [1853, -2669], [2093, -2753], [2192, -2781], [2400, -2840]]],                              # from the river towards the east
}

# ------------------------------------------------------------ goblin land (measured in the Day 4 video, world units)
GOB = {
    'stream': [[245.0, 2418.0], [200.0, 2428.4], [140.0, 2431.1], [80.0, 2434.9], [20.0, 2439.9], [-40.0, 2446.3], [-100.0, 2453.1], [-160.0, 2460.3], [-220.0, 2468.6], [-280.0, 2477.7], [-340.0, 2487.5], [-400.0, 2498.2], [-460.0, 2509.3], [-520.0, 2521.4], [-580.0, 2534.6], [-640.0, 2547.7], [-700.0, 2562.6], [-760.0, 2578.8], [-820.0, 2595.7], [-880.0, 2613.9], [-940.0, 2633.9], [-1000.0, 2655.3], [-1060.0, 2677.5], [-1120.0, 2701.3], [-1180.0, 2726.1], [-1240.0, 2751.9], [-1300.0, 2777.3], [-1360.0, 2803.0], [-1420.0, 2827.9], [-1480.0, 2851.9], [-1540.0, 2875.4], [-1600.0, 2898.1], [-1660.0, 2920.2], [-1720.0, 2941.4], [-1780.0, 2962.6], [-1840.0, 2982.2], [-1900.0, 3002.1], [-1960.0, 3021.9], [-2020.0, 3042.2], [-2080.0, 3062.8], [-2140.0, 3085.6], [-2200.0, 3109.1], [-2260.0, 3135.3], [-2320.0, 3166.0], [-2380.0, 3200.6], [-2440.0, 3240.5], [-2500.0, 3283.4], [-2560.0, 3324.7], [-2620.0, 3362.7], [-2680.0, 3397.5], [-2740.0, 3427.2], [-2800.0, 3453.1], [-2860.0, 3478.2], [-2920.0, 3501.7], [-2980.0, 3523.8], [-3040.0, 3544.5], [-3100.0, 3564.4], [-3160.0, 3583.5], [-3220.0, 3602.1], [-3280.0, 3620.0], [-3340.0, 3637.2], [-3400.0, 3654.0], [-3460.0, 3667.2], [-3520.0, 3677.1]],                      # measured on the site's original map tiles
    'stream_east': [[352, 3330], [700, 3300], [1500, 3250], [2800, 3150]],
    'lobes': [[-468, 2573, 150], [-181, 2598, 152]],                       # the dirt clearing (two overlapping circles)
    'path': [[0, 2011], [-30, 2100], [-65, 2246], [-178, 2377], [-249, 2475], [-300, 2540]],
    'bridge': [-232, 2455],
    'hill': [-347, 3126, 380, 310],                                         # x, y, base radius, height (silhouette fit)
    'caves': [[-504, 2737, 24], [-171, 2757, 30]],                          # the first and the second cave
    'slab': [-82, 2748, 34],                                                # the scratched stone, right of the second cave
    'print': [-226, 2712],                                                  # the big three-toed print in the mud
    'body': [-120, 2722],                                                   # a fallen goblin and his spear, after the battle
}


def seg_dist(x, y, P):
    best = 1e9
    for (ax, ay), (bx, by) in zip(P, P[1:]):
        dx, dy = bx - ax, by - ay; t = max(0, min(1, ((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy)))
        best = min(best, math.hypot(x - ax - t * dx, y - ay - t * dy))
    return best


def goblin_clear(t):
    x, y, r = t[0], t[1], t[2]
    hx, hy, hr, _ = GOB['hill']
    if math.hypot(x - hx, y - hy) < hr + 45: return True
    if any(math.hypot(x - lx, y - ly) < lr + 8 + r * 0.3 for lx, ly, lr in GOB['lobes']): return True
    if seg_dist(x, y, GOB['path']) < 14 + r * 0.6: return True
    if math.hypot(x - GOB['slab'][0], y - GOB['slab'][1]) < 62 + r * 0.6: return True
    if any(math.hypot(x - cx, y - cy) < cr + 34 + r * 0.6 for cx, cy, cr in GOB['caves']): return True
    if seg_dist(x, y, GOB['stream']) < 16 + r * 0.6 or seg_dist(x, y, GOB['stream_east']) < 16 + r * 0.6: return True
    if any(seg_dist(x, y, P) < 12 + r * 0.6 for P in EXTRA['roads']) or any(seg_dist(x, y, P) < 16 + r * 0.6 for P in EXTRA['streams']): return True
    return False


# ------------------------------------------------------------ forest: clear to r_out+26, extend south (copy of the southern forest band)
box = list(c3['box'])
trees = [t for t in c3['trees'] if math.hypot(t[0], t[1]) >= r_out + int(os.environ.get('IW_MARGIN', '35')) or math.hypot(t[0], t[1]) < c3['r_out'] + 20]
band = [t for t in c3['trees'] if 2100 <= t[1] < 2750]
y_end = 4400
for off in range(650, y_end - 2100 + 650, 650):
    for t in band:
        y = t[1] + off
        if y < 2750 or y > y_end:
            continue
        x = t[0]
        if abs(x - river_x(y)) < 30 + t[2]:
            continue
        trees.append([x, round(y, 1), t[2], t[3], t[4], round((t[5] + off * 0.01) % 6.283, 2), t[6]])
box[3] = y_end
trees = [t for t in trees if not goblin_clear(t)]


c4 = dict(c3)
c4.update({'houses3': houses, 'day3_count': len(h3), 'fields': fields, 'r_out': r_out, 'trees': trees, 'river': river, 'box': box,
           'rows4': rows, 'bands4': band_starts, 'goblin': GOB, 'extra': EXTRA})
json.dump(c4, open(D('c4.json'), 'w'), separators=(',', ':'))
print(f'Day 4 houses added {added} (total small houses {len(houses)}), rows {rows}, last band {band_starts[-1]}..{r_out}, '
      f'fields {len(fields)}, trees {len(trees)}, box {box}')
