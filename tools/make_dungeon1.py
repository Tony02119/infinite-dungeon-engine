"""Infinite Dungeon · Day 1 — "Day one... again", cut on the voice (13 ElevenLabs takes in episodes/dungeon1/voice).
The new game chosen by the vote of Infinite Wood Day 23: NEW GAME (@cecile._.chen, "New game", 72 likes). Producer's choices (22 Nov 2026):
point 0 = 22,990 followers; the chief is ZERO, a goblin; 1 new follower = +1 XP for Zero, at 1,000 XP he changes class and the most liked
comment picks one of two classes; the most liked comment = 1 build a day along the tunnel (a trap, a room, a monster lower than Zero...);
heroes come every night; the Legendary Hero arrives on day 100 (counter = 100 - day). Day 1: one goblin, one heart, one very long tunnel.
Decor (revised on 22 Nov): the way in is a cave under a wide mountain, a tunnel coils down like a spring to the Heart room, 61 m below.
Every word of the voice is timed by forced alignment (voice/words.json), so captions, cuts and effects sit on the words.
"""
import json, math, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'dungeon1'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from dg_path import U as PU, at as PAT                                              # lengths along the way of the heroes (the cave, each coil of the tunnel, the end)
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
WD = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'words.json'))).items()}
E23 = json.load(open(os.path.join(ROOT, 'episodes', 'day23', 'episode.json'))); ALL, DATA = E23['set'], E23['data']     # the last state of the village, for the flashback
GAP = {1: 0.3, 2: 0.3, 3: 0.35, 4: 0.3, 5: 0.35, 6: 0.3, 7: 0.35, 8: 0.3, 9: 0.25, 10: 0.45, 11: 0.4, 12: 0.35, 13: 0.0}
NT = 13
VGAIN = {2: 3.0, 5: 1.0, 11: 4.5}                                                  # takes spoken softly: a few dB more in the mix
start, t = {}, 0.15
for k in range(1, NT + 1):
    start[k] = round(t, 3); t += PH[k]['dur'] + GAP[k]
W = lambda k, i: round(start[k] + WD[k][i][1], 3)                                    # the start of a word (take, index from 0)
WE = lambda k, i: round(start[k] + WD[k][i][2], 3)
VOICE_END = start[NT] + PH[NT]['dur']; D = round(VOICE_END + 2.0, 2)
PI = math.pi

# ------------------------------------------------------------------ captions: (text, number of spoken words)
CAPS = {
    1: [("DAY 1...", 2), ("AGAIN.", 1), ("LAST TIME,", 2), ("WE WERE\nTHE *HUMANS*.", 4), ("WE BUILT\nA WHOLE *VILLAGE*...", 5), ("AND WE LOST", 3), ("!EVERYTHING!.", 1)],
    2: [("BUT THIS TIME...", 3), ("WE'RE THE\n!MONSTERS!.", 3)],
    3: [("YOU *VOTED*.", 2), ("CECILE,", 1), ("ONE OF OUR", 3), ("VERY FIRST\n*FOUNDERS*,", 3), ("WROTE\n\"*NEW GAME*\",", 3), ("AND *72* OF YOU", 5), ("AGREED.", 1), ("SO, CECILE...", 2), ("HERE IT IS.", 3)],
    4: [("DEEP UNDER\nA MOUNTAIN,", 4), ("IN TOTAL\nDARKNESS,", 3), ("TWO EYES\n*OPENED*.", 3), ("NOT A MAN.", 3), ("NOT A FOUNDER...", 3), ("A...", 1), ("A !GOBLIN!.", 1), ("HIS NAME", 2), ("IS *ZERO*.", 2)],
    5: [("AND JUST\nBELOW HIM,", 4), ("SOMETHING\nWAS *BEATING*.", 3), ("THE !HEART!", 2), ("OF THE DUNGEON.", 3), ("EVERY MONSTER HERE", 3), ("LIVES FOR IT...", 3), ("AND IF IT BREAKS,", 4), ("IT'S\n!GAME OVER!.", 3)],
    6: [("NEW GAME,", 2), ("NEW *RULES*.", 2), ("EVERY NEW\nFOLLOWER", 3), ("MAKES ZERO\n*STRONGER*.", 3), ("EVERY DAY,", 2), ("THE MOST LIKED\nCOMMENT", 4), ("BUILDS\n*ONE THING*:", 3), ("A *TRAP*,", 2), ("A *ROOM*,", 2), ("A *MONSTER*.", 2),
        ("AND EVERY NIGHT...", 3), ("THE !HEROES! COME.", 3)],
    7: [("AND HERE'S\nTHE FUN PART:", 5), ("EVERY *1,000*\nNEW FOLLOWERS,", 4), ("ZERO *EVOLVES*.", 2), ("YOU'LL GET\n*TWO FORMS*,", 4), ("AND *YOU*\nPICK ONE.", 4), ("ORC,", 1), ("TROLL,", 1), ("VAMPIRE...", 1), ("AND MAYBE\nONE DAY,", 4), ("A !DRAGON!.", 2)],
    8: [("RIGHT NOW,", 2), ("IT'S JUST\n*ONE GOBLIN*,", 4), ("!ONE HEART!,", 2), ("AND ONE\nVERY LONG", 4), ("*TUNNEL*.", 1), ("EVERYTHING\nIN BETWEEN...", 3), ("*YOU*\nBUILD IT.", 3)],
    9: [("THEN WE\nHEARD THEM.", 4), ("FOOTSTEPS.", 1), ("TORCHES.", 1), ("STEEL.", 1), ("THREE !HEROES!", 2), ("WALKED STRAIGHT", 2), ("INTO OUR\nDUNGEON.", 3)],
    10: [("ZERO *RAN*,", 2), ("AND THEY\nCHASED HIM", 4), ("RIGHT INTO\nTHE DARK.", 4), ("THE HEART STARTED", 3), ("BEATING !FASTER!...", 2), ("AND !FASTER!...", 2), ("AND THE BONES", 3), ("ON THE FLOOR", 3), ("!STOOD UP!.", 2), ("PROTECT\nTHE !HEART!!", 3)],
    11: [("THREE HEROES\nCAME IN.", 4), ("!NONE!\nCAME OUT.", 3), ("THEY LEFT\nTHEIR *GOLD*...", 4), ("AND ONE SHIELD.", 3)],
    12: [("BUT SOMEWHERE\nUP THERE,", 4), ("SOMEONE'S COMING", 2), ("WHO HAS\n!NEVER LOST!.", 4), ("THE !LEGENDARY!\n!HERO!.", 3), ("HE GETS HERE", 3), ("ON *DAY 100*.", 4), ("!99 DAYS!\nLEFT.", 4)],
    13: [("SAME *RULES*.", 2), ("WHAT DO WE\n*BUILD NEXT*?", 5), ("A TRAP,", 2), ("A MONSTER,", 2), ("A TREASURE\nROOM?", 3), ("YOU *DECIDE*.", 2), ("DAY 2 STARTS...", 3), ("!NOW!!", 1)],
}
caps = []
for k in range(1, NT + 1):
    assert sum(n for _, n in CAPS[k]) == len(WD[k]), (k, sum(n for _, n in CAPS[k]), len(WD[k]))
    idx = 0
    for j, (txt, n) in enumerate(CAPS[k]):
        t0 = W(k, idx) - 0.04
        t1 = W(k, idx + n) - 0.04 if j + 1 < len(CAPS[k]) else min(start[k + 1] - 0.04 if k < NT else D - 1.45, WE(k, idx + n - 1) + 0.6)
        caps.append({'t0': round(t0, 2), 't1': round(t1, 2), 'text': txt}); idx += n

# ------------------------------------------------------------------ helpers
C30, S30 = 0.8660254, 0.5
cuts, cards, sfx, flashes = [], [], [], []
def A(X, Y, Z, sx, sy, IS):                                                         # camera so that the world point (X, Y, Z) lands on the screen point (sx, sy) at IS pixels per metre
    p, q = (sx - 270) / (C30 * IS), (sy - 480) / (S30 * IS); return [round(X - Z - (p + q) / 2, 3), round(Y - Z - (q - p) / 2, 3)]
def K3(*ks): return [[round(t_, 3), p_[0], p_[1], z_] + ([e_] if e_ else []) for t_, p_, z_, e_ in ks]     # (shot time, camera, zoom, ease)
def cut(t0, cam, **kw): cuts.append((round(t0, 3), cam, kw))
def cam(x, y, z0, z1): return {'x': x, 'y': y, 'z0': z0, 'z1': z1}
def g(t0, t1, v0, v1, ease='linear'): return ('ramp', t0, t1, v0, v1, ease)
def K(*pairs): return ('keys', [list(p) for p in pairs])
def fx(t0, name): sfx.append([round(max(0, t0), 2), name])
def flash(t0, a=0.85): flashes.append([round(t0, 2), a])
DGB = dict(dg=1, dgAmb=1, dgTorch=1, dgTorchS=1, dgHeart=1, dgVeins=1)
def dcut(t0, keys, st=None, cy=600, hud=True, **kw):                                # a shot of the dungeon diorama
    cut(t0, keys, night=0, noHud=not hud, logz=True, px=True, drift=kw.pop('drift', 2.0), push=kw.pop('push', 0.0), set=dict(DGB, **(st or {})), cy=cy, **kw)
RO = dict(real23=1, build23=1, lights23=1, open23=1, visor23=0, mon23=1, wake23=1, phone23=1, hold23=1, holo23=1, miniR23=0, miniN23=0, tilt23=1.0, fg23='dust', fgn23=0.6)
def rcut(t0, keys, st, cy=600, **kw):                                               # a shot of the studio of Day 23 (engine/parts/real23.js)
    cut(t0, keys, night=0, noHud=True, logz=True, px=True, drift=kw.pop('drift', 2.0), push=kw.pop('push', 0.0), set=dict(RO, **st), cy=cy, **kw)
def RWp(u, w, z): return (-4.5 + u, -3.0 + w, 15.0 + z)                              # a point of his studio
MOON = [0.60, 0.68, 0.98]; GOLDT = [1.0, 0.88, 0.74]; DUSKE = [0.98, 0.72, 0.60]
LZ, ZF = -61.0, -65.5                                                               # the ledge and the floor of the Heart room, at the very bottom
HC = (-2.3, -3.3, -61.5)                                                            # the Heart
ZL = dict(zx=-6.8, zy=-2.2, zz=LZ); ZH = (-6.8, -2.2, LZ + 0.88)                     # Zero where he wakes up, on the ledge; his head
ZE = dict(zx=-5.75, zy=-2.9, zz=LZ); ZEH = (-5.75, -2.9, LZ + 0.88)                  # Zero at the edge of the ledge, facing the Heart
END_U, CAVE_U = PU('end'), PU('cave')                                               # the way of the heroes: the ledge of the Heart room, the mouth of the cave
WIDE = A(0, 0, 0, 270, 300, 6.0)                                                    # the whole dungeon, from the cave to the Heart

# ================================================================== take 1 · DAY 1... AGAIN. / LAST TIME, WE WERE THE HUMANS. / WE BUILT A WHOLE VILLAGE... / AND WE LOST EVERYTHING.
t1b = W(1, 3) - 0.08; t1c = W(1, 9) - 0.08; t1d = W(1, 14) - 0.08
dcut(0.0, K3((0, A(*HC, 270, 545, 64), 64, None), (t1b, A(*HC, 270, 545, 78), 78, 'sine')), dict(dgAmb=0.3, dgTorch=0, dgVeins=0.5, tilt23=0), cy=715, hud=False)
fx(0.0, 'impact'); fx(0.0, 'boom')
cut(t1b, cam(0, -300, 0.2, 0.24), night=0, noHud=True, wide=True, set=dict(nightTint=GOLDT, tilt23=1.6, fg23='dust', fgn23=0.7)); flash(t1b, 0.6); fx(t1b, 'whoosh'); fx(t1b + 0.15, 'chime')
cut(t1c, cam(0, -800, 0.098, 0.086), night=0.3, noHud=True, set=dict(nightTint=DUSKE, tilt23=2.4, fg23='dust', fgn23=0.7)); fx(t1c, 'pops')
cut(t1d, cam(0, -200, 0.11, 0.12), night=0.65, noHud=True, set=dict(nightTint=MOON, dome22=0, raze23=3800, fire23=1, smoke23=1, tilt23=2.4, fg23='embers', fgn23=1.3,
    dkx23=g(t1d, start[2], -2200, 1800), dky23=-600, dkz23=700, dka23=0.1, dks23=1, dkfire23=1))
fx(t1d, 'dragon'); fx(t1d + 0.1, 'fire'); flash(t1d + 0.02, 0.35)

# ================================================================== take 2 · BUT THIS TIME... / WE'RE THE MONSTERS.   (the studio of Day 23: he still holds the headset, the two choices are up)
a = start[2] - 0.06; b = W(2, 3) - 0.08
rcut(a, K3((0, A(*RWp(1.9, 2.9, 1.0), 270, 470, 74), 74, None), (b - a, A(*RWp(1.9, 2.9, 1.0), 270, 470, 82), 82, 'sine')), dict(pickR23=0.3, pickN23=0.3), cy=720); fx(a, 'hush'); flash(a, 0.4)
gm = W(2, 5)                                                                        # "monsters": a cut-in on the visor, two goblin eyes open in the glass
cut(b, [[0, 0, 0, 1.0], [round(gm - b, 3), 0, 0, 1.04, 'sine'], [round(gm - b + 0.18, 3), 0, 0, 1.15, 'out'], [round(start[3] - 0.06 - b, 3), 0, 0, 1.2, 'sine']], night=0, noHud=True, drift=3, push=0,
    set=dict(dg=1, vcu=1, tilt23=0, fg23='dust', fgn23=0.7, gob23=K((b, 0), (gm - 0.1, 0), (gm + 0.2, 1, 'linear'))), cy=700, shakes=[[round(gm - b, 2), 7]])
fx(W(2, 5) - 0.03, 'zap'); fx(W(2, 5), 'impact'); flash(W(2, 5), 0.25)

# ================================================================== take 3 · YOU VOTED. / CECILE, ONE OF OUR VERY FIRST FOUNDERS, WROTE "NEW GAME", AND 72 OF YOU AGREED. / SO, CECILE... / HERE IT IS.
a = start[3] - 0.06; b = W(3, 18) - 0.08; c = W(3, 20) - 0.08
PAN = RWp(2.1, 2.7, 1.1)
m3 = W(3, 9) - 0.08; PK = dict(pickR23=K((a, 0.3), (W(3, 10) - 0.05, 0.3), (W(3, 10) + 0.5, 0.05, 'inout')), pickN23=K((a, 0.3), (W(3, 10) - 0.05, 0.3), (W(3, 10) + 0.45, 1, 'out')))
rcut(a, K3((0, A(*PAN, 270, 520, 64), 64, None), (m3 - a, A(*PAN, 270, 520, 70), 70, 'sine')), PK, cy=720)
NGP = RWp(3.0, 3.25, 1.35)                                                          # the NEW GAME panel
rcut(m3, K3((0, A(*NGP, 270, 520, 104), 104, None), (b - m3, A(*NGP, 270, 505, 118), 118, 'sine')), PK, cy=720)
cards.append({'type': 'mlc', 't0': round(start[3], 2), 't1': round(W(3, 2) - 0.1, 2), 'y': 240, 'text': 'NEW GAME', 'head': 'MOST LIKED COMMENT'})
cards.append({'type': 'comment', 't0': round(W(3, 2) - 0.08, 2), 't1': round(b - 0.1, 2), 'y': 235, 'user': 'cecile._.chen', 'badge': 'FOUNDER', 'text': 'New game', 'likes': 72})
fx(start[3] + 0.3, 'pop'); fx(W(3, 2), 'pop'); fx(W(3, 10), 'chime'); fx(W(3, 13), 'pops')
HEAD = RWp(0.95, 1.42, 1.45)
rcut(b, K3((0, A(*RWp(1.0, 1.7, 1.2), 270, 480, 112), 112, None), (c - b, A(*HEAD, 270, 470, 150), 150, 'inout')), dict(pickR23=0.05, pickN23=1, don23=g(b + 0.1, c - 0.05, 0, 1)), cy=720)
fx(b, 'riser'); fx(b + 0.3, 'creak')
e3 = start[4] - 0.1                                                                 # "here it is": his face, NEW GAME in the visor, and we dive through the glass
cut(c, [[0, 0, 0, 0.9], [0.34, 0, 0, 1.02, 'out'], [round(e3 - c, 3), 0, 0, 15, 'in']], night=0, noHud=True, drift=2, push=0,
    set=dict(dg=1, vcu=1, vworn=1, tilt23=0, fg23='dust', fgn23=0.5, vnew=K((c, 1), (c + 0.5, 1), (c + 0.8, 0, 'linear')), vdive=g(c + 0.3, c + 0.8, 0, 1), vheart=g(c + 0.4, e3, 0, 1)), cy=800)
fx(c + 0.1, 'whoosh'); flash(start[4] - 0.12, 0.9); fx(start[4] - 0.12, 'zap')

# ================================================================== take 4 · DEEP UNDER A MOUNTAIN, / IN TOTAL DARKNESS, / TWO EYES OPENED. / NOT A MAN. / NOT A FOUNDER... / A GOBLIN. / HIS NAME / IS ZERO.
a = start[4] - 0.06; b = W(4, 7) - 0.08; c = W(4, 10) - 0.08; d = W(4, 16) - 0.08; e = W(4, 18) - 0.08; gob = W(4, 17)
dcut(a, K3((0, A(-11.5, -11.5, 3, 270, 450, 13), 13, None), (W(4, 4) - a, A(0, 0, -26, 270, 470, 16), 16, 'inout'), (b - a, A(*ZH, 270, 480, 40), 40, 'inout')),      # from the cave, down the coils, to the bottom
     dict(ZL, dgAmb=g(a + 0.6, b - 0.4, 1.0, 0.1), dgTorch=0, dgTorchS=g(a + 0.4, a + 1.5, 1, 0), dgHeart=0.1, dgVeins=0.25, zblink=1, zglow=0, zears=-0.6, tilt23=1.4), cy=690, hud=False)
fx(a, 'boom'); fx(a + 0.2, 'wind'); fx(W(4, 4), 'whoosh')
dcut(b, K3((0, A(*ZH, 270, 470, 150), 150, None), (c - b, A(*ZH, 270, 470, 168), 168, 'sine')),
     dict(ZL, dgAmb=0.07, dgTorch=0, dgTorchS=0, dgHeart=0.1, dgVeins=0.2, zglow=1, zears=-0.3, tilt23=0,
          zblink=K((b, 1), (W(4, 8) - 0.02, 1), (W(4, 8) + 0.22, 0, 'out'), (W(4, 9) + 0.35, 0), (W(4, 9) + 0.43, 1, 'linear'), (W(4, 9) + 0.53, 0, 'linear')),
          zlook=K((b, 0), (W(4, 9), 0), (W(4, 9) + 0.3, -1, 'inout'), (c, 1, 'inout'))), cy=700, hud=False)
fx(W(4, 8), 'pop'); fx(W(4, 8) + 0.05, 'drip')
dcut(c, K3((0, A(*ZH, 270, 470, 120), 120, None), (d - c, A(*ZH, 270, 470, 128), 128, 'sine')),
     dict(ZL, dgAmb=g(c, d, 0.07, 0.2), dgTorch=0, dgTorchS=0, dgHeart=g(c, d, 0.1, 0.45), dgVeins=0.3, zglow=1, zears=g(c, d, -0.3, 0.2), zwig=0.5, tilt23=0,
          zlook=K((c, -1), (W(4, 13) - 0.1, -1), (W(4, 13) + 0.2, 1, 'inout')), zlooky=K((c, 0), (W(4, 12), 0), (W(4, 12) + 0.3, 1, 'inout'), (W(4, 13), 1), (W(4, 13) + 0.3, 0, 'inout'))), cy=700, hud=False)
dcut(d, K3((0, A(*ZH, 270, 480, 96), 96, None), (gob - d, A(*ZH, 270, 480, 96), 96, 'linear'), (gob + 0.14 - d, A(*ZH, 270, 480, 112), 112, 'out'), (e - d, A(*ZH, 270, 480, 116), 116, 'sine')),
     dict(ZL, dgAmb=K((d, 0.2), (gob - 0.02, 0.2), (gob + 0.18, 1.0, 'out')), dgTorch=K((d, 0), (gob - 0.02, 0), (gob + 0.2, 1, 'out')), dgTorchS=0.3, dgHeart=0.6, zglow=1, tilt23=0.6,
          zmouth=K((d, 0), (gob - 0.02, 0), (gob, 1)), zpop=K((d, 1), (gob - 0.02, 1), (gob + 0.02, 0.86, 'linear'), (gob + 0.3, 1, 'back')), zears=K((d, 0.2), (gob, 0.2), (gob + 0.2, 1, 'out')),
          zlooky=K((d, 0), (gob + 0.3, 0), (gob + 0.6, 1, 'inout'))), cy=710, hud=False, shakes=[[round(gob - d, 2), 4]])
fx(gob - 0.02, 'ignite'); fx(gob + 0.12, 'ignite'); fx(gob + 0.05, 'squeak'); flash(gob, 0.3)
zr = W(4, 21)
dcut(e, K3((0, A(*ZH, 235, 500, 128), 128, None), (start[5] - 0.06 - e, A(*ZH, 235, 500, 140), 140, 'sine')),
     dict(ZL, zglow=1, zmouth=K((e, 0), (zr - 0.02, 0), (zr, 2)), zears=0.8, zwig=K((e, 0), (zr, 0), (zr + 0.05, 1)), tilt23=0.6,
          dgLab=[{'x': -6.8, 'y': -2.2, 'z': LZ + 1.25, 'text': 'ZERO', 'sub': 'THE GOBLIN', 't0': round(zr - 0.03, 2), 'dx': 96, 'dy': -62, 'size': 40, 'col': '#8fd45a'}]), cy=725, hud=False)
fx(zr, 'chime'); fx(zr, 'pop')

# ================================================================== take 5 · AND JUST BELOW HIM, / SOMETHING WAS BEATING. / THE HEART OF THE DUNGEON. / EVERY MONSTER HERE LIVES FOR IT... / AND IF IT BREAKS, / IT'S GAME OVER.
a = start[5] - 0.06; b = W(5, 7) - 0.08; c = W(5, 12) - 0.08; d = W(5, 18) - 0.08; e = W(5, 22) - 0.08; go = W(5, 23)
dcut(a, K3((0, A(*ZH, 270, 420, 62), 62, None), (b - a, A(*HC, 270, 480, 44), 44, 'inout')),
     dict(zx=g(a + 0.2, a + 1.5, -6.8, -5.75, 'inout'), zy=g(a + 0.2, a + 1.5, -2.2, -2.9, 'inout'), zz=LZ, zrun=K((a, 0), (a + 0.25, 0.6), (a + 1.4, 0.6), (a + 1.55, 0)), zlooky=1, zears=0.6,
          dgHeart=K((a, 0.6), (W(5, 6) - 0.05, 0.6), (W(5, 6) + 0.15, 1, 'out')), tilt23=1.0), cy=730, hud=False)
dcut(b, K3((0, A(*HC, 270, 440, 34), 34, None), (c - b, A(*HC, 270, 440, 38), 38, 'sine')), dict(ZE, zlooky=0.6, zears=0.8, tilt23=1.4,
     dgLab=[{'x': HC[0], 'y': HC[1], 'z': HC[2] + 0.6, 'text': 'THE HEART', 't0': round(W(5, 8) - 0.03, 2), 'dx': 104, 'dy': 34, 'size': 30, 'col': '#ff5a68'}]), cy=745, hud=False)
fx(W(5, 8), 'impact'); flash(W(5, 8), 0.2)
dcut(c, K3((0, A(0, 0, -60, 300, 520, 17), 17, None), (d - c, A(0, 0, -60, 300, 520, 11.5), 11.5, 'out')), dict(ZE, zlooky=0.6, tilt23=2.0), cy=745, hud=False); fx(c, 'whoosh')
dcut(d, K3((0, A(*HC, 270, 470, 82), 82, None), (e - d, A(*HC, 270, 470, 96), 96, 'sine')), dict(ZE, dgCrack=g(d + 0.15, e - 0.05, 0, 0.7), dgFast=0.4, tilt23=0), cy=745, hud=False); fx(d + 0.2, 'stone')
dcut(e, K3((0, A(*HC, 270, 500, 96), 96, None), (start[6] - 0.06 - e, A(*HC, 270, 500, 104), 104, 'out')), dict(ZE, dgCrack=1, dgFast=1, dgOver=K((e, 0), (go - 0.03, 0), (go + 0.06, 1, 'linear')), dgOverY=250, tilt23=0),
     cy=765, hud=False, shakes=[[round(go - e, 2), 9]])
fx(go - 0.02, 'glitch'); fx(go, 'boom'); fx(go, 'smash'); flash(go, 0.5)

# ================================================================== take 6 · NEW GAME, NEW RULES. / EVERY NEW FOLLOWER MAKES ZERO STRONGER. / EVERY DAY, THE MOST LIKED COMMENT BUILDS ONE THING: / A TRAP, A ROOM, A MONSTER. / AND EVERY NIGHT... / THE HEROES COME.
a = start[6] - 0.06; b = W(6, 4) - 0.08; c = W(6, 10) - 0.08; d = W(6, 25) - 0.08; e6 = start[7] - 0.06
dcut(a, K3((0, A(*HC, 270, 470, 30), 30, None), (b - a - 0.25, WIDE, 6.0, 'out'), (b - a, WIDE, 6.0, 'linear')), dict(ZE, tilt23=g(a, b, 1.2, 2.2)), cy=790); flash(a, 0.45); fx(a, 'boom'); fx(a + 0.05, 'whoosh')
xp0 = W(6, 6) - 0.1; xp1 = c + 0.25                                                 # rule 1: every new follower is +1 XP for Zero
dcut(b, K3((0, A(*ZEH, 270, 610, 70), 70, None), (c - b, A(*ZEH, 270, 610, 78), 78, 'sine')), dict(ZE, zmouth=2, zears=1, zwig=1, zlook=0.4, dgXp=g(xp0, xp1, 0, 4), tilt23=0.8), cy=770)
for i_ in range(4): fx(xp0 + i_ * (xp1 - xp0) / 4, 'pop')
fx(W(6, 9), 'chime')
SLV = lambda s: A(0, 0, -33, 270, 560, s)                                            # rule 2: three places along the tunnel, then what they could be
dcut(c, K3((0, A(0, 0, -28, 270, 540, 9), 9, None), (W(6, 16) - c, SLV(12.5), 12.5, 'inout'), (d - c, SLV(13.6), 13.6, 'sine')),
     dict(ZE, dgGhost=g(W(6, 16) - 0.05, W(6, 18) + 0.45, 0, 3), dgQ=1, dgGmax=3, dgNames=['A TRAP', 'A ROOM', 'A MONSTER'], dgKinds=[0, 3, 1],
          dgIcons=K((c, 0), (W(6, 20) - 0.05, 0), (W(6, 20) + 0.28, 1, 'linear'), (W(6, 22) - 0.05, 1), (W(6, 22) + 0.28, 2, 'linear'), (W(6, 24) - 0.05, 2), (W(6, 24) + 0.28, 3, 'linear')), tilt23=2.2), cy=790)
fx(c, 'whoosh'); fx(W(6, 16), 'stone'); fx(W(6, 16) + 0.3, 'pops')
for i_ in (20, 22, 24): fx(W(6, i_), 'pop'); fx(W(6, i_) + 0.1, 'chime')
dcut(d, K3((0, A(-8.5, -9.5, 0, 270, 618, 17), 17, None), (W(6, 28) - d, A(-8.3, -9.5, 0, 270, 618, 18), 18, 'sine'), (e6 - d, A(-5.6, -9.7, 0.9, 270, 580, 30), 30, 'inout')),      # rule 3: the heroes on their way to the cave
     dict(ZE, hu=g(d, start[7], 27.0, 37.6), hrun=1, tilt23=2.0, dgLk=g(W(6, 28), e6, 1.0, 0.55)), cy=790)
fx(d, 'whoosh'); fx(W(6, 29), 'horn'); fx(W(6, 29) + 0.3, 'steps')
cards.append({'type': 'rules', 't0': round(b + 0.02, 2), 't1': round(e6 - 0.12, 2), 'y': 276, 'head': 'NEW RULES', 'r1': '1 FOLLOWER = +1 XP FOR ZERO', 's1': 'AT 1,000 XP, ZERO EVOLVES', 'r2': 'TOP COMMENT = 1 BUILD A DAY', 's2': 'A TRAP, A ROOM, A MONSTER...',
              'at2': round(c - b, 2), 'r3': 'EVERY NIGHT, THE HEROES COME', 's3': 'IF THE HEART BREAKS: GAME OVER', 'at3': round(d - b, 2)})
fx(b, 'pop'); fx(c, 'pop'); fx(d, 'pop')

# ================================================================== take 7 · AND HERE'S THE FUN PART: EVERY 1,000 NEW FOLLOWERS, ZERO EVOLVES. YOU'LL GET TWO FORMS, AND YOU PICK ONE. / ORC, / TROLL, VAMPIRE... / AND MAYBE ONE DAY, / A DRAGON.
a = start[7] - 0.06; b = W(7, 5) - 0.08; c = W(7, 19) - 0.08; d = W(7, 22) - 0.08; dr = W(7, 26)
dcut(a, K3((0, A(*ZEH, 270, 500, 132), 132, None), (0.16, A(*ZEH, 270, 500, 150), 150, 'out'), (b - a, A(*ZEH, 270, 500, 158), 158, 'sine')), dict(ZE, zmouth=2, zears=1, zwig=1, zlook=0.5, tilt23=0.6), cy=745); fx(a, 'pop'); fx(a + 0.1, 'squeak')
VC = lambda s: A(*HC, 270, 560, s)
dcut(b, K3((0, VC(30), 30, None), (c - b, VC(32), 32, 'sine')), dict(ZE, zlooky=-0.6, zears=0.8, dgEvo=K((b, 0), (W(7, 9) - 0.03, 0), (W(7, 9) + 0.3, 1, 'linear')), tilt23=1.2), cy=770)
cards.append({'type': 'evo', 'count': '0 / 1,000 XP', 't0': round(b + 0.02, 2), 't1': round(c - 0.1, 2), 'y': 272, 'at1': round(W(7, 9) - b, 2), 'at2': round(W(7, 13) - b, 2), 'at3': round(W(7, 16) - b, 2)})
fx(b, 'pop'); fx(W(7, 9), 'evolve'); flash(W(7, 9), 0.2); fx(W(7, 13), 'pop'); fx(W(7, 13) + 0.12, 'pop'); fx(W(7, 16), 'chime')
dcut(c, K3((0, VC(33), 33, None), (d - c, VC(34.5), 34.5, 'sine')), dict(ZE, zlooky=-1, zears=1, zmouth=1, tilt23=1.2,
     dgEvo=K((c, 1), (W(7, 19) - 0.04, 1), (W(7, 19) + 0.3, 2, 'linear'), (W(7, 20) - 0.04, 2), (W(7, 20) + 0.3, 3, 'linear'), (W(7, 21) - 0.04, 3), (W(7, 21) + 0.3, 4, 'linear'))),
     cy=770, shakes=[[round(W(7, 19) - c, 2), 3], [round(W(7, 20) - c, 2), 4], [round(W(7, 21) - c, 2), 4]])
for i_ in (19, 20, 21): fx(W(7, i_) - 0.02, 'evolve'); fx(W(7, i_), 'impact'); flash(W(7, i_), 0.22)
dcut(d, K3((0, VC(34.5), 34.5, None), (dr - d, VC(33), 33, 'sine'), (dr + 0.3 - d, VC(27.5), 27.5, 'out'), (start[8] - 0.06 - d, VC(26.5), 26.5, 'sine')),
     dict(ZE, zlooky=-1, zears=1, zmouth=K((d, 1), (dr - 0.02, 1), (dr, 3)), zbang=K((d, 0), (dr, 0), (dr + 0.2, 1)), dgEvo=K((d, 4), (dr - 0.04, 4), (dr + 0.4, 5, 'linear'), (start[8] - 0.06, 6.0, 'linear')),
          dgFast=g(dr, dr + 0.3, 0, 0.8), tilt23=1.2), cy=775, shakes=[[round(dr - d, 2), 10]])
fx(dr - 0.03, 'dragon'); fx(dr + 0.3, 'fire'); flash(dr, 0.5)

# ================================================================== take 8 · RIGHT NOW, / IT'S JUST ONE GOBLIN, / ONE HEART, / AND ONE VERY LONG TUNNEL. / EVERYTHING IN BETWEEN... / YOU BUILD IT.
a = start[8] - 0.06; b = W(8, 8) - 0.08; c = W(8, 13) - 0.08; e8 = start[9] - 0.06
dcut(a, K3((0, A(-3.2, 0, LZ + 0.4, 270, 500, 25), 25, None), (b - a, A(-3.2, 0, LZ + 0.4, 270, 500, 27), 27, 'sine')),
     dict(ZE, zlooky=0, zears=0.4, tilt23=1.6, dgLab=[
         {'x': -5.75, 'y': -2.9, 'z': LZ + 1.25, 'text': '1 GOBLIN', 't0': round(W(8, 4) - 0.03, 2), 'dx': -100, 'dy': -18, 'size': 30, 'col': '#8fd45a'},
         {'x': HC[0], 'y': HC[1], 'z': HC[2] + 0.4, 'text': '1 HEART', 't0': round(W(8, 6) - 0.03, 2), 'dx': 64, 'dy': -44, 'size': 30, 'col': '#ff5a68'}]), cy=770); flash(a, 0.3)
for i_ in (4, 6): fx(W(8, i_), 'pop')
dcut(b, K3((0, A(0, 0, -57, 270, 620, 13), 13, None), (c - b, A(0, 0, -9, 270, 430, 13), 13, 'inout')),                                 # one very long tunnel: all the way up
     dict(ZE, tilt23=2.0, dgLab=[{'x': 0, 'y': 0, 'z': -29.3, 'text': '1 TUNNEL', 't0': round(W(8, 9) - 0.03, 2), 'dx': 84, 'dy': -40, 'size': 30}]), cy=770)
fx(b, 'whoosh'); fx(W(8, 9), 'pop')
dcut(c, K3((0, A(0, 0, 0, 270, 215, 7.4), 7.4, None), (e8 - c, A(0, 0, 0, 270, 212, 7.7), 7.7, 'sine')), dict(ZE, dgGhost=g(W(8, 13) + 0.1, W(8, 16) + 0.25, 0, 8.2), dgQ=1, dgOrd=1, tilt23=2.4), cy=790)       # everything in between: the places of the builds, from the top down
fx(W(8, 13), 'stone'); fx(W(8, 13) + 0.25, 'pops'); fx(W(8, 13) + 0.9, 'pops'); fx(W(8, 16), 'impact'); flash(W(8, 16), 0.2)

# ================================================================== take 9 · THEN WE HEARD THEM. / FOOTSTEPS. / TORCHES. / STEEL. / THREE HEROES WALKED STRAIGHT INTO OUR DUNGEON.
a = start[9] - 0.06; b = W(9, 4) - 0.08; c = W(9, 5) - 0.08; d = W(9, 6) - 0.08; e = W(9, 7) - 0.08; f = W(9, 11) - 0.08
dcut(a, K3((0, A(*ZEH, 270, 500, 110), 110, None), (b - a, A(*ZEH, 270, 500, 122), 122, 'sine')), dict(ZE, zears=K((a, 0.2), (a + 0.35, 0.2), (a + 0.5, 1, 'out')), zlooky=K((a, 0), (a + 0.4, 0), (a + 0.65, -1, 'out')), dgDust=g(a + 0.3, b, 0, 1), tilt23=0.6),
     cy=745, shakes=[[0.32, 5], [0.86, 6]])
fx(a + 0.3, 'thud'); fx(a + 0.84, 'thud')
def hshot(t0, t1, u0, sp, ox, oy, IS0, IS1, who=0, st=None, **kw):                  # a close shot that follows one of the heroes on the path (ox, oy: the point of interest, in metres from his feet)
    u1 = u0 + sp * (t1 - t0); off = who * 1.55; p0, p1 = PAT(u0 - off), PAT(u1 - off)
    dcut(t0, K3((0, A(p0[0], p0[1], 0, 270 + ox * IS0, 480 + oy * IS0, IS0), IS0, None), (t1 - t0, A(p1[0], p1[1], 0, 270 + ox * IS1, 480 + oy * IS1, IS1), IS1, 'linear')),
         dict(dict(hu=g(t0, t1, u0, u1), hrun=1, tilt23=0, dgLk=0.4), **(st or {})), **kw)      # dgLk: the night stays around the torch
hshot(b, c, 20.0, 1.5, -0.1, 0.34, 350, 372, cy=745, shakes=[[0.1, 6], [0.48, 6], [0.86, 6]]); fx(b, 'steps'); fx(b + 0.1, 'thud'); fx(b + 0.48, 'thud')
hshot(c, d, 21.8, 1.3, 0.41, 1.4, 250, 272, who=1, cy=745); fx(c, 'ignite'); fx(c + 0.1, 'fire')
hshot(d, e, 23.3, 1.3, 0.64, 1.36, 250, 275, st=dict(hglint=g(d + 0.12, e - 0.12, 0, 1)), cy=745); fx(d + 0.1, 'shing'); flash(d + 0.3, 0.2)
dcut(e, K3((0, A(-9.6, -9.6, 1.2, 270, 540, 30), 30, None), (f - e, A(-9.9, -9.9, 1.2, 270, 540, 34), 34, 'sine')), dict(hu=g(e, f, 38.2, CAVE_U + 0.4), hrun=1, tilt23=1.0, dgLk=0.5), cy=775); fx(e, 'march'); fx(f - 0.4, 'wind')      # into the cave
ZC5 = PU(5, 34); e9 = start[10] - 0.06; f9 = f; H9 = PU(5, 136) + 0.6; HV = 1.6             # Zero has come up to listen: he stands in the first coil, past the corner; the heroes come out of the dark above him
dcut(f, K3((0, A(0, 0, -9.3, 300, 500, 25), 25, None), (e9 - f, A(0, 0, -9.6, 300, 500, 27), 27, 'sine')),
     dict(hu=g(f, e9, H9, H9 + HV * (e9 - f)), hrun=1, zu=ZC5, zf=-1, zears=1, zmouth=1, zbang=g(e9 - 0.44, e9 - 0.24, 0, 1), tilt23=1.4), cy=775)
fx(f, 'steps'); fx(f + 0.5, 'steps')

# ================================================================== take 10 · ZERO RAN, / AND THEY CHASED HIM RIGHT INTO THE DARK. / THE HEART STARTED BEATING FASTER... AND FASTER... AND THE BONES ON THE FLOOR STOOD UP. / PROTECT THE HEART!
a = start[10] - 0.06; b = W(10, 2) - 0.08; bm = W(10, 6) - 0.08; c = W(10, 10) - 0.08; d = W(10, 15) - 0.08; e = W(10, 17) - 0.08; f = W(10, 25) - 0.08; SPEC = e
zp0, zp1 = PAT(ZC5), PAT(ZC5 + 1.5); hA = H9 + HV * (a - f9)
dcut(a, K3((0, A(zp0[0], zp0[1], zp0[2] + 0.7, 270, 500, 96), 96, None), (b - a, A(zp1[0], zp1[1], zp1[2] + 0.7, 270, 500, 84), 84, 'out')),
     dict(zu=K((a, ZC5), (a + 0.45, ZC5), (b, ZC5 + 1.5, 'in')), zf=K((a, -1), (a + 0.4, -1), (a + 0.42, 1)), zfear=K((a, 1), (a + 0.5, 1), (b, 0.3)),
          zmouth=3, zears=-0.6, zrun=K((a, 0), (a + 0.42, 0), (a + 0.5, 1)), zbang=K((a, 1), (a + 0.4, 1), (a + 0.5, 0)), hu=g(a, b, hA, hA + 2.0), hrun=1, tilt23=0.6), cy=745)
fx(a + 0.05, 'squeak'); fx(a + 0.45, 'whoosh')
dcut(b, K3((0, A(0, 0, -10.6, 250, 500, 23), 23, None), (bm - b, A(0, 0, -11.4, 250, 500, 23), 23, 'linear')),                          # the chase: down the first coil...
     dict(zu=g(b, bm, ZC5 + 1.5, PU(5, -46) + 3.0), zf=1, zrun=1, zmouth=3, zears=-0.6, zfear=0.3, hu=g(b, bm, hA + 2.0, PU(5, 45) + 2.0), hrun=1, tilt23=1.2), cy=775)
dcut(bm, K3((0, A(0, 0, -42.3, 250, 500, 23), 23, None), (c - bm, A(0, 0, -43.3, 250, 500, 23), 23, 'linear')),                         # ...and three coils lower, right into the dark
     dict(zu=g(bm, c, PU(2, 124), PU(2, 6)), zf=1, zrun=1, zmouth=3, zears=-0.6, zfear=0.3, hu=g(bm, c, PU(2, 136) - 3.5, PU(2, 68)), hrun=1, dgAmb=0.8, dgTorchS=0.75, tilt23=1.2), cy=775)
fx(b, 'steps'); fx(b + 0.6, 'steps'); fx(bm, 'whoosh'); fx(bm + 0.2, 'steps'); fx(bm + 0.5, 'squeak')
ROOMV = lambda s: A(*HC, 270, 470, s)
dcut(c, K3((0, ROOMV(33), 33, None), (d - c, ROOMV(35.5), 35.5, 'sine')),
     dict(zx=K((c, -8.0), (c + 0.4, -5.45), (c + 1.2, -0.4), (d, -0.9)), zy=K((c, -1.9), (c + 0.4, -0.78), (c + 1.2, -0.75), (d, -2.9)), zz=K((c, LZ), (c + 0.4, LZ), (c + 1.2, ZF), (d, ZF)), zf=1, zrun=1, zmouth=3, zears=-0.6,
          hu=g(c, d - 0.2, END_U - 6.5, END_U), hrun=1, dgTorch=0.12, dgAmb=0.75, dgFast=g(c, d, 0, 0.5), tilt23=1.4), cy=745)
dcut(d, K3((0, A(*HC, 270, 480, 105), 105, None), (e - d, A(*HC, 270, 480, 126), 126, 'out')), dict(dgTorch=0.12, dgAmb=0.75, dgFast=1, tilt23=0), cy=750, shakes=[[0.05, 6], [0.4, 7]])
dcut(e, K3((0, A(-6.6, -2.3, LZ + 0.7, 270, 500, 58), 58, None), (f - e, A(-6.6, -2.3, LZ + 0.7, 270, 500, 52), 52, 'sine')),
     dict(hu=END_U, hrun=0, hfight=g(e, e + 0.5, 0, 1), hfear=g(W(10, 19), W(10, 24), 0, 1), sk=g(W(10, 19) - 0.1, W(10, 24) + 0.25, 0, 1), zx=-1.15, zy=-4.5, zz=ZF, zf=-1, zfear=0.5, zears=-0.5,
          dgTorch=0.12, dgAmb=0.75, dgFast=1, tilt23=1.0), cy=750, spectacle=True, shakes=[[round(W(10, 23) - e, 2), 8]])
fx(W(10, 19) - 0.1, 'bones'); fx(W(10, 21), 'bones'); fx(W(10, 23), 'impact'); flash(W(10, 23), 0.4); fx(W(10, 23) + 0.1, 'growl')
end10 = start[11] - 0.06
FGT = dict(hu=END_U, hrun=0, hfight=1, hfear=1, hatk=g(f, end10, 0.05, 2.6), sk=1, skAdv=g(f, f + 0.6, 0, 1), zx=-1.15, zy=-4.5, zz=ZF, zf=-1, zfear=0.5, zears=-0.5, zmouth=3, dgTorch=0.12, dgAmb=0.8, dgFast=1)
dcut(f, K3((0, A(-6.6, -2.2, LZ + 0.8, 270, 500, 70), 70, None), (0.85, A(-6.6, -2.2, LZ + 0.8, 270, 500, 80), 80, 'out')), dict(FGT, tilt23=0.6), cy=765, shakes=[[0.25, 9], [0.7, 10]])
dcut(f + 0.85, K3((0, A(-5.2, -2.4, LZ - 0.2, 270, 480, 40), 40, None), (end10 - f - 0.85, A(-5.2, -2.4, LZ - 0.2, 270, 480, 45), 45, 'out')), dict(FGT, tilt23=1.0), cy=750, shakes=[[0.3, 12]])
for i_, tt in enumerate((f + 0.25, f + 0.7, f + 1.15)): fx(tt, 'clash'); flash(tt, 0.45 + 0.1 * i_)
fx(f + 0.1, 'roar'); fx(f + 0.5, 'zap'); fx(f + 0.9, 'arrows'); fx(end10 - 0.15, 'boom'); flash(end10 - 0.1, 0.95)

# ================================================================== take 11 · THREE HEROES CAME IN. NONE CAME OUT. / THEY LEFT THEIR GOLD... AND ONE SHIELD.
a = start[11] - 0.06; b = W(11, 4) - 0.08; c = W(11, 7) - 0.08; d = W(11, 11) - 0.08
AFT = dict(sk=1, skAdv=0, dgOut=0, dgGold=1, dgShield=1, dgTorch=0.5)
dcut(a, K3((0, A(-8, 0, LZ + 4.5, 270, 440, 18), 18, None), (b - a, A(-8, 0, LZ + 4.5, 270, 440, 16.5), 16.5, 'sine')), dict(AFT, zx=-1.15, zy=-4.5, zz=ZF, zf=-1, zears=-0.3, dgDust=g(a, b, 0.8, 0.1), tilt23=2.2), cy=745); fx(a, 'hush')
dcut(b, K3((0, A(-6.5, -1.6, LZ + 0.3, 270, 500, 62), 62, None), (c - b, A(-6.5, -1.6, LZ + 0.3, 270, 500, 68), 68, 'sine')),
     dict(AFT, dgOut=K((b, 0), (W(11, 4), 0), (W(11, 4) + 0.22, 1, 'linear'), (W(11, 5), 1), (W(11, 5) + 0.22, 2, 'linear'), (W(11, 6), 2), (W(11, 6) + 0.22, 3, 'linear')), tilt23=1.0), cy=750)
for i_ in (4, 5, 6): fx(W(11, i_) + 0.05, 'hush')
dcut(c, K3((0, A(-6.4, -1.7, LZ + 0.25, 270, 510, 92), 92, None), (d - c, A(-6.4, -1.7, LZ + 0.25, 270, 510, 102), 102, 'sine')),
     dict(AFT, dgOut=3, zx=g(c, c + 0.9, -5.2, -6.0, 'out'), zy=g(c, c + 0.9, -1.0, -2.05, 'out'), zz=LZ, zf=-1, zrun=K((c, 0.7), (c + 0.8, 0.7), (c + 0.95, 0)), zears=0.7, zlooky=0.6, tilt23=0.8,
          zcoin=K((c, 0), (W(11, 10) - 0.1, 0), (W(11, 10) + 0.15, 1, 'out')), zmouth=K((c, 0), (W(11, 10) + 0.1, 0), (W(11, 10) + 0.12, 2))), cy=765)
fx(W(11, 10), 'coins'); fx(W(11, 10) + 0.35, 'chime')
SHD = (-5.95, -2.75, LZ + 0.05)
dcut(d, K3((0, A(*SHD, 300, 480, 150), 150, None), (start[12] - 0.06 - d, A(*SHD, 300, 480, 186), 186, 'sine')),
     dict(AFT, dgOut=3, zx=-6.0, zy=-2.05, zz=LZ, zf=1, zhat=1, zcoin=1, zmouth=0, zlook=1, zlooky=1, zears=0.6, ztilt=0.12, dgGlint=g(W(11, 13) - 0.05, W(11, 13) + 0.6, 0, 1), tilt23=0.6), cy=770)
fx(W(11, 13), 'shing'); fx(W(11, 13) + 0.2, 'chime')

# ================================================================== take 12 · BUT SOMEWHERE UP THERE, / SOMEONE'S COMING WHO HAS NEVER LOST. / THE LEGENDARY HERO. / HE GETS HERE ON DAY 100. / 99 DAYS LEFT.
a = start[12] - 0.06; b = W(12, 4) - 0.08; c = W(12, 10) - 0.08; d = W(12, 13) - 0.08
dcut(a, K3((0, A(-6.2, -2.4, LZ + 0.5, 270, 480, 58), 58, None), (b - a, A(-18, -18, 12, 270, 560, 10.5), 10.5, 'inout')), dict(AFT, dgOut=3, zx=-6.0, zy=-2.05, zz=LZ, zf=1, zhat=1, zcoin=1, zlooky=-1, zears=0.8, tilt23=g(a, b, 0.8, 2.4)), cy=745)
fx(a + 0.1, 'whoosh'); fx(a + 0.3, 'wind')
VST = dict(dg=1, dgVista=1, tilt23=0, fg23='dust', fgn23=0.5)
def vcut(t0, t1, z0, z1, st=None, y0=0, y1=0, **kw): cut(t0, [[0, 0, y0, z0], [round(t1 - t0, 3), 0, y1, z1, 'sine']], night=0, noHud=True, drift=5, push=0, set=dict(VST, **(st or {})), **kw)
vcut(b, c, 1.0, 1.1, dict(lgGlow=0, lgEyes=0), cy=775); flash(b, 0.3); fx(b, 'wind')
vcut(c, d, 1.24, 1.38, dict(lgGlow=g(W(12, 11) - 0.03, W(12, 11) + 0.3, 0, 1), lgEyes=g(W(12, 12) - 0.03, W(12, 12) + 0.2, 0, 1)), y0=24, y1=34, cy=775)
cards.append({'type': 'pill', 't0': round(W(12, 11) - 0.03, 2), 't1': round(d - 0.1, 2), 'y': 150, 'text': 'THE LEGENDARY HERO', 'sub': 'HE HAS NEVER LOST', 'border': '#ef5a4a', 'color': '#ffd43b'})
fx(W(12, 11) - 0.03, 'shing'); fx(W(12, 11), 'impact'); flash(W(12, 11), 0.3); fx(W(12, 12), 'horn')
vcut(d, start[13] - 0.06, 1.12, 1.0, dict(lgGlow=1, lgEyes=1), cy=775)
hb0 = round(W(12, 16) - 0.05, 2)
cards.append({'type': 'herobox', 't0': hb0, 't1': round(start[13] - 0.15, 2), 'y': 205, 'from': 100, 'to': 99, 'flipAt': round(W(12, 20) - hb0, 2)})
fx(W(12, 16), 'pop'); fx(W(12, 20), 'tick'); fx(W(12, 20) + 0.02, 'impact'); flash(W(12, 20), 0.2)

# ================================================================== take 13 · SAME RULES. WHAT DO WE BUILD NEXT? / A TRAP, A MONSTER, A TREASURE ROOM? / YOU DECIDE. / DAY 2 STARTS... NOW!
a = start[13] - 0.06; b = W(13, 7) - 0.08; c = W(13, 14) - 0.08; d = W(13, 16) - 0.08; e = W(13, 19) - 0.05
END = dict(AFT, dgOut=3, zx=-6.0, zy=-2.05, zz=LZ, zf=1, zhat=1, zears=0.6)
V13 = lambda s: A(0, 0, -33, 270, 540, s)
dcut(a, K3((0, V13(11.6), 11.6, None), (b - a, V13(12.5), 12.5, 'sine')), dict(END, dgGhost=g(W(13, 2) - 0.05, W(13, 2) + 0.9, 0, 3), dgQ=1, dgGmax=3, tilt23=2.2), cy=750); flash(a, 0.3); fx(a, 'pop'); fx(W(13, 2), 'pops')
dcut(b, K3((0, V13(12.5), 12.5, None), (c - b, V13(13.4), 13.4, 'sine')), dict(END, dgGhost=3, dgQ=1, dgGmax=3, tilt23=2.2,
     dgIcons=K((b, 0), (W(13, 8) - 0.05, 0), (W(13, 8) + 0.28, 1, 'linear'), (W(13, 10) - 0.05, 1), (W(13, 10) + 0.28, 2, 'linear'), (W(13, 12) - 0.05, 2), (W(13, 12) + 0.28, 3, 'linear'))), cy=750)
for i_ in (8, 10, 12): fx(W(13, i_), 'pop'); fx(W(13, i_) + 0.1, 'chime')
dcut(c, K3((0, V13(13.4), 13.4, None), (d - c, V13(13.9), 13.9, 'sine')), dict(END, dgGhost=3, dgQ=1, dgGmax=3, dgIcons=3, tilt23=2.6, dgAmb=0.7), cy=750)
cards.append({'type': 'vote', 't0': round(c + 0.02, 2), 't1': round(d - 0.08, 2), 'y': 300, 'l1': 'WHAT DO WE', 'l2': '*BUILD NEXT?*', 'pill': 'YOU DECIDE'}); fx(c, 'impact')
ZD = (-6.0, -2.05, LZ + 0.88)
dcut(d, K3((0, A(*ZD, 270, 500, 138), 138, None), (e - d, A(*ZD, 270, 500, 160), 160, 'sine')), dict(END, zhat=K((d, 1), (d + 0.25, 1), (d + 0.6, 0.0, 'inout')), zmouth=K((d, 0), (d + 0.55, 0), (d + 0.57, 2)), zglow=1, zears=1, zwig=1, tilt23=0.6), cy=750)
fx(d + 0.3, 'pop')
dcut(e, K3((0, A(*HC, 270, 640, 54), 54, None), (D - e, A(*HC, 270, 640, 62), 62, 'sine')), dict(AFT, dgOut=3, dgAmb=0.45, dgTorch=0.3, tilt23=0), cy=790)
cards.append({'type': 'endcard', 't0': round(e + 0.02, 2), 't1': D + 0.5, 'y': 330, 'word': 'DUNGEON', 'text': 'DAY 2', 'pill': 'FOLLOW FOR DAY 2'})
flash(e, 0.7); fx(e, 'impact'); fx(e, 'boom'); fx(round(D - 0.03, 2), 'cut')
for k in (2, 3, 5, 8, 11, 13): fx(start[k] - 0.06, 'whoosh')

# ------------------------------------------------------------------ the heartbeat: one list of beats for the picture and for the sound
BEAT = 60 / 104; beats = []
anchors = [(0.0, 2 * BEAT), (W(5, 6), 2 * BEAT), (start[6] - 0.06, 2 * BEAT), (W(8, 7), 2 * BEAT), (start[9] - 0.06, 2 * BEAT), (W(10, 10), None), (start[11] + 0.25, 2 * BEAT), (start[12] - 0.06, 2 * BEAT), (start[13] - 0.06, 2 * BEAT), (W(13, 19) - 0.05, 2 * BEAT)]
for i, (t0, per) in enumerate(anchors):
    t1 = anchors[i + 1][0] if i + 1 < len(anchors) else D + 2
    if per is None:                                                                  # take 10: faster... and faster
        tt, p = t0, BEAT
        while tt < t1 - 0.5:
            beats.append(round(tt, 3)); tt += p; p = max(0.21, p * (0.88 if tt < W(10, 25) else 0.97))
    else:
        tt = t0
        while tt < t1 - 0.45 * per: beats.append(round(tt, 3)); tt += per
beats = sorted(set(beats))
def phase(t):
    i = max(0, sum(1 for b_ in beats if b_ <= t + 1e-9) - 1); nxt = beats[i + 1] if i + 1 < len(beats) else beats[i] + 2 * BEAT
    return round(i + min(0.999, max(0.0, (t - beats[i]) / (nxt - beats[i]))), 4)
AUD = [(0.0, t1b - 0.3), (W(5, 6) - 0.01, start[6] - 0.3), (W(8, 7) - 0.01, W(8, 7) + 0.1), (W(10, 10) - 0.01, start[11] - 0.4), (start[11] + 0.2, W(11, 7)), (W(13, 19) - 0.06, D - 0.4)]
for i, b_ in enumerate(beats):
    if any(a_ <= b_ <= z_ for a_, z_ in AUD): fx(b_, 'heart' if (beats[i + 1] - b_ if i + 1 < len(beats) else 1) > 0.42 else 'heart1')

# ------------------------------------------------------------------ cuts -> shots
cuts.sort(key=lambda c_: c_[0]); shots = []
def fix_ramp(v, t0):
    _, a0, a1, v0, v1, e_ = v
    if a0 < t0 and a1 > a0 and isinstance(v0, (int, float)): v0 = v0 + (v1 - v0) * min(1.0, (t0 - a0) / (a1 - a0)); a0 = t0
    return [[round(max(0, a0 - t0), 3), v0], [round(max(0.01, a1 - t0), 3), v1, e_]]
for i, (t0, c_, kw) in enumerate(cuts):
    t1 = cuts[i + 1][0] if i + 1 < len(cuts) else D; dd = round(t1 - t0, 3); kw = dict(kw)
    keys = [k_[:4] + ([k_[4]] if len(k_) > 4 else (['linear'] if j else [])) for j, k_ in enumerate(c_)] if isinstance(c_, list) else [[0, c_['x'], c_['y'], c_['z0']], [dd, c_['x'], c_['y'], c_['z1']]]
    s_ = {'t0': t0, 't1': round(t1, 3), 'cam': keys}; st = dict(kw.pop('set', {}))
    for k_, v in list(st.items()):
        if isinstance(v, tuple) and v[0] == 'ramp': st[k_] = fix_ramp(v, t0)
        elif isinstance(v, tuple) and v[0] == 'keys': st[k_] = [[round(max(0, a_ - t0), 3), val] + list(rest) for (a_, val, *rest) in v[1]]
    if st.get('dg'):                                                                 # the phase of the Heart, beat by beat
        st['dgPhase'] = [[0, phase(t0)]] + [[round(b_ - t0, 3), phase(b_), 'linear'] for b_ in beats if t0 < b_ < t1] + [[dd, phase(t1 - 1e-4), 'linear']]
        if 'fg23' not in st and not st.get('dgVista') and not st.get('vcu'): st['fg23'] = 'dust'; st['fgn23'] = 0.6
    if 'fg23' in st: st.update({'fgx23': keys[0][1], 'fgy23': keys[0][2], 'fgs23': keys[0][3]})
    s_['set'] = st; s_.update(kw); shots.append(s_)
for c_ in caps:                                                                      # captions sit where the shot leaves room
    sh = [s_ for s_ in shots if s_['t0'] <= c_['t0'] + 0.06 < s_['t1']]; c_['y'] = (sh[0] if sh else shots[-1]).get('cy', 600)
def _mins(l): h, m = l.split(' ')[0].split(':'); h = int(h) % 12 + (12 if l.endswith('PM') else 0); return h * 60 + int(m)
def _lab(m): m %= 1440; h = m // 60; return f"{(h % 12) or 12}:{m % 60:02d} {'PM' if h >= 12 else 'AM'}"
def holds(keys):
    out = []
    for i, (t_, l) in enumerate(keys):
        out.append([round(t_, 2), l])
        if i + 1 < len(keys):
            m0, m1 = _mins(l), _mins(keys[i + 1][1]); step = max(1, min(25, int((keys[i + 1][0] - t_) * 2)))
            if m1 > m0: step = min(step, m1 - m0 - 1)
            if step > 0: out.append([round(keys[i + 1][0] - 0.03, 2), _lab(m0 + step)])
    return out
ep = {
    'name': 'Infinite Dungeon · Day 1 · Day one... again', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.3, 'kinetic': 1,
    'data': DATA, 'set': ALL,
    'title': {'text': 'DAY 1', 'word': 'DUNGEON', 'out': round(t1b - 0.22, 2), 'y': 285},
    'hud': {'from': round(start[6] - 0.06, 2), 'to': round(e, 2), 'day': 1, 'dungeon': 1, 'place': 'THE INFINITE DUNGEON', 'boxLabel': 'LEGENDARY HERO', 'evoName': 'GOBLIN', 'evoMax': 1000, 'evoUnit': 'XP', 'evo': [[0, 0]], 'builds': 1, 'labels': ['MONSTERS', 'BUILDS'],
            'clock': holds([[round(start[6], 2), '10:40 PM'], [round(start[9] - 0.1, 2), '11:59 PM'], [round(start[9] - 0.06, 2), '12:00 AM'], [round(start[11], 2), '12:20 AM'], [D, '12:50 AM']]),
            'villagers': [[0, 1], [round(W(10, 19), 2), 1], [round(W(10, 24) + 0.2, 2), 6]], 'houses': [[0, 0]], 'dragon': [[0, 99]], 'dragonPulse': [round(W(12, 20), 2)], 'rules': [[0, 3]],
            'deltas': [{'t0': round(W(10, 23), 2), 'text': '+5 SKELETONS', 'color': '#8fd45a'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 104, 'key': 'C', 'sections': [[0, 'hook'], [round(t1b, 2), 'calm'], [round(t1d, 2), 'battle'], [round(start[2] - 0.06, 2), 'hush'], [round(W(2, 3) - 0.08, 2), 'dungeon'], [round(start[3] - 0.06, 2), 'calm'],
                                                             [round(W(3, 18) - 0.08, 2), 'rise'], [round(start[4] - 0.06, 2), 'hush'], [round(gob, 2), 'dungeon'], [round(W(5, 18) - 0.08, 2), 'hush'], [round(start[6] - 0.06, 2), 'build'],
                                                             [round(W(6, 25) - 0.08, 2), 'rise'], [round(start[7] - 0.06, 2), 'build'], [round(W(7, 19) - 0.08, 2), 'battle'], [round(start[8] - 0.06, 2), 'dungeon'], [round(start[9] - 0.06, 2), 'hush'],
                                                             [round(W(9, 7) - 0.08, 2), 'rise'], [round(start[10] - 0.06, 2), 'battle'], [round(W(10, 25) - 0.08, 2), 'battle'], [round(start[11] - 0.06, 2), 'hush'], [round(W(11, 7) - 0.08, 2), 'dungeon'],
                                                             [round(start[12] - 0.06, 2), 'hush'], [round(W(12, 4) - 0.08, 2), 'rise'], [round(W(12, 11) - 0.03, 2), 'battle'], [round(W(12, 13) - 0.08, 2), 'rise'], [round(start[13] - 0.06, 2), 'end']]},
              'cave': [[0, round(t1b, 2)], [round(start[4] + 1.6, 2), round(W(6, 25) - 0.08, 2)], [round(start[7] - 0.06, 2), round(W(9, 4) - 0.08, 2)], [round(W(9, 11) - 0.08, 2), round(start[12] + 0.9, 2)], [round(start[13] - 0.06, 2), D]],
              'sfx': sorted([s_ for s_ in sfx if s_[1]]), 'voice': [[f'voice/tight-{k:02d}.wav', start[k]] + ([VGAIN[k]] if k in VGAIN else []) for k in range(1, NT + 1)]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· shots', len(shots), f'· spectacle at {SPEC:.1f} s ({100 * SPEC / D:.0f}%)', '· takes', {k: start[k] for k in start})
