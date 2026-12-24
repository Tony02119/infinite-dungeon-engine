"""Stills test of the Day 14 gate (engine/parts/dungeon_gate.js)."""
import json, math, os
ROOT = '/home/claude/d8/iw-engine'; E = json.load(open(f'{ROOT}/episodes/dungeon13/episode.json'))
C30, S30, q = 0.8660254, 0.5, 0.70710678
def A(X, Y, Z, sx, sy, IS): p, r = (sx - 270) / (C30 * IS), (sy - 480) / (S30 * IS); return [round(X - Z - (p + r) / 2, 3), round(Y - Z - (r - p) / 2, 3)]
def W(sx, d, h=0): return (-11.5 + q * (sx + d), -11.5 + q * (d - sx), h)
base = dict(E['shots'][-1]['set'])
for k in ['torch13', 'trq13', 'dark13', 'carve13', 'carveP', 'jetT13', 'jetT13b', 'spAtk']: base.pop(k, None)
Z = W(0, 1.75, 6.8)
base.update(gtOn=1, gcP=None, spB=0, htB=0, egA=0, egNest=0, egCrater=0, egP=[Z[0], Z[1], 0.0], bdP=[Z[0], Z[1], Z[2]], bdSh=1, bdSleep=0, bdLook=1, crB=1, zx=Z[0], zy=Z[1], zz=Z[2], zf=1, dgMoon=0.8)
tests = [dict(gtB=0.3, gtDw=1, gtDust=1), dict(gtB=0.68, gtDw=1, gtDust=1), dict(gtB=1, gtDoor=0, gtDw=1), dict(gtB=1, gtDoor=1, gtFire=1, gdA=1, spG=0.6),
         dict(gtB=1, gtDoor=1, gtFire=1, gdA=1, spG=1, gdFill=0.45), dict(gtB=1, gtDoor=1, gtFire=1, gdA=1, spG=1, gdFill=1, stD=6.0, stWalk=1, gdClue=1),
         dict(gtB=1, gtDoor=1, gtFire=1, gdA=1, spG=1, gdFill=1, gdDraw=1, stD=2.75, stHands=1, stKnock=1, gtKn=[5.9, 6.25]), dict(gtB=1, gtDoor=1, gtFire=1, gdA=1, spG=1, gdFill=1, stD=3.2, stHands=1)]
C = W(0, 4.2, 2.5); shots = []
for i, st in enumerate(tests):
    z = 30 if i != 7 else 22; cam = A(C[0], C[1], C[2], 270, 500, z)
    shots.append({'t0': i, 't1': i + 1, 'cam': [[0, cam[0], cam[1], z], [1, cam[0], cam[1], z]], 'night': 0, 'noHud': True, 'logz': True, 'px': True, 'drift': 0, 'push': 0, 'cy': 600, 'set': dict(base, **st)})
ep = dict(E, name='gate test', duration=8, shots=shots, captions=[], cards=[], flashes=[], audio={'music': None, 'amb': [], 'sfx': [], 'voice': []})
json.dump(ep, open(f'{ROOT}/episodes/dungeon14/gate_test.json', 'w')); print('ok')
