"""Infinite Dungeon · Day 14 cover: midnight, the gate of @lv.gray1, the guards with blue visors, the stranger in white knocking; Zero on the wall.
python3 -I tools/cover_dungeon14.py  ->  out/cover-dungeon14/infinite-dungeon-day14-cover.jpg"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ep = json.load(open(os.path.join(ROOT, 'episodes', 'dungeon14', 'episode.json')))
def fin(v): return v[-1][1] if isinstance(v, list) and v and isinstance(v[0], list) and not isinstance(v[-1][1], list) else v
q = 0.70710678; C30, S30 = 0.8660254, 0.5
def GW(sx, d, h): return (-11.5 + q * (sx + d), -11.5 + q * (d - sx), h)
def A(X, Y, Z, sx, sy, IS): p, r = (sx - 270) / (C30 * IS), (sy - 480) / (S30 * IS); return [round(X - Z - (p + r) / 2, 3), round(Y - Z - (r - p) / 2, 3), IS]
base = next(s for s in ep['shots'] if s['set'].get('stHands') == 1 and s['set'].get('gtKn'))
S = {k: fin(v) for k, v in base['set'].items()}; S.update(stD=2.75, stHands=1, stKnock=1, gtKn=[0.05], dgLab=[])
shots = [dict(t0=0, t1=1, cam=[[0] + A(*GW(0, 3.7, 3.6), 270, 545, 41), [1] + A(*GW(0, 3.7, 3.6), 270, 545, 41)], set=S, night=0, noHud=True, drift=0, push=0, logz=True, px=True, cy=960)]
clean = dict(ep, name='cover dungeon 14', duration=1, shots=shots, captions=[], cards=[], flashes=[], audio={'sfx': [], 'voice': []}, hud={'from': 999, 'to': 1000, 'day': 14}); clean.pop('fadeOut', None)
out = os.path.join(ROOT, 'out', 'cover-dungeon14'); os.makedirs(out, exist_ok=True)
json.dump(clean, open(os.path.join(ROOT, 'episodes', 'dungeon14', 'cover.json'), 'w'))
subprocess.run(['node', 'engine/render.js', 'stills', 'episodes/dungeon14/cover.json', 'out/cover-dungeon14/bg', '0.25'], cwd=ROOT, check=True, capture_output=True)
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
text(W / 2, 204, [('DAY 14', (255, 62, 84))], 212, 12)
text(W / 2, 1430, [('A STRANGER ', (255, 255, 255)), ('KNOCKED', (255, 62, 84))], 128, 13)
text(W / 2, 1610, [('LET HIM IN? ', (255, 212, 59)), ('YES OR NO', (255, 255, 255))], 92, 9)
f = F(46); t = "NEW HERE? START WITH THIS ONE"; w = d.textlength(t, font=f); d.rounded_rectangle([W / 2 - w / 2 - 50, 1808, W / 2 + w / 2 + 50, 1874], 33, fill=(52, 199, 89)); d.text((W / 2 - w / 2, 1810), t, font=f, fill=(12, 14, 12))
im.save(os.path.join(out, 'infinite-dungeon-day14-cover.jpg'), quality=93); print('cover ok', im.size)
