"""Infinite Dungeon · Day 6 cover: the Dragon King's egg in its crater in front of the cave (it fell from the sky), cracked and burning, its eye open; Kars on the top, Zero by it; Kars in a medallion.
python3 -I tools/cover_dungeon6.py  ->  out/cover-dungeon6/infinite-dungeon-day6-cover.jpg"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ep = json.load(open(os.path.join(ROOT, 'episodes', 'dungeon6', 'episode.json')))
def aim(X, Y, Z, sx, sy, IS):
    fx, fy = X - Z, Y - Z; p, q = (sx - 270) / (0.8660254 * IS), (sy - 480) / (0.5 * IS)
    return [round(fx - (p + q) / 2, 3), round(fy - (q - p) / 2, 3), IS]
def fin(v): return v[-1][1] if isinstance(v, list) and v and isinstance(v[0], list) else v
TB = ep['duration'] - 6.0
base = next(s for s in ep['shots'] if s['t0'] <= TB < s['t1'])                    # take 13: Zero by the egg, Kars on the top
S = {k: fin(v) for k, v in base['set'].items()}; S.pop('dgLab', None); S['dgPhase'] = 3.2
EG = S['egP']; KZ = S['kz']
S.update(egGlow=0.75, egHalo=0.25, egCrack=1, egEye=1, egSmoke=0, kExc=0.3, kSpit=0, kS=1.3, zx=EG[0] + 1.2, zy=EG[1] + 0.05, zz=0.0, zf=-1, zhug=0, zmouth=2, zears=1, zglow=1, zlooky=-0.6, egWingG=0)
def shot(t0, c, extra):
    return {'t0': t0, 't1': t0 + 1, 'cam': [[0] + c, [1] + c], 'set': dict(S, **extra), 'night': 0, 'noHud': True, 'logz': True, 'drift': 0, 'push': 0, 'px': True, 'crowds': [], 'cy': 960}
shots = [shot(0, aim(EG[0] + 0.25, EG[1] + 0.1, EG[2] + 0.8, 270, 520, 96), {}), shot(1, aim(EG[0], EG[1], KZ + 0.25, 270, 480, 330), {'zx': None})]
clean = dict(ep, name='cover dungeon 6', duration=2, shots=shots, captions=[], cards=[], flashes=[], audio={'sfx': [], 'voice': []}, hud={'from': 999, 'to': 1000, 'day': 6}); clean.pop('fadeOut', None); clean.pop('title', None)
out = os.path.join(ROOT, 'out', 'cover-dungeon6'); os.makedirs(out, exist_ok=True)
json.dump(clean, open(os.path.join(ROOT, 'episodes', 'dungeon6', 'cover.json'), 'w'))
subprocess.run(['node', 'engine/render.js', 'stills', 'episodes/dungeon6/cover.json', 'out/cover-dungeon6/bg', '0.5', '1.5'], cwd=ROOT, check=True, capture_output=True)
im = Image.open(os.path.join(out, 'bg_0.50.png')).convert('RGB'); W, H = im.size
sh = Image.new('L', (W, H), 0); d = ImageDraw.Draw(sh)
for y in range(H):
    a = max(0, 1 - y / 520) * 175 + max(0, (y - 1480) / 440) * 220; d.line([(0, y), (W, y)], fill=int(min(255, a)))
im = Image.composite(Image.new('RGB', (W, H), (8, 5, 12)), im, sh)
z = Image.open(os.path.join(out, 'bg_1.50.png')).convert('RGB'); S_, R = 560, 168                                    # Kars in a medallion
z = z.crop((W // 2 - S_ // 2, 960 - S_ // 2, W // 2 + S_ // 2, 960 + S_ // 2)).resize((2 * R, 2 * R), Image.LANCZOS)
cx, cy = 196, 1250; m = Image.new('L', (2 * R, 2 * R), 0); ImageDraw.Draw(m).ellipse([0, 0, 2 * R - 1, 2 * R - 1], fill=255)
d = ImageDraw.Draw(im); d.ellipse([cx - R - 20, cy - R - 20, cx + R + 20, cy + R + 20], fill=(10, 10, 18)); d.ellipse([cx - R - 12, cy - R - 12, cx + R + 12, cy + R + 12], fill=(255, 106, 58))
im.paste(z, (cx - R, cy - R), m); d = ImageDraw.Draw(im); d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=(10, 10, 18), width=6)
F = lambda s: ImageFont.truetype(os.path.join(ROOT, 'assets', 'anton-latin-400-normal.ttf'), s)
def text(cx_, y, parts, size, stroke=10):
    f = F(size); tot = sum(d.textlength(t, font=f) for t, _ in parts); x0 = cx_ - tot / 2
    for t, c in parts: d.text((x0, y), t, font=f, fill=c, stroke_width=stroke, stroke_fill=(10, 10, 18)); x0 += d.textlength(t, font=f)
text(W / 2, 92, [('INFINITE ', (255, 212, 59)), ('DUNGEON', (255, 255, 255))], 104, 9)
text(W / 2, 204, [('DAY 6', (255, 62, 84))], 212, 12)
text(W / 2, 1528, [('DRAGON EGG', (255, 120, 50))], 156, 12)
text(W / 2, 1735, [('WE HAVE TO ', (255, 255, 255)), ('RAISE', (255, 212, 59)), (' THE MONSTER WHO ', (255, 255, 255)), ('KILLED US', (255, 90, 70)), ('.', (255, 255, 255))], 48, 8)
f = F(46); t = '2 BUILDS A DAY · INSTAGRAM + TIKTOK'; w = d.textlength(t, font=f); d.rounded_rectangle([W / 2 - w / 2 - 80, 1818, W / 2 + w / 2 + 80, 1884], 33, fill=(52, 199, 89)); d.text((W / 2 - w / 2, 1820), t, font=f, fill=(12, 30, 14))
im.save(os.path.join(out, 'infinite-dungeon-day6-cover.jpg'), quality=93); print('cover ok', im.size)
