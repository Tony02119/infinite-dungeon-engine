import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = json.load(open(os.path.join(ROOT, 'episodes', 'day18', 'episode.json')))
data = dict(e['data'], close='../data/c19.json', day19='../data/day19.json')
ST = dict(e['set'], built18=200, built19=50, guild19=1, gold19=1)
shots = []
def shot(x, y, z, night=0, crowds=None, **st):
    t0 = len(shots); shots.append({'t0': t0, 't1': t0 + 1, 'cam': [[0, x, y, z], [1, x, y, z]], 'set': st, 'night': night, 'noHud': True, 'crowds': crowds or []})
def pts(kind, P, **kw): c = {'kind': kind, 'shape': 'points', 'pts': P, 'n': len(P)}; c.update(kw); return c
G = (-210, 905)
shot(G[0], G[1] - 30, 1.6, crowds=[pts('merchant', [[G[0] - 10, G[1] + 2]], hero=1, face=1), pts('merchant', [[G[0] + 14, G[1] + 2]], hero=2, face=-1), pts('merchant', [[G[0] + 30, G[1] + 2]], hero=3, face=-1)])
shot(G[0], G[1] - 10, 4.5, map19=1, crowds=[pts('merchant', [[G[0] - 10, G[1] + 2]], hero=1, face=1, hand=1), pts('merchant', [[G[0] + 14, G[1] + 2]], hero=2, face=-1), pts('merchant', [[G[0] + 30, G[1] + 2]], hero=3, face=-1)])
shot(0, -60, 2.2, founder19=1, town19=1)
shot(0, -1240, 1.2, wall19=1, town19=1)
shot(0, 300, 0.3, wall19=0.5, town19=0.5)
shot(400, 500, 0.6, night=0.4, wall19=1, town19=1, founder19=1, nightTint=[1.0, 0.8, 0.62])
shot(G[0], G[1] - 30, 1.2, coinrain19=1)
ep = {'name': 't19', 'duration': len(shots), 'fps': 30, 'night': 0, 'vignette': 0.3, 'data': data, 'set': ST, 'shots': shots, 'captions': [], 'cards': [], 'flashes': [], 'audio': {'sfx': [], 'voice': []}, 'hud': {'from': 999, 'to': 1000, 'day': 19}}
os.makedirs(os.path.join(ROOT, 'episodes', 'day19'), exist_ok=True); json.dump(ep, open(os.path.join(ROOT, 'episodes', 'day19', 'test.json'), 'w')); print('ok')
