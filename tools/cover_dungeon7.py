"""Infinite Dungeon · Day 7 cover: one step from the stairs down to the Heart, the Minotaur blocks the knight, axe raised; the Heart and Ginger in the chamber below; the two forms of Zero in a medallion (HOBGOBLIN or GOBLIN SHAMAN).
python3 -I tools/cover_dungeon7.py  ->  out/cover-dungeon7/infinite-dungeon-day7-cover.jpg"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ep = json.load(open(os.path.join(ROOT, 'episodes', 'dungeon7', 'episode.json')))
def aim(X, Y, Z, sx, sy, IS):
    fx, fy = X - Z, Y - Z; p, q = (sx - 270) / (0.8660254 * IS), (sy - 480) / (0.5 * IS)
    return [round(fx - (p + q) / 2, 3), round(fy - (q - p) / 2, 3), IS]
def fin(v): return v[-1][1] if isinstance(v, list) and v and isinstance(v[0], list) else v
base = next(s for s in ep['shots'] if any(l.get('text') == 'THE MINOTAUR' for l in fin(s['set'].get('dgLab', [])) or []))      # take 4: the Minotaur gets up and roars
S = {k: fin(v) for k, v in base['set'].items()}; S.pop('dgLab', None); S['dgPhase'] = 3.2
ZLB = -39.18; MP = [-37.0, -6.8, ZLB]
S.update(mnP=[-58.35, -1.0, ZLB], mnf=1, mnRise=1, mnEye=1, mnRoar=1, mnSwing=0.33, mnSteam=1, mnA=1, mnWalk=0, mnRun=0, mnPath=None, lbRed=0.6, lbCarve=0, dgLk=1.0, zx=None, bkPath=[-56.45, -0.95, -55.95, -0.95], bkPU=0, bkTorch=1, bkFear=1, bkf=-1, gf=1, egA=1, gA=1, kA=1, hDz=0)
S = {k: v for k, v in S.items() if v is not None}
def shot(t0, c, extra):
    st = dict(S, **extra); st = {k: v for k, v in st.items() if v is not None}
    return {'t0': t0, 't1': t0 + 1, 'cam': [[0] + c, [1] + c], 'set': st, 'night': 0, 'noHud': True, 'logz': True, 'drift': 0, 'push': 0, 'px': True, 'crowds': [], 'cy': 960}
HZF = round(ZLB - 9.4, 2)
shots = [shot(0, aim(-58.35, -1.0, ZLB + 1.6, 140, 330, 33), {}), shot(1, aim(-48.2, -1.3, HZF + 1.0, 270, 760, 56), {'pkA': 1, 'pkS': 300, 'pkY': 640, 'pkGap': 0.24, 'pkSel': 0, 'zx': -47.6, 'zy': -0.9, 'zz': HZF, 'zf': -1, 'zAura': 1, 'zmouth': 2, 'zears': 1})]
clean = dict(ep, name='cover dungeon 7', duration=2, shots=shots, captions=[], cards=[], flashes=[], audio={'sfx': [], 'voice': []}, hud={'from': 999, 'to': 1000, 'day': 7}); clean.pop('fadeOut', None); clean.pop('title', None)
out = os.path.join(ROOT, 'out', 'cover-dungeon7'); os.makedirs(out, exist_ok=True)
json.dump(clean, open(os.path.join(ROOT, 'episodes', 'dungeon7', 'cover.json'), 'w'))
subprocess.run(['node', 'engine/render.js', 'stills', 'episodes/dungeon7/cover.json', 'out/cover-dungeon7/bg', '0.5', '1.5'], cwd=ROOT, check=True, capture_output=True)
im = Image.open(os.path.join(out, 'bg_0.50.png')).convert('RGB'); W, H = im.size
sh = Image.new('L', (W, H), 0); d = ImageDraw.Draw(sh)
for y in range(H):
    a = max(0, 1 - y / 520) * 175 + max(0, (y - 1480) / 440) * 220; d.line([(0, y), (W, y)], fill=int(min(255, a)))
im = Image.composite(Image.new('RGB', (W, H), (8, 5, 12)), im, sh)
z = Image.open(os.path.join(out, 'bg_1.50.png')).convert('RGB'); S_, R = 700, 178                                    # the two forms in a medallion
S_ = 860; z = z.crop((W // 2 - S_ // 2, 1000 - S_ // 2, W // 2 + S_ // 2, 1000 + S_ // 2)).resize((2 * R, 2 * R), Image.LANCZOS)
cx, cy = 870, 660; m = Image.new('L', (2 * R, 2 * R), 0); ImageDraw.Draw(m).ellipse([0, 0, 2 * R - 1, 2 * R - 1], fill=255)
d = ImageDraw.Draw(im); d.ellipse([cx - R - 20, cy - R - 20, cx + R + 20, cy + R + 20], fill=(10, 10, 18)); d.ellipse([cx - R - 12, cy - R - 12, cx + R + 12, cy + R + 12], fill=(143, 212, 90))
im.paste(z, (cx - R, cy - R), m); d = ImageDraw.Draw(im); d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=(10, 10, 18), width=6)
F = lambda s: ImageFont.truetype(os.path.join(ROOT, 'assets', 'anton-latin-400-normal.ttf'), s)
def text(cx_, y, parts, size, stroke=10):
    f = F(size); tot = sum(d.textlength(t, font=f) for t, _ in parts); x0 = cx_ - tot / 2
    for t, c in parts: d.text((x0, y), t, font=f, fill=c, stroke_width=stroke, stroke_fill=(10, 10, 18)); x0 += d.textlength(t, font=f)
f = F(40); t = 'ZERO EVOLVES'; w = d.textlength(t, font=f); d.rounded_rectangle([cx - w / 2 - 24, cy + R + 4, cx + w / 2 + 24, cy + R + 62], 29, fill=(143, 212, 90)); d.text((cx - w / 2, cy + R + 6), t, font=f, fill=(12, 30, 14))
text(W / 2, 92, [('INFINITE ', (255, 212, 59)), ('DUNGEON', (255, 255, 255))], 104, 9)
text(W / 2, 204, [('DAY 7', (255, 62, 84))], 212, 12)
text(W / 2, 1528, [('THE MINOTAUR', (255, 90, 70))], 150, 12)
text(W / 2, 1735, [('HOBGOBLIN', (255, 200, 96)), (' OR ', (255, 255, 255)), ('GOBLIN SHAMAN', (200, 168, 255)), ('? ', (255, 255, 255)), ('YOU PICK', (255, 212, 59)), ('.', (255, 255, 255))], 50, 8)
f = F(46); t = 'MOST LIKED COMMENT WINS'; w = d.textlength(t, font=f); d.rounded_rectangle([W / 2 - w / 2 - 80, 1818, W / 2 + w / 2 + 80, 1884], 33, fill=(52, 199, 89)); d.text((W / 2 - w / 2, 1820), t, font=f, fill=(12, 30, 14))
im.save(os.path.join(out, 'infinite-dungeon-day7-cover.jpg'), quality=93); print('cover ok', im.size)
