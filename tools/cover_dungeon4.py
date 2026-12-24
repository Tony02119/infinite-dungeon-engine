"""Infinite Dungeon · Day 4 cover: the fight in coil 3, the necromancer behind his skeletons, the priest's beam; Zero grinning in a medallion.
python3 -I tools/cover_dungeon4.py  ->  out/cover-dungeon4/infinite-dungeon-day4-cover.jpg"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ep = json.load(open(os.path.join(ROOT, 'episodes', 'dungeon4', 'episode.json')))
def aim(X, Y, Z, sx, sy, IS):
    fx, fy = X - Z, Y - Z; p, q = (sx - 270) / (0.8660254 * IS), (sy - 480) / (0.5 * IS)
    return [round(fx - (p + q) / 2, 3), round(fy - (q - p) / 2, 3), IS]
import sys; sys.path.insert(0, os.path.join(ROOT, 'tools')); from dg_path import U as PU, at as PAT
C3 = PU(3, 45)
import math
NU = C3 + 6.0; SP = list(PAT(NU)); q = PAT(C3 + 7.4); v = (-6 - q[0], -6 - q[1]); L = math.hypot(*v); ZB = (q[0] + v[0] / L * 1.5, q[1] + v[1] / L * 1.5, q[2])
ZERO = dict(nu=NU, ndir=-1, nCast=1, nWisp=0.55, sumP=SP, sumDraw=1, sumFire=0.4, zx=ZB[0], zy=ZB[1], zz=ZB[2], zf=-1, zmouth=2, zears=1, zglow=1)
BASE = dict(dg=1, dgAmb=1, dgTorch=1, dgTorchS=1, dgHeart=1, dgVeins=1, dgPhase=0.12, tilt23=0, dgZB=-100, sk=1, skHide=1, dgShield=1, dgDoor=1, dgStair=1, dgVault=1, dgVGold=1, dgVTop=1, dgGold=0, dgEngr=0.7, dgCoin1=1, dgPit=1, slN=3, pitJunk=1, pitBones=0, dgArrow=1, peye=1, qu=C3 - 0.6, qGap=1.25, qkAtk=1, qaAtk=1, qpAtk=1, qLight=0.5, qBeam=0.6, qBeamT=list(PAT(C3 + 1.0 + 3.3)), pu=C3 + 1.0, pN=4, pGap=1.1, pdir=-1, padv=1, pflare=1, pash=3, pStag=0.3, pshat=0.85, praise=0.5, pRStag=0.22, ashP=list(PAT(C3 + 4.3)), ashA=0.6, ashBurn=1)
def shot(t0, c, extra):
    return {'t0': t0, 't1': t0 + 1, 'cam': [[0] + c, [1] + c], 'set': {**BASE, **ZERO, **extra}, 'night': 0, 'noHud': True, 'drift': 0, 'push': 0, 'px': True, 'crowds': []}
P1 = PAT(C3 + 1.6); shots = [shot(0, aim(P1[0], P1[1], P1[2] + 0.8, 270, 520, 46), {}), shot(1, aim(ZB[0], ZB[1], ZB[2] + 0.75, 270, 480, 150), {'qu': None, 'pu': None, 'nu': None, 'sumFire': 0})]
clean = dict(ep, name='cover dungeon 4', duration=2, shots=shots, captions=[], cards=[], flashes=[], audio={'sfx': [], 'voice': []}, hud={'from': 999, 'to': 1000, 'day': 4}); clean.pop('fadeOut', None); clean.pop('title', None)
out = os.path.join(ROOT, 'out', 'cover-dungeon4'); os.makedirs(out, exist_ok=True)
json.dump(clean, open(os.path.join(ROOT, 'episodes', 'dungeon4', 'cover.json'), 'w'))
subprocess.run(['node', 'engine/render.js', 'stills', 'episodes/dungeon4/cover.json', 'out/cover-dungeon4/bg', '0.5', '1.5'], cwd=ROOT, check=True, capture_output=True)
im = Image.open(os.path.join(out, 'bg_0.50.png')).convert('RGB'); W, H = im.size
sh = Image.new('L', (W, H), 0); d = ImageDraw.Draw(sh)
for y in range(H):
    a = max(0, 1 - y / 500) * 170 + max(0, (y - 1500) / 420) * 215; d.line([(0, y), (W, y)], fill=int(min(255, a)))
im = Image.composite(Image.new('RGB', (W, H), (6, 6, 20)), im, sh)
# Zero in a medallion
z = Image.open(os.path.join(out, 'bg_1.50.png')).convert('RGB'); S, R = 640, 168
z = z.crop((W // 2 - S // 2, 930 - S // 2, W // 2 + S // 2, 930 + S // 2)).resize((2 * R, 2 * R), Image.LANCZOS)
cx, cy = W - 200, 1290; m = Image.new('L', (2 * R, 2 * R), 0); ImageDraw.Draw(m).ellipse([0, 0, 2 * R - 1, 2 * R - 1], fill=255)
d = ImageDraw.Draw(im); d.ellipse([cx - R - 20, cy - R - 20, cx + R + 20, cy + R + 20], fill=(10, 10, 18)); d.ellipse([cx - R - 12, cy - R - 12, cx + R + 12, cy + R + 12], fill=(255, 212, 59))
im.paste(z, (cx - R, cy - R), m); d = ImageDraw.Draw(im); d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=(10, 10, 18), width=6)
F = lambda s: ImageFont.truetype(os.path.join(ROOT, 'assets', 'anton-latin-400-normal.ttf'), s)
def text(cx_, y, parts, size, stroke=10):
    f = F(size); tot = sum(d.textlength(t, font=f) for t, _ in parts); x0 = cx_ - tot / 2
    for t, c in parts: d.text((x0, y), t, font=f, fill=c, stroke_width=stroke, stroke_fill=(10, 10, 18)); x0 += d.textlength(t, font=f)
text(W / 2, 92, [('INFINITE ', (255, 212, 59)), ('DUNGEON', (255, 255, 255))], 104, 9)
text(W / 2, 204, [('DAY 4', (255, 62, 84))], 212, 12)
text(W / 2, 1540, [('THE NECROMANCER', (138, 245, 154))], 118, 12)
text(W / 2, 1738, [('BREAK THEM... THEY GET ', (255, 255, 255)), ('BACK UP', (255, 62, 84)), ('.', (255, 255, 255))], 58, 8)
f = F(46); t = '2 BUILDS A DAY · INSTAGRAM + TIKTOK'; w = d.textlength(t, font=f); d.rounded_rectangle([W / 2 - w / 2 - 80, 1818, W / 2 + w / 2 + 80, 1884], 33, fill=(52, 199, 89)); d.text((W / 2 - w / 2, 1820), t, font=f, fill=(12, 30, 14))
im.save(os.path.join(out, 'infinite-dungeon-day4-cover.jpg'), quality=93); print('cover ok', im.size)
