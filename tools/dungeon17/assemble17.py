"""Builds tools/make_dungeon17.py from the Day 10 head and helpers and the Day 17 blocks (tools/dungeon17/m17_*.py)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
L = open(os.path.join(ROOT, 'tools', 'make_dungeon10.py')).read().split('\n')
idx = lambda pat: next(i for i, l in enumerate(L) if l.startswith(pat))
head = L[:idx('# ------------------------------------------------------------------ the takes on the timeline')]
helpers = L[idx('LEN = {k: round'):idx('DGL10 = []') + 1]
helpers = [l for l in helpers if not l.startswith('LEN = ') and not l.startswith('for a_, b_ in zip(KS') and not l.startswith('D = round(END(15)')]
rest = L[idx('BEAT = 60 / 104'):idx('S = lambda k: round(T[k] - 0.02, 2)')]
doc = '''"""Infinite Dungeon · Day 17 · "The March" (16 Dec 2026), an episode for newcomers. See README.md, section Jour 17.
python3 -I tools/make_dungeon17.py  ->  episodes/dungeon17/episode.json
"""'''
h = '\n'.join(head); h = h[h.index('import json, math'):]
h = h.replace("EP = os.path.join(ROOT, 'episodes', 'dungeon10')", "EP = os.path.join(ROOT, 'episodes', 'dungeon17')")
R = lambda n: open(os.path.join(HERE, n)).read()
out = doc + '\n' + h + '\n' + R('m17_body.py') + '\n'.join(helpers) + '\n' + R('m17_common.py') + R('m17_shots.py') + '\n' + '\n'.join(rest) + '\n' + R('m17_tail.py')
open(os.path.join(ROOT, 'tools', 'make_dungeon17.py'), 'w').write(out); print('ok', len(out.split(chr(10))))
