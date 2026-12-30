"""Stills test of Day 23 (engine/parts/dungeon_hero.js). python3 -I tools/dungeon23/hero_test.py [first last]"""
import json, sys, os
sys.path.insert(0, '/home/claude/d8/iw-engine/tools')
from dg_path import U, at as pat
ROOT = '/home/claude/d8/iw-engine'; E = json.load(open(f'{ROOT}/episodes/dungeon22/episode.json'))
C30, S30, q = 0.8660254, 0.5, 0.70710678
def A(X, Y, Z, sx, sy, IS): p, r = (sx - 270) / (C30 * IS), (sy - 480) / (S30 * IS); return [round(X - Z - (p + r) / 2, 3), round(Y - Z - (r - p) / 2, 3)]
def fin(v): return v[-1][1] if isinstance(v, list) and v and isinstance(v[0], list) and len(v[0]) >= 2 and isinstance(v[0][0], (int, float)) and not isinstance(v[-1][1], list) else v
at = lambda t: next(s for s in E['shots'] if s['t0'] <= t < s['t1'])
base = lambda t, **kw: dict({k: fin(v) for k, v in at(t)['set'].items()}, dgLab=None, **kw)
gb = base(52.6, bkHO=0); cb = base(6.0)
GW = lambda sx, d, h=0: (-11.5 + q * (sx + d), -11.5 + q * (d - sx), h)
HZF = -48.58; CN = dict(dg=1, tilt23=0)
HR = dict(lhA=1, lhRoom=1, lhZ=HZF)
LB = -39.18
p5 = U(5, 45); p3 = U(3, 45); p2 = U(2, 45)
P5 = pat(p5); P3 = pat(p3 - 6); P2 = pat(p2)
tests = [
 ('iso', dict(cb, **HR, lhX=-46.2, lhY=-3.4, lhF=-1), (-46.6, -3.2, HZF + 1.3, 120)),
 ('iso', dict(gb, lhA=1, lhRoom=0, lhS=0.0, lhD=14.3, lhBack=1), (*GW(0.0, 13.4, 1.6), 100)),
 ('iso', dict(gb, brA=0, k23A=1, k23Rise=0.45), (*GW(0, 7.2, 1.4), 34)),
 ('iso', dict(gb, brA=0, k23A=1, k23Rise=1), (*GW(0, 7.2, 1.4), 34)),
 ('iso', dict(gb, brA=0, lhA=1, lhRoom=0, dsU=0.6, dsA=1, lhBack=1, k23A=1, k23Cut=0.5), (*GW(0, 7.6, 1.4), 34)),
 ('iso', dict(gb, brA=0, lhA=1, lhRoom=0, dsU=1, dsA=0.6, lhBack=1, k23A=1, k23Cut=1, k23Fall=0.5), (*GW(0, 7.0, 1.4), 34)),
 ('iso', dict(cb, lhA=1, lhRoom=2, lhU=p5 - 1.2, dgHatch=1, slLook=-1), (P5[0], P5[1], P5[2] - 1.2, 46)),
 ('iso', dict(cb, lhA=1, lhRoom=2, lhU=p3 - 8.5, lhAtk=0.6, pshat=0.5), (P3[0], P3[1], P3[2] + 1, 46)),
 ('iso', dict(cb, lhA=1, lhRoom=2, lhU=p2 - 0.3, lhGuard=1, dgPlate=1, qVolley=0.5, spkA=0.4, spkP=[P2[0], P2[1], P2[2] + 1.3]), (P2[0], P2[1], P2[2] + 1, 52)),
 ('iso', dict(cb, lhA=1, lhRoom=1, lhX=-16.2, lhY=-1.2, lhZ=LB, lhF=-1), (-19.0, -2.0, LB + 1.6, 34)),
 ('iso', dict(cb, lhA=1, lhRoom=3, lhX=-32.6, lhY=-1.6, lhZ=HZF, lhF=-1, lhAtk=0.6, hyRoar=1, swA=0.5, swP0=[-33.4, -1.8, HZF + 1.3], swP1=[-39.5, -2.4, HZF + 3.0], swK=1.4), (-36.6, -2.6, HZF + 2.6, 46)),
 ('iso', dict(cb, **HR, lhX=-47.9, lhY=-3.1, lhF=-1, lhRaise=1, hsk=0.3, dgCrack=1, zx=-51.3, zy=-3.3, zf=1, zfear=1, kyT=0.5, kyP0=[-51.3, -3.3, HZF + 1.2], kyP1=[-46.2, -1.2, HZF + 0.6]), (-49.2, -2.8, HZF + 2.2, 56)),
]
a0, a1 = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (0, len(tests))
shots = []
for i, (kind, st, cm) in enumerate(tests[a0:a1]):
    st = {k: v for k, v in st.items() if v is not None}
    if kind == 'iso': cam = A(cm[0], cm[1], cm[2], 270, 520, cm[3]); shots.append({'t0': i, 't1': i + 1, 'cam': [[0, cam[0], cam[1], cm[3]], [1, cam[0], cam[1], cm[3]]], 'night': 0, 'noHud': True, 'logz': True, 'px': True, 'drift': 0, 'push': 0, 'cy': 600, 'set': st})
    else: shots.append({'t0': i, 't1': i + 1, 'cam': [[0, cm[0], cm[1], cm[2]], [1, cm[0], cm[1], cm[2]]], 'night': 0, 'noHud': True, 'drift': 0, 'push': 0, 'cy': 600, 'set': st})
ep = dict(E, name='hero test', duration=len(shots), shots=shots, captions=[], cards=[], flashes=[], audio={'music': None, 'amb': [], 'sfx': [], 'voice': []}); ep.pop('hud', None)
json.dump(ep, open(f'{ROOT}/episodes/dungeon23/hero_test.json', 'w')); print('ok', len(shots))
