import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = json.load(open(os.path.join(ROOT, 'episodes', 'day20', 'test.json')))
D = json.load(open(os.path.join(ROOT, 'data', 'day21.json'))); LX, LY = D['lake']; VX, VY = D['village']; WX, WY = D['wall_spot']
data = dict(e['data'], close='../data/c21.json', day20='../data/day20.json', day21='../data/day21.json')
ST = dict(e['set'], built20=30, built21=10, gx20=2222, gy20=1388, gpose20=4, geyes20=1, gcrack20=0.5, ghole20=1, gpool20=1)
for k in ('gwater20', 'gmist20', 'ghand20', 'glift20', 'gclue20'): ST.pop(k, None)
shots = []
def shot(x, y, z, night=0, crowds=None, **st):
    t0 = len(shots); shots.append({'t0': t0, 't1': t0 + 1, 'cam': [[0, x, y, z], [1, x, y, z]], 'set': st, 'night': night, 'noHud': True, 'crowds': crowds or []})
def pts(kind, P, **kw): c = {'kind': kind, 'shape': 'points', 'pts': P, 'n': len(P)}; c.update(kw); return c
SUN = [1.0, 0.86, 0.72]; MOON = [0.62, 0.70, 0.96]
SOLD = pts('frost', D['soldiers'], face=1)
shot(LX, LY - 60, 0.6, nightTint=SUN, lake21=1, isx21=LX, isy21=LY, isz21=0, isrise21=0.4, iswake21=1)
shot(LX, LY - 110, 1.6, nightTint=SUN, lake21=1, isx21=LX, isy21=LY, isz21=20, isrise21=1, iswake21=1)
shot(VX, VY, 0.45, nightTint=SUN, vil21=1, crowds=[SOLD])
shot(VX + 20, VY + 240, 1.8, nightTint=SUN, vil21=1, crowds=[SOLD])
shot(VX + 380, VY - 160, 1.4, nightTint=SUN, vil21=1, crowds=[SOLD])
shot(WX, WY - 120, 0.75, nightTint=SUN, isx21=WX, isy21=WY, isz21=30, isbless21=1, beam21=1, bless21=1, crowds=[pts('marcher', D['archers'], face=-1, aim=1, z=58, el=1)])
shot(WX, WY - 80, 2.0, nightTint=SUN, isx21=WX, isy21=WY, isz21=30, isbless21=1, snow21=1)
shot(0, -4600, 0.14, night=0.75, nightTint=MOON, watch21=1, wx21=0, wy21=-8400, bless21=0.35, crowds=[pts('marcher', D['archers'], face=-1, aim=0, z=58, el=1)])
ep = {'name': 't21', 'duration': len(shots), 'fps': 30, 'night': 0, 'vignette': 0.3, 'data': data, 'set': ST, 'shots': shots, 'captions': [], 'cards': [], 'flashes': [], 'audio': {'sfx': [], 'voice': []}, 'hud': {'from': 999, 'to': 1000, 'day': 21}}
json.dump(ep, open(os.path.join(ROOT, 'episodes', 'day21', 'test.json'), 'w')); print('ok')
