"""Stills test of Day 22 (engine/parts/dungeon_book.js): the book, the barrier, the arrow, the cut-ins. python3 -I tools/dungeon22/book_test.py [first last]"""
import json, sys, os
ROOT = '/home/claude/d8/iw-engine'; E21 = json.load(open(f'{ROOT}/episodes/dungeon21/episode.json'))
C30, S30, q = 0.8660254, 0.5, 0.70710678
def A(X, Y, Z, sx, sy, IS): p, r = (sx - 270) / (C30 * IS), (sy - 480) / (S30 * IS); return [round(X - Z - (p + r) / 2, 3), round(Y - Z - (r - p) / 2, 3)]
def fin(v): return v[-1][1] if isinstance(v, list) and v and isinstance(v[0], list) and len(v[0]) >= 2 and isinstance(v[0][0], (int, float)) and not isinstance(v[-1][1], list) else v
at = lambda t: next(s for s in E21['shots'] if s['t0'] <= t < s['t1'])
base = lambda t, **kw: dict({k: fin(v) for k, v in at(t)['set'].items()}, dgLab=None, **kw)
gb = base(80.0, mnPuff=0); cb = base(51.0, mnPuff=0, mnBl=0, thBurn=1, mnGrin=1); vb = base(66.0)
GW = lambda sx, d, h=0: (-11.5 + q * (sx + d), -11.5 + q * (d - sx), h)
CN = dict(dg=1, tilt23=0)
tests = [
 ('flat', dict(CN, cn22=1, bkSil=1, bkKey=1, bkRune=0.6), (0, 0, 1.0)),
 ('flat', dict(CN, cn22=1, bkSil=1, bkKey=1, bkRune=1, bkTurn=0.6, bkCrk=0.8), (0, 0, 1.25)),
 ('flat', dict(CN, cn22=1, bkO=1, bkPg=1, bkCa=1), (0, 0, 1.0)),
 ('flat', dict(CN, cn22=1, bkO=1, bkPg=2, bkCa=1, bkInk=1, bkFlip=0.3), (0, 0, 1.0)),
 ('flat', dict(CN, cn22=1, bkO=1, bkPg=3, bkCa=1, bkL1=1, bkL2=0.5, bkL3=0, bkGlint=0.4), (60, 0, 1.3)),
 ('flat', dict(CN, cn22=2, arZ=0.6, anSpd=0.8, anSx=420, anSy=640), (0, 0, 1.0)),
 ('flat', dict(CN, cn22=3, ciU=1, anBar=1), (0, 0, 1.0)),
 ('iso', dict(gb, brA=1, mnG=0, mnQ=1, mnQx=0.3, mnQy=2.0, mnQz=9.6, mnFly=1, bkH=1, bkHO=1, mnCast=1), (*GW(0, 4.5, 4.2), 19)),
 ('iso', dict(gb, brA=1, brHit=0.25, arBrk=0.3, bkH=1), (*GW(-2.0, 4.0, 5.5), 30)),
 ('iso', dict(gb, brA=0.5, arU=0.7, bkH=1, anImp=1), (*GW(-2.0, 4.0, 5.5), 30)),
 ('iso', dict(gb, mnF=1, mnKey=1, bkGA=1, bkBeam=1, zKeyG=1), (*GW(0.9, 1.75, 7.6), 130)),
 ('iso', dict(cb, mnFree=1, mnPx=-57.9, mnPy=-0.55, mnPz=0.0, mnFly=0, mnF=-1, mnBob=0, bgA=1, bgO=1, bgGl=1, gsA=1, gsU=0.0, bkA=1, bkX=-58.85, bkY=-0.7, bkZ=1.5), (-58.4, -1.2, -84.0, 62)),
 ('iso', dict(cb, mnFree=1, mnPx=-57.9, mnPy=-0.55, mnPz=0.0, mnFly=0, mnF=-1, mnBob=0, bgA=1, gsA=1, gsU=0.6, mnInv=0.5), (-58.4, -1.2, -84.0, 62)),
 ('iso', dict(cb, mnFree=1, mnPx=-57.9, mnPy=-0.55, mnPz=0.0, mnFly=0, mnF=-1, mnBob=0, bgA=1, mnInv=1, bkH=1), (-58.4, -1.2, -84.0, 62)),
 ('flat', dict(vb, lgDome=1, lgBow=1, lgEyes=1), (0, 14, 1.25)),
 ('flat', dict(vb, lgDome=1, lgBow=1, lgShot=0.55, lgEyes=1, lgHit=0.0), (0, 14, 1.25)),
 ('iso', dict(gb, brA=1, brHit=0.1, anImp=2, anSx=150, anSy=330), (*GW(-2.0, 4.0, 5.5), 30)),
 ('iso', dict(gb, brA=1, brHit=0.15, anImp=3, anSx=150, anSy=330), (*GW(-2.0, 4.0, 5.5), 30)),
]
a0, a1 = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (0, len(tests))
shots = []
for i, (kind, st, cm) in enumerate(tests[a0:a1]):
    st = {k: v for k, v in st.items() if v is not None}
    if kind == 'iso': cam = A(cm[0], cm[1], cm[2], 270, 520, cm[3]); shots.append({'t0': i, 't1': i + 1, 'cam': [[0, cam[0], cam[1], cm[3]], [1, cam[0], cam[1], cm[3]]], 'night': 0, 'noHud': True, 'logz': True, 'px': True, 'drift': 0, 'push': 0, 'cy': 600, 'set': st})
    else: shots.append({'t0': i, 't1': i + 1, 'cam': [[0, cm[0], cm[1], cm[2]], [1, cm[0], cm[1], cm[2]]], 'night': 0, 'noHud': True, 'drift': 0, 'push': 0, 'cy': 600, 'set': st})
os.makedirs(f'{ROOT}/episodes/dungeon22', exist_ok=True)
ep = dict(E21, name='book test', duration=len(shots), shots=shots, captions=[], cards=[], flashes=[], audio={'music': None, 'amb': [], 'sfx': [], 'voice': []}); ep.pop('hud', None)
json.dump(ep, open(f'{ROOT}/episodes/dungeon22/book_test.json', 'w')); print('ok', len(shots))
