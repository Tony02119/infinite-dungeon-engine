"""Infinite Dungeon · Day 5 cover, clear variant (27 Nov, not used: Tony kept the first cover). Ginger (both upgrades) and Zero, big, in the glowing chalk circle outside the cave.
python3 -I tools/cover_dungeon5.py  ->  out/cover-dungeon5/infinite-dungeon-day5-cover-clair.jpg"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ep = json.load(open(os.path.join(ROOT, 'episodes', 'dungeon5', 'episode.json')))
def aim(X, Y, Z, sx, sy, IS):
    fx, fy = X - Z, Y - Z; p, q = (sx - 270) / (0.8660254 * IS), (sy - 480) / (0.5 * IS)
    return [round(fx - (p + q) / 2, 3), round(fy - (q - p) / 2, 3), IS]
def fin(v): return v[-1][1] if isinstance(v, list) and v and isinstance(v[0], list) else v
base = next(s for s in ep['shots'] if s['t0'] <= 44.5 < s['t1'])          # take 4, outside: Ginger by the rock, Zero beside him
S = {k: fin(v) for k, v in base['set'].items()}; S.pop('dgLab', None); S['dgPhase'] = 39.5
S.update(gUp=2, gHug=0.6, gf=1, gcFire=0.6, gSmile=1, gLook=0.8, zx=-5.65, zy=-5.45, zhug=1, zmouth=2, zears=1, zwig=1)
cam = aim(-6.3, -6.1, 1.3, 270, 470, 125)
shot = {'t0': 0, 't1': 1, 'cam': [[0] + cam, [1] + cam], 'set': S, 'night': 0, 'noHud': True, 'drift': 0, 'push': 0, 'px': True, 'crowds': [], 'cy': 960}
clean = dict(ep, name='cover dungeon 5', duration=1, shots=[shot], captions=[], cards=[], flashes=[], audio={'sfx': [], 'voice': []}, hud={'from': 999, 'to': 1000, 'day': 5}); clean.pop('fadeOut', None); clean.pop('title', None)
out = os.path.join(ROOT, 'out', 'cover-dungeon5'); os.makedirs(out, exist_ok=True)
json.dump(clean, open(os.path.join(ROOT, 'episodes', 'dungeon5', 'cover.json'), 'w'))
subprocess.run(['node', 'engine/render.js', 'stills', 'episodes/dungeon5/cover.json', 'out/cover-dungeon5/bg', '0.5'], cwd=ROOT, check=True, capture_output=True)
im = Image.open(os.path.join(out, 'bg_0.50.png')).convert('RGB'); W, H = im.size
sh = Image.new('L', (W, H), 0); d = ImageDraw.Draw(sh)                    # dark at the top and the bottom, for the words
for y in range(H):
    a = max(0, 1 - y / 560) ** 1.3 * 215 + max(0, (y - 1380) / 540) ** 1.2 * 235; d.line([(0, y), (W, y)], fill=int(min(255, a)))
vg = Image.new('L', (W, H), 0); ImageDraw.Draw(vg).ellipse([-260, 200, W + 260, H - 200], fill=255); vg = vg.filter(ImageFilter.GaussianBlur(160))
sh = Image.composite(sh, Image.eval(sh, lambda v: max(v, 120)), vg)       # a soft vignette around the two friends
im = Image.composite(Image.new('RGB', (W, H), (8, 10, 22)), im, sh)
d = ImageDraw.Draw(im)
F = lambda s: ImageFont.truetype(os.path.join(ROOT, 'assets', 'anton-latin-400-normal.ttf'), s)
def text(cx_, y, parts, size, stroke=10):
    f = F(size); tot = sum(d.textlength(t, font=f) for t, _ in parts); x0 = cx_ - tot / 2
    for t, c in parts: d.text((x0, y), t, font=f, fill=c, stroke_width=stroke, stroke_fill=(10, 10, 18)); x0 += d.textlength(t, font=f)
text(W / 2, 96, [('INFINITE ', (255, 212, 59)), ('DUNGEON', (255, 255, 255))], 92, 8)
text(W / 2, 196, [('DAY 5', (255, 62, 84))], 228, 13)
text(W / 2, 1478, [('GINGER', (242, 145, 63))], 176, 13)
text(W / 2, 1712, [("ZERO'S NEW ", (255, 255, 255)), ('BEST FRIEND', (255, 212, 59))], 74, 9)
im.save(os.path.join(out, 'infinite-dungeon-day5-cover-clair.jpg'), quality=93); print('cover ok', im.size)
