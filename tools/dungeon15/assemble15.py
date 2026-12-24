"""Builds tools/make_dungeon15.py from the Day 10 head and helpers and the Day 15 blocks (tools/dungeon15/m15_*.py)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
L = open(os.path.join(ROOT, 'tools', 'make_dungeon10.py')).read().split('\n')
idx = lambda pat: next(i for i, l in enumerate(L) if l.startswith(pat))
head = L[:idx('# ------------------------------------------------------------------ the takes on the timeline')]
helpers = L[idx('LEN = {k: round'):idx('DGL10 = []') + 1]
helpers = [l for l in helpers if not l.startswith('LEN = ') and not l.startswith('for a_, b_ in zip(KS') and not l.startswith('D = round(END(15)')]
rest = L[idx('BEAT = 60 / 104'):idx('S = lambda k: round(T[k] - 0.02, 2)')]
doc = '''"""Infinite Dungeon · Day 15 · "The Acid Trap" (13 Dec 2026), an episode for newcomers like Day 14, 1:07 (version 3).
Vote of Day 14: Instagram @max_piet1 (46 likes, liked by the author): "I'm finally first so my plan is still the portal trap but simpler instead they teleport over a pool of acid
under the dungeon it has a trap door so can also be opened manually".
TikTok (received after the first cut): Threeoducks, "Yes" (first comment, 1 like), the answer to the Day 14 vote "Let him in? Yes or no"; its card shows no like count.
17 new followers (Instagram 24,028 against 24,011 the day before; TikTok 2,355, below 2,359): XP 153 -> 170. 4 shares (Day 14): skeletons 64 / 100. BUILDS 14 -> 15. Legendary Hero 85.
The takes play in ORDER (m15_body.py): 1, 4, 5, 2, 3, 6, 7, 8, 9, 10, so the comment card and the first spectacle come before 15 s.
Cold open (a flash-forward): the stranger falls out of a portal onto a trap door over the acid, Zero at the lever above. @max_piet1, finally first: the stranger still waits at the doors;
the plan of the portal on the shut doors; under the Heart room the smiths dig the cavern, the bridge and its trap door, the acid rises, the portal in the ceiling, the lever (BUILDS 15).
New here? Zero, the rules. Three days, nothing; today, seventeen of you came (+17 XP). Every trap needs a test: a straw dummy falls out of the portal, Zero pulls the lever, it melts.
11:59 PM, the gate: YESTERDAY'S VOTE / LET HIM IN? and the TikTok answer of Threeoducks, "Yes". "You want to join me? Come in." The doors open on the portal, the stranger steps in and falls out onto the trap door: "Nice trap. That empty armor at your door? It's mine."
(its visor flickers, then it straightens, visor burning white, sword up). The hidden clue (0.5 s, never explained): right after, the visors of the other guards turn white too.
Vote: my hand is on the lever, what do I do with him? For the newcomers: the rules, follow for Day 16.
Voice: 2 ElevenLabs files (Adam: 8 lines, the last one cut in two; Andrew: the stranger), cut into 10 takes (tools/dungeon15/prep15.py), aligned by tools/dungeon15/align15.py.
python3 -I tools/make_dungeon15.py  ->  episodes/dungeon15/episode.json
"""'''
h = '\n'.join(head); h = h[h.index('import json, math'):]
h = h.replace("EP = os.path.join(ROOT, 'episodes', 'dungeon10')", "EP = os.path.join(ROOT, 'episodes', 'dungeon15')")
R = lambda n: open(os.path.join(HERE, n)).read()
out = doc + '\n' + h + '\n' + R('m15_body.py') + '\n'.join(helpers) + '\n' + R('m15_common.py') + R('m15_shots.py') + '\n' + '\n'.join(rest) + '\n' + R('m15_tail.py')
open(os.path.join(ROOT, 'tools', 'make_dungeon15.py'), 'w').write(out); print('ok', len(out.split(chr(10))))
