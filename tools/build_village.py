"""Infinite Wood · Day 4 buildings and village.json (rebuilt 2 Nov 2026, positions measured in the Day 4 video).

Run after tools/build_day4.py:   python3 -I tools/build_village.py
Outputs: data/day4.json   (Great Hall, square, memorial, goblin land, credits, counters) read by the renderer
         data/village.json (one line per house: number, owner, x, y, day built, status)

Measurements (camera fitted on the river in each frame, see README):
  Great Hall   walls x -102..102, y 1004..1091 (inside the wall, behind the south gate), slate roof
  square       x -64..66, y 1132..1176, 6 lamps, path to the hall door; goblin totem (-95.7, 1122.5) at its corner
  memorial     candle ring centre (36, -52), radius 26, 24 candles, goblin chief's head on a pike in the middle
  goblin land  see data/c4.json -> goblin
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)
wd = json.load(open(D('wd.json')))
c4 = json.load(open(D('c4.json')))

day4 = {
    'day': 4, 'subscribers_new': 5360, 'villagers_before_battle': 14805, 'villagers': 14591, 'houses': 14805, 'dead': 214,
    'dragonDays': 96, 'rules': 5,
    'hall': {'x': 0.0, 'y': 1047.5, 'w': 204.0, 'd': 87.0, 'h': 40.0},
    'square': {'x0': -64.0, 'x1': 66.0, 'y0': 1132.0, 'y1': 1176.0,
               'lamps': [[-52, 1140], [-22, 1146], [22, 1146], [54, 1140], [-52, 1168], [54, 1168]]},
    'memorial': {'center': [36.0, -52.0], 'r': 26.0, 'candles': 24, 'pike': [36.0, -52.0]},
    'goblin': c4['goblin'],
    'credits': {'guild': '@isthatmarc', 'knights': '@henry.30000', 'mages': '@dark_magic_wizard1', 'wall': '@jimmy_ltr',
                'market': '@vaxsh_26', 'hospital': '@bassman_the_third', 'fields': '@erik_080702'},
}
json.dump(day4, open(D('day4.json'), 'w'), separators=(',', ':'))

names = wd['day2']['names']
village = {'day': 4, 'houses': [{'n': 0, 'owner': 'founder', 'x': 0, 'y': 0, 'day': 1, 'status': 'built'}]}
for k, (x, y, burned, ri) in enumerate(c4['houses2']):
    village['houses'].append({'n': k + 1, 'owner': names[k] if k < len(names) else None, 'x': x, 'y': y, 'day': 2, 'status': 'ruin' if burned else 'built'})
d3 = c4['day3_count']
for k, (x, y, ri) in enumerate(c4['houses3']):
    village['houses'].append({'n': 5000 + k, 'owner': None, 'x': x, 'y': y, 'day': 3 if k < d3 else 4, 'status': 'built'})
village['buildings'] = [
    {'id': 'great_hall', 'day': 4, 'by': '@isthatmarc', **day4['hall']},
    {'id': 'market', 'day': 3, 'by': '@vaxsh_26', 'rect': c4['market']},
    {'id': 'hospital', 'day': 3, 'by': '@bassman_the_third', 'rect': c4['hospital']},
    {'id': 'great_wall', 'day': 3, 'by': '@jimmy_ltr', 'r': c4['wall']['r']},
]
json.dump(village, open(D('village.json'), 'w'), indent=0)
print('day4.json and village.json written ·', len(village['houses']), 'houses,', sum(1 for h in village['houses'] if h['day'] == 4), 'built on Day 4')
