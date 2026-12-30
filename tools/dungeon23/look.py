"""Exploration stills for Day 23: the dungeon as Day 22 left it. python3 -I tools/dungeon23/look.py"""
import json, sys, os
sys.path.insert(0, '/home/claude/d8/iw-engine/tools')
from dg_path import U, at as pat
ROOT = '/home/claude/d8/iw-engine'; E = json.load(open(f'{ROOT}/episodes/dungeon22/episode.json'))
C30, S30, q = 0.8660254, 0.5, 0.70710678
def A(X, Y, Z, sx, sy, IS): p, r = (sx - 270) / (C30 * IS), (sy - 480) / (S30 * IS); return [round(X - Z - (p + r) / 2, 3), round(Y - Z - (r - p) / 2, 3)]
def fin(v): return v[-1][1] if isinstance(v, list) and v and isinstance(v[0], list) and len(v[0]) >= 2 and isinstance(v[0][0], (int, float)) and not isinstance(v[-1][1], list) else v
at = lambda t: next(s for s in E['shots'] if s['t0'] <= t < s['t1'])
base = lambda t, **kw: dict({k: fin(v) for k, v in at(t)['set'].items()}, dgLab=None, **kw)
gb = base(43.5); cb = base(6.0)
print('gate keys', sorted(k for k in gb if gb[k] is not None)[:400])
GW = lambda sx, d, h=0: (-11.5 + q * (sx + d), -11.5 + q * (d - sx), h)
HZF = -48.58; ZF = HZF - 11.2
p5 = pat(U(5, 45)); p2 = pat(U(2, 45)); p3 = pat(U(3, 45)); p4 = pat(U(4, 45)); print('coil corners', p5, p4, p3, p2)
tests = [
 (dict(gb), (*GW(0, 6.0, 3.0), 20)),
 (dict(cb), (-47.4, -0.9, HZF + 1.6, 48)),
 (dict(cb), (-27, -3, -37.5, 22)),
 (dict(cb), (-52.3, -2.6, ZF + 2.6, 40)),
 (dict(cb), (-37.6, -3.0, HZF + 2.8, 46)),
 (dict(cb), (p5[0], p5[1], p5[2] - 2, 40)),
 (dict(cb), (p2[0], p2[1], p2[2] + 1, 44)),
 (dict(cb), (p3[0], p3[1], p3[2] + 1, 44)),
 (dict(cb), (-51.8, -3.0, -81.2, 30)),
 (dict(cb), (-37.6, -3.0, ZF + 1.8, 46)),
 (dict(cb), (-3.5, -3.3, -62.5, 40)),
 (dict(cb), (-17, -1.5, DZ5 if (DZ5 := p5[2]) else 0, 40)),
]
shots = []
for i, (st, cm) in enumerate(tests):
    st = {k: v for k, v in st.items() if v is not None}
    cam = A(cm[0], cm[1], cm[2], 270, 520, cm[3]); shots.append({'t0': i, 't1': i + 1, 'cam': [[0, cam[0], cam[1], cm[3]], [1, cam[0], cam[1], cm[3]]], 'night': 0, 'noHud': True, 'logz': True, 'px': True, 'drift': 0, 'push': 0, 'cy': 600, 'set': st})
ep = dict(E, name='look', duration=len(shots), shots=shots, captions=[], cards=[], flashes=[], audio={'music': None, 'amb': [], 'sfx': [], 'voice': []}); ep.pop('hud', None)
json.dump(ep, open(f'{ROOT}/episodes/dungeon23/look.json', 'w')); print('ok', len(shots))
