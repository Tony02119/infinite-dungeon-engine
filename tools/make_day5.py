"""Writes episodes/day5/episode.json (Infinite Wood · Day 5 · 'Two bars and a wall of stone').
Numbers: 17,000 subscribers (+1,600), villagers 14,591 -> 16,191, houses 14,805 -> 16,405, no deaths, Dragon King 96 -> 95, 5 rules.
Top comment: "Can we make a bar and I am the bartender" (242 likes) -- @walczakcolin & @tobias_rs123.
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BW = (-470, 905); BE = (480, 885)                     # bar centres (w 118, d 74)
DAWN = [0.95, 0.70, 0.62]; GOLD = [1.0, 0.72, 0.50]; NIGHT = [0.30, 0.33, 0.50]
GOLDT = [1.0, 0.72, 0.50]
PRE = {'bar_west': 0, 'bar_east': 0, 'built5': 0, 'wallStone': 0, 'founderStone': 0, 'forgeStone': 0, 'kitchenStone': 0, 'campStone': 0}

shots, caps, cards, sfx, flashes = [], [], [], [], []
t = 0.0


def shot(d, cam, **kw):
    global t
    s = {'t0': round(t, 2), 't1': round(t + d, 2), 'cam': cam}; s.update(kw); shots.append(s); t0 = t; t += d; return t0


def cap(t0, t1, text): caps.append({'t0': round(t0, 2), 't1': round(t1, 2), 'text': text})
def fx(t0, name): sfx.append([round(t0, 2), name])
def lab(x, y, h, text, sub=None, t0=0.3, size=14, t1=None):
    L = {'x': x, 'y': y, 'h': h, 'text': text, 'size': size, 't0': t0}
    if sub: L['sub'] = sub
    if t1: L['t1'] = t1
    return L


def builders(bx, by):
    return {'kind': 'villager', 'shape': 'points', 'n': 7, 'pts': [[bx + dx, by + 37 + 14 + (k % 2) * 6] for k, dx in enumerate([-52, -34, -16, 4, 22, 40, 56])]}


UP = dict(PRE, built5=1600, bar_west=1, bar_east=1, clouds=0.5)
ALL = dict(UP, founderStone=1, forgeStone=1, kitchenStone=1, campStone=1)


def cam(x, y, z0, z1, d, punch=None, x1=None, y1=None):
    """slow push from z0 to z1; optional zoom punch (+12 %) at local time punch"""
    x1 = x if x1 is None else x1; y1 = y if y1 is None else y1
    if punch is None:
        return [[0, x, y, z0], [d, x1, y1, z1]]
    u = punch / d; zp = z0 + (z1 - z0) * u; xp = x + (x1 - x) * u; yp = y + (y1 - y) * u
    return [[0, x, y, z0], [punch, xp, yp, zp, 'linear'], [punch + 0.14, xp, yp, zp * 1.12, 'out'], [d, x1, y1, z1 * 1.12]]


# 1 · HOOK A: inside the bar, mugs up -- "YOU ASKED FOR A BAR."
a = shot(1.1, cam(BW[0], BW[1] + 4, 4.3, 3.7, 1.1), night=0.72, drift=1, shake=4, set=dict(ALL, cut_west=1, cheers=[0.05], windows=1))
cap(0.12, 1.1, 'YOU ASKED\nFOR *A BAR*.'); fx(0, 'impact'); fx(0, 'cheers'); fx(0.05, 'clink'); flashes.append([0.0, 0.5])
# 2 · HOOK B: smash cut, the main gate turns to stone -- "WE GOT CARRIED AWAY."
a = shot(1.3, cam(0, -1192, 1.25, 1.6, 1.3, punch=0.15), night=0.38, shake=7, set=dict(ALL, nightTint=GOLDT, wallStone=[[0, 0.0], [1.3, 0.12, 'linear']]))
cap(a + 0.1, a + 1.3, 'WE GOT\n*CARRIED AWAY*.'); fx(a, 'boom'); fx(a + 0.05, 'stone'); flashes.append([a, 0.8])
# 3 · wide at dawn
a = shot(2.4, cam(0, -60, 0.16, 0.2, 2.4), wide=True, night=0.3, set=dict(PRE, nightTint=DAWN, clouds=0.9),
         fx=[{'type': 'birds', 't0': 0.0, 'dur': 2.4, 'x0': -900, 'y0': 600, 'x1': 200, 'y1': -400, 'h': 260, 'n': 9, 's': 4}])
cap(a + 0.1, a + 2.4, '*17,000*\nOF US.'); fx(a, 'whoosh'); fx(a + 0.05, 'impact')
# 4 · the new ring rises (1,600 houses)
a = shot(3.4, cam(1990, 120, 0.95, 1.1, 3.4), night=0.06, set=dict(PRE, built5=[[0.1, 0], [3.2, 1600]], clouds=0.7))
cards.append({'type': 'stats', 't0': a + 0.15, 't1': a + 3.4, 'y': 300, 'count': 1600, 'line1': '16,191 VILLAGERS', 'line2': '16,405 HOUSES', 'pill': 'A NEW RING OF HOMES', 'roll': 1.2})
fx(a, 'whoosh'); fx(a + 0.15, 'pop'); fx(a + 0.4, 'pops'); fx(a + 1.6, 'pops'); fx(a + 3.0, 'chime')
# 5 · close: the last row pops up house by house
a = shot(1.8, cam(2068, 60, 2.5, 2.8, 1.8), night=0.06, set=dict(PRE, built5=[[0, 1336], [1.7, 1372, 'linear']], clouds=0.5))
cap(a + 0.1, a + 1.8, 'A *NEW RING*.'); fx(a, 'whoosh'); fx(a + 0.05, 'pops')
# 6 · the top comment, over the empty south (burned on Day 2, cleared on Day 4)
a = shot(3.6, cam(0, 850, 0.52, 0.6, 3.6, y1=880), night=0.05, set=dict(PRE, built5=1600, clouds=0.7))
cards.append({'type': 'comment', 't0': a + 0.15, 't1': a + 3.6, 'y': 330, 'user': 'walczakcolin & @tobias_rs123', 'likes': 242,
              'text': 'Can we make a bar and I am the bartender', 'typing': 1.0})
cap(a + 0.1, a + 1.5, 'YOU VOTED.'); cap(a + 1.9, a + 3.6, "COLIN & TOBIAS'S\n*IDEA*."); fx(a, 'whoosh'); fx(a + 0.15, 'pop')
# 7-8 · the two bars slam up (roof lands with a hit)
for i, (B, idx, txt, by) in enumerate([(BW, 'west', 'BAR *#1*.', '@WALCZAKCOLIN'), (BE, 'east', 'AND *#2*!', '@TOBIAS_RS123')]):
    other = {'bar_west': 1} if idx == 'east' else {}
    a = shot(2.8, cam(B[0], B[1] + 30, 2.1, 2.35, 2.8, punch=1.75), night=0.05 + 0.01 * i,
             set=dict(PRE, built5=1600, clouds=0.5, **other, **{'bar_' + idx: [[0, 0.02], [1.75, 0.86, 'linear'], [2.1, 1]]}), crowds=[builders(*B)],
             shakes=[[1.75, 6]],
             fx=[{'type': 'dust', 't0': 0.05, 'dur': 1.8, 'x0': B[0], 'y0': B[1] + 30, 'r': 70, 'seed': 3 + i}, {'type': 'dust', 't0': 1.7, 'dur': 0.9, 'x0': B[0], 'y0': B[1] + 20, 'r': 90, 'seed': 9 + i},
                 {'type': 'sparkle', 't0': 2.05, 'dur': 0.6, 'x0': B[0], 'y0': B[1], 'r': 70, 'h': 50, 'n': 22}],
             labels=[lab(B[0], B[1] - 37, 74, 'THE BARTENDER', by, t0=2.0)])
    cap(a + 0.1, a + 2.8, txt); fx(a, 'whoosh'); fx(a + 0.15, 'hammer'); fx(a + 0.7, 'stone'); fx(a + 1.2, 'hammer'); fx(a + 1.75, 'impact'); fx(a + 2.05, 'chime'); fx(a + 2.2, 'creak')
    flashes.append([round(a + 1.75, 2), 0.35])
# 9 · both bars from above, villagers already walking to them
walkW = [[-200, 640], [-300, 860], [-390, 995], [-470, 995], [BW[0], BW[1] + 40]]
walkE = [[200, 620], [330, 800], [400, 975], [480, 975], [BE[0], BE[1] + 40]]
a = shot(3.0, cam(0, 880, 0.5, 0.6, 3.0, y1=890), night=0.1, set=dict(UP, nightTint=[1.0, 0.88, 0.74], clouds=0.6),
         crowds=[{'kind': 'villager', 'shape': 'column', 'n': 46, 'width': 2, 'spacing': 9, 'path': walkW, 'moving': True, 'keys': [[0, {'p': 0.25}], [3.0, {'p': 1.0}, 'linear']]},
                 {'kind': 'villager', 'shape': 'column', 'n': 46, 'width': 2, 'spacing': 9, 'path': walkE, 'moving': True, 'keys': [[0, {'p': 0.2}], [3.0, {'p': 0.95}, 'linear']]}])
cap(a + 0.1, a + 3.0, 'THE SOUTH\n*LIVES AGAIN*.'); fx(a, 'whoosh'); fx(a + 0.2, 'march'); fx(a + 1.2, 'crowd')
# 10-13 · stone upgrades, fast, each one lands with a hit
ups = [("THE FOUNDER'S HOUSE", None, 0, 12, 2.05, 2.3, 0, -10, 62, 'founderStone', 2.4),
       ('THE FORGE', '@TEDDY_LTR', 150, 195, 2.45, 2.7, 150, 160, 78, 'forgeStone', 1.9),
       ('THE KITCHEN', '@FEKETE._.BENCE', -125, 222, 2.45, 2.7, -125, 182, 62, 'kitchenStone', 1.9),
       ('THE TRAINING CAMP', '@PINTO__913', -300, 92, 1.7, 1.9, -300, 22, 50, 'campStone', 2.2)]
done = {}
for i, (name, by, cx, cy, z0, z1, lx, ly, lh, key, d) in enumerate(ups):
    end = d - 0.55
    a = shot(d, cam(cx, cy, z0, z1, d, punch=end), night=0.1 + 0.02 * i, shakes=[[end, 4]],
             set=dict(UP, **done, **{key: [[0.05, 0], [end, 1, 'linear']]}, nightTint=[1.0, 0.86 - 0.04 * i, 0.70 - 0.04 * i]),
             fx=[{'type': 'sparkle', 't0': end, 'dur': 0.55, 'x0': cx, 'y0': cy - 14, 'r': 60, 'h': 40, 'n': 18}],
             labels=[lab(lx, ly, lh, name, by, t0=end)])
    if i == 0: cap(a + 0.1, a + d, 'THEN WE BUILT\nIN *STONE*.')
    fx(a, 'whoosh'); fx(a + 0.08, 'stone'); fx(a + end, 'impact'); fx(a + end + 0.02, 'chime'); flashes.append([round(a + end, 2), 0.3])
    done[key] = 1
# 14 · sunset: a line at the door of bar #2
a = shot(3.2, cam(BE[0] - 10, BE[1] + 70, 1.85, 2.1, 3.2, x1=BE[0] - 4, y1=BE[1] + 62), night=0.32, set=dict(ALL, nightTint=GOLD, windows=1),
         crowds=[{'kind': 'villager', 'shape': 'column', 'n': 30, 'width': 2, 'spacing': 8, 'path': [[300, 1040], [400, 1000], [BE[0], 990], [BE[0], BE[1] + 42]], 'moving': True,
                  'keys': [[0, {'p': 0.45}], [3.2, {'p': 1.0}, 'linear']]}])
cap(a + 0.1, a + 3.2, 'AT SUNSET...'); fx(a, 'whoosh'); fx(a + 0.3, 'crowd')
# 15 · the wooden wall, one last time; a riser into the spectacle
a = shot(3.2, cam(0, -1175, 1.2, 1.42, 3.2, y1=-1188), night=0.36, set=dict(ALL, nightTint=GOLD),
         labels=[lab(0, -1248, 120, 'THE GREAT WALL', '@JIMMY_LTR', t0=0.4)])
cap(a + 1.0, a + 3.2, 'AND THE\n*WALL*...'); fx(a, 'whoosh'); fx(a + 1.2, 'riser')
# 16-18 · SPECTACLE: the Great Wall turns to stone, from the main gate around both sides to the south gate
SP = dict(ALL, nightTint=GOLD)
a = shot(2.2, cam(0, -1190, 1.4, 1.62, 2.2, punch=0.0), night=0.38, spectacle=True, shake=8, set=dict(SP, wallStone=[[0, 0], [2.2, 0.17, 'linear']]))
flashes.append(a); cap(a + 0.05, a + 2.2, '*STONE*!'); fx(a, 'boom'); fx(a + 0.02, 'impact'); fx(a + 0.05, 'stone'); fx(a + 1.1, 'stone'); fx(a + 1.6, 'chime')
a = shot(2.6, cam(0, -40, 0.21, 0.25, 2.6), night=0.42, set=dict(SP, wallStone=[[0, 0.17], [2.6, 0.86, 'linear']]), shakes=[[0, 3]])
cap(a + 0.1, a + 2.6, 'ALL THE WAY\n*AROUND*.'); fx(a, 'whoosh'); fx(a + 0.1, 'stone'); fx(a + 1.2, 'stone'); fx(a + 2.0, 'riser')
a = shot(2.2, cam(0, 1185, 1.3, 1.45, 2.2, punch=1.3), night=0.48, shakes=[[1.3, 9]], set=dict(SP, wallStone=[[0, 0.86], [1.3, 1.0, 'linear']]))
flashes.append(round(a + 1.3, 2)); cap(a + 0.1, a + 2.2, '*16,191* OF US.\n*SAFE*.'); fx(a + 1.3, 'boom'); fx(a + 1.32, 'impact'); fx(a + 1.35, 'chime')
# 19 · near-silence: night on the stone wall, the Dragon King counter ticks
a = shot(3.0, cam(-480, 1050, 1.1, 1.2, 3.0, x1=-460, y1=1035), night=0.62, set=dict(ALL, windows=0.4), drift=3)
cap(a + 0.5, a + 2.6, 'NIGHT FELL.'); fx(a, 'hush'); fx(a + 1.6, 'tick')
TICK = a + 1.6
# 20-22 · inside the bars
a = shot(2.8, cam(BE[0], BE[1] + 24, 2.2, 2.85, 2.8, y1=BE[1] + 14), night=0.72, set=dict(ALL, windows=1, cut_east=[[0.4, 0], [1.9, 1]]))
cap(a + 0.1, a + 2.0, 'THE BARS\nARE *OPEN*.'); fx(a + 0.3, 'creak'); fx(a + 0.5, 'crowd'); fx(a + 1.9, 'cheers')
a = shot(2.6, cam(BW[0] - 18, BW[1] - 12, 4.5, 4.95, 2.6, x1=BW[0] - 16, y1=BW[1] - 11), night=0.72, drift=1.5, set=dict(ALL, windows=1, cut_west=1),
         labels=[lab(BW[0] - 20, BW[1] - 24, 24, 'THE BARTENDER', '@WALCZAKCOLIN', t0=0.3, size=15)])
cap(a + 0.9, a + 2.6, 'AS PROMISED.'); fx(a, 'crowd'); fx(a + 0.7, 'pour'); fx(a + 1.9, 'crowd')
a = shot(3.4, cam(BE[0], BE[1] + 10, 3.6, 3.95, 3.4, punch=1.4, y1=BE[1] + 8), night=0.72, drift=1.5, shakes=[[1.4, 4]], set=dict(ALL, windows=1, cut_east=1, cheers=[t + 1.4]),
         labels=[lab(BE[0] + 18, BE[1] - 24, 24, 'THE BARTENDER', '@TOBIAS_RS123', t0=0.15, t1=1.3, size=15)])
cap(a + 1.3, a + 3.4, 'TO *DAY 5*!'); fx(a, 'crowd'); fx(a + 1.4, 'clink'); fx(a + 1.42, 'cheers'); fx(a + 1.42, 'impact'); fx(a + 2.4, 'crowd'); flashes.append([round(a + 1.4, 2), 0.25])
# 23 · the hidden clue (~0.6 s, never explained): a second giant print, closer
a = shot(0.6, cam(130, 2190, 3.0, 3.1, 0.6), night=0.7, drift=1, set=dict(ALL))
fx(a + 0.02, 'growl_low')
# 24 · end: vote, same rules
a = shot(5.2, cam(0, 150, 0.2, 0.235, 5.2), night=0.6, set=dict(ALL, windows=0.35))
cards.append({'type': 'vote', 't0': a + 0.15, 't1': a + 3.2, 'y': 330})
cards.append({'type': 'rules', 't0': a + 3.2, 't1': a + 5.2, 'y': 300, 's2': 'MOST-LIKED COMMENT WINS · DAY 6'})
cap(a + 3.9, a + 5.2, 'DAY 6\nSTARTS...'); fx(a + 0.15, 'impact'); fx(a + 3.2, 'pop'); fx(round(a + 5.17, 2), 'cut')
D = round(t, 2)
SPEC = [s['t0'] for s in shots if s.get('spectacle')][0]
ep = {
    'name': 'Infinite Wood · Day 5 · Two bars and a wall of stone', 'duration': D, 'fps': 30, 'night': 0, 'vignette': 0.5,
    'data': {'close': '../data/c5.json', 'day5': '../data/day5.json'},
    'set': dict(ALL),
    'title': {'t0': 0.0, 'out': 0.95, 'text': 'DAY 5', 'y': 300},
    'hud': {'from': 2.4, 'to': round(D - 1.8, 2), 'day': 5,
            'clock': [[2.4, '6:05 AM'], [22.8, '2:10 PM'], [SPEC, '7:50 PM'], [TICK + 1.4, '10:15 PM'], [D, '11:48 PM']],
            'villagers': [[0, 14591], [4.95, 14591], [8.2, 16191]], 'houses': [[0, 14805], [4.95, 14805], [8.2, 16405]],
            'dragon': [[0, 96], [TICK, 96], [TICK + 0.1, 95]], 'dragonPulse': [round(TICK + 0.1, 2)], 'rules': [[0, 5]],
            'deltas': [{'t0': 5.0, 'text': '+1,600', 'color': '#ffd43b'}]},
    'shots': shots, 'captions': caps, 'cards': cards, 'flashes': flashes, 'fadeOut': 0.25,
    'audio': {'music': {'bpm': 102, 'key': 'D', 'sections': [[0, 'hook'], [2.4, 'rise'], [SPEC, 'battle'], [round(TICK - 1.6, 2), 'silence'], [round(TICK + 1.4, 2), 'tavern'], [round(D - 5.8, 2), 'end']]},
              'sfx': sorted(sfx), 'voice': []},
}
os.makedirs(os.path.join(ROOT, 'episodes', 'day5'), exist_ok=True)
json.dump(ep, open(os.path.join(ROOT, 'episodes', 'day5', 'episode.json'), 'w'), indent=1)
print('duration', D, 'spectacle %', round(100 * SPEC / D), 'shots', len(shots), '· spectacle at', [s['t0'] for s in shots if s.get('spectacle')], '· tick', TICK)
print(' '.join(f"{s['t0']}" for s in shots))
