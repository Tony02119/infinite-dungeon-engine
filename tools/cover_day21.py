"""Infinite Wood · Day 21 cover: the Ice Spirit rising from the glowing frozen lake + the titles.
python3 -I tools/cover_day21.py  ->  out/cover20/infinite-wood-day21-cover.jpg"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ep = json.load(open(os.path.join(ROOT, 'episodes', 'day21', 'episode.json'))); D16 = json.load(open(os.path.join(ROOT, 'data', 'day20.json')))
D21 = json.load(open(os.path.join(ROOT, 'data', 'day21.json'))); LX, LY = D21['lake']; HY = LY - 14 - 26.6 * 4.2; zoom = 1.9
shot = {'t0': 0, 't1': 1, 'cam': [[0, LX, HY + 90, zoom], [1, LX, HY + 90, zoom]], 'set': {'nightTint': [0.86, 0.92, 1.0], 'lake21': 1, 'isx21': LX, 'isy21': LY, 'isz21': 20, 'isrise21': 1, 'iswake21': 1, 'isbless21': 0.6, 'snow21': 1, 'arch21': 0}, 'night': 0, 'noHud': True, 'drift': 0, 'push': 0, 'crowds': []}
clean = dict(ep, name='cover21', duration=1, shots=[shot], captions=[], cards=[], flashes=[], audio={'sfx': [], 'voice': []}, hud={'from': 999, 'to': 1000, 'day': 16}); clean.pop('fadeOut', None)
os.makedirs(os.path.join(ROOT, 'out', 'cover21'), exist_ok=True)
json.dump(clean, open(os.path.join(ROOT, 'episodes', 'day21', 'cover.json'), 'w'))
subprocess.run(['node', 'engine/render.js', 'stills', 'episodes/day21/cover.json', 'out/cover21/bg', '0.5'], cwd=ROOT, check=True, capture_output=True)
im = Image.open(os.path.join(ROOT, 'out', 'cover21', 'bg_0.50.png')).convert('RGB'); W, H = im.size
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
text(W / 2, 214, [('DAY 21', (235, 40, 34))], 250, 13)
text(W / 2, 1510, [('THE ICE SPIRIT', (255, 212, 59))], 124, 11)
text(W / 2, 1668, [('THE FROZEN NORTH JUST WOKE UP.', (255, 255, 255))], 70, 8)
f = F(48); t = '1 FOLLOWER = 1 HOUSE'; w = d.textlength(t, font=f); d.rounded_rectangle([W / 2 - w / 2 - 80, 1802, W / 2 + w / 2 + 80, 1872], 35, fill=(52, 199, 89)); d.text((W / 2 - w / 2, 1806), t, font=f, fill=(12, 30, 14))
im.save(os.path.join(ROOT, 'out', 'cover21', 'infinite-wood-day21-cover.jpg'), quality=93); print('cover ok', im.size)
