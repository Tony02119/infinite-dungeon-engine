import re
L = open('/home/claude/d8/iw-engine/tools/make_dungeon10.py').read().split('\n')
idx = lambda pat: next(i for i, l in enumerate(L) if l.startswith(pat))
head = L[:idx('# ------------------------------------------------------------------ the takes on the timeline')]
helpers = L[idx('LEN = {k: round'):idx('DGL10 = []') + 1]
helpers = [l for l in helpers if not l.startswith('LEN = ') and not l.startswith('for a_, b_ in zip(KS')]
rest = L[idx('BEAT = 60 / 104'):idx('S = lambda k: round(T[k] - 0.02, 2)')]
doc = '''"""Infinite Dungeon · Day 13 · "Exactly Three" (11 Dec 2026), a short drama, episode 2, about 2:15.
Votes of Day 12: Instagram @will_le_sculpteur (40 likes): 'Name him "one"'. TikTok AJ: "Let her ahh not find out" (likes not shown).
0 new followers (Instagram 24,029, TikTok 2,359: both below Day 12, and followers never go down on screen): +$0, XP 153. 2 shares (Day 12): skeletons 59 / 100.
Cold open: 2:59 PM, the cafe, she holds his phone: "If it's not you... show me your phone." 6 hours earlier: the votes, the manager's text (a woman will be back at 3),
the email with its words blurred and, for half a second, the schedule menu (the hidden clue). Preston, two million views, "I'll wait." 2:58 PM: across the street, Preston waits.
She ordered the delivery herself; her proof is Day 12's clue (ZERO HOLDINGS on his phone). She takes his phone; the clock runs; "If it's you... I was wrong about you."
"For one second... I wanted her to know." "Then it's good it's not me." 3:00:00: the manager's phone, ZERO HOLDINGS; his phone, in her hand, stays black.
6 hours earlier: scheduled, 3:00 PM sharp. That night: "Your name... is One." His first fire lights the chamber; a carving on the dais (an old man with the red crystal, 0.5 s).
Preston's notes: "Nobody's that lucky." "Follow the delivery boy." Vote: Preston knows something. What do I do?
Voice: 4 ElevenLabs files (Adam: the hero and Zero; Jessica: the ex; Lyra: the manager; Posh Josh: Preston), cut into 26 takes (tools/dungeon13/prep13.py), aligned by tools/dungeon13/align13.py.
python3 -I tools/make_dungeon13.py  ->  episodes/dungeon13/episode.json
"""'''
h = '\n'.join(head)
h = h[h.index('import json, math'):]
h = h.replace("EP = os.path.join(ROOT, 'episodes', 'dungeon10')", "EP = os.path.join(ROOT, 'episodes', 'dungeon13')")
out = doc + '\n' + h + '\n' + open('/tmp/t13/m13_body.py').read() + '\n'.join(helpers) + '\n' + open('/tmp/t13/m13_common.py').read() + open('/tmp/t13/m13_shots.py').read() + '\n' + '\n'.join(rest) + '\n' + open('/tmp/t13/m13_tail.py').read()
open('/home/claude/d8/iw-engine/tools/make_dungeon13.py', 'w').write(out); print('ok', len(out.split(chr(10))))
