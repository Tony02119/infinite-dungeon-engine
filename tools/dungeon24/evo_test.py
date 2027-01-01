"""Stills test of Day 24 (engine/parts/dungeon_evo.js). python3 -I tools/dungeon24/evo_test.py <set>"""
import json, sys
sys.path.insert(0, '/home/claude/d8/iw-engine/tools')
from dg_path import U, at as pat
ROOT = '/home/claude/d8/iw-engine'; E = json.load(open(f'{ROOT}/episodes/dungeon23/episode.json'))
C30, S30, q = 0.8660254, 0.5, 0.70710678
def A(X, Y, Z, sx, sy, IS): p, r = (sx - 270) / (C30 * IS), (sy - 480) / (S30 * IS); return [round(X - Z - (p + r) / 2, 3), round(Y - Z - (r - p) / 2, 3)]
def fin(v): return v[-1][1] if isinstance(v, list) and v and isinstance(v[0], list) and len(v[0]) >= 2 and isinstance(v[0][0], (int, float)) and not isinstance(v[-1][1], list) else v
at = lambda t: next(s for s in E['shots'] if s['t0'] <= t < s['t1'])
base = lambda t, **kw: dict({k: fin(v) for k, v in at(t)['set'].items()}, **kw)
GW = lambda sx, d, h=0: (-11.5 + q * (sx + d), -11.5 + q * (d - sx), h)
HZF, LB, C5, C3 = -48.58, -39.18, 60.97, 119.97
def PZ(u, dz=0): p = pat(u); return (p[0], p[1], p[2] + dz)
CN = dict(dg=1, tilt23=0)
# day 23 reference shots: 5-34 parcours, 62-82 outside/inside
tests = {
 'cn': [('cn', dict(CN, cn24=1), (0, 0, 1)), ('cn', dict(CN, cn24=1, chDoor=0.7), (0, 0, 1)), ('cn', dict(CN, cn24=2, k2U=0.24), (0, 0, 1)), ('cn', dict(CN, cn24=2, k2U=0.8), (0, 0, 1)),
        ('cn', dict(CN, cn24=3, ezU=0.08), (0, 0, 1)), ('cn', dict(CN, cn24=3, ezU=0.3), (0, 0, 1)), ('cn', dict(CN, cn24=3, ezU=0.5), (0, 0, 1)), ('cn', dict(CN, cn24=3, ezU=0.62), (0, 0, 1)), ('cn', dict(CN, cn24=3, ezU=0.97), (0, 0, 1)),
        ('cn', dict(CN, cn24=4, gbU=1, gbHit=0.25), (0, 0, 1)), ('cn', dict(CN, cn24=4, gbU=1, gbP=0.5), (0, 0, 1)), ('cn', dict(CN, cn24=4, gbU=1, gbP=0.7), (0, 0, 1)),
        ('cn', dict(CN, cn24=5, khIn=1, khT=0), (0, 0, 1)), ('cn', dict(CN, cn24=5, khIn=1, khT=0.5, kh2=1), (0, 0, 1)), ('cn', dict(CN, cn24=5, khIn=1, khT=1, kh2=1), (0, 0, 1)),
        ('cn', dict(CN, cn22=1, bkO=1, bkSil=0, bkKey=0.2, bkCa=1, bkL2=1, bkPg=6, bkSt=1, bkWr=1), (30, -6, 1.12)), ('cn', dict(CN, cn22=1, bkO=1, bkSil=0, bkKey=0.2, bkCa=1, bkL2=1, bkPg=5, bkUn2=1, bkUn1=0.4), (30, 90, 1.1)), ('cn', dict(CN, cn22=1, bkO=1, bkSil=0, bkKey=0.2, bkCa=1, bkL2=1, bkPg=5, bkUn2=1, bkUn1=1), (30, 90, 1.1))]}
b0 = base(64.0); bi = base(70)
tests['in'] = [
 ('iso', dict(bi, zorc=1, zx=-47.6, zy=-3.2, zz=HZF, zf=1), (-47.6, -3.2, HZF + 1.3, 105)),
 ('iso', dict(bi, zorc=1, zroar=1, zraise=1, zx=-47.6, zy=-3.2, zz=HZF, zf=1), (-47.6, -3.2, HZF + 1.3, 80)),
 ('iso', dict(bi, zorc=1, zgrab=1, zx=-49.0, zy=-3.3, zz=HZF, zf=1, lhA=1, lhRoom=1, lhZ=HZF, lhX=-47.0, lhY=-3.1, lhF=-1, lhAtk=0.38), (-48.0, -3.2, HZF + 1.5, 80)),
 ('iso', dict(bi, zorc=1, zx=-49.0, zy=-3.3, zz=HZF, zf=1, lhA=1, lhRoom=1, lhZ=HZF, lhX=-47.0, lhY=-3.1, lhF=-1, lhKneel=1, lhCrk=1), (-47.4, -3.2, HZF + 1.5, 100)),
 ('iso', dict(bi, evMi=1, zorc=1, zx=-49.0, zy=-3.3, zz=HZF, zf=1), (-47.4, -3.2, HZF + 2.5, 50)),
 ('iso', dict(bi, evMi=0, zorc=0, zx=-49.0, zy=-3.3, zz=HZF, zf=1, evA=0.45, evR=1.1, evP=[-49.0, -3.3, HZF]), (-49, -3.2, HZF + 2.5, 50))]
tests['way'] = [
 ('iso', dict(base(31.9), lhA=0, evMn=1, mnRoar=1, mnU=3.1), (-37.0, -0.35, LB + 1.7, 52)),
 ('iso', dict(base(32.2), evMn=1, mnRoar=1, mnU=3.1, mnSwing=0.6, lhX=-35.2), (-36.6, -0.35, LB + 1.7, 52)),
 ('iso', dict(base(33.6), lhA=0, evHy=1, hyRoar=1, hyA=1, hySpl=0), (-36.4, -2.6, HZF + 2.9, 42)),
 ('iso', dict(base(18.9), k23Rise=1, k23Cut=0, k23Fall=0, evK=1), (*GW(0, 7.3, 1.5), 32)),
 ('iso', dict(base(15.9), k23Rise=1, k23Cut=0, k23Fall=0, evK=1), (*GW(0.3, 7.6, 1.7), 75)),
 ('iso', dict(base(8.5), lhA=1, lhRoom=2, lhU=115.2, lhDir=-1, lhRun=1, ptA=1, ptP=list(PZ(113.6, 0)), rpA=1, rpU=117.6, rpN=3, mqA=1, mqU=122), (*PZ(115.5, 1.0), 44)),
 ('iso', dict(base(8.5), lhA=1, lhRoom=2, lhU=114.4, lhDir=-1, lhRun=1, ptA=1, ptP=list(PZ(112.6, 0)), rpA=1, rpU=117.6, rpN=3, mqA=1, mqU=122, sk14=0), (*PZ(114.5, 1.0), 44)),
 ('iso', dict(base(42), zorc=1, crB=0, bdSh=0, bdA=0, zx=-50.6, zy=-3.3, zz=HZF, zf=1, mhA=1, mhX=-46.9, mhY=-2.0, mhZ=0, mhF=-1, mhFly=0, evMi=1, lhA=0, mhInv=0, mhFire=0), (-48.6, -2.8, HZF + 1.8, 66)),
 ('iso', dict(base(42), zorc=1, crB=0, bdSh=0, bdA=0, zx=-50.6, zy=-3.3, zz=HZF, zf=1, mhA=1, mhX=-48.1, mhY=-3.2, mhZ=2.2, mhF=-1, mhFly=1, evMi=1, mhInv=0, mhFire=0, lhKneel=1, lhX=-47.2, lhRaise=0, lhF=-1, lhCrk=1), (-48.6, -2.8, HZF + 2.4, 60)),
 ('iso', dict(base(42), zorc=1, zgrab=1, crB=0, bdSh=0, bdA=0, zx=-49.4, zy=-3.3, zz=HZF, zf=1, mhA=0, lhX=-47.0, lhRaise=0, lhAtk=0.38, lhF=-1), (-48.2, -3.2, HZF + 1.8, 80)),
]
which = sys.argv[1]; only = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else None
T = tests[which]; T = [T[i] for i in only] if only else T
shots = []
for i, (kind, st, cm) in enumerate(T):
    st = {k: v for k, v in st.items() if v is not None}
    if kind == 'iso': cam = A(cm[0], cm[1], cm[2], 270, 520, cm[3]); shots.append({'t0': i, 't1': i + 1, 'cam': [[0, cam[0], cam[1], cm[3]], [1, cam[0], cam[1], cm[3]]], 'night': 0, 'noHud': True, 'logz': True, 'px': True, 'drift': 0, 'push': 0, 'cy': 600, 'set': st})
    else: shots.append({'t0': i, 't1': i + 1, 'cam': [[0, *cm], [1, *cm]], 'night': 0, 'noHud': True, 'drift': 0, 'push': 0, 'cy': 738, 'set': st})
ep = dict(E, name='evo test', duration=len(shots), shots=shots, captions=[], cards=[], flashes=[], audio={'music': None, 'amb': [], 'sfx': [], 'voice': []}); ep.pop('hud', None)
json.dump(ep, open(f'{ROOT}/episodes/dungeon24/evo_test_{which}.json', 'w')); print(' '.join(str(i + 0.5) for i in range(len(shots))))
