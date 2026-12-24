"""Test stills for the Day 16 drawings. python3 -I tools/test_day16.py -> episodes/day16/test.json (one shot per second)"""
import json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e15 = json.load(open(os.path.join(ROOT, 'episodes', 'day15', 'test.json')))
D16 = json.load(open(os.path.join(ROOT, 'data', 'day16.json'))); P = D16['places']; Y = D16['yard']
data = dict(e15['data'], close='../data/c16.json', day16='../data/day16.json')
ST = dict(e15['set'], built15=200, built16=80, mine15=1, rotA15=1, rotB15=1, breach15=1, yard16=1)
shots = []
def shot(x, y, z, night=0, crowds=None, **st):
    t0 = len(shots); shots.append({'t0': t0, 't1': t0 + 1, 'cam': [[0, x, y, z], [1, x, y, z]], 'set': st, 'night': night, 'noHud': True, 'crowds': crowds or []})
def pts(kind, P_, **kw): c = {'kind': kind, 'shape': 'points', 'pts': P_, 'n': len(P_)}; c.update(kw); return c
W = P['wolves']; G = P['griffin']; GO = P['golem']; S = P['stag']; E = P['edge']; B = P['beast']
# 0 wolves close: tamer with open hand, alpha bowing, pack sitting / growling
shot(W[0], W[1] - 6, 6.0, crowds=[pts('tamer', [[W[0] - 22, W[1]]], hero=1, hand=1, face=1), pts('wolf', [[W[0] + 6, W[1]]], face=-1, bow=1, k=1.15, tame=1), pts('wolf', [[W[0] + 34, W[1] - 16], [W[0] + 40, W[1] + 14]], face=-1, sit=1), pts('wolf', [[W[0] - 10, W[1] + 26]], face=1, growl=1), pts('wolf', [[W[0] + 20, W[1] + 30]], face=-1, moving=True, tame=1)])
# 1 wolves clearing wide
shot(W[0], W[1] - 40, 1.5, crowds=[pts('wolf', [[W[0] + 30 * math.cos(k), W[1] + 20 * math.sin(k) + k * 6] for k in range(9)], face=-1, howl=1), pts('tamer', [[W[0] - 60, W[1] + 10]], hero=1, hand=1)])
# 2 griffin flying close with rider
shot(G[0], G[1] - 150, 5.0, crowds=[pts('griffin', [[G[0], G[1] + 12]], z=210, rider=1, face=1)])
# 3 mesa wide with perched griffin + flying squad
shot(G[0], G[1] - 90, 1.3, crowds=[pts('griffin', [[G[0] + 40, G[1] + 14]], z=190, perch=1, face=1), pts('griffin', [[G[0] - 150, G[1] + 100], [G[0] + 160, G[1] + 130]], z=110, rider=3, face=1), pts('griffin', [[G[0] - 40, G[1] + 190]], z=60, rider=2, face=-1), pts('tamer', [[G[0] - 200, G[1] + 150]])])
# 4 golem awake close + master, 5 golem half awake, 6 stone circle wide with smash pose
shot(GO[0], GO[1] - 26, 4.2, crowds=[pts('golem', [[GO[0], GO[1]]], face=1, k=1.3), pts('tamer', [[GO[0] + 46, GO[1] + 8]], hero=4, face=-1)], rune16=1)
shot(GO[0], GO[1] - 20, 4.2, crowds=[pts('golem', [[GO[0] - 30, GO[1]]], face=1, k=1.3, wake=0), pts('golem', [[GO[0] + 30, GO[1]]], face=1, k=1.3, wake=0.55)], rune16=0.6)
shot(GO[0], GO[1] - 50, 1.5, crowds=[pts('golem', [[GO[0] - 40, GO[1]]], face=1, k=1.3, smash=1), pts('golem', [[GO[0] + 60, GO[1] + 20]], face=1, k=1.3, smash=1.95), pts('golem', [[GO[0] + 10, GO[1] + 70]], face=-1, k=1.3, moving=True)], rune16=1)
# 7 stag close, 8 glade wide
shot(S[0] + 6, S[1] - 14, 5.0, crowds=[pts('stag', [[S[0], S[1]]], face=1, heal=1), pts('tamer', [[S[0] + 40, S[1] + 6]], face=-1, hand=1)])
shot(S[0], S[1] - 30, 1.5, crowds=[pts('stag', [[S[0] + 40, S[1]]], face=-1, moving=True)])
# 9 yard wide, 10 yard close on the lodge, 11 yard half built
YC = [pts('wolf', [[Y['x'] - 180 + 22 * k, Y['y'] + 30 + (k % 3) * 14] for k in range(7)], face=1, sit=1, tame=1), pts('griffin', [[Y['x'] + 214, Y['y'] - 18]], z=96, perch=1, face=-1), pts('golem', [[Y['x'] + 196, Y['y'] + 96]], face=-1, k=1.3), pts('stag', [[Y['x'] - 150, Y['y'] + 110]], face=1), pts('tamer', [[Y['x'] - 30 + 15 * k, Y['y'] + 80 + (k % 2) * 12] for k in range(6)], hand=0.6)]
shot(Y['x'], Y['y'] - 30, 0.78, crowds=YC)
shot(Y['x'], Y['y'] - 60, 2.2, crowds=YC)
shot(Y['x'], Y['y'] - 30, 0.78, yard16=0.6)
# 12 nests in the ruins, 13 one nest close crushed
N = D16['nests']
shot(-1850, 0, 0.62, crowds=[pts('rat', [[n[0] + 30 * math.cos(k * 2.1), n[1] + 30 + 12 * math.sin(k * 1.3)] for n in N for k in range(6)], face=1)], nests16=2.5)
shot(N[0][0] + 40, N[0][1] - 10, 3.0, crowds=[pts('golem', [[N[0][0] - 44, N[0][1] + 6]], face=1, k=1.3, smash=1.9), pts('wolf', [[N[0][0] + 70, N[0][1] + 20]], face=1, moving=True, tame=1)], nests16=0)
# 14 edge of the Black Forest, wolves growling (night), 15 the beasts eyes, 16 the beasts risen
EW = [pts('wolf', [[E[0] - 60 + 24 * k, E[1] + 30 + (k % 2) * 14] for k in range(6)], face=1, growl=1, tame=1), pts('tamer', [[E[0] - 20, E[1] + 70]], hero=1)]
shot(E[0], E[1] - 10, 3.0, night=0.7, crowds=EW, nightTint=[0.60, 0.70, 0.98], trail16=1)
shot(E[0] - 80, E[1] - 430, 0.72, night=0.8, crowds=EW, nightTint=[0.74, 0.60, 0.98], beast16=0.45, trail16=1, deyes15=1)
shot(E[0] - 80, E[1] - 430, 0.72, night=0.8, crowds=EW, nightTint=[0.74, 0.60, 0.98], beast16=1, trail16=1, deyes15=1)
# 17 trail map
T = D16['trail']
shot(-7400, -2500, 0.075, trail16=0.8)
shot(T[1][0], T[1][1], 1.2, trail16=1, crowds=[pts('wolf', [[T[1][0] + 30 * k, T[1][1] - 14 * k] for k in range(5)], face=-1, moving=True, tame=1)])
ep = {'name': 't16', 'duration': len(shots), 'fps': 30, 'night': 0, 'vignette': 0.3, 'data': data, 'set': ST, 'shots': shots, 'captions': [], 'cards': [], 'flashes': [], 'audio': {'sfx': [], 'voice': []}, 'hud': {'from': 999, 'to': 1000, 'day': 16}}
json.dump(ep, open(os.path.join(ROOT, 'episodes', 'day16', 'test.json'), 'w')); print('shots', len(shots))
