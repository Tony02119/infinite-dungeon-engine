"""Infinite Dungeon · Day 13 cover: 2:59 PM, the cafe, she holds his phone; a clock at 2:59:59; in a medallion, Zero lifting One under the Heart.
python3 -I tools/cover_dungeon13.py  ->  out/cover-dungeon13/infinite-dungeon-day13-cover.jpg"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ep = json.load(open(os.path.join(ROOT, 'episodes', 'dungeon13', 'episode.json')))
def fin(v): return v[-1][1] if isinstance(v, list) and v and isinstance(v[0], list) else v
def rcam(X, Y, sx, sy, IS):
    p, q = (sx - 270) / (0.8660254 * IS), (sy - 480) / (0.5 * IS); return [round(X - (p + q) / 2, 3), round(Y - (q - p) / 2, 3), IS]
# the café: line 3, the hero stained and smug under the chandelier, Preston and the ex
base = next(s for s in ep['shots'] if s['set'].get('set9') == 'cafe' and s['set'].get('night12') == 0 and s['set'].get('c9', {}).get('ex', {}).get('af') == 'phone' and s['set'].get('c9', {}).get('ex', {}).get('e') == 'angry')
R = {k: fin(v) for k, v in base['set'].items() if not k.startswith('c9_')}; R.update(life9=0, dgLab=[], icz9=1.3, mood12=0, fz12=0, spill12=0, spotA12=0, tfz=None)
R['c9'] = dict(R['c9']); R['c9']['hero'] = dict(R['c9']['hero'], e='shock', af=None); R['c9']['ex'] = dict(R['c9']['ex'], e='angry', af='phone', phoneGlow=1, talk=0); R.update(count13=0, split13=0, sched13=0)
# the dungeon: the last shot, Zero crowned, the dragon asleep on his shoulder
zs = next(s for s in ep['shots'] if s['set'].get('bdUp') == 1 and s['set'].get('bdJet13') is not None)
Z = {k: fin(v) for k, v in zs['set'].items()}; Z.pop('dgLab', None); Z.update(bdJet13=0, carve13=0, trq13=6, dark13=0.25)
def shot(t0, c, st, extra):
    return dict({'t0': t0, 't1': t0 + 1, 'cam': [[0] + c, [1] + c], 'set': {k: v for k, v in st.items() if v is not None}, 'night': 0, 'noHud': True, 'drift': 0, 'push': 0, 'crowds': [], 'cy': 960}, **extra)
shots = [shot(0, rcam(5.6, 2.8, 270, 560, 165), R, {}), shot(1, zs['cam'][0][1:3] + [zs['cam'][0][3] * 1.15], Z, {'logz': True, 'px': True})]
clean = dict(ep, name='cover dungeon 13', duration=2, shots=shots, captions=[], cards=[], flashes=[], audio={'sfx': [], 'voice': []}, hud={'from': 999, 'to': 1000, 'day': 13}); clean.pop('fadeOut', None)
out = os.path.join(ROOT, 'out', 'cover-dungeon13'); os.makedirs(out, exist_ok=True)
json.dump(clean, open(os.path.join(ROOT, 'episodes', 'dungeon13', 'cover.json'), 'w'))
subprocess.run(['node', 'engine/render.js', 'stills', 'episodes/dungeon13/cover.json', 'out/cover-dungeon13/bg', '0.5', '1.5'], cwd=ROOT, check=True, capture_output=True)
im = Image.open(os.path.join(out, 'bg_0.50.png')).convert('RGB'); W, H = im.size
sh = Image.new('L', (W, H), 0); d = ImageDraw.Draw(sh)
for y in range(H):
    a = max(0, 1 - y / 560) * 185 + max(0, (y - 1380) / 540) * 235; d.line([(0, y), (W, y)], fill=int(min(255, a)))
im = Image.composite(Image.new('RGB', (W, H), (8, 5, 12)), im, sh)
z = Image.open(os.path.join(out, 'bg_1.50.png')).convert('RGB'); R_ = 150
S_ = 780; zc = (440, 1400); z = z.crop((zc[0] - S_ // 2, zc[1] - S_ // 2, zc[0] + S_ // 2, zc[1] + S_ // 2)).resize((2 * R_, 2 * R_), Image.LANCZOS)
cx, cy = 235, 700; m = Image.new('L', (2 * R_, 2 * R_), 0); ImageDraw.Draw(m).ellipse([0, 0, 2 * R_ - 1, 2 * R_ - 1], fill=255)
d = ImageDraw.Draw(im); d.ellipse([cx - R_ - 20, cy - R_ - 20, cx + R_ + 20, cy + R_ + 20], fill=(10, 10, 18)); d.ellipse([cx - R_ - 12, cy - R_ - 12, cx + R_ + 12, cy + R_ + 12], fill=(255, 212, 59))
im.paste(z, (cx - R_, cy - R_), m); d = ImageDraw.Draw(im); d.ellipse([cx - R_, cy - R_, cx + R_, cy + R_], outline=(10, 10, 18), width=6)
F = lambda s: ImageFont.truetype(os.path.join(ROOT, 'assets', 'anton-latin-400-normal.ttf'), s)
def text(cx_, y, parts, size, stroke=10):
    f = F(size); tot = sum(d.textlength(t, font=f) for t, _ in parts); x0 = cx_ - tot / 2
    for t, c in parts: d.text((x0, y), t, font=f, fill=c, stroke_width=stroke, stroke_fill=(10, 10, 18)); x0 += d.textlength(t, font=f)
f = F(34); t = 'HIS NAME: ONE'; w = d.textlength(t, font=f); d.rounded_rectangle([cx - w / 2 - 24, cy + R_ + 4, cx + w / 2 + 24, cy + R_ + 62], 29, fill=(255, 212, 59)); d.text((cx - w / 2, cy + R_ + 6), t, font=f, fill=(20, 14, 4))
text(W / 2, 92, [('INFINITE ', (255, 212, 59)), ('DUNGEON', (255, 255, 255))], 104, 9)
text(W / 2, 204, [('DAY 13', (255, 62, 84))], 212, 12)
text(W / 2, 1420, [('SHE HAS MY PHONE', (255, 154, 213))], 132, 13)
text(W / 2, 1610, [('10 SECONDS TO ', (255, 255, 255)), ('3:00', (255, 62, 84))], 92, 9)
f = F(46); t = 'WHAT DO I DO? · COMMENT'; w = d.textlength(t, font=f); d.rounded_rectangle([W / 2 - w / 2 - 60, 1808, W / 2 + w / 2 + 60, 1874], 33, fill=(52, 199, 89)); d.text((W / 2 - w / 2, 1810), t, font=f, fill=(12, 30, 14))
im.save(os.path.join(out, 'infinite-dungeon-day13-cover.jpg'), quality=93); print('cover ok', im.size)
