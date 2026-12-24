"""Stills test of Day 17 (engine/parts/dungeon_hydra.js). python3 -I tools/dungeon17/hydra_test.py '<json list of extra dicts>'"""
import json, sys, os
ROOT = '/home/claude/d8/iw-engine'; E = json.load(open(f'{ROOT}/episodes/dungeon17/episode.json'))
C30, S30, q = 0.8660254, 0.5, 0.70710678
def A(X, Y, Z, sx, sy, IS): p, r = (sx - 270) / (C30 * IS), (sy - 480) / (S30 * IS); return [round(X - Z - (p + r) / 2, 3), round(Y - Z - (r - p) / 2, 3)]
def fin(v): return v[-1][1] if isinstance(v, list) and v and isinstance(v[0], list) and len(v[0]) >= 2 and isinstance(v[0][0], (int, float)) and not isinstance(v[-1][1], list) else v
ch = next(s for s in E['shots'] if s['set'].get('hyB') == 1 and s['set'].get('wrB') == 1 and s['set'].get('zx') == -47.6)
base = {k: fin(v) for k, v in ch['set'].items()}
gate = next(s for s in E['shots'] if s['set'].get('mrA') == 1)
gb = {k: fin(v) for k, v in gate['set'].items()}
HZF = -48.58; ZF = HZF - 11.2
GW = lambda sx, d, h=0: (-11.5 + q * (sx + d), -11.5 + q * (d - sx), h)
tests = [(base, dict(wtB=1, wtU=0.55, dgZB=-102, dcB=1, drA=1), (-42.0, -3.0, -66.0, 11)), (base, dict(dgZB=-102, dcB=1, drA=1, drE=1, drSm=1), (-49.0, -3.0, -79.5, 30)),
         (dict(gb, gtKn=None), dict(mrA=0, l8A=1, wsA=1, wsOpen=0.9), (*GW(0, 6.0, 3.0), 26)), (dict(gb, gtKn=None), dict(mrA=0, l8A=1, wsA=1, wsDive=1, l8Eat=0.6), (*GW(0, 6.0, 2.0), 26)),
         (dict(gb, gtKn=None), dict(mrA=0, l8A=1, l8Eat=1, l8Key=1, wsA=1, wsBack=1, wsOpen=0.4), (*GW(0, 9.0, 3.0), 30)), (base, dict(wtB=1, wtU=0.3), (-30.0, -3.0, -56.0, 30))]
T18 = json.loads(sys.argv[1]) if len(sys.argv) > 1 else []
shots = []
for i, (b, st, cm) in enumerate(tests):
    if i < len(T18): st = dict(st, **T18[i])
    cam = A(cm[0], cm[1], cm[2], 270, 520, cm[3]); shots.append({'t0': i, 't1': i + 1, 'cam': [[0, cam[0], cam[1], cm[3]], [1, cam[0], cam[1], cm[3]]], 'night': 0, 'noHud': True, 'logz': True, 'px': True, 'drift': 0, 'push': 0, 'cy': 600, 'set': {k: v for k, v in dict(b, **st).items() if v is not None}})
os.makedirs(f'{ROOT}/episodes/dungeon18', exist_ok=True)
ep = dict(E, name='worm test', duration=len(shots), shots=shots, captions=[], cards=[], flashes=[], audio={'music': None, 'amb': [], 'sfx': [], 'voice': []}); ep.pop('hud', None)
json.dump(ep, open(f'{ROOT}/episodes/dungeon18/worm_test.json', 'w')); print('ok', len(shots))
