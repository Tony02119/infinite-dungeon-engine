"""Infinite Wood · Day 17 cover: a clean still of the engine (the commander's griffin over the canyon, wolves' rock in the corner) + the titles.
python3 -I tools/cover_day18.py  ->  out/cover18/infinite-wood-day18-cover.jpg"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ep = json.load(open(os.path.join(ROOT, 'episodes', 'day18', 'episode.json'))); D16 = json.load(open(os.path.join(ROOT, 'data', 'day18.json')))
SQ = (0, 1155); zoom = 4.6
one = lambda kind, xx, yy, **kw: dict({'kind': kind, 'shape': 'block', 'n': 1, 'x': xx, 'y': yy, 'w': 1, 'h': 1, 'jit': 0.01}, **kw)
RING = [[SQ[0] - 36 + 18 * k, SQ[1] - 10 + (k % 2) * 8] for k in range(5)]
shot = {'t0': 0, 't1': 1, 'cam': [[0, SQ[0], SQ[1] + 4, zoom], [1, SQ[0], SQ[1] + 4, zoom]], 'set': {'nightTint': [0.60, 0.70, 0.98]}, 'night': 0.5, 'noHud': True, 'drift': 0, 'push': 0,
        'crowds': [dict(one('shade', 0, 0), shape='points', pts=RING, n=5, rise=1, face=1), one('shadowlord', SQ[0] - 4, SQ[1] + 14, hero=1, face=1, k=2.2), one('shadowlord', SQ[0] - 30, SQ[1] + 10, hero=2, face=1, k=1.7), one('shadowlord', SQ[0] + 26, SQ[1] + 10, hero=2, face=-1, k=1.7)]}
clean = dict(ep, name='cover18', duration=1, shots=[shot], captions=[], cards=[], flashes=[], audio={'sfx': [], 'voice': []}, hud={'from': 999, 'to': 1000, 'day': 16}); clean.pop('fadeOut', None)
os.makedirs(os.path.join(ROOT, 'out', 'cover18'), exist_ok=True)
json.dump(clean, open(os.path.join(ROOT, 'episodes', 'day18', 'cover.json'), 'w'))
subprocess.run(['node', 'engine/render.js', 'stills', 'episodes/day18/cover.json', 'out/cover18/bg', '0.5'], cwd=ROOT, check=True, capture_output=True)
im = Image.open(os.path.join(ROOT, 'out', 'cover18', 'bg_0.50.png')).convert('RGB'); W, H = im.size
sh = Image.new('L', (W, H), 0); d = ImageDraw.Draw(sh)
for y in range(H):
    a = max(0, 1 - y / 520) * 150 + max(0, (y - 1380) / 540) * 190; d.line([(0, y), (W, y)], fill=int(min(255, a)))
im = Image.composite(Image.new('RGB', (W, H), (20, 8, 4)), im, sh)
F = lambda s: ImageFont.truetype('/tmp/anton-latin-400-normal.ttf', s)
d = ImageDraw.Draw(im)
def text(cx, y, parts, size, stroke=10):
    f = F(size); tot = sum(d.textlength(t, font=f) for t, _ in parts); x0 = cx - tot / 2
    for t, c in parts: d.text((x0, y), t, font=f, fill=c, stroke_width=stroke, stroke_fill=(12, 10, 8)); x0 += d.textlength(t, font=f)
text(W / 2, 96, [('INFINITE ', (255, 212, 59)), ('WOOD', (255, 255, 255))], 104, 9)
text(W / 2, 214, [('DAY 18', (235, 40, 34))], 250, 13)
text(W / 2, 1510, [('THE SHADOW CLAN', (255, 212, 59))], 140, 11)
text(W / 2, 1668, [("THEY CAN BE ANYONE'S SHADOW.", (255, 255, 255))], 70, 8)
f = F(48); t = '1 FOLLOWER = 1 HOUSE'; w = d.textlength(t, font=f); d.rounded_rectangle([W / 2 - w / 2 - 80, 1802, W / 2 + w / 2 + 80, 1872], 35, fill=(52, 199, 89)); d.text((W / 2 - w / 2, 1806), t, font=f, fill=(12, 30, 14))
im.save(os.path.join(ROOT, 'out', 'cover18', 'infinite-wood-day18-cover.jpg'), quality=93); print('cover ok', im.size)
