"""Infinite Dungeon · Day 8 cover: Zero, the goblin shaman, staff raised before the Heart, violet eyes; in a medallion, his first spell hits a knight.
python3 -I tools/cover_dungeon8.py  ->  out/cover-dungeon8/infinite-dungeon-day8-cover.jpg"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ep = json.load(open(os.path.join(ROOT, 'episodes', 'dungeon8', 'episode.json')))
def aim(X, Y, Z, sx, sy, IS):
    fx, fy = X - Z, Y - Z; p, q = (sx - 270) / (0.8660254 * IS), (sy - 480) / (0.5 * IS)
    return [round(fx - (p + q) / 2, 3), round(fy - (q - p) / 2, 3), IS]
def fin(v): return v[-1][1] if isinstance(v, list) and v and isinstance(v[0], list) else v
base = next(s for s in ep['shots'] if any('TONIJOSHA' in (l.get('sub') or '') for l in fin(s['set'].get('dgLab', [])) or []))      # take 3: ZERO, THE GOBLIN SHAMAN
S = {k: fin(v) for k, v in base['set'].items()}; S.pop('dgLab', None); S['dgPhase'] = 3.2
S.update(zcast=1, zsham=1, zstaff=1, zeyeV=1, zmouth=2, zears=1, zglow=1, zAura=0.15, kSleep=0, kExc=0.4)
S = {k: v for k, v in S.items() if v is not None}
night = next(s for s in ep['shots'] if 'zs1T' in s['set'])
N = {k: fin(v) for k, v in night['set'].items()}; N.update(zs1=0.82, zsB1=0, n1Hit=0.25, n1Down=0, n1Fear=1, zs2=0, zsB2=0, n2Hit=0, n2Down=0, zcast=1, zpop=1, zPuf=1, zmouth=2); N['dgPhase'] = 3.2
def shot(t0, c, extra, base_=None):
    st = dict(base_ or S, **extra); st = {k: v for k, v in st.items() if v is not None}
    return {'t0': t0, 't1': t0 + 1, 'cam': [[0] + c, [1] + c], 'set': st, 'night': 0, 'noHud': True, 'logz': True, 'drift': 0, 'push': 0, 'px': True, 'crowds': [], 'cy': 960}
ZLB = -39.18; HZF = round(ZLB - 9.4, 2)
ZP = night['set']; zu = fin(ZP['zu'])
shots = [shot(0, aim(-47.75, -1.1, HZF + 0.95, 215, 500, 150), {}), shot(1, aim(*json.load(open(os.path.join(ROOT, 'episodes', 'dungeon8', 'fgz.json'))), 270, 480, 70), {}, N)]
clean = dict(ep, name='cover dungeon 8', duration=2, shots=shots, captions=[], cards=[], flashes=[], audio={'sfx': [], 'voice': []}, hud={'from': 999, 'to': 1000, 'day': 8}); clean.pop('fadeOut', None); clean.pop('title', None)
out = os.path.join(ROOT, 'out', 'cover-dungeon8'); os.makedirs(out, exist_ok=True)
json.dump(clean, open(os.path.join(ROOT, 'episodes', 'dungeon8', 'cover.json'), 'w'))
subprocess.run(['node', 'engine/render.js', 'stills', 'episodes/dungeon8/cover.json', 'out/cover-dungeon8/bg', '0.5', '1.5'], cwd=ROOT, check=True, capture_output=True)
im = Image.open(os.path.join(out, 'bg_0.50.png')).convert('RGB'); W, H = im.size
sh = Image.new('L', (W, H), 0); d = ImageDraw.Draw(sh)
for y in range(H):
    a = max(0, 1 - y / 520) * 175 + max(0, (y - 1480) / 440) * 220; d.line([(0, y), (W, y)], fill=int(min(255, a)))
im = Image.composite(Image.new('RGB', (W, H), (8, 5, 12)), im, sh)
z = Image.open(os.path.join(out, 'bg_1.50.png')).convert('RGB'); S_, R = 700, 178                                    # the two forms in a medallion
S_ = 860; z = z.crop((W // 2 - S_ // 2, 1000 - S_ // 2, W // 2 + S_ // 2, 1000 + S_ // 2)).resize((2 * R, 2 * R), Image.LANCZOS)
cx, cy = 870, 1120; m = Image.new('L', (2 * R, 2 * R), 0); ImageDraw.Draw(m).ellipse([0, 0, 2 * R - 1, 2 * R - 1], fill=255)
d = ImageDraw.Draw(im); d.ellipse([cx - R - 20, cy - R - 20, cx + R + 20, cy + R + 20], fill=(10, 10, 18)); d.ellipse([cx - R - 12, cy - R - 12, cx + R + 12, cy + R + 12], fill=(185, 140, 255))
im.paste(z, (cx - R, cy - R), m); d = ImageDraw.Draw(im); d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=(10, 10, 18), width=6)
F = lambda s: ImageFont.truetype(os.path.join(ROOT, 'assets', 'anton-latin-400-normal.ttf'), s)
def text(cx_, y, parts, size, stroke=10):
    f = F(size); tot = sum(d.textlength(t, font=f) for t, _ in parts); x0 = cx_ - tot / 2
    for t, c in parts: d.text((x0, y), t, font=f, fill=c, stroke_width=stroke, stroke_fill=(10, 10, 18)); x0 += d.textlength(t, font=f)
f = F(40); t = 'HIS FIRST SPELL'; w = d.textlength(t, font=f); d.rounded_rectangle([cx - w / 2 - 24, cy + R + 4, cx + w / 2 + 24, cy + R + 62], 29, fill=(185, 140, 255)); d.text((cx - w / 2, cy + R + 6), t, font=f, fill=(12, 30, 14))
text(W / 2, 92, [('INFINITE ', (255, 212, 59)), ('DUNGEON', (255, 255, 255))], 104, 9)
text(W / 2, 204, [('DAY 8', (255, 62, 84))], 212, 12)
text(W / 2, 1500, [('THE ', (255, 255, 255)), ('GOBLIN SHAMAN', (200, 168, 255))], 128, 12)
text(W / 2, 1690, [('2 KNIGHTS. ', (255, 255, 255)), ('2 SPELLS.', (150, 255, 170))], 62, 8)
f = F(46); t = 'WHAT DO WE BUILD NEXT? COMMENT'; w = d.textlength(t, font=f); d.rounded_rectangle([W / 2 - w / 2 - 60, 1808, W / 2 + w / 2 + 60, 1874], 33, fill=(52, 199, 89)); d.text((W / 2 - w / 2, 1810), t, font=f, fill=(12, 30, 14))
im.save(os.path.join(out, 'infinite-dungeon-day8-cover.jpg'), quality=93); print('cover ok', im.size)
