"""Stills of the Day 7 pieces (the armory, the labyrinth, the Minotaur, the heroes of night 7, the two forms). python3 -I tools/test_dungeon7.py '<json list of variants>' out_prefix
Each variant: _base (time in the Day 6 episode whose state is the base), _aim [X, Y, Z, sx, sy, IS], then any ST keys."""
import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = json.load(open(os.path.join(ROOT, 'episodes', 'dungeon6', 'episode.json')))
def fin(v): return v[-1][1] if isinstance(v, list) and v and isinstance(v[0], list) else v
def base_at(tt):
    s = next(s for s in e['shots'] if s['t0'] <= tt < s['t1']); return {k: fin(v) for k, v in s['set'].items() if k != 'dgLab'}
C30, S30 = 0.8660254, 0.5
def A(X, Y, Z, sx, sy, IS):
    p, q = (sx - 270) / (C30 * IS), (sy - 480) / (S30 * IS); return [round(X - Z - (p + q) / 2, 3), round(Y - Z - (q - p) / 2, 3)]
V = json.loads(sys.argv[1]); out = sys.argv[2]; shots = []
for i, v in enumerate(V):
    st = base_at(v.pop('_base', 80.0)); X, Y, Z, sx, sy, IS = v.pop('_aim'); c = A(X, Y, Z, sx, sy, IS); st.update(v)
    for k in [k for k, x in st.items() if x is None]: st.pop(k)
    shots.append({'t0': i, 't1': i + 1, 'cam': [[0, c[0], c[1], IS], [1, c[0], c[1], IS]], 'set': st, 'night': 0, 'noHud': True, 'logz': True, 'drift': 0, 'push': 0, 'px': True, 'crowds': [], 'cy': 800})
ep = dict(e, name='test 7', duration=len(shots), shots=shots, captions=[], cards=[], flashes=[], audio={'sfx': [], 'voice': []}); ep.pop('fadeOut', None); ep.pop('title', None)
os.makedirs(os.path.join(ROOT, 'episodes', 'dungeon7'), exist_ok=True)
p = os.path.join(ROOT, 'episodes', 'dungeon7', 'test7.json'); json.dump(ep, open(p, 'w'))
r = subprocess.run(['node', 'engine/render.js', 'stills', p, out] + [str(i + 0.5) for i in range(len(shots))], cwd=ROOT, capture_output=True, text=True); print(r.stdout[-200:], r.stderr[-900:])
