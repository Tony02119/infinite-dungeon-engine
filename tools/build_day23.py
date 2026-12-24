"""Infinite Wood · Day 23 (21 Nov 2026): the Last Goblin. 22,990 real subscribers, but the village never loses followers: 23,090 stays (+0), no new house.
Inputs : data/c22.json · Output : data/c23.json ('day22_count'), data/day23.json
Numbers: 23,090 (+0), no deaths, villagers 20,931, houses 22,495, Dragon King 77.
Top comment: @digby_ker25, 23 likes ("day 1 of asking"): a goblin who survived and joined the humans. Reply: @ediii_oddsockes, the strongest goblin, commander of a new division."""
import json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = lambda f: os.path.join(ROOT, 'data', f)
c = json.load(open(D('c22.json'))); c['day22_count'] = len(c['houses3'])
GATE_S = [0, 2340]                                                                        # the south gate of the Second Wall
ARCHERS = [[round(2322 * math.cos(math.radians(d)), 1), round(2322 * math.sin(math.radians(d)), 1)] for d in [80 + 0.7 * k for k in range(29)] if abs(d - 90) > 1.6]
day23 = {'day': 23, 'subscribers': 23090, 'subscribers_real': 22990, 'subscribers_new': 0, 'villagers_before': 20931, 'villagers': 0, 'houses_before': 22495, 'houses': 0, 'dragonDays_before': 77, 'dragonDays': 0, 'rules': 5, 'houses_outside': 0,
         'gate': GATE_S, 'knock': [0, 2400], 'cross': [0, 3500], 'forest': [0, 3900], 'archers': ARCHERS, 'flower': [36, -22], 'rangers_camp': [-260, 2620], 'hourglass': [70, 40], 'newhouse': [-800, -17800],
         'story': 'GAME OVER: the goblin was a traitor and broke the hourglass, the dome fell, the Dragon King came 77 days early and burned everything. Everyone died, even the founder. Then the real world: a man wakes up in a small apartment with a VR headset. Vote: RESTART or NEW GAME (story chosen by the producer).', 'dead': 20931,
         'credits': {'comment': '@digby_ker25', 'likes': 23, 'goblin': '@digby_ker25', 'role': 'THE TRAITOR',
                     'text': 'Day 1 of asking to be a goblin who survived and joined the humans',
                     'reply': '@digby_ker25 and I will be the strongest goblin and be the commander of a new devision'}}
CLEAR = [[0, 3500, 200], [0, 3200, 140], [0, 2900, 140], [0, 2600, 170], [0, 2560, 230]]                   # the path from the forest to the gate, a clearing where he crosses the dome, room for the rangers
c['trees'] = [t for t in c['trees'] if not any((t[0] - x) ** 2 + (t[1] - y) ** 2 < r * r for x, y, r in CLEAR)]
day23['clear'] = CLEAR
json.dump(c, open(D('c23.json'), 'w'), separators=(',', ':')); json.dump(day23, open(D('day23.json'), 'w'), indent=1); print('ok')
