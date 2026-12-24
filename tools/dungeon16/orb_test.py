"""Stills test of Day 16 (engine/parts/dungeon_orb.js): the dark golem, Zero on the trap door, the stranger at the lever, the lock, the scrying orb.
python3 -I tools/dungeon16/orb_test.py '<json list of extra dicts per test, optional>'  ->  episodes/dungeon16/orb_test.json"""
import json, sys, os
ROOT = '/home/claude/d8/iw-engine'; E = json.load(open(f'{ROOT}/episodes/dungeon15/episode.json'))
C30, S30 = 0.8660254, 0.5
def A(X, Y, Z, sx, sy, IS): p, r = (sx - 270) / (C30 * IS), (sy - 480) / (S30 * IS); return [round(X - Z - (p + r) / 2, 3), round(Y - Z - (r - p) / 2, 3)]
def fin(v): return v[-1][1] if isinstance(v, list) and v and isinstance(v[0], list) and len(v[0]) >= 2 and isinstance(v[0][0], (int, float)) and not isinstance(v[-1][1], list) else v
ch = next(s for s in E['shots'] if s['set'].get('lvGlow') == 1 and s['set'].get('zf') == -1)
base = {k: fin(v) for k, v in ch['set'].items()}
for k in list(base):
    if k.startswith(('as', 'dm')) or k in ('lvPull', 'acTrap', 'acSpl', 'acFizz', 'acFlash'): base.pop(k)
HZF = -48.58; ZF = HZF - 11.2
T16 = json.loads(sys.argv[1]) if len(sys.argv) > 1 else None
tests = [(dict(dkA=1, azA=1, azF=-1, acPort=0), (-54.6, -2.9, ZF + 1.6, 46)),
         (dict(dkA=1, dkRise=0.45, dkAwake=0, dkZap=1, dkRune=1, acPort=0), (-56.0, -3.1, ZF + 1.4, 60)),
         (dict(zpop=0, ahA=1, ahRk=1, lvShake=1, lvLock=1, orA=1, orGlow=1, orV=2, bdSh=0, bdP=[-49.6, -2.6, HZF]), (-50.0, -1.3, HZF + 1.0, 70)),
         (dict(orA=1, orGlow=1, orV=1.5, orFlash=0.3), (-48.95, -0.7, HZF + 1.5, 150)),
         (dict(orA=1, orGlow=1, orClue=1), (-48.95, -0.7, HZF + 1.5, 150)),
         (dict(zpop=0, ahA=1, ahRk=1, lvLock=1, azA=1, dkA=1, orA=1, orGlow=0.6, orV=3, acPort=1, bdSh=0, bdP=[-49.6, -2.6, HZF]), (-51.55, -2.05, (HZF + ZF) / 2 + 0.9, 35))]
shots = []
for i, (st, cm) in enumerate(tests):
    if T16 and i < len(T16): st = dict(st, **T16[i])
    cam = A(cm[0], cm[1], cm[2], 270, 520, cm[3]); shots.append({'t0': i, 't1': i + 1, 'cam': [[0, cam[0], cam[1], cm[3]], [1, cam[0], cam[1], cm[3]]], 'night': 0, 'noHud': True, 'logz': True, 'px': True, 'drift': 0, 'push': 0, 'cy': 600, 'set': dict(base, **st)})
for s in shots: s['set'] = {k: v for k, v in s['set'].items() if v is not None}
os.makedirs(f'{ROOT}/episodes/dungeon16', exist_ok=True)
ep = dict(E, name='orb test', duration=len(shots), shots=shots, captions=[], cards=[], flashes=[], audio={'music': None, 'amb': [], 'sfx': [], 'voice': []}); ep.pop('hud', None)
json.dump(ep, open(f'{ROOT}/episodes/dungeon16/orb_test.json', 'w')); print('ok', len(shots))
