"""Test stills for the Day 17 drawings -> episodes/day17/test.json"""
import json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e16 = json.load(open(os.path.join(ROOT, 'episodes', 'day16', 'episode.json')))
D17 = json.load(open(os.path.join(ROOT, 'data', 'day17.json'))); GX, GY = D17['girl']; BN = D17['beasts_night']
data = dict(e16['data'], close='../data/c17.json', day17='../data/day17.json')
ST = dict(e16['set'], built16=80, built17=120, yard16=1, tame16=1)
shots = []; cards = []
def shot(x, y, z, night=0, crowds=None, **st):
    t0 = len(shots); shots.append({'t0': t0, 't1': t0 + 1, 'cam': [[0, x, y, z], [1, x, y, z]], 'set': st, 'night': night, 'noHud': True, 'crowds': crowds or []})
def one(kind, x, y, **kw): c = {'kind': kind, 'shape': 'points', 'pts': [[x, y]], 'n': 1}; c.update(kw); return c
DAWN = [1.0, 0.80, 0.70]
shot(GX + 4, GY - 10, 6.5, night=0.25, nightTint=DAWN, crowds=[one('girl', GX, GY, sit=1, face=1), one('wolf', GX + 34, GY + 6, face=-1, k=1.1, tame=1), one('wolf', GX - 30, GY + 14, face=1, k=1.0, tame=1, sit=1)])
shot(GX + 14, GY - 12, 5.2, night=0.25, nightTint=DAWN, bloom17=1, crowds=[one('girl', GX, GY, face=1, look=1), one('stag', GX + 30, GY + 2, face=-1, k=1.4, kneel=1)])
shot(GX + 10, GY - 8, 7.0, night=0.25, nightTint=DAWN, crowds=[one('girl', GX, GY, face=1, kneel=1, reach=1, glow=1), one('wolf', GX + 30, GY - 2, face=-1, k=1.1, tame=1, sit=1, hurt=1)])
shot(GX, GY - 10, 7.0, night=0.25, nightTint=DAWN, crowds=[one('girl', GX, GY, face=1, mark=1, look=1)])
shot(BN[0] + 600, BN[1] - 100, 0.55, night=0.6, nightTint=[0.74, 0.60, 0.98], bx16=BN[0], by16=BN[1], beast16=1, deyes15=1)
shot(GX, GY, 1.4, night=0.25, nightTint=DAWN, crowds=[one('girl', GX, GY, sit=1, face=1)])
shot(1800, -1500, 0.5, built17=60)
shots.append({'t0': 7, 't1': 11, 'cam': [[0, 670, 700, 1.4], [4, 670, 700, 1.4]], 'set': {}, 'night': 0.6, 'noHud': True, 'crowds': []})
cards.append({'type': 'keypage', 't0': 7.05, 't1': 11, 'y': 400, 'faceAt': 7.3, 'markAt': 8.8, 'wordsAt': 9.2, 'clueAt': 10.2})
ep = {'name': 't17', 'duration': 11, 'fps': 30, 'night': 0, 'vignette': 0.3, 'data': data, 'set': ST, 'shots': shots, 'captions': [], 'cards': cards, 'flashes': [], 'audio': {'sfx': [], 'voice': []}, 'hud': {'from': 999, 'to': 1000, 'day': 17}}
os.makedirs(os.path.join(ROOT, 'episodes', 'day17'), exist_ok=True)
json.dump(ep, open(os.path.join(ROOT, 'episodes', 'day17', 'test.json'), 'w')); print('ok')
