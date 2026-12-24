import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = json.load(open(os.path.join(ROOT, 'episodes', 'day17', 'episode.json')))
D18 = json.load(open(os.path.join(ROOT, 'data', 'day18.json'))); CX, CY_ = D18['camp']
data = dict(e['data'], close='../data/c18.json', day18='../data/day18.json')
ST = dict(e['set'], built17=120, built18=200, bx16=-10560, by16=-5810)
shots = []
def shot(x, y, z, night=0, crowds=None, **st):
    t0 = len(shots); shots.append({'t0': t0, 't1': t0 + 1, 'cam': [[0, x, y, z], [1, x, y, z]], 'set': st, 'night': night, 'noHud': True, 'crowds': crowds or []})
def pts(kind, P, **kw): c = {'kind': kind, 'shape': 'points', 'pts': P, 'n': len(P)}; c.update(kw); return c
MOON = [0.60, 0.70, 0.98]; VIOLET = [0.74, 0.60, 0.98]
shot(0, 1150, 3.0, night=0.6, nightTint=MOON, crowds=[pts('shade', [[-40 + 14 * k, 1150 + (k % 3) * 8] for k in range(8)], face=1, moving=True), pts('shade', [[-40 + 16 * k, 1175] for k in range(6)], rise=1, face=1)])
shot(0, 1150, 5.0, night=0.6, nightTint=MOON, crowds=[pts('shadowlord', [[0, 1150]], hero=1, face=1), pts('shadowlord', [[-20, 1156], [20, 1156]], hero=2, face=1), pts('shadowlord', [[34, 1146]], hero=3, face=-1)])
shot(CX, CY_ - 100, 0.9, night=0.6, nightTint=VIOLET, beast16=1, sleep16=1, cage18=1, crowds=[pts('delf', [[CX - 60, CY_ + 30], [CX + 40, CY_ + 40]]), pts('shade', [[CX - 100 + 30 * k, CY_ + 110] for k in range(6)], face=1, moving=True)])
shot(CX, CY_ - 150, 0.75, night=0.6, nightTint=VIOLET, beast16=1, sleep16=1, eye16=1)
shot(0, 1150, 3.5, night=0.1, dawn18=1, crowds=[pts('walker', [[-50 + 16 * k, 1150 + (k % 3) * 10] for k in range(8)], face=1), pts('walker', [[10, 1172]], noshadow=1, as_='villager')])
ep = {'name': 't18', 'duration': len(shots), 'fps': 30, 'night': 0, 'vignette': 0.3, 'data': data, 'set': ST, 'shots': shots, 'captions': [], 'cards': [], 'flashes': [], 'audio': {'sfx': [], 'voice': []}, 'hud': {'from': 999, 'to': 1000, 'day': 18}}
os.makedirs(os.path.join(ROOT, 'episodes', 'day18'), exist_ok=True); json.dump(ep, open(os.path.join(ROOT, 'episodes', 'day18', 'test.json'), 'w')); print('ok')
