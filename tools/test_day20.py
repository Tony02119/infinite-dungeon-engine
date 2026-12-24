import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = json.load(open(os.path.join(ROOT, 'episodes', 'day19', 'episode.json')))
D20 = json.load(open(os.path.join(ROOT, 'data', 'day20.json'))); SX, SY = D20['sleep']; KX, KY = D20['kneel']; TX, TY = D20['sit']; K = D20['k']
data = dict(e['data'], close='../data/c20.json', day20='../data/day20.json')
ST = dict(e['set'], built19=50, built20=30, wall19=1, wall219=1, town19=1, founder19=1, breach15=0, rotB15=0, clean19=1, rkx15=900000, gold19=1, fog15=0)
shots = []
def shot(x, y, z, night=0, crowds=None, **st):
    t0 = len(shots); shots.append({'t0': t0, 't1': t0 + 1, 'cam': [[0, x, y, z], [1, x, y, z]], 'set': st, 'night': night, 'noHud': True, 'crowds': crowds or []})
def pts(kind, P, **kw): c = {'kind': kind, 'shape': 'points', 'pts': P, 'n': len(P)}; c.update(kw); return c
SUNRISE = [1.0, 0.82, 0.62]; MOON = [0.62, 0.70, 0.96]
HX = SX - 26 * K
shot(SX, SY - 120, 0.3, nightTint=SUNRISE, gpose20=0, geyes20=0)
shot(HX + 20, SY - 60, 1.4, nightTint=SUNRISE, gpose20=0, geyes20=1)
shot(SX, SY - 300, 0.3, nightTint=SUNRISE, gpose20=1, geyes20=1)
shot(SX, SY - 450, 0.3, nightTint=SUNRISE, gpose20=2, geyes20=1, gtree20=1)
shot(SX, SY - 450, 0.3, nightTint=SUNRISE, gpose20=2, geyes20=1, gwalk20=1.2, gx20=SX + 300, gy20=SY + 300)
shot(KX + 120, KY - 320, 0.42, nightTint=SUNRISE, gpose20=3, geyes20=1, gx20=KX, gy20=KY, ghand20=1, gtree20=1)
shot(0, -2650, 5.0, nightTint=SUNRISE, gpose20=3, geyes20=1, gx20=KX, gy20=KY, ghand20=1, crowds=[pts('girl', [[0, -2545]], face=1, reach=1, apple=1, look=1)])
shot(TX, TY - 380, 0.36, night=0.75, nightTint=MOON, gpose20=4, geyes20=1, gx20=TX, gy20=TY, gtree20=1)
shot(TX, TY - 29 * K * 0.7, 1.1, night=0.75, nightTint=MOON, gpose20=4, geyes20=1, gx20=TX, gy20=TY, glook20=1)
shot(SX, SY, 0.6, nightTint=SUNRISE, gx20=KX, gy20=KY, gpose20=3, ghole20=1, gclue20=1)
shot(SX + 150, SY - 350, 0.3, nightTint=SUNRISE, gpose20=0.5, geyes20=1)
shot(SX - 11 * K, SY - 0.7 * 40 * K, 1.8, nightTint=SUNRISE, gpose20=2, geyes20=1, gtree20=1)
shot(SX - 15 * K, SY - 6 * K - 0.7 * 10 * K, 1.6, nightTint=SUNRISE, gpose20=0, geyes20=0)
ep = {'name': 't20', 'duration': len(shots), 'fps': 30, 'night': 0, 'vignette': 0.3, 'data': data, 'set': ST, 'shots': shots, 'captions': [], 'cards': [], 'flashes': [], 'audio': {'sfx': [], 'voice': []}, 'hud': {'from': 999, 'to': 1000, 'day': 20}}
os.makedirs(os.path.join(ROOT, 'episodes', 'day20'), exist_ok=True); json.dump(ep, open(os.path.join(ROOT, 'episodes', 'day20', 'test.json'), 'w')); print('ok')
