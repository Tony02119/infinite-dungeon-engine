"""Infinite Dungeon · Day 24 cover: the ORC KING roars (cut-in cn24 = 3, after the flash), a little smaller, without the HUD, captions or cards.
python3 -I tools/cover_dungeon24.py  ->  out/cover-dungeon24/infinite-dungeon-day24-cover.jpg"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ep = json.load(open(os.path.join(ROOT, 'episodes', 'dungeon24', 'episode.json')))
clean = dict(ep, name='cover dungeon 24', captions=[], cards=[], flashes=[], audio={'sfx': [], 'voice': []}, hud={'from': 999, 'to': 1000, 'day': 24}); clean.pop('fadeOut', None)
sh = next(s for s in clean['shots'] if s['set'].get('cn24') == 3)                        # the evolution
sh['set'] = dict(sh['set'], ezU=0.76, anImp=0); sh['cam'] = [[0, 2, 6, 0.86], [1, 2, 6, 0.86]]; sh['drift'] = 0; sh.pop('shakes', None)
tc = '%.2f' % (sh['t0'] + 2.6)
out = os.path.join(ROOT, 'out', 'cover-dungeon24'); os.makedirs(out, exist_ok=True)
json.dump(clean, open(os.path.join(ROOT, 'episodes', 'dungeon24', 'cover.json'), 'w'))
subprocess.run(['node', 'engine/render.js', 'stills', 'episodes/dungeon24/cover.json', os.path.join(out, 'bg'), tc], cwd=ROOT, check=True, capture_output=True)
im = Image.open(os.path.join(out, 'bg_%s.png' % tc)).convert('RGB'); W, H = im.size
sh_ = Image.new('L', (W, H), 0); d = ImageDraw.Draw(sh_)
for y in range(H):
    a = max(0, 1 - y / 500) * 170 + max(0, (y - 1380) / 420) * 245; d.line([(0, y), (W, y)], fill=int(min(255, a)))
im = Image.composite(Image.new('RGB', (W, H), (6, 6, 14)), im, sh_); d = ImageDraw.Draw(im)
F = lambda s: ImageFont.truetype(os.path.join(ROOT, 'assets', 'anton-latin-400-normal.ttf'), s)
def text(cx_, y, parts, size, stroke=10):
    f = F(size); tot = sum(d.textlength(t, font=f) for t, _ in parts); x0 = cx_ - tot / 2
    for t, c in parts: d.text((x0, y), t, font=f, fill=c, stroke_width=stroke, stroke_fill=(10, 10, 18)); x0 += d.textlength(t, font=f)
text(W / 2, 92, [('INFINITE ', (255, 212, 59)), ('DUNGEON', (255, 255, 255))], 104, 9)
text(W / 2, 204, [('DAY 24', (255, 62, 84))], 212, 12)
text(W / 2, 1462, [('EVERY MONSTER', (255, 255, 255))], 118, 12)
text(W / 2, 1590, [('EVOLVED', (201, 166, 255))], 176, 13)
f = F(46); t = "EVEN ME"; w = d.textlength(t, font=f); d.rounded_rectangle([W / 2 - w / 2 - 50, 1826, W / 2 + w / 2 + 50, 1892], 33, fill=(230, 70, 50)); d.text((W / 2 - w / 2, 1828), t, font=f, fill=(255, 255, 255))
im.save(os.path.join(out, 'infinite-dungeon-day24-cover.jpg'), quality=93); print('cover ok', im.size, 'frame', tc)
