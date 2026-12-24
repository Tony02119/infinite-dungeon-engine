"""Infinite Dungeon · Day 3 cover: the diorama in section with the treasure room full of gold under the Heart + Zero on his heap in a medallion.
python3 -I tools/cover_dungeon3.py  ->  out/cover-dungeon3/infinite-dungeon-day3-cover.jpg"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ep = json.load(open(os.path.join(ROOT, 'episodes', 'dungeon3', 'episode.json')))
def aim(X, Y, Z, sx, sy, IS):
    fx, fy = X - Z, Y - Z; p, q = (sx - 270) / (0.8660254 * IS), (sy - 480) / (0.5 * IS)
    return [round(fx - (p + q) / 2, 3), round(fy - (q - p) / 2, 3), IS]
ZERO = dict(zx=-1.398, zy=-3.295, zz=-10.286, zmouth=2, zears=1, zglow=1, zwig=1, zlook=0.3, zf=-1)
BASE = dict(dg=1, dgAmb=1, dgTorch=1, dgTorchS=1, dgHeart=1, dgVeins=1, dgPhase=0.12, tilt23=0, dgZB=-100, sk=1, skHide=1, dgShield=1, dgDoor=1, dgStair=1, dgVault=1, dgVGold=1, dgVTop=1, dgGold=0, dgEngr=0.7, dgCoin1=1, dgPit=1, slN=2, dgHatch=1, gu=61, gN=1, gfall=0.78, gfear=1, slLook=-1, slMouth=1)
def shot(t0, c, extra):
    return {'t0': t0, 't1': t0 + 1, 'cam': [[0] + c, [1] + c], 'set': dict(BASE, **ZERO, **extra), 'night': 0, 'noHud': True, 'drift': 0, 'push': 0, 'px': True, 'crowds': []}
shots = [shot(0, aim(-1.6, -1.6, -12.4, 250, 455, 60), {}), shot(1, aim(-1.398, -3.295, -9.406, 270, 480, 150), {'gu': None})]
clean = dict(ep, name='cover dungeon 3', duration=2, shots=shots, captions=[], cards=[], flashes=[], audio={'sfx': [], 'voice': []}, hud={'from': 999, 'to': 1000, 'day': 3}); clean.pop('fadeOut', None); clean.pop('title', None)
out = os.path.join(ROOT, 'out', 'cover-dungeon3'); os.makedirs(out, exist_ok=True)
json.dump(clean, open(os.path.join(ROOT, 'episodes', 'dungeon3', 'cover.json'), 'w'))
subprocess.run(['node', 'engine/render.js', 'stills', 'episodes/dungeon3/cover.json', 'out/cover-dungeon3/bg', '0.5', '1.5'], cwd=ROOT, check=True, capture_output=True)
im = Image.open(os.path.join(out, 'bg_0.50.png')).convert('RGB'); W, H = im.size
sh = Image.new('L', (W, H), 0); d = ImageDraw.Draw(sh)
for y in range(H):
    a = max(0, 1 - y / 500) * 170 + max(0, (y - 1500) / 420) * 215; d.line([(0, y), (W, y)], fill=int(min(255, a)))
im = Image.composite(Image.new('RGB', (W, H), (6, 6, 20)), im, sh)
# Zero in a medallion
z = Image.open(os.path.join(out, 'bg_1.50.png')).convert('RGB'); S, R = 640, 168
z = z.crop((W // 2 - S // 2, 930 - S // 2, W // 2 + S // 2, 930 + S // 2)).resize((2 * R, 2 * R), Image.LANCZOS)
cx, cy = W - 200, 1330; m = Image.new('L', (2 * R, 2 * R), 0); ImageDraw.Draw(m).ellipse([0, 0, 2 * R - 1, 2 * R - 1], fill=255)
d = ImageDraw.Draw(im); d.ellipse([cx - R - 20, cy - R - 20, cx + R + 20, cy + R + 20], fill=(10, 10, 18)); d.ellipse([cx - R - 12, cy - R - 12, cx + R + 12, cy + R + 12], fill=(255, 212, 59))
im.paste(z, (cx - R, cy - R), m); d = ImageDraw.Draw(im); d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=(10, 10, 18), width=6)
F = lambda s: ImageFont.truetype(os.path.join(ROOT, 'assets', 'anton-latin-400-normal.ttf'), s)
def text(cx_, y, parts, size, stroke=10):
    f = F(size); tot = sum(d.textlength(t, font=f) for t, _ in parts); x0 = cx_ - tot / 2
    for t, c in parts: d.text((x0, y), t, font=f, fill=c, stroke_width=stroke, stroke_fill=(10, 10, 18)); x0 += d.textlength(t, font=f)
text(cx, cy + R + 2, [('ZERO', (143, 212, 90))], 76, 8)
text(W / 2, 92, [('INFINITE ', (255, 212, 59)), ('DUNGEON', (255, 255, 255))], 104, 9)
text(W / 2, 204, [('DAY 3', (255, 62, 84))], 212, 12)
text(W / 2, 1540, [('THE PIT', (255, 212, 59))], 136, 12)
text(W / 2, 1738, [('2 SLIMES. ALWAYS ', (255, 255, 255)), ('HUNGRY', (255, 62, 84)), ('.', (255, 255, 255))], 62, 8)
f = F(46); t = 'TOP COMMENT = 1 BUILD A DAY'; w = d.textlength(t, font=f); d.rounded_rectangle([W / 2 - w / 2 - 80, 1818, W / 2 + w / 2 + 80, 1884], 33, fill=(52, 199, 89)); d.text((W / 2 - w / 2, 1820), t, font=f, fill=(12, 30, 14))
im.save(os.path.join(out, 'infinite-dungeon-day3-cover.jpg'), quality=93); print('cover ok', im.size)
