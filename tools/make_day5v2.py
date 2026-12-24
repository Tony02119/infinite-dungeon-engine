"""Infinite Wood · Day 5 — cut on the voice (11 ElevenLabs takes, tightened: episodes/day5/voice/tight-NN.wav + phrases.json).
Every shot and caption is placed on a phrase of the voice, like Days 1-4 (narration all the way, 1-4 word captions).
Numbers: 17,000 subscribers (+1,600 houses), villagers 14,591 -> 16,191, houses 14,805 -> 16,405, no deaths, Dragon King 96 -> 95, 5 rules.
Top comment: "Can we make a bar and I am the bartender" (242 likes) -- @walczakcolin & @tobias_rs123.
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, 'episodes', 'day5')
PH = {int(k): v for k, v in json.load(open(os.path.join(EP, 'voice', 'phrases.json'))).items()}
C5 = json.load(open(os.path.join(ROOT, 'data', 'c5.json')))
R = C5['wall']['r']
BW = (-470, 905); BE = (480, 885)
DAWN = [0.95, 0.70, 0.62]; GOLD = [1.0, 0.72, 0.50]; WARM = [1.0, 0.88, 0.74]
PRE = {'bar_west': 0, 'bar_east': 0, 'built5': 0, 'wallStone': 0, 'founderStone': 0, 'forgeStone': 0, 'kitchenStone': 0, 'campStone': 0, 'clouds': 0.6}
UP = dict(PRE, built5=1600, bar_west=1, bar_east=1)
ALL = dict(UP, founderStone=1, forgeStone=1, kitchenStone=1, campStone=1)
FULL = dict(ALL, wallStone=1)

# ------------------------------------------------------------------ voice placement
GAP = {1: 0.25, 2: 0.25, 3: 0.3, 4: 0.9, 5: 0.3, 6: 0.15, 7: 1.5, 8: 0.25, 9: 0.9, 10: 0.35, 11: 0.0}
start, t = {}, 0.15
for k in range(1, 12):
    start[k] = round(t, 3); t += PH[k]['dur'] + GAP[k]
VOICE_END = start[11] + PH[11]['dur']
D = round(VOICE_END + 1.6, 2)                                   # + end card
ph = lambda k, i: (round(start[k] + PH[k]['phrases'][i][0], 3), round(start[k] + PH[k]['phrases'][i][1], 3))
S = lambda k, i: ph(k, i)[0]
E = lambda k, i: ph(k, i)[1]
TE = lambda k: start[k] + PH[k]['dur']

# ------------------------------------------------------------------ captions: every phrase, 1-4 words per line, two lines max
caps = []
def words(s): return s.replace('*', ' ').replace('!', ' ').split()
for k in range(1, 12):
    P = PH[k]['phrases']
    for i, (a, b, txt) in enumerate(P):
        t0 = start[k] + a - 0.04
        nxt = start[k] + P[i + 1][0] - 0.04 if i + 1 < len(P) else (start[k + 1] - 0.04 if k < 11 else D - 1.6)
        t1 = min(nxt, start[k] + b + 0.7)
        if k == 5 and i == 8:                                      # "STONE, STONE, STONE!" -> three hits
            for j, w in enumerate(['*STONE*,', '*STONE*,', '*STONE*!']):
                caps.append({'t0': round(t0 + j * (t1 - t0) / 3, 2), 't1': round(t0 + (j + 1) * (t1 - t0) / 3, 2), 'text': w})
            continue
        toks = txt.split(' '); n = len(words(txt))
        if '...' in txt and n > 4 and txt.index('...') < len(txt) - 4:   # "A BRAND NEW RING... AROUND THE VILLAGE!" -> two captions
            cut = txt.index('...') + 3; first, second = txt[:cut].strip(), txt[cut:].strip(); mid = t0 + (t1 - t0) * len(first) / len(txt)
            caps.append({'t0': round(t0, 2), 't1': round(mid, 2), 'text': first}); caps.append({'t0': round(mid, 2), 't1': round(t1, 2), 'text': second}); continue
        if n > 3:
            h = (len(toks) + 1) // 2; txt = ' '.join(toks[:h]) + '\n' + ' '.join(toks[h:])
        caps.append({'t0': round(t0, 2), 't1': round(t1, 2), 'text': txt})

# ------------------------------------------------------------------ shots (cut list)
cuts = []
def cut(t0, cam, **kw): cuts.append((round(t0, 3), cam, kw))
def cam(x, y, z0, z1, x1=None, y1=None, punch=None):
    return {'x': x, 'y': y, 'z0': z0, 'z1': z1, 'x1': x if x1 is None else x1, 'y1': y if y1 is None else y1, 'punch': punch}
def lab(x, y, h, text, sub=None, t0=0.15, size=14, t1=None):
    L = {'x': x, 'y': y, 'h': h, 'text': text, 'size': size, 't0': t0}
    if sub: L['sub'] = sub
    if t1: L['t1'] = t1
    return L
def builders(bx, by):
    return {'kind': 'villager', 'shape': 'points', 'n': 7, 'pts': [[bx + dx, by + 51 + (k % 2) * 6] for k, dx in enumerate([-52, -34, -16, 4, 22, 40, 56])]}
def g(t_abs, t0, t1, v0, v1, ease='linear'):
    """a keyed ramp in GLOBAL time, converted later to shot-local keys"""
    return ('ramp', t_abs, t0, t1, v0, v1, ease)

cards, sfx, flashes = [], [], []
def fx(t0, name): sfx.append([round(t0, 2), name])

# --- take 1: DAY 5. / 17,000 OF YOU! / YESTERDAY... WE BLED. / TONIGHT... WE PARTY!
cut(0.0, cam(0, -40, 0.42, 0.5), night=0.3, set=dict(PRE, nightTint=DAWN))
fx(0.0, 'impact')
cut(S(1, 1) - 0.06, cam(0, -60, 0.165, 0.2), wide=True, night=0.3, set=dict(PRE, nightTint=DAWN, clouds=0.9),
    fx=[{'type': 'birds', 't0': 0.0, 'dur': 3.0, 'x0': -900, 'y0': 600, 'x1': 200, 'y1': -400, 'h': 260, 'n': 9, 's': 4}])
cards.append({'type': 'mlc', 't0': round(S(1, 1) + 0.25, 2), 't1': round(S(1, 2) - 0.06, 2), 'y': 285, 'text': 'A BAR'})
fx(S(1, 1) - 0.06, 'whoosh'); fx(S(1, 1) + 0.25, 'pop')
cut(S(1, 2) - 0.06, cam(36, -40, 2.3, 2.6), night=0.55, set=dict(PRE, nightTint=DAWN))
fx(S(1, 2) - 0.06, 'whoosh'); fx(S(1, 3), 'bell')
cut(S(1, 4) - 0.06, cam(BW[0], BW[1] + 4, 3.5, 3.9, punch=S(1, 5) - (S(1, 4) - 0.06)), night=0.72, drift=1, set=dict(FULL, cut_west=1, windows=1, cheers=[round(S(1, 5), 2)]))
fx(S(1, 4) - 0.06, 'whoosh'); fx(S(1, 4), 'crowd'); fx(S(1, 5), 'clink'); fx(S(1, 5), 'cheers'); fx(S(1, 5), 'impact'); flashes.append([round(S(1, 5), 2), 0.35])

# --- take 2: THIS MORNING? / 1,600 NEW VILLAGERS! / A BRAND NEW RING... AROUND THE VILLAGE!
cut(start[2] - 0.06, cam(1990, 120, 0.95, 1.12), night=0.06, set=dict(PRE, built5=g(0, S(2, 1), E(2, 2) - 0.6, 0, 1600)))
cards.append({'type': 'stats', 't0': round(S(2, 1) - 0.1, 2), 't1': round(S(2, 2), 2), 'y': 300, 'count': 1600, 'line1': '16,191 VILLAGERS', 'line2': '+1,600 HOUSES TODAY', 'pill': 'TOP COMMENT: A BAR', 'roll': 1.2})
fx(start[2] - 0.06, 'whoosh'); fx(S(2, 1), 'pop'); fx(S(2, 1) + 0.3, 'pops'); fx(S(2, 1) + 1.6, 'pops')
cut(S(2, 2) - 0.06, cam(2068, 60, 2.4, 1.5), night=0.06, set=dict(PRE, built5=g(0, S(2, 2), E(2, 2), 1336, 1380)))
fx(S(2, 2) - 0.06, 'whoosh'); fx(S(2, 2), 'pops'); fx(E(2, 2) - 0.1, 'chime')

# --- take 3: MOST LIKED COMMENT. / 242 LIKES. / "CAN WE MAKE A BAR... AND I AM THE BARTENDER?" / COLIN. / TOBIAS. / YOU'RE HIRED!
cut(start[3] - 0.06, cam(0, 850, 0.52, 0.6, y1=880), night=0.05, set=dict(PRE, built5=1600))
cards.append({'type': 'comment', 't0': round(S(3, 0) + 0.1, 2), 't1': round(E(3, 3) + 0.25, 2), 'y': 330, 'user': 'walczakcolin & @tobias_rs123', 'likes': 242,
              'text': 'Can we make a bar and I am the bartender', 'typing': round(E(3, 3) - S(3, 2), 2), 'typeAt': round(S(3, 2), 2)})
fx(start[3] - 0.06, 'whoosh'); fx(S(3, 0) + 0.1, 'pop')
cut(S(3, 2) - 0.06, cam(-120, 900, 0.85, 0.95, x1=-60), night=0.05, set=dict(PRE, built5=1600))
cut(S(3, 4) - 0.06, cam(BW[0], BW[1] + 20, 1.7, 1.85), night=0.05, set=dict(PRE, built5=1600), labels=[lab(BW[0], BW[1], 30, 'COLIN', '@WALCZAKCOLIN', size=16)])
fx(S(3, 4) - 0.06, 'whoosh')
cut(S(3, 5) - 0.06, cam(BE[0], BE[1] + 20, 1.7, 1.85), night=0.05, set=dict(PRE, built5=1600), labels=[lab(BE[0], BE[1], 30, 'TOBIAS', '@TOBIAS_RS123', size=16)])
fx(S(3, 5) - 0.06, 'whoosh')
cut(S(3, 6) - 0.06, cam(0, 880, 0.5, 0.58, punch=0.06), night=0.05, set=dict(PRE, built5=1600),
    labels=[lab(BW[0], BW[1], 30, 'HIRED', '@WALCZAKCOLIN', size=13), lab(BE[0], BE[1], 30, 'HIRED', '@TOBIAS_RS123', size=13)])
fx(S(3, 6), 'impact'); fx(S(3, 6) + 0.05, 'chime')

# --- take 4: WHERE THE GOBLINS BURNED OUR HOMES... / WE BUILD A BAR! / NO. / TWO BARS!
cut(start[4] - 0.06, cam(-150, 700, 1.0, 1.1, x1=-380, y1=860), night=0.12, set=dict(PRE, built5=1600, nightTint=WARM))
fx(start[4] - 0.06, 'whoosh')
bw_end = S(4, 2) - 0.02
cut(S(4, 1) - 0.06, cam(BW[0], BW[1] + 30, 2.1, 2.35, punch=bw_end - (S(4, 1) - 0.06)), night=0.1, shakes=[[bw_end - (S(4, 1) - 0.06), 6]],
    set=dict(PRE, built5=1600, nightTint=WARM, bar_west=g(0, S(4, 1) - 0.06, bw_end, 0.02, 1)), crowds=[builders(*BW)],
    fx=[{'type': 'dust', 't0': 0.0, 'dur': 1.4, 'x0': BW[0], 'y0': BW[1] + 30, 'r': 80, 'seed': 3}], labels=[lab(BW[0], BW[1] - 37, 74, 'THE BAR', '@WALCZAKCOLIN', t0=round(bw_end - S(4, 1) + 0.1, 2))])
fx(S(4, 1), 'hammer'); fx(S(4, 1) + 0.4, 'stone'); fx(bw_end, 'impact'); fx(bw_end + 0.05, 'chime'); flashes.append([round(bw_end, 2), 0.35])
cut(S(4, 2) - 0.06, cam(BE[0], BE[1] + 30, 2.2, 2.25), night=0.1, set=dict(PRE, built5=1600, bar_west=1, nightTint=WARM))
fx(S(4, 2) - 0.06, 'tick')
be_end = S(4, 3) + 0.55
cut(S(4, 3) - 0.06, cam(BE[0], BE[1] + 30, 2.3, 0.55, x1=0, y1=890), night=0.1, shakes=[[be_end - (S(4, 3) - 0.06), 7]],
    set=dict(PRE, built5=1600, bar_west=1, nightTint=WARM, bar_east=g(0, S(4, 3) - 0.06, be_end, 0.02, 1)), crowds=[builders(*BE)],
    fx=[{'type': 'dust', 't0': 0.0, 'dur': 1.0, 'x0': BE[0], 'y0': BE[1] + 30, 'r': 80, 'seed': 4}, {'type': 'sparkle', 't0': round(be_end - S(4, 3) + 0.06, 2), 'dur': 0.6, 'x0': BE[0], 'y0': BE[1], 'r': 70, 'h': 50, 'n': 22}],
    labels=[lab(BE[0], BE[1] - 37, 74, 'THE BAR', '@TOBIAS_RS123', t0=round(be_end - S(4, 3) + 0.1, 2)), lab(BW[0], BW[1] - 37, 74, 'THE BAR', '@WALCZAKCOLIN', t0=round(be_end - S(4, 3) + 0.4, 2))])
fx(S(4, 3) - 0.06, 'whoosh'); fx(S(4, 3) + 0.1, 'stone'); fx(be_end, 'boom'); fx(be_end + 0.05, 'chime'); fx(be_end + 0.2, 'crowd'); flashes.append([round(be_end, 2), 0.5])

# --- take 5: THEN... NO MORE WOOD. / THE FOUNDER'S HOUSE? STONE! / TEDDY'S FORGE? STONE! / BENCE'S KITCHEN! / PINTO'S CAMP! / STONE, STONE, STONE!
U = dict(UP, nightTint=WARM)
hit = S(5, 3)
cut(start[5] - 0.06, cam(0, 12, 1.9, 2.3, punch=hit - (start[5] - 0.06)), night=0.1, shakes=[[hit - (start[5] - 0.06), 5]],
    set=dict(U, founderStone=g(0, S(5, 2), hit, 0, 1)), labels=[lab(0, -10, 62, "THE FOUNDER'S HOUSE", t0=round(S(5, 2) - start[5], 2))])
fx(start[5] - 0.06, 'whoosh'); fx(S(5, 2), 'stone'); fx(hit, 'impact'); fx(hit + 0.02, 'chime'); flashes.append([round(hit, 2), 0.35])
hit = S(5, 5)
cut(S(5, 4) - 0.06, cam(150, 195, 2.4, 2.6, punch=hit - (S(5, 4) - 0.06)), night=0.12, shakes=[[hit - (S(5, 4) - 0.06), 5]],
    set=dict(U, founderStone=1, forgeStone=g(0, S(5, 4), hit, 0, 1)), labels=[lab(150, 160, 78, 'THE FORGE', '@TEDDY_LTR', t0=0.05)])
fx(S(5, 4), 'stone'); fx(hit, 'impact'); fx(hit + 0.02, 'chime'); flashes.append([round(hit, 2), 0.35])
cut(S(5, 6) - 0.06, cam(-125, 222, 2.4, 2.65, punch=E(5, 6) - (S(5, 6) - 0.06)), night=0.14, shakes=[[E(5, 6) - (S(5, 6) - 0.06), 4]],
    set=dict(U, founderStone=1, forgeStone=1, kitchenStone=g(0, S(5, 6) - 0.06, E(5, 6), 0, 1)), labels=[lab(-125, 182, 62, 'THE KITCHEN', '@FEKETE._.BENCE', t0=0.05)])
fx(S(5, 6), 'stone'); fx(E(5, 6), 'impact')
cut(S(5, 7) - 0.06, cam(-300, 92, 1.65, 1.9, punch=E(5, 7) - (S(5, 7) - 0.06)), night=0.16, shakes=[[E(5, 7) - (S(5, 7) - 0.06), 4]],
    set=dict(U, founderStone=1, forgeStone=1, kitchenStone=1, campStone=g(0, S(5, 7) - 0.06, E(5, 7), 0, 1)), labels=[lab(-300, 22, 50, 'THE TRAINING CAMP', '@PINTO__913', t0=0.05)])
fx(S(5, 7), 'stone'); fx(E(5, 7), 'impact')
s8, e8 = S(5, 8) - 0.04, (start[6] - 0.06)
for j, (x, y, z) in enumerate([(0, 10, 2.6), (150, 190, 3.0), (-125, 215, 3.0)]):
    a0 = s8 + j * (e8 - s8) / 3
    cut(a0, cam(x, y, z, z * 0.92, punch=0.0), night=0.16 + 0.02 * j, shakes=[[0, 6]], set=dict(ALL, nightTint=WARM))
    fx(a0, 'impact'); fx(a0 + 0.02, 'stone'); flashes.append([round(a0, 2), 0.3])

# --- take 6: AND AT SUNSET... / JIMMY'S WALL. / THE WALL THAT SAVED US. / MADE OF WOOD.
cut(start[6] - 0.06, cam(BE[0] - 10, BE[1] + 70, 1.85, 2.05, x1=BE[0] - 4, y1=BE[1] + 62), night=0.32, set=dict(ALL, nightTint=GOLD, windows=1),
    crowds=[{'kind': 'villager', 'shape': 'column', 'n': 30, 'width': 2, 'spacing': 8, 'path': [[300, 1040], [400, 1000], [BE[0], 990], [BE[0], BE[1] + 42]], 'moving': True,
             'keys': [[0, {'p': 0.45}], [2.0, {'p': 0.85}, 'linear']]}])
fx(start[6] - 0.06, 'whoosh'); fx(start[6], 'crowd')
cut(S(6, 1) - 0.06, cam(0, -1175, 1.2, 1.35), night=0.36, set=dict(ALL, nightTint=GOLD), labels=[lab(0, -1248, 120, "JIMMY'S WALL", '@JIMMY_LTR', t0=0.05, size=15)])
fx(S(6, 1) - 0.06, 'whoosh')
cut(S(6, 2) - 0.06, cam(-700, -820, 0.6, 0.66, x1=-640, y1=-860), night=0.38, set=dict(ALL, nightTint=GOLD))
cut(S(6, 3) - 0.06, cam(-880, -880, 2.4, 2.9), night=0.4, set=dict(ALL, nightTint=GOLD))
fx(S(6, 3) - 0.6, 'riser')

# --- take 7 (SPECTACLE): NOT ANYMORE! / GATE AFTER GATE! / TOWER AFTER TOWER! / ALL THE WAY AROUND!  + the meeting at the south gate
SP = dict(ALL, nightTint=GOLD)
t7 = start[7] - 0.06
cut(t7, cam(0, -1192, 1.3, 1.6, punch=0.06), night=0.38, spectacle=True, shake=9, set=dict(SP, wallStone=g(0, S(7, 0), S(7, 1) - 0.06, 0.0, 0.14)))
fx(S(7, 0), 'boom'); fx(S(7, 0) + 0.02, 'impact'); fx(S(7, 0) + 0.05, 'stone'); flashes.append(round(S(7, 0), 2))
ga = -3 * math.pi / 4
cut(S(7, 1) - 0.06, cam(math.cos(ga) * (R - 60), math.sin(ga) * (R - 60), 1.3, 1.5, punch=0.06), night=0.4, shakes=[[0.06, 6]],
    set=dict(SP, wallStone=g(0, S(7, 1) - 0.06, S(7, 2) - 0.06, 0.2, 0.34)))
fx(S(7, 1), 'stone'); fx(S(7, 1), 'impact')
towers = sorted(C5['wall']['towers'], key=lambda tw: abs(abs(((tw[0] + math.pi) % (2 * math.pi)) - math.pi) - 0.92 * math.pi))
ta = towers[0][0]
cut(S(7, 2) - 0.06, cam(math.cos(ta) * (R - 40), math.sin(ta) * (R - 40), 2.0, 2.3, punch=0.06), night=0.42, shakes=[[0.06, 6]],
    set=dict(SP, wallStone=g(0, S(7, 2) - 0.06, S(7, 3) - 0.06, 0.5, 0.64)))
fx(S(7, 2), 'stone'); fx(S(7, 2), 'impact')
meet = TE(7) + 0.75
cut(S(7, 3) - 0.06, cam(0, -40, 0.21, 0.25), night=0.44, shakes=[[0, 3]], set=dict(SP, wallStone=g(0, S(7, 3) - 0.06, TE(7), 0.64, 0.88)))
fx(S(7, 3), 'stone'); fx(TE(7) - 1.6, 'riser')
cut(TE(7) + 0.02, cam(0, 1185, 1.3, 1.45, punch=meet - TE(7) - 0.02), night=0.48, shakes=[[meet - TE(7) - 0.02, 10]], set=dict(SP, wallStone=g(0, TE(7) + 0.02, meet, 0.88, 1.0)))
fx(meet, 'boom'); fx(meet + 0.02, 'impact'); fx(meet + 0.05, 'chime'); flashes.append(round(meet, 2))

# --- take 8: 16,191 OF US... / BEHIND STONE.
cut(start[8] - 0.06, cam(0, 980, 0.6, 0.7), night=0.5, set=dict(FULL, nightTint=GOLD, windows=0.6))
cut(S(8, 1) - 0.06, cam(-560, 1110, 2.3, 2.6), night=0.55, set=dict(FULL, windows=0.6))

# --- take 9: NIGHT FALLS. / THE BARS OPEN. / COLIN POURS! / TOBIAS POURS! / TO DAY 5!
cut(start[9] - 0.06, cam(0, 300, 0.24, 0.27), night=0.66, set=dict(FULL, windows=0.6))
fx(start[9] - 0.06, 'hush')
cut(S(9, 1) - 0.06, cam(BE[0], BE[1] + 24, 2.2, 2.8, y1=BE[1] + 14), night=0.72, set=dict(FULL, windows=1, cut_east=g(0, S(9, 1), S(9, 2) - 0.1, 0, 1)))
fx(S(9, 1), 'creak'); fx(S(9, 1) + 0.2, 'crowd')
cut(S(9, 2) - 0.06, cam(BW[0] - 18, BW[1] - 12, 4.6, 5.0), night=0.72, drift=1.2, set=dict(FULL, windows=1, cut_west=1), labels=[lab(BW[0] - 20, BW[1] - 24, 24, 'COLIN', '@WALCZAKCOLIN', size=16, t0=0.05)])
fx(S(9, 2), 'pour'); fx(S(9, 2), 'crowd')
cut(S(9, 3) - 0.06, cam(BE[0] + 16, BE[1] - 12, 4.6, 5.0), night=0.72, drift=1.2, set=dict(FULL, windows=1, cut_east=1), labels=[lab(BE[0] + 18, BE[1] - 24, 24, 'TOBIAS', '@TOBIAS_RS123', size=16, t0=0.05)])
fx(S(9, 3), 'pour')
ch = S(9, 4) + 0.05
cut(S(9, 4) - 0.06, cam(BE[0], BE[1] + 10, 3.5, 3.9, punch=0.1), night=0.72, drift=1.2, shakes=[[0.1, 5]], set=dict(FULL, windows=1, cut_east=1, cheers=[round(ch, 2)]))
fx(ch, 'clink'); fx(ch, 'cheers'); fx(ch, 'impact'); fx(ch + 1.0, 'crowd'); flashes.append([round(ch, 2), 0.3])

# --- take 10: EVERYONE'S SINGING... / NOBODY'S WATCHING. / ON THE EAST WALL... / A SHADOW CLIMBS. / OVER THE TOP... / AND IN. / [clue] / 16,191 OF US. / PLUS ONE. / 95 DAYS LEFT.
tws = sorted(tw[0] for tw in C5['wall']['towers'])
near = [a for a in tws if 0.05 < a < 0.6]; A = (near[0] + near[1]) / 2 if len(near) > 1 else 0.3   # between two towers, away from the torches
SPY = lambda u: {'a': round(A, 4), 'u': u, 'eyes': True}
cx, cy = math.cos(A) * R, math.sin(A) * R
cut(start[10] - 0.1, cam(BW[0], BW[1] + 30, 1.25, 1.1), night=0.74, set=dict(FULL, windows=1))
cut(S(10, 1) - 0.06, cam(700, 300, 0.85, 0.9, x1=900, y1=260), night=0.78, set=dict(FULL, windows=0.25))
cut(S(10, 2) - 0.06, cam(cx + 60, cy + 10, 1.5, 1.7), night=0.8, set=dict(FULL, windows=0.25, spy=g(0, S(10, 2), S(10, 3) - 0.06, SPY(0.0), SPY(0.2))))
fx(S(10, 2), 'hush')
cut(S(10, 3) - 0.06, cam(cx + 16, cy + 2, 3.6, 3.9), night=0.78, drift=1, set=dict(FULL, windows=0.25, spy=g(0, S(10, 3) - 0.06, S(10, 4) - 0.06, SPY(0.2), SPY(0.6))))
fx(S(10, 3), 'creak')
cut(S(10, 4) - 0.06, cam(cx + 4, cy - 2, 3.8, 4.0), night=0.78, drift=1, set=dict(FULL, windows=0.25, spy=g(0, S(10, 4) - 0.06, S(10, 5) - 0.06, SPY(0.6), SPY(0.74))))
cut(S(10, 5) - 0.06, cam(math.cos(A) * (R - 30), math.sin(A) * (R - 30), 3.2, 3.0, x1=math.cos(A) * (R - 70), y1=math.sin(A) * (R - 70)), night=0.8, drift=1, set=dict(FULL, windows=0.25, spy=g(0, S(10, 5) - 0.1, E(10, 5) + 0.2, SPY(0.72), SPY(0.96))))
fx(E(10, 5) - 0.1, 'growl_low')
clue0 = E(10, 5) + 0.17
cut(clue0, cam(130, 2190, 3.0, 3.1), night=0.7, drift=1, set=dict(FULL))       # hidden clue, never explained
cut(S(10, 6) - 0.06, cam(0, 150, 0.2, 0.22), night=0.72, set=dict(FULL, windows=0.4))
cut(S(10, 7) - 0.06, cam(cx - 140, cy - 20, 1.8, 2.2, punch=0.06), night=0.82, set=dict(FULL, windows=0.2))
fx(S(10, 7), 'impact'); fx(S(10, 7) + 0.05, 'growl_low')
TICK = S(10, 8) + 0.35
cut(S(10, 8) - 0.06, cam(0, 150, 0.21, 0.24), night=0.72, set=dict(FULL, windows=0.4))
fx(TICK, 'tick')

# --- take 11: SAME RULES! ... DAY 6 STARTS... NOW!  + end card
cut(start[11] - 0.06, cam(0, 150, 0.2, 0.235), night=0.6, noHud=True, set=dict(FULL, windows=0.35))
cards.append({'type': 'rules', 't0': round(S(11, 0) - 0.05, 2), 't1': round(S(11, 5) - 0.06, 2), 'y': 300, 's2': 'MOST-LIKED COMMENT WINS · DAY 6'})
cards.append({'type': 'vote', 't0': round(S(11, 5) - 0.06, 2), 't1': round(VOICE_END + 0.05, 2), 'y': 330})
fx(S(11, 0), 'pop'); fx(S(11, 5), 'impact'); fx(S(11, 9), 'boom'); flashes.append(round(S(11, 9), 2))
cut(S(11, 5) - 0.06, cam(0, -120, 0.26, 0.24), night=0.62, noHud=True, set=dict(FULL, windows=0.35))
cut(S(11, 8) - 0.06, cam(cx - 150, cy - 24, 2.2, 2.5), night=0.84, noHud=True, set=dict(FULL, windows=0.2))
cut(round(VOICE_END + 0.1, 2), cam(0, 150, 0.235, 0.25), night=0.65, noHud=True, set=dict(FULL, windows=0.35))
cards.append({'type': 'endcard', 't0': round(VOICE_END + 0.1, 2), 't1': D + 0.5, 'y': 330, 'text': 'DAY 6', 'pill': 'FOLLOW FOR DAY 6'})
fx(VOICE_END + 0.1, 'impact'); fx(round(D - 0.03, 2), 'cut')
for k in range(1, 12):
    if k not in (1, 7, 11): fx(start[k] - 0.06, 'whoosh')

# ------------------------------------------------------------------ assemble shots: local camera keys, ramps -> local keys
cuts.sort(key=lambda c: c[0])
shots = []
for i, (t0, c, kw) in enumerate(cuts):
    t1 = cuts[i + 1][0] if i + 1 < len(cuts) else D
    d = round(t1 - t0, 3)
    if c['punch'] is None:
        keys = [[0, c['x'], c['y'], c['z0']], [d, c['x1'], c['y1'], c['z1']]]
    else:
        p = max(0.0, min(d - 0.15, c['punch'])); u = p / d if d else 0
        xp, yp, zp = c['x'] + (c['x1'] - c['x']) * u, c['y'] + (c['y1'] - c['y']) * u, c['z0'] + (c['z1'] - c['z0']) * u
        keys = [[0, c['x'], c['y'], c['z0']]] + ([[round(p, 3), xp, yp, zp, 'linear']] if p > 0.02 else []) + [[round(p + 0.14, 3), xp, yp, zp * 1.12, 'out'], [d, c['x1'], c['y1'], c['z1'] * 1.12]]
    s = {'t0': t0, 't1': round(t1, 3), 'cam': keys}
    st = dict(kw.pop('set', {}))
    for k_, v in list(st.items()):
        if isinstance(v, tuple) and v[0] == 'ramp':
            _, _, a0, a1, v0, v1, e = v
            l0, l1 = round(max(0, a0 - t0), 3), round(max(0.01, a1 - t0), 3)
            st[k_] = [[l0, v0], [l1, v1, e]]
    s['set'] = st; s.update(kw); shots.append(s)

ep = {
    'name': 'Infinite Wood · Day 5 · Two bars, a wall of stone, and a shadow', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.5,
    'data': {'close': '../data/c5.json', 'day5': '../data/day5.json'},
    'set': dict(FULL),
    'title': {'t0': 0.0, 'out': round(S(1, 1) - 0.1, 2), 'text': 'DAY 5', 'y': 300},
    'hud': {'from': round(S(1, 1) - 0.06, 2), 'to': round(start[11] - 0.06, 2), 'day': 5,
            'clock': [[S(1, 1), '5:42 AM'], [start[3], '9:10 AM'], [start[5], '1:05 PM'], [start[6], '6:40 PM'], [start[7], '7:55 PM'], [start[9], '9:30 PM'], [start[10], '11:10 PM'], [start[11], '11:52 PM']],
            'villagers': [[0, 14591], [S(2, 1), 14591], [S(2, 1) + 1.6, 16191]], 'houses': [[0, 14805], [S(2, 1), 14805], [S(2, 1) + 1.6, 16405]],
            'dragon': [[0, 96], [TICK, 96], [TICK + 0.1, 95]], 'dragonPulse': [round(TICK + 0.1, 2)], 'rules': [[0, 5]],
            'deltas': [{'t0': round(S(2, 1) + 0.1, 2), 'text': '+1,600', 'color': '#ffd43b'}, {'t0': round(S(10, 7) + 0.05, 2), 'text': '+1 ?', 'color': '#ef5a4a'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': sorted(flashes, key=lambda f: f[0] if isinstance(f, list) else f), 'fadeOut': 0.2,
    'audio': {'music': {'bpm': 102, 'key': 'D', 'sections': [[0, 'hook'], [round(start[2] - 0.06, 2), 'rise'], [round(t7, 2), 'battle'], [round(meet + 0.4, 2), 'end'],
                                                              [round(start[9] - 0.06, 2), 'tavern'], [round(start[10] + PH[10]['phrases'][1][0], 2), 'silence'], [round(start[11] - 0.06, 2), 'end']]},
              'sfx': sorted(sfx), 'voice': [[f'voice/tight-{k:02d}.wav', start[k]] for k in range(1, 12)]},
}
json.dump(ep, open(os.path.join(EP, 'episode.json'), 'w'), indent=1)
print('duration', D, '· voice ends', round(VOICE_END, 2), '· shots', len(shots), '· spectacle at', round(t7, 2), f'({100 * t7 / D:.0f}%)', '· comment card at', cards[[c['type'] for c in cards].index('comment')]['t0'])
for k in range(1, 12): print(f'take {k:2d} @ {start[k]:6.2f}')
