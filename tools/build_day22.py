"""Infinite Wood · Day 22 (20 Nov 2026): the Supreme Sorcerer. No new subscriber today (23,090), so no new house.
Inputs : data/c21.json · Output : data/c22.json ('day21_count'), data/day22.json
Numbers: 23,090 subscribers (+0), no deaths, villagers 20,931, houses 22,495, Dragon King 78.
Top comment: @ali_aldarwish_15, 28 likes ("day 17 of asking"): the Supreme Sorcerer, time magic, a shield round the town. His protégé: @shuvra65187."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = lambda f: os.path.join(ROOT, 'data', f)
c = json.load(open(D('c21.json'))); c['day21_count'] = len(c['houses3'])
TOWER = [3000, -500]                                                                      # the practice tower in the court of the School of Magic
FROZEN = [[60, -1150, 70, 'arrow'], [-40, -1210, 110, 'bird'], [140, -1260, 130, 'bird']]  # things stopped in the air above the north road, inside the walls
day22 = {'day': 22, 'subscribers': 23090, 'subscribers_new': 0, 'villagers': 20931, 'houses': 22495, 'dead': 0, 'dragonDays': 78, 'rules': 5, 'houses_outside': 0,
         'tower': TOWER, 'dome': {'x': 0, 'y': 0, 'r': 3500, 'h': 2600}, 'frozen': FROZEN, 'arrive': [3000, -110],
         'credits': {'comment': '@ali_aldarwish_15', 'likes': 28, 'sorcerer': '@ali_aldarwish_15', 'protege': '@shuvra65187',
                     'text': 'Day 17 of asking Can I be the Supreme Sorcerer with time magic that creates a shield around the town to make sure no one can attack us.'}}
json.dump(c, open(D('c22.json'), 'w'), separators=(',', ':')); json.dump(day22, open(D('day22.json'), 'w'), indent=1); print('ok', c['day21_count'])
