"""Builds tools/make_sea1.py from the Day 10 head and helpers, the Day 19 dungeon blocks (tools/dungeon19/m19_common.py) and the sea blocks (tools/sea1/s1_*.py)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
L = open(os.path.join(ROOT, 'tools', 'make_dungeon10.py')).read().split('\n')
idx = lambda pat: next(i for i, l in enumerate(L) if l.startswith(pat))
head = L[:idx('# ------------------------------------------------------------------ the takes on the timeline')]
helpers = L[idx('LEN = {k: round'):idx('DGL10 = []') + 1]
helpers = [l for l in helpers if not l.startswith('LEN = ') and not l.startswith('for a_, b_ in zip(KS') and not l.startswith('D = round(END(15)')]
rest = L[idx('BEAT = 60 / 104'):idx('S = lambda k: round(T[k] - 0.02, 2)')]
doc = '''"""Infinite Sea · Day 1 · "The Key" (19 Dec 2026): the transition from Infinite Dungeon to the new game. See README.md, section Infinite Sea.
python3 -I tools/make_sea1.py  ->  episodes/sea1/episode.json
"""'''
h = '\n'.join(head); h = h[h.index('import json, math'):]
h = h.replace("EP = os.path.join(ROOT, 'episodes', 'dungeon10')", "EP = os.path.join(ROOT, 'episodes', 'sea1')")
R = lambda p: open(p).read()
out = doc + '\n' + h + '\n' + R(os.path.join(HERE, 's1_body.py')) + '\n'.join(helpers) + '\n' + R(os.path.join(ROOT, 'tools', 'dungeon19', 'm19_common.py')) + R(os.path.join(HERE, 's1_common.py')) + R(os.path.join(HERE, 's1_shots.py')) + '\n' + '\n'.join(rest) + '\n' + R(os.path.join(HERE, 's1_tail.py'))
open(os.path.join(ROOT, 'tools', 'make_sea1.py'), 'w').write(out); print('ok', len(out.split(chr(10))))
