"""Infinite Wood · Day 4 map tiles = original site tiles + rendered Day 4 changes, blended with a feathered mask.
Only the places that changed on Day 4 take new pixels; everything else keeps the original map pixels.

python3 -I tools/blend_tiles.py <orig_dir> <rendered_dir> <out_dir> z/x/y ...
Changed places (world units): the new ring (r 1745 .. r_out+40), the Great Hall + square, the memorial,
the cleared burned south, the goblin land (clearing, hill, caves, path, stream to the west edge).
"""
import json, math, os, sys
import numpy as np
from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
c4 = json.load(open(os.path.join(ROOT, 'data', 'c4.json'))); d4 = json.load(open(os.path.join(ROOT, 'data', 'day4.json')))
wd = json.load(open(os.path.join(ROOT, 'data', 'wd.json')))
G = c4['goblin']; R_IN, R_OUT = 1745.0, c4['r_out'] + 40
burned = np.array([[h[0], h[1]] for h in c4['houses2'] if h[2]])


def seg_d(X, Y, P):
    best = np.full(X.shape, 1e9)
    for (ax, ay), (bx, by) in zip(P, P[1:]):
        dx, dy = bx - ax, by - ay; L2 = dx * dx + dy * dy
        t = np.clip(((X - ax) * dx + (Y - ay) * dy) / L2, 0, 1)
        best = np.minimum(best, np.hypot(X - ax - t * dx, Y - ay - t * dy))
    return best


def mask_world(X, Y):
    r = np.hypot(X, Y)
    m = (r > R_IN) & (r < R_OUT)
    H = d4['hall']; S = d4['square']
    m |= (np.abs(X - H['x']) < H['w'] / 2 + 34) & (Y > H['y'] - H['d'] / 2 - 34) & (Y < S['y1'] + 16)
    m |= np.hypot(X - d4['memorial']['center'][0], Y - d4['memorial']['center'][1]) < 48
    hx, hy, hr, _ = G['hill']
    m |= np.hypot(X - hx, Y - hy) < hr + 60
    for lx, ly, lr in G['lobes']: m |= np.hypot(X - lx, Y - ly) < lr + 40
    m |= seg_d(X, Y, G['path']) < 34
    m |= seg_d(X, Y, G['stream']) < 34
    m |= np.hypot(X - G['slab'][0], Y - G['slab'][1]) < 80
    for cx, cy, cr in G['caves']: m |= np.hypot(X - cx, Y - cy) < cr + 50
    if len(burned):
        near = np.zeros(X.shape, bool)
        for bx, by in burned:
            if np.any((np.abs(X - bx) < 40) & (np.abs(Y - by) < 40)): near |= np.hypot(X - bx, Y - by) < 30
        m |= near
    return m


def tile_mask(z, x, y, n=1024):
    f = 2 ** (z - 4); j, i = np.mgrid[0:n, 0:n].astype(float) * (1024 / n)
    X = (x * 1024 + i + 0.5) / f / 1.25 - 6000; Y = (y * 1024 + j + 0.5) / f / 1.075 - 7000
    m = Image.fromarray((mask_world(X, Y) * 255).astype(np.uint8))
    return m.filter(ImageFilter.GaussianBlur(max(1.5, 5 * f)))


def blend(orig, ren, out, zxy):
    z, x, y = map(int, zxy.split('/'))
    o = os.path.join(orig, f'{z}/{x}/{y}.jpg'); r = os.path.join(ren, f'{z}/{x}/{y}.jpg'); dst = os.path.join(out, f'{z}/{x}/{y}.jpg')
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    R = Image.open(r).convert('RGB')
    if not os.path.exists(o):
        R.save(dst, quality=86); return 'rendered only'
    O = Image.open(o).convert('RGB').resize(R.size)
    M = tile_mask(z, x, y, R.size[0])
    if np.asarray(M).max() == 0:
        return 'unchanged (skipped)'
    Image.composite(R, O, M).save(dst, quality=86)
    return f'blended {np.asarray(M).mean() / 2.55:.0f}% new'


if __name__ == '__main__':
    orig, ren, out = sys.argv[1:4]
    for t in sys.argv[4:]:
        print(t, blend(orig, ren, out, t))
