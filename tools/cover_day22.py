"""Infinite Wood · Day 21 cover: the Ice Spirit rising from the glowing frozen lake + the titles.
python3 -I tools/cover_day22.py  ->  out/cover20/infinite-wood-day22-cover.jpg"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ep = json.load(open(os.path.join(ROOT, 'episodes', 'day22', 'episode.json'))); D16 = json.load(open(os.path.join(ROOT, 'data', 'day20.json')))
D22 = json.load(open(os.path.join(ROOT, 'data', 'day22.json'))); zoom = 0.1
shot = {'t0': 0, 't1': 1, 'cam': [[0, 0, -1100, zoom], [1, 0, -1100, zoom]], 'set': {'nightTint': [0.62, 0.68, 0.98], 'ring22': 1, 'dome22': 1, 'dglow22': 1.7, 'arch21': 0}, 'night': 0.6, 'noHud': True, 'drift': 0, 'push': 0, 'crowds': []}
clean = dict(ep, name='cover22', duration=1, shots=[shot], captions=[], cards=[], flashes=[], audio={'sfx': [], 'voice': []}, hud={'from': 999, 'to': 1000, 'day': 16}); clean.pop('fadeOut', None)
os.makedirs(os.path.join(ROOT, 'out', 'cover22'), exist_ok=True)
json.dump(clean, open(os.path.join(ROOT, 'episodes', 'day22', 'cover.json'), 'w'))
subprocess.run(['node', 'engine/render.js', 'stills', 'episodes/day22/cover.json', 'out/cover22/bg', '0.5'], cwd=ROOT, check=True, capture_output=True)
im = Image.open(os.path.join(ROOT, 'out', 'cover22', 'bg_0.50.png')).convert('RGB'); W, H = im.size
sh = Image.new('L', (W, H), 0); d = ImageDraw.Draw(sh)
for y in range(H):
    a = max(0, 1 - y / 520) * 150 + max(0, (y - 1380) / 540) * 190; d.line([(0, y), (W, y)], fill=int(min(255, a)))
im = Image.composite(Image.new('RGB', (W, H), (6, 14, 24)), im, sh)
F = lambda s: ImageFont.truetype('/tmp/anton-latin-400-normal.ttf', s)
d = ImageDraw.Draw(im)
def text(cx, y, parts, size, stroke=10):
    f = F(size); tot = sum(d.textlength(t, font=f) for t, _ in parts); x0 = cx - tot / 2
    for t, c in parts: d.text((x0, y), t, font=f, fill=c, stroke_width=stroke, stroke_fill=(12, 10, 8)); x0 += d.textlength(t, font=f)
text(W / 2, 96, [('INFINITE ', (255, 212, 59)), ('WOOD', (255, 255, 255))], 104, 9)
text(W / 2, 214, [('DAY 22', (235, 40, 34))], 250, 13)
text(W / 2, 1510, [('THE DOME OF TIME', (255, 212, 59))], 124, 11)
text(W / 2, 1668, [('SOMEONE LEARNED TO STOP TIME.', (255, 255, 255))], 70, 8)
f = F(48); t = '1 FOLLOWER = 1 HOUSE'; w = d.textlength(t, font=f); d.rounded_rectangle([W / 2 - w / 2 - 80, 1802, W / 2 + w / 2 + 80, 1872], 35, fill=(52, 199, 89)); d.text((W / 2 - w / 2, 1806), t, font=f, fill=(12, 30, 14))
im.save(os.path.join(ROOT, 'out', 'cover22', 'infinite-wood-day22-cover.jpg'), quality=93); print('cover ok', im.size)
