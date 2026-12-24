"""Infinite Dungeon · preview of the decor (cave, wide mountain, coiled tunnel, deep Heart). python3 -I tools/dg_preview.py -> episodes/dungeon1/preview.json"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from dg_path import U
E23 = json.load(open(os.path.join(ROOT, 'episodes', 'day23', 'episode.json')))
def A(X, Y, Z, sx, sy, IS):
    fx, fy = X - Z, Y - Z; p, q = (sx - 270) / (0.8660254 * IS), (sy - 480) / (0.5 * IS)
    return [round(fx - (p + q) / 2, 3), round(fy - (q - p) / 2, 3), IS]
def keys(*ks): return [[t] + A(*a) + ([e] if e else []) for t, a, e in ks]
B = dict(dg=1, dgAmb=1, dgTorch=1, dgTorchS=1, dgHeart=1, dgVeins=1, tilt23=0, zx=-5.75, zy=-2.9, zz=-61.0, zlooky=0.6, zears=0.8, zglow=1, hrun=1)
shots, t = [], 0.0
def shot(d, cam, **st):
    global t; shots.append({'t0': round(t, 3), 't1': round(t + d, 3), 'cam': cam, 'set': dict(B, **st), 'night': 0, 'noHud': True, 'crowds': [], 'drift': 0, 'push': 0, 'px': True, 'logz': True}); t += d
shot(2.4, keys((0, (0, 0, 0, 290, 330, 5.9), None), (2.4, (0, 0, 0, 290, 336, 6.4), 'sine')), hu=[[0, 22], [2.4, 36, 'linear']])                                   # the whole dungeon
shot(2.6, keys((0, (-9, -9, 0, 270, 470, 21), None), (2.6, (-9.4, -9.4, 0, 270, 470, 25), 'sine')), hu=[[0, 34.5], [2.6, 50, 'linear']])                             # into the cave
shot(2.7, keys((0, (-1, 0, -8.5, 270, 440, 17), None), (2.7, (0, -1.5, -10.5, 270, 440, 18.5), 'sine')), hu=[[0, U(5, 136) - 0.5], [2.7, U(5, -46) + 2.5, 'linear']])  # the first coil
shot(5.2, keys((0, (0, 0, -13, 270, 470, 15), None), (0.5, (0, 0, -14, 270, 470, 15), 'sine'), (3.1, (0, 0, -52, 270, 440, 15), 'inout'), (5.2, (-3, -2, -59, 270, 470, 23), 'inout')), hu=[[0, U(5, -46) + 2.5], [5.2, U(5, -46) + 2.5 + 5.2 * 6, 'linear']])   # down the coils, faster than the heroes, to the Heart
json.dump({'name': 'coiled tunnel preview', 'duration': round(t, 3), 'fps': 30, 'night': 0, 'vignette': 0.3, 'data': E23['data'], 'set': E23['set'], 'shots': shots, 'captions': [], 'cards': []}, open(os.path.join(ROOT, 'episodes', 'dungeon1', 'preview.json'), 'w'))
print(round(t, 2), 's', len(shots), 'shots')
