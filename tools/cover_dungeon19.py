"""Infinite Dungeon · Day 19 cover: the ghost screaming at the gate, the last dead player with the red key in front of it.
A still of the episode at 7.6 s without the HUD, captions or cards. python3 -I tools/cover_dungeon19.py  ->  out/cover-dungeon19/infinite-dungeon-day19-cover.jpg"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ep = json.load(open(os.path.join(ROOT, 'episodes', 'dungeon19', 'episode.json')))
clean = dict(ep, name='cover dungeon 19', captions=[], cards=[], flashes=[], audio={'sfx': [], 'voice': []}, hud={'from': 999, 'to': 1000, 'day': 19}); clean.pop('fadeOut', None)
out = os.path.join(ROOT, 'out', 'cover-dungeon19'); os.makedirs(out, exist_ok=True)
json.dump(clean, open(os.path.join(ROOT, 'episodes', 'dungeon19', 'cover.json'), 'w'))
subprocess.run(['node', 'engine/render.js', 'stills', 'episodes/dungeon19/cover.json', os.path.join(out, 'bg'), '7.6'], cwd=ROOT, check=True, capture_output=True)
im = Image.open(os.path.join(out, 'bg_7.60.png')).convert('RGB'); W, H = im.size
sh = Image.new('L', (W, H), 0); d = ImageDraw.Draw(sh)
for y in range(H):
    a = max(0, 1 - y / 520) * 190 + max(0, (y - 1360) / 560) * 235; d.line([(0, y), (W, y)], fill=int(min(255, a)))
im = Image.composite(Image.new('RGB', (W, H), (6, 6, 14)), im, sh); d = ImageDraw.Draw(im)
F = lambda s: ImageFont.truetype(os.path.join(ROOT, 'assets', 'anton-latin-400-normal.ttf'), s)
def text(cx_, y, parts, size, stroke=10):
    f = F(size); tot = sum(d.textlength(t, font=f) for t, _ in parts); x0 = cx_ - tot / 2
    for t, c in parts: d.text((x0, y), t, font=f, fill=c, stroke_width=stroke, stroke_fill=(10, 10, 18)); x0 += d.textlength(t, font=f)
text(W / 2, 92, [('INFINITE ', (255, 212, 59)), ('DUNGEON', (255, 255, 255))], 104, 9)
text(W / 2, 204, [('DAY 19', (255, 62, 84))], 212, 12)
text(W / 2, 1430, [('I SENT ', (255, 255, 255)), ('A GHOST', (190, 230, 255))], 128, 13)
text(W / 2, 1585, [('IT WORKED', (255, 212, 59))], 160, 13)
f = F(46); t = "THE TOP COMMENT DECIDES"; w = d.textlength(t, font=f); d.rounded_rectangle([W / 2 - w / 2 - 50, 1808, W / 2 + w / 2 + 50, 1874], 33, fill=(52, 199, 89)); d.text((W / 2 - w / 2, 1810), t, font=f, fill=(12, 14, 12))
im.save(os.path.join(out, 'infinite-dungeon-day19-cover.jpg'), quality=93); print('cover ok', im.size)
