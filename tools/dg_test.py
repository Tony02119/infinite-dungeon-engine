"""Infinite Dungeon · test stills. python3 -I tools/dg_test.py name 'x,y,z,sx,sy,IS;key=val,...' ...  -> episodes/dungeon1/test.json (one 1 s shot per spec)"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E23 = json.load(open(os.path.join(ROOT, 'episodes', 'day23', 'episode.json')))
def aim(X, Y, Z, sx, sy, IS):
    fx, fy = X - Z, Y - Z; p, q = (sx - 270) / (0.8660254 * IS), (sy - 480) / (0.5 * IS)
    return [round(fx - (p + q) / 2, 3), round(fy - (q - p) / 2, 3), IS]
shots = []
for spec in sys.argv[1:]:
    cam, _, kv = spec.partition(';'); X, Y, Z, sx, sy, IS = [float(v) for v in cam.split(',')]; c = aim(X, Y, Z, sx, sy, IS); st = {'dg': 1}
    for item in [i for i in kv.split(',') if i]:
        k, v = item.split('='); st[k] = [float(x) for x in v.split('|')] if '|' in v else float(v) if v.replace('.', '', 1).replace('-', '', 1).isdigit() else v      # a list: a|b|c
    t0 = len(shots); shots.append({'t0': t0, 't1': t0 + 1, 'cam': [[0, c[0], c[1], c[2]], [1, c[0], c[1], c[2]]], 'set': st, 'night': 0, 'noHud': True, 'crowds': [], 'drift': 0, 'push': 0, 'px': True})
ep = {'name': 'dg test', 'duration': len(shots), 'fps': 30, 'night': 0, 'vignette': 0.3, 'data': E23['data'], 'set': E23['set'], 'shots': shots, 'captions': [], 'cards': []}
json.dump(ep, open(os.path.join(ROOT, 'episodes', 'dungeon1', 'test.json'), 'w'))
print(len(shots), 'shots')
