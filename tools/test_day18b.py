import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = json.load(open(os.path.join(ROOT, 'episodes', 'day18', 'test.json')))
CX, CY_ = json.load(open(os.path.join(ROOT, 'data', 'day18.json')))['camp']
shots = []
def shot(x, y, z, night=0, crowds=None, **st):
    t0 = len(shots); shots.append({'t0': t0, 't1': t0 + 1, 'cam': [[0, x, y, z], [1, x, y, z]], 'set': st, 'night': night, 'noHud': True, 'crowds': crowds or []})
def pts(kind, P, **kw): c = {'kind': kind, 'shape': 'points', 'pts': P, 'n': len(P)}; c.update(kw); return c
MOON = [0.60, 0.70, 0.98]; VIOLET = [0.74, 0.60, 0.98]
shot(0, 1150, 7, night=0.5, nightTint=MOON, crowds=[pts('shadowlord', [[0, 1155]], hero=1, face=1), pts('shadowlord', [[-24, 1150], [24, 1150]], hero=2, face=1), pts('shadowlord', [[44, 1160]], hero=3, face=-1)])
shot(0, 1150, 7, night=0.5, nightTint=MOON, crowds=[pts('shade', [[-30 + 15 * k, 1150 + (k % 2) * 6] for k in range(5)], rise=1, face=1), pts('shade', [[-30 + 15 * k, 1170] for k in range(5)], face=1, moving=True)])
shot(CX, CY_ + 120, 11, night=0.5, nightTint=VIOLET, crowds=[pts('darkelf', [[CX - 30, CY_ + 130]], face=1), pts('darkelf', [[CX, CY_ + 130]], face=1, moving=True), pts('darkelf', [[CX + 30, CY_ + 130]], face=1, look=1)])
shot(CX, CY_ - 250, 0.75, night=0.6, nightTint=VIOLET, beast16=1, sleep16=1, eye16=1, cage18=1)
shot(0, 1150, 6, night=0.1, dawn18=1, crowds=[pts('folk', [[-36 + 14 * k, 1150 + (k % 3) * 10] for k in range(6)], face=1), pts('folk', [[30, 1172]], noshadow=1)])
e['shots'] = shots; e['duration'] = len(shots)
json.dump(e, open(os.path.join(ROOT, 'episodes', 'day18', 'test2.json'), 'w')); print('ok')
