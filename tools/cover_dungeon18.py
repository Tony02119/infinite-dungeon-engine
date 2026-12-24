"""Infinite Dungeon · Day 18 cover: the giant worm out of the ground at the gate, its maw open over the line of the dead.
python3 -I tools/cover_dungeon18.py  ->  out/cover-dungeon18/infinite-dungeon-day18-cover.jpg"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ep = json.load(open(os.path.join(ROOT, 'episodes', 'dungeon18', 'episode.json')))
def fin(v): return v[-1][1] if isinstance(v, list) and v and isinstance(v[0], list) and not isinstance(v[-1][1], list) else v
q = 0.70710678; C30, S30 = 0.8660254, 0.5
def GW(sx, d, h): return (-11.5 + q * (sx + d), -11.5 + q * (d - sx), h)
def A(X, Y, Z, sx, sy, IS): p, r = (sx - 270) / (C30 * IS), (sy - 480) / (S30 * IS); return [round(X - Z - (p + r) / 2, 3), round(Y - Z - (r - p) / 2, 3), IS]
base = ep['shots'][0]
S = {k: fin(v) for k, v in base['set'].items()}; S.update(dgLab=[], wsA=1, wsOpen=1)
HZF = -48.58; ZF = HZF - 11.2; VERT = (-51.55, -2.05, (HZF + ZF) / 2 + 0.9)
q_ = 0.70710678; GWC = (-11.5 + q_ * (0 + 6.0), -11.5 + q_ * 6.0, 3.6)
shots = [dict(t0=0, t1=1, cam=[[0] + A(*GWC, 270, 520, 30), [1] + A(*GWC, 270, 520, 30)], set=S, night=0, noHud=True, drift=0, push=0, logz=True, px=True, cy=960)]
clean = dict(ep, name='cover dungeon 18', duration=1, shots=shots, captions=[], cards=[], flashes=[], audio={'sfx': [], 'voice': []}, hud={'from': 999, 'to': 1000, 'day': 18}); clean.pop('fadeOut', None)
out = os.path.join(ROOT, 'out', 'cover-dungeon18'); os.makedirs(out, exist_ok=True)
json.dump(clean, open(os.path.join(ROOT, 'episodes', 'dungeon18', 'cover.json'), 'w'))
subprocess.run(['node', 'engine/render.js', 'stills', 'episodes/dungeon18/cover.json', 'out/cover-dungeon18/bg', '0.25'], cwd=ROOT, check=True, capture_output=True)
im = Image.open(os.path.join(out, 'bg_0.25.png')).convert('RGB'); W, H = im.size
sh = Image.new('L', (W, H), 0); d = ImageDraw.Draw(sh)
for y in range(H):
    a = max(0, 1 - y / 520) * 190 + max(0, (y - 1360) / 560) * 235; d.line([(0, y), (W, y)], fill=int(min(255, a)))
im = Image.composite(Image.new('RGB', (W, H), (6, 6, 14)), im, sh); d = ImageDraw.Draw(im)
F = lambda s: ImageFont.truetype(os.path.join(ROOT, 'assets', 'anton-latin-400-normal.ttf'), s)
def text(cx_, y, parts, size, stroke=10):
    f = F(size); tot = sum(d.textlength(t, font=f) for t, _ in parts); x0 = cx_ - tot / 2
    for t, c in parts: d.text((x0, y), t, font=f, fill=c, stroke_width=stroke, stroke_fill=(10, 10, 18)); x0 += d.textlength(t, font=f)
text(W / 2, 92, [('INFINITE ', (255, 212, 59)), ('DUNGEON', (255, 255, 255))], 104, 9)
text(W / 2, 204, [('DAY 18', (255, 62, 84))], 212, 12)
text(W / 2, 1430, [('MY WORM ', (255, 176, 160)), ('WAS', (255, 255, 255))], 128, 13)
text(W / 2, 1585, [('HUNGRY', (255, 70, 80))], 160, 13)
f = F(46); t = "THE TOP COMMENT DECIDES"; w = d.textlength(t, font=f); d.rounded_rectangle([W / 2 - w / 2 - 50, 1808, W / 2 + w / 2 + 50, 1874], 33, fill=(52, 199, 89)); d.text((W / 2 - w / 2, 1810), t, font=f, fill=(12, 14, 12))
im.save(os.path.join(out, 'infinite-dungeon-day18-cover.jpg'), quality=93); print('cover ok', im.size)
