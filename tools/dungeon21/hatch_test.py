"""Stills test of Day 21 (engine/parts/dungeon_minus.js): Minus in the egg, the thief. python3 -I tools/dungeon21/minus_test.py '[{...}, ...]'"""
import json, sys, os
ROOT = '/home/claude/d8/iw-engine'; E19 = json.load(open(f'{ROOT}/episodes/dungeon19/episode.json')); E18 = json.load(open(f'{ROOT}/episodes/dungeon18/episode.json'))
C30, S30, q = 0.8660254, 0.5, 0.70710678
def A(X, Y, Z, sx, sy, IS): p, r = (sx - 270) / (C30 * IS), (sy - 480) / (S30 * IS); return [round(X - Z - (p + r) / 2, 3), round(Y - Z - (r - p) / 2, 3)]
def fin(v): return v[-1][1] if isinstance(v, list) and v and isinstance(v[0], list) and len(v[0]) >= 2 and isinstance(v[0][0], (int, float)) and not isinstance(v[-1][1], list) else v
gate = E19['shots'][-1]; gb = {k: fin(v) for k, v in gate['set'].items()}; gb.update(dgLab=None, gtPortal=0)
cave = next(s for s in E18['shots'] if s['set'].get('drA') == 1 and s['set'].get('dcB') == 1 and not s['set'].get('l8A')); cb = {k: fin(v) for k, v in cave['set'].items()}; cb.update(dgLab=None)
GW = lambda sx, d, h=0: (-11.5 + q * (sx + d), -11.5 + q * (d - sx), h)
EGG = dict(inB=1, geA=1, drX=4.4, drE=0, inGlow=1, geIn=1)
NIGHT = dict(blA=1, gtDoor=0, hrA=1, hrW=1, hrDie=1)
Z = DGZF = -85.0
tests = [(cb, dict(EGG, geA=0, inBrk=1, mnHat=0.25, mnX=0), (-57.2, -2.3, -83.6, 50)), (cb, dict(EGG, geA=0, inBrk=1, mnA=1, mnBob=1, mnF=-1, mnPuff=0.5, thA=1, thC=1), (-57.8, -2.0, -83.4, 60)),
         (cb, dict(EGG, geA=0, inBrk=1, mnA=1, mnU=0.55, mnFly=1, drE=1, thA=1, thC=1, thBurn=1), (-47.5, -3.0, -81.5, 30)), (gb, dict(NIGHT, mnA=1, mnG=0.45), (*GW(0.8, 4.5, 3.0), 26)),
         (gb, dict(NIGHT, mnA=1, mnG=1, mnF=-1), (*GW(0, 1.75, 7.6), 88)), (gb, dict(NIGHT, mnA=1, mnG=0.85), (*GW(0.8, 3.0, 6.0), 40))]
T = json.loads(sys.argv[1]) if len(sys.argv) > 1 else []
shots = []
for i, (base, st, cm) in enumerate(tests):
    if i < len(T): st = dict(st, **T[i])
    cam = A(cm[0], cm[1], cm[2], 270, 520, cm[3]); shots.append({'t0': i, 't1': i + 1, 'cam': [[0, cam[0], cam[1], cm[3]], [1, cam[0], cam[1], cm[3]]], 'night': 0, 'noHud': True, 'logz': True, 'px': True, 'drift': 0, 'push': 0, 'cy': 600, 'set': {k: v for k, v in dict(base, **st).items() if v is not None}})
os.makedirs(f'{ROOT}/episodes/dungeon21', exist_ok=True)
ep = dict(E19, name='hatch test', duration=len(shots), shots=shots, captions=[], cards=[], flashes=[], audio={'music': None, 'amb': [], 'sfx': [], 'voice': []}); ep.pop('hud', None)
json.dump(ep, open(f'{ROOT}/episodes/dungeon21/hatch_test.json', 'w')); print('ok', len(shots))
