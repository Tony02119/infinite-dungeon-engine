"""Infinite Sea · Day 1 cover: the old ship on the open sea, and under it the shape of the Kraken, as big as an island.
python3 -I tools/cover_sea1.py  ->  out/cover-sea1/infinite-sea-day1-cover.jpg"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ep = json.load(open(os.path.join(ROOT, 'episodes', 'sea1', 'episode.json')))
q = 0.70710678; C30, S30 = 0.8660254, 0.5; SH = (-15.5, -15.5)
def SW(u, v, h=0.0): return (SH[0] + q * (u + v), SH[1] + q * (v - u), h)
def A(X, Y, Z, sx, sy, IS): p, r = (sx - 270) / (C30 * IS), (sy - 480) / (S30 * IS); return [round(X - Z - (p + r) / 2, 3), round(Y - Z - (r - p) / 2, 3), IS]
k1, k2 = SW(-1.0, 4.5), SW(-1.0, 2.0)
S = dict(sea=1, seaSun=0.45, shA=1, seaSwell=1, tilt23=0.0, krA=1, krPose=0, krDir=1, krEye=0, krS=1.25, krTop=1, ksS=1.55, ksEye=1, ksX=k1[0], ksY=k1[1], krX=k2[0], krY=k2[1], krZ=-17.0,
         zsA=1, zsU=-3.5, zsV=0.4, zsF=1, zsLand=1, zsFear=1, zsLooky=1, nmA=0)
P = SW(0.8, 0.0, 2.2)
shots = [dict(t0=0, t1=1, cam=[[0] + A(*P, 270, 500, 18), [1] + A(*P, 270, 500, 18)], set=S, night=0, noHud=True, drift=0, push=0, logz=True, px=True, cy=960)]
clean = dict(ep, name='cover sea 1', duration=1, shots=shots, captions=[], cards=[], flashes=[], audio={'sfx': [], 'voice': []}, hud={'from': 999, 'to': 1000, 'day': 1}); clean.pop('fadeOut', None)
out = os.path.join(ROOT, 'out', 'cover-sea1'); os.makedirs(out, exist_ok=True)
json.dump(clean, open(os.path.join(ROOT, 'episodes', 'sea1', 'cover.json'), 'w'))
subprocess.run(['node', 'engine/render.js', 'stills', 'episodes/sea1/cover.json', 'out/cover-sea1/bg', '0.6'], cwd=ROOT, check=True, capture_output=True)
im = Image.open(os.path.join(out, 'bg_0.60.png')).convert('RGB'); W, H = im.size
sh = Image.new('L', (W, H), 0); d = ImageDraw.Draw(sh)
for y in range(H):
    a = max(0, 1 - y / 470) * 170 + max(0, (y - 1380) / 540) * 225; d.line([(0, y), (W, y)], fill=int(min(255, a)))
im = Image.composite(Image.new('RGB', (W, H), (4, 14, 30)), im, sh); d = ImageDraw.Draw(im)
F = lambda s: ImageFont.truetype(os.path.join(ROOT, 'assets', 'anton-latin-400-normal.ttf'), s)
def text(cx_, y, parts, size, stroke=10):
    f = F(size); tot = sum(d.textlength(t, font=f) for t, _ in parts); x0 = cx_ - tot / 2
    for t, c in parts: d.text((x0, y), t, font=f, fill=c, stroke_width=stroke, stroke_fill=(8, 12, 22)); x0 += d.textlength(t, font=f)
text(W / 2, 92, [('INFINITE ', (255, 212, 59)), ('SEA', (255, 255, 255))], 104, 9)
text(W / 2, 204, [('DAY 1', (255, 62, 84))], 212, 12)
text(W / 2, 1440, [("SOMETHING'S ", (255, 255, 255)), ('UNDER', (255, 212, 59))], 118, 13)
text(W / 2, 1585, [('MY SHIP', (255, 70, 80))], 160, 13)
f = F(46); t = "1 FOLLOW = 1 SAILOR"; w = d.textlength(t, font=f); d.rounded_rectangle([W / 2 - w / 2 - 50, 1808, W / 2 + w / 2 + 50, 1874], 33, fill=(94, 200, 255)); d.text((W / 2 - w / 2, 1810), t, font=f, fill=(8, 14, 24))
im.save(os.path.join(out, 'infinite-sea-day1-cover.jpg'), quality=93); print('cover ok', im.size)
