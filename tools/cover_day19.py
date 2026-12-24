"""Infinite Wood · Day 17 cover: a clean still of the engine (the commander's griffin over the canyon, wolves' rock in the corner) + the titles.
python3 -I tools/cover_day19.py  ->  out/cover19/infinite-wood-day19-cover.jpg"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ep = json.load(open(os.path.join(ROOT, 'episodes', 'day19', 'episode.json'))); D16 = json.load(open(os.path.join(ROOT, 'data', 'day19.json')))
GX, GY = -210, 905; zoom = 3.0
one = lambda kind, xx, yy, **kw: dict({'kind': kind, 'shape': 'block', 'n': 1, 'x': xx, 'y': yy, 'w': 1, 'h': 1, 'jit': 0.01}, **kw)
shot = {'t0': 0, 't1': 1, 'cam': [[0, GX, GY - 34, zoom], [1, GX, GY - 34, zoom]], 'set': {'nightTint': [1.0, 0.80, 0.62], 'gold19': 1, 'coinrain19': 0.7, 'town19': 1, 'wall19': 1, 'founder19': 1}, 'night': 0.18, 'noHud': True, 'drift': 0, 'push': 0,
        'crowds': [one('merchant', GX - 12, GY + 2, hero=1, face=1, k=1.6, hand=1), one('merchant', GX + 12, GY + 2, hero=2, face=-1, k=1.5), one('merchant', GX + 30, GY + 3, hero=3, face=-1, k=1.45)]}
clean = dict(ep, name='cover19', duration=1, shots=[shot], captions=[], cards=[], flashes=[], audio={'sfx': [], 'voice': []}, hud={'from': 999, 'to': 1000, 'day': 16}); clean.pop('fadeOut', None)
os.makedirs(os.path.join(ROOT, 'out', 'cover19'), exist_ok=True)
json.dump(clean, open(os.path.join(ROOT, 'episodes', 'day19', 'cover.json'), 'w'))
subprocess.run(['node', 'engine/render.js', 'stills', 'episodes/day19/cover.json', 'out/cover19/bg', '0.5'], cwd=ROOT, check=True, capture_output=True)
im = Image.open(os.path.join(ROOT, 'out', 'cover19', 'bg_0.50.png')).convert('RGB'); W, H = im.size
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
text(W / 2, 214, [('DAY 19', (235, 40, 34))], 250, 13)
text(W / 2, 1510, [('THE MERCHANT GUILD', (255, 212, 59))], 118, 11)
text(W / 2, 1668, [('GOLD FOR A WHOLE NEW TOWN.', (255, 255, 255))], 70, 8)
f = F(48); t = '1 FOLLOWER = 1 HOUSE'; w = d.textlength(t, font=f); d.rounded_rectangle([W / 2 - w / 2 - 80, 1802, W / 2 + w / 2 + 80, 1872], 35, fill=(52, 199, 89)); d.text((W / 2 - w / 2, 1806), t, font=f, fill=(12, 30, 14))
im.save(os.path.join(ROOT, 'out', 'cover19', 'infinite-wood-day19-cover.jpg'), quality=93); print('cover ok', im.size)
