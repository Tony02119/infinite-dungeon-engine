"""Stills of the Day 6 pieces (egg, Kars, fireballs, the burning treasure room, the wing shadow, the legend). python3 -I tools/test_dungeon6.py '<json list of variants>' out_prefix"""
import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = json.load(open(os.path.join(ROOT, 'episodes', 'dungeon5', 'episode.json')))
def fin(v): return v[-1][1] if isinstance(v, list) and v and isinstance(v[0], list) else v
def base_at(tt):
    s = next(s for s in e['shots'] if s['t0'] <= tt < s['t1']); return {k: fin(v) for k, v in s['set'].items() if k != 'dgLab'}
C30, S30 = 0.8660254, 0.5
def A(X, Y, Z, sx, sy, IS):
    p, q = (sx - 270) / (C30 * IS), (sy - 480) / (S30 * IS); return [round(X - Z - (p + q) / 2, 3), round(Y - Z - (q - p) / 2, 3)]
V = json.loads(sys.argv[1]); out = sys.argv[2]; shots = []
for i, v in enumerate(V):
    st = base_at(v.pop('_base', 1.0)); X, Y, Z, sx, sy, IS = v.pop('_aim'); c = A(X, Y, Z, sx, sy, IS); st.update(v)
    shots.append({'t0': i, 't1': i + 1, 'cam': [[0, c[0], c[1], IS], [1, c[0], c[1], IS]], 'set': st, 'night': 0, 'noHud': True, 'logz': True, 'drift': 0, 'push': 0, 'px': True, 'crowds': [], 'cy': 800})
ep = dict(e, name='test 6', duration=len(shots), shots=shots, captions=[], cards=[], flashes=[], audio={'sfx': [], 'voice': []}); ep.pop('fadeOut', None); ep.pop('title', None)
p = os.path.join(ROOT, 'episodes', 'dungeon6', 'test6.json'); json.dump(ep, open(p, 'w'))
r = subprocess.run(['node', 'engine/render.js', 'stills', p, out] + [str(i + 0.5) for i in range(len(shots))], cwd=ROOT, capture_output=True, text=True); print(r.stdout[-120:], r.stderr[-600:])
