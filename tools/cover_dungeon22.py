"""Infinite Dungeon · Day 22 cover: the cut-in of Minus casting, the open book in his hands, over the gate.
A still of the episode at 39.98 s without the HUD, captions or cards. python3 -I tools/cover_dungeon22.py  ->  out/cover-dungeon22/infinite-dungeon-day22-cover.jpg"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ep = json.load(open(os.path.join(ROOT, 'episodes', 'dungeon22', 'episode.json')))
clean = dict(ep, name='cover dungeon 22', captions=[], cards=[], flashes=[], audio={'sfx': [], 'voice': []}, hud={'from': 999, 'to': 1000, 'day': 22}); clean.pop('fadeOut', None)
out = os.path.join(ROOT, 'out', 'cover-dungeon22'); os.makedirs(out, exist_ok=True)
json.dump(clean, open(os.path.join(ROOT, 'episodes', 'dungeon22', 'cover.json'), 'w'))
subprocess.run(['node', 'engine/render.js', 'stills', 'episodes/dungeon22/cover.json', os.path.join(out, 'bg'), '39.98'], cwd=ROOT, check=True, capture_output=True)
im = Image.open(os.path.join(out, 'bg_39.98.png')).convert('RGB'); W, H = im.size
sh = Image.new('L', (W, H), 0); d = ImageDraw.Draw(sh)
for y in range(H):
    a = max(0, 1 - y / 520) * 150 + max(0, (y - 1500) / 420) * 235; d.line([(0, y), (W, y)], fill=int(min(255, a)))
im = Image.composite(Image.new('RGB', (W, H), (6, 6, 14)), im, sh); d = ImageDraw.Draw(im)
F = lambda s: ImageFont.truetype(os.path.join(ROOT, 'assets', 'anton-latin-400-normal.ttf'), s)
def text(cx_, y, parts, size, stroke=10):
    f = F(size); tot = sum(d.textlength(t, font=f) for t, _ in parts); x0 = cx_ - tot / 2
    for t, c in parts: d.text((x0, y), t, font=f, fill=c, stroke_width=stroke, stroke_fill=(10, 10, 18)); x0 += d.textlength(t, font=f)
text(W / 2, 92, [('INFINITE ', (255, 212, 59)), ('DUNGEON', (255, 255, 255))], 104, 9)
text(W / 2, 204, [('DAY 22', (255, 62, 84))], 212, 12)
text(W / 2, 1478, [('MINUS OPENED', (255, 255, 255))], 104, 12)
text(W / 2, 1596, [('THE BOOK', (190, 140, 255))], 150, 13)
f = F(46); t = "THE HERO ARRIVES TOMORROW"; w = d.textlength(t, font=f); d.rounded_rectangle([W / 2 - w / 2 - 50, 1826, W / 2 + w / 2 + 50, 1892], 33, fill=(230, 70, 50)); d.text((W / 2 - w / 2, 1828), t, font=f, fill=(255, 255, 255))
im.save(os.path.join(out, 'infinite-dungeon-day22-cover.jpg'), quality=93); print('cover ok', im.size)
