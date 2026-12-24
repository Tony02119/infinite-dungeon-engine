import math

# ------------------------------------------------------------------ Day 12 helpers: the 5 % zoom, speakers, freeze frames
import re as _re
Z5 = 1.05
_rcut, _scut = rcut, scut
def rcut(t0, t1, P, s, z0, z1=None, *a, **kw):                                      # close-ups: the face above the captions
    if z0 >= 110 and 'sms12' not in str(kw.get('st', '')): s = (s[0], s[1] - 80)
    return _rcut(t0, t1, P, s, z0 * Z5, (z1 or z0) * Z5, *a, **kw)
def scut(t0, t1, X, Y, Z, sx, sy, z0, z1, *a, **kw): return _scut(t0, t1, X, Y, Z, sx, sy, z0 * Z5, z1 * Z5, *a, **kw)
def rtrack(t0, keys, st=None, life=''):                                                # a camera that follows a path: keys = [(t, (X, Y, Z), (sx, sy), z)]
    ks = []
    for i, (t, P, sc, z) in enumerate(keys):
        z5 = z * Z5; sc = (sc[0], sc[1] - 80) if z >= 110 else sc; c_ = RCAM(P[0], P[1], sc[0], sc[1], z5)
        ks.append([round(t - t0, 3), c_[0], c_[1], round(z5, 2)] + (['sine'] if i else []))
    S = M(dict(real9=1, icz9=keys[0][1][2]), LIFE, dict(lifeT9=life) if life else {}, st or {})
    cut(t0, ks, noHud=True, drift=0, push=0, cy=760, set=S)
_capt = capt
SPK = {'P': ('#ff9b6a', 'PRESTON'), 'E': ('#ff9ad5', 'THE EX'), 'M': ('#8cff9a', 'THE MANAGER'), 'H': ('#ffffff', None), 'ME': ('#ffffff', 'ME'), 'Z': ('#c9a6ff', 'ZERO')}
def capt(k, groups, who='H'):
    fix = lambda x: _re.sub(r'([*!])([^*!]+?)\1', lambda m: ' '.join(m.group(1) + w + m.group(1) for w in m.group(2).split()), x)
    n0 = len(caps); _capt(k, [(fix(t), n) for t, n in groups]); col, tag = SPK[who]
    for c in caps[n0:]:
        c['col'] = col
        if tag: c['who'] = tag
def freeze(t0, t1, P, s, z, st, name, sub, col, side='left', y=330, life=None):   # a freeze frame with the character's card
    S = M(st, dict(tfz=round(t0, 2), fz12=K((t0, 0), (t0 + 0.12, 1))))
    rcut(t0, t1, P, s, z, z * 1.02, st=S, life=life, drift=0)
    cards.append({'type': 'intro', 't0': round(t0 + 0.05, 2), 't1': round(t1, 2), 'y': y, 'name': name, 'sub': sub, 'col': col, 'side': side})
    fxg(t0, 'impact', 0.55); fxg(t0 + 0.05, 'whoosh', 0.4)

# ------------------------------------------------------------------ Day 12 states and places
# the money (Tony, 9 Dec): Day 11 ended at $1,003,112.40 before the investments; market $50,000, the cafe $300,000 -> $653,112.40.
# Day 12: +$900 (6 Instagram + 3 TikTok followers) -> $654,012.40; the chandelier and the coffee station cost $20,000 -> $634,012.40.
BAL0, BAL1, BAL2 = 653112.4, 654012.4, 634012.4
LIFE.update(bal9=BAL2, rew9=3700, balL9='BALANCE')
NIGHT = dict(set9='cafe', night12=1, sign11=1, ch12=1, chL12=1, cs12=1, ban12=1, steam11=1)
HERO = dict(who='hero', bag=1)                                                        # the hero comes straight from a delivery: red hoodie, the FOOD bag
PR0 = (4.55, 3.15); HR0 = (5.6, 3.35); EXS = (5.25, 2.2); MG0 = (1.3, 2.6); MG1 = (3.75, 4.05)
CROWD = dict(c1=dict(who='dinA', x=6.35, y=2.4, f=1, sit=1, e='smile', af='cup'), c2=dict(who='dinB', x=7.65, y=2.4, f=-1, sit=1, e='smile'),
             c3=dict(who='dinC', x=4.15, y=5.4, f=1, sit=1, e='smile', af='phone'), c4=dict(who='dinD', x=5.45, y=5.4, f=-1, sit=1, e='smile', af='cup'),
             c5=dict(who='bro', x=6.75, y=5.8, f=1, sit=1, e='smile'), c6=dict(who='dinA', x=8.05, y=5.8, f=-1, sit=1, e='smile', af='cup'))
def cast(**over):                                                                     # the reopening night: Preston, the ex, the hero, the manager, the crowd
    c = dict(CROWD, pres=dict(who='bf', x=PR0[0], y=PR0[1], f=1, e='smug', af='cup'), ex=dict(who='ex', x=EXS[0], y=EXS[1], f=-1, sit=1, e='smile'),
             hero=dict(HERO, x=HR0[0], y=HR0[1], f=-1, e='neutral', stain=1), mgr=dict(who='barista', x=MG0[0], y=MG0[1], f=1, e='smile'))
    for k, v in over.items(): c[k] = dict(c.get(k, {}), **v) if isinstance(v, dict) else v
    return c
TONIGHT = 'TONIGHT · 9:40 PM'; MORN12 = 'THIS MORNING · 9:00 AM'; DAYC = 'TODAY · 2:00 PM'; NIGHT12 = 'THAT NIGHT · 11:58 PM'
PCOL, ECOL, MCOL = '#ff9b6a', '#ff9ad5', '#8cff9a'
HZF = round(-39.18 - 9.4, 2); EGG = [-45.9, -1.6, HZF]
HEARTS = M(BASE10, FG1, ZERO, SH, fgB=1, fgDw=0, fgFire=0.6, mtB=1, mtDw=1, mtFire=1, zx=-47.6, zy=-0.9, zz=HZF, zf=1)
EGV = (-46.2, -1.4, HZF + 1.0)                                                         # the egg, close
RING = (-47.0, -2.4, HZF + 1.2)                                                        # the chamber: the Heart, the egg, Zero, the spirits
ZC = (-47.4, -0.9, HZF + 1.1)                                                          # Zero, close

