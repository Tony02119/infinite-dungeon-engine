"""Builds tools/make_dungeon16.py from the Day 10 head and helpers and the Day 16 blocks (tools/dungeon16/m16_*.py)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
L = open(os.path.join(ROOT, 'tools', 'make_dungeon10.py')).read().split('\n')
idx = lambda pat: next(i for i, l in enumerate(L) if l.startswith(pat))
head = L[:idx('# ------------------------------------------------------------------ the takes on the timeline')]
helpers = L[idx('LEN = {k: round'):idx('DGL10 = []') + 1]
helpers = [l for l in helpers if not l.startswith('LEN = ') and not l.startswith('for a_, b_ in zip(KS') and not l.startswith('D = round(END(15)')]
rest = L[idx('BEAT = 60 / 104'):idx('S = lambda k: round(T[k] - 0.02, 2)')]
doc = '''"""Infinite Dungeon · Day 16 · "The Test" (14 Dec 2026), an episode for newcomers like Days 14 and 15.
Votes of Day 15: Instagram chanceinpantss (46 likes): "Hear him out, he must be another player. Perhaps a test of loyalty? Also should get a scrying orb for the dungeon
to see other places". TikTok Jim the juggler (4 likes, first comment): "add a dark magic golem protecting at the acid trap entrance".
0 new followers (Instagram 24,009 against 24,028; TikTok 2,354 against 2,355): XP stays 170. 26 shares (Day 15): skeletons 64 -> 90 / 100.
BUILDS 15 -> 17 (the dark golem, the scrying orb). MONSTERS 21 -> 22 (the dark golem, like Ginger). Legendary Hero 84.
Cold open (a flash-forward): the stranger's hand on Zero's trembling lever; Zero standing on his own trap door over the acid.
Back to midnight: the stranger on the trap door, Zero at the lever, the comment of chanceinpantss. TikTok: the dark golem rises on the ledge, violet eyes (BUILD #16).
New here? (the Day 15 take). 0 new followers, 26 shares: 90 / 100, ten more and Zero gets a skeleton. "Another player? Prove it."
"I died at your door. My armor stayed. I came back." (the armor at the gate). The swap through the portals: the stranger at the lever, Zero on the trap door.
"One pull... and I'm soup." The hand trembles; he lets go. "Good. It was locked anyway." (the padlock, on the lever since the first shot) "I know. I checked."
Zero comes back home; the scrying orb rises and wakes (BUILD #17): mountains, a castle with a red banner, the hidden clue (0.5 s, never explained: the gate from afar,
white figures walking to it), a village in a forest. Vote: "So... where do I look first?" For the newcomers: the rules, follow for Day 17.
Voice: 2 ElevenLabs files (Adam: 9 lines; Andrew: the stranger, 2 lines) cut into 11 takes (tools/dungeon16/prep16.py); takes 4 and 13 are the Day 15 takes 2 and 10.
python3 -I tools/make_dungeon16.py  ->  episodes/dungeon16/episode.json
"""'''
h = '\n'.join(head); h = h[h.index('import json, math'):]
h = h.replace("EP = os.path.join(ROOT, 'episodes', 'dungeon10')", "EP = os.path.join(ROOT, 'episodes', 'dungeon16')")
R = lambda n: open(os.path.join(HERE, n)).read()
out = doc + '\n' + h + '\n' + R('m16_body.py') + '\n'.join(helpers) + '\n' + R('m16_common.py') + R('m16_shots.py') + '\n' + '\n'.join(rest) + '\n' + R('m16_tail.py')
open(os.path.join(ROOT, 'tools', 'make_dungeon16.py'), 'w').write(out); print('ok', len(out.split(chr(10))))
