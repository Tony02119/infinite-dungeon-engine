"""Stills test of Day 19 (engine/parts/dungeon_ghost.js)."""
import json, sys, os
ROOT = '/home/claude/d8/iw-engine'; E = json.load(open(f'{ROOT}/episodes/dungeon18/episode.json'))
C30, S30, q = 0.8660254, 0.5, 0.70710678
def A(X, Y, Z, sx, sy, IS): p, r = (sx - 270) / (C30 * IS), (sy - 480) / (S30 * IS); return [round(X - Z - (p + r) / 2, 3), round(Y - Z - (r - p) / 2, 3)]
def fin(v): return v[-1][1] if isinstance(v, list) and v and isinstance(v[0], list) and len(v[0]) >= 2 and isinstance(v[0][0], (int, float)) and not isinstance(v[-1][1], list) else v
gate = next(s for s in E['shots'] if s['set'].get('l8A') == 1)
gb = {k: fin(v) for k, v in gate['set'].items()}; gb.update(l8A=0, wsA=0, zpop=1, crB=1, bdA=1)
GW = lambda sx, d, h=0: (-11.5 + q * (sx + d), -11.5 + q * (d - sx), h)
tests = [(dict(ghA=1, ghScream=1, hdA=1, hdFear=1, hdKey=1), (*GW(0, 10.5, 3.0), 30)), (dict(wzB=1, wzA=1, wzCast=1, ctA=1), (*GW(-3.0, 5.0, 4.5), 28)),
         (dict(wzB=1, wzA=1, ctA=1, ctFly=0.75, kyG=1), (*GW(-1.0, 6.5, 4.0), 22)), (dict(wzB=1, wzA=1, ctA=1, ctFly=1, zKey=1, gmG=1), (*GW(0, 2.5, 6.0), 50)), (dict(wzB=0.5), (*GW(-3.0, 5.0, 3.5), 28)),
         (dict(hdA=1, hdRun=1, hdD=16, kyG=1, ghA=0.6, ghD=13, ghScream=0.4), (*GW(0, 12.5, 2.5), 30))]
T = json.loads(sys.argv[1]) if len(sys.argv) > 1 else []
shots = []
for i, (st, cm) in enumerate(tests):
    if i < len(T): st = dict(st, **T[i])
    cam = A(cm[0], cm[1], cm[2], 270, 520, cm[3]); shots.append({'t0': i, 't1': i + 1, 'cam': [[0, cam[0], cam[1], cm[3]], [1, cam[0], cam[1], cm[3]]], 'night': 0, 'noHud': True, 'logz': True, 'px': True, 'drift': 0, 'push': 0, 'cy': 600, 'set': {k: v for k, v in dict(gb, **st).items() if v is not None}})
os.makedirs(f'{ROOT}/episodes/dungeon19', exist_ok=True)
ep = dict(E, name='ghost test', duration=len(shots), shots=shots, captions=[], cards=[], flashes=[], audio={'music': None, 'amb': [], 'sfx': [], 'voice': []}); ep.pop('hud', None)
json.dump(ep, open(f'{ROOT}/episodes/dungeon19/ghost_test.json', 'w')); print('ok', len(shots))
