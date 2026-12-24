"""Stills test of the Infinite Sea renderer (engine/parts/sea.js). python3 -I tools/sea1/sea_test.py ['[{...overrides}, ...]']"""
import json, sys, os
ROOT = '/home/claude/d8/iw-engine'; E = json.load(open(f'{ROOT}/episodes/dungeon18/episode.json'))
C30, S30, q = 0.8660254, 0.5, 0.70710678
def A(X, Y, Z, sx, sy, IS): p, r = (sx - 270) / (C30 * IS), (sy - 480) / (S30 * IS); return [round(X - Z - (p + r) / 2, 3), round(Y - Z - (r - p) / 2, 3)]
SH = (-15.5, -15.5)
def SW(u, v, h=0.0): return (SH[0] + q * (u + v), SH[1] + q * (v - u), h)
B = dict(sea=1, seaSun=0.3, shA=1, zsA=1, zsU=-1.5, zsV=0.3, zsF=1, krA=1, krX=-24, krY=-22, krZ=-30, krS=1.0, krPose=1, krEye=1)
tests = [
  (dict(krX=SW(-4, 0)[0], krY=SW(-4, 0)[1], krZ=-8, krPose=0, krDir=1, krEye=0, krTop=1, krS=1.1), (*SW(0, 0, 2), 270, 560, 24)),
  (dict(krEye=1, krLook=0.3), (-21, -21, -24, 270, 520, 10)),
  (dict(), (*SW(0, 0, -12), 270, 480, 5.5)),
  (dict(), (*SW(-1.5, 0.3, 2.5), 270, 560, 40)),
  (dict(nmA=0.6), (*SW(-1.2, 2.6, 1.2), 270, 540, 30)),
  (dict(eyA=1, eyU=-12.5, eyV=-6, eyLook=0.6, zsF=-1, zsFear=1, zsLooky=-1, zsU=-5.5), (*SW(-5.5, 0, 5), 300, 560, 16)),
  (dict(tnA=1, seaTilt=0.03, zsFear=1), (*SW(1.5, 1.5, 6), 270, 520, 16)),
  (dict(seaSun=1, zsU=-6.9, zsV=0.2, zsF=1, krZ=-34), (*SW(-4, 0, 3.5), 270, 600, 18)),
]
T = json.loads(sys.argv[1]) if len(sys.argv) > 1 else []
shots = []
for i, (st, cm) in enumerate(tests):
    if i < len(T): st = dict(st, **T[i])
    cam = A(cm[0], cm[1], cm[2], cm[3], cm[4], cm[5]); shots.append({'t0': i, 't1': i + 1, 'cam': [[0, cam[0], cam[1], cm[5]], [1, cam[0], cam[1], cm[5]]], 'night': 0, 'noHud': True, 'logz': True, 'px': True, 'drift': 0, 'push': 0, 'cy': 600, 'set': dict(B, **st)})
os.makedirs(f'{ROOT}/episodes/sea1', exist_ok=True)
ep = dict(E, name='sea test', duration=len(shots), shots=shots, captions=[], cards=[], flashes=[], audio={'music': None, 'amb': [], 'sfx': [], 'voice': []}); ep.pop('hud', None)
json.dump(ep, open(f'{ROOT}/episodes/sea1/sea_test.json', 'w')); print('ok', len(shots))
