"""Infinite Dungeon · training kit: sorts the renders of make_kit_dungeon.py, composes the design plates, extracts the storyboards and the
on-screen cards from the two MP4s, and copies the voice takes, covers, fonts and source files.  ->  out/kit/Infinite-Dungeon-kit/
"""
import json, os, shutil, subprocess
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
K = 'out/kit/Infinite-Dungeon-kit'; shutil.rmtree(K, ignore_errors=True)
D = {k: f'{K}/{v}' for k, v in {'hist': '01-histoire', 'perso': '02-design/personnages', 'obj': '02-design/objets', 'decor': '02-design/decors', 'hab': '02-design/habillage',
     'pl': '02-design/planches', 'cov': '02-design/couvertures', 'font': '02-design/polices', 'e1': '03-episodes/jour1', 'e2': '03-episodes/jour2', 'src': '04-fichiers'}.items()}
for v in D.values(): os.makedirs(v, exist_ok=True)
ANTON = 'assets/anton-latin-400-normal.ttf'; INT = {w: f'/tmp/fonts/Inter-{w}.ttf' for w in ('400', '600', '700', '800')}
F = lambda p, s: ImageFont.truetype(p, s)
YEL, WHITE, BG, MUTED = (255, 212, 59), (255, 255, 255), (18, 20, 26), (168, 174, 190)

# ------------------------------------------------------------------ 1 · the renders: cut-outs (PNG, transparent) and world plates (JPG)
names = json.load(open('episodes/dungeon2/kit_names.json')); CUT = {}
for i, n in enumerate(names):
    im = Image.open(f'out/kit/raw_{i + 0.5:.2f}.png').convert('RGBA')
    if n.startswith(('perso_', 'objet_')):
        bb = im.getchannel('A').point(lambda v: 255 if v > 2 else 0).getbbox(); m = 24
        im = im.crop((max(0, bb[0] - m), max(0, bb[1] - m), min(im.width, bb[2] + m), min(im.height, bb[3] + m)))
        out = f"{D['perso' if n.startswith('perso_') else 'obj']}/{n.split('_', 1)[1]}.png"; im.save(out, optimize=True); CUT[n] = im
    else: im.convert('RGB').save(f"{D['decor']}/{n.split('_', 1)[1]}.jpg", quality=92)
IS = {n: (175 if 'heros' in n else 200) for n in CUT}                                    # the scale each figure was drawn at (pixels per metre / 2)

# ------------------------------------------------------------------ 2 · the plates (A4 portrait, 150 dpi)
PW, PH = 1240, 1754
def plate(title, sub):
    im = Image.new('RGB', (PW, PH), BG); d = ImageDraw.Draw(im)
    d.text((70, 60), 'INFINITE', font=F(ANTON, 44), fill=YEL); w = d.textlength('INFINITE ', font=F(ANTON, 44)); d.text((70 + w, 60), 'DUNGEON', font=F(ANTON, 44), fill=WHITE)
    d.text((70, 118), title, font=F(ANTON, 96), fill=WHITE); fs = 26
    while fs > 18 and d.textlength(sub, font=F(INT['600'], fs)) > PW - 140: fs -= 1
    d.text((72, 236), sub, font=F(INT['600'], fs), fill=MUTED)
    d.line((70, 290, PW - 70, 290), fill=(52, 56, 68), width=3); return im, d
def put(im, d, cut, box, name, line, scale=None, floor=True):
    x0, y0, x1, y1 = box; c = cut.copy()
    s = scale or min((x1 - x0) / c.width, (y1 - y0 - 90) / c.height); c = c.resize((max(1, int(c.width * s)), max(1, int(c.height * s))), Image.LANCZOS)
    px = int(x0 + (x1 - x0 - c.width) // 2); py = int((y1 - 90 - c.height) if floor else y0 + (y1 - y0 - 90 - c.height) // 2)
    im.paste(c, (px, py), c); cx = (x0 + x1) / 2
    LAB.append(lambda: (d.text((cx, y1 - 78), name, font=F(ANTON, 34), fill=YEL, anchor='mt', stroke_width=4, stroke_fill=BG), d.text((cx, y1 - 34), line, font=F(INT['600'], 19), fill=MUTED, anchor='mt', stroke_width=3, stroke_fill=BG)))
LAB = []
def labels():
    for f in LAB: f()
    LAB.clear()
def grid(im, d, items, cols, top, bottom, same=True):
    rows = (len(items) + cols - 1) // cols; cw = (PW - 140) / cols; rh = (bottom - top) / rows
    def solid(n): bb = CUT[n].getchannel('A').point(lambda v: 255 if v > 110 else 0).getbbox(); return bb[2] - bb[0] + 20, bb[3] - bb[1] + 20      # without the glow
    if same: s = min(min(cw / solid(n)[0], (rh - 100) / solid(n)[1]) * IS[n] for n, *_ in items)          # one scale for all: sizes stay comparable
    for k, (n, name, line) in enumerate(items):
        r, c = divmod(k, cols); box = (70 + c * cw, top + r * rh, 70 + (c + 1) * cw, top + (r + 1) * rh)
        put(im, d, CUT[n], box, name, line, scale=(0.94 * s / IS[n]) if same else None)
    labels()
im, d = plate('THE CAST', 'Same scale for everyone. Feet on the same line. Ink outline, flat colours, one highlight.')
grid(im, d, [('perso_zero_neutre', 'ZERO', 'the goblin, our chief'), ('perso_squelette_debout', 'SKELETON', 'the first monsters'), ('perso_voleur_furtif', 'THE THIEF', 'hero of night 2'),
             ('perso_heros_chevalier', 'THE KNIGHT', 'hero of night 1'), ('perso_heros_archer', 'THE ARCHER', 'hero of night 1'), ('perso_heros_mage', 'THE MAGE', 'hero of night 1')], 3, 320, PH - 60)
im.save(f"{D['pl']}/01-casting.jpg", quality=92)
im, d = plate('ZERO', 'A small green goblin. Big ears, yellow slit eyes that glow, red scarf, iron ring "0", gold earring.')
grid(im, d, [('perso_zero_neutre', 'CALM', 'default'), ('perso_zero_sourire', 'GRIN', 'ears up, ears wiggle'), ('perso_zero_peur', 'FEAR', 'hands up, shaking'),
             ('perso_zero_pioche', 'PICKAXE', 'Day 2: he builds'), ('perso_zero_piece', 'COIN', 'Day 1 bites it, Day 2 takes it back'), ('perso_zero_casque', 'HELMET', 'trophy of night 1'),
             ('perso_zero_course', 'RUN', 'Day 1: chased by heroes'), ('perso_zero_dort', 'ASLEEP', 'curled up on his bed'), ('perso_zero_vers_gauche', 'FACING LEFT', 'every figure can flip')], 3, 320, PH - 60)
im.save(f"{D['pl']}/02-zero.jpg", quality=92)
im, d = plate('SKELETONS & THE THIEF', 'Skeletons: bones, red eyes, a rusty sword. The thief: hood, cloak, glowing eyes, quiet feet.')
grid(im, d, [('perso_squelette_debout', 'STANDING', 'guard'), ('perso_squelette_marche', 'WALKING', 'patrol'), ('perso_squelette_patrouille', 'ALERT', 'eyes flare red'),
             ('perso_squelette_porteur', 'CARRIER', 'a sack of gold, no sword'), ('perso_squelette_se_leve', 'RISING', 'bones stand up'), ('perso_voleur_furtif', 'SNEAKING', 'the thief'),
             ('perso_voleur_piece', 'ONE COIN', 'the coin left behind'), ('perso_voleur_course', 'RUNNING', 'the patrol is faster')], 3, 320, PH - 60)
im.save(f"{D['pl']}/03-squelettes-voleur.jpg", quality=92)
im, d = plate('THE HEROES', 'They come every night. Night 1: a knight, an archer and a mage. None came out.')
grid(im, d, [('perso_heros_chevalier', 'KNIGHT', 'sword and round shield'), ('perso_heros_archer', 'ARCHER', 'bow and torch'), ('perso_heros_mage', 'MAGE', 'staff of blue light'),
             ('perso_heros_chevalier_attaque', 'KNIGHT · ATTACK', 'sword swing'), ('perso_heros_archer_attaque', 'ARCHER · ATTACK', 'bow drawn'), ('perso_heros_mage_attaque', 'MAGE · ATTACK', 'staff blast')], 3, 320, 1260)
lg = Image.open(f"{D['decor']}/heros_legendaire.jpg"); lg = lg.crop((140, 640, 940, 1440)).resize((400, 400), Image.LANCZOS); im.paste(lg, (70, 1290))
d.text((500, 1320), 'THE LEGENDARY HERO', font=F(ANTON, 44), fill=YEL); d.text((500, 1384), 'Arrives on Day 100. Never lost.', font=F(INT['600'], 24), fill=WHITE)
d.text((500, 1424), 'Shown only as a silhouette in front of the moon,', font=F(INT['400'], 22), fill=MUTED); d.text((500, 1456), 'his sword lights up. Counter: 100 minus the day.', font=F(INT['400'], 22), fill=MUTED)
im.save(f"{D['pl']}/04-heros.jpg", quality=92)
im, d = plate('PROPS & GOLD', 'Gold is the colour of Day 2: 22,990 coins, one for every follower who was there.')
for (n, name, line), box in zip([('objet_charrette_pleine', 'CART · FULL', 'waiting at the cave at dawn'), ('objet_charrette_vide', 'CART · EMPTY', 'after the skeletons'),
                                 ('objet_tas_d_or', 'HEAP OF GOLD', 'eight heaps in the room'), ('objet_coffre', 'CHEST', 'bound in gold'), ('objet_cape_du_voleur', 'THE CLOAK', 'all that is left of him')],
                                [(70, 320, 620, 760), (620, 320, 1170, 760), (70, 780, 620, 1200), (620, 780, 1170, 1200), (70, 1230, 620, 1690)]):
    put(im, d, CUT[n], box, name, line)
labels()
cn = Image.open(f"{D['decor']}/piece_numero_1.jpg").crop((140, 560, 940, 1360)).resize((380, 380), Image.LANCZOS); im.paste(cn, (705, 1240))
d.text((895, 1636), 'COIN NO. 1', font=F(ANTON, 34), fill=YEL, anchor='mt'); d.text((895, 1680), 'the hidden clue of Day 2 (0.5 s)', font=F(INT['600'], 19), fill=MUTED, anchor='mt')
im.save(f"{D['pl']}/05-objets.jpg", quality=92)
im, d = plate('THE WORLD', 'A block of rock cut open on two faces: you see inside, like a doll\'s house. Isometric 2.5D, night.')
for k, (f, name, line) in enumerate([('donjon_entier_nuit', 'THE WHOLE DUNGEON', 'mountain, cave, spiral, rooms'), ('entree_grotte', 'THE CAVE', 'a mouth of rock with stone teeth'),
                                     ('tunnel_spirale', 'THE SPIRAL TUNNEL', '5.3 turns, like a car spring'), ('salle_du_coeur', 'THE HEART ROOM', 'the crystal that beats'),
                                     ('salle_tresor_pleine', 'THE TREASURE ROOM', 'Day 2 · @stompie_abrahams'), ('aube_charrettes', 'DAWN', 'the carts of gold')]):
    r, c = divmod(k, 3); x, y = 70 + c * 375, 320 + r * 700; th = Image.open(f"{D['decor']}/{f}.jpg").resize((350, 622), Image.LANCZOS); im.paste(th, (int(x), y))
    d.text((x + 175, y + 632), name, font=F(ANTON, 26), fill=YEL, anchor='mt'); d.text((x + 175, y + 668), line, font=F(INT['600'], 16), fill=MUTED, anchor='mt')
im.save(f"{D['pl']}/06-lieux.jpg", quality=92)
im, d = plate('COLOURS & TYPE', 'Dark night stone, one warm light (torches, gold), one danger light (the Heart).')
SW = [('#82BC52', 'Zero skin'), ('#5C9440', 'Zero shadow'), ('#DC3E36', 'Zero scarf'), ('#8A623C', 'Zero tunic'), ('#FFD838', 'Zero eyes'),
      ('#EBE6D6', 'Bone'), ('#272533', 'Thief cloak'), ('#F6C63E', 'Gold'), ('#FF4654', 'The Heart'), ('#60E8E0', 'Cyan crystals'),
      ('#B080FF', 'Violet crystals'), ('#9C96AC', 'Stone (lit)'), ('#767088', 'Stone (shade)'), ('#14121E', 'Night rock'), ('#FFD43B', 'Caption key word'),
      ('#EF5A4A', 'Caption danger'), ('#8FD45A', 'XP / Zero label'), ('#C9A6FF', 'Thief label'), ('#FF5A68', 'Heart label'), ('#FFFFFF', 'Caption text')]
for k, (hx, nm) in enumerate(SW):
    r, c = divmod(k, 5); x, y = 70 + c * 222, 330 + r * 190; rgb = tuple(int(hx[i:i + 2], 16) for i in (1, 3, 5))
    d.rounded_rectangle((x, y, x + 200, y + 110), 14, fill=rgb, outline=(60, 64, 76), width=2); d.text((x, y + 122), hx, font=F(INT['700'], 22), fill=WHITE); d.text((x, y + 152), nm, font=F(INT['400'], 18), fill=MUTED)
y = 330 + 4 * 190 + 20; d.line((70, y, PW - 70, y), fill=(52, 56, 68), width=3)
d.text((70, y + 30), 'ANTON', font=F(ANTON, 30), fill=MUTED); d.text((70, y + 70), 'THE THIEF NEVER MADE IT', font=F(ANTON, 76), fill=WHITE)
d.text((70, y + 170), 'Titles and captions. Capitals. Key words in ', font=F(INT['400'], 22), fill=MUTED); w = d.textlength('Titles and captions. Capitals. Key words in ', font=F(INT['400'], 22))
d.text((70 + w, y + 170), 'yellow', font=F(INT['700'], 22), fill=YEL); w2 = d.textlength('yellow', font=F(INT['700'], 22)); d.text((70 + w + w2, y + 170), ', danger in ', font=F(INT['400'], 22), fill=MUTED)
w3 = d.textlength(', danger in ', font=F(INT['400'], 22)); d.text((70 + w + w2 + w3, y + 170), 'red', font=F(INT['700'], 22), fill=(239, 90, 74)); d.text((70, y + 202), '1 to 4 words per caption, numbers in digits.', font=F(INT['400'], 22), fill=MUTED)
d.text((70, y + 262), 'INTER', font=F(ANTON, 30), fill=MUTED); d.text((70, y + 302), 'HUD, cards and labels', font=F(INT['800'], 52), fill=WHITE)
d.text((70, y + 372), 'Weights 400, 600, 700, 800. Both fonts are free (SIL Open Font License).', font=F(INT['400'], 22), fill=MUTED)
im.save(f"{D['pl']}/07-couleurs-typo.jpg", quality=92)

# ------------------------------------------------------------------ 3 · storyboards and on-screen cards from the MP4s
def grab(mp4, t, out, scale=None):
    vf = ['-vf', f'scale={scale}'] if scale else []
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', mp4, '-frames:v', '1', *vf, '-q:v', '3', out], check=True)
for day, key in ((1, 'e1'), (2, 'e2')):
    ep = json.load(open(f'episodes/dungeon{day}/episode.json')); mp4 = f'out/dungeon{day}/infinite-dungeon-day{day}.mp4'; sb = f"{D[key]}/storyboard"; os.makedirs(sb, exist_ok=True)
    starts = [v[1] for v in ep['audio']['voice']]; frames = []
    for j, s in enumerate(ep['shots'], 1):
        t = min((s['t0'] + s['t1']) / 2, ep['duration'] - 0.2); take = max([k + 1 for k, st in enumerate(starts) if st - 0.1 <= t] or [1])
        f = f"{sb}/plan-{j:02d}_prise-{take:02d}_{int(t // 60)}m{t % 60:04.1f}s.jpg"; grab(mp4, t, f); frames.append((f, j, take, t))
    cols, cw, ch = 8, 216, 384; rows = (len(frames) + cols - 1) // cols; sh = Image.new('RGB', (cols * cw, rows * (ch + 34)), (12, 12, 16)); dd = ImageDraw.Draw(sh)
    for k, (f, j, take, t) in enumerate(frames):
        x, y = (k % cols) * cw, (k // cols) * (ch + 34); sh.paste(Image.open(f).resize((cw - 4, ch), Image.LANCZOS), (x + 2, y))
        dd.text((x + 6, y + ch + 6), f'{j:02d} · take {take} · {t:05.1f}s', font=F(INT['600'], 17), fill=WHITE)
    sh.save(f"{D[key]}/storyboard-jour{day}.jpg", quality=88)
    grab(mp4, 0.4, f"{D['hab']}/jour{day}_carte-titre.jpg")
    seen = {}
    for c in ep['cards']:
        ty = c['type']; seen[ty] = seen.get(ty, 0) + 1; t = {'count': c['t1'] - 0.3, 'rules': c['t1'] - 0.3, 'herobox': c['t1'] - 0.4, 'vote': c['t1'] - 0.3, 'endcard': c['t0'] + 1.6, 'comment': c['t1'] - 0.5}.get(ty, (c['t0'] + c['t1']) / 2)
        grab(mp4, min(t, ep['duration'] - 0.2), f"{D['hab']}/jour{day}_carte-{ty}{'-' + str(seen[ty]) if seen[ty] > 1 else ''}.jpg")
    for v in ep['audio']['voice']:
        src = os.path.join(f'episodes/dungeon{day}', v[0].replace('tight-', 'take-').replace('.wav', '.mp3')); os.makedirs(f"{D[key]}/voix", exist_ok=True)
        if os.path.exists(src): shutil.copy(src, f"{D[key]}/voix/{os.path.basename(src).replace('take', 'prise')}")
    shutil.copy(f'out/cover-dungeon{day}/infinite-dungeon-day{day}-cover.jpg', f"{D['cov']}/couverture-jour{day}.jpg")
fr = Image.open(f"{D['e2']}/storyboard/" + sorted(os.listdir(f"{D['e2']}/storyboard"))[44]); fr.crop((0, 0, 1080, 230)).save(f"{D['hab']}/hud-jour2.jpg", quality=92)

# ------------------------------------------------------------------ 4 · fonts and source files
shutil.copy(ANTON, f"{D['font']}/Anton-Regular.ttf")
for w, p in INT.items(): shutil.copy(p, f"{D['font']}/Inter-{w}.ttf")
for f in ('episodes/dungeon1/episode.json', 'episodes/dungeon2/episode.json'): shutil.copy(f, f"{D['src']}/{f.split('/')[1].replace('dungeon', 'jour')}-episode.json")
for f in ('tools/make_dungeon1.py', 'tools/make_dungeon2.py', 'tools/cover_dungeon1.py', 'tools/cover_dungeon2.py', 'tools/dg_path.py', 'tools/make_kit_dungeon.py', 'tools/build_kit_dungeon.py',
          'engine/parts/dungeon.js', 'engine/parts/dungeon_chars.js', 'engine/parts/dungeon_fx.js', 'engine/parts/dungeon_vault.js', 'engine/parts/dungeon_sheet.js'):
    shutil.copy(f, f"{D['src']}/{os.path.basename(f)}")
for day in (1, 2):
    for f in ('text.json', 'words.json'):
        p = f'episodes/dungeon{day}/voice/{f}'
        if os.path.exists(p): shutil.copy(p, f"{D['src']}/jour{day}-voix-{f}")
print('kit ready')
