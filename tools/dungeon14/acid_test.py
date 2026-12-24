"""Stills test of the Day 15 acid cavern (engine/parts/dungeon_acid.js) and the gate portal."""
import json
ROOT = '/home/claude/d8/iw-engine'; E = json.load(open(f'{ROOT}/episodes/dungeon14/episode.json'))
C30, S30, q = 0.8660254, 0.5, 0.70710678
def A(X, Y, Z, sx, sy, IS): p, r = (sx - 270) / (C30 * IS), (sy - 480) / (S30 * IS); return [round(X - Z - (p + r) / 2, 3), round(Y - Z - (r - p) / 2, 3)]
def fin(v): return v[-1][1] if isinstance(v, list) and v and isinstance(v[0], list) and len(v[0]) >= 2 and isinstance(v[0][0], (int, float)) and not isinstance(v[-1][1], list) else v
ch = next(s for s in E['shots'] if s['set'].get('trq13') is not None and not s['set'].get('gtOn'))
base = {k: fin(v) for k, v in ch['set'].items()}; base.update(zblink=0, dark13=0.25, trq13=6, bdSleep=0)
gate = next(s for s in E['shots'] if s['set'].get('stHands') == 1)
gb = {k: fin(v) for k, v in gate['set'].items()}
HZF = -48.58; ZF = HZF - 11.2
tests = [(dict(acB=0.25), (-52.2, -2.0, -51.0, 24)), (dict(acB=0.6), (-52.2, -2.0, -51.0, 24)), (dict(acB=1, lvOn=1, dmA=1, dmH=2.0, acFlash=0.6), (-52.2, -2.0, -51.0, 24)),
         (dict(acB=1, lvOn=1, lvPull=1, acTrap=1, dmA=1, dmDrop=0.35, acSpl=0.3, acFizz=1), (-52.2, -2.0, -51.0, 24)), (dict(acB=1, lvOn=1, asA=1, asHands=0.3), (-52.3, -3.1, ZF + 1.2, 62)),
         (dict(acB=1, lvOn=1, lvGlow=1, zx=-50.1, zy=-0.9, zf=-1), (-50.8, -0.95, HZF + 1.2, 80))]
shots = []
for i, (st, cm) in enumerate(tests):
    cam = A(cm[0], cm[1], cm[2], 270, 520, cm[3]); shots.append({'t0': i, 't1': i + 1, 'cam': [[0, cam[0], cam[1], cm[3]], [1, cam[0], cam[1], cm[3]]], 'night': 0, 'noHud': True, 'logz': True, 'px': True, 'drift': 0, 'push': 0, 'cy': 600, 'set': dict(base, **st)})
GW = lambda sx, d, h=0: (-11.5 + q * (sx + d), -11.5 + q * (d - sx), h)
for j, st in enumerate([dict(gtDoor=0, gtPortal=1, stD=2.9), dict(gtDoor=0, gtPortal=1, gtPFlash=0.7, stD=2.0, stA=0.4)]):
    c = GW(0, 3.4, 3.0); cam = A(*c, 270, 520, 40); shots.append({'t0': 6 + j, 't1': 7 + j, 'cam': [[0, cam[0], cam[1], 40], [1, cam[0], cam[1], 40]], 'night': 0, 'noHud': True, 'logz': True, 'px': True, 'drift': 0, 'push': 0, 'cy': 600, 'set': dict(gb, gtKn=None, **st)})
for s in shots: s['set'] = {k: v for k, v in s['set'].items() if v is not None}
ep = dict(E, name='acid test', duration=8, shots=shots, captions=[], cards=[], flashes=[], audio={'music': None, 'amb': [], 'sfx': [], 'voice': []})
json.dump(ep, open(f'{ROOT}/episodes/dungeon15/acid_test.json', 'w')); print('ok', len(shots))
