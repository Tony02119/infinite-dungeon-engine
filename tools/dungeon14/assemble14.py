"""Builds tools/make_dungeon14.py from the Day 10 head and helpers and the Day 14 blocks (tools/dungeon14/m14_*.py)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
L = open(os.path.join(ROOT, 'tools', 'make_dungeon10.py')).read().split('\n')
idx = lambda pat: next(i for i, l in enumerate(L) if l.startswith(pat))
head = L[:idx('# ------------------------------------------------------------------ the takes on the timeline')]
helpers = L[idx('LEN = {k: round'):idx('DGL10 = []') + 1]
helpers = [l for l in helpers if not l.startswith('LEN = ') and not l.startswith('for a_, b_ in zip(KS') and not l.startswith('D = round(END(15)')]
rest = L[idx('BEAT = 60 / 104'):idx('S = lambda k: round(T[k] - 0.02, 2)')]
doc = '''"""Infinite Dungeon · Day 14 · "The Gate" (12 Dec 2026), back in the game, an episode for newcomers, about 1:25.
Vote of Day 13: Instagram @lv.gray1 (16 likes): "build a huge gate on the entrance of the cave and revive the old adventurers to guard it". No TikTok comment.
0 new followers (Instagram 24,011, TikTok 2,359: both below Day 13; followers never go down on screen): XP stays 153. 1 share (Day 13): skeletons 60 / 100.
Cold open: three knocks in the dark, the visor, two goblin eyes; "I logged back in. This time... I'm staying." Every room was built by a stranger in the comments (the credits roll),
tonight @lv.gray1's comment. Zero, the Heart, the Legendary Hero in 86 days. Three days, zero new followers. The gate rises (dwarves, towers, wall, doors), the empty armors stand
on the avenue, the doors slam (BUILDS 13 -> 14). Zero on the wall: "You came here to kill me." "Now you guard my door." The spirits dive into the armors, the visors light up,
the swords rise. Midnight: a stranger in white walks up the avenue (the armor that stayed empty flickers white as he passes: the hidden clue), knocks three times:
"I'm not here to fight. I'm here to join you." Vote: let him in? Yes or no. For the newcomers: the rules, follow for Day 15.
Voice: 2 ElevenLabs files (Adam: the hero and Zero, 8 lines; Andrew: the stranger), cut into 9 takes (tools/dungeon14/prep14.py), aligned by tools/dungeon14/align14.py.
python3 -I tools/make_dungeon14.py  ->  episodes/dungeon14/episode.json
"""'''
h = '\n'.join(head); h = h[h.index('import json, math'):]
h = h.replace("EP = os.path.join(ROOT, 'episodes', 'dungeon10')", "EP = os.path.join(ROOT, 'episodes', 'dungeon14')")
R = lambda n: open(os.path.join(HERE, n)).read()
out = doc + '\n' + h + '\n' + R('m14_body.py') + '\n'.join(helpers) + '\n' + R('m14_common.py') + R('m14_shots.py') + '\n' + '\n'.join(rest) + '\n' + R('m14_tail.py')
open(os.path.join(ROOT, 'tools', 'make_dungeon14.py'), 'w').write(out); print('ok', len(out.split(chr(10))))
