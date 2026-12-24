"""Infinite Dungeon · Day 11 cover: in his own café, a coffee in his hand, a wink; "UNDER NEW MANAGEMENT" on the counter; in a medallion, the dwarves' mint.
python3 -I tools/cover_dungeon11.py  ->  out/cover-dungeon11/infinite-dungeon-day11-cover.jpg"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ep = json.load(open(os.path.join(ROOT, 'episodes', 'dungeon11', 'episode.json')))
def fin(v): return v[-1][1] if isinstance(v, list) and v and isinstance(v[0], list) else v
def rcam(X, Y, sx, sy, IS):
    p, q = (sx - 270) / (0.8660254 * IS), (sy - 480) / (0.5 * IS); return [round(X - (p + q) / 2, 3), round(Y - (q - p) / 2, 3), IS]
# the café: the hook shot (take 1), the hero at his table with a coffee
base = next(s for s in ep['shots'] if s['set'].get('set9') == 'cafe' and s['set'].get('c9', {}).get('hero', {}).get('e') == 'wink' and s['set']['c9']['hero'].get('sit'))
R = {k: fin(v) for k, v in base['set'].items()}; R.update(life9=0, dgLab=[], icz9=1.0)
# the mint: the press close-up (take 13)
zs = next(s for s in ep['shots'] if s['set'].get('mtPress') is not None and s['cam'][0][3] >= 105)
Z = {k: fin(v) for k, v in zs['set'].items()}; Z.pop('dgLab', None); Z.update(mtPile=0.9, mtPress=3.62)
def shot(t0, c, st, extra):
    return dict({'t0': t0, 't1': t0 + 1, 'cam': [[0] + c, [1] + c], 'set': {k: v for k, v in st.items() if v is not None}, 'night': 0, 'noHud': True, 'drift': 0, 'push': 0, 'crowds': [], 'cy': 960}, **extra)
shots = [shot(0, rcam(4.15, 5.4, 300, 610, 150), R, {}), shot(1, zs['cam'][0][1:3] + [zs['cam'][0][3]], Z, {'logz': True, 'px': True})]
clean = dict(ep, name='cover dungeon 11', duration=2, shots=shots, captions=[], cards=[], flashes=[], audio={'sfx': [], 'voice': []}, hud={'from': 999, 'to': 1000, 'day': 11}); clean.pop('fadeOut', None)
out = os.path.join(ROOT, 'out', 'cover-dungeon11'); os.makedirs(out, exist_ok=True)
json.dump(clean, open(os.path.join(ROOT, 'episodes', 'dungeon11', 'cover.json'), 'w'))
subprocess.run(['node', 'engine/render.js', 'stills', 'episodes/dungeon11/cover.json', 'out/cover-dungeon11/bg', '0.5', '1.5'], cwd=ROOT, check=True, capture_output=True)
im = Image.open(os.path.join(out, 'bg_0.50.png')).convert('RGB'); W, H = im.size
sh = Image.new('L', (W, H), 0); d = ImageDraw.Draw(sh)
for y in range(H):
    a = max(0, 1 - y / 560) * 185 + max(0, (y - 1380) / 540) * 235; d.line([(0, y), (W, y)], fill=int(min(255, a)))
im = Image.composite(Image.new('RGB', (W, H), (8, 5, 12)), im, sh)
z = Image.open(os.path.join(out, 'bg_1.50.png')).convert('RGB'); R_ = 150
S_ = 640; zc = (540, 1000); z = z.crop((zc[0] - S_ // 2, zc[1] - S_ // 2, zc[0] + S_ // 2, zc[1] + S_ // 2)).resize((2 * R_, 2 * R_), Image.LANCZOS)
cx, cy = 235, 700; m = Image.new('L', (2 * R_, 2 * R_), 0); ImageDraw.Draw(m).ellipse([0, 0, 2 * R_ - 1, 2 * R_ - 1], fill=255)
d = ImageDraw.Draw(im); d.ellipse([cx - R_ - 20, cy - R_ - 20, cx + R_ + 20, cy + R_ + 20], fill=(10, 10, 18)); d.ellipse([cx - R_ - 12, cy - R_ - 12, cx + R_ + 12, cy + R_ + 12], fill=(255, 212, 59))
im.paste(z, (cx - R_, cy - R_), m); d = ImageDraw.Draw(im); d.ellipse([cx - R_, cy - R_, cx + R_, cy + R_], outline=(10, 10, 18), width=6)
F = lambda s: ImageFont.truetype(os.path.join(ROOT, 'assets', 'anton-latin-400-normal.ttf'), s)
def text(cx_, y, parts, size, stroke=10):
    f = F(size); tot = sum(d.textlength(t, font=f) for t, _ in parts); x0 = cx_ - tot / 2
    for t, c in parts: d.text((x0, y), t, font=f, fill=c, stroke_width=stroke, stroke_fill=(10, 10, 18)); x0 += d.textlength(t, font=f)
f = F(40); t = 'THE MINT'; w = d.textlength(t, font=f); d.rounded_rectangle([cx - w / 2 - 24, cy + R_ + 4, cx + w / 2 + 24, cy + R_ + 62], 29, fill=(255, 212, 59)); d.text((cx - w / 2, cy + R_ + 6), t, font=f, fill=(20, 14, 4))
text(W / 2, 92, [('INFINITE ', (255, 212, 59)), ('DUNGEON', (255, 255, 255))], 104, 9)
text(W / 2, 204, [('DAY 11', (255, 62, 84))], 212, 12)
text(W / 2, 1420, [('I BOUGHT A CAFÉ', (140, 255, 154))], 140, 13)
text(W / 2, 1624, [('AND NOBODY KNOWS IT\'S ', (255, 255, 255)), ('ME', (255, 212, 59))], 76, 9)
f = F(46); t = 'WHAT DO I CHANGE? COMMENT'; w = d.textlength(t, font=f); d.rounded_rectangle([W / 2 - w / 2 - 60, 1808, W / 2 + w / 2 + 60, 1874], 33, fill=(52, 199, 89)); d.text((W / 2 - w / 2, 1810), t, font=f, fill=(12, 30, 14))
im.save(os.path.join(out, 'infinite-dungeon-day11-cover.jpg'), quality=93); print('cover ok', im.size)
