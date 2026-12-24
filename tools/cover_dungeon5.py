"""Infinite Dungeon · Day 5 cover: the ledge of the Heart room, Ginger the golem, Zero's golden spirit slamming the second dwarf; Ginger in a medallion.
python3 -I tools/cover_dungeon5.py  ->  out/cover-dungeon5/infinite-dungeon-day5-cover.jpg
(The clearer variant of 27 Nov, Ginger and Zero big in the chalk circle, is tools/cover_dungeon5_clair.py; Tony kept this one.)"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ep = json.load(open(os.path.join(ROOT, 'episodes', 'dungeon5', 'episode.json')))
def aim(X, Y, Z, sx, sy, IS):
    fx, fy = X - Z, Y - Z; p, q = (sx - 270) / (0.8660254 * IS), (sy - 480) / (0.5 * IS)
    return [round(fx - (p + q) / 2, 3), round(fy - (q - p) / 2, 3), IS]
import sys; sys.path.insert(0, os.path.join(ROOT, 'tools')); from dg_path import U as PU, at as PAT
C3 = PU(3, 45)
import math
NU = C3 + 6.0; SP = list(PAT(NU)); q = PAT(C3 + 7.4); v = (-6 - q[0], -6 - q[1]); L = math.hypot(*v); ZB = (q[0] + v[0] / L * 1.5, q[1] + v[1] / L * 1.5, q[2])
END = PU('end'); D1 = PAT(END - 0.15)
ZERO = dict(nu=NU, ndir=-1, sumP=SP, sumDraw=1, zx=-5.75, zy=-4.5, zz=-61.0, zf=-1, zmouth=1, zears=0.6, zglow=1, gx=-6.3, gy=-2.9, gz=-61.0, gf=-1, gAwake=1, gCarve=1, gUp=1, gPunch=1, gSmile=0,
            w2x=-6.2, w2y=-3.35, w2z=-61.0, wf2=-1, wSw2=0.5, wFear=1, spA=1, spRise=1, spSw=0.55, spF=-1, spK=3.2, spMouth=3, w1x=D1[0], w1y=D1[1], w1z=-61.0, wDown1=0.45, peye=1)
BASE = dict(dg=1, dgAmb=1, dgTorch=1, dgTorchS=1, dgHeart=1, dgVeins=1, dgPhase=0.12, tilt23=0, dgZB=-100, sk=1, skHide=1, dgShield=1, dgDoor=1, dgStair=1, dgVault=1, dgVGold=1, dgVTop=1, dgGold=0, dgEngr=0.7, dgCoin1=1, dgPit=1, slN=3, pitJunk=1, pitBones=0, dgArrow=1, peye=1, qu=C3 - 0.6, qGap=1.25, qkAtk=1, qaAtk=1, qpAtk=1, qLight=0.5, qBeam=0.6, qBeamT=list(PAT(C3 + 1.0 + 3.3)), pu=C3 + 1.0, pN=4, pGap=1.1, pdir=-1, padv=1, pflare=1, pash=3, pStag=0.3, pshat=0.85, praise=0.5, pRStag=0.22, ashP=list(PAT(C3 + 4.3)), ashA=0.6, ashBurn=1)
def shot(t0, c, extra):
    return {'t0': t0, 't1': t0 + 1, 'cam': [[0] + c, [1] + c], 'set': {**BASE, **ZERO, **extra}, 'night': 0, 'noHud': True, 'drift': 0, 'push': 0, 'px': True, 'crowds': []}
shots = [shot(0, aim(-6.2, -3.6, -59.0, 270, 500, 40), {}), shot(1, aim(-6.24, -2.84, -58.95, 270, 480, 150), {'spA': 0, 'gPunch': 0, 'gSmile': 1, 'w1x': None, 'w2x': None})]
clean = dict(ep, name='cover dungeon 5', duration=2, shots=shots, captions=[], cards=[], flashes=[], audio={'sfx': [], 'voice': []}, hud={'from': 999, 'to': 1000, 'day': 5}); clean.pop('fadeOut', None); clean.pop('title', None)
out = os.path.join(ROOT, 'out', 'cover-dungeon5'); os.makedirs(out, exist_ok=True)
json.dump(clean, open(os.path.join(ROOT, 'episodes', 'dungeon5', 'cover.json'), 'w'))
subprocess.run(['node', 'engine/render.js', 'stills', 'episodes/dungeon5/cover.json', 'out/cover-dungeon5/bg', '0.5', '1.5'], cwd=ROOT, check=True, capture_output=True)
im = Image.open(os.path.join(out, 'bg_0.50.png')).convert('RGB'); W, H = im.size
sh = Image.new('L', (W, H), 0); d = ImageDraw.Draw(sh)
for y in range(H):
    a = max(0, 1 - y / 500) * 170 + max(0, (y - 1500) / 420) * 215; d.line([(0, y), (W, y)], fill=int(min(255, a)))
im = Image.composite(Image.new('RGB', (W, H), (6, 6, 20)), im, sh)
# Ginger in a medallion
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
text(W / 2, 204, [('DAY 5', (255, 62, 84))], 212, 12)
text(W / 2, 1540, [('GINGER', (242, 145, 63))], 150, 12)
text(W / 2, 1738, [("ZERO'S ", (255, 255, 255)), ('BEST FRIEND', (255, 212, 59)), ('... AND A ', (255, 255, 255)), ('GHOST', (255, 214, 120)), ('.', (255, 255, 255))], 54, 8)
f = F(46); t = '2 BUILDS A DAY · INSTAGRAM + TIKTOK'; w = d.textlength(t, font=f); d.rounded_rectangle([W / 2 - w / 2 - 80, 1818, W / 2 + w / 2 + 80, 1884], 33, fill=(52, 199, 89)); d.text((W / 2 - w / 2, 1820), t, font=f, fill=(12, 30, 14))
im.save(os.path.join(out, 'infinite-dungeon-day5-cover.jpg'), quality=93); print('cover ok', im.size)
