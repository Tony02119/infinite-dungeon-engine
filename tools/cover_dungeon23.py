"""Infinite Dungeon · Day 23 cover: the cut-in of the clash, the sword of the Legendary Hero on the shield of Minus.
A still of the episode at the clash, smaller and lower (clS / clDy of cnClash23) so both faces sit between the title and the text, without the HUD, captions or cards.
python3 -I tools/cover_dungeon23.py  ->  out/cover-dungeon23/infinite-dungeon-day23-cover.jpg"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ep = json.load(open(os.path.join(ROOT, 'episodes', 'dungeon23', 'episode.json')))
clean = dict(ep, name='cover dungeon 23', captions=[], cards=[], flashes=[], audio={'sfx': [], 'voice': []}, hud={'from': 999, 'to': 1000, 'day': 23}); clean.pop('fadeOut', None)
sh = next(s for s in clean['shots'] if s['set'].get('cn23') == 3)                        # the clash
sh['set'] = dict(sh['set'], clS=0.77, clDy=22); sh.pop('shakes', None)
tc = '%.2f' % (sh['t0'] + 2.08)                                                           # both in place, just before the hit
out = os.path.join(ROOT, 'out', 'cover-dungeon23'); os.makedirs(out, exist_ok=True)
json.dump(clean, open(os.path.join(ROOT, 'episodes', 'dungeon23', 'cover.json'), 'w'))
subprocess.run(['node', 'engine/render.js', 'stills', 'episodes/dungeon23/cover.json', os.path.join(out, 'bg'), tc], cwd=ROOT, check=True, capture_output=True)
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
text(W / 2, 204, [('DAY 23', (255, 62, 84))], 212, 12)
text(W / 2, 1486, [('THE LEGENDARY HERO', (255, 255, 255))], 100, 12)
text(W / 2, 1596, [('IS HERE', (255, 212, 59))], 168, 13)
f = F(46); t = "HIS SWORD TOUCHED MY HEART"; w = d.textlength(t, font=f); d.rounded_rectangle([W / 2 - w / 2 - 50, 1826, W / 2 + w / 2 + 50, 1892], 33, fill=(230, 70, 50)); d.text((W / 2 - w / 2, 1828), t, font=f, fill=(255, 255, 255))
im.save(os.path.join(out, 'infinite-dungeon-day23-cover.jpg'), quality=93); print('cover ok', im.size, 'frame', tc)
